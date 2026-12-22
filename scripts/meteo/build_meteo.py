#!/usr/bin/env python3
"""Relais météo MTB Explorer : prévisions AROME (Météo-France, Licence Ouverte Etalab 2.0) -> petites tuiles JSON.

Pourquoi : l'API officielle de Météo-France ne sert que des grilles (une requête par paramètre et par heure, ~50
requêtes/minute et par clé). Les téléphones ne peuvent pas l'appeler directement (clé partagée et visible, quota
saturé en quelques utilisateurs). Ce script, lancé toutes les 3 h par GitHub Actions, lit AROME une fois, échantillonne
un réseau de points tous les 0,05° (~5 km, même maille que le cache de l'appli) et écrit une tuile JSON par carré de
0,25° (5 x 5 points), que l'appli télécharge directement. Aucune clé n'est jamais écrite dans les sorties.

Usage :
  METEOFRANCE_API_KEY=... python3 build_meteo.py --out sortie/            (génération complète)
  METEOFRANCE_API_KEY=... python3 build_meteo.py --probe                  (diagnostic : noms, run, 1 grille ; rien n'est écrit)
Sans clé : sortie propre (code 0), rien n'est généré ; l'appli retombe alors sur son secours.
"""
import argparse, json, math, os, re, sys, time, urllib.error, urllib.parse, urllib.request
from datetime import datetime, timedelta, timezone

BASE = os.environ.get('MF_AROME_BASE', 'https://public-api.meteofrance.fr/public/arome/1.0/wcs/MF-NWP-HIGHRES-AROME-0025-FRANCE-WCS')
HOURS = int(os.environ.get('METEO_HOURS', '48'))            # échéances horaires 0..HOURS-1
BBOX = [float(x) for x in os.environ.get('METEO_BBOX', '41.2,51.3,-5.4,9.8').split(',')]  # lat min,max, lon min,max (France + Corse)
MIN_GAP = float(os.environ.get('METEO_MIN_GAP', '1.35'))    # s entre deux requêtes (~44/min, sous la limite de 50)
CELL = 0.05                                                 # maille du réseau (même clé de cache que l'appli : floor(x*20))
TILE = 5                                                    # points par côté de tuile (0,25°)
RUN_RE = re.compile(r'^(?P<name>.+?)___(?P<run>\d{4}-\d\d-\d\dT\d\d\.\d\d\.\d\dZ)(?P<suffix>.*)$')

# noms de couverture possibles (les noms exacts ne sont publiés que par GetCapabilities : on prend le premier présent)
CANDIDATES = {
    't':      (['TEMPERATURE__SPECIFIC_HEIGHT_LEVEL_ABOVE_GROUND'], 2),
    'ws':     (['WIND_SPEED__SPECIFIC_HEIGHT_LEVEL_ABOVE_GROUND'], 10),
    'wd':     (['WIND_DIRECTION__SPECIFIC_HEIGHT_LEVEL_ABOVE_GROUND'], 10),
    'u':      (['U_COMPONENT_OF_WIND__SPECIFIC_HEIGHT_LEVEL_ABOVE_GROUND'], 10),
    'v':      (['V_COMPONENT_OF_WIND__SPECIFIC_HEIGHT_LEVEL_ABOVE_GROUND'], 10),
    'gust':   (['WIND_SPEED_GUST__SPECIFIC_HEIGHT_LEVEL_ABOVE_GROUND', 'WIND_GUST__SPECIFIC_HEIGHT_LEVEL_ABOVE_GROUND'], 10),
    'ug':     (['U_COMPONENT_OF_WIND_GUST__SPECIFIC_HEIGHT_LEVEL_ABOVE_GROUND'], 10),
    'vg':     (['V_COMPONENT_OF_WIND_GUST__SPECIFIC_HEIGHT_LEVEL_ABOVE_GROUND'], 10),
    'precip': (['TOTAL_PRECIPITATION__GROUND_OR_WATER_SURFACE', 'TOTAL_WATER_PRECIPITATION__GROUND_OR_WATER_SURFACE'], None),
    'cloud':  (['TOTAL_CLOUD_COVER__GROUND_OR_WATER_SURFACE', 'TOTAL_CLOUD_COVER__ENTIRE_ATMOSPHERE', 'TOTAL_CLOUD_COVER__SPECIFIC_HEIGHT_LEVEL_ABOVE_GROUND'], None),
}

class GridUnavailable(Exception):
    pass

def log(*a):
    print(*a, file=sys.stderr, flush=True)

# ---------------------------------------------------------------- accès API
class Api:
    def __init__(self, key, base=BASE, gap=MIN_GAP):
        self.key, self.base, self.gap, self.last, self.calls = key, base, gap, 0.0, 0

    def _get(self, path, params, tries=5):
        qs = urllib.parse.urlencode(params, doseq=True, safe='(),:', quote_via=urllib.parse.quote)
        url = f'{self.base}/{path}?{qs}'
        for n in range(tries):
            wait = self.gap - (time.time() - self.last)
            if wait > 0:
                time.sleep(wait)
            self.last = time.time(); self.calls += 1
            try:
                req = urllib.request.Request(url, headers={'apikey': self.key, 'Accept': '*/*', 'User-Agent': 'mtb-explorer-meteo-relais'})
                with urllib.request.urlopen(req, timeout=120) as r:
                    return r.read()
            except urllib.error.HTTPError as e:
                if e.code in (401, 403):
                    raise SystemExit(f'Accès refusé par Météo-France (HTTP {e.code}) : clé absente, expirée ou abonnement AROME non souscrit.')
                if e.code == 429 or e.code >= 500:
                    d = int(e.headers.get('Retry-After') or 0) if e.headers else 0
                    time.sleep(min(max(d, 20 * (n + 1)), 120)); continue
                raise GridUnavailable(f'HTTP {e.code} pour {path}')
            except (urllib.error.URLError, TimeoutError, OSError):
                time.sleep(5 * (n + 1))
        raise GridUnavailable(f'échec répété pour {path}')

    def capabilities(self):
        return self._get('GetCapabilities', {'service': 'WCS', 'version': '2.0.1', 'language': 'eng'}).decode('utf-8', 'replace')

    def describe(self, cid):
        return self._get('DescribeCoverage', {'service': 'WCS', 'version': '2.0.1', 'coverageid': cid}).decode('utf-8', 'replace')

    def coverage(self, cid, when, height=None, bbox=BBOX):
        sub = [f'time({when:%Y-%m-%dT%H:%M:%SZ})', f'lat({bbox[0]},{bbox[1]})', f'long({bbox[2]},{bbox[3]})']
        if height is not None:
            sub.append(f'height({height})')
        return self._get('GetCoverage', {'service': 'WCS', 'version': '2.0.1', 'coverageid': cid, 'format': 'application/wmo-grib', 'subset': sub})

# ---------------------------------------------------------------- noms et run
def parse_capabilities(xml):
    """-> { run (datetime UTC) : { nom : [id complet, ...] } }"""
    runs = {}
    for cid in re.findall(r'CoverageId>\s*([^<\s]+)\s*<', xml):
        m = RUN_RE.match(cid)
        if not m:
            continue
        run = datetime.strptime(m['run'], '%Y-%m-%dT%H.%M.%SZ').replace(tzinfo=timezone.utc)
        runs.setdefault(run, {}).setdefault(m['name'], []).append(cid)
    return runs

def plan_for(names):
    """Choisit, parmi les noms présents d'un run, ce qui sert à chaque grandeur. -> dict ou None si l'essentiel manque."""
    pick = {}
    for key, (cands, height) in CANDIDATES.items():
        for c in cands:
            if c in names:
                # pour les cumuls, une couverture « _PT1H » (horaire) est préférée si elle existe
                ids = sorted(names[c], key=lambda i: (0 if i.endswith('PT1H') else 1, i))
                pick[key] = {'id': ids[0], 'height': height, 'hourly': ids[0].endswith('PT1H')}
                break
    if 't' not in pick or 'cloud' not in pick or 'precip' not in pick:
        return None
    wind = ('ws' in pick and 'wd' in pick) or ('u' in pick and 'v' in pick)
    return pick if wind else None

def choose_run(runs):
    for run in sorted(runs, reverse=True):
        p = plan_for(runs[run])
        if p:
            yield run, p

# ---------------------------------------------------------------- grilles GRIB
class Field:
    """Une grille régulière lat/lon décodée, échantillonnable en bilinéaire."""
    def __init__(self, data):
        import numpy as np
        from eccodes import codes_new_from_message, codes_get, codes_get_array, codes_release
        self.np = np
        g = codes_new_from_message(data)
        try:
            ni, nj = codes_get(g, 'Ni'), codes_get(g, 'Nj')
            lats = codes_get_array(g, 'latitudes'); lons = codes_get_array(g, 'longitudes'); vals = codes_get_array(g, 'values')
            miss = codes_get(g, 'missingValue')
        finally:
            codes_release(g)
        vals = vals.astype('float64'); vals[(vals >= miss * 0.99) | (vals > 1e19)] = np.nan
        lons = np.where(lons > 180, lons - 360, lons)
        la = lats.reshape(nj, ni)[:, 0]; lo = lons.reshape(nj, ni)[0, :]
        v = vals.reshape(nj, ni)
        if la[0] > la[-1]:
            la, v = la[::-1], v[::-1, :]
        if lo[0] > lo[-1]:
            lo, v = lo[::-1], v[:, ::-1]
        self.la, self.lo, self.v = la, lo, v

    def sample(self, plat, plon):
        """plat (n,1), plon (1,m) -> valeurs (n,m), bilinéaire ; hors grille = NaN."""
        np = self.np; la, lo, v = self.la, self.lo, self.v
        i = np.clip(np.searchsorted(la, plat) - 1, 0, len(la) - 2); j = np.clip(np.searchsorted(lo, plon) - 1, 0, len(lo) - 2)
        fy = np.clip((plat - la[i]) / (la[i + 1] - la[i]), 0, 1); fx = np.clip((plon - lo[j]) / (lo[j + 1] - lo[j]), 0, 1)
        out = (v[i, j] * (1 - fy) * (1 - fx) + v[i + 1, j] * fy * (1 - fx) + v[i, j + 1] * (1 - fy) * fx + v[i + 1, j + 1] * fy * fx)
        pad = 0.5 * max(la[1] - la[0], lo[1] - lo[0])
        outside = (plat < la[0] - pad) | (plat > la[-1] + pad) | (plon < lo[0] - pad) | (plon > lo[-1] + pad)
        out = np.where(outside, np.nan, out)
        return out

# ---------------------------------------------------------------- calculs
def wmo_code(cloud, mm, temp):
    """Code météo (échelle WMO d'Open-Meteo) déduit de la nébulosité, de la pluie horaire et de la température.
    Pas d'orage ni de brouillard : AROME ne les donne pas directement (voir README)."""
    import numpy as np
    code = np.where(cloud < 20, 0, np.where(cloud < 45, 1, np.where(cloud < 75, 2, 3))).astype('float64')
    snow = temp <= 0.5
    rain_c = np.where(mm < 2.5, 61, np.where(mm < 7.6, 63, 65))
    snow_c = np.where(mm < 1.0, 71, np.where(mm < 2.5, 73, 75))
    code = np.where(mm >= 0.1, np.where(snow, snow_c, rain_c), code)
    code = np.where(np.isnan(cloud) | np.isnan(mm) | np.isnan(temp), np.nan, code)
    return code

def lattice(bbox=BBOX):
    import numpy as np
    c0, c1 = math.floor(bbox[0] / CELL), math.floor(bbox[1] / CELL)
    d0, d1 = math.floor(bbox[2] / CELL), math.floor(bbox[3] / CELL)
    ci = np.arange(c0, c1 + 1); cj = np.arange(d0, d1 + 1)
    return ci, cj, ((ci + 0.5) * CELL)[:, None], ((cj + 0.5) * CELL)[None, :]

def fetch_hour(api, plan, run, k, plat, plon):
    """Toutes les grandeurs de l'échéance k, échantillonnées sur le réseau. -> dict de tableaux (n,m)."""
    import numpy as np
    when = run + timedelta(hours=k)
    g = {}
    for key, p in plan.items():
        g[key] = Field(api.coverage(p['id'], when, p['height'])).sample(plat, plon)
    t = g['t'] - 273.15 if np.nanmean(g['t']) > 100 else g['t']
    if 'ws' in g and 'wd' in g:
        ws, wd = g['ws'], g['wd']
    else:
        ws = np.hypot(g['u'], g['v']); wd = (180 + np.degrees(np.arctan2(g['u'], g['v']))) % 360
    if 'gust' in g:
        gu = g['gust']
    elif 'ug' in g and 'vg' in g:
        gu = np.hypot(g['ug'], g['vg'])
    else:
        gu = np.full_like(ws, np.nan)
    cloud = g['cloud'] * 100 if np.nanmax(g['cloud']) <= 1.01 else g['cloud']
    return {'t': t, 'ws': ws * 3.6, 'gu': gu * 3.6, 'wd': wd, 'cloud': cloud, 'pr': g['precip']}

def build(api, run, plan, hours, bbox=BBOX):
    import numpy as np
    ci, cj, plat, plon = lattice(bbox)
    n = len(range(hours))
    S = {k: np.full((n, len(ci), len(cj)), np.nan, dtype='float32') for k in ('t', 'ws', 'gu', 'wd', 'cloud', 'pr')}
    done = 0
    for k in range(hours):
        try:
            h = fetch_hour(api, plan, run, k, plat, plon)
        except GridUnavailable as e:
            log(f'échéance +{k} h indisponible ({e}) : arrêt à {k} h'); break
        for key in S:
            S[key][k] = h[key]
        done = k + 1
        if k % 6 == 0:
            log(f'+{k} h faite ({api.calls} requêtes)')
    if done < 6:
        raise GridUnavailable('moins de 6 échéances lues')
    for key in S:
        S[key] = S[key][:done]
    mm = np.full_like(S['pr'], np.nan)
    if plan['precip']['hourly']:
        mm = S['pr']
    else:  # cumul depuis le début du run -> pluie de l'heure
        mm[0] = 0; mm[1:] = np.maximum(S['pr'][1:] - S['pr'][:-1], 0)
    code = wmo_code(S['cloud'], mm, S['t'])
    return ci, cj, done, {'t': S['t'], 'c': code, 'w': S['ws'], 'g': S['gu'], 'd': S['wd'], 'm': mm}

# ---------------------------------------------------------------- zone utile
# Contour large (marge de mer et de frontière) de la France métropolitaine et de la Corse : les points hors contour ne sont pas publiés
# (la mer et les pays voisins éloignés alourdiraient les fichiers pour rien ; l'appli utilise alors son secours).
FRANCE = [(51.3, 2.0), (51.3, 4.0), (50.6, 6.0), (49.6, 6.7), (49.2, 8.4), (47.9, 8.4), (47.5, 7.6), (46.6, 6.8), (46.4, 8.0), (45.8, 8.0),
          (44.9, 7.8), (44.2, 7.9), (43.7, 7.8), (43.0, 7.0), (43.0, 5.0), (42.9, 3.6), (42.0, 3.4), (42.0, 1.5), (42.1, -0.5), (42.8, -2.0),
          (43.6, -1.8), (45.0, -1.5), (46.0, -1.5), (47.2, -2.6), (47.6, -3.6), (48.0, -4.8), (48.6, -5.3), (48.9, -4.3), (48.8, -2.8),
          (48.8, -1.9), (49.6, -2.0), (49.8, -1.4), (49.7, -0.5), (49.8, 0.5), (50.2, 1.4), (50.9, 2.0)]
CORSE = [(43.2, 8.4), (43.2, 9.8), (41.2, 9.8), (41.2, 8.4)]

def in_zone(plat, plon):
    """plat (n,1), plon (1,m) -> masque booléen (n,m) : dans le contour France ou Corse (tir de rayon)."""
    import numpy as np
    out = np.zeros((plat.shape[0], plon.shape[1]), dtype=bool)
    la = np.broadcast_to(plat, out.shape); lo = np.broadcast_to(plon, out.shape)
    for poly in (FRANCE, CORSE):
        ins = np.zeros(out.shape, dtype=bool)
        for (y1, x1), (y2, x2) in zip(poly, poly[1:] + poly[:1]):
            cross = ((y1 > la) != (y2 > la)) & (lo < (x2 - x1) * (la - y1) / (y2 - y1 + 1e-12) + x1)
            ins ^= cross
        out |= ins
    return out

# ---------------------------------------------------------------- tuiles
def tile_of(ci, cj):
    return ci // TILE, cj // TILE

def local_times(run, n):
    from zoneinfo import ZoneInfo
    z = ZoneInfo('Europe/Paris')
    return [(run + timedelta(hours=k)).astimezone(z).strftime('%Y-%m-%dT%H:00') for k in range(n)]

def _r(v, nd):
    if v is None or v != v:
        return None
    return round(float(v), nd) if nd else int(round(float(v)))

def write_tiles(out, run, ci, cj, n, arrays, now=None):
    import numpy as np
    os.makedirs(os.path.join(out, 't'), exist_ok=True)
    now = now or datetime.now(timezone.utc)
    times = local_times(run, n)
    tiles = {}
    keep = in_zone(((ci + 0.5) * CELL)[:, None], ((cj + 0.5) * CELL)[None, :])
    for a, c in enumerate(ci):
        for b, d in enumerate(cj):
            if not keep[a, b]:
                continue
            tiles.setdefault(tile_of(int(c), int(d)), []).append((int(c), int(d), a, b))
    wrote = 0; size = 0
    for (ti, tj), cells in tiles.items():
        pts = [None] * (TILE * TILE); any_ok = False
        for c, d, a, b in cells:
            if np.isnan(arrays['t'][:, a, b]).all():
                continue
            pts[(c - ti * TILE) * TILE + (d - tj * TILE)] = {
                't': [_r(v, 1) for v in arrays['t'][:, a, b]], 'c': [_r(v, 0) for v in arrays['c'][:, a, b]],
                'w': [_r(v, 0) for v in arrays['w'][:, a, b]], 'g': [_r(v, 0) for v in arrays['g'][:, a, b]],
                'd': [_r(v, 0) for v in arrays['d'][:, a, b]], 'm': [_r(v, 1) for v in arrays['m'][:, a, b]]}
            any_ok = True
        if not any_ok:
            continue
        js = json.dumps({'v': 1, 'run': run.strftime('%Y-%m-%dT%H:%M:%SZ'), 'at': now.strftime('%Y-%m-%dT%H:%M:%SZ'), 'times': times, 'p': pts},
                        separators=(',', ':'), ensure_ascii=False)
        with open(os.path.join(out, 't', f'{ti}_{tj}.json'), 'w', encoding='utf-8') as f:
            f.write(js)
        wrote += 1; size += len(js)
    meta = {'v': 1, 'run': run.strftime('%Y-%m-%dT%H:%M:%SZ'), 'at': now.strftime('%Y-%m-%dT%H:%M:%SZ'), 'hours': n, 'tiles': wrote,
            'source': 'Météo-France, modèle AROME 0,025° (Licence Ouverte Etalab 2.0)'}
    with open(os.path.join(out, 'meta.json'), 'w', encoding='utf-8') as f:
        json.dump(meta, f, ensure_ascii=False)
    return wrote, size

# ---------------------------------------------------------------- diagnostic
def probe(api):
    xml = api.capabilities()
    runs = parse_capabilities(xml)
    log(f'GetCapabilities : {len(xml)} octets, {len(runs)} run(s) : {[r.strftime("%d %Hh") for r in sorted(runs)]}')
    names = sorted({n for r in runs.values() for n in r})
    log(f'{len(names)} noms de couverture, par exemple :')
    for n in names[:80]:
        log('   ', n)
    chosen = next(choose_run(runs), None)
    if not chosen:
        log('AUCUN run ne contient les grandeurs nécessaires (température, nébulosité, précipitations, vent). Noms à adapter dans CANDIDATES.')
        return 1
    run, plan = chosen
    log('run retenu :', run.isoformat(), '; plan :', {k: (v['id'], v['height']) for k, v in plan.items()})
    log('DescribeCoverage (début) :', api.describe(plan['t']['id'])[:1500].replace('\n', ' '))
    data = api.coverage(plan['t']['id'], run + timedelta(hours=1), plan['t']['height'])
    f = Field(data)
    import numpy as np
    log(f'GetCoverage : {len(data)} octets, grille {f.v.shape}, T min/max {np.nanmin(f.v):.1f}/{np.nanmax(f.v):.1f}')
    return 0

def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', default='meteo-sortie'); ap.add_argument('--probe', action='store_true'); ap.add_argument('--hours', type=int, default=HOURS)
    a = ap.parse_args(argv)
    key = os.environ.get('METEOFRANCE_API_KEY', '').strip()
    if not key:
        log('METEOFRANCE_API_KEY absente : rien à faire (l’appli utilise son secours).'); return 0
    api = Api(key)
    if a.probe:
        return probe(api)
    runs = parse_capabilities(api.capabilities())
    for run, plan in choose_run(runs):
        try:
            ci, cj, n, arrays = build(api, run, plan, a.hours)
        except GridUnavailable as e:
            log(f'run {run:%d %Hh} inutilisable ({e}), essai du précédent'); continue
        wrote, size = write_tiles(a.out, run, ci, cj, n, arrays)
        log(f'{wrote} tuiles, {size / 1e6:.1f} Mo, run {run.isoformat()}, {n} h, {api.calls} requêtes'); return 0
    raise SystemExit('Aucun run AROME complet disponible : rien n’est publié (les tuiles actuelles restent en ligne).')

if __name__ == '__main__':
    sys.exit(main())
