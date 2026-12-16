# Organisation 4 « Cap Terrain » (proposition de seb, 16/12/2026) : barre fixe Carte · Calendrier · ROULER · Équipe · Moi.
from lib import *
from screens import *

N4 = [('map', 'Carte'), ('calendar', 'Calendrier'), ('rec', 'Rouler'), ('users', 'Équipe'), ('user', 'Moi')]
def n4(a): return nav(N4, a, raised=2)

def strip(open_=False):
    """Bandeau rétractable (remplace l'ouverture automatique du carrousel) : Prêt · Coach · Garage."""
    tiles = [('check', 'Prêt', '1 point', '#F5B800'), ('flag', 'Coach', '45 min', '#FF6A00'), ('wrench', 'Garage', 'Chaîne 72 %', '#9AA1AA')]
    t = ''.join(f'<div class="tile" style="min-height:{74 if open_ else 48}px;{"" if open_ else "flex-direction:row;gap:6px"}">{ic(i, 22, c)}<span class="b" style="font-size:13px">{n}</span>{"<span class=mu>"+d+"</span>" if open_ else ""}</div>' for i, n, d, c in tiles)
    if not open_:
        return f'<div style="position:absolute;left:10px;right:10px;bottom:78px;z-index:11"><div class="tiles" style="margin:0">{t}</div></div>'
    return ('<div style="position:absolute;left:10px;right:10px;bottom:78px;z-index:11"><div class="card" style="background:#181B1Fee;margin:0">'
            f'<div class="row"><span class="b">Aujourd’hui</span><span class="sp"></span><span class="mu sm">{D["wx"].split(" · ")[0]} · sentiers secs</span>{ic("chev", 18, "#9AA1AA")}</div>'
            f'<div class="tiles">{t}</div><div class="mu sm">{D["session"]} <span class="pro">PRO</span></div></div></div>')

def dock4():
    return (f'<div class="dock"><div class="btn sec" style="flex:0 0 100px;margin:0;min-height:52px">{ic("route", 20)}Itinéraire</div><div class="sp"></div>'
            f'<div class="btn" style="flex:0 0 132px;margin:0;min-height:52px">{ic("rec", 20, "#121212", 3)}Enregistrer</div></div>')

def o4_home():
    body = mapsvg(pins=True) + fabs_top() + strip(True) + dock4()
    return phone(body, n4(0))

def o4_map():
    body = (mapsvg(route=True) + fabs_top() +
            f'<div class="fab r" style="top:120px;right:10px">{ic("alert", 22, "#F5B800")}</div>'
            f'<div class="chip" style="position:absolute;top:14px;left:66px;z-index:10;background:#181B1Fee;min-height:32px">Zoom 13 · sentiers affichés</div>'
            + strip(False) + dock4())
    return phone(body, n4(0))

def mode_seg(sel=0):
    labs = ['Carte', 'Statistiques', 'Minimal']
    return '<div class="seg">' + ''.join(f'<div class="{"on" if i == sel else ""}">{l}</div>' for i, l in enumerate(labs)) + '</div>'

def o4_menu():  # « menu » = feuille de départ de ROULER
    body = (mapsvg(pins=True) + '<div class="sheet" style="top:96px"><div class="row b">Rouler<span class="sp"></span>' + ic('x', 20) + '</div>'
            f'<div class="btn xl" style="margin:8px 0 4px">{ic("rec", 26, "#121212", 3)}Démarrer</div><div class="mu sm" style="text-align:center">GPS prêt · {D["bike"]}</div>'
            '<div class="sec">Pendant la sortie</div>' + mode_seg(0) +
            f'<div class="tiles"><div class="tile" style="min-height:56px">{ic("route", 20)}Suivre un itinéraire</div><div class="tile" style="min-height:56px">{ic("helmet", 20)}Session pilote</div></div>'
            '<div class="card row" style="min-height:44px">' + ic('check', 18, '#F5B800') + '<span class="sm b">Préparation · 1 point</span><span class="sp"></span><span class="mu sm">voir ▾</span></div>'
            '<div class="note">Démarrer n’attend jamais la préparation. Réglage « Démarrage direct » : 1 appui, sans cette feuille.</div></div>')
    return phone(body, n4(2))

def o4_sub():  # Moi › Parcours
    seg = '<div class="seg"><div>Progrès</div><div>Garage</div><div class="on">Parcours</div><div>Réglages</div></div>'
    return phone(f'<div class="pad">{topbar("", "Moi", avatar())}{seg}<div class="list">' + listrow('ride', 'Sorties passées', '42 sorties · filtres vélo / massif') + listrow('route', 'Mes parcours', '8 enregistrés') + listrow('layers', 'Import et montres', 'Garmin, GPX, Health Connect') + listrow('star', 'Trophées et défis', '') + listrow('users', 'Amis et fil', '12 amis') + '</div></div>', n4(4))

def cockpit_head(sel):
    return f'<div class="row" style="padding:2px 0"><span class="ok b">● En cours</span><span class="sp"></span><span class="mu sm">GPS ok</span></div>{mode_seg(sel)}'

def rb(label_ic):  # trois gros boutons
    return (f'<div class="dock" style="z-index:5"><div class="btn sec xl" style="flex:1;margin:0;min-height:76px">{ic("pause", 30)}</div><div class="btn xl" style="flex:1;margin:0;background:#F5B800;min-height:76px">{ic("alert", 30, "#121212")}</div><div class="btn rd xl" style="flex:1;margin:0;min-height:76px">{ic("stop", 30, "#fff")}</div></div>')

def o4_ride():  # cockpit Carte
    body = (mapsvg(route=True, pins=False) + '<div style="position:absolute;top:0;left:0;right:0;background:#0F1113f2;padding:4px 12px 6px;z-index:10">' + cockpit_head(0) +
            '<div class="big" style="font-size:44px;text-align:center;font-variant-numeric:tabular-nums">1:12:08</div></div>'
            '<div style="position:absolute;top:150px;left:10px;right:10px;display:flex;gap:6px;z-index:10">' + stat('14,2', 'km') + stat('480', 'D+ m') + stat('11,8', 'km/h') + '</div>' + rb(0))
    return phone_nonav(body)

def o4_ride_stats():
    body = ('<div class="pad" style="padding-top:2px">' + cockpit_head(1) + '<div class="big" style="font-size:68px;text-align:center;margin:4px 0;font-variant-numeric:tabular-nums">1:12:08</div>'
            '<div class="tiles">' + stat('14,2', 'km') + stat('480', 'D+ m') + '</div><div class="tiles">' + stat('11,8', 'km/h') + stat('142', 'bpm', '#E5484D') + '</div></div>' + rb(0))
    return phone_nonav(body)

def o4_ride_min():
    body = ('<div style="position:absolute;inset:0;background:#000"></div><div class="pad" style="position:relative;z-index:2;color:#bbb"><div class="row"><span class="mu sm">Minimal · touche pour réveiller</span></div>'
            '<div class="big" style="font-size:76px;text-align:center;margin-top:110px;color:#ddd;font-variant-numeric:tabular-nums">1:12</div><div class="mu" style="text-align:center;font-size:16px">14,2 km · 480 m D+</div>'
            '<svg width="100%" height="120" viewBox="0 0 300 120" style="margin-top:30px"><polyline points="10,100 60,70 110,80 160,40 210,55 270,15" fill="none" stroke="#777" stroke-width="3"/></svg></div>' + rb(0))
    return phone_nonav(body)

def o4_garage():
    seg = '<div class="seg"><div>Progrès</div><div class="on">Garage</div><div>Parcours</div><div>Réglages</div></div>'
    body = f'<div class="pad">{topbar(ic("back", 22), "Moi › Garage", avatar())}{seg}<div class="card" style="text-align:center">{bikesvg(240, 100)}<div class="b">{D["bike"]}</div></div><div class="card"><div class="row"><span class="b">Entretien</span><span class="sp"></span><span class="warn sm">1 à surveiller</span></div>{gauges()}</div><div class="btn sec">{ic("wrench", 20)}Réglages de suspension {pro()}</div></div>'
    return phone(body, n4(4))

def o4_coach():
    seg = '<div class="seg"><div class="on">Progrès</div><div>Garage</div><div>Parcours</div><div>Réglages</div></div>'
    body = (f'<div class="pad">{topbar("", "Moi", avatar())}{seg}{session_card()}<div class="card"><div class="row"><span class="b">Progression</span><span class="sp"></span><span class="mu sm">8 semaines</span></div>'
            '<div style="display:flex;align-items:flex-end;gap:6px;height:56px;margin-top:8px">' + ''.join(f'<i style="flex:1;height:{h}%;background:#FF6A00;border-radius:3px"></i>' for h in [30, 45, 40, 60, 55, 70, 65, 85]) + '</div></div>'
            f'<div class="list">{listrow("moon", "Bien-être", "Étirements du jour · gratuit")}{listrow("heart", "Cardio et zones", "", "", pro())}</div></div>')
    return phone(body, n4(4))

def tools_grid(pro_on):
    items = [('timer', 'Pisteur'), ('helmet', 'Pilote'), ('video', 'Vidéo'), ('mount', 'Trackwall'), ('users', 'En direct'), ('chart' if False else 'flag', 'Compét.'), ('alert', 'Alertes'), ('timer', 'Chronos team')]
    col = '#D4AF37' if pro_on else '#6a6f77'
    return '<div class="tiles" style="flex-wrap:wrap">' + ''.join(f'<div class="tile" style="flex:0 0 calc(25% - 6px);min-height:64px;font-size:11px">{ic(i, 22, col)}{n}</div>' for i, n in items) + '</div>'

def o4_team(pro_on):
    body = (f'<div class="pad">{topbar("", "Équipe", pro() if pro_on else "")}<div class="seg"><div class="on">Team</div><div>Amis</div><div>Fil</div></div>'
            f'<div class="card"><div class="b">{D["team"]}</div><div style="margin-top:6px">{team_members()}</div></div>')
    if pro_on:
        body += f'<div class="sec">Performance</div>{tools_grid(True)}{sector_table()}'
    else:
        body += f'<div class="list">{listrow("chat", "Discussion", "3 nouveaux messages")}{listrow("star", "Inviter quelqu’un", "Par pseudo ou e-mail")}</div>' + lock_card('Pisteur, pilote, secteurs, vidéo, direct', 'Chronos par secteur, vidéo comparée, alertes de piste et suivi en direct.', 'Gratuit : discussion, membres, invitations.')
    return phone(body + '</div>', n4(3))

def o4_terrain():
    body = (f'<div class="pad">{topbar(ic("back", 22), "État du terrain")}<div class="seg"><div class="on">Près de moi</div><div>Alertes team ' + pro() + '</div></div>'
            '<div class="card" style="padding:0;position:relative;height:170px;overflow:hidden">' + mapsvg(pins=True) + '</div>'
            '<div class="list">' + listrow('alert', 'Arbre tombé · sentier du Pilon', 'Signalé il y a 2 h · 3 confirmations') + listrow('drop', 'Boue · descente de la Gineste', 'Signalé hier') + listrow('alert', 'Battue en cours · Garlaban', 'Jusqu’à 16 h') + '</div>'
            '<div class="btn">' + ic('alert', 20, '#121212') + 'Signaler un problème</div></div>')
    return phone(body, n4(0))

def o4_calendar():
    return phone(f'<div class="pad">{topbar("", "Calendrier")}{cal_body()}</div>', n4(1))

def o4_settings():
    seg = '<div class="seg"><div>Progrès</div><div>Garage</div><div>Parcours</div><div class="on">Réglages</div></div>'
    return phone(f'<div class="pad">{topbar("", "Moi", avatar())}{seg}<div class="list">' + ''.join(listrow(i, t, d) for i, t, d in [('user', 'Compte et abonnement', 'Gratuit'), ('hand', 'Confort', 'Gants, main, animations, texte, cockpit'), ('map', 'Carte, accueil et bandeau', 'Carrousel : bandeau rétractable ou ouverture auto'), ('shield', 'Sécurité', ''), ('layers', 'Connexions', 'Garmin…'), ('flag', 'Aide', '')]) + '</div></div>', n4(4))

OPT[4] = dict(name='Cap Terrain', sub='Proposition de seb, variante de Cap', home=o4_home, map=o4_map, menu=o4_menu, sub_=o4_sub, ride=o4_ride, garage=o4_garage, coach=o4_coach,
              team_free=lambda: o4_team(False), team_pro=lambda: o4_team(True), calendar=o4_calendar, settings=o4_settings)
CAPS[4] = dict(home='La carte reste l’accueil. Le carrousel devient un bandeau Aujourd’hui (Prêt · Coach · Garage) que l’on déplie ou replie ; il ne s’ouvre plus tout seul par-dessus la carte (sauf si l’on garde ce réglage).',
               map='Bandeau replié = 1 ligne de 3 raccourcis (accès à 1 appui du garage et du coach). Itinéraire à gauche, Enregistrer à droite : raccourci direct conservé.',
               menu='ROULER ouvre une feuille : « Démarrer » en premier, mode de cockpit au choix, préparation repliée (jamais bloquante).',
               sub='Moi regroupe Progrès, Garage, Parcours (sorties passées, import) et Réglages.',
               ride='Cockpit au choix : Carte, Statistiques ou Minimal (3 écrans en bonus plus bas). Boutons de 76 px.',
               garage='Moi › Garage ; 1 appui depuis le bandeau de la carte.', coach='Moi › Progrès ; séance du jour dans le bandeau (1 appui).',
               team_free='Équipe : Team, Amis, Fil. Gratuit : discussion, invitations, une carte verrouillée avec le bénéfice.', team_pro='Tous les outils conservés : Pisteur, Pilote, Vidéo, Trackwall, Direct, Compétitions, Alertes, Chronos team.',
               calendar='Vrai calendrier actuel conservé (grille du mois, filtres discipline et région, défi, affiches, dispos team Pro).', settings='Moi › Réglages, section Confort et réglage du bandeau.')
BONUS4 = [('ride_stats', 'Cockpit : Statistiques', o4_ride_stats), ('ride_min', 'Cockpit : Minimal', o4_ride_min), ('terrain', 'État du terrain et alertes', o4_terrain)]
