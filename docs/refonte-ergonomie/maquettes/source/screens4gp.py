# Organisation 4 « Cap Terrain » (proposition de seb, 16/12/2026), version 2 « grand public » :
# mots de tous les jours, texte 14-16, une action principale par écran, fonctions avancées repliées.
from lib import *
from screens import *

N4 = [('map', 'Carte'), ('calendar', 'Calendrier'), ('rec', 'Rouler'), ('users', 'Équipe'), ('user', 'Moi')]
def n4(a): return nav(N4, a, raised=2)
def P4(body, nv=''): return phone(body, nv, 'gp')
def NP4(body): return phone_nonav(body, 'gp')

def help_line(txt):
    return f'<div class="help">{ic("hand", 18, "#9AA1AA")}<span>{txt}</span></div>'

def strip(open_=False, beginner=False):
    """Bandeau « Aujourd'hui » (rétractable) : n'apparaît que s'il y a quelque chose d'utile."""
    tiles = [('check', 'Avant de partir', '1 chose à voir', '#F5B800'), ('flag', 'Ma séance', '45 min · virages', '#FF6A00'), ('wrench', 'Mon vélo', 'Chaîne à surveiller', '#9AA1AA')]
    short = {'Avant de partir': 'Prêt ?', 'Ma séance': 'Séance', 'Mon vélo': 'Vélo'}
    if not open_:
        t = ''.join(f'<div class="tile" style="min-height:52px;flex-direction:row;gap:6px">{ic(i, 22, c)}<span class="b" style="font-size:14.5px">{short[n]}</span></div>' for i, n, d, c in tiles)
        return f'<div style="position:absolute;left:10px;right:10px;bottom:84px;z-index:11"><div class="tiles" style="margin:0">{t}</div></div>'
    t = ''.join(f'<div class="tile" style="min-height:84px">{ic(i, 24, c)}<span class="b" style="font-size:14.5px">{n}</span><span class="mu">{d}</span></div>' for i, n, d, c in tiles)
    return ('<div style="position:absolute;left:10px;right:10px;bottom:84px;z-index:11"><div class="card" style="background:#181B1Fee;margin:0">'
            f'<div class="row"><span class="b" style="font-size:16px">Aujourd’hui</span><span class="sp"></span><span class="mu">Voir plus</span>{ic("chev", 18, "#9AA1AA")}</div>'
            f'<div class="tiles">{t}</div>{help_line("Pour partir, touche le bouton orange « Rouler ».")}</div></div>')

def dock4():
    return (f'<div class="dock"><div class="btn sec" style="flex:0 0 112px;margin:0;min-height:56px">{ic("route", 22)}Itinéraire</div><div class="sp"></div>'
            f'<div class="btn" style="flex:0 0 140px;margin:0;min-height:56px">{ic("rec", 22, "#121212", 3)}Enregistrer</div></div>')

def level_chip():
    return f'<div class="chip" style="position:absolute;top:64px;left:10px;z-index:10;background:#FF6A00;color:#121212;font-weight:800;border-color:#FF6A00">{ic("mount", 18, "#121212")}Pistes pour mon niveau</div>'

def o4_home():
    return P4(mapsvg(pins=True) + fabs_top() + level_chip() + strip(True) + dock4(), n4(0))

def o4_map():
    body = (mapsvg(route=True) + fabs_top() + level_chip() +
            f'<div class="fab r" style="top:120px;right:10px">{ic("alert", 22, "#F5B800")}</div>' + strip(False) + dock4())
    return P4(body, n4(0))

def mode_seg(sel=0):
    labs = ['Carte', 'Chiffres', 'Écran noir']
    return '<div class="seg">' + ''.join(f'<div class="{"on" if i == sel else ""}">{l}</div>' for i, l in enumerate(labs)) + '</div>'

def o4_menu():  # feuille « Rouler »
    body = (mapsvg(pins=True) + '<div class="sheet" style="top:84px"><div class="row b" style="font-size:18px">Rouler<span class="sp"></span>' + ic('x', 24) + '</div>'
            f'<div class="btn xl" style="margin:8px 0 2px">{ic("rec", 28, "#121212", 3)}Démarrer</div><div class="mu" style="text-align:center">GPS prêt · Vélo : {D["bike"]}</div>'
            '<div class="sec" style="font-size:13px">Pendant la sortie, je veux voir</div>' + mode_seg(0) +
            '<div class="list">' + listrow('route', 'Suivre un itinéraire', 'Un parcours que j’ai préparé') + listrow('helmet', 'Session pilote', 'S’entraîner avec des temps par section', '', pro()) + '</div>'
            '<div class="card row" style="min-height:48px">' + ic('check', 20, '#F5B800') + '<span class="b">Avant de partir : 1 chose à voir</span><span class="sp"></span>' + ic('chev', 18, '#9AA1AA') + '</div>'
            + help_line('Tu peux aussi toucher « Enregistrer » sur la carte pour partir tout de suite.') + '</div>')
    return P4(body, n4(2))

SEG_MOI = lambda sel: '<div class="seg">' + ''.join(f'<div class="{"on" if x == sel else ""}">{x}</div>' for x in ['Coach', 'Garage', 'Sorties', 'Réglages']) + '</div>'

def o4_sub():  # Moi › Sorties
    return P4(f'<div class="pad">{topbar("", "Moi", avatar())}{SEG_MOI("Sorties")}<div class="list">' + listrow('ride', 'Mes sorties passées', '42 sorties · par vélo ou par massif') + listrow('route', 'Mes itinéraires', '8 enregistrés') + listrow('layers', 'Importer depuis ma montre', 'Garmin, fichier GPX, Santé') + listrow('star', 'Mes trophées et défis', '') + listrow('users', 'Mes amis', '12 amis') + '</div></div>', n4(4))

def cockpit_head(sel):
    return f'<div class="row" style="padding:2px 0"><span class="ok b" style="font-size:16px">● En cours</span><span class="sp"></span><span class="mu">GPS ok</span></div><div class="mu" style="margin-top:2px">Afficher :</div>{mode_seg(sel)}'

def rb():  # trois gros boutons avec un mot
    def b(i, t, st, ico='#fff'):
        return f'<div class="btn xl" style="flex:1;margin:0;min-height:84px;flex-direction:column;gap:2px;font-size:15px;{st}">{ic(i, 30, ico)}{t}</div>'
    return ('<div class="dock" style="z-index:5">' + b('pause', 'Pause', 'background:#23272D;color:#F4F5F6', '#F4F5F6') + b('alert', 'Danger', 'background:#F5B800;color:#121212', '#121212') + b('stop', 'Terminer', 'background:#E5484D;color:#fff') + '</div>')

def o4_ride():
    body = (mapsvg(route=True, pins=False) + '<div style="position:absolute;top:0;left:0;right:0;background:#0F1113f2;padding:4px 12px 6px;z-index:10">' + cockpit_head(0) +
            '<div class="big" style="font-size:44px;text-align:center;font-variant-numeric:tabular-nums">1:12:08</div></div>'
            '<div style="position:absolute;top:196px;left:10px;right:10px;display:flex;gap:6px;z-index:10">' + stat('14,2', 'km') + stat('480', 'montée (m)') + stat('11,8', 'km/h') + '</div>' + rb())
    return NP4(body)

def o4_ride_stats():
    return NP4('<div class="pad" style="padding-top:2px">' + cockpit_head(1) + '<div class="big" style="font-size:68px;text-align:center;margin:2px 0;font-variant-numeric:tabular-nums">1:12:08</div>'
               '<div class="tiles">' + stat('14,2', 'kilomètres') + stat('480', 'montée (m)') + '</div><div class="tiles">' + stat('11,8', 'km/h') + stat('142', 'battements/min', '#E5484D') + '</div></div>' + rb())

def o4_ride_min():
    return NP4('<div style="position:absolute;inset:0;background:#000"></div><div class="pad" style="position:relative;z-index:2;color:#bbb"><div class="row"><span class="mu">Écran noir · touche l’écran pour le réveiller</span></div>'
               '<div class="big" style="font-size:76px;text-align:center;margin-top:90px;color:#ddd;font-variant-numeric:tabular-nums">1:12</div><div class="mu" style="text-align:center;font-size:17px">14,2 km · montée 480 m</div>'
               '<svg width="100%" height="110" viewBox="0 0 300 120" style="margin-top:26px"><polyline points="10,100 60,70 110,80 160,40 210,55 270,15" fill="none" stroke="#777" stroke-width="3"/></svg></div>' + rb())

def o4_garage():
    body = (f'<div class="pad">{topbar("", "Moi", avatar())}{SEG_MOI("Garage")}'
            f'<div class="card" style="text-align:center">{bikesvg(210, 86)}<div class="b" style="font-size:17px">{D["bike"]}</div>'
            f'<div class="warn b" style="margin-top:4px">Presque prêt : 1 chose à vérifier</div><div class="mu">La chaîne sera bientôt à changer.</div></div>'
            '<div class="list">' + listrow('wrench', 'Entretien', 'Ce qui s’use, expliqué simplement') + listrow('sliders', 'Réglages des suspensions', 'Pression et réglages pour ton poids', '', pro())
            + '<div>' + ic('gear', 22, '#9AA1AA') + '<span style="flex:1"><span class="t">Détails techniques</span><br><span class="d">Usure en %, heures, pressions : pour les passionnés</span></span>' + ic('chev', 18, '#9AA1AA') + '</div></div>'
            + help_line('Pas besoin d’être mécanicien : on te dit quand agir.') + '</div>')
    return P4(body, n4(4))

def o4_coach():
    body = (f'<div class="pad">{topbar("", "Moi", avatar())}{SEG_MOI("Coach")}'
            f'<div class="card or"><div class="row"><span class="mu">Ta séance du jour</span><span class="sp"></span>{pro()}</div><div class="b" style="font-size:19px;margin:2px 0">Mieux prendre les virages</div><div class="mu">45 minutes · quand tu veux aujourd’hui</div>'
            '<div class="step"><i>1</i><span>Échauffement · 10 min</span></div><div class="step"><i>2</i><span>Exercices de virage · 25 min</span></div><div class="step"><i>3</i><span>Étirements · 10 min</span></div>'
            f'<div class="btn" style="margin-bottom:0">{ic("flag", 22, "#121212")}Commencer la séance</div></div>'
            '<div class="list">' + listrow('star', 'Pourquoi cette séance ?', 'Ton point faible : les virages serrés') + listrow('heart', 'Ma progression', '8 semaines') + listrow('moon', 'Étirements du jour', '8 min · gratuit') + '</div></div>')
    return P4(body, n4(4))

def amis_list():
    return '<div class="sec" style="font-size:13px">Rouler entre amis · gratuit</div><div class="list">' + listrow('chat', 'Discussion', '3 nouveaux messages') + listrow('calendar', 'Nos sorties', 'Samedi : Rando du Garlaban, 3 amis y vont') + listrow('plus', 'Inviter un ami', 'Par pseudo ou e-mail') + '</div>'

def o4_team(pro_on):
    head = f'<div class="pad">{topbar("", "Équipe", pro() if pro_on else "")}<div class="seg"><div class="on">Team</div><div>Amis</div><div>Fil</div></div>'
    head += f'<div class="card" style="margin:4px 0"><div class="b">{D["team"]} · 6 personnes</div><div style="margin-top:6px;display:flex;gap:6px">' + ''.join(f'<span class="avatar" style="width:32px;height:32px;font-size:13px">{n}</span>' for n in 'TLIHSN') + '<span class="mu" style="align-self:center;margin-left:4px">Tom, Léa, Inès…</span></div></div>'
    if pro_on:
        head += ('<div class="sec" style="font-size:13px">Rouler entre amis · gratuit</div><div class="tiles">' + ''.join(f'<div class="tile" style="padding:8px 4px;text-align:center;flex:1">{ic(i, 24)}<div class="b sm">{t}</div></div>' for i, t in [('chat', 'Discussion'), ('calendar', 'Nos sorties'), ('plus', 'Inviter')]) + '</div>'
                 '<div class="sec" style="font-size:13px">Compétition et performance · Premium</div>')
        grp = [('Chronométrer', [('timer', 'Pisteur'), ('helmet', 'Pilote'), ('mount', 'Trackwall')]), ('Analyser', [('video', 'Vidéo'), ('timer', 'Chronos team')]), ('Suivre', [('users', 'En direct'), ('flag', 'Compétitions'), ('alert', 'Alertes')])]
        for t, items in grp:
            head += f'<div class="card gd" style="padding:6px 10px"><span class="b">{t}</span> ' + ''.join(f'<span class="chip" style="min-height:36px">{ic(i, 16, "#D4AF37")}{n}</span>' for i, n in items) + '</div>'
        head += help_line('Pisteur : la personne qui chronomètre au bord de la piste. Pilote : celui qui roule.')
    else:
        head += amis_list() + '<div class="sec" style="font-size:13px">Compétition et performance</div>' + lock_card('Pour les équipes qui s’entraînent et courent', 'Chronomètre par secteur, vidéo comparée, suivi en direct, alertes de piste.', 'Tout le reste de ta team reste gratuit.')
    return P4(head + '</div>', n4(3))

def o4_terrain():
    body = (f'<div class="pad">{topbar(ic("back", 22), "État du terrain")}<div class="seg"><div class="on">Près de moi</div><div>Alertes team ' + pro() + '</div></div>'
            '<div class="card" style="padding:0;position:relative;height:150px;overflow:hidden">' + mapsvg(pins=True) + '</div>'
            '<div class="list">' + listrow('alert', 'Arbre tombé · sentier du Pilon', 'Signalé il y a 2 h · 3 confirmations') + listrow('drop', 'Boue · descente de la Gineste', 'Signalé hier') + listrow('alert', 'Battue en cours · Garlaban', 'Jusqu’à 16 h') + '</div>'
            '<div class="btn">' + ic('alert', 22, '#121212') + 'Signaler un problème</div></div>')
    return P4(body, n4(0))

def o4_calendar():
    return P4(f'<div class="pad">{topbar("", "Calendrier")}<div class="mu" style="margin:-2px 2px 4px">Courses, randos et sorties près de chez toi. Touche un jour pour le voir.</div>{cal_body().replace('<div><span class="chip on">Toutes', '<div style="white-space:nowrap;overflow:hidden"><span class="chip on">Toutes').replace('<div><span class="chip on">Partout', '<div style="white-space:nowrap;overflow:hidden"><span class="chip on">Partout')}</div>', n4(1))

def o4_settings():
    rows = [('user', 'Mon compte', 'Abonnement : gratuit'), ('hand', 'Confort et lisibilité', 'Taille du texte, gants, main gauche, animations'), ('map', 'Accueil et carte', 'Bandeau « Aujourd’hui », carrousel'), ('shield', 'Sécurité', 'Alerte d’immobilité, Suis-moi'), ('layers', 'Montres et import', 'Garmin, fichiers GPX'), ('flag', 'Aide', 'Tutoriels et questions fréquentes')]
    return P4(f'<div class="pad">{topbar("", "Moi", avatar())}{SEG_MOI("Réglages")}<div class="list">' + ''.join(listrow(i, t, d) for i, t, d in rows) + '</div></div>', n4(4))

def o4_first():  # première visite d'une personne qui découvre le VTT
    body = (mapsvg(pins=True) + fabs_top() +
            '<div style="position:absolute;left:10px;right:10px;bottom:84px;z-index:11"><div class="card" style="background:#181B1Ff2;margin:0"><div class="b" style="font-size:19px">Bienvenue sur MTB Explorer</div>'
            '<div class="mu" style="margin:2px 0 6px">Où as-tu envie de rouler ?</div>'
            f'<div class="btn">{ic("mount", 22, "#121212")}Trouver une piste pour mon niveau</div><div class="btn sec">{ic("route", 22)}Créer mon itinéraire</div>'
            + help_line('Pour enregistrer une sortie, touche le bouton orange « Rouler ».') + '</div></div>')
    return P4(body, n4(0))

def o4_levels():  # boucles prêtes par niveau (fonction « Prépare un itinéraire » existante)
    rows = [('Boucle des Pins', '8 km · 120 m de montée · 40 min', 'Facile', '#2EB872'), ('Les Crêtes douces', '12 km · 260 m de montée · 1 h', 'Facile', '#2EB872'), ('Vallon du Moulin', '15 km · 380 m de montée · 1 h 20', 'Moyen', '#2F80ED')]
    body = (mapsvg(route=True) + fabs_top() + '<div class="sheet" style="top:150px"><div class="row b" style="font-size:18px">Pistes pour mon niveau<span class="sp"></span>' + ic('x', 24) + '</div>'
            '<div><span class="chip on">Je débute</span><span class="chip">Je roule</span><span class="chip">Confirmé</span></div><div class="mu">Facile = vert · Moyen = bleu · Difficile = rouge · Très difficile = noir</div>'
            '<div class="list">' + ''.join(f'<div><span style="flex:1"><span class="t">{n}</span><br><span class="d">{d}</span></span><span class="lvl" style="background:{c}">{l}</span></div>' for n, d, l, c in rows) + '</div>'
            '<div class="btn">Voir sur la carte</div></div>')
    return P4(body, n4(0))

OPT[4] = dict(name='Cap Terrain', sub='Proposition de seb, version grand public', home=o4_home, map=o4_map, menu=o4_menu, sub_=o4_sub, ride=o4_ride, garage=o4_garage, coach=o4_coach,
              team_free=lambda: o4_team(False), team_pro=lambda: o4_team(True), calendar=o4_calendar, settings=o4_settings)
CAPS[4] = dict(
    home='La carte reste l’accueil. « Aujourd’hui » n’apparaît que s’il est utile et dit en mots simples quoi faire. Un nouveau comprend-il ? Oui : le bouton orange « Rouler » est indiqué par écrit.',
    map='« Pistes pour mon niveau » est visible sans chercher ; bandeau replié sur une ligne. Un nouveau comprend-il ? Oui : il sait où toucher pour trouver une piste.',
    menu='« Démarrer » est le seul gros bouton ; le reste est facultatif et expliqué. Un nouveau comprend-il ? Oui : il peut partir sans rien comprendre d’autre.',
    sub='« Sorties » regroupe ce qu’on a fait et importé, en mots courants. Un nouveau comprend-il ? Oui : « Mes sorties passées » se lit tout seul.',
    ride='Trois gros boutons avec un mot (Pause, Danger, Terminer) et le choix d’affichage en clair. Un nouveau comprend-il ? Oui, et ils restent utilisables avec des gants.',
    garage='L’état du vélo tient en une phrase ; la mécanique complète est repliée sous « Détails techniques ». Un nouveau comprend-il ? Oui : « Presque prêt, 1 chose à vérifier ».',
    coach='Une séance, trois étapes, un bouton. Un nouveau comprend-il ? Oui, il sait quoi faire tout de suite ; le « pourquoi » et la progression sont dessous.',
    team_free='Deux blocs séparés : « Rouler entre amis » (gratuit) et « Compétition et performance ». Un nouveau comprend-il ? Oui : un groupe d’amis n’a pas à comprendre les outils de course.',
    team_pro='Outils avancés regroupés par usage (Chronométrer, Analyser, Suivre), Pisteur et Pilote expliqués en une phrase. Aucun outil retiré.',
    calendar='Vrai calendrier conservé, avec une phrase qui dit quoi faire. Un nouveau comprend-il ? Oui : « touche un jour ».',
    settings='« Confort et lisibilité » en mots simples ; réglages avancés dans leurs sections.')
BONUS4 = [('first', 'Première visite : une personne qui découvre', o4_first), ('levels', 'Pistes pour mon niveau', o4_levels), ('ride_stats', 'Pendant la sortie : Chiffres', o4_ride_stats), ('ride_min', 'Pendant la sortie : Écran noir', o4_ride_min), ('terrain', 'État du terrain et alertes', o4_terrain)]
