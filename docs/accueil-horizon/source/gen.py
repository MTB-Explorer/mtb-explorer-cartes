# Génère le comparatif « Accueil Horizon » : maquettes HTML/CSS/SVG statiques (aucune dépendance, aucun service payant).
# Mêmes dimensions (360x740) et même fond de carte réel pour tous les écrans. Données FICTIVES (difficulté des sentiers, sortie du jour).
IC={
'menu':'M4 7h16M4 12h16M4 17h16','layers':'M12 3l9 5-9 5-9-5zM3 13l9 5 9-5','search':'M11 18a7 7 0 1 0 0-14 7 7 0 0 0 0 14zM21 21l-5-5',
'locate':'M12 8a4 4 0 1 0 0 8 4 4 0 0 0 0-8zM12 2v3M12 19v3M2 12h3M19 12h3','route':'M6 19a2 2 0 1 0 0-4 2 2 0 0 0 0 4zM18 9a2 2 0 1 0 0-4 2 2 0 0 0 0 4zM8 17h6a3 3 0 0 0 0-6h-4a3 3 0 0 1 0-6h6',
'map':'M9 4 3 6v14l6-2 6 2 6-2V4l-6 2-6-2zM9 4v14M15 6v14','calendar':'M4 6h16v14H4zM4 10h16M8 3v4M16 3v4','rec':'M12 7a5 5 0 1 0 0 10 5 5 0 0 0 0-10z',
'users':'M9 11a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM3 20c0-3 3-5 6-5s6 2 6 5M17 11a2.5 2.5 0 1 0 0-5M21 19c0-2-1.5-3.6-4-4','user':'M12 12a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM4 21c0-4 4-6 8-6s8 2 8 6',
'sliders':'M4 7h10M18 7h2M4 17h2M10 17h10M14 5v4M8 15v4','chev':'M6 9l6 6 6-6','chevu':'M6 15l6-6 6 6','sun':'M12 8a4 4 0 1 0 0 8 4 4 0 0 0 0-8zM12 2v2M12 20v2M2 12h2M20 12h2','x':'M6 6l12 12M18 6L6 18',
'mount':'M3 19l6-11 4 7 3-4 5 8z'}
def ic(n,s=22,w=1.9,c='currentColor'):
    p=''.join(f'<path d="M{x}"/>' for x in IC[n].split('M')[1:])
    return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round">{p}</svg>'

CSS='''
*{box-sizing:border-box;margin:0;padding:0}
body{background:#0A0B0D;color:#F4F5F6;font:15px/1.45 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;padding:16px;max-width:1500px;margin:0 auto}
h1{font-size:25px;margin:4px 0 6px}h2{font-size:19px;margin:30px 0 8px;color:#E8C08A}h3{font-size:15px;margin:0 0 4px;color:#E8C08A}
p,li{color:#C9CDD2}.lead{max-width:860px;margin:4px 0 10px}ul{margin:6px 0 6px 20px}b{color:#F4F5F6}
.bar{display:flex;gap:18px;flex-wrap:wrap;align-items:center;background:#15171A;border:1px solid #2A2E33;border-radius:12px;padding:10px 14px;margin:12px 0;position:sticky;top:0;z-index:99}
.bar label{font-size:13px;color:#9AA1AA}.bar button{background:#23272D;color:#F4F5F6;border:1px solid #343A41;border-radius:20px;padding:8px 14px;font-size:13px;cursor:pointer;min-height:38px}
.bar button.on{background:#C99A62;color:#1A120C;border-color:#C99A62;font-weight:700}
.grid{display:flex;gap:22px;overflow-x:auto;padding:8px 2px 16px;align-items:flex-start}.cell{flex:0 0 auto;width:360px}
.cap{font-size:13px;color:#9AA1AA;margin-top:8px;width:360px}.cap b{color:#E8C08A}.cap ul{margin-left:16px}.cap li{color:#B7BCC2;margin:2px 0}
.ph{position:relative;width:360px;height:740px;border-radius:30px;border:6px solid #23272D;background:#0C0C0C url(img/fond.jpg) center/cover;overflow:hidden;box-shadow:0 6px 24px #000a;font-size:calc(13px*var(--fs))}
.t-bronze{--acc:#C99A62;--onacc:#1A120C;--hi:#E8C08A;--sf:rgba(26,18,12,.90);--sf2:#251A11;--bd:#3A2A1B;--tx:#F6ECDF;--mu:#B9A48C;--bar:#140E09;--glow:rgba(201,154,98,.35)}
.t-orange{--acc:#FF6A00;--onacc:#121212;--hi:#FF9A4D;--sf:rgba(24,27,31,.92);--sf2:#23272D;--bd:#2F343B;--tx:#F4F5F6;--mu:#9AA1AA;--bar:#181B1F;--glow:rgba(255,106,0,.35)}
.ph{--fs:1;color:var(--tx)}.ph.xl{--fs:1.3}
.sb{position:absolute;top:0;left:0;right:0;height:28px;display:flex;justify-content:space-between;align-items:center;padding:0 18px;font-size:11px;color:#fff;text-shadow:0 1px 3px #000;z-index:40}
.ov{position:absolute;z-index:10}
.row{position:absolute;left:10px;right:10px;display:flex;justify-content:space-between;align-items:flex-start;gap:8px;pointer-events:none;z-index:10}.lefty .row{flex-direction:row-reverse}.lefty .fl{left:auto!important;right:10px}
.col{display:flex;flex-direction:column;gap:8px;align-items:center}
.btn{width:48px;height:48px;border-radius:24px;background:var(--sf);border:1px solid var(--bd);display:flex;align-items:center;justify-content:center;color:var(--tx);box-shadow:0 2px 8px #0008;flex:0 0 auto}
.btn.on{background:var(--acc);color:var(--onacc);border-color:var(--acc)}.btn.txt{font-weight:800;font-size:calc(14px*var(--fs))}
.cap3{width:48px;border-radius:24px;background:var(--sf);border:1px solid var(--bd);display:flex;flex-direction:column;box-shadow:0 2px 8px #0008}
.cap3 div{height:48px;display:flex;align-items:center;justify-content:center;color:var(--tx)}.cap3 div+div{border-top:1px solid var(--bd)}.cap3 .txt{font-weight:800;font-size:calc(14px*var(--fs))}
.search{flex:1;min-width:0;height:48px;border-radius:24px;background:var(--sf);border:1px solid var(--bd);display:flex;align-items:center;gap:9px;padding:0 15px;color:var(--mu);font-size:calc(14px*var(--fs));box-shadow:0 2px 8px #0008;white-space:nowrap;overflow:hidden}
.chip{display:inline-flex;align-items:center;gap:6px;min-height:36px;padding:0 13px;border-radius:18px;background:var(--sf);border:1px solid var(--bd);color:var(--tx);font-size:calc(12.5px*var(--fs));box-shadow:0 2px 6px #0007;white-space:nowrap}
.chip b{color:var(--hi);font-weight:700}.chip.ac{border-color:var(--acc)}
.chips{display:flex;gap:6px;flex-wrap:wrap}
.pill{display:flex;align-items:center;gap:7px;min-height:52px;padding:0 18px;border-radius:26px;font-weight:800;font-size:calc(15px*var(--fs));box-shadow:0 3px 10px #0009;white-space:nowrap}
.pill.fill{background:var(--acc);color:var(--onacc)}.pill.out{background:var(--sf);color:var(--hi);border:1.5px solid var(--acc)}.pill.red{background:#E8202A;color:#fff}
.dock.small .pill{padding:0 12px;font-size:calc(14px*var(--fs))}.zoom{background:var(--sf);border:1px solid var(--bd);border-radius:8px;padding:3px 8px;font-size:11px;color:var(--tx)}
.dock{position:absolute;left:10px;right:10px;display:flex;align-items:flex-end;justify-content:space-between;gap:8px;z-index:12}.lefty .dock{flex-direction:row-reverse}
.nav{position:absolute;left:0;right:0;bottom:16px;height:62px;display:flex;background:var(--bar);border-top:1px solid var(--bd);z-index:30}
.nav div{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;font-size:calc(10.5px*var(--fs));color:var(--mu);min-height:56px}
.nav div.on{color:var(--acc);font-weight:700}
.nav .ride{color:var(--acc);font-weight:800;position:relative}.nav .ride i{width:58px;height:58px;border-radius:50%;margin-top:-22px;background:var(--acc);display:flex;align-items:center;justify-content:center;color:var(--onacc);box-shadow:0 3px 10px #000b;border:3px solid var(--bar)}
.nav .ride.med i{background:#0E0A06 center/cover;border:2.5px solid var(--acc);box-shadow:0 0 0 3px var(--bar),0 0 14px var(--glow),0 3px 10px #000b;overflow:hidden;position:relative}
.nav .ride.med i img{position:absolute;width:76px;left:-13px;top:-13px}
.nav .ride.act i{animation:p 2.2s ease-out infinite}
@keyframes p{0%{box-shadow:0 0 0 3px var(--bar),0 0 0 3px var(--glow)}100%{box-shadow:0 0 0 3px var(--bar),0 0 0 16px transparent}}
.gest{position:absolute;left:0;right:0;bottom:0;height:16px;background:var(--bar);display:flex;justify-content:center;align-items:center;z-index:30}.gest i{width:110px;height:4px;border-radius:2px;background:#5a6068}
.hero{position:absolute;left:50%;transform:translateX(-50%);width:262px;bottom:76px;z-index:11;pointer-events:none;filter:drop-shadow(0 6px 10px #000c)}
.tray{position:absolute;left:0;right:0;bottom:78px;height:92px;z-index:9;background:linear-gradient(to top,var(--sf) 0,var(--sf) 45%,transparent 100%)}
.hz{position:absolute;left:10px;right:10px;height:2px;background:linear-gradient(90deg,transparent,var(--acc),transparent);opacity:.8}
.tag{position:absolute;z-index:50;background:#1d4ed8;color:#fff;border-radius:9px;font-size:10px;font-weight:800;padding:1px 6px;box-shadow:0 1px 4px #000a}
.me{width:14px;height:14px;border-radius:7px;background:#1E90FF;border:2.5px solid #fff;box-shadow:0 0 0 8px rgba(30,144,255,.28);position:absolute;z-index:6}
table{border-collapse:collapse;width:100%;font-size:13.5px;margin:10px 0}td,th{border:1px solid #2A2E33;padding:7px 9px;text-align:left;vertical-align:top;color:#C9CDD2}th{background:#15171A;color:#E8C08A}
.sw{display:inline-block;width:14px;height:14px;border-radius:4px;vertical-align:-2px;margin-right:5px;border:1px solid #fff3}
.two{display:grid;grid-template-columns:1fr 1fr;gap:18px}@media(max-width:900px){.two{grid-template-columns:1fr}}
.card{background:#15171A;border:1px solid #2A2E33;border-radius:12px;padding:12px 14px}
.story{display:flex;gap:14px;overflow-x:auto;padding:6px 0 12px}.story .f{flex:0 0 auto;width:174px}.story img{width:174px;height:364px;object-fit:cover;border-radius:16px;border:3px solid #23272D;display:block}.story .f div{font-size:12.5px;color:#B7BCC2;margin-top:5px}
.story .f.u{position:relative}.story .u .ui{position:absolute;inset:0;border-radius:16px;overflow:hidden;pointer-events:none}
.note{background:#C99A6214;border:1px dashed #C99A62;border-radius:10px;padding:8px 11px;color:#E8C08A;font-size:13px;margin:10px 0}
a{color:#E8C08A}
'''

def status(): return '<div class="sb"><span>9:41</span><span>◔ ▮▮▮ 82 %</span></div>'
def navbar(med=False,active=False):
    it=[('map','Carte',1),('calendar','Calendrier',0)]
    h='<div class="nav">'
    for i,l,on in it: h+=f'<div class="{"on" if on else ""}">{ic(i,22)}<span>{l}</span></div>'
    if med: h+=f'<div class="ride med {"act" if active else ""}"><i><img src="img/medaille.webp" alt=""></i><span>{"12:41" if active else "Rouler"}</span></div>'
    else: h+=f'<div class="ride"><i>{ic("rec",30,2.4)}</i><span>Rouler</span></div>'
    h+=f'<div>{ic("users",22)}<span>Équipe</span></div><div>{ic("user",22)}<span>Moi</span></div></div><div class="gest"><i></i></div>'
    return h
ME='<div class="me" style="left:172px;top:420px"></div>'
TODAY='<span class="chip ac">{}<b>Aujourd’hui</b> · 1 sortie, 24,8 km {}</span>'
def phone(body,cls='t-bronze',extra=''): return f'<div class="ph {cls}">{status()}{body}{ME}{extra}</div>'

# ---------- 0 : l'écran actuel (code m003 du 16/12) ----------
def actuel():
    b=f'''<div class="ov" style="left:10px;top:36px"><div class="btn">{ic("menu")}</div></div>
<div class="ov" style="right:10px;top:36px;display:flex;gap:8px"><div class="btn">{ic("search",21)}</div><div class="btn">{ic("locate")}</div></div>
<div class="ov" style="right:10px;top:90px"><div class="btn txt">3D</div></div>
<div class="ov chips fl" style="left:10px;top:92px;width:230px"><span class="chip">Tutoriel</span><span class="chip">Aujourd’hui</span><span class="chip">Pistes pour mon niveau</span></div>
<div class="ov zoom" style="left:10px;bottom:150px">z 13,8</div>
<div class="dock small" style="bottom:90px"><div class="pill fill">{ic("route",18)}Itinéraire</div>
<div style="width:70px;text-align:center;margin-bottom:-2px"><img src="img/hub-actuel.png" width="70" height="29" alt=""><div style="font-size:11px;font-weight:700;margin-top:2px">Menu</div></div>
<div class="pill red"><svg width="20" height="20" viewBox="0 0 24 24"><circle cx="12" cy="12" r="6" fill="#fff"/></svg>Enregistrer</div></div>'''
    return phone(b+navbar(False),'t-orange')

# ---------- A : Bronze sobre ----------
def va():
    b=f'''<div class="row" style="top:36px"><div class="col" style="align-items:flex-start"><div class="btn" style="pointer-events:auto">{ic("layers")}</div></div>
<div class="col"><div class="cap3"><div>{ic("search",21)}</div><div>{ic("locate")}</div><div class="txt">3D</div></div></div></div>
<div class="ov chips fl" style="left:10px;top:92px;width:240px">{TODAY.format("",ic("chev",14))}<span class="chip">{ic("route",15)}Pistes pour mon niveau</span></div>
<div class="ov zoom" style="left:10px;bottom:150px">z 13,8</div>
<div class="dock" style="bottom:90px"><div class="pill out">{ic("route",18)}Itinéraire</div></div>'''
    return phone(b+navbar(False))

# ---------- B : Horizon (ma proposition) ----------
def vb(active=False,lay=True):
    b=f'''<div class="row" style="top:36px"><div class="search">{ic("search",19)}<span>Chercher un lieu, une piste…</span></div><div class="btn">{ic("layers")}</div></div>
<div class="row" style="top:92px;justify-content:space-between"><div style="flex:1">{ '<span class="chip ac"><b>En cours</b> · 12:41 · 4,2 km '+ic("chev",14)+'</span>' if active else TODAY.format("",ic("chev",14))}</div><div class="col"><div class="btn txt">3D</div><div class="btn">{ic("sliders",20)}</div></div></div>
<div class="ov zoom" style="left:10px;bottom:150px">z 13,8</div>
<div class="dock" style="bottom:90px"><div class="pill out">{ic("route",18)}Itinéraire</div><div class="btn" style="width:56px;height:56px;border-radius:28px;color:var(--hi)">{ic("locate",26)}</div></div>'''
    return phone(b+navbar(True,active))

# ---------- C : Sommet (immersion) ----------
def vc():
    b=f'''<div class="row" style="top:36px"><div class="btn">{ic("layers")}</div><div class="col"><div class="btn">{ic("search",21)}</div><div class="btn txt">3D</div></div></div>
<div class="ov chips fl" style="left:10px;top:92px;width:230px">{TODAY.format("",ic("chev",14))}</div>
<div class="tray"></div>
<img class="hero" src="img/montagne-horizon.webp" alt="">
<div class="dock" style="bottom:90px"><div class="pill out">{ic("route",18)}Itinéraire</div><div class="btn" style="width:52px;height:52px;border-radius:26px;color:var(--hi)">{ic("locate",24)}</div></div>
<div class="ov zoom" style="left:10px;bottom:150px">z 13,8</div>'''
    nav=navbar(False).replace('class="nav"','class="nav" style="background:linear-gradient(to top,var(--bar) 55%,rgba(20,14,9,.0))"')
    return phone(b+nav)

def cell(title,sub,html,bullets):
    return f'<div class="cell"><h3>{title}</h3><div class="cap" style="margin:0 0 8px">{sub}</div>{html}<div class="cap"><ul>{"".join(f"<li>{x}</li>" for x in bullets)}</ul></div></div>'

STORY=[('img/anim1.jpg','0 – 1,2 s · Découverte','On part déjà sur la vraie carte (plus d’écran photo à attendre) : vue rasante du relief autour de toi.'),
('img/anim2.jpg','1,2 – 2,6 s · Prise de hauteur','La caméra monte et tourne de 40° : on voit le massif prendre forme.'),
('img/anim3.jpg','2,6 – 3,6 s · Vue d’ensemble','Point haut du vol (pas de nuages à dessiner : coût GPU en moins).'),
('img/anim4.jpg','3,6 – 4,2 s · Ta carte','Elle se pose sur TA position, vue normale. Les boutons apparaissent un à un (0,1 s d’écart), la médaille Rouler s’allume une fois. Interactif dès la 1re image.')]
def story():
    return '<div class="story">'+''.join(f'<div class="f"><img src="{s}" alt=""><div><b>{t}</b><br>{d}</div></div>' for s,t,d in STORY)+'</div>'

def page(body): return f'<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Étude accueil MTB Explorer : Horizon Bronze</title><style>{CSS}</style></head><body>{body}<script>{JS}</script></body></html>'
JS='''
const $=s=>[...document.querySelectorAll(s)];
function setT(t){$('.ph').forEach(p=>{p.classList.remove('t-bronze','t-orange');p.classList.add(t)});$('[data-t]').forEach(b=>b.classList.toggle('on',b.dataset.t===t))}
function setH(l){$('.ph').forEach(p=>p.classList.toggle('lefty',l));$('[data-h]').forEach(b=>b.classList.toggle('on',(b.dataset.h==='g')===l))}
function setX(x){$('.ph').forEach(p=>p.classList.toggle('xl',x));$('[data-x]').forEach(b=>b.classList.toggle('on',(b.dataset.x==='xl')===x))}
$('[data-t]').forEach(b=>b.onclick=()=>setT(b.dataset.t));$('[data-h]').forEach(b=>b.onclick=()=>setH(b.dataset.h==='g'));$('[data-x]').forEach(b=>b.onclick=()=>setX(b.dataset.x==='xl'));
'''
if __name__=='__main__':
    import sys
    toolbar='<div class="bar"><label>Couleur :</label><button data-t="t-bronze" class="on">Bronze Horizon</button><button data-t="t-orange">Orange actuel</button><label>Main :</label><button data-h="d" class="on">Droite</button><button data-h="g">Gauche</button><label>Texte :</label><button data-x="n" class="on">Normal</button><button data-x="xl">Très grand</button></div>'
    cells=''.join([
     cell('0 · Actuel (publié 16/12)','Orange + graphite. Même fond de carte.',actuel(),['Enregistrer ET Rouler : deux boutons pour la même action','Montagne « Menu » : ouvre Coach, Team… déjà dans Équipe / Moi','7 commandes + 3 pastilles en haut, 3 boutons en bas']),
     cell('A · Bronze sobre','Le même écran, nettoyé et passé en bronze.',va(),['Retire Enregistrer, la montagne-menu et « Tutoriel » (→ Aide)','Recherche · Me localiser · 3D réunis en une seule capsule','Itinéraire en contour : le plein bronze est réservé à Rouler']),
     cell('B · Horizon (ma recommandation)','La montagne devient le bouton Rouler.',vb(),['Barre de recherche visible (un nouveau comprend sans deviner)','« Me localiser » en bas, sous le pouce ; couches + filtres à portée','Médaille montagne = Rouler ; elle pulse et affiche le chrono pendant la sortie']),
     cell('B · pendant la sortie','Même écran, sortie en cours.',vb(True),['La médaille devient « En cours » (12:41) : un seul bouton pour revenir à la sortie','Rien d’autre ne bouge : mêmes boutons, mêmes places']),
     cell('C · Sommet (immersion)','La montagne en grand, derrière la barre.',vc(),['Effet « waouh » maximal, proche de l’idée de ChatGPT','Cache ~110 px de carte en bas, au pire endroit pour lire','Plus coûteux à tenir en gants / texte agrandi / plein soleil'])])
    open('/tmp/work/site/maquettes.html','w').write(page(f'<h1>Maquettes — écran d’accueil</h1><p class="lead">Mêmes dimensions (360 × 740), même fond de carte réel (relief et sentiers OpenStreetMap ; couleurs de difficulté fictives). Utilise les boutons pour changer la couleur, la main ou la taille du texte.</p>{toolbar}<div class="grid">{cells}</div><h2>Animation d’entrée proposée (4,2 s)</h2><div class="note">Images prises sur le vrai moteur de carte (même relief). Le vol réel est fluide ; ici 4 images clés.</div>{story()}'))
    print('ok')
