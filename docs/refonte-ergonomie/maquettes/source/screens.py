from lib import *
D = DATA

# ---------- briques communes ----------
def stat(v, l, c='#F4F5F6'):
    return f'<div class="tile" style="min-height:64px"><span class="big" style="font-size:22px;color:{c}">{v}</span><span class="mu">{l}</span></div>'

def listrow(icn, t, d='', right='', badge=''):
    return f'<div>{ic(icn, 22, "#FF6A00")}<span style="flex:1"><span class="t">{t}</span> {badge}<br><span class="d">{d}</span></span>{right or ic("chev", 18, "#9AA1AA")}</div>'

def topbar(left='', title='', right=''):
    return f'<div class="hdr">{left}<span class="ttl">{title}</span><span class="sp"></span>{right}</div>'

def avatar():
    return '<div class="avatar">LM</div>'

def fabs_top():
    return (f'<div class="fab l" style="top:8px;left:10px">{ic("search", 22)}</div>'
            f'<div class="fab r" style="top:8px;right:10px">{ic("locate", 22)}</div>'
            f'<div class="fab r" style="top:64px;right:10px">{ic("layers", 22)}</div>')

def week_card():
    return (f'<div class="card"><div class="row"><span class="b">Ma semaine</span><span class="sp"></span><span class="mu">3 / 4 sorties</span></div>'
            f'<div class="bar" style="margin:8px 0"><i style="width:72%"></i></div><div class="row sm"><span>68 km</span><span class="sp"></span><span>2 140 m D+</span></div></div>')

def session_card(pro_badge=True):
    return (f'<div class="card or"><div class="row"><span class="mu">Séance du jour</span><span class="sp"></span>{pro() if pro_badge else ""}</div>'
            f'<div class="b" style="font-size:16px">{D["session"]}</div><div class="mu sm">Parcours conseillé à 6 km · adapté à ta forme</div></div>')

def events_rows(n=3):
    ev = [('SAM. 19 DÉC.', 'Rando du Garlaban', '42 km · 3 amis y vont'), ('DIM. 10 JANV.', 'Open VTT Pays d’Aix', 'XC · inscriptions ouvertes'), ('SAM. 23 JANV.', 'Enduro des Calanques', 'Enduro · compétition · Pro : dispo team')]
    return ''.join(f'<div class="card" style="display:flex;gap:10px;align-items:center"><div style="width:58px" class="b sm" ><span style="color:#FF6A00">{d}</span></div><div><div class="b">{t}</div><div class="mu sm">{s}</div></div></div>' for d, t, s in ev[:n])

def gauges():
    g = [('Chaîne', 72, '#F5B800'), ('Plaquettes AV', 45, '#2EB872'), ('Fourche (heures)', 38, '#2EB872')]
    return ''.join(f'<div style="margin:7px 0"><div class="row sm"><span>{n}</span><span class="sp"></span><span class="mu">{v} %</span></div><div class="bar"><i style="width:{v}%;background:{c}"></i></div></div>' for n, v, c in g)

def team_members():
    m = [('Tom', 'Manager · Pisteur'), ('Léa', 'Pilote'), ('Inès', 'Pilote'), ('Hugo', 'Pilote'), ('Sam', 'Pilote'), ('Noé', 'Pilote')]
    return ''.join(f'<div class="chip" style="min-height:32px"><span class="avatar" style="width:22px;height:22px;font-size:10px">{n[0]}</span>{n}</div>' for n, _ in m)

def sector_table():
    r = [('S1 · Départ → bosses', '0:42.3', '−0.4', 'ok'), ('S2 · Pierrier', '1:05.8', '+0.9', 'bad'), ('S3 · Épingles', '0:51.2', '−1.1', 'ok')]
    return '<table class="cmp" style="font-size:12px">' + '<tr><th>Secteur</th><th>Temps</th><th>vs réf.</th></tr>' + ''.join(f'<tr><td>{a}</td><td>{b}</td><td class="{k}">{c}</td></tr>' for a, b, c, k in r) + '</table>'

def lock_card(title, benefit, free_alt=''):
    return (f'<div class="card gd"><div class="row">{ic("lock", 18, "#D4AF37")}<span class="b">{title}</span><span class="sp"></span>{pro()}</div>'
            f'<div class="sm" style="margin:4px 0">{benefit}</div>{f"<div class=mu>{free_alt}</div>" if free_alt else ""}<div class="btn sec" style="min-height:44px;margin-bottom:0">Voir ce que ça apporte</div></div>')


def cal_body(title_extra=''):
    days = ''.join('<i></i>' for _ in range(1)) + ''.join(
        f'<b class="{"ev" if d in (12, 19, 26) else ""}{" td" if d == 16 else ""}">{d}{"<u></u>" if d in (12, 19, 26) else ""}</b>' for d in range(1, 32))
    return (
        '<div><span class="chip on">Toutes</span><span class="chip">Enduro</span><span class="chip">XC</span><span class="chip">Rando</span><span class="chip">BMX</span></div>'
        '<div><span class="chip on">Partout</span><span class="chip">Provence-Alpes-Côte d’Azur</span><span class="chip">Occitanie</span></div>'
        '<div class="card" style="margin:4px 0;padding:8px"><div class="row"><span class="b">Décembre 2026</span><span class="sp"></span>' + ic("back", 22) + ic("chev", 22) + '</div>'
        '<div class="calg mu"><span>L</span><span>M</span><span>M</span><span>J</span><span>V</span><span>S</span><span>D</span></div><div class="calg">' + days + '</div></div>'
        '<div class="card or" style="padding:8px 12px"><div class="mu sm">DÉFI DU MOIS</div><div class="b sm">100 km de sentiers verts · 62 % réalisé</div></div>'
        + lock_card('Dispos de la team et des amis', 'Qui roule samedi, et qui vient aux événements.')
        + events_rows(1))

def tools_hint(txt):
    return f'<div class="note">{txt}</div>'

# ====================== OPTION 1 « TERRAIN » ======================
N1 = [('map', 'Carte'), ('ride', 'Sorties'), ('calendar', 'Calendrier'), ('wrench', 'Garage'), ('more', 'Plus')]
def n1(a): return nav(N1, a)

def o1_home():
    body = (mapsvg(pins=True) + fabs_top() +
            '<div style="position:absolute;left:10px;right:70px;top:8px;height:48px"></div>'
            f'<div style="position:absolute;left:10px;right:10px;bottom:84px;z-index:11"><div class="card" style="background:#181B1Fee;margin:0"><div class="row"><span class="b">Aujourd’hui</span><span class="sp"></span><span class="mu sm">1 / 4</span>{ic("chev", 16, "#9AA1AA")}{ic("x", 16, "#9AA1AA")}</div>'
            f'<div class="sm" style="margin:4px 0">{D["session"]} <span class="pro">PRO</span></div><div class="mu sm">{D["wx"]}</div></div></div>' +
            f'<div class="dock"><div class="btn sec" style="flex:0 0 96px;margin:0">{ic("route", 20)}Itinéraire</div><div class="btn xl" style="flex:1;margin:0">{ic("rec", 24, "#121212", 3)}Rouler</div></div>')
    return phone(body, n1(0))

def o1_map():
    body = (mapsvg(route=True) + fabs_top() +
            f'<div class="fab r" style="top:120px;right:10px">{ic("alert", 22, "#F5B800")}</div><div class="fab r" style="top:176px;right:10px">{ic("dl", 22)}</div>'
            f'<div class="chip" style="position:absolute;top:14px;left:66px;z-index:10;background:#181B1Fee;min-height:32px">Zoom 13 · sentiers affichés</div>'
            f'<div class="sheet" style="bottom:84px;padding-bottom:8px"><div class="row"><span class="b">Boucle du Garlaban</span><span class="sp"></span><span class="mu">24,8 km · 920 m D+</span></div><div class="mu sm">Itinéraire · 3 bleus · 1 rouge</div></div>'
            f'<div class="dock"><div class="btn sec" style="flex:0 0 96px;margin:0">{ic("route", 20)}Itinéraire</div><div class="btn xl" style="flex:1;margin:0">{ic("rec", 24, "#121212", 3)}Rouler</div></div>'
            f'<div class="note" style="position:absolute;top:300px;left:8px;width:130px;font-size:10px;z-index:9">Mode gaucher : commandes en miroir (Réglages › Confort)</div>')
    return phone(body, n1(0))

def o1_menu():
    items = [('flag', 'Coach', 'Séance, programme, progression'), ('users', 'Team', 'Ta team, pisteur, pilote, compétitions'), ('moon', 'Bien-être', 'Étirements, sommeil'),
             ('chat', 'Actualités', 'Fil des sorties'), ('user', 'Amis', '12 amis · 2 demandes'), ('user', 'Profil & trophées', ''), ('gear', 'Réglages', 'Compte, confort, alertes, connexions')]
    rows = ''.join(listrow(i, t, d) for i, t, d in items)
    return phone(f'<div class="pad">{topbar("", "Plus", avatar())}<div class="list">{rows}</div></div>', n1(4))

def o1_sub():
    body = (mapsvg(pins=True) +
            '<div class="sheet" style="top:150px"><div class="row b">Calques de la carte<span class="sp"></span>' + ic('x', 20) + '</div>'
            '<div class="seg"><div class="on">Fond</div><div>Lieux</div><div>Couleurs</div><div>Hors ligne</div></div>'
            '<div><span class="chip on">Sombre</span><span class="chip">Clair</span><span class="chip">Topo</span><span class="chip">Satellite</span><span class="chip">VTT</span></div>'
            '<div class="sec">Relief</div><div><span class="chip on">3D</span><span class="chip">2D</span></div><div class="sec">Difficulté</div><div>' + difficulty_legend() + '</div>'
            '<div class="sec">Cartes hors ligne</div><div class="card" style="display:flex;gap:8px;align-items:center">' + ic('dl', 20, '#FF6A00') + '<div class="sm"><b>Garlaban</b> · 184 Mo · à jour</div></div></div>')
    return phone(body, n1(0))

def o1_ride():
    body = (mapsvg(route=True, pins=False) +
            '<div style="position:absolute;top:0;left:0;right:0;background:#0F1113f2;padding:6px 12px 8px;z-index:10;text-align:center"><div class="mu sm">En cours · GPS précis · 🔋 82 %</div><div class="big" style="font-size:44px;font-variant-numeric:tabular-nums">1:12:08</div></div>'
            '<div style="position:absolute;top:96px;left:10px;right:10px;display:flex;gap:6px;z-index:10">' + stat('14,2', 'km') + stat('480', 'D+ m') + stat('11,8', 'km/h') + '</div>'
            '<div class="dock" style="gap:8px"><div class="btn sec xl" style="flex:1;margin:0">' + ic('pause', 26) + 'Pause</div><div class="btn xl" style="flex:1;margin:0;background:#F5B800">' + ic('alert', 26, '#121212') + 'Danger</div><div class="btn rd xl" style="flex:1;margin:0">' + ic('stop', 26, '#fff') + 'Fin</div></div>'
            '<div class="chip" style="position:absolute;bottom:92px;left:10px;z-index:10;background:#181B1Fee">Suis-moi actif · 2 proches</div>')
    return phone_nonav(body)

def o1_garage():
    tabs = '<div class="seg"><div class="on">Mon vélo</div><div>Entretien</div><div>Réglages ' + pro() + '</div></div>'
    body = f'<div class="pad">{topbar("", "Garage")}{tabs}<div class="card" style="text-align:center">{bikesvg(260, 110)}<div class="b">{D["bike"]}</div><div class="mu sm">1 240 km · 3 sorties cette semaine</div></div><div class="card"><div class="b">Entretien</div>{gauges()}</div><div class="btn sec">{ic("wrench", 20)}Régler mes suspensions {pro()}</div></div>'
    return phone(body, n1(3))

def o1_coach():
    seg = '<div class="seg"><div class="on">Coach</div><div>Programme</div><div>Progression</div><div>Cardio</div></div>'
    body = f'<div class="pad">{topbar(ic("back", 22), "Coach", pro())}{seg}{session_card()}<div class="card"><div class="b">Points forts</div><div class="mu sm">Montées techniques · régularité</div><div class="b" style="margin-top:6px">À travailler</div><div class="mu sm">Virages serrés · freinage tardif</div></div><div class="btn">Lancer la séance</div></div>'
    return phone(body, n1(4))

def o1_team(pro_on):
    cards = (f'<div class="card"><div class="b">Ma team · {D["team"]}</div><div style="margin-top:6px">{team_members()}</div></div>'
             f'<div class="list">{listrow("chat", "Discussion", "3 nouveaux messages")}{listrow("star", "Team Manager", "Membres, rôles, invitations")}</div>')
    if pro_on:
        cards += '<div class="sec">Performance</div><div class="tiles"><div class="tile">' + ic('timer', 24, '#D4AF37') + 'Pisteur</div><div class="tile">' + ic('helmet', 24, '#D4AF37') + 'Pilote</div><div class="tile">' + ic('video', 24, '#D4AF37') + 'Vidéo</div></div><div class="tiles"><div class="tile">' + ic('mount', 24, '#D4AF37') + 'Trackwall</div><div class="tile">' + ic('users', 24, '#D4AF37') + 'En direct</div><div class="tile">' + ic('flag', 24, '#D4AF37') + 'Compét.</div></div>'
    else:
        cards += lock_card('Pisteur, Pilote, vidéo, chronos', 'Chronos par secteur, comparaison vidéo, suivi en direct de ta team.', 'Ta discussion et ta team restent gratuites.')
    return phone(f'<div class="pad">{topbar(ic("back", 22), "Team", pro() if pro_on else "")}{cards}</div>', n1(4))

def o1_calendar():
    body = f'<div class="pad">{topbar("", "Calendrier")}{cal_body()}</div>'
    return phone(body, n1(2))

def o1_settings():
    g = [('Compte et profil', 'Connexion, confidentialité, amis'), ('Confort et accessibilité', 'Gants, gaucher, animations, taille du texte, plein soleil'), ('Carte et sortie', 'Carte, GPS, écran minimal, économie de batterie'),
         ('Sécurité', 'Alerte d’immobilité, Suis-moi, fiche urgence'), ('Connexions', 'Garmin, Strava (archive), Health Connect'), ('Données et abonnement', 'Sauvegarde, parcours, abonnement'), ('Aide', 'Tutoriels, FAQ, mentions')]
    return phone(f'<div class="pad">{topbar(ic("back", 22), "Réglages")}<div class="list">' + ''.join(listrow(ic_, t, d) for ic_, (t, d) in zip(['user', 'hand', 'map', 'shield', 'layers', 'dl', 'flag'], g)) + '</div></div>', n1(4))

# ====================== OPTION 2 « CONTEXTES » ======================
N2 = [('map', 'Explorer'), ('ride', 'Rouler'), ('flag', 'S’entraîner'), ('timer', 'Compét.'), ('user', 'Moi')]
def n2(a): return nav(N2, a)

def o2_home():
    body = (f'<div class="pad">{topbar("", "Explorer", avatar())}<div class="card row" style="min-height:48px">{ic("search", 20, "#9AA1AA")}<span class="mu">Chercher un lieu, une piste…</span></div>'
            f'<div><span class="chip on">Carte</span><span class="chip">Itinéraires</span><span class="chip">Événements</span><span class="chip">Lieux utiles</span></div>'
            f'<div class="card" style="padding:0;overflow:hidden;position:relative;height:190px">{mapsvg(pins=True)}<div class="btn" style="position:absolute;bottom:8px;right:8px;margin:0;min-height:40px">Ouvrir la carte</div></div>'
            f'<div class="sec">Près de toi</div>{events_rows(2)}</div>')
    return phone(body, n2(0))

def o2_map():
    body = (mapsvg(route=True) + fabs_top() +
            f'<div class="dock"><div class="btn sec" style="flex:0 0 100px;margin:0">{ic("route", 20)}Itinéraire</div><div class="sp"></div><div class="btn sec" style="flex:0 0 100px;margin:0">{ic("sliders", 20)}Filtres</div></div>'
            f'<div class="sheet" style="bottom:70px"><div class="b">Boucle du Garlaban</div><div class="mu sm">24,8 km · 920 m D+ · Enregistrer ou Rouler depuis l’onglet Rouler</div></div>')
    return phone(body, n2(0))

def o2_menu():
    items = [('wrench', 'Garage', '1 vélo · chaîne à surveiller'), ('chat', 'Actualités et amis', '12 amis'), ('star', 'Trophées et défis', ''), ('layers', 'Connexions (Garmin…)', ''), ('shield', 'Sécurité', 'Suis-moi, urgence'), ('gear', 'Réglages', ''), ('lock', 'Abonnement', 'Gratuit')]
    return phone(f'<div class="pad">{topbar("", "Moi", avatar())}<div class="list">' + ''.join(listrow(i, t, d) for i, t, d in items) + '</div></div>', n2(4))

def o2_sub():
    body = (f'<div class="pad">{topbar(ic("back", 22), "Explorer")}<div class="sec">Dans ce contexte</div><div class="list">'
            + listrow('map', 'Carte 2D / 3D', 'Pistes, lieux, météo') + listrow('route', 'Itinéraires', 'Créer, boucles conseillées') + listrow('calendar', 'Événements', 'Randos, compétitions, défis')
            + listrow('dl', 'Cartes hors ligne', 'Garlaban · 184 Mo') + listrow('alert', 'État du terrain', '2 signalements près de toi') + '</div>'
            + '<div class="note">Les 4 contextes sont des onglets fixes (pas de barre qui change). Chaque contexte s’ouvre sur sa page d’accueil.</div></div>')
    return phone(body, n2(0))

def o2_ride():
    body = (f'<div class="pad">{topbar("", "Rouler", pro())}<div class="card"><div class="row"><span class="ok">● GPS prêt</span><span class="sp"></span><span class="mu">{D["bike"]}</span></div><div class="mu sm">{D["wx"]}</div></div>'
            f'<div class="btn xl">{ic("rec", 26, "#121212", 3)}Démarrer la sortie</div>'
            f'<div class="tiles"><div class="tile">{ic("route", 22)}Suivre un itinéraire</div><div class="tile">{ic("shield", 22)}Sécurité</div><div class="tile">{ic("dl", 22)}Hors ligne</div></div>'
            f'<div class="sec">Dernières sorties</div><div class="card"><div class="b">{D["ride"]}</div><div class="mu sm">{D["km"]} km · {D["up"]} m D+ · {D["dur"]}</div></div>'
            f'<div class="card"><div class="b">Col de la Gineste</div><div class="mu sm">31,0 km · 1 120 m D+ · 2 h 41</div></div></div>')
    return phone(body, n2(1))

def o2_ride_active():
    body = (f'<div class="pad" style="padding-top:2px"><div class="row"><span class="ok">● En cours</span><span class="sp"></span><span class="mu sm">🔋 82 %</span></div>'
            f'<div class="big" style="font-size:64px;text-align:center;margin:8px 0;font-variant-numeric:tabular-nums">1:12:08</div>'
            f'<div class="tiles">{stat("14,2", "km")}{stat("480", "D+ m")}</div><div class="tiles">{stat("11,8", "km/h")}{stat("142", "bpm", "#E5484D")}</div>'
            f'<div class="btn sec xl">{ic("pause", 26)}Pause</div><div class="tiles"><div class="btn rd xl" style="flex:1">{ic("stop", 26, "#fff")}Fin</div><div class="btn xl" style="flex:1;background:#F5B800">{ic("alert", 26, "#121212")}Danger</div><div class="btn sec xl" style="flex:1">{ic("map", 26)}Carte</div></div></div>')
    return phone_nonav(body)

def o2_garage():
    body = (f'<div class="pad">{topbar(ic("back", 22), "Moi › Garage")}<div class="card" style="text-align:center">{bikesvg(260, 110)}<div class="b">{D["bike"]}</div></div><div class="card"><div class="b">Entretien</div>{gauges()}</div>'
            f'<div class="btn sec">{ic("wrench", 20)}Réglages de suspension {pro()}</div><div class="note">Depuis Compétition, un raccourci « Réglages » ouvre directement cet écran.</div></div>')
    return phone(body, n2(4))

def o2_coach():
    body = (f'<div class="pad">{topbar("", "S’entraîner", pro())}<div class="seg"><div class="on">Séance</div><div>Programme</div><div>Progrès</div><div>Bien-être</div></div>{session_card(False)}'
            f'<div class="card"><div class="b">Cette semaine</div><div class="bar" style="margin:8px 0"><i style="width:60%"></i></div><div class="mu sm">3 séances sur 5 · 68 km</div></div>'
            f'<div class="card"><div class="b">Étirements du jour</div><div class="mu sm">8 min · gratuit</div></div></div>')
    return phone(body, n2(2))

def o2_team(pro_on):
    body = f'<div class="pad">{topbar("", "Compétition", pro() if pro_on else "")}<div class="card"><div class="b">{D["team"]}</div><div style="margin-top:6px">{team_members()}</div></div>'
    if pro_on:
        body += f'<div class="seg"><div class="on">Chronos</div><div>Pisteur</div><div>Vidéo</div><div>En direct</div></div>{sector_table()}<div class="btn">{ic("timer", 22, "#121212")}Nouvelle session pilote</div>'
    else:
        body += f'<div class="list">{listrow("chat", "Discussion", "3 nouveaux messages")}</div>' + lock_card('Chronos, pisteur, vidéo, direct', 'Compare tes secteurs, filme et analyse, suis ta team en direct.')
    return phone(body + '</div>', n2(3))

def o2_calendar():
    body = f'<div class="pad">{topbar(ic("back", 22), "Explorer › Événements")}{cal_body()}</div>'
    return phone(body, n2(0))

def o2_settings():
    return phone(f'<div class="pad">{topbar(ic("back", 22), "Moi › Réglages")}<div class="list">' + ''.join(listrow(i, t, d) for i, t, d in [('user', 'Compte', ''), ('hand', 'Confort', 'Gants, gaucher, animations'), ('map', 'Carte et sortie', ''), ('shield', 'Sécurité', ''), ('layers', 'Connexions', 'Garmin'), ('dl', 'Données', '')]) + '</div></div>', n2(4))

# ====================== OPTION 3 « CAP » (proposition D) ======================
N3 = [('home', 'Aujourd’hui'), ('map', 'Carte'), ('rec', 'Rouler'), ('users', 'Équipe'), ('user', 'Moi')]
def n3(a): return nav(N3, a, raised=2)

def ready_card():
    rows = [('wrench', 'Vélo', 'Chaîne 72 % : à surveiller', 'warn'), ('dl', 'Carte hors ligne', 'Garlaban à jour', 'ok'), ('bat', 'Batterie', '82 % · ~6 h de sortie', 'ok'), ('shield', 'Suis-moi', '2 proches prévenus', 'ok')]
    return '<div class="card or"><div class="row"><span class="b">Prêt à rouler ?</span><span class="sp"></span><span class="pill" style="background:#F5B80033;color:#F5B800">1 point</span></div>' + ''.join(f'<div class="row sm" style="min-height:34px">{ic(i, 18, "#9AA1AA")}<span>{t}</span><span class="sp"></span><span class="{k}">{d}</span></div>' for i, t, d, k in rows) + '</div>'

def o3_home():
    body = (f'<div class="pad">{topbar("", "Bonjour Léa", avatar())}<div class="mu sm">{D["wx"]}</div>{ready_card()}{session_card()}'
            f'<div class="sec">Cette semaine</div>{events_rows(1)}<div class="card row">{ic("alert", 20, "#F5B800")}<span class="sm">2 signalements sur ta boucle habituelle</span><span class="sp"></span>{ic("chev", 18, "#9AA1AA")}</div></div>')
    return phone(body, n3(0))

def o3_map():
    body = (mapsvg(route=True) + fabs_top() +
            '<div class="seg" style="position:absolute;top:8px;left:66px;right:66px;z-index:11;margin:0;background:#181B1Fee"><div class="on">Carte</div><div>Itinéraires</div><div>Événements</div></div>'
            f'<div class="sheet" style="bottom:0"><div class="row"><span class="b">Boucle du Garlaban</span><span class="sp"></span><span class="mu">24,8 km · 920 m</span></div><div class="row" style="margin-top:6px"><div class="btn sec" style="flex:1;margin:0;min-height:44px">Enregistrer</div><div class="btn" style="flex:1;margin:0;min-height:44px">Suivre</div></div></div>')
    return phone(body, n3(1))

def o3_menu():
    body = (mapsvg(pins=True) + '<div class="sheet" style="top:110px"><div class="row b">Rouler<span class="sp"></span>' + ic('x', 20) + '</div>' + ready_card().replace('card or', 'card') +
            f'<div class="tiles"><div class="tile">{ic("route", 22)}Suivre un itinéraire</div><div class="tile">{ic("helmet", 22)}Session pilote</div></div>'
            f'<div class="btn xl">{ic("rec", 26, "#121212", 3)}Démarrer</div></div>')
    return phone(body, n3(2))

def o3_sub():
    seg = '<div class="seg"><div>Progrès</div><div>Garage</div><div class="on">Parcours</div><div>Réglages</div></div>'
    body = (f'<div class="pad">{topbar("", "Moi", avatar())}{seg}<div class="list">' + listrow('ride', 'Sorties passées', '42 sorties · filtres vélo / massif') + listrow('route', 'Mes parcours', '8 enregistrés') + listrow('layers', 'Import et montres', 'Garmin, GPX, Health Connect') + listrow('star', 'Trophées et défis', '') + '</div></div>')
    return phone(body, n3(4))

def o3_ride():
    body = (f'<div style="position:absolute;inset:0;background:#000"></div><div class="pad" style="padding-top:4px;position:relative;z-index:2"><div class="row"><span class="ok b">● En cours</span><span class="sp"></span><span class="mu sm">🔋 82 % · GPS ok</span></div>'
            f'<div class="big" style="font-size:72px;text-align:center;margin:2px 0;font-variant-numeric:tabular-nums">1:12:08</div>'
            f'<div style="display:flex;gap:6px">{stat("14,2", "km")}{stat("480", "D+ m")}{stat("11,8", "km/h")}</div>'
            f'<div class="card" style="padding:0;position:relative;height:150px;overflow:hidden">{mapsvg(route=True, pins=False)}</div>'
            f'<div class="row" style="justify-content:center;gap:6px;margin:2px 0"><span style="width:8px;height:8px;border-radius:4px;background:#FF6A00"></span><span style="width:8px;height:8px;border-radius:4px;background:#4a5058"></span><span style="width:8px;height:8px;border-radius:4px;background:#4a5058"></span><span class="mu sm">glisser : carte · profil · pilote</span></div>'
            f'</div><div class="dock" style="z-index:5"><div class="btn sec xl" style="flex:1;margin:0;min-height:76px">{ic("pause", 30)}</div><div class="btn xl" style="flex:1;margin:0;background:#F5B800;min-height:76px">{ic("alert", 30, "#121212")}</div><div class="btn rd xl" style="flex:1;margin:0;min-height:76px">{ic("stop", 30, "#fff")}</div></div>')
    return phone_nonav(body)

def o3_garage():
    seg = '<div class="seg"><div>Progrès</div><div class="on">Garage</div><div>Parcours</div><div>Réglages</div></div>'
    body = f'<div class="pad">{topbar("", "Moi", avatar())}{seg}<div class="card" style="text-align:center">{bikesvg(240, 100)}<div class="b">{D["bike"]}</div></div><div class="card"><div class="row"><span class="b">Entretien</span><span class="sp"></span><span class="warn sm">1 à surveiller</span></div>{gauges()}</div><div class="btn sec">{ic("wrench", 20)}Réglages de suspension {pro()}</div></div>'
    return phone(body, n3(4))

def o3_coach():
    seg = '<div class="seg"><div class="on">Progrès</div><div>Garage</div><div>Parcours</div><div>Réglages</div></div>'
    body = (f'<div class="pad">{topbar("", "Moi", avatar())}{seg}{session_card()}<div class="card"><div class="row"><span class="b">Progression</span><span class="sp"></span><span class="mu sm">8 semaines</span></div>'
            f'<div style="display:flex;align-items:flex-end;gap:6px;height:56px;margin-top:8px">' + ''.join(f'<i style="flex:1;height:{h}%;background:#FF6A00;border-radius:3px"></i>' for h in [30, 45, 40, 60, 55, 70, 65, 85]) + '</div></div>'
            f'<div class="list">{listrow("moon", "Bien-être", "Étirements du jour · gratuit")}{listrow("heart", "Cardio et zones", "", "", pro())}</div></div>')
    return phone(body, n3(4))

def o3_team(pro_on):
    body = (f'<div class="pad">{topbar("", "Équipe", pro() if pro_on else "")}<div class="seg"><div class="on">Team</div><div>Amis</div><div>Fil</div></div>'
            f'<div class="card"><div class="b">{D["team"]}</div><div style="margin-top:6px">{team_members()}</div></div>')
    if pro_on:
        body += f'<div class="card gd"><div class="row"><span class="b">Prochain objectif</span><span class="sp"></span><span class="mu sm">23 janv.</span></div><div class="sm">Enduro des Calanques · 4 pilotes inscrits</div></div><div class="tiles"><div class="tile">{ic("timer", 22, "#D4AF37")}Pisteur</div><div class="tile">{ic("helmet", 22, "#D4AF37")}Pilote</div><div class="tile">{ic("video", 22, "#D4AF37")}Vidéo</div><div class="tile">{ic("users", 22, "#D4AF37")}Direct</div></div>{sector_table()}'
    else:
        body += f'<div class="list">{listrow("chat", "Discussion", "3 nouveaux messages")}{listrow("star", "Inviter quelqu’un", "Par pseudo ou e-mail")}</div>' + lock_card('Pisteur, pilote, vidéo, direct', 'Chronos par secteur, vidéo comparée, suivi en direct.', 'Gratuit : discussion, membres, invitations.')
    return phone(body + '</div>', n3(3))

def o3_calendar():
    seg = '<div class="seg" style="position:absolute;top:8px;left:66px;right:66px;z-index:11;margin:0;background:#181B1Fee"><div>Carte</div><div>Itinéraires</div><div class="on">Événements</div></div>'
    body = f'<div class="pad" style="padding-top:56px">{seg}' + cal_body() + '</div>'
    return phone(body, n3(1))

def o3_settings():
    seg = '<div class="seg"><div>Progrès</div><div>Garage</div><div>Parcours</div><div class="on">Réglages</div></div>'
    return phone(f'<div class="pad">{topbar("", "Moi", avatar())}{seg}<div class="list">' + ''.join(listrow(i, t, d) for i, t, d in [('user', 'Compte et abonnement', 'Gratuit'), ('hand', 'Confort', 'Gants, gaucher, animations, texte'), ('map', 'Carte et sortie', ''), ('shield', 'Sécurité', ''), ('layers', 'Connexions', 'Garmin…'), ('flag', 'Aide', '')]) + '</div></div>', n3(4))

SCREENS = [('home', 'Accueil'), ('map', 'Carte et commandes'), ('menu', 'Menu principal'), ('sub', 'Sous-menu'), ('ride', 'Sortie GPS en cours'), ('garage', 'Garage'), ('coach', 'Coach sportif'),
           ('team_free', 'Team gratuit'), ('team_pro', 'Team Premium'), ('calendar', 'Calendrier'), ('settings', 'Paramètres')]

OPT = {
 1: dict(name='Terrain', sub='Proposition A évoluée', home=o1_home, map=o1_map, menu=o1_menu, sub_=o1_sub, ride=o1_ride, garage=o1_garage, coach=o1_coach, team_free=lambda: o1_team(False), team_pro=lambda: o1_team(True), calendar=o1_calendar, settings=o1_settings),
 2: dict(name='Contextes', sub='Proposition C évoluée', home=o2_home, map=o2_map, menu=o2_menu, sub_=o2_sub, ride=o2_ride_active, garage=o2_garage, coach=o2_coach, team_free=lambda: o2_team(False), team_pro=lambda: o2_team(True), calendar=o2_calendar, settings=o2_settings),
 3: dict(name='Cap', sub='Contre-proposition D', home=o3_home, map=o3_map, menu=o3_menu, sub_=o3_sub, ride=o3_ride, garage=o3_garage, coach=o3_coach, team_free=lambda: o3_team(False), team_pro=lambda: o3_team(True), calendar=o3_calendar, settings=o3_settings),
}
CAPS = {
 1: dict(home='Pas de page d’accueil : le carrousel reste flottant sur la carte, mais réductible. « Rouler » est toujours au même endroit.',
         map='Itinéraire / Rouler au pouce (miroir en mode gaucher). Cibles ≥ 48 px, bouton Rouler 64 px.',
         menu='Onglet « Plus » : tout ce qui n’est pas Carte/Sorties/Calendrier/Garage. Plus de menu caché sur la carte seule.',
         sub='Les réglages de carte deviennent un tiroir « Calques » (une fenêtre, jamais deux).',
         ride='Carte d’abord, trois gros boutons (≥ 64 px) : Pause, Danger, Fin.', garage='Inchangé dans le fond : 3 sous-onglets.',
         coach='Dans « Plus ». Même contenu qu’aujourd’hui, en-tête et retour uniformisés.', team_free='Cartes Team actuelles, dans « Plus ».', team_pro='Idem, outils Premium en tuiles.',
         calendar='Onglet conservé, filtres en pastilles, 1 écran.', settings='7 groupes au lieu de 8 thèmes ; « Confort » nouveau (gants, gaucher, animations).'),
 2: dict(home='Chaque contexte a sa page d’accueil (ici Explorer). Pas d’accueil unique.',
         map='La carte n’a plus de bouton Rouler : on change de contexte pour rouler.',
         menu='« Moi » regroupe garage, amis, sécurité, réglages, abonnement.',
         sub='Le contexte liste ses fonctions : 1 appui de plus pour les trouver.',
         ride='Contexte Rouler : accueil (GPS prêt, démarrer) puis cockpit chiffres d’abord.', garage='Dans Moi › Garage (2 appuis) + raccourci depuis Compétition.',
         coach='Contexte S’entraîner : séance, programme, progrès, bien-être.', team_free='Contexte Compétition : discussion gratuite, outils verrouillés.', team_pro='Chronos en première vue.',
         calendar='Événements rangés dans Explorer (et compétitions dans Compétition).', settings='Dans Moi.'),
 3: dict(home='Vraie page « Aujourd’hui » : prêt à rouler ?, séance du jour, semaine, alertes. Elle remplace le carrousel.',
         map='Carte seule avec 3 vues (Carte/Itinéraires/Événements). Rouler = bouton central permanent.',
         menu='Toucher Rouler ouvre la vérification de départ puis démarre : un seul chemin pour toutes les sorties.',
         sub='Moi regroupe Progrès, Garage, Parcours, Réglages.',
         ride='Cockpit plein écran noir (économie OLED), pages glissantes, 3 gros boutons.', garage='Moi › Garage, relié à « Prêt à rouler ? ».',
         coach='Progrès dans Moi ; séance du jour aussi sur Aujourd’hui.', team_free='Équipe : Team, Amis et Fil au même endroit.', team_pro='Prochain objectif + chronos au même endroit.',
         calendar='Événements = 3e vue de la carte (lieux + dates).', settings='Dans Moi, section « Confort » nouvelle.'),
}
