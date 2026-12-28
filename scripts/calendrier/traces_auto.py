#!/usr/bin/env python3
"""Tracés GPX des événements du calendrier : ajout automatique dès qu'ils apparaissent.

Pour chaque événement de calendrier/events.json dont la page d'inscription est le site de l'organisateur
(pas un agrégateur), cherche les fichiers GPX publiés sur cette page et sur ses pages « parcours / tracé / circuit »
(même site, 1 niveau). Un fichier n'est gardé que si :
  - c'est un vrai GPX (au moins 20 points, 3 à 400 km) ;
  - l'ANNÉE de l'édition est établie (date dans le fichier, sinon année dans son nom ou son adresse) et récente
    (année en cours ou précédente : un vieux tracé de 2017 n'est jamais proposé) ;
  - l'événement est VTT/gravel/enduro/gravity (pas un événement route) ;
  - le site est ouvert à un robot (User-Agent honnête, aucun contournement).
Les fichiers valides sont copiés dans calendrier/traces/ (la source reste citée) et listés dans
calendrier/traces.json : { "maj": ..., "traces": { id_evenement: [ {nom, km, annee, gpx, source, origine} ] } }.
Rien n'est inventé : sans année ou sans fichier valide, l'événement n'a simplement pas de tracé.
Un tracé déjà copié n'est jamais retéléchargé ; les entrées d'événements disparus du calendrier sont retirées.
"""
import argparse, concurrent.futures as cf, hashlib, json, math, os, re, sys, time
import urllib.parse, urllib.request
import xml.etree.ElementTree as ET

UA = 'mtb-explorer-trace-check/1.0 (+https://mtb-explorer.github.io/mtb-explorer-cartes/)'
BASE = 'https://mtb-explorer.github.io/mtb-explorer-cartes/calendrier/traces/'
AGG = ('competitions.ffc.fr', 'veloenfrance.fr', 'vttrando.fr', 'helloasso.com', 'facebook.com', 'vetete.com',
       'engage-sports.com', 'ikinoa.com', 'sportsnconnect.com', 'instagram.com', 'ffvelo.fr', 'strava.com')
GP = re.compile(r'''href=["']([^"']+\.gpx(?:\?[^"']*)?)["']''', re.I)
LK = re.compile(r'''href=["']([^"'#]+)["'][^>]*>([^<]{0,80})''', re.I)
KW = re.compile(r'parcours|trace|circuit|gpx|carte|plan', re.I)
MAX_FILES = 8


def get(u, binary=False, limit=3_000_000, t=15):
    req = urllib.request.Request(u, headers={'User-Agent': UA})
    with urllib.request.urlopen(req, timeout=t) as r:
        if not binary and 'html' not in (r.headers.get('content-type') or ''):
            return ''
        data = r.read(limit)
    return data if binary else data.decode('utf8', 'ignore')


def hav(a, b):
    p = math.pi / 180
    x = math.sin((b[0] - a[0]) * p / 2) ** 2 + math.cos(a[0] * p) * math.cos(b[0] * p) * math.sin((b[1] - a[1]) * p / 2) ** 2
    return 12742 * math.asin(math.sqrt(x))


def analyse(raw):
    """-> (km, annee_dans_le_fichier|None, nom|None) ou None si ce n'est pas un GPX exploitable."""
    try:
        root = ET.fromstring(raw)
    except ET.ParseError:
        return None
    pts, years, name = [], [], None
    for el in root.iter():
        tag = el.tag.split('}')[-1]
        if tag in ('trkpt', 'rtept'):
            try:
                pts.append((float(el.get('lat')), float(el.get('lon'))))
            except (TypeError, ValueError):
                pass
        elif tag == 'time' and el.text and len(years) < 3:
            m = re.match(r'(20\d\d)-', el.text.strip())
            if m:
                years.append(int(m.group(1)))
        elif tag == 'name' and name is None and el.text:
            name = el.text.strip()[:60]
    if len(pts) < 20:
        return None
    km = sum(hav(pts[i], pts[i + 1]) for i in range(len(pts) - 1))
    if not 3 <= km <= 400:
        return None
    return round(km), (max(years) if years else None), name


def annee(url, from_file, now_year):
    for cand in (from_file, *[int(y) for y in re.findall(r'(?<!\d)(20[12]\d)(?!\d)', urllib.parse.unquote(url))][::-1]):
        if cand and now_year - 1 <= cand <= now_year + 1:
            return cand
    return None


def find_gpx(site):
    host = urllib.parse.urlparse(site).netloc
    t = get(site)
    found = {urllib.parse.urljoin(site, m) for m in GP.findall(t)}
    subs = []
    for href, txt in LK.findall(t):
        a = urllib.parse.urljoin(site, href)
        if urllib.parse.urlparse(a).netloc == host and a != site and KW.search(href + ' ' + txt) and not a.lower().split('?')[0].endswith('.gpx'):
            subs.append(a)
    for s in list(dict.fromkeys(subs))[:4]:
        try:
            found |= {urllib.parse.urljoin(s, m) for m in GP.findall(get(s))}
        except Exception:
            pass
    return sorted(found)[:MAX_FILES]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--events', default='calendrier/events.json')
    ap.add_argument('--out', default='calendrier/traces.json')
    ap.add_argument('--dir', default='calendrier/traces')
    ap.add_argument('--max-events', type=int, default=0)
    a = ap.parse_args()
    now = time.gmtime()
    ev = json.load(open(a.events, encoding='utf8'))['events']
    try:
        old = json.load(open(a.out, encoding='utf8')).get('traces', {})
    except Exception:
        old = {}
    ids = {e['id'] for e in ev}
    traces = {k: v for k, v in old.items() if k in ids}      # événements disparus : retirés
    os.makedirs(a.dir, exist_ok=True)
    cand = [e for e in ev if e.get('register') and not any(g in urllib.parse.urlparse(e['register']).netloc for g in AGG)]
    cand = [e for e in cand if str(e.get('discipline', '')).startswith('VTT')
            and not (re.search(r'route|marche|trail|running', e.get('title', ''), re.I) and not re.search(r'vtt|vae', e.get('title', ''), re.I))]
    cand = [e for e in cand if e['id'] not in traces]       # déjà traité : on ne recommence pas
    if a.max_events:
        cand = cand[:a.max_events]

    def one(e):
        res = []
        try:
            urls = find_gpx(e['register'])
        except Exception:
            return e['id'], res
        for u in urls:
            if re.search(r'trail|marche|pedestre|route|run', urllib.parse.unquote(u).rsplit('/', 1)[-1], re.I):
                continue  # parcours à pied ou route : pas pour un événement VTT
            try:
                raw = get(u, binary=True)
            except Exception:
                continue
            r = analyse(raw)
            if not r:
                continue
            km, y_file, name = r
            y = annee(u, y_file, now.tm_year)
            if not y:
                continue
            fn = f"{e['id'][:60]}-{hashlib.sha1(u.encode()).hexdigest()[:8]}.gpx"
            open(os.path.join(a.dir, fn), 'wb').write(raw)
            res.append({'nom': f'{km} km', 'km': km, 'annee': y, 'gpx': BASE + fn,
                        'source': 'Organisateur (site officiel)', 'origine': e['register']})
        return e['id'], res

    with cf.ThreadPoolExecutor(8) as ex:
        for i, res in ex.map(one, cand):
            if res:
                traces[i] = sorted(res, key=lambda t: t['km'])
    used = {t['gpx'].rsplit('/', 1)[1] for v in traces.values() for t in v}
    for f in os.listdir(a.dir):
        if f.endswith('.gpx') and f not in used:
            os.remove(os.path.join(a.dir, f))
    json.dump({'maj': time.strftime('%Y-%m-%d', now), 'traces': traces}, open(a.out, 'w', encoding='utf8'),
              ensure_ascii=False, indent=1, sort_keys=True)
    print(f'{len(cand)} événements examinés, {len(traces)} avec tracé')


if __name__ == '__main__':
    main()
