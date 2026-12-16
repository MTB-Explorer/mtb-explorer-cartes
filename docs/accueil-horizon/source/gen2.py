import sys; sys.path.insert(0,'/tmp/work')
import gen
from gen import ic, status
gen.IC.update({'pause':'M8 5v14M16 5v14','play':'M7 5l12 7-12 7z','alert':'M12 3l10 18H2zM12 10v5M12 18v.5','drop':'M12 3s6 7 6 11a6 6 0 0 1-12 0c0-4 6-11 6-11z','check':'M5 12l5 5 9-10','stop':'M6 6h12v12H6z','dl':'M12 4v11M7 11l5 5 5-5M5 20h14','pin':'M12 21s7-6 7-11a7 7 0 1 0-14 0c0 5 7 11 7 11zM12 12a2 2 0 1 0 0-4 2 2 0 0 0 0 4z'})
CSS2='''
.t-sun{--acc:#6B4928;--onacc:#FFFFFF;--hi:#6B4928;--sf:rgba(255,255,255,.97);--sf2:#EEF0F2;--bd:#4A5058;--tx:#000;--mu:#30353B;--bar:#FFFFFF;--glow:rgba(107,73,40,.35)}
.t-sun .nav div,.t-sun .nav .ride{color:#30353B}.t-sun .nav div.on{color:#6B4928}.t-sun .gest{background:#fff}.t-sun .gest i{background:#4A5058}
.t-sun{--fs:1.3}.t-sun .nav div{font-size:11.5px}.t-sun .nav .ride i{margin-top:-24px}
.ph[data-fix]{}
.nav .ride.med i .tm{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;background:rgba(14,10,6,.58);color:#F6ECDF;font-weight:800;font-size:13px;font-variant-numeric:tabular-nums;letter-spacing:-.2px}
.nav .ride.med.pz i{border-style:dashed;animation:none}.nav .ride.med.act i{animation:p 2.2s ease-out 3}
.nav .ride.med.pz i .tm{font-size:20px}
.nav .ride.med .dot{position:absolute;right:-2px;top:-24px;width:12px;height:12px;border-radius:6px;background:#FFB020;border:2px solid var(--bar);z-index:3}
.rb{position:absolute;left:10px;right:10px;top:36px;height:52px;border-radius:26px;background:var(--sf);border:1px solid var(--bd);display:flex;align-items:center;gap:9px;padding:0 6px 0 14px;z-index:11;box-shadow:0 2px 8px #0008;font-size:calc(13.5px*var(--fs));font-variant-numeric:tabular-nums}
.rb .d{width:11px;height:11px;border-radius:6px;background:#E8202A;flex:0 0 auto}.rb.pz .d{background:#FFB020}
.rb b{font-weight:800;color:var(--tx)}.rb .mu{color:var(--mu);font-size:calc(12px*var(--fs))}.rb .sp{flex:1}
.rb .rbtn{width:40px;height:40px;border-radius:20px;background:var(--sf2);border:1px solid var(--bd);display:flex;align-items:center;justify-content:center;color:var(--tx);flex:0 0 auto}
.rb .rbtn.go{background:var(--acc);color:var(--onacc);border-color:var(--acc)}
.sheet{position:absolute;left:0;right:0;bottom:78px;background:var(--sf);border-top:1px solid var(--bd);border-radius:22px 22px 0 0;padding:8px 14px 12px;z-index:20;box-shadow:0 -6px 20px #000a;font-size:calc(13px*var(--fs))}
.sheet:before{content:"";display:block;width:40px;height:4px;border-radius:2px;background:var(--bd);margin:0 auto 8px}
.sheet h4{font-size:calc(16px*var(--fs));margin:0 0 6px;color:var(--tx)}.sheet .sec{font-size:calc(11px*var(--fs));text-transform:uppercase;letter-spacing:.6px;color:var(--mu);margin:8px 0 5px}
.sheet .btn2{display:flex;align-items:center;justify-content:center;gap:6px;min-height:46px;border-radius:23px;font-weight:800;font-size:calc(14px*var(--fs));padding:0 12px;margin-top:6px}
.btn2.fill{background:var(--acc);color:var(--onacc)}.btn2.out{background:var(--sf2);color:var(--tx);border:1px solid var(--bd);font-weight:700}
.tg{display:inline-flex;align-items:center;gap:5px;min-height:38px;padding:0 12px;border-radius:19px;background:var(--sf2);border:1px solid var(--bd);color:var(--tx);font-size:calc(12.5px*var(--fs));margin:0 5px 6px 0}
.tg.on{background:var(--acc);color:var(--onacc);border-color:var(--acc);font-weight:700}
.tg i{width:9px;height:9px;border-radius:5px;display:inline-block}
.sw6{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}.sw6 div{border:1px solid var(--bd);border-radius:12px;height:62px;position:relative;overflow:hidden;font-size:calc(11.5px*var(--fs));font-weight:700}
.sw6 div span{position:absolute;left:0;right:0;bottom:0;background:rgba(0,0,0,.62);color:#fff;padding:2px 6px}.sw6 div.on{outline:2.5px solid var(--acc)}
.stat{display:flex;gap:14px;margin:2px 0 4px}.stat div{font-size:calc(11px*var(--fs));color:var(--mu)}.stat b{display:block;font-size:calc(17px*var(--fs));color:var(--tx)}
.pillm{position:absolute;left:50%;transform:translateX(-50%);bottom:100px;z-index:25;background:rgba(14,10,6,.8);color:#F6ECDF;border:1px solid #C99A62;border-radius:18px;padding:7px 14px;font-size:12.5px}
.fadeA{opacity:.35}.fadeB{opacity:0}
.stateh{font-size:12px;color:#9AA1AA}.num{display:inline-block;background:#C99A62;color:#1A120C;border-radius:9px;font-weight:800;font-size:11px;padding:0 6px;margin-right:5px}
'''
def med(state='rest'):
    if state=='rest': cls,inner,lab,dot='','', 'Rouler',''
    elif state=='act': cls,inner,lab,dot=' act','<div class="tm">12:41</div>','En cours',''
    else: cls,inner,lab,dot=' pz','<div class="tm">❚❚</div>','En pause','<b class="dot"></b>'
    return f'<div class="ride med{cls}">{dot}<i><img src="img/medaille.webp" alt="">{inner}</i><span>{lab}</span></div>'
def navbar(state='rest',dim=False):
    h='<div class="nav"'+(' style="opacity:.55"' if dim else '')+'>'
    h+=f'<div class="on">{ic("map",22)}<span>Carte</span></div><div>{ic("calendar",22)}<span>Calendrier</span></div>'+med(state)
    h+=f'<div>{ic("users",22)}<span>Équipe</span></div><div>{ic("user",22)}<span>Moi</span></div></div><div class="gest"><i></i></div>'
    return h
def phone(body,cls='t-bronze',bg=None,fix=False,extra=''):
    st=f' style="background-image:url({bg})"' if bg else ''
    return f'<div class="ph {cls}"{" data-fix=1" if fix else ""}{st}>{status()}{body}{gen.ME if not extra=="noME" else ""}</div>'
SEARCH=f'<div class="search">{ic("search",19)}<span>Chercher un lieu, une piste…</span></div>'
FOND=f'<div class="btn" title="Fond de carte">{ic("layers")}</div>'
def top(search=True,loupe=False):
    return f'<div class="row" style="top:36px">{SEARCH if search else ""}{FOND}</div>' if search else f'<div class="row" style="top:36px"><div class="btn">{ic("search",21)}</div>{FOND}</div>'
def side(): return f'<div class="row" style="top:92px;justify-content:flex-end"><div class="col"><div class="btn txt">3D</div><div class="btn">{ic("sliders",20)}</div></div></div>'
TODAY=f'<span class="chip ac"><b>Aujourd’hui</b> · 1 sortie, 24,8 km {ic("chev",14)}</span>'
def chipsrow(): return f'<div class="ov chips fl" style="left:10px;top:92px;width:230px">{TODAY}</div>'
LOC=lambda s=56: f'<div class="btn" style="width:{s}px;height:{s}px;border-radius:{s//2}px;color:var(--hi)">{ic("locate",26)}</div>'
ZOOM='<div class="ov zoom" style="left:10px;bottom:150px">z 13,8</div>'
def dock(): return f'<div class="dock" style="bottom:90px"><div class="pill out">{ic("route",18)}Itinéraire</div>{LOC()}</div>'

def s_open():
    ui=f'<div class="row" style="top:36px"><div class="search">{ic("search",19)}<span>Chercher un lieu, une piste…</span></div>{FOND}</div><div style="opacity:.4">{side()}</div>'
    return phone(ui+f'<div class="dock" style="bottom:90px;opacity:0"><div class="pill out">Itinéraire</div></div><div class="pillm">Toucher pour passer</div>'+navbar('rest'),bg='img/anim3.jpg',fix=True,extra='noME')
def s_rest(): return phone(top()+chipsrow().replace('top:92px','top:92px')+side().replace('top:92px','top:92px')+ZOOM+dock()+navbar('rest'))
def s_plan():
    route='<svg style="position:absolute;inset:0;width:100%;height:100%;z-index:5" viewBox="0 0 348 728"><path d="M170 420 C150 360 210 330 190 270 S120 220 150 170" stroke="#0E0A06" stroke-width="7" fill="none" stroke-linecap="round" opacity=".7"/><path d="M170 420 C150 360 210 330 190 270 S120 220 150 170" stroke="#E8C08A" stroke-width="4" fill="none" stroke-linecap="round"/><circle cx="170" cy="420" r="8" fill="#fff" stroke="#C99A62" stroke-width="3"/><circle cx="190" cy="270" r="6" fill="#E8C08A" stroke="#0E0A06" stroke-width="2"/><circle cx="150" cy="170" r="8" fill="#C99A62" stroke="#fff" stroke-width="3"/></svg>'
    prof='<svg width="100%" height="44" viewBox="0 0 300 44" preserveAspectRatio="none"><path d="M0 40 C40 38 60 20 100 24 S160 6 200 14 S270 4 300 8 L300 44 L0 44z" fill="rgba(201,154,98,.25)"/><path d="M0 40 C40 38 60 20 100 24 S160 6 200 14 S270 4 300 8" stroke="#C99A62" stroke-width="2" fill="none"/></svg>'
    sheet=f'<div class="sheet"><h4>Ton itinéraire</h4><div class="stat"><div><b>12,4 km</b>distance</div><div><b>420 m</b>montée</div><div><b>1 h 40</b>durée</div></div>{prof}<div class="btn2 fill">{ic("route",18)}Démarrer cet itinéraire</div><div style="display:flex;gap:8px"><div class="btn2 out" style="flex:1">Garder l’itinéraire</div><div class="btn2 out" style="flex:1">{ic("chev",16)}Plus</div></div></div>'
    return phone(top(False)+side()+route+sheet+navbar('rest'))
def s_filtres():
    tg=lambda t,c=None,on=0: f'<span class="tg{" on" if on else ""}">'+(f'<i style="background:{c}"></i>' if c else '')+f'{t}</span>'
    sheet=f'''<div class="sheet"><h4>Filtres</h4><div class="sec">Lieux à afficher</div>{tg('Eau','#1E90FF',1)}{tg('Parkings','#B9A48C',1)}{tg('Refuges','#E8C08A',1)}{tg('Bike parks','#2ECC40',1)}{tg('Points de vue','#B9A48C')}{tg('Magasins vélo','#B9A48C')}
<div class="sec">Chemins</div>{tg('Difficulté',None,1)}{tg('Type de chemin')}{tg('Les plus roulés')}
<div class="sec">Affichage</div>{tg('Relief : Normal',None,1)}{tg('Indicateur de zoom',None,1)}{tg('Noms des pistes')}
<div class="btn2 fill">Voir sur la carte</div></div>'''
    return phone(top()+side()+sheet+navbar('rest'))
def s_fond():
    sw=lambda n,bg,on=0: f'<div class="{"on" if on else ""}" style="background:{bg}"><span>{n}</span></div>'
    sheet=f'''<div class="sheet"><h4>Fond de carte</h4><div class="sw6">{sw('Sombre','linear-gradient(135deg,#0C0C0C,#2a2118)',1)}{sw('Clair','linear-gradient(135deg,#e9e6df,#cfd8c8)')}{sw('Topo','linear-gradient(135deg,#d9d2b6,#a9c08f)')}{sw('Satellite','linear-gradient(135deg,#2c3a22,#55603a)')}{sw('VTT','linear-gradient(135deg,#2a2d2a,#6a5a3a)')}{sw('IGN','linear-gradient(135deg,#c7c2a8,#8aa07a)')}</div>
<div class="sec">Hors ligne</div><div class="btn2 out">{ic("dl",18)}Télécharger cette zone</div></div>'''
    return phone(top()+side()+sheet+navbar('rest'))
def ride_ui(paused=False,sunny=False):
    rb=f'<div class="rb {"pz" if paused else ""}"><i class="d"></i><span style="white-space:nowrap"><b>{"En pause" if paused else "12:41"}</b> <span class="mu">· 4,2 km{"" if (paused or sunny) else " · 11,8 km/h"}</span></span><span class="sp"></span><div class="rbtn {"go" if paused else ""}">{ic("play" if paused else "pause",20)}</div><div class="rbtn">{ic("stop",18)}</div></div>'
    rows=f'<div class="row" style="top:96px;justify-content:flex-end"><div class="col"><div class="btn">{ic("search",21)}</div><div class="btn">{FOND.split(">",1)[1].rsplit("<",1)[0] if False else ic("layers")}</div><div class="btn txt">3D</div><div class="btn">{ic("sliders",20)}</div></div></div>'
    water=f'<div class="chip" style="position:absolute;left:84px;bottom:100px;z-index:12">{ic("drop",15)}1,2 km</div>'
    d=f'<div class="dock" style="bottom:90px"><div class="pill out" style="border-color:#E8202A;color:var(--tx)">{ic("alert",18,2,"#E8202A")}Signaler</div>{LOC()}</div>'
    track='<svg style="position:absolute;inset:0;width:100%;height:100%;z-index:4" viewBox="0 0 348 728"><path d="M40 600 C90 560 100 500 140 470 S170 430 172 420" stroke="#0E0A06" stroke-width="7" fill="none" stroke-linecap="round" opacity=".7"/><path d="M40 600 C90 560 100 500 140 470 S170 430 172 420" stroke="#E8C08A" stroke-width="4" fill="none" stroke-linecap="round"/></svg>'
    return rb+rows+track+d
def s_ride(): return phone(ride_ui()+navbar('act'))
def s_pause(): return phone(ride_ui(True)+navbar('pz'))
def s_left(): return phone(top()+chipsrow()+side()+ZOOM+dock()+navbar('rest'),'t-bronze lefty',fix=True)
def s_sun(): return phone(ride_ui(False,True)+navbar('act'),'t-sun',fix=True)

def cell(n,title,sub,html,bul):
    return f'<div class="cell"><h3><span class="num">{n}</span>{title}</h3><div class="cap" style="margin:0 0 8px">{sub}</div>{html}<div class="cap"><ul>{"".join(f"<li>{x}</li>" for x in bul)}</ul></div></div>'
cells=''.join([
 cell(1,'Ouverture','Image du vol à ~2,8 s',s_open(),['La carte est déjà là et répond : un toucher passe l’animation','Les boutons arrivent un à un (ici : barre et Fond visibles, le reste encore invisible)']),
 cell(2,'Carte au repos','Barre de recherche, Fond de carte, Filtres',s_rest(),['Barre = recherche seulement ; Fond de carte = type de carte seulement ; Filtres = ce qui s’affiche','Rouler = médaille montagne ; Itinéraire en contour ; Me localiser en bas']),
 cell(3,'Préparer un itinéraire','La recherche se réduit en loupe',s_plan(),['Une action principale : « Démarrer cet itinéraire »','« Enregistrer » est renommé « Garder l’itinéraire » (ne pas confondre avec enregistrer une sortie) ; le reste dans « Plus »']),
 cell(4,'Filtres','Ce qui s’affiche sur la carte',s_filtres(),['Lieux, Chemins (couleurs), Affichage : les onglets existants, regroupés','Aucun doublon avec Fond de carte']),
 cell('4 bis','Fond de carte','Le type de carte, rien d’autre',s_fond(),['Les 6 fonds actuels + « Hors ligne » (télécharger la zone)','Aperçus schématiques ici ; les vrais fonds dans l’appli']),
 cell(5,'Sortie en cours','Médaille « En cours » + chrono',s_ride(),['Bandeau : chrono, km, vitesse, Pause, Terminer (déjà en place, 44/56 px)','Raccourcis utiles gardés : Signaler un problème, eau la plus proche, Me localiser','Itinéraire masqué pendant la sortie ; la médaille rouvre la sortie']),
 cell(6,'Sortie en pause','Médaille « En pause »',s_pause(),['Pause = mot + pictogramme ❚❚ + anneau en pointillé (pas la couleur seule)','Le bouton Pause devient Reprendre en bronze plein']),
 cell(7,'Mode gaucher','Tout est inversé sauf la barre du bas',s_left(),['Boutons de droite à gauche, Me localiser à gauche, Itinéraire à droite','Bandeau Aujourd’hui à droite pour ne pas chevaucher la colonne']),
 cell(8,'Plein soleil','Sortie en cours, fond blanc, texte ×1,3',s_sun(),['Le plein soleil n’existe que PENDANT une sortie (réglage actuel) : pas de « carte au repos » en plein soleil','Texte noir, accent bronze assombri #6B4928 (8:1 sur blanc), dangers rouge foncé'])])
JS2='''
const $=s=>[...document.querySelectorAll(s)];
function setX(x){$('.ph').forEach(p=>{if(!p.hasAttribute('data-fix'))p.classList.toggle('xl',x)});$('[data-x]').forEach(b=>b.classList.toggle('on',(b.dataset.x==='xl')===x))}
function setT(t){$('.ph').forEach(p=>{if(!p.hasAttribute('data-fix')){p.classList.remove('t-bronze','t-orange');p.classList.add(t)}});$('[data-t]').forEach(b=>b.classList.toggle('on',b.dataset.t===t))}
$('[data-x]').forEach(b=>b.onclick=()=>setX(b.dataset.x==='xl'));$('[data-t]').forEach(b=>b.onclick=()=>setT(b.dataset.t));
'''
if __name__=='__main__':
    tb='<div class="bar"><label>Couleur :</label><button data-t="t-bronze" class="on">Bronze Horizon</button><button data-t="t-orange">Orange actuel</button><label>Texte :</label><button data-x="n" class="on">Normal</button><button data-x="xl">Très grand</button></div>'
    body=f'<h2 id="convergence">Maquette de convergence : Horizon Bronze B (8 états)</h2><p>Mêmes dimensions et même fond de carte que l’étude (sauf l’ouverture, image du vol). Les états 7 et 8 sont figés (gaucher, plein soleil) ; les boutons agissent sur les autres.</p>{tb}<div class="grid">{cells}</div>'
    open('/tmp/work/site/convergence_body.html','w').write(body)
    open('/tmp/work/site/convergence_css.css','w').write(CSS2)
    print(len(body))
