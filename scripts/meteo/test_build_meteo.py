"""Tests du relais météo avec un faux serveur WCS (aucune clé, aucun réseau)."""
import json, os, re, sys, threading, urllib.parse
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, HTTPServer
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
import build_meteo as bm
from eccodes import codes_grib_new_from_samples, codes_set, codes_set_values, codes_get_message, codes_release

RUN = '2026-12-22T09.00.00Z'
NAMES = ['TEMPERATURE__SPECIFIC_HEIGHT_LEVEL_ABOVE_GROUND', 'WIND_SPEED__SPECIFIC_HEIGHT_LEVEL_ABOVE_GROUND',
         'WIND_DIRECTION__SPECIFIC_HEIGHT_LEVEL_ABOVE_GROUND', 'WIND_SPEED_GUST__SPECIFIC_HEIGHT_LEVEL_ABOVE_GROUND',
         'TOTAL_PRECIPITATION__GROUND_OR_WATER_SURFACE', 'TOTAL_CLOUD_COVER__GROUND_OR_WATER_SURFACE']

def grib(lat0, lat1, lon0, lon1, fn, step=0.025):
    lats = np.arange(lat1, lat0 - 1e-9, -step); lons = np.arange(lon0, lon1 + 1e-9, step)
    la, lo = np.meshgrid(lats, lons, indexing='ij')
    g = codes_grib_new_from_samples('regular_ll_sfc_grib2')
    codes_set(g, 'Ni', len(lons)); codes_set(g, 'Nj', len(lats))
    codes_set(g, 'latitudeOfFirstGridPointInDegrees', float(lats[0])); codes_set(g, 'latitudeOfLastGridPointInDegrees', float(lats[-1]))
    codes_set(g, 'longitudeOfFirstGridPointInDegrees', float(lons[0])); codes_set(g, 'longitudeOfLastGridPointInDegrees', float(lons[-1]))
    codes_set(g, 'iDirectionIncrementInDegrees', step); codes_set(g, 'jDirectionIncrementInDegrees', step)
    codes_set_values(g, fn(la, lo).ravel()); msg = codes_get_message(g); codes_release(g); return msg

class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_GET(self):
        if self.headers.get('apikey') != 'KEY':
            self.send_response(401); self.end_headers(); return
        u = urllib.parse.urlparse(self.path); q = urllib.parse.parse_qs(u.query)
        if u.path.endswith('GetCapabilities'):
            body = '<Capabilities>' + ''.join(f'<wcs:CoverageId>{n}___{RUN}</wcs:CoverageId>' for n in NAMES) + '</Capabilities>'
            return self._ok(body.encode())
        if u.path.endswith('GetCoverage'):
            cid = q['coverageid'][0]; sub = {m.group(1): m.group(2).split(',') for s in q['subset'] if (m := re.match(r'(\w+)\((.*)\)', s))}
            hr = datetime.strptime(sub['time'][0], '%Y-%m-%dT%H:%M:%SZ').hour - 9
            lat0, lat1 = map(float, sub['lat']); lon0, lon1 = map(float, sub['long'])
            name = cid.split('___')[0]
            f = {'TEMPERATURE': lambda la, lo: 273.15 + 5 + (la - 43) * 0.1 + 0 * lo,
                 'WIND_SPEED_GUST': lambda la, lo: 20 + 0 * la, 'WIND_SPEED': lambda la, lo: 10 + 0 * la,
                 'WIND_DIRECTION': lambda la, lo: 315 + 0 * la,
                 'TOTAL_PRECIPITATION': lambda la, lo: hr * 0.4 + 0 * la,   # cumul : 0,4 mm/h
                 'TOTAL_CLOUD_COVER': lambda la, lo: 90 + 0 * la}
            key = next(k for k in sorted(f, key=len, reverse=True) if name.startswith(k))
            return self._ok(grib(lat0, lat1, lon0, lon1, f[key]))
        self.send_response(404); self.end_headers()
    def _ok(self, b):
        self.send_response(200); self.end_headers(); self.wfile.write(b)

def serve():
    s = HTTPServer(('127.0.0.1', 0), H); threading.Thread(target=s.serve_forever, daemon=True).start(); return s

def test_pipeline_complet(tmp_path):
    s = serve(); bbox = [43.0, 43.6, 5.0, 5.6]
    api = bm.Api('KEY', base=f'http://127.0.0.1:{s.server_port}/wcs', gap=0)
    runs = bm.parse_capabilities(api.capabilities())
    run, plan = next(bm.choose_run(runs))
    assert run == datetime(2026, 12, 22, 9, tzinfo=timezone.utc) and set(plan) >= {'t', 'ws', 'wd', 'gust', 'precip', 'cloud'}
    ci, cj, n, arr = bm.build(api, run, plan, 8, bbox)
    assert n == 8
    wrote, size = bm.write_tiles(str(tmp_path), run, ci, cj, n, arr, now=datetime(2026, 12, 22, 12, tzinfo=timezone.utc))
    assert wrote > 0 and os.path.exists(tmp_path / 'meta.json')
    # tuile qui contient Marseille (43.30, 5.37) : même formule que l'appli
    ca, cb = int(np.floor(43.30 * 20)), int(np.floor(5.37 * 20)); ti, tj = ca // 5, cb // 5
    t = json.load(open(tmp_path / 't' / f'{ti}_{tj}.json'))
    p = t['p'][(ca - ti * 5) * 5 + (cb - tj * 5)]
    assert t['v'] == 1 and len(t['times']) == 8 and t['times'][0] == '2026-12-22T10:00'      # 09 UTC = 10 h Paris
    assert abs(p['t'][0] - (5 + (43.325 - 43) * 0.1)) < 0.2                                  # K -> °C
    assert p['w'][0] == 36 and p['g'][0] == 72 and p['d'][0] == 315                          # m/s -> km/h
    assert p['m'][0] == 0 and abs(p['m'][3] - 0.4) < 0.05                                    # cumul -> pluie de l'heure
    assert p['c'][3] == 61                                                                   # couvert + 0,4 mm/h = pluie faible
    assert len(json.dumps(t)) < 20000

def test_neige_et_ciel():
    t = np.array([-3., 8., 8.]); mm = np.array([1.5, 0., 5.]); c = np.array([100., 5., 100.])
    assert list(bm.wmo_code(c, mm, t)) == [73, 0, 63]

def test_sans_cle_sortie_propre(monkeypatch, tmp_path):
    monkeypatch.delenv('METEOFRANCE_API_KEY', raising=False)
    assert bm.main(['--out', str(tmp_path / 'x')]) == 0 and not (tmp_path / 'x').exists()

def test_cle_refusee(monkeypatch, tmp_path):
    s = serve(); monkeypatch.setenv('METEOFRANCE_API_KEY', 'MAUVAISE'); monkeypatch.setattr(bm, 'BASE', f'http://127.0.0.1:{s.server_port}/wcs')
    monkeypatch.setattr(bm, 'MIN_GAP', 0)
    import pytest
    with pytest.raises(SystemExit) as e:
        bm.Api('MAUVAISE', base=f'http://127.0.0.1:{s.server_port}/wcs', gap=0).capabilities()
    assert 'refusé' in str(e.value) and 'MAUVAISE' not in str(e.value)

def test_noms_manquants():
    assert bm.plan_for({'TEMPERATURE__SPECIFIC_HEIGHT_LEVEL_ABOVE_GROUND': ['x']}) is None
    runs = bm.parse_capabilities('<CoverageId>FOO___2026-12-22T09.00.00Z</CoverageId>')
    assert list(bm.choose_run(runs)) == []

def test_zone_utile():
    pts = {'Marseille': (43.3, 5.37, True), 'Geneve': (46.2, 6.1, True), 'Ajaccio': (41.9, 8.7, True), 'Brest': (48.4, -4.5, True), 'Chamonix': (45.9, 6.9, True),
           'Atlantique': (45.0, -5.0, False), 'Rome': (41.9, 12.5, False), 'Madrid': (40.4, -3.7, False), 'Londres': (51.5, -0.1, False)}
    for k, (la, lo, exp) in pts.items():
        assert bool(bm.in_zone(np.array([[la]]), np.array([[lo]]))[0, 0]) == exp, k
