# MTB Explorer : étude de refonte ergonomique (analyse de Claude)

Rapport autonome, à transmettre à ChatGPT pour une contre-analyse. Date : 15/12/2026. Auteur : Claude (thread « refonte ergonomique »). Aucun code de l'appli n'a été modifié, rien n'est déployé.

Documents liés (même dossier) : `etat-des-lieux.md` (défauts avec preuves), `decisions.md` (validé / à ré-arbitrer), `maquettes/comparatif.html` (33 écrans, 3 organisations, mêmes données fictives et mêmes dimensions 360 × 740 ; sources et générateur dans `maquettes/source/`).

## 1. Base d'analyse

Production = branche `m003`, commit `c5943a7` du 15/12 (mise à jour Android automatique réussie, version web iPhone alignée). Analyse faite sur ce code. Limites : lecture de code, sans mesure sur téléphone ni test utilisateur ; les appuis, les effets sur la batterie et les durées sont des estimations de conception.

## 2. Constat en trois phrases

1. La navigation est organisée **par type de fonction** (carte, sortie, calendrier, garage, réglages) alors que l'usage est **chronologique** (préparer, rouler, analyser, progresser).
2. Cinq écrans importants (Coach, Team, Bien-être, Actualités, Amis) sont **hors de la barre**, accessibles seulement depuis le menu de la carte, et **aucun onglet n'est surligné** quand on s'y trouve.
3. Les exigences de confort du cahier (gants, gaucher, plein soleil, animations réduites, texte) sont **presque toutes absentes** : voir `etat-des-lieux.md` n° 7 et 8.

Défauts que je ne vois dans aucune des trois propositions : écrans orphelins (1), trois chemins pour démarrer une sortie (2), planification éclatée en 4 endroits (4), contenu utilisateur rangé dans les Paramètres (5), 184 boîtes grises du système contre 9 fichiers avec la boîte stylée (6), sécurité dispersée sans vérification avant départ (11), carte à 4 familles de commandes (9), vocabulaire Pro/Premium (13).

## 3. Critique des propositions de ChatGPT

### A, Outdoor
- **D'accord** : carte au centre, commandes au pouce, mode sortie agrandi, accès rapide GPS / sécurité / hors ligne.
- **Désaccord 1** : la barre proposée (Carte, Sorties, Calendrier, Garage, Paramètres) est **la barre actuelle**. Elle ne résout ni les écrans orphelins ni l'accès à Coach/Team. « Paramètres » occupe 20 % de la barre pour une destination rare.
- **Désaccord 2** : « fenêtres flottantes et rétractables » et « menu montagne personnalisable » ajoutent des couches, alors que le cahier demande d'éviter les fenêtres superposées et de limiter les appuis. Un menu personnalisable est imprévisible pour l'aide, les tutoriels et les tests.
- **Garder** : le cockpit de sortie et le miroir gaucher/droitier.

### B, Performance
- **D'accord** : séance du jour, objectifs, comparaison des chronos, garage lié aux performances.
- **Désaccord** : c'est un **profil de pratiquant**, pas une organisation. Faire de Coach et Team le centre de l'appli relègue la carte (le vrai différenciateur) et remplit l'accueil de contenus **Pro verrouillés** pour la majorité gratuite, ce qui contredit « les fonctions gratuites doivent rester réellement utiles ». Les bonnes idées de B sont reprises comme **contenu** de l'accueil, selon la discipline, dans les trois organisations finales.

### C, Adaptatif
- **D'accord** : les quatre contextes (Explorer, Rouler, S'entraîner, Compétition) décrivent bien les intentions ; la personnalisation des raccourcis est utile.
- **Désaccord 1** : une barre qui **change selon le contexte** casse la mémoire musculaire (où est Garage quand je suis en « Rouler » ?) et exige que le choix du contexte soit lui-même un contrôle de plus.
- **Désaccord 2** : les frontières se recouvrent (calendrier de compétition ou d'exploration ? réglages de suspension en « Compétition » alors qu'un randonneur les utilise ?). Matrice de tests × 4, aide × 4.
- **Reprise** : je garde les quatre contextes comme **onglets fixes** (organisation 2). Voir plus bas.

## 4. Contre-proposition D, « Cap » (organisation 3)

Principe : **suivre le parcours déjà inscrit dans la vision du projet** (Découvrir, Préparer, Régler, Rouler, Analyser, Progresser) au lieu de classer par type de fonction.

Barre : **Aujourd'hui · Carte · [ROULER] · Équipe · Moi**.

- **Rouler** : bouton central surélevé, **toujours au même endroit, symétrique donc sans réglage gaucher**. Un seul chemin pour toutes les sorties (libre, itinéraire, session pilote) : vérification de départ, puis démarrage. Pendant la sortie, la barre disparaît et le **cockpit** noir prend l'écran (réutilise `RideMinimal`, économie d'écran OLED), pages glissantes (carte, profil, pilote) et trois boutons de 76 px : Pause, Danger, Fin.
- **Aujourd'hui** : une page, pas une fenêtre. « Prêt à rouler ? » (vélo, carte hors ligne, batterie, Suis-moi, tous gratuits), séance du jour (Pro, avec bénéfice affiché), semaine, alertes sur ma boucle. Elle regroupe ce que le carrousel disperse et **fait le lien entre le garage, la sécurité et le hors ligne**.
- **Carte** : une carte, trois vues (Carte · Itinéraires · Événements). Plus de planification éclatée en 4 endroits ; le calendrier devient la vue « Événements » (lieux + dates).
- **Équipe** : Team, Amis et Fil au même endroit (aujourd'hui éclatés entre le menu, Profil et Actualités). Gratuit : discussion, invitations ; Premium : pisteur, pilote, vidéo, direct, Trackwall, avec bénéfice concret dans une seule carte verrouillée.
- **Moi** : Progrès (coach, bien-être, trophées), Garage, Parcours (sorties passées, mes parcours, import et montres), Réglages. Les réglages quittent la barre et gagnent une section **Confort** (gants, gaucher, animations, taille du texte, plein soleil).

Limites assumées : c'est le plus gros changement pour les utilisateurs actuels (Calendrier et Garage ne sont plus des onglets), il contredit deux décisions de seb (pas de page d'accueil, boutons carte du 07/12), et la page « Aujourd'hui » demande de l'alimenter avec des données **qui existent déjà localement** (aucun nouveau serveur).

## 5. Les trois organisations finales

Maquettes : `maquettes/comparatif.html` (ou `option-1-terrain.html`, `option-2-contextes.html`, `option-3-cap.html`). Chaque organisation montre : accueil, carte et commandes, menu principal, sous-menu, sortie GPS, garage, coach, Team gratuit, Team Premium, calendrier, paramètres.

| | 1 · Terrain (A évoluée) | 2 · Contextes (C évoluée) | 3 · Cap (D) |
|---|---|---|---|
| Barre | Carte · Sorties · Calendrier · Garage · **Plus** | Explorer · Rouler · S'entraîner · Compét. · Moi | Aujourd'hui · Carte · **Rouler** · Équipe · Moi |
| Idée | Corriger sans bouleverser | 4 intentions, barre fixe | Parcours avant / pendant / après |
| Accueil | Carrousel réductible sur la carte | Une page d'accueil par contexte | Page « Aujourd'hui » |
| Démarrer une sortie | Bouton Rouler en bas de la carte | Onglet Rouler | Bouton central, partout |
| Gaucher | Miroir (réglage) | Miroir (réglage) | Naturel (centre) + réglage pour le reste |
| Complexité (estimation) | ~8 à 12 jours | ~15 à 22 jours | ~25 à 35 jours, par lots |
| Performance | Neutre | Neutre | Positive : le lancement n'ouvre plus la carte (WebView) par défaut |
| Batterie | Neutre | Neutre | Positive : cockpit noir, aucune nouvelle animation |
| Risque principal | « Plus » devient un fourre-tout | Frontières floues entre contextes | Changement d'habitudes, page à alimenter |

**Parcours : appuis comptés depuis l'écran le plus courant**

| Tâche | Aujourd'hui | 1 | 2 | 3 |
|---|---|---|---|---|
| Démarrer une sortie (depuis la carte) | 1 | 1 | 2 | 1 |
| Démarrer une sortie (depuis le Garage) | 2 | 1 | 2 | 1 |
| Ouvrir la séance du jour du coach | 4 | 3 | 2 | 0 à 1 |
| Régler mes suspensions | 2 | 2 | 3 | 3 (1 depuis « Prêt à rouler ? ») |
| Inviter quelqu'un dans la team | 4 | 3 | 2 | 2 |
| Revoir mes sorties passées | 2 | 2 | 2 | 3 |
| Importer une sortie Garmin | 3 | 3 | 3 | 3 |
| Signaler un danger en roulant | 2 | 1 + type | 2 | 1 + type |
| Carte hors ligne | 3 | 3 | 2 | 2 |
| Événement du week-end | 1 | 1 | 2 | 2 (ou 0) |

D améliore quatre tâches (démarrer depuis le Garage, séance du coach, inviter dans la team, carte hors ligne) et en dégrade trois (réglages de suspension, sorties passées, événement du week-end). Je l'assume pour les deux premières, moins fréquentes que « rouler » ; l'événement du week-end est compensé par la ligne « Cette semaine » de l'accueil, mais c'est le point à surveiller.

## 6. Exigences communes : réponse par exigence

| Exigence | Réponse (valable pour les trois, à lotir en premier) |
|---|---|
| Moins d'appuis | Tableau ci-dessus ; un seul chemin pour rouler. |
| Uniformiser boutons, menus, retours | Un seul en-tête (`ScreenHeader` de Team étendu), `SubTabs`, `ConfirmDialog` ; remplacement des `Alert.alert` d'abord sur les parcours critiques (sortie, suppression, restauration). |
| Plein soleil | Étendre le thème fort contraste (aujourd'hui pendant la sortie) à tout l'appli au choix ; texte minimum 12 px. |
| Gants | Réglage « Gants » : cibles 56 px partout, 76 px en cockpit. |
| Gaucher / droitier | Réglage « Main » : miroir de la rangée du bas et des boutons flottants ; D n'en dépend pas pour Rouler. |
| Mémoriser préférences et positions | Déjà en session (`useSessionState`) ; ajouter dernier sous-onglet par section. |
| Fenêtres superposées | Une seule couche à la fois (tiroir OU boîte de dialogue). Carte : un tiroir « Calques » remplace ☰ + légende + panneaux. |
| Chargements | `StateBox` (chargement / vide / erreur) généralisé, déjà utilisé par Team. |
| Batterie | Aucune animation en boucle ; cockpit = lecture de `recorder.current()` ; respecter `power.js`. |
| Réduire les animations | Réglage + lecture de `AccessibilityInfo.isReduceMotionEnabled` ; coupe rotation de carte, défilement météo et transitions. |
| Zones sûres | Les maquettes réservent 28 px en haut et 16 px en bas ; `react-native-safe-area-context` est déjà en place. Test sur encoche et barre de gestes à faire. |
| Textes courts | Une phrase de bénéfice par fonction, pas de paragraphes ; détails en « En savoir plus ». |
| Identité | Orange + graphite, icônes maison conservées. |

## 7. Gratuit et Premium

Inchangés (voir `decisions.md`). Règles d'affichage proposées, sans changer les droits : une seule pastille par fonction ; **le bénéfice avant le verrou** (« Compare tes secteurs, filme, suis ta team ») ; **une carte verrouillée par écran, jamais de fenêtre intrusive** ; toujours rappeler ce qui reste gratuit ; l'accueil ne montre jamais plus d'un contenu Pro à la fois. À arbitrer : vocabulaire Pro/Premium et météo sur l'accueil.

## 8. Recommandation et feuille de route

**Ma recommandation : cible 3 (Cap), livrée par lots, avec l'organisation 1 comme repli.** Chaque lot est en JavaScript seul (mise à jour OTA), réversible, et s'arrête sans perte si seb change d'avis.

| Lot | Contenu | Valable quelle que soit l'organisation |
|---|---|---|
| 0 (5 à 7 j) | Onglet actif sur les écrans orphelins, section **Confort** (gants, main, animations, texte), cibles ≥ 48 px et police ≥ 12, `ConfirmDialog` sur les parcours critiques | **Oui** |
| 1 (4 à 6 j) | Nouvelle barre, Moi / Plus, regroupement des réglages | Selon l'option |
| 2 (6 à 8 j) | « Aujourd'hui » et « Prêt à rouler ? » | Option 3 |
| 3 (5 à 7 j) | Rouler unique + cockpit | Options 1 et 3 |
| 4 (5 à 7 j) | Équipe regroupée, vues Carte (Itinéraires, Événements) | Option 3 |

Interrupteur `navV2` pour revenir à l'ancienne barre pendant la transition ; migration des préférences du carrousel ; recherche d'aide (`appSearch`) pour « où est passé X ? » ; tests existants adaptés lot par lot.

## 9. Points à challenger par ChatGPT

1. Mon constat des écrans orphelins est-il confirmé de son côté ? A-t-il d'autres défauts de navigation ?
2. Le calendrier doit-il rester un onglet (fidélisation, calendrier de compétitions) malgré la logique « vue de la carte » ?
3. « Prêt à rouler ? » a-t-il assez de valeur pour justifier une page d'accueil, malgré la consigne actuelle ?
4. Ordre des lots : le Lot 0 doit-il partir immédiatement ?
5. Mes estimations de jours et mes effets sur la batterie (aucune mesure faite) : lesquelles lui semblent optimistes ?
6. Avis sur la contrainte iPhone = web : D dépend-il de capacités indisponibles sur le web (batterie, haptique, bulle) ?

## 10. Désaccords entre Claude et ChatGPT à présenter à seb

| Sujet | ChatGPT | Claude | Pourquoi |
|---|---|---|---|
| Barre du bas | Carte, Sorties, Calendrier, Garage, Paramètres | « Plus » ou « Moi » à la place de Paramètres | Réglages = destination rare ; Coach/Team/Amis n'ont aucune place sinon |
| Menu personnalisable | Oui | Non | Imprévisible, non testable, plus d'appuis pour configurer |
| Fenêtres flottantes rétractables | Oui | Un seul tiroir à la fois | Cahier : éviter les fenêtres superposées |
| Accueil selon la discipline | Page d'accueil dédiée (B) | Contenu adapté, pas une navigation | Ne pas remplir l'accueil de Pro verrouillé |
| Barre qui change (C) | Oui | Non, onglets fixes | Mémoire musculaire |
