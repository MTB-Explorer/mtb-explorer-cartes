# Bibliothèque commune des maquettes (HTML/CSS/SVG statiques, aucune dépendance, aucun service payant).
# Mêmes dimensions pour tous les écrans : 360 x 740 (zones sûres : 28 px en haut, 16 px en bas).
# Toutes les données sont FICTIVES (voir DATA).

DATA = dict(rider='Léa M.', disc='Enduro', bike='Enduro 29″ (Léa)', place='Allauch · Garlaban',
            ride='Boucle du Garlaban', km='24,8', up='920', dur='2 h 14', spd='11,2', hr='142',
            team='Team Garlaban', wx='14 °C · vent 12 km/h · sentiers secs',
            session='Technique de virage · 45 min')

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{background:#0A0B0D;color:#F4F5F6;font:14px/1.35 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;padding:14px}
h1{font-size:22px;margin:6px 0}h2{font-size:17px;margin:22px 0 8px;color:#FF6A00}h3{font-size:14px;margin:0 0 4px}
.lead{color:#9AA1AA;max-width:760px;margin:4px 0 10px}
.grid{display:flex;gap:18px;overflow-x:auto;padding:6px 2px 14px;align-items:flex-start;scroll-snap-type:x proximity}
.cell{flex:0 0 auto;width:360px;scroll-snap-align:start}
.cap{font-size:12px;color:#9AA1AA;margin-top:6px;width:360px}.cap b{color:#F4F5F6}
.ph{position:relative;width:360px;height:740px;border-radius:30px;border:6px solid #23272D;background:#0F1113;overflow:hidden;display:flex;flex-direction:column;box-shadow:0 6px 24px #0008}
.sb{height:28px;flex:0 0 28px;display:flex;justify-content:space-between;align-items:center;padding:0 18px;font-size:11px;color:#9AA1AA;z-index:30;background:transparent}
.bd{flex:1;position:relative;overflow:hidden}.pad{padding:10px 12px;height:100%;overflow:hidden}
.nav{flex:0 0 62px;display:flex;background:#181B1F;border-top:1px solid #2F343B;z-index:30}
.nav div{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;font-size:10.5px;color:#9AA1AA;min-height:56px}
.nav div.on{color:#FF6A00}.nav div.on svg{stroke-width:2.4}
.nav .ride{margin-top:-18px}.nav .ride i{width:58px;height:58px;border-radius:50%;background:#FF6A00;display:flex;align-items:center;justify-content:center;box-shadow:0 3px 10px #0009;color:#121212}
.nav .ride{color:#FF6A00;font-weight:700}
.gest{flex:0 0 16px;background:#181B1F;display:flex;justify-content:center;align-items:center;z-index:30}.gest i{width:110px;height:4px;border-radius:2px;background:#5a6068}
.card{background:#181B1F;border:1px solid #2F343B;border-radius:14px;padding:10px 12px;margin:7px 0}
.card.or{border-color:#FF6A0088}.card.gd{border-color:#D4AF3788}
.row{display:flex;align-items:center;gap:8px}.sp{flex:1}.mu{color:#9AA1AA;font-size:12px}.sm{font-size:12px}.big{font-size:26px;font-weight:800}.b{font-weight:700}
.btn{display:flex;align-items:center;justify-content:center;gap:6px;background:#FF6A00;color:#121212;font-weight:800;border-radius:14px;min-height:48px;padding:0 14px;margin:6px 0}
.btn.sec{background:#23272D;color:#F4F5F6;font-weight:600}.btn.xl{min-height:64px;font-size:18px;border-radius:18px}
.btn{min-width:0;white-space:nowrap}.dock .btn.xl{font-size:15px;padding:0 6px}.btn.rd{background:#E5484D;color:#fff}
.chip{display:inline-flex;align-items:center;gap:5px;background:#23272D;border:1px solid #2F343B;border-radius:20px;padding:0 12px;min-height:36px;font-size:12.5px;margin:3px 4px 3px 0}
.chip.on{background:#FF6A00;color:#121212;border-color:#FF6A00;font-weight:700}
.seg{display:flex;background:#181B1F;border:1px solid #2F343B;border-radius:22px;padding:3px;margin:6px 0}
.seg div{flex:1;text-align:center;padding:9px 4px;border-radius:19px;font-size:12.5px;color:#9AA1AA;min-height:40px}
.seg div.on{background:#FF6A00;color:#121212;font-weight:800}
.pro{background:#D4AF37;color:#2a1f00;font-size:9.5px;font-weight:800;border-radius:6px;padding:1px 5px}
.ok{color:#2EB872}.warn{color:#F5B800}.bad{color:#E5484D}
.fab{position:absolute;display:flex;align-items:center;justify-content:center;background:#181B1F;border:1px solid #2F343B;border-radius:50%;width:48px;height:48px;z-index:10}
.dock{position:absolute;left:10px;right:10px;bottom:10px;display:flex;align-items:flex-end;gap:8px;z-index:12}
.sheet{position:absolute;left:0;right:0;bottom:0;background:#181B1F;border-top:1px solid #2F343B;border-radius:22px 22px 0 0;padding:10px 14px;z-index:20;box-shadow:0 -6px 20px #000a}
.sheet:before{content:"";display:block;width:40px;height:4px;border-radius:2px;background:#4a5058;margin:0 auto 8px}
.tile{flex:1;background:#23272D;border-radius:14px;min-height:72px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;font-size:12px;text-align:center;padding:6px}
.tiles{display:flex;gap:8px;margin:6px 0}
.list>div{display:flex;align-items:center;gap:10px;background:#181B1F;border:1px solid #2F343B;border-radius:12px;padding:11px 12px;margin:5px 0;min-height:52px}
.list .t{font-weight:700;font-size:14px}.list .d{font-size:11.5px;color:#9AA1AA}
.bar{height:8px;border-radius:4px;background:#23272D;overflow:hidden}.bar i{display:block;height:100%;background:#2EB872}
.hdr{display:flex;align-items:center;gap:8px;min-height:44px}.hdr .ttl{font-size:19px;font-weight:800}
.avatar{width:34px;height:34px;border-radius:50%;background:#FF6A00;color:#121212;font-weight:800;display:flex;align-items:center;justify-content:center;font-size:13px}
.sec{color:#9AA1AA;font-size:11px;text-transform:uppercase;letter-spacing:.6px;margin:10px 2px 2px}
.note{background:#FF6A0018;border:1px dashed #FF6A00;border-radius:10px;padding:6px 8px;font-size:11px;color:#FFB27A;margin:6px 0}
table.cmp{border-collapse:collapse;width:100%;font-size:12.5px;margin:8px 0}table.cmp td,table.cmp th{border:1px solid #2F343B;padding:6px 8px;text-align:left;vertical-align:top}table.cmp th{background:#181B1F;color:#FF6A00}
.tag{display:inline-block;background:#23272D;border-radius:6px;padding:1px 7px;font-size:11px;margin:1px}
.pill{display:inline-block;border-radius:10px;padding:2px 8px;font-size:11px;font-weight:700}
.nav3{display:flex;gap:8px;flex-wrap:wrap}
a{color:#FF6A00}.gp .sm{font-size:13.5px}.gp .mu{font-size:13px}.gp .list .t{font-size:16px}.gp .list .d{font-size:13px}.gp .chip{font-size:14px;min-height:42px}.gp .seg div{font-size:14px;min-height:44px}.gp .card{font-size:15px}.gp .nav div{font-size:12px}.gp .btn{font-size:16px;min-height:52px}.gp .tile{font-size:13.5px}.gp .help{font-size:13.5px;color:#9AA1AA;display:flex;gap:6px;align-items:flex-start;margin:6px 2px}.gp .step{display:flex;gap:10px;align-items:center;padding:6px 0;font-size:15px}.gp .step i{width:26px;height:26px;border-radius:13px;background:#FF6A00;color:#121212;font-style:normal;font-weight:800;display:flex;align-items:center;justify-content:center}.gp .lvl{display:inline-block;border-radius:10px;padding:2px 9px;font-size:13px;font-weight:700;color:#fff}.calg{display:grid;grid-template-columns:repeat(7,1fr);gap:2px;text-align:center;font-size:12px;margin-top:4px}.calg b{font-weight:600;min-height:30px;display:flex;flex-direction:column;align-items:center;justify-content:center;border-radius:8px;position:relative}.calg b.ev{background:#FF6A0030}.calg b.td{outline:2px solid #FF6A00}.calg u{width:5px;height:5px;border-radius:3px;background:#FF6A00;position:absolute;bottom:3px}
"""

P = {
 'map': 'M9 4 3 6v14l6-2 6 2 6-2V4l-6 2-6-2zM9 4v14M15 6v14',
 'ride': 'M5 18a3 3 0 1 0 .01 0M19 18a3 3 0 1 0 .01 0M5 18l4-8h6l4 8M9 10l3 8M13 6h3',
 'rec': 'M12 7a5 5 0 1 0 0 10 5 5 0 0 0 0-10z',
 'calendar': 'M4 6h16v14H4zM4 10h16M8 3v4M16 3v4',
 'wrench': 'M14 6a4 4 0 0 0 5 5l-9 9a2 2 0 0 1-3-3l9-9a4 4 0 0 0-2-2z',
 'gear': 'M12 9a3 3 0 1 0 0 6 3 3 0 0 0 0-6zM12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.1 2.1M16.3 16.3l2.1 2.1M18.4 5.6l-2.1 2.1M7.7 16.3l-2.1 2.1',
 'home': 'M4 11l8-7 8 7v9H4zM10 20v-6h4v6',
 'users': 'M9 11a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM3 20c0-3 3-5 6-5s6 2 6 5M17 11a2.5 2.5 0 1 0 0-5M21 19c0-2-1.5-3.6-4-4',
 'user': 'M12 12a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM4 21c0-4 4-6 8-6s8 2 8 6',
 'flag': 'M5 21V4M5 4h11l-2 4 2 4H5',
 'moon': 'M20 14A8 8 0 0 1 10 4a8 8 0 1 0 10 10z',
 'chat': 'M4 5h16v11H9l-5 4z',
 'route': 'M6 19a2 2 0 1 0 0-4 2 2 0 0 0 0 4zM18 9a2 2 0 1 0 0-4 2 2 0 0 0 0 4zM8 17h6a3 3 0 0 0 0-6h-4a3 3 0 0 1 0-6h6',
 'layers': 'M12 3l9 5-9 5-9-5zM3 13l9 5 9-5',
 'search': 'M11 18a7 7 0 1 0 0-14 7 7 0 0 0 0 14zM21 21l-5-5',
 'chev': 'M9 6l6 6-6 6', 'back': 'M15 6l-6 6 6 6',
 'plus': 'M12 5v14M5 12h14',
 'lock': 'M6 11h12v9H6zM8 11V8a4 4 0 0 1 8 0v3',
 'alert': 'M12 3l10 18H2zM12 10v5M12 18v.5',
 'timer': 'M12 21a8 8 0 1 0 0-16 8 8 0 0 0 0 16zM12 9v4l3 2M9 2h6',
 'video': 'M3 6h12v12H3zM15 10l6-3v10l-6-3',
 'helmet': 'M3 15a9 9 0 0 1 18 0v2H3zM3 13h18',
 'bell': 'M6 17V11a6 6 0 0 1 12 0v6l2 2H4zM10 21h4',
 'pause': 'M8 5v14M16 5v14', 'stop': 'M6 6h12v12H6z',
 'locate': 'M12 8a4 4 0 1 0 0 8 4 4 0 0 0 0-8zM12 2v3M12 19v3M2 12h3M19 12h3',
 'dl': 'M12 4v11M7 11l5 5 5-5M5 20h14',
 'shield': 'M12 3l8 3v6c0 5-4 8-8 9-4-1-8-4-8-9V6z',
 'more': 'M5 12h.01M12 12h.01M19 12h.01',
 'bat': 'M3 8h16v8H3zM21 11v2', 'sun': 'M12 8a4 4 0 1 0 0 8 4 4 0 0 0 0-8zM12 2v2M12 20v2M2 12h2M20 12h2',
 'cam': 'M3 8h4l2-3h6l2 3h4v11H3zM12 11a3.5 3.5 0 1 0 0 7 3.5 3.5 0 0 0 0-7z',
 'star': 'M12 3l2.8 6 6.2.7-4.6 4.3 1.3 6.2L12 17l-5.7 3.2 1.3-6.2L3 9.7 9.2 9z',
 'check': 'M5 12l5 5 9-10', 'x': 'M6 6l12 12M18 6L6 18',
 'heart': 'M12 20s-8-5-8-11a4.5 4.5 0 0 1 8-2.5A4.5 4.5 0 0 1 20 9c0 6-8 11-8 11z',
 'drop': 'M12 3s6 7 6 11a6 6 0 0 1-12 0c0-4 6-11 6-11z',
 'sliders': 'M4 7h10M18 7h2M4 17h2M10 17h10M14 5v4M8 15v4', 'mount': 'M3 19l6-11 4 7 3-4 5 8z',
 'arrow': 'M5 12h14M13 6l6 6-6 6', 'hand': 'M8 13V6a1.5 1.5 0 0 1 3 0v5M11 11V4.5a1.5 1.5 0 0 1 3 0V11M14 11V6a1.5 1.5 0 0 1 3 0v8a6 6 0 0 1-6 6c-3 0-4-2-6-5l-1-2a1.5 1.5 0 0 1 2.5-1.5L8 13',
}

def ic(n, s=20, c='currentColor', w=1.9):
    paths = ''.join('<path d="M%s"/>' % x for x in P[n].split('M')[1:])
    return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round">{paths}</svg>'

def pro():
    return '<span class="pro">PRO</span>'

def phone(body, nav='', cls=''):
    return (f'<div class="ph {cls}"><div class="sb"><span>9:41</span><span>◔ ▮▮▮ 82 %</span></div>'
            f'<div class="bd">{body}</div>{nav}<div class="gest"><i></i></div></div>')

def phone_nonav(body, cls=''):
    return f'<div class="ph {cls}"><div class="sb"><span>9:41</span><span>◔ ▮▮▮ 82 %</span></div><div class="bd">{body}</div><div class="gest"><i></i></div></div>'

def nav(items, active, raised=None):
    out = '<div class="nav">'
    for i, (icn, lab) in enumerate(items):
        if raised is not None and i == raised:
            out += f'<div class="ride"><i>{ic(icn, 30, "#121212", 2.4)}</i>{lab}</div>'
        else:
            out += f'<div class="{"on" if i == active else ""}">{ic(icn, 22)}<span>{lab}</span></div>'
    return out + '</div>'

def mapsvg(variant='day', route=False, pins=True, terrain=False):
    base = '#101417' if variant != 'sat' else '#1a2418'
    c = []
    for i, (cx, cy, rx, ry) in enumerate([(120, 220, 150, 90), (120, 220, 110, 62), (120, 220, 70, 36), (270, 430, 120, 80), (270, 430, 80, 50), (270, 430, 40, 24)]):
        c.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="#2a3138" stroke-width="1.2"/>')
    trails = [('M0 120 C80 140 120 80 200 110 S320 90 360 70', '#2EB872'), ('M20 330 C90 300 140 340 200 300 S300 250 350 280', '#2F80ED'),
              ('M60 560 C110 480 170 500 220 430 S300 380 340 330', '#E5484D'), ('M10 470 C80 440 120 400 190 410', '#2F80ED'), ('M200 40 C220 120 260 170 250 260 S280 330 310 380', '#E5484D'), ('M120 600 C130 540 90 500 140 440', '#2EB872')]
    t = ''.join(f'<path d="{d}" stroke="{col}" stroke-width="2.4" fill="none" stroke-linecap="round" opacity=".9"/>' for d, col in trails)
    t += '<path d="M240 420 C260 400 275 395 300 380" stroke="#F4F5F6" stroke-width="2.4" fill="none" stroke-dasharray="1 5" stroke-linecap="round"/>'
    r = '<path d="M180 520 C160 470 200 430 230 400 S270 330 250 270 S210 190 250 150 S300 100 270 60" stroke="#FF6A00" stroke-width="4.2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="180" cy="520" r="7" fill="#2EB872" stroke="#fff" stroke-width="2"/><circle cx="270" cy="60" r="7" fill="#FF6A00" stroke="#fff" stroke-width="2"/>' if route else ''
    p = ('<g><circle cx="180" cy="520" r="14" fill="#2F80ED33"/><circle cx="180" cy="520" r="6" fill="#2F80ED" stroke="#fff" stroke-width="2"/></g>' if pins and not route else '')
    pins_svg = '<g fill="#F5B800"><circle cx="90" cy="170" r="5"/><circle cx="300" cy="230" r="5"/></g><g fill="#2F80ED"><circle cx="70" cy="400" r="5"/></g>' if pins else ''
    return f'<svg style="position:absolute;inset:0;width:100%;height:100%" viewBox="0 0 360 620" preserveAspectRatio="xMidYMid slice"><rect width="360" height="620" fill="{base}"/>{"".join(c)}{t}{r}{p}{pins_svg}</svg>'

def bikesvg(w=300, h=130):
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 300 130" fill="none" stroke="#9AA1AA" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">'
            '<circle cx="62" cy="86" r="32"/><circle cx="238" cy="86" r="32"/><path d="M62 86l50-44h52l22 44M112 42l26 44h48M164 42l-8-16h20M60 86l20-18"/><path d="M186 86l-22-44" stroke="#FF6A00"/></svg>')

def difficulty_legend():
    return ''.join(f'<span class="chip" style="min-height:28px"><i style="width:10px;height:10px;border-radius:5px;background:{c};display:inline-block"></i>{t}</span>' for c, t in [('#2EB872', 'Vert'), ('#2F80ED', 'Bleu'), ('#E5484D', 'Rouge'), ('#111;border:1px solid #fff', 'Noir')])

def page(title, body, extra_css=''):
    return f'<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><meta name="claude:search" content="Maquettes comparatives de trois organisations possibles de l’application de VTT MTB Explorer : accueil, carte, menu, sortie GPS, garage, coach, Team gratuit et Premium, calendrier et paramètres, avec des données fictives. Écrans de téléphone sombres à faire défiler horizontalement."><style>{CSS}{extra_css}</style></head><body>{body}</body></html>'
