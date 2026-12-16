# Maquettes comparatives du carrousel / en-tête (16/12). Données FICTIVES. Mêmes dimensions (360x740) et même fond de carte réel.
import sys; sys.path.insert(0,'/tmp/work')
import gen, gen2
from gen import ic, status
gen.IC.update({'trophy':'M8 4h8v5a4 4 0 0 1-8 0zM8 6H4v1a4 4 0 0 0 4 4M16 6h4v1a4 4 0 0 1-4 4M12 13v4M9 20h6','more':'M5 12h.01M12 12h.01M19 12h.01',
 'bolt':'M13 3L5 14h6l-1 7 8-11h-6z','chart':'M4 20V10M10 20V4M16 20v-7M22 20H2','coach':'M12 3a4 4 0 1 0 0 8 4 4 0 0 0 0-8zM5 21c0-4 3-6 7-6s7 2 7 6','cal':'M4 6h16v14H4zM4 10h16M8 3v4M16 3v4','edit':'M4 20l4-1 11-11-3-3L5 16zM14 7l3 3'})
CSS3='''
.hd{position:absolute;left:0;right:0;top:28px;height:62px;background:var(--bar);border-bottom:1px solid var(--bd);display:flex;align-items:center;gap:8px;padding:0 10px;z-index:35}
.hd .lg{width:30px;height:30px;border-radius:8px;flex:0 0 auto}.hd .ti{font-weight:800;font-size:13px;line-height:1.05;color:var(--tx);letter-spacing:.2px}.hd .ti b{color:var(--hi);display:block}
.hd .pod{flex:1;min-width:0;text-align:center;font-size:11px;color:var(--mu)}.hd .pod b{display:block;color:var(--tx);font-size:12.5px}
.hd .df{width:112px;font-size:10.5px;line-height:1.2;text-align:right;color:var(--mu)}.hd .df b{display:block;color:var(--tx);font-size:12px}
.hd .df i{display:block;height:4px;border-radius:2px;background:var(--bd);margin-top:3px;overflow:hidden}.hd .df i s{display:block;height:100%;width:62%;background:var(--hi)}
.zone{position:absolute;left:0;right:0;bottom:0}
.gl{background:rgba(26,18,12,.88);border:1px solid rgba(201,154,98,.55);box-shadow:inset 0 1px 0 rgba(255,217,168,.22),0 4px 14px #000a;color:var(--tx)}
.t-orange .gl{background:rgba(24,27,31,.92);border-color:rgba(255,106,0,.45);box-shadow:0 4px 14px #000a}
.kick{font-size:calc(10.5px*var(--fs));letter-spacing:.7px;text-transform:uppercase;color:var(--hi);font-weight:800;display:flex;align-items:center;gap:6px}
.kick img{width:18px;height:18px;border-radius:5px}
.big{font-size:calc(19px*var(--fs));font-weight:800;line-height:1.15;margin:3px 0 1px;font-variant-numeric:tabular-nums}
.sub{font-size:calc(12px*var(--fs));color:var(--mu)}
.dots{display:flex;gap:5px;align-items:center}.dots i{width:6px;height:6px;border-radius:3px;background:var(--bd)}.dots i.on{background:var(--hi);width:14px}
.ib{width:40px;height:40px;border-radius:20px;display:flex;align-items:center;justify-content:center;background:var(--sf2);border:1px solid var(--bd);color:var(--tx);flex:0 0 auto}
.card0{position:absolute;left:8px;right:8px;bottom:150px;border-radius:12px;padding:9px;z-index:14;background:rgba(24,27,31,.62);border:1px solid rgba(255,106,0,.32);color:var(--tx)}
.card0 .kick{color:#FF6A00}.card0 .btn0{display:inline-flex;margin-top:6px;border:1px solid var(--bd);border-radius:14px;padding:4px 10px;font-size:12px;color:#FF6A00;font-weight:700}
.card0 .nv{display:flex;justify-content:center;align-items:center;gap:8px;margin-top:7px;color:var(--mu)}
.stripC{position:absolute;left:10px;right:10px;height:34px;border-radius:17px;z-index:15;display:flex;align-items:center;gap:7px;padding:0 6px 0 8px;font-size:calc(12px*var(--fs));white-space:nowrap}
.stripC img{width:22px;height:22px;border-radius:6px}.stripC b{color:var(--hi)}.stripC .sp{flex:1}.stripC .mu{color:var(--mu)}
.tile{border:1px solid var(--bd);border-radius:12px;background:rgba(37,26,17,.7);padding:8px 10px;min-height:66px}
.tile .k{font-size:calc(10px*var(--fs));text-transform:uppercase;letter-spacing:.6px;color:var(--mu);font-weight:700}.tile .v{font-size:calc(16px*var(--fs));font-weight:800;margin-top:2px;font-variant-numeric:tabular-nums}.tile .s{font-size:calc(11px*var(--fs));color:var(--mu)}
.bar2{height:5px;border-radius:3px;background:var(--bd);margin-top:5px;overflow:hidden}.bar2 s{display:block;height:100%;background:var(--hi)}
.rowp{display:flex;align-items:center;gap:10px;min-height:52px;padding:6px 4px;border-top:1px solid var(--bd)}.rowp:first-of-type{border-top:0}
.rowp .ico{width:36px;height:36px;border-radius:18px;background:var(--sf2);border:1px solid var(--bd);display:flex;align-items:center;justify-content:center;color:var(--hi);flex:0 0 auto}
.rowp .tx{flex:1;min-width:0}.rowp .tx b{display:block;font-size:calc(14px*var(--fs));line-height:1.15}.rowp .tx span{font-size:calc(11.5px*var(--fs));color:var(--mu)}.rowp .go{color:var(--mu);font-size:calc(11px*var(--fs));text-align:right;white-space:nowrap}
.fab{position:absolute;width:48px;height:48px;border-radius:24px;z-index:15;display:flex;align-items:center;justify-content:center;color:var(--hi)}
.fab img{width:30px;height:30px;border-radius:8px}
.gl img{width:20px;height:20px;border-radius:6px;flex:0 0 auto}.fab.gl img{width:30px;height:30px}
.rowp .tx b{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.sheetC{position:absolute;left:0;right:0;bottom:78px;border-radius:22px 22px 0 0;padding:8px 14px 10px;z-index:22}
.sheetC:before{content:"";display:block;width:40px;height:4px;border-radius:2px;background:var(--bd);margin:0 auto 6px}
.sheetC h4{font-size:calc(15px*var(--fs));margin-bottom:4px}
.tagm{position:absolute;z-index:60;right:10px;background:#1d4ed8;color:#fff;border-radius:9px;font-size:10px;font-weight:800;padding:1px 7px}
.legend{font-size:12px;color:#9AA1AA;margin:4px 0 10px}
.score{display:inline-block;min-width:22px;text-align:center;border-radius:6px;padding:1px 6px;font-weight:800;font-size:12px}.s3{background:#1f6b3a;color:#fff}.s2{background:#8a6a1a;color:#fff}.s1{background:#8a2a2a;color:#fff}
'''
def hd():
    return f'<div class="hd"><img class="lg" src="img/logo.png" alt=""><div class="ti">MTB<b>EXPLORER</b></div><div class="pod"><b>1 · Léa M.</b>20 premiers · toi #12</div><div class="df"><b>DÉFI DU MOIS</b>Mois grand raid<i><s></s></i></div></div>'
def zone(inner,dy): return f'<div class="zone" style="top:{dy}px">{inner}</div>'
def base(dy=0,chips=True,search=True):
    chips_h=gen2.chipsrow() if chips else ''
    return gen2.top(search)+chips_h+gen2.side()+gen2.ZOOM+gen2.dock()
LOGO='<img src="img/logo.png" alt="">'
# --- 0 : actuel, carrousel ouvert (apparaît 15 s après l'ouverture), en-tête noir compris
def v0(open_=True):
    card='''<div class="card0"><div class="kick">DERNIÈRE SORTIE <span style="margin-left:auto;color:var(--mu);font-size:15px">✕</span></div><div class="big" style="font-size:16px">24,8 km · 612 m D+ · 1 h 52</div><div class="sub">hier au soir</div><span class="btn0">Voir mes sorties</span><div class="nv"><span>‹</span><span class="dots"><i></i><i class="on"></i><i></i><i></i><i></i><i></i><i></i><i></i></span><span>›</span></div></div>''' if open_ else ''
    return gen2.phone(hd()+zone(base()+card+gen2.navbar('rest'),62),'t-bronze')
# --- A : Horizon Widget (ChatGPT) = widget compact flottant
def va(open_=True):
    if open_:
        w=f'''<div class="ov gl" style="left:10px;top:92px;width:246px;border-radius:16px;padding:9px 10px 8px;z-index:15"><div class="kick">{LOGO}Dernière sortie<span style="margin-left:auto;display:flex;gap:4px"><span class="ib" style="width:30px;height:30px">{ic("chev",16)}</span><span class="ib" style="width:30px;height:30px">{ic("more",16)}</span></span></div>
<div class="big">24,8 km · 612 m D+</div><div class="sub">Hier · 1 h 52 · glisse pour la suite</div><div style="display:flex;justify-content:space-between;align-items:center;margin-top:6px"><span class="dots"><i class="on"></i><i></i><i></i><i></i><i></i></span><span class="sub">1 / 5 ›</span></div></div>'''
    else:
        w=f'<div class="ov gl" style="left:10px;top:92px;border-radius:20px;height:40px;padding:0 12px 0 8px;display:flex;align-items:center;gap:7px;z-index:15;font-size:12.5px">{LOGO}<b style="color:var(--hi)">Aujourd’hui</b> · 24,8 km {ic("chev",14)}</div>'
    body=gen2.top(True)+w+gen2.side()+gen2.ZOOM+gen2.dock()+gen2.navbar('rest')
    return gen2.phone(body)
# --- B : tableau de bord rétractable
def vb(open_=True):
    if open_:
        w=f'''<div class="gl" style="position:absolute;left:8px;right:8px;top:34px;border-radius:18px;padding:10px;z-index:30"><div class="kick" style="margin-bottom:7px">{LOGO}Tableau de bord<span style="margin-left:auto" class="ib" >{ic("chevu",18)}</span></div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:7px"><div class="tile"><div class="k">Défi du mois</div><div class="v">62 %</div><div class="bar2"><s style="width:62%"></s></div></div><div class="tile"><div class="k">Classement</div><div class="v">#12</div><div class="s">sur 214 · France</div></div>
<div class="tile"><div class="k">Dernière sortie</div><div class="v">24,8 km</div><div class="s">hier · 612 m D+</div></div><div class="tile"><div class="k">Coach</div><div class="v">45 min</div><div class="s">Endurance · aujourd’hui</div></div></div>
<div style="display:flex;justify-content:space-between;margin-top:8px;font-size:12px;color:var(--mu)"><span>Prochain : Roc d’Azur (14 j)</span><span>✎ Personnaliser</span></div></div>'''
        body=w+f'<div class="row" style="top:306px"></div>'+gen2.ZOOM+gen2.dock()+gen2.navbar('rest')
        # la barre de recherche et les boutons sont poussés sous le panneau
        body=w+f'<div class="row" style="top:326px">{gen2.SEARCH}{gen2.FOND}</div>'+gen2.side().replace('top:92px','top:382px')+gen2.ZOOM+gen2.dock()+gen2.navbar('rest')
    else:
        w=f'<div class="stripC gl" style="top:32px">{LOGO}<b>Défi 62 %</b><span class="mu">·</span><span>#12</span><span class="mu">·</span><span>Séance 45 min</span><span class="sp"></span>{ic("chev",16)}</div>'
        body=w+f'<div class="row" style="top:74px">{gen2.SEARCH}{gen2.FOND}</div>'+gen2.side().replace('top:92px','top:130px')+f'<div class="ov chips fl" style="left:10px;top:130px;width:230px"></div>'+gen2.ZOOM+gen2.dock()+gen2.navbar('rest')
    return gen2.phone(body)
# --- C : carte immersive, un bouton bronze
def vc(open_=True):
    fab=f'<div class="fab gl" style="left:10px;top:92px">{LOGO}</div>'
    if open_:
        sh=f'''<div class="sheetC gl"><h4>Mon récap</h4>
<div class="rowp"><span class="ico">{ic("trophy",18)}</span><span class="tx"><b>Défi du mois · 62 %</b><span>Mois grand raid · tu es #12</span></span><span class="go">›</span></div>
<div class="rowp"><span class="ico">{ic("chart",18)}</span><span class="tx"><b>Dernière sortie · 24,8 km</b><span>Hier · 612 m D+ · 1 h 52</span></span><span class="go">›</span></div>
<div class="rowp"><span class="ico">{ic("coach",18)}</span><span class="tx"><b>Coach · Endurance 45 min</b><span>Séance d’aujourd’hui</span></span><span class="go">›</span></div>
<div class="rowp"><span class="ico">{ic("cal",18)}</span><span class="tx"><b>Prochain événement</b><span>Roc d’Azur · dans 14 jours</span></span><span class="go">›</span></div>
<div class="rowp"><span class="ico">{ic("users",18)}</span><span class="tx"><b>Team</b><span>2 amis ont roulé hier</span></span><span class="go">›</span></div></div>'''
        body=gen2.top(True)+fab.replace('top:92px','top:92px')+sh+gen2.navbar('rest')
    else:
        body=gen2.top(True)+fab+gen2.side()+gen2.ZOOM+gen2.dock()+gen2.navbar('rest')
    return gen2.phone(body)
# --- D : « Aujourd'hui », la phrase qui s'ouvre (proposition de Claude)
def vd(open_=True):
    if open_:
        w=f'''<div class="ov gl" style="left:10px;right:10px;top:92px;border-radius:18px;padding:6px 10px 8px;z-index:30"><div class="kick" style="padding:2px 0 2px">{LOGO}Aujourd’hui<span style="margin-left:auto" class="sub">replier ⌃</span></div>
<div class="rowp" style="min-height:48px"><span class="ico">{ic("coach",17)}</span><span class="tx"><b>Séance : endurance 45 min</b><span>Coach · à faire aujourd’hui</span></span><span class="go">›</span></div>
<div class="rowp" style="min-height:48px"><span class="ico">{ic("trophy",17)}</span><span class="tx"><b>Défi du mois : 62 %</b><span>Tu es #12 sur 214</span></span><span class="go">›</span></div>
<div class="rowp" style="min-height:48px"><span class="ico">{ic("chart",17)}</span><span class="tx"><b>Semaine : 38 / 60 km</b><span>Dernière sortie hier, 24,8 km</span></span><span class="go">›</span></div></div>'''
    else:
        w=f'<div class="ov gl" style="left:10px;top:92px;border-radius:20px;height:40px;padding:0 12px 0 8px;display:flex;align-items:center;gap:7px;z-index:15;font-size:12.5px;max-width:262px">{LOGO}<b style="color:var(--hi)">Aujourd’hui</b> · séance 45 min {ic("chev",14)}</div>'
    body=gen2.top(True)+w+gen2.side()+gen2.ZOOM+gen2.dock()+gen2.navbar('rest')
    return gen2.phone(body)

def cell(t,sub,html,bul):
    return f'<div class="cell"><h3>{t}</h3><div class="cap" style="margin:0 0 8px">{sub}</div>{html}<div class="cap"><ul>{"".join(f"<li>{x}</li>" for x in bul)}</ul></div></div>'
rows=[
 ('0 · Actuel (publié)', 'En-tête noir permanent + carrousel qui s’ouvre tout seul 15 s après le lancement.',
   [('Carrousel ouvert',v0(True),['En-tête : 62 px sur CHAQUE page, avec classement défilant et défi du mois','Carrousel : ~150 px de carte masqués, 8 fenêtres, glisser ou flèches','Deux entrées pour la même chose : ouverture automatique ET pastille « Aujourd’hui »']),
    ('Carrousel fermé',v0(False),['L’en-tête reste (c’est lui le « gros bandeau noir »)','Reste de la carte visible : ~44 % de la hauteur de l’écran'])]),
 ('A · Horizon Widget / widget compact (proposition de ChatGPT)', 'Petite carte flottante sur la carte, une info à la fois, réduction en pastille.',
   [('Ouvert',va(True),['Carte de 246 × ~100 px, une seule info, glisser pour la suivante','Logo discret dans la carte ; réduire ⌄ et personnaliser ⋯ sont dans la carte','En-tête noir supprimé : 62 px rendus à la carte']),
    ('Réduit',va(False),['La pastille « Aujourd’hui · 24,8 km » (celle qui existe déjà)','40 px de haut ; ne gêne ni la recherche ni les boutons'])]),
 ('B · Tableau de bord rétractable', 'Un bandeau très fin au repos, qui se déplie en tableau.',
   [('Déplié',vb(True),['Panneau de ~290 px en haut : défi, classement, dernière sortie, coach, prochain événement','Il POUSSE la recherche et les boutons vers le bas ou les recouvre','Réunit des infos qui ont déjà leur page (Calendrier, Équipe, Moi)']),
    ('Replié',vb(False),['Bandeau de 34 px : trois chiffres sur une ligne','Remplace l’en-tête noir (62 px → 34 px), mais reste permanent','Texte dense : peu lisible en gants, soleil ou texte agrandi'])]),
 ('C · Carte immersive', 'Aucun carrousel permanent : un bouton bronze ouvre un panneau.',
   [('Panneau ouvert',vc(True),['Panneau du bas : 5 lignes, chacune ouvre sa page','Cache ~330 px de carte tant qu’il est ouvert','Le défi du mois et le classement ne se voient plus sans toucher']),
    ('Bouton seul',vc(False),['Carte la plus libre : 48 px de bouton, rien d’autre','Un nouvel utilisateur ne devine pas ce que contient le bouton','Le défi du mois (voulu par seb le 10/12 « en haut sur toutes les pages ») disparaît de la vue'])]),
 ('D · « Aujourd’hui », la phrase qui s’ouvre (contre-proposition de Claude)', 'Une seule pastille remplace en-tête + carrousel + pastille : elle s’ouvre en 3 lignes qui MÈNENT aux pages (pas de copie).',
   [('Ouvert (3 lignes)',vd(True),['3 lignes max : séance du jour, défi du mois + place, semaine en km','Chaque ligne est un raccourci vers sa page : rien n’est recopié','Ouvert seul 4 s au lancement (1 fois par jour), puis il se replie ; se replie aussi quand on touche la carte']),
    ('Replié (par défaut)',vd(False),['C’est la pastille « Aujourd’hui » déjà publiée : zéro apprentissage','Une phrase utile ou rien (déjà codé : src/todayBanner.js)','Pas de carrousel : tout reste visible, lisible, atteignable au pouce'])]),
]
def build():
    h=''
    for title,sub,cells in rows:
        h+=f'<h2>{title}</h2><div class="legend">{sub}</div><div class="grid">'+''.join(cell(t,'',p,b) for t,p,b in cells)+'</div>'
    return h
if __name__=='__main__':
    html=gen.page('<div class="rep">'+open('/tmp/work/carrousel_intro.html').read()+build()+open('/tmp/work/carrousel_outro.html').read()+'</div>')
    html=html.replace('</style>',gen2.CSS2+CSS3+'body{max-width:none}</style>')
    html=html.replace('<title>Étude accueil MTB Explorer : Horizon Bronze</title>','<title>Carrousel MTB Explorer : comparatif de 4 propositions</title>')
    import re
    html=re.sub(r'<script>.*?</script>','',html,flags=re.S)
    open('/tmp/work/site/carrousel.html','w').write(html); print(len(html))
