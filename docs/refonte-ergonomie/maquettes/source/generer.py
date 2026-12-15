"""Génère les maquettes statiques : python3 generer.py  (sortie dans le dossier parent).
Aucun service externe. Données fictives. Dimensions identiques : 360 x 740."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from lib import page, ic
from screens import SCREENS, OPT, CAPS

OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
KEY = {'sub': 'sub_'}

def screen_html(o, key):
    fn = OPT[o][KEY.get(key, key)]
    return fn()

def cell(o, key, title):
    return f'<div class="cell"><h3>{title}</h3>{screen_html(o, key)}<div class="cap"><b>{OPT[o]["name"]} —</b> {CAPS[o][key if key in CAPS[o] else ("team_free" if key=="team_free" else key)]}</div></div>'

SUMMARY = {
 1: dict(pro=['Nav stable, apprentissage presque nul', 'Carte toujours au centre (cœur actuel du produit)', 'Coût et risque faibles, livrable par étapes', 'Pas de refonte des écrans internes'],
         con=['Plus » devient un fourre-tout (7 entrées)', 'Pas de vraie page d’accueil, Coach/Team restent à 2 appuis', 'Ne résout pas « quoi faire maintenant ? »'],
         cx='Faible à moyenne : ~8 à 12 jours', perf='Neutre. Un peu mieux : moins de fenêtres empilées. Aucune nouvelle animation.', bat='Neutre.'),
 2: dict(pro=['Chaque contexte a un sens clair', 'Bon pour les pratiquants qui font surtout une chose (compét., entraînement)', 'Compétition mise en avant pour Team Premium'],
         con=['5 onglets dont 4 « contextes » : la frontière est floue (où est le calendrier ? le garage ? Amis ?)', 'Une fonction peut se trouver dans 2 contextes (duplications)', 'Rouler est un contexte, pas une action : plus d’appuis pour démarrer depuis la carte', '4 pages d’accueil à concevoir et à tester'],
         cx='Moyenne à élevée : ~15 à 22 jours', perf='4 pages d’accueil = 4 écrans à charger paresseusement (déjà le cas pour les écrans actuels).', bat='Neutre.'),
 3: dict(pro=['Un seul chemin pour rouler, toujours au même endroit', 'Vraie page d’accueil utile : « prêt à rouler ? » (vélo, carte hors ligne, batterie, sécurité)', 'Suit le parcours Découvrir → Préparer → Régler → Rouler → Analyser → Progresser', 'Équipe regroupe Team, Amis et Fil (aujourd’hui éclatés)', 'Cockpit noir : économie OLED, gros boutons, gants'],
         con=['Changement le plus visible pour les utilisateurs actuels (2 onglets déplacés)', 'Calendrier n’est plus un onglet (vue de la carte) : à valider', 'Page Aujourd’hui à alimenter (données déjà disponibles, pas de nouveau serveur)', 'Le plus long à construire'],
         cx='Élevée : ~25 à 35 jours (par lots : voir feuille de route)', perf='Aujourd’hui = 1 écran léger sans WebView (la carte n’est plus la page de départ → ~1 chargement de WebView évité au lancement si l’utilisateur ne va pas à la carte).', bat='Positif : cockpit noir + pas de rotation/carte active pendant la sortie par défaut ; page d’accueil sans animation continue.'),
}

def option_block(o):
    s = SUMMARY[o]
    li = lambda xs: ''.join(f'<li>{x}</li>' for x in xs)
    return (f'<h2>Organisation {o} — « {OPT[o]["name"]} » <span class="mu">({OPT[o]["sub"]})</span></h2>'
            f'<div class="nav3"><div class="card" style="flex:1;min-width:260px"><h3 class="ok">Avantages</h3><ul style="margin-left:16px">{li(s["pro"])}</ul></div>'
            f'<div class="card" style="flex:1;min-width:260px"><h3 class="bad">Inconvénients</h3><ul style="margin-left:16px">{li(s["con"])}</ul></div>'
            f'<div class="card" style="flex:1;min-width:260px"><h3>Effort et impact</h3><p class="sm"><b>Complexité :</b> {s["cx"]}</p><p class="sm"><b>Performance :</b> {s["perf"]}</p><p class="sm"><b>Batterie :</b> {s["bat"]}</p><p class="mu sm">Estimations de conception, pas des mesures.</p></div></div>'
            f'<div class="grid">' + ''.join(cell(o, k, t) for k, t in SCREENS) + '</div>')

INTRO = ('<h1>MTB Explorer — étude de refonte ergonomique</h1><p class="lead">Maquettes statiques (HTML/SVG), mêmes données fictives (rider « Léa M. », Enduro, Team Garlaban) et mêmes dimensions (360 × 740, zones sûres haut 28 px / bas 16 px) pour comparer. '
         'Aucune modification de l’appli. Faites défiler chaque rangée vers la droite. Les badges <span class="pro">PRO</span> reprennent les fonctions Pro actuelles ; aucun prix ni droit n’est modifié.</p>')

TAPS = [
 ('Démarrer une sortie (depuis la carte)', '1 (Enregistrer)', '1', '2 (changer de contexte, puis Démarrer)', '1 (Rouler, depuis n’importe quel onglet)'),
 ('Démarrer une sortie (depuis Garage)', '2', '1', '2', '1'),
 ('Ouvrir la séance du jour du coach', '4 (Carte › Menu › Coach › Programme)', '3 (Plus › Coach)', '2 (S’entraîner)', '0 à 1 (sur Aujourd’hui)'),
 ('Régler mes suspensions', '2 (Garage › Réglages)', '2', '3 (Moi › Garage › Réglages)', '3 (Moi › Garage › Réglages) ; 1 depuis « Prêt à rouler »'),
 ('Inviter quelqu’un dans la team', '4 (Menu › Team › Team Manager › Inviter)', '3 (Plus › Team › Inviter)', '2 (Compétition › Inviter)', '2 (Équipe › Inviter)'),
 ('Revoir mes sorties passées', '2 (Sortie › Sorties passées)', '2 (Sorties)', '2 (Rouler › Dernières sorties)', '3 (Moi › Parcours › Sorties passées)'),
 ('Importer une sortie Garmin', '3 (Paramètres › Connexions › Garmin)', '3', '3', '3 (Moi › Parcours › Import)'),
 ('Signaler un danger en roulant', '2 (Signaler + type)', '1 (Danger) + type', '2', '1 (Danger) + type'),
 ('Télécharger une carte hors ligne', '3 (Menu carte › Hors ligne › zone)', '3', '2', '2 (Carte › Calques › Hors ligne, ou via « Prêt à rouler »)'),
 ('Voir l’événement du week-end', '1 (Calendrier)', '1', '2', '2 (Carte › Événements) ou 0 sur Aujourd’hui'),
]
def taps_table():
    h = '<table class="cmp"><tr><th>Tâche fréquente</th><th>Aujourd’hui</th><th>1 · Terrain</th><th>2 · Contextes</th><th>3 · Cap</th></tr>'
    return h + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in TAPS) + '</table><p class="mu sm">Comptés depuis l’écran de départ le plus courant, appli ouverte. « Aujourd’hui » = relevé dans le code (App.js, MapScreen.js, navigationHub.js, PisteScreen, GarageHub…).</p>'

def current_map():
    return ('<h2>0 · L’appli aujourd’hui (relevé dans le code, branche m003, c5943a7)</h2><div class="card"><p class="sm">Barre du bas (5) : <b>Carte · Sortie · Calendrier · Garage · Paramètres</b>. Menu central « montagne » (uniquement sur la carte) : Coach, Team, Bien-être, Actualités, Publier, Mes amis.</p>'
            '<p class="sm bad">Défaut majeur : en ouvrant Coach, Team, Bien-être, Actualités ou Amis, <b>aucun onglet du bas n’est sélectionné</b> (ces écrans ne sont pas dans la barre) et le menu montagne n’existe que sur la carte : pour passer de Garage à Team, il faut revenir sur Carte, ouvrir le menu, choisir Team.</p>'
            '<p class="sm">Le carrousel « accueil » est une fenêtre flottante au-dessus de la carte (9 blocs), pas une page. L’onglet nommé « Paramètres » contient aussi « Profil » ; Mes parcours et l’import Garmin sont rangés dans les paramètres.</p></div>')

def build():
    os.makedirs(OUT, exist_ok=True)
    comp = INTRO + current_map() + '<h2>Parcours : nombre d’appuis</h2>' + taps_table() + ''.join(option_block(o) for o in (1, 2, 3))
    open(os.path.join(OUT, 'comparatif.html'), 'w').write(page('MTB Explorer — comparatif refonte', comp))
    names = {1: 'option-1-terrain', 2: 'option-2-contextes', 3: 'option-3-cap'}
    for o, n in names.items():
        open(os.path.join(OUT, n + '.html'), 'w').write(page('MTB Explorer — ' + OPT[o]['name'], INTRO + option_block(o)))
    print('ok', [f for f in os.listdir(OUT) if f.endswith('.html')])

if __name__ == '__main__':
    build()
