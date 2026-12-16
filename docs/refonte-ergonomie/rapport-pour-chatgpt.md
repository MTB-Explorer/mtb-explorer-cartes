# MTB Explorer : étude de refonte ergonomique (analyse de Claude)

> **Vocabulaire grand public (16/12, exigence de seb)** : dans l'appli, « cockpit » devient « Pendant la sortie » (Carte, **Chiffres**, **Écran noir** à la place de Statistiques et Minimal), « bandeau » devient « Aujourd'hui », « feuille de départ » devient « Rouler », et dans Moi « Progrès » et « Parcours » deviennent « Coach » et « Sorties ». Les maquettes de Cap Terrain utilisent déjà ces mots ; voir `proposition-finale.md` pour la version à soumettre.

Rapport autonome, à transmettre à ChatGPT pour une contre-analyse. Date : 15/12/2026, mis à jour le 16/12 (ajout de l'organisation 4 Cap Terrain, proposée par seb, et correction des appuis). Auteur : Claude (thread « refonte ergonomique »). Aucun code de l'appli n'a été modifié, rien n'est déployé.

Documents liés (même dossier) : `etat-des-lieux.md` (défauts avec preuves), `decisions.md` (validé / à ré-arbitrer), `maquettes/comparatif.html` (comparatif interactif, 4 organisations × 11 écrans + 3 compléments, mêmes données fictives et mêmes dimensions 360 × 740 ; sources et générateur dans `maquettes/source/`).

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
- **Désaccord** : c'est un **profil de pratiquant**, pas une organisation. Faire de Coach et Team le centre de l'appli relègue la carte (le vrai différenciateur) et remplit l'accueil de contenus **Pro verrouillés** pour la majorité gratuite, ce qui contredit « les fonctions gratuites doivent rester réellement utiles ». Les bonnes idées de B sont reprises comme **contenu** de l'accueil, selon la discipline, dans les quatre organisations finales.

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

Limites assumées (révisé le 16/12 : après recomptage, D est la moins bonne en appuis, voir section 5) : c'est le plus gros changement pour les utilisateurs actuels (Calendrier et Garage ne sont plus des onglets), il contredit deux décisions de seb (pas de page d'accueil, boutons carte du 07/12), et la page « Aujourd'hui » demande de l'alimenter avec des données **qui existent déjà localement** (aucun nouveau serveur).

## 5. Les quatre organisations finales

Maquettes : `maquettes/comparatif.html` (interactif : choix des organisations et de l'écran, main gauche, zones sûres, texte +15 %, plein soleil) ou une page par organisation. Chaque organisation montre les mêmes 11 écrans : accueil, carte et commandes, menu principal, sous-menu, sortie GPS, garage, coach, Team gratuit, Team Premium, calendrier, paramètres. Cap Terrain ajoute 3 compléments (cockpits Statistiques et Minimal, état du terrain et alertes).

| | 1 · Terrain (A évoluée) | 2 · Contextes (C évoluée) | 3 · Cap (D) | 4 · Cap Terrain (seb) |
|---|---|---|---|---|
| Barre | Carte · Sorties · Calendrier · Garage · Plus | Explorer · Rouler · S'entraîner · Compét. · Moi | Aujourd'hui · Carte · **Rouler** · Équipe · Moi | Carte · Calendrier · **Rouler** · Équipe · Moi |
| Accueil | Carrousel réductible sur la carte | Une page par contexte | Page « Aujourd'hui » | **Carte immersive + bandeau rétractable** |
| Démarrer | Bouton sur la carte | Onglet Rouler | Bouton central (préparation affichée) | Bouton central (feuille) + raccourci Enregistrer |
| Calendrier | Onglet | Dans Explorer | Vue de la carte | **Onglet conservé** |
| Cockpit de sortie | Carte | Chiffres | Carte, pages glissantes | **Carte, Statistiques ou Minimal au choix** |
| Complexité (estimation) | ~8 à 12 j | ~15 à 22 j | ~25 à 35 j | ~20 à 28 j |
| Total d'appuis (11 tâches, aujourd'hui = 26) | 27 | 27 | 29 | **25** |

**Parcours : appuis pour accomplir la tâche** (saisie exclue ; vert = meilleur, voir `maquettes/comparatif.html` pour le détail)

| Tâche | Aujourd'hui | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| Démarrer (depuis la carte) | 1 | 1 | 2 | 2 | 1 |
| Démarrer (depuis un autre écran) | 2 | 2 | 2 | 2 | 2 (1 avec « Démarrage direct ») |
| Séance du jour du coach | 3 | 3 | 1 | 1 | 1 |
| Accéder au garage | 1 | 1 | 2 | 2 | 1 |
| Régler mes suspensions | 2 | 2 | 3 | 3 | 2 |
| Inviter dans la team | 4 | 4 | 3 | 3 | 3 |
| Sorties passées | 2 | 2 | 2 | 3 | 3 |
| Relever Garmin | 3 | 4 | 3 | 4 | 4 |
| Signaler un danger | 2 | 2 | 2 | 2 | 2 |
| 1re carte hors ligne | 5 | 5 | 5 | 5 | 5 |
| Événement du week-end | 1 | 1 | 2 | 2 | 1 |
| **Total** | **26** | **27** | **27** | **29** | **25** |

**Correction de mon rapport du 15/12** : j'avais sous-compté la carte hors ligne (3 au lieu de 5 : ☰, Hors ligne, Nouvelle zone, zone, Télécharger) et l'invitation dans la team (3 au lieu de 4), compté « démarrer depuis le Garage » à 1 dans les organisations 1 et 3 alors que c'est 2, et annoncé que D améliorait six tâches. Après recomptage, **D (organisation 3) est la moins bonne en appuis** (29 contre 26 aujourd'hui) ; seule Cap Terrain passe sous l'existant. Les totaux ne sont pas pondérés par la fréquence réelle (aucune mesure d'usage).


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

## 8. Cap Terrain (proposition de seb du 16/12) : avis critique

**Ce que je valide** : carte immersive comme accueil, calendrier en onglet (l'une des rares tâches du week-end à 1 appui), carrousel personnalisable conservé (décision du 12/12 et consigne « ne pas recréer de page d'accueil »), bouton Rouler central, raccourci Enregistrer maintenu. C'est la seule des quatre qui fait baisser le total d'appuis et elle heurte le moins de décisions déjà prises.

**Réponse aux 9 points demandés**

| Point | Réponse |
|---|---|
| Accès rapide garage et coach | Bandeau Aujourd'hui sur la carte : Prêt · Coach · Garage, **1 appui** depuis la carte. Aussi dans Moi. |
| Outils Pisteur, Pilote, Secteurs, Vidéo, terrain, chrono | Tous conservés : Équipe (8 tuiles Premium : Pisteur, Pilote, Vidéo, Trackwall, En direct, Compétitions, Alertes, Chronos team), « Session pilote » dans la feuille Rouler, **État du terrain** sur la carte et dans Équipe (complément 3). |
| Unifier le démarrage GPS sans tout supprimer | Tous les chemins (Rouler, Enregistrer, Session pilote) appellent le même départ ; deux raccourcis gardés. |
| Cockpit au choix | Carte, Statistiques, Minimal, mémorisé ; Minimal reprend l'écran minimal existant. |
| Préparation non bloquante | La feuille Rouler affiche **Démarrer** en premier, préparation repliée ; réglage « Démarrage direct » à 1 appui. |
| Vrais nombres d'appuis | Recomptés dans le code (section 5), avec correction de mes erreurs. |
| Calendrier de la maquette Terrain | Corrigé : le calendrier réel (grille du mois, filtres discipline et région, défi du mois, affiches, dispos team Pro) remplace mon écran inventé ; dates fictives vérifiées (23 janv. est un samedi). |
| Textes assez grands dehors | Minimum 12 px, chiffres de cockpit ≥ 44 px, boutons de sortie 76 px, option « Texte +15 % » dans la maquette. Non testé sur appareil. |
| iPhone web | Faisable sans natif, avec trois limites : pas de vibration ni d'API batterie sur Safari (la ligne « batterie » de Prêt est masquée, on agrandit les cibles au lieu de vibrer) ; l'enregistrement s'arrête écran verrouillé, donc Minimal doit garder l'écran allumé (Wake Lock : **à vérifier sur iPhone**, comportement variable en mode application installée) et ne fait gagner de batterie que sur les écrans OLED ; l'état du bandeau reste local, sans service natif. |

**Défauts et risques que je vois**

1. **Quatre couches en bas de la carte** (bandeau 48 px + dock 52 px + bouton central + barre 62 px, soit ~22 % de l'écran) : l'immersion promise est réduite et les doigts se gênent. Règle à tenir : le bandeau se replie dès que l'on déplace la carte, ou qu'une feuille s'ouvre.
2. **Rouler et Enregistrer se ressemblent** et démarrent presque la même chose. À différencier clairement (Rouler = feuille avec options, Enregistrer = démarrage direct avec les derniers choix) et à ré-évaluer après quelques semaines d'usage.
3. **Rouler n'est pas un onglet** mais une action : pendant une sortie, il faut un état « En cours » (le bouton central revient au cockpit) pour ne pas perdre la sortie en changeant d'onglet.
4. **Le menu « montagne » disparaît de la carte** : les habitués perdent un repère ; prévoir une bulle d'explication au premier lancement et la recherche d'aide (`appSearch`) pour « où est passé Coach ? ».
5. **Sorties passées (3) et Garmin (4)** sont plus loin qu'aujourd'hui. Acceptable pour Garmin (rare) ; pour « Analyser » après une sortie, je propose une 4e tuile « Dernière sortie » dans le bandeau pendant 24 h.
6. **Le bandeau ne doit pas verrouiller visuellement le Pro** : un compte gratuit voit « Étirements du jour » à la place de la séance Pro, et jamais une tuile cadenassée.
7. **Compte sans team** : l'onglet Équipe ne doit pas être vide (carte « Créer ou rejoindre une team », Amis et Fil restent utiles).

**Meilleure solution ?** Pas une cinquième organisation : **Cap Terrain avec quatre amendements** : (A1) bandeau contextuel (avant sortie : Prêt · Coach · Garage ; après sortie : Dernière sortie · Coach · Garage ; nouveau compte : Choisir mon vélo) qui se replie en bougeant la carte ; (A2) bouton central avec état « En cours » ; (A3) feuille Rouler avec « Démarrer » en tête et préparation repliée, « Démarrage direct » en réglage ; (A4) carte d'accueil dans Équipe pour les comptes sans team. Variante à arbitrer, non retenue par défaut : déplacer « Itinéraire » dans les boutons flottants pour libérer 52 px en bas (contredit le choix du 07/12).

## 9. Recommandation et feuille de route

**Ma recommandation (révisée le 16/12) : organisation 4, Cap Terrain avec les amendements A1 à A4, livrée par lots ; l'organisation 1 reste le repli le plus léger.** Je n'ai plus de raison de privilégier D : après recomptage elle est la moins bonne en appuis, elle supprime le carrousel et déplace le calendrier.

| Lot | Contenu | Estimation |
|---|---|---|
| 0 | Confort commun : onglet actif sur les écrans orphelins, section Confort (gants, main, animations, texte), cibles ≥ 48 px, police ≥ 12, `ConfirmDialog` sur les parcours critiques | 5 à 7 j |
| 1 | Nouvelle barre (Carte · Calendrier · Rouler · Équipe · Moi), Moi regroupé, Équipe regroupée (Team, Amis, Fil) | 6 à 8 j |
| 2 | Feuille Rouler unifiée + 3 cockpits (Carte, Statistiques, Minimal) | 6 à 8 j |
| 3 | Bandeau rétractable bâti sur le carrousel actuel, contextuel (A1) | 4 à 6 j |

Tout est en JavaScript (mise à jour OTA), réversible par un interrupteur `navV2`, sans nouveau module natif. Estimations de conception, pas des mesures.


## 10. Points à challenger par ChatGPT

1. Mon constat des écrans orphelins est-il confirmé de son côté ? A-t-il d'autres défauts de navigation ?
2. Cap Terrain : le bandeau rétractable sur la carte (Prêt · Coach · Garage) est-il le bon compromis entre accès rapide et carte immersive, ou vaut-il mieux une seule ligne avec Enregistrer ?
3. Garder à la fois Rouler (feuille) et Enregistrer (direct) : clarté ou doublon ?
4. Mes comptes d'appuis (section 5) : voit-il des erreurs ? Quelle pondération par fréquence proposerait-il ?
5. iPhone web : le Wake Lock et le mode Minimal tiennent-ils en application installée ?
6. Mes estimations de jours et de batterie (aucune mesure faite) : lesquelles lui semblent optimistes ?

## 11. Désaccords entre Claude et ChatGPT à présenter à seb

| Sujet | ChatGPT | Claude | Pourquoi |
|---|---|---|---|
| Barre du bas | Carte, Sorties, Calendrier, Garage, Paramètres | « Plus » ou « Moi » à la place de Paramètres | Réglages = destination rare ; Coach/Team/Amis n'ont aucune place sinon |
| Menu personnalisable | Oui | Non | Imprévisible, non testable, plus d'appuis pour configurer |
| Fenêtres flottantes rétractables | Oui | Un seul tiroir à la fois | Cahier : éviter les fenêtres superposées |
| Accueil selon la discipline | Page d'accueil dédiée (B) | Contenu adapté, pas une navigation | Ne pas remplir l'accueil de Pro verrouillé |
| Barre qui change (C) | Oui | Non, onglets fixes | Mémoire musculaire |
