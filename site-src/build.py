#!/usr/bin/env python3
"""Génère le nouveau site vitrine MTB Explorer (pages statiques, aucune dépendance).

Usage :
  python3 build.py --out /tmp/apercu                       # aperçu (liens relatifs, noindex)
  python3 build.py --out . --base https://mtbexplorer.fr --cname mtbexplorer.fr   # mise en ligne officielle

--base    : adresse publique (canonical, og:url, sitemap, robots). Défaut = adresse GitHub Pages actuelle.
--cname   : écrit le fichier CNAME (à n'utiliser qu'une fois le domaine acheté et pointé par seb).
--preview : ajoute <meta robots noindex> (aperçu seulement).
--no-price: masque les prix (si seb ne veut plus les afficher avant l'ouverture des achats).
Ne touche jamais aux dossiers existants (faq/, assistance/, mentions-legales/, confidentialite/, conditions/, app/, tutoriels/...).
"""
import argparse, os, shutil, html

ap = argparse.ArgumentParser()
ap.add_argument('--out', required=True)
ap.add_argument('--base', default='https://mtb-explorer.github.io/mtb-explorer-cartes')
ap.add_argument('--cname')
ap.add_argument('--preview', action='store_true')
ap.add_argument('--no-price', action='store_true', default=True)  # prix masqués tant que la vente n'est pas ouverte (décision seb 01/01)
ap.add_argument('--legacy-base', default='', help="préfixe absolu des pages existantes (aperçu hors du dépôt)")
A = ap.parse_args()
BASE = A.base.rstrip('/')
HERE = os.path.dirname(os.path.abspath(__file__))
EMAIL = 'MTBExplorer13@gmail.com'  # adresse publique déjà validée (legal/editeur.js)

# Pages dont le contenu existe déjà (ancien style) : liens relatifs, ou absolus en aperçu.
def L(p):
    return (A.legacy_base.rstrip('/') + '/' + p) if A.legacy_base else '{R}' + p

NAV = [('fonctions', 'Fonctions'), ('pro', 'Gratuit et Pro'), ('telecharger', 'Télécharger'), ('faq-site', 'Questions'), ('contact', 'Contact'), ('compte', 'Mon compte')]

CSS = r"""
:root{--bg:#111416;--bg2:#15191C;--card:#1A1F23;--card2:#22292E;--line:#2B3338;--text:#EEF0F1;--muted:#A3ABB1;--bronze:#D8AD70;--bronze2:#E9C994;--r:18px;--max:1120px}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--text);font:17px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Inter,Roboto,Helvetica,Arial,sans-serif;-webkit-font-smoothing:antialiased}
img{max-width:100%;display:block}a{color:var(--bronze2)}
.wrap{max-width:var(--max);margin:0 auto;padding:0 22px}
.skip{position:absolute;left:-999px}.skip:focus{left:10px;top:10px;background:var(--bronze);color:#111;padding:8px 12px;border-radius:8px;z-index:99}
:focus-visible{outline:2px solid var(--bronze2);outline-offset:3px;border-radius:6px}
.top{position:sticky;top:0;z-index:20;background:rgba(17,20,22,.88);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
.top .wrap{display:flex;align-items:center;justify-content:space-between;height:64px;gap:14px}
.brand img{height:38px;width:auto}
.top nav{display:flex;gap:24px;font-size:15px}
.top nav a{color:var(--muted);text-decoration:none;padding:6px 0;border-bottom:2px solid transparent}
.top nav a:hover,.top nav a[aria-current]{color:var(--text);border-bottom-color:var(--bronze)}
.cta{padding:9px 16px;border-radius:999px;background:var(--bronze);color:#17120C;font-weight:700;text-decoration:none;font-size:15px;white-space:nowrap}
.burger{display:none;background:none;border:1px solid var(--line);color:var(--text);border-radius:10px;padding:8px 12px;font-size:15px}
@media(max-width:900px){.top nav{display:none;position:absolute;top:64px;left:0;right:0;background:var(--bg);border-bottom:1px solid var(--line);flex-direction:column;gap:0;padding:8px 22px 16px}.top nav.open{display:flex}.top nav a{padding:13px 0;border-bottom:1px solid var(--line);font-size:17px}.burger{display:block}.top .cta{display:none}}
.hero{position:relative;overflow:hidden;border-bottom:1px solid var(--line);background:radial-gradient(ellipse at 80% 20%,#2a2219 0%,transparent 55%),var(--bg)}
.hero .wrap{display:grid;grid-template-columns:1.15fr .85fr;gap:40px;align-items:center;padding-top:76px;padding-bottom:76px}
.eyebrow{font-size:13px;letter-spacing:.16em;text-transform:uppercase;color:var(--bronze);font-weight:700}
h1{font-size:clamp(38px,5.6vw,64px);line-height:1.05;margin:14px 0 18px;letter-spacing:-.015em}
h1 em{font-style:normal;color:var(--bronze)}
.lead{font-size:19px;color:#D3D8DB;max-width:560px;margin:0 0 28px}
.btns{display:flex;flex-wrap:wrap;gap:12px}
.btn{display:inline-flex;align-items:center;gap:10px;padding:14px 22px;border-radius:14px;font-weight:700;text-decoration:none;font-size:16px;border:1px solid transparent}
.btn.primary{background:var(--bronze);color:#17120C}.btn.primary:hover{background:var(--bronze2)}
.btn.ghost{border-color:var(--line);background:var(--card);color:var(--text)}.btn.ghost:hover{border-color:var(--bronze)}
.btn[aria-disabled=true]{opacity:.55;cursor:default;pointer-events:none}
.note{font-size:14px;color:var(--muted);margin-top:14px}
.phone{width:min(290px,76vw);border-radius:38px;padding:9px;background:#07090A;border:1px solid #39424A;box-shadow:0 30px 80px rgba(0,0,0,.6)}
.phone img{border-radius:30px;width:100%;height:auto;aspect-ratio:393/846;object-fit:cover;background:#0c0f11}
.phone.sm{width:min(250px,70vw)}
.hero .phone{justify-self:center}
@media(max-width:860px){.hero .wrap{grid-template-columns:1fr;padding-top:44px;padding-bottom:56px;gap:36px}.lead{font-size:17px}}
section{padding:84px 0}section.alt{background:var(--bg2);border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
h2{font-size:clamp(28px,3.6vw,42px);line-height:1.15;margin:10px 0 14px;letter-spacing:-.01em}
.sub{color:var(--muted);font-size:18px;max-width:720px;margin:0 0 40px}
.center{text-align:center}.center .sub{margin-left:auto;margin-right:auto}
.tag{font-size:13px;letter-spacing:.14em;text-transform:uppercase;color:var(--bronze);font-weight:700}
.chips{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.chip{background:var(--card);border:1px solid var(--line);border-radius:var(--r);padding:20px}
.chip b{display:block;font-size:17px;margin-bottom:4px}.chip span{color:var(--muted);font-size:15px}
@media(max-width:900px){.chips{grid-template-columns:repeat(2,1fr)}}@media(max-width:520px){.chips{grid-template-columns:1fr}}
.feat{display:grid;grid-template-columns:1fr 1fr;gap:56px;align-items:center;padding:44px 0}
.feat+.feat{border-top:1px solid var(--line)}.feat.rev .txt{order:2}.feat .shot{display:flex;justify-content:center}
.feat h3{font-size:clamp(24px,2.8vw,32px);margin:8px 0 12px;line-height:1.2}
.feat p{color:#D3D8DB;margin:0 0 14px}.feat ul{margin:0;padding:0;list-style:none}
.feat li{padding:7px 0 7px 26px;position:relative;color:#D3D8DB}
.feat li::before{content:"";position:absolute;left:2px;top:15px;width:9px;height:9px;border-radius:50%;background:var(--bronze)}
@media(max-width:820px){.feat{grid-template-columns:1fr;gap:28px}.feat.rev .txt{order:0}}
.badge{display:inline-block;font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;border-radius:999px;padding:3px 10px;margin-left:8px;vertical-align:middle;border:1px solid var(--line);color:var(--muted)}
.badge.pro{border-color:var(--bronze);color:var(--bronze)}
.gallery{display:flex;gap:18px;overflow-x:auto;scroll-snap-type:x mandatory;padding:6px 4px 22px}
.gallery figure{margin:0;flex:0 0 auto;scroll-snap-align:center;text-align:center}
.gallery figcaption{color:var(--muted);font-size:14px;margin-top:10px}
.gallery .phone{width:220px;border-radius:30px;padding:7px}.gallery .phone img{border-radius:24px}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}.grid2{display:grid;grid-template-columns:repeat(2,1fr);gap:18px}
@media(max-width:860px){.grid3,.grid2{grid-template-columns:1fr}}
.card{background:var(--card);border:1px solid var(--line);border-radius:var(--r);padding:24px}
.card h3{margin:0 0 8px;font-size:20px}.card p{margin:0;color:#D3D8DB}
.card .k{font-size:13px;letter-spacing:.12em;text-transform:uppercase;color:var(--bronze);font-weight:700;margin-bottom:6px}
.card.hl{border-color:rgba(216,173,112,.6);background:linear-gradient(180deg,#261f16,#1A1F23)}
.card ul{margin:12px 0 0;padding-left:20px;color:#D3D8DB}.card li{padding:3px 0}.card .btn{margin-top:18px}
.price{font-size:38px;font-weight:800;letter-spacing:-.02em;margin:6px 0 2px}.price small{font-size:16px;font-weight:500;color:var(--muted)}
.table{width:100%;border-collapse:collapse;margin-top:8px}
.table th,.table td{padding:13px 14px;border-bottom:1px solid var(--line);text-align:left;font-size:16px}
.table th{color:var(--muted);font-size:13px;letter-spacing:.1em;text-transform:uppercase}
.table td:nth-child(n+2),.table th:nth-child(n+2){text-align:center;width:120px}
.yes{color:var(--bronze);font-weight:800}.no{color:#5c666d}
.tw{overflow-x:auto}[hidden]{display:none!important}label{display:grid;gap:6px;color:var(--muted);font-size:14px}
details{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px 20px;margin:0 0 12px}
details summary{cursor:pointer;font-weight:700;list-style:none}details summary::-webkit-details-marker{display:none}
details summary::after{content:"+";float:right;color:var(--bronze);font-size:22px;line-height:1}details[open] summary::after{content:"–"}
details p{color:#D3D8DB;margin:10px 0 0}
.pagehead{padding:64px 0 24px;border-bottom:1px solid var(--line);background:radial-gradient(ellipse at 90% 0%,#2a2219 0%,transparent 55%),var(--bg)}
.pagehead h1{font-size:clamp(34px,4.6vw,52px);margin:10px 0 12px}.pagehead p{color:var(--muted);font-size:18px;max-width:700px;margin:0}
.steps{counter-reset:s;display:grid;gap:14px;margin:0;padding:0;list-style:none}
.steps li{counter-increment:s;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px 18px 16px 62px;position:relative;color:#D3D8DB}
.steps li::before{content:counter(s);position:absolute;left:16px;top:14px;width:32px;height:32px;border-radius:50%;background:var(--bronze);color:#17120C;font-weight:800;display:grid;place-items:center}
.band{background:linear-gradient(135deg,#2a2116,#1A1F23);border:1px solid rgba(216,173,112,.45);border-radius:22px;padding:38px;display:flex;gap:24px;align-items:center;justify-content:space-between;flex-wrap:wrap}
.band h2{margin:0 0 6px;font-size:clamp(24px,3vw,34px)}.band p{margin:0;color:#D3D8DB;max-width:560px}
footer{border-top:1px solid var(--line);padding:48px 0 60px;color:var(--muted);font-size:15px}
footer .cols{display:grid;grid-template-columns:1.3fr 1fr 1fr 1fr;gap:30px}
footer h4{color:var(--text);margin:0 0 10px;font-size:15px}
footer a{color:var(--muted);text-decoration:none;display:block;padding:3px 0}footer a:hover{color:var(--bronze2)}
footer .credits{margin-top:30px;font-size:13px;line-height:1.6}footer .credits a{display:inline;text-decoration:underline}
@media(max-width:860px){footer .cols{grid-template-columns:1fr 1fr}}@media(max-width:520px){footer .cols{grid-template-columns:1fr}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
"""

def head(title, desc, path, og_img='apercu-partage.jpg', noindex=False):
    canon = f'{BASE}/{path}'
    robots = '<meta name="robots" content="noindex,nofollow">\n' if (A.preview or noindex) else ''
    return f'''<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="theme-color" content="#111416">
{robots}<link rel="canonical" href="{canon}">
<link rel="icon" href="{{R}}site/img/logo.png"><link rel="apple-touch-icon" href="{{R}}app/icone-180.png">
<meta property="og:type" content="website"><meta property="og:locale" content="fr_FR">
<meta property="og:site_name" content="MTB Explorer">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{canon}"><meta property="og:image" content="{BASE}/site/img/{og_img}">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="{{R}}site/style.css?v=2">
</head><body>
<a class="skip" href="#main">Aller au contenu</a>
'''

def header(cur, R):
    links = ''.join(f'<a href="{R}{k}/"{" aria-current=page" if k==cur else ""}>{n}</a>' for k, n in NAV)
    return f'''<header class="top"><div class="wrap">
<a class="brand" href="{R or './'}" aria-label="MTB Explorer, accueil"><img src="{R}site/img/logo-titre.png" alt="MTB Explorer" width="84" height="38"></a>
<nav id="nav" aria-label="Menu principal">{links}</nav>
<a class="cta" href="{R}telecharger/">Télécharger</a>
<button class="burger" aria-expanded="false" aria-controls="nav" onclick="var n=document.getElementById('nav');var o=n.classList.toggle('open');this.setAttribute('aria-expanded',o)">Menu</button>
</div></header>
<main id="main">
'''

def footer(R):
    return f'''</main>
<footer><div class="wrap"><div class="cols">
<div><img src="{R}site/img/logo-titre.png" alt="MTB Explorer" width="84" height="38" style="height:44px;width:auto;margin-bottom:12px"><p style="margin:0">Maîtrise ton terrain.</p></div>
<div><h4>L'appli</h4><a href="{R}fonctions/">Fonctions</a><a href="{R}pro/">Gratuit et Pro</a><a href="{R}telecharger/">Télécharger</a><a href="{R}testeurs/">Devenir testeur</a></div>
<div><h4>Aide</h4><a href="{R}faq-site/">Questions</a><a href="{L('tutoriels/')}">Tutoriels vidéo</a><a href="{L('assistance/')}">Assistance</a><a href="{R}contact/">Contact</a><a href="{L('ajout-lieu/')}">Faire ajouter un lieu</a></div>
<div><h4>Informations</h4><a href="{L('mentions-legales/')}">Mentions légales</a><a href="{L('confidentialite/')}">Confidentialité</a><a href="{L('conditions/')}">Conditions d'utilisation</a><a href="{L('suppression-compte/')}">Supprimer mon compte</a></div>
</div>
<p class="credits">Données cartographiques © <a href="https://www.openstreetmap.org/copyright">les contributeurs d'OpenStreetMap</a>, licence <a href="https://opendatacommons.org/licenses/odbl/1-0/">ODbL 1.0</a>. Relief et altitudes : IGN. Aucune garantie d'exactitude ni de praticabilité des chemins : respecte les accès, les autres usagers et la nature.</p>
</div></footer></body></html>
'''

def phone(img, alt, sm=False, lazy=True):
    return f'<div class="phone{" sm" if sm else ""}"><img src="{{R}}site/img/{img}.jpg" alt="{html.escape(alt)}" width="393" height="846"{" loading=lazy" if lazy else " fetchpriority=high"}></div>'

def feat(tag, h, p, items, img, alt, rev=False, badge=''):
    li = ''.join(f'<li>{i}</li>' for i in items)
    b = f'<span class="badge{" pro" if badge=="Pro" else ""}">{badge}</span>' if badge else ''
    return f'<div class="feat{" rev" if rev else ""}"><div class="txt"><span class="tag">{tag}</span>{b}<h3>{h}</h3><p>{p}</p><ul>{li}</ul></div><div class="shot">{phone(img, alt, True)}</div></div>'

# ---------- Pages ----------
pages = {}

pages['index'] = dict(path='', cur='', title='MTB Explorer · Maîtrise ton terrain.',
 desc="MTB Explorer : les sentiers VTT de France colorés par difficulté, relief 3D, itinéraires, sorties GPS, garage, coach et calendrier des courses. Bêta Android en cours.",
 body=lambda R: f'''
<section class="hero" style="padding:0"><div class="wrap"><div>
<span class="eyebrow">Application VTT · France</span>
<h1>Maîtrise <em>ton terrain.</em></h1>
<p class="lead">Les sentiers de France colorés par difficulté sur un relief 3D, des itinéraires qui suivent les chemins, tes sorties au GPS, ton vélo en 3D avec son entretien, un coach et le calendrier des courses.</p>
<div class="btns"><a class="btn primary" href="{R}telecharger/">Télécharger l'appli</a><a class="btn ghost" href="{R}fonctions/">Découvrir les fonctions</a></div>
<p class="note">Android : bêta en cours, bientôt sur Google Play. iPhone : version web, sur invitation.</p></div>
{phone('explorer',"La carte de MTB Explorer : sentiers en relief autour du massif de l'Étoile, barre Explorer, Activités, Rouler, Garage, Équipe", False, False)}
</div></section>
<section style="padding:44px 0"><div class="wrap"><div class="chips">
<div class="chip"><b>Toute la France</b><span>Sentiers de toutes les régions de France métropolitaine, issus d'OpenStreetMap.</span></div>
<div class="chip"><b>Relief 3D</b><span>Le massif en relief, avec les altitudes de l'IGN.</span></div>
<div class="chip"><b>GPS écran éteint</b><span>La sortie continue téléphone en poche, même sans réseau.</span></div>
<div class="chip"><b>Sans publicité</b><span>Aucune publicité, aucune revente de tes données.</span></div>
</div></div></section>
<section class="alt" id="parcours"><div class="wrap">
<div class="center"><span class="tag">Le parcours du rider</span><h2>De la préparation à la progression</h2><p class="sub">Cinq espaces, un seul fil : prépare, roule, analyse, entretiens ton vélo et roule en bande.</p></div>
<div class="grid3">
<div class="card"><div class="k">Explorer</div><h3>Trouve où rouler</h3><p>Carte des sentiers par difficulté, bike parks, pumptracks, météo, calendrier des événements.</p></div>
<div class="card"><div class="k">Activités</div><h3>Analyse tes sorties</h3><p>Résumé de la semaine, historique, import Strava, Komoot, GPX et Garmin, défis.</p></div>
<div class="card"><div class="k">Rouler</div><h3>Enregistre</h3><p>Un bouton, le GPS continue écran éteint, la sortie s'arrête seule après 30 minutes sans bouger.</p></div>
<div class="card"><div class="k">Garage</div><h3>Ton vélo en 3D</h3><p>Catalogue de plus de 120 marques, jauges d'entretien, réglages de suspension de départ.</p></div>
<div class="card"><div class="k">Équipe</div><h3>Roule en bande</h3><p>Amis, Team, Pisteur et Pilote pour les entraînements en groupe et en DH.</p></div>
<div class="card hl"><div class="k">Coach</div><h3>Progresse</h3><p>BMX, pumptrack, DH, enduro, XC, VTTAE et randonnée : séances adaptées à tes sorties.</p></div>
</div></div></section>
<section><div class="wrap"><div class="center"><span class="tag">Écrans</span><h2>Un aperçu de l'appli</h2><p class="sub">Fais glisser pour en voir plus.</p></div>
<div class="gallery">
<figure>{phone('explorer','La carte',False)}<figcaption>Explorer</figcaption></figure>
<figure>{phone('activites','Résumé de la semaine',False)}<figcaption>Activités</figcaption></figure>
<figure>{phone('historique','Sorties passées',False)}<figcaption>Historique</figcaption></figure>
<figure>{phone('coach','Conseils du coach',False)}<figcaption>Coach</figcaption></figure>
<figure>{phone('garage','Garage et vélo en 3D',False)}<figcaption>Garage</figcaption></figure>
<figure>{phone('reglages','Réglages de suspension',False)}<figcaption>Réglages de suspension</figcaption></figure>
</div></div></section>
<section class="alt"><div class="wrap"><div class="grid2">
<div class="card hl"><div class="k">Bêta</div><h3>L'essentiel est ouvert</h3><p>Pendant la bêta, tout est ouvert. Plus tard, certaines fonctions avancées seront réservées à l'abonnement facultatif MTB Explorer Pro.</p><a class="btn ghost" href="{R}pro/">Voir gratuit et Pro</a></div>
<div class="card"><div class="k">Vie privée</div><h3>Rien ne part sans ton accord</h3><p>Tes sorties, vélos et entretiens restent sur ton téléphone. Seul ce que tu choisis de partager quitte l'appareil, et seuls tes amis acceptés le voient.</p><a class="btn ghost" href="{L('confidentialite/')}">Politique de confidentialité</a></div>
</div></div></section>
<section><div class="wrap"><div class="band"><div><h2>Rejoins la bêta Android</h2><p>Teste l'appli avant tout le monde et aide à l'améliorer : tes retours comptent.</p></div><a class="btn primary" href="{R}testeurs/">Devenir testeur</a></div></div></section>
''')

pages['fonctions'] = dict(path='fonctions/', cur='fonctions', title='Fonctions · MTB Explorer',
 desc="Carte, itinéraires, sorties GPS, garage 3D, coach, calendrier, défis, amis et Team : tout ce que fait MTB Explorer.",
 body=lambda R: f'''
<div class="pagehead"><div class="wrap"><span class="tag">Fonctions</span><h1>Tout ce qu'il faut pour rouler</h1><p>De la préparation de la sortie au réglage des suspensions, pour le XC, l'enduro, la DH, le VTTAE, le BMX et le pumptrack.</p></div></div>
<section style="padding-top:30px"><div class="wrap">
{feat('Carte','Trouve où rouler','Chaque chemin est coloré selon sa difficulté : vert, bleu, rouge, noir. Les pistes DFCI et forestières sont en blanc.',["Fonds plan, topo ou satellite, relief 3D réglable.","Bike parks, pumptracks, clubs de BMX et zones enduro cliquables, avec un lien vers leur site officiel.","Une loupe pour retrouver un lieu, une ville ou un réglage.","Avis de la communauté sur la difficulté des pistes."],'explorer','Carte des sentiers en relief',badge='Gratuit')}
{feat('Itinéraires','Prépare ta boucle','Pose tes points sur la carte : le tracé suit les chemins et affiche son profil d\'altitude.',["« Préparer ma sortie » propose des boucles par discipline, niveau et distance.","Les montées trop raides pour être roulées ressortent en orange, avec un avertissement « à pousser ».","Export et import GPX vers ton compteur ou un ami."],'explorer','Préparer ma sortie',True,'Gratuit')}
{feat('Sorties','Enregistre chaque sortie','Un bouton et c\'est parti. Le GPS continue écran éteint, et la sortie s\'arrête seule après 30 minutes sans bouger.',["Tracé coloré selon l'allure ou la pente, survol 3D de la sortie.","Portions chronométrées reconnues dans toutes tes sorties, avec ton meilleur temps.","Reprends ton historique : archive Strava, fichiers Komoot et GPX, montre Garmin."],'historique','Historique des sorties',badge='Gratuit')}
{feat('Garage','Ton vélo en 3D, entretenu à temps','Choisis ta marque et ton modèle dans un catalogue de plus de 120 marques : ton vélo apparaît en 3D avec son équipement d\'origine.',["Jauges d'entretien selon tes heures et tes kilomètres, d'après les intervalles des fabricants.","Carnet d'entretien exportable.","Deux vélos inclus ; plus de vélos et réglages de suspension avec Pro."],'garage','Garage avec vélo en 3D',True,'Gratuit + Pro')}
{feat('Réglages','Suspensions : un point de départ fiable','Réglages de départ tirés des tableaux des fabricants (FOX, RockShox, Öhlins, Marzocchi) selon ton poids.',["Étape par étape : fourche, amortisseur, SAG, pression.","Tes réglages à côté de ceux du fabricant.","Dépannage au bord du sentier, utilisable sans réseau."],'reglages','Réglages de suspension',badge='Pro')}
{feat('Coach','Un coach qui connaît ta discipline','BMX, pumptrack, DH, enduro, XC, randonnée et VTTAE : conseils, séances et programme qui s\'adaptent à tes sorties.',["Séances au club de BMX ou au pumptrack le plus proche.","Catégories d'âge pour le BMX dès 9 ans, sans exercices risqués pour les plus jeunes.","Cardio et zones, bien-être et récupération gratuits ; coach complet avec Pro."],'coach','Conseils du coach',True,'Gratuit + Pro')}
{feat('Calendrier et défis','Ne rate plus une course','Courses FFC, randonnées VTT des clubs et manifestations, filtrées par discipline et par région, mises à jour chaque lundi.',["Un défi de la semaine pour tout le monde, calculé avec le GPS de tes sorties.","Des coupes à gagner en roulant, bronze, argent, or et légende, dans ta vitrine."],'activites','Résumé et défis',badge='Gratuit')}
{feat('Amis et Team','Roule en bande','Publie ta sortie : seuls tes amis acceptés la voient et la commentent.',["Départ et arrivée masquables pour protéger ton domicile.","Team pour les entraînements en groupe et en DH : le Pisteur chronomètre et filme les passages, le Pilote enregistre ses essais (Team Pro)."],'explorer','Équipe',True,'Gratuit + Pro')}
</div></section>
<section class="alt"><div class="wrap"><div class="band"><div><h2>Prêt à rouler ?</h2><p>Découvre comment obtenir l'appli.</p></div><a class="btn primary" href="{R}telecharger/">Télécharger</a></div></div></section>
''')

def _price():
    if A.no_price:
        return '<p class="note">Les tarifs seront communiqués avant l\'ouverture de l\'abonnement.</p>'
    return '''<div class="grid2" style="margin-top:28px"><div class="card"><div class="k">Mensuel</div><div class="price">5,99 €<small> / mois</small></div><p>Abonnement mensuel facultatif.</p></div>
<div class="card hl"><div class="k">Annuel</div><div class="price">49,99 €<small> / an</small></div><p>L'abonnement le plus avantageux.</p></div></div>
<p class="note">Tarifs prévus. L'abonnement n'est pas encore ouvert : pendant la bêta, tout est ouvert.</p>'''

def _row(n, f, p):
    c = lambda v: '<span class="yes" aria-label="inclus">✓</span>' if v else '<span class="no" aria-label="non inclus">–</span>'
    return f'<tr><td>{n}</td><td>{c(f)}</td><td>{c(p)}</td></tr>'

pages['pro'] = dict(path='pro/', cur='pro', title='Gratuit et Pro · MTB Explorer',
 desc="Ce qui est gratuit dans MTB Explorer et ce que réserve l'abonnement facultatif Pro.",
 body=lambda R: f'''
<div class="pagehead"><div class="wrap"><span class="tag">Gratuit et Pro</span><h1>L'essentiel gratuit, le Pro en plus</h1><p>MTB Explorer a deux formules : gratuit, et Pro, un abonnement facultatif pour les fonctions avancées. Pendant la bêta, tout est ouvert.</p></div></div>
<section style="padding-top:40px"><div class="wrap">
<div class="grid2"><div class="card"><div class="k">Gratuit</div><h3>Pour rouler et suivre tes sorties</h3><p>Carte, enregistrement illimité, garage, calendrier, météo, bien-être et amis, sans publicité.</p></div>
<div class="card hl"><div class="k">Pro</div><h3>Pour progresser et t'organiser</h3><p>Coach complet, Team Pro, cartes hors ligne, réglages de suspension, pistes populaires techniques et sorties mythiques.</p></div></div>
{_price()}
<div class="tw" style="margin-top:36px"><table class="table"><thead><tr><th>Fonction</th><th>Gratuit</th><th>Pro</th></tr></thead><tbody>
{_row('Carte des sentiers, relief 3D, bike parks, pumptracks',1,1)}
{_row('Itinéraires, export et import GPX',1,1)}
{_row('Enregistrement des sorties et historique',1,1)}
{_row('Import Strava (archive), Komoot, GPX, Garmin',1,1)}
{_row('Cardio et zones, sections chronométrées en solo',1,1)}
{_row('Bien-être et récupération',1,1)}
{_row('Météo',1,1)}
{_row('Calendrier des événements, défis, coupes',1,1)}
{_row('Amis et fil de sorties',1,1)}
{_row('Garage : 2 vélos, 3D, jauges d\'entretien',1,1)}
{_row('Garage : plus de 2 vélos',0,1)}
{_row('Réglages de suspension',0,1)}
{_row('Coach complet et conseils liés',0,1)}
{_row('Team Pro (Pisteur, Pilote, calendrier d\'équipe)',0,1)}
{_row('Cartes hors ligne',0,1)}
{_row('Pistes populaires techniques, sorties mythiques',0,1)}
</tbody></table></div>
<p class="note">Liste susceptible d'évoluer avant l'ouverture de l'abonnement. Conditions de vente détaillées publiées avec l'ouverture.</p>
</div></section>
<section class="alt"><div class="wrap"><div class="band"><div><h2>Commence par la bêta</h2><p>Tout est ouvert pendant la bêta Android.</p></div><a class="btn primary" href="{R}testeurs/">Devenir testeur</a></div></div></section>
''')

pages['telecharger'] = dict(path='telecharger/', cur='telecharger', title='Télécharger · MTB Explorer',
 desc="Obtenir MTB Explorer : bêta Android, version web pour iPhone.",
 body=lambda R: f'''
<div class="pagehead"><div class="wrap"><span class="tag">Télécharger</span><h1>Prêt à rouler ?</h1><p>L'appli est en phase de test. Elle arrive bientôt sur Google Play, puis sur l'App Store.</p></div></div>
<section style="padding-top:40px"><div class="wrap"><div class="grid3">
<div class="card hl"><div class="k">Android</div><h3>Google Play</h3><p>En test fermé pour l'instant. Rejoins la bêta pour l'installer. La fiche publique sera liée ici dès l'ouverture à tous.</p><a class="btn primary" href="{R}testeurs/">Rejoindre la bêta</a></div>
<div class="card"><div class="k">iPhone</div><h3>Version web</h3><p>Dans Safari, pour les testeurs invités. À installer sur l'écran d'accueil depuis le bouton Partager. Attention : le GPS se coupe écran verrouillé.</p><a class="btn ghost" href="{L('app/')}">Ouvrir la version web</a></div>
<div class="card"><div class="k">Aide</div><h3>Besoin d'un coup de main ?</h3><p>Tutoriels, questions fréquentes et assistance.</p><a class="btn ghost" href="{R}faq-site/">Questions fréquentes</a></div>
</div></div></section>
''')

FAQ = [
 ("MTB Explorer existe-t-il sur iPhone ?", "Pas encore sur l'App Store. En attendant, une version web tourne dans Safari, réservée pour l'instant aux testeurs invités. Tu te connectes avec le même compte que sur Android."),
 ("Faut-il du réseau pour enregistrer une sortie ?", "Non. Le GPS fonctionne sans réseau et la sortie est enregistrée sur le téléphone. Il faut en revanche Internet pour charger la carte, le relief, les itinéraires et le calendrier."),
 ("Puis-je reprendre mes sorties Strava, Komoot ou Garmin ?", "Oui. L'archive Strava et les fichiers GPX de Komoot s'importent d'un coup, sans doublons. Une montre Garmin se relie une fois, ensuite chaque sortie arrive toute seule."),
 ("D'où viennent les cartes et les sentiers ?", "Des données libres OpenStreetMap, avec le relief et les altitudes de l'IGN. Une correction faite sur OpenStreetMap arrive dans l'appli à la mise à jour suivante des cartes."),
 ("Qui voit mes sorties ?", "Personne par défaut. Une sortie ne quitte le téléphone que si tu la partages ou la publies, et seuls tes amis acceptés la voient."),
 ("L'appli est-elle gratuite ?", "L'essentiel est gratuit. Un abonnement facultatif, MTB Explorer Pro, est prévu pour certaines fonctions avancées. Pendant la bêta, tout est ouvert."),
 ("Quelles disciplines sont prises en charge ?", "XC, enduro, DH, VTTAE, BMX, pumptrack, randonnée et sorties en famille."),
]

pages['faq-site'] = dict(path='faq-site/', cur='faq-site', title='Questions fréquentes · MTB Explorer',
 desc="Les réponses aux questions les plus courantes sur MTB Explorer.",
 body=lambda R: f'''
<div class="pagehead"><div class="wrap"><span class="tag">Questions</span><h1>Questions fréquentes</h1><p>Les réponses essentielles. Les 78 questions détaillées, avec recherche, sont sur la page complète.</p></div></div>
<section style="padding-top:40px"><div class="wrap" style="max-width:820px">
{''.join(f'<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q,a in FAQ)}
<p style="margin-top:26px"><a class="btn ghost" href="{L('faq/')}">Toutes les questions (recherche)</a> <a class="btn ghost" href="{R}contact/">Écrire à l'équipe</a></p>
</div></section>
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{",".join('{"@type":"Question","name":'+__import__("json").dumps(q,ensure_ascii=False)+',"acceptedAnswer":{"@type":"Answer","text":'+__import__("json").dumps(a,ensure_ascii=False)+'}}' for q,a in FAQ)}]}}</script>
''')

pages['contact'] = dict(path='contact/', cur='contact', title='Contact · MTB Explorer',
 desc="Contacter l'équipe MTB Explorer : assistance, suggestion de lieu, demande de données.",
 body=lambda R: f'''
<div class="pagehead"><div class="wrap"><span class="tag">Contact</span><h1>Une question ? Écris-nous</h1><p>Précise ton téléphone (modèle, Android ou iPhone) et ce qui se passe. Réponse en général sous quelques jours.</p></div></div>
<section style="padding-top:40px"><div class="wrap"><div class="grid3">
<div class="card hl"><div class="k">E-mail</div><h3>Assistance</h3><p><a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
<div class="card"><div class="k">Carte</div><h3>Un club ou un lieu manque ?</h3><p>Demande son ajout.</p><a class="btn ghost" href="{L('ajout-lieu/')}">Faire ajouter un lieu</a></div>
<div class="card"><div class="k">Données</div><h3>Compte et vie privée</h3><p>Supprimer ton compte ou consulter la politique de confidentialité.</p><a class="btn ghost" href="{L('suppression-compte/')}">Supprimer mon compte</a></div>
</div></div></section>
''')

pages['testeurs'] = dict(path='testeurs/', cur='', title='Devenir testeur · MTB Explorer',
 desc="Rejoins la bêta Android de MTB Explorer et aide à améliorer l'appli.",
 body=lambda R: f'''
<div class="pagehead"><div class="wrap"><span class="tag">Bêta</span><h1>Deviens testeur</h1><p>L'appli est en test fermé sur Android, places limitées. Tes retours, même critiques, sont précieux.</p></div></div>
<section style="padding-top:40px"><div class="wrap" style="max-width:820px">
<ol class="steps">
<li><b>Inscris-toi</b> avec le formulaire de la bêta, en indiquant l'adresse Gmail de ton téléphone Android.</li>
<li><b>Rejoins le groupe de test</b> : ton adresse sert uniquement à te donner accès à l'appli.</li>
<li><b>Installe l'appli</b> depuis Google Play grâce au lien de participation, puis roule et dis-nous ce qui va ou non.</li>
</ol>
<p style="margin-top:26px"><a class="btn primary" href="{L('inscription/')}">Ouvrir le formulaire d'inscription</a></p>
<p class="note">Tu as déjà ton accès ? <a href="{L('testeur/')}">Page d'installation des testeurs</a>. Sur iPhone : version web sur invitation, demande-la dans le formulaire.</p>
</div></section>
''')


pages['compte'] = dict(path='compte/', cur='compte', title='Mon compte · MTB Explorer', noindex=True,
 desc="Connecte-toi avec ton compte MTB Explorer : le site reconnaît ton abonnement Pro, comme sur ton téléphone.",
 body=lambda R: f'''
<div class="pagehead"><div class="wrap"><span class="tag">Mon compte</span><h1>Un seul compte, partout</h1><p>Utilise le même compte que dans l'appli. Pendant la bêta, l'accès est réservé aux testeurs inscrits. Ensuite, le site reconnaît ton abonnement : Pro = tout est ouvert, sinon version gratuite, comme sur ton téléphone.</p></div></div>
<section style="padding-top:40px"><div class="wrap" style="max-width:560px">
<div id="out" class="card hl"><h3>Se connecter</h3>
<form id="f" style="display:grid;gap:12px;margin-top:14px">
<label>Adresse e-mail<input id="em" type="email" autocomplete="username" required style="width:100%;padding:12px;border-radius:10px;border:1px solid var(--line);background:var(--bg);color:var(--text);font-size:16px"></label>
<label>Mot de passe<input id="pw" type="password" autocomplete="current-password" required style="width:100%;padding:12px;border-radius:10px;border:1px solid var(--line);background:var(--bg);color:var(--text);font-size:16px"></label>
<button class="btn primary" type="submit" style="justify-content:center;cursor:pointer">Se connecter</button>
<button class="btn ghost" type="button" id="signup" style="justify-content:center;cursor:pointer">Créer mon compte</button>
<button class="btn ghost" type="button" id="reset" style="justify-content:center;cursor:pointer">Mot de passe oublié</button>
<p id="msg" role="status" class="note" style="margin:0"></p></form>
<p class="note">Pas encore de compte ? Saisis ton e-mail, choisis un mot de passe et clique sur « Créer mon compte » : tu utiliseras les mêmes identifiants dans l'appli. Ton mot de passe n'est jamais stocké par le site.</p></div>
<div id="in" class="card hl" hidden><div class="k">Connecté</div><h3 id="who"></h3>
<p id="st">Vérification de ton abonnement…</p>
<div class="btns" style="margin-top:18px"><a id="open" class="btn primary" href="{L('app/')}">Ouvrir l'application</a><a id="join" class="btn primary" href="{R}testeurs/" hidden>Devenir testeur</a><button class="btn ghost" id="bye" style="cursor:pointer">Se déconnecter</button></div></div>
</div></section>
<script>window.MTBE_PRO_API="https://mtbe-pro-status.sdebarberin.workers.dev";</script>
<script type="module" src="{R}site/compte.js"></script>
''')

def render(name, pg):
    depth = 0 if pg['path'] == '' else 1
    R = '' if depth == 0 else '../'
    out = head(pg['title'], pg['desc'], pg['path'], noindex=pg.get('noindex', False)).replace('{R}', R)
    out += header(pg['cur'], R) + pg['body'](R) + footer(R)
    out = out.replace('{R}', R)
    d = os.path.join(A.out, pg['path'])
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(out)

for k, pg in pages.items():
    render(k, pg)

# Ressources
os.makedirs(os.path.join(A.out, 'site', 'img'), exist_ok=True)
open(os.path.join(A.out, 'site', 'style.css'), 'w').write(CSS.strip() + '\n')
shutil.copy(os.path.join(HERE, 'compte.js'), os.path.join(A.out, 'site', 'compte.js'))
for f in os.listdir(os.path.join(HERE, 'img')):
    shutil.copy(os.path.join(HERE, 'img', f), os.path.join(A.out, 'site', 'img', f))
# Image de partage : reprise de l'existante si présente (dépôt), sinon aucune
old = os.path.join(HERE, '..', 'site', 'img', 'apercu-partage.jpg')
if os.path.exists(old) and os.path.abspath(os.path.dirname(old)) != os.path.abspath(os.path.join(A.out, 'site', 'img')):
    shutil.copy(old, os.path.join(A.out, 'site', 'img', 'apercu-partage.jpg'))

if not A.preview:
    urls = [pg['path'] for pg in pages.values() if pg['path'] not in ('testeurs/','compte/')] + ['']
    extra = ['faq/', 'tutoriels/', 'assistance/', 'confidentialite/', 'conditions/', 'mentions-legales/', 'suppression-compte/']
    allu = sorted(set(urls)) + extra
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'<url><loc>{BASE}/{u}</loc></url>\n' for u in allu) + '</urlset>\n'
    open(os.path.join(A.out, 'sitemap.xml'), 'w').write(sm)
    open(os.path.join(A.out, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nDisallow: /app/\nDisallow: /testeur/\nSitemap: {BASE}/sitemap.xml\n')
    if A.cname:
        open(os.path.join(A.out, 'CNAME'), 'w').write(A.cname.strip() + '\n')
print('OK', A.out, list(pages))
