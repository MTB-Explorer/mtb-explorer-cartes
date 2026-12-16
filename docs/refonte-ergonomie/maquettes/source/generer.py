"""Génère les maquettes statiques : python3 generer.py  (sortie dans le dossier parent).
Aucun service externe. Données fictives. Dimensions identiques : 360 x 740. 4 organisations."""
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__))
from lib import page, ic
from screens import SCREENS, OPT, CAPS
import screens4gp
from screens4gp import BONUS4

OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
KEY = {'sub': 'sub_'}
NAMES = {1: 'option-1-terrain', 2: 'option-2-contextes', 3: 'option-3-cap', 4: 'option-4-cap-terrain'}

def phone_of(o, key):
    return OPT[o][KEY.get(key, key)]()

def cell(o, key, title):
    cap = CAPS[o].get(key, '')
    return (f'<div class="cell" data-org="{o}" data-screen="{key}"><h3>{title} <span class="mu">· {OPT[o]["name"]}</span></h3>{phone_of(o, key)}'
            f'<div class="cap"><b>{OPT[o]["name"]} —</b> {cap}</div></div>')

SUMMARY = {
 1: dict(pro=['Barre stable, apprentissage presque nul', 'Carte toujours au centre', 'Coût et risque faibles, livrable par étapes'],
         con=['« Plus » devient un fourre-tout (7 entrées)', 'Coach/Team restent à 3-4 appuis', 'Garmin passe de 3 à 4 appuis', 'Rouler seulement sur la carte (2 appuis ailleurs)'],
         cx='Faible à moyenne : ~8 à 12 jours', perf='Neutre. Moins de fenêtres empilées.', bat='Neutre.', ios='Entièrement faisable sur le web.'),
 2: dict(pro=['Chaque contexte a un sens clair', 'Séance du jour en 1 appui', 'Compétition mise en avant pour les équipes'],
         con=['Frontières floues (calendrier, garage, amis)', 'Rouler est un onglet : 2 appuis pour démarrer, même depuis la carte', 'Garage et suspensions passent à 2-3 appuis', '4 pages d’accueil à concevoir'],
         cx='Moyenne à élevée : ~15 à 22 jours', perf='Neutre (écrans déjà chargés à la demande).', bat='Neutre.', ios='Entièrement faisable sur le web.'),
 3: dict(pro=['Un seul chemin pour rouler, partout', 'Page « Aujourd’hui » utile (préparation, séance, semaine)', 'Équipe regroupe Team, Amis et Fil', 'Cockpit noir : économie OLED, gros boutons'],
         con=['Remplace le carrousel et contredit « ne pas recréer de page d’accueil »', 'Rouler = 2 appuis avec une préparation affichée', 'Calendrier n’est plus un onglet (week-end : 1 → 2 appuis)', 'Le plus long à construire'],
         cx='Élevée : ~25 à 35 jours (par lots)', perf='Lancement sur une page légère sans carte (gain possible).', bat='Positive : cockpit noir, aucune nouvelle animation.', ios='Faisable ; la ligne « batterie » n’existe pas sur Safari.'),
 4: dict(pro=['Carte immersive conservée comme accueil (décisions du 12/12 respectées)', 'Calendrier conservé en onglet : fidélisation', 'Garage et coach à 1 appui depuis la carte (bandeau)', 'Rouler = bouton central + raccourci « Enregistrer » conservé', 'Affichage de la sortie au choix : Carte, Chiffres, Écran noir', 'Aucun outil Team perdu (Pisteur, Pilote, Trackwall, Vidéo, Direct, Alertes) ; outils d’amis et de compétition séparés', 'Pensée grand public : mots courants, icône + mot, une action principale par écran, « Pistes pour mon niveau »'],
         con=['Deux manières de démarrer (volontaire) : à expliquer en une ligne dans l’écran Rouler', 'Le bandeau ajoute une couche sur la carte : une seule couche à la fois, à tenir', 'Pas de page « préparation » : elle reste repliée', 'Sorties passées et Garmin à 3-4 appuis (Moi › Parcours)'],
         cx='Moyenne à élevée : ~20 à 28 jours (par lots)', perf='Neutre au lancement (la carte reste la page de départ) ; bandeau sans animation.', bat='Positive en sortie (affichages Chiffres et Écran noir) ; neutre ailleurs.', ios='Faisable ; pas de vibration ni de batterie sur Safari : cibles plus grandes plutôt que retour haptique.'),
}

TAPS = [
 ('Démarrer une sortie (depuis la carte)', [('1 (Enregistrer)', 1), ('1', 1), ('2 (Rouler › Démarrer)', 2), ('2 (Rouler › Démarrer)', 2), ('1 (Enregistrer) ou 2 via Rouler', 1)]),
 ('Démarrer une sortie (depuis un autre écran)', [('2 (Sortie › Démarrer)', 2), ('2 (Carte › Rouler)', 2), ('2', 2), ('2', 2), ('2 (1 avec « Démarrage direct »)', 2)]),
 ('Ouvrir la séance du jour du coach', [('3 (Menu › Coach › Programme) ; 1 si le carrousel est ouvert', 3), ('3 (Plus › Coach › Programme)', 3), ('1 (S’entraîner)', 1), ('1 (carte sur Aujourd’hui)', 1), ('1 (bandeau Coach)', 1)]),
 ('Accéder au garage', [('1 (onglet)', 1), ('1', 1), ('2 (Moi › Garage)', 2), ('2 (Moi › Garage)', 2), ('1 (bandeau Garage)', 1)]),
 ('Régler mes suspensions', [('2 (Garage › Réglages)', 2), ('2', 2), ('3 (Moi › Garage › Réglages)', 3), ('3 (2 via Prêt à rouler)', 3), ('2 (Garage › Réglages)', 2)]),
 ('Inviter quelqu’un dans la team (saisie exclue)', [('4 (Menu › Team › Team Manager › Inviter)', 4), ('4', 4), ('3 (Compétition › Manager › Inviter)', 3), ('3 (Équipe › Inviter › Inviter)', 3), ('3', 3)]),
 ('Revoir mes sorties passées', [('2 (Sortie › Sorties passées)', 2), ('2', 2), ('2 (Rouler › Voir tout)', 2), ('3 (Moi › Parcours › Sorties)', 3), ('3 (Moi › Parcours › Sorties)', 3)]),
 ('Relever mes sorties Garmin', [('3 (Paramètres › Connexions › Relever)', 3), ('4', 4), ('3', 3), ('4', 4), ('4', 4)]),
 ('Signaler un danger en roulant', [('2 (Signaler + type)', 2), ('2', 2), ('2', 2), ('2', 2), ('2', 2)]),
 ('Télécharger une 1re carte hors ligne', [('5 (☰ › Hors ligne › Nouvelle › zone › Télécharger)', 5), ('5', 5), ('5', 5), ('5', 5), ('5', 5)]),
 ('Voir l’événement du week-end', [('1 (Calendrier)', 1), ('1', 1), ('2 (Explorer › Événements)', 2), ('2 (Carte › Événements)', 2), ('1 (Calendrier)', 1)]),
]

def totals():
    t = [0] * 5
    for _, cells in TAPS:
        for i, (_, n) in enumerate(cells):
            t[i] += n
    return t

def taps_table():
    heads = ['Tâche', 'Aujourd’hui', '1 · Terrain', '2 · Contextes', '3 · Cap', '4 · Cap Terrain']
    h = '<table class="cmp" id="taps"><tr>' + ''.join(f'<th>{x}</th>' for x in heads) + '</tr>'
    for t, cells in TAPS:
        best = min(n for _, n in cells[1:])
        h += f'<tr><td><b>{t}</b></td>'
        for i, (txt, n) in enumerate(cells):
            cls = ''
            if i > 0:
                cls = ' class="best"' if n == best else (' class="worse"' if n > cells[0][1] else '')
            h += f'<td{cls}>{txt}</td>'
        h += '</tr>'
    h += f'<tr><td><b>Total ({len(TAPS)} tâches)</b></td>' + ''.join(f'<td><b>{x}</b></td>' for x in totals()) + '</tr></table>'
    return h + ('<p class="mu sm">Définition : appuis pour accomplir la tâche, saisie de texte exclue, depuis l’écran de départ le plus courant (la carte ; « Aujourd’hui » pour l’organisation 3). '
                '« Aujourd’hui » est relevé dans le code (App.js, MapScreen.js, navigationHub.js, TeamHome.js, OfflinePanel.js). Vert = meilleur des 4 organisations, orange = plus long qu’aujourd’hui. '
                'Totaux non pondérés par la fréquence (aucune mesure d’usage). Correction du 16/12 : le tableau du 15/12 sous-comptait la carte hors ligne (3 au lieu de 5) et l’invitation dans la team (3 au lieu de 4).</p>')

def summary_block(o):
    s = SUMMARY[o]
    li = lambda xs: ''.join(f'<li>{x}</li>' for x in xs)
    return (f'<div class="card" style="flex:1;min-width:270px"><h3 style="color:#FF6A00;font-size:16px">{o} · {OPT[o]["name"]}</h3><p class="mu sm">{OPT[o]["sub"]}</p>'
            f'<h3 class="ok" style="margin-top:8px">Avantages</h3><ul style="margin-left:16px" class="sm">{li(s["pro"])}</ul><h3 class="bad" style="margin-top:8px">Inconvénients</h3><ul style="margin-left:16px" class="sm">{li(s["con"])}</ul>'
            f'<p class="sm" style="margin-top:8px"><b>Complexité :</b> {s["cx"]}</p><p class="sm"><b>Performance :</b> {s["perf"]}</p><p class="sm"><b>Batterie :</b> {s["bat"]}</p><p class="sm"><b>iPhone (web) :</b> {s["ios"]}</p>'
            f'<p class="mu sm">Estimations de conception, pas des mesures.</p></div>')

INTRO = ('<h1>MTB Explorer — étude de refonte ergonomique</h1><p class="lead">Maquettes statiques (HTML/SVG), mêmes données fictives (« Léa M. », Enduro, Team Garlaban) et mêmes dimensions (360 × 740, zones sûres 28 px haut / 16 px bas). '
         'Aucune modification de l’appli. Les badges <span class="pro">PRO</span> reprennent les fonctions Pro actuelles ; aucun prix ni droit n’est modifié.</p>')

CURRENT = ('<div class="card"><h3>L’appli aujourd’hui (relevé dans le code, branche m003)</h3><p class="sm">Barre : <b>Carte · Sortie · Calendrier · Garage · Paramètres</b>. Menu « montagne » (Coach, Team, Bien-être, Actualités, Publier, Amis) uniquement sur la carte. '
           '<span class="bad">Coach, Team, Bien-être, Actualités et Amis n’ont aucun onglet surligné.</span> Accueil = carrousel flottant de 9 blocs qui s’ouvre après un délai.</p></div>')

CONTROLS = '''<div class="ctl"><div id="orgs"></div><div class="row" style="flex-wrap:wrap;gap:6px">
<select id="scr" aria-label="Écran"></select>
<label class="chip"><input type="checkbox" id="mir"> Main gauche</label>
<label class="chip"><input type="checkbox" id="safe"> Zones sûres</label>
<label class="chip"><input type="checkbox" id="txt"> Texte +15 %</label>
<label class="chip"><input type="checkbox" id="dim"> Plein soleil</label></div></div>'''

JS = '''
const ORGS={1:'1 · Terrain',2:'2 · Contextes',3:'3 · Cap',4:'4 · Cap Terrain'};
const SCR=%SCR%;
const on=new Set([1,2,3,4]);
const orgsEl=document.getElementById('orgs');
for(const k in ORGS){const b=document.createElement('button');b.className='chip on';b.textContent=ORGS[k];b.onclick=()=>{const n=+k;on.has(n)?on.delete(n):on.add(n);b.classList.toggle('on',on.has(n));render()};orgsEl.appendChild(b)}
const sel=document.getElementById('scr');
sel.innerHTML='<option value="*">Tous les écrans (une rangée par écran)</option>'+SCR.map(s=>'<option value="'+s[0]+'">'+s[1]+'</option>').join('');
function render(){const v=sel.value;
 document.querySelectorAll('.row-scr').forEach(r=>{const k=r.dataset.screen;r.style.display=(v==='*'||v===k)?'block':'none';
  r.querySelectorAll('.cell').forEach(c=>c.style.display=on.has(+c.dataset.org)?'block':'none')});
 document.querySelectorAll('.bonus').forEach(r=>r.style.display=(v==='*'&&on.has(4))?'block':'none')}
sel.onchange=render;
const bd=document.body;
for(const [id,cl] of [['mir','mirror'],['safe','safe'],['txt','xl'],['dim','dim']]){document.getElementById(id).onchange=e=>bd.classList.toggle(cl,e.target.checked)}
render();
'''

EXTRA_CSS = '''
.ctl{position:sticky;top:0;z-index:100;background:#0A0B0Df2;padding:8px 0;border-bottom:1px solid #2F343B;margin-bottom:6px}
#orgs{display:flex;gap:6px;flex-wrap:wrap}#orgs .chip{cursor:pointer;color:#F4F5F6;font:inherit}
select{background:#181B1F;color:#F4F5F6;border:1px solid #2F343B;border-radius:10px;min-height:36px;padding:0 8px;font:inherit}
.best{background:#2EB87226}.worse{background:#F5B80026}
.mirror .dock{flex-direction:row-reverse}.mirror .fab.r{right:auto!important;left:10px!important}.mirror .fab.l{left:auto!important;right:10px!important}
.safe .ph:before,.safe .ph:after{content:"";position:absolute;left:0;right:0;z-index:50;pointer-events:none;background:#E5484D44}
.safe .ph:before{top:0;height:28px}.safe .ph:after{bottom:0;height:16px}
.xl .ph .bd{zoom:1.15}
.dim .ph{filter:contrast(1.35) brightness(1.25)}
.row-scr{margin-bottom:8px}
'''

BONUS_CAPS = ['Une personne qui découvre le VTT : un seul geste est proposé (« Trouver une piste pour mon niveau »), le reste attend.', 'Boucles prêtes par niveau (fonction existante « Prépare un itinéraire ») : Facile, Moyen, Difficile, Très difficile, avec distance en kilomètres.', 'Chiffres très gros, sans carte : lisible au soleil et avec des gants.', 'Écran noir (économie OLED) : chrono, distance, D+, tracé ; boutons toujours à portée.', 'Signalements près de moi (gratuit) et alertes de team (Premium) ; signaler en 2 appuis.']

def bonus_cells():
    return ''.join(f'<div class="cell"><h3>{t}</h3>{fn()}<div class="cap"><b>Cap Terrain —</b> {c}</div></div>' for (k, t, fn), c in zip(BONUS4, BONUS_CAPS))

def build():
    os.makedirs(OUT, exist_ok=True)
    rows = ''
    for k, t in SCREENS:
        rows += f'<div class="row-scr" data-screen="{k}"><h2>{t}</h2><div class="grid">' + ''.join(cell(o, k, t) for o in (1, 2, 3, 4)) + '</div></div>'
    bonus = '<div class="bonus"><h2>Compléments de Cap Terrain (affichages de sortie, terrain et alertes)</h2><div class="grid">' + bonus_cells() + '</div></div>'
    scr_json = json.dumps([[k, t] for k, t in SCREENS], ensure_ascii=False)
    body = (INTRO + CONTROLS + '<h2>Aujourd’hui</h2>' + CURRENT + '<h2>Les 4 organisations</h2><div class="nav3">' + ''.join(summary_block(o) for o in (1, 2, 3, 4)) + '</div>'
            '<h2>Parcours : nombre d’appuis</h2>' + taps_table() + '<h2>Écrans côte à côte</h2><p class="lead">Choisissez les organisations et l’écran dans la barre du haut. Options : main gauche (miroir des boutons flottants), zones sûres en rouge, texte +15 %, contraste plein soleil. Faites défiler chaque rangée vers la droite.</p>'
            + rows + bonus + '<script>' + JS.replace('%SCR%', scr_json) + '</script>')
    open(os.path.join(OUT, 'comparatif.html'), 'w').write(page('MTB Explorer — comparatif refonte (4 organisations)', body, EXTRA_CSS))
    for o, n in NAMES.items():
        extra = ('<h2>Compléments</h2><div class="grid">' + bonus_cells() + '</div>') if o == 4 else ''
        grid = '<div class="grid">' + ''.join(cell(o, k, t) for k, t in SCREENS) + '</div>'
        open(os.path.join(OUT, n + '.html'), 'w').write(page('MTB Explorer — ' + OPT[o]['name'], INTRO + f'<div class="nav3">{summary_block(o)}</div>' + grid + extra, EXTRA_CSS))
    print('ok', sorted(f for f in os.listdir(OUT) if f.endswith('.html')), 'totaux', totals())

if __name__ == '__main__':
    build()
