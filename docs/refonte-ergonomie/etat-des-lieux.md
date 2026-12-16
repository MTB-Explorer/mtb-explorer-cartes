# État des lieux ergonomique (relevé dans le code réel)

**Base vérifiée le 15/12/2026.** Branche de production : `m003` (dépôt Roue.caree.mtb), dernier commit `c5943a7` (15/12 21 h 43 UTC, PR 512). La mise à jour automatique Android a réussi sur ce commit, et la version web iPhone (`app/version.json`, dépôt cartes) pointe sur le même commit. Aucune analyse n'est faite sur une ancienne version. `AVANCEMENT.md` du dépôt est périmé (dernière date 07/12) : ne pas s'y fier.

Limites : analyse du code et de la documentation, sans test sur téléphone ni mesure sur appareil. Les comptes d'appuis sont lus dans le code, pas mesurés. Je n'ai pas la liste des défauts relevés par ChatGPT, seulement ses trois propositions : « non relevé par ChatGPT » signifie donc « absent de ses propositions ».

## 1. Structure actuelle

- **Barre du bas (5)** : Carte · Sortie · Calendrier · Garage · Paramètres (`App.js` : `TABS`, clé interne « Profil »). L'« entonnoir » qui masquait des onglets aux débutants est désactivé (`funnel.js`) : tout est visible dès le premier lancement.
- **Menu « montagne »** (Coach, Team, Bien-être, Actualités, Publier, Mes amis) : bouton central de la carte, **uniquement dans `MapScreen`** (`navigationHub.js`, `MapScreen.js` ~l.2393).
- **Accueil** : carrousel flottant de 9 blocs au-dessus de la carte (`Dashboard.js`), pas une page. Son réglage est dans Paramètres › Carrousel.
- **Sortie** : sous-onglets Sortie du jour · Mes itinéraires · Sorties passées. **Garage** : Mon vélo · Entretien · Réglages (Pro). **Coach** : Coach · Programme · Progression · Cardio. **Team** : accueil en cartes (récent, PR 494-510). **Paramètres** : 8 thèmes (Réglages de l'application, Carrousel, Compte, Confidentialité, Connexions et import, Mes parcours, Mes données, Aide).
- **Carte** : 3 familles de commandes en plus du menu : bouton ☰ en haut à gauche (5 sous-onglets Fond / Lieux / Couleurs / Affichage / Hors ligne), loupe et position, et en bas Itinéraire · Menu · Enregistrer.
- **iPhone = version web (PWA)** : pas de GPS en arrière-plan fiable, pas de bulle, pas de modules natifs. Toute refonte doit tenir sur les deux.

## 2. Défauts constatés (preuves dans le code)

| # | Défaut | Preuve | Gravité |
|---|---|---|---|
| 1 | **Écrans orphelins** : Coach, Team, Bien-être, Actualités et Amis ne sont pas dans la barre ; en les ouvrant, **aucun onglet n'est surligné**. Le menu qui y mène n'existe que sur la carte : de Garage vers Team, il faut revenir à Carte, ouvrir le menu, choisir Team. | `TABS` (App.js:140) sans ces entrées ; `hubItems` utilisé seulement dans MapScreen | Haute |
| 2 | **Trois chemins pour démarrer** (Enregistrer sur la carte, Démarrer dans Sortie, Démarrer pilote dans Team) + écran minimal + bulle. Pas d'écran unique « je roule ». | MapScreen (recPill), App.js (startBtn), PisteScreen (pilot.start) | Haute |
| 3 | **Pas de vraie page d'accueil** : le carrousel apparaît après un délai (15 s par défaut, au lancement ou à la reprise), se ferme, et ne répond pas à « que faire maintenant ? » (météo, état du vélo, séance, alertes). | Dashboard.js, `dashDelay.js` | Haute |
| 4 | **Planifier éclaté en 4 endroits** : créer un itinéraire (carte), liste (Sortie › Mes itinéraires), « Mes parcours » (Paramètres), boucles du coach (Coach). | Boutons carte, SORTIE_TABS, settingsThemes `parcours`, CoachRoutes | Moyenne |
| 5 | **Contenu de l'utilisateur rangé dans les Paramètres** : Mes parcours, Connexions et import (Garmin, Strava, Health Connect), Mes données. L'onglet s'appelle « Paramètres » mais contient aussi « Profil ». | settingsThemes.js, `TAB_LABEL = {Profil:'Paramètres'}` | Moyenne |
| 6 | **Boîtes de dialogue incohérentes** : 184 `Alert.alert` (boîte grise du système) contre `ConfirmDialog` dans 9 fichiers ; 50 `Modal`. seb avait déjà jugé les boîtes grises « moches » (07/12). | grep sur src/ et App.js | Moyenne |
| 7 | **Cibles tactiles et textes trop petits pour les gants et le plein soleil** : boutons de la barre de sortie à 40 px (`recBarBtn`, `recBarLink`), 102 tailles de police ≤ 11 sur 1 096 (~9 %). Le thème plein soleil existe (pendant la sortie seulement). | App.js styles, grep fontSize | Haute (exigence du cahier) |
| 8 | **Accessibilité absente** : aucun réglage gaucher/droitier, aucune prise en compte de « réduire les animations » du système (aucun `AccessibilityInfo`), pas de politique de taille de police (risque de débordement au-delà de 130 %, non testé). Le mode éco existe mais ne répond qu'à la batterie. | grep `reduceMotion`, `AccessibilityInfo`, `fontScale` : aucun résultat | Haute (exigence du cahier) |
| 9 | **Carte surchargée** : bandeau, menu ☰, rangée de guides, légende positionnés au même endroit (top 62-64 px), fiche et résultats à 100 px ; `MapScreen.js` fait 2 648 lignes. Risque de recouvrement selon l'état. | styles `banner`, `menu`, `guideRow`, `legendWrap`, `found`, `guideCard` | Moyenne |
| 10 | **« Réglages de l'application » est un fourre-tout** (langue, notifications, immobilité, apparence, carte, animations, gros mots, voix, mises à jour, modes de test) et deux thèmes partagent la même icône (carrousel et import = « layers »). | settingsThemes.js | Moyenne |
| 11 | **Sécurité dispersée** : alerte d'immobilité (réglages), Suis-moi et fiche urgence, dépannage, signalement (carte). Aucun endroit unique « ma sécurité » ni de vérification avant départ, alors que tout est gratuit. | mémoires alerte-immobilite, suis-moi, fiche-urgence | Moyenne |
| 12 | **Pas d'introduction progressive** : un compte neuf voit 5 onglets, 7 entrées de menu, 9 blocs d'accueil. | `visibleTabs = tabs` | Moyenne |
| 13 | **Vocabulaire commercial incohérent** : « Pro » dans le code et l'abonnement Play (`mtb_pro`), « Premium » dans les cartes Team et dans la demande de seb. | features.js, TeamHome.js | Basse mais à trancher |

## 3. Points forts à conserver (acquis, ne pas défaire)

Identité orange + graphite (`theme.js`, plusieurs fonds et accents au choix) ; icônes vectorielles maison (`ui/Icon.js`) ; `ConfirmDialog`, `StateBox`, `SubTabs`, `ActionSheet` ; accueil Team en cartes avec `ScreenHeader` (PR 494-510) ; thème plein soleil ; écran de sortie minimal (`RideMinimal.js`) ; mode économie et règles batterie (`power.js`, `rideLoad.js`) ; anglais/français ; recherche d'aide (`appSearch.js`) ; ProLock avec une seule pastille par fonction.

## 4. Contraintes techniques d'une refonte

1. **JS seulement = mise à jour OTA possible.** Tout ce qui demande un module natif (batterie via `expo-battery`, luminosité via `expo-brightness`) exige une compilation Play. Dans les maquettes, la ligne « Batterie 82 % » de « Prêt à rouler ? » suppose ce module sur Android ; sur la version web iPhone, Safari n'expose pas la batterie. À arbitrer (voir `decisions.md`).
2. **Ne jamais toucher** (guide-reperage.md) : suivi GPS, ordre des points, styles de difficulté, falaises hachurées, enrichissement carto de ChatGPT, découverte des massifs. Les cockpits ne changent que l'affichage : l'enregistrement GPS reste intact.
3. **Règles batterie à respecter** : toute animation en boucle s'arrête quand la carte dort ; pas de rotation 360° pendant une sortie ; l'interface se redessine toutes les 15 s en sortie (`rideUiNow`). Un nouveau cockpit doit lire `recorder.current()` comme `RideMinimal`.
4. **Chantiers en cours à ne pas heurter** : Team (rôles, alertes, Trackwall), suspensions, coachs, bike parks. Une refonte de navigation **enveloppe** ces écrans sans réécrire leur intérieur.
5. **Tests existants** : plusieurs tests visent les noms d'onglets et sections (ex. `teamHome`, `piste`, `proBadges`) ; ils sont à adapter lot par lot, pas à réécrire.
