# Plan de refonte par lots : Cap Terrain (préparation, rien n'est commencé)

**Statut au 16/12/2026 : en attente de la validation explicite de seb.** Aucun code, aucune fusion, aucune publication. Base de référence : `m003` (relevé du 16/12, `e726dff`). Les deux analyses (Claude et ChatGPT) recommandent Cap Terrain avec les amendements A1 à A4 du rapport.

## 1. Garanties transverses (tous les lots)

| Exigence de seb | Comment c'est garanti | Preuve avant livraison |
|---|---|---|
| Carte immersive et identité | Fonds, accents, icônes et thèmes inchangés ; la carte reste l'écran de départ. | Captures avant/après de la carte au repos (360 × 740 et 390 × 844). |
| Surface de carte non réduite | Budget mesurable : bandeau replié et dock compris, **au moins 65 % de la hauteur libre de commandes** ; 75 % sans bandeau. | Test automatique sur la version web : mesure des boîtes des commandes. |
| Calendrier dans la barre | Onglet conservé, calendrier réel inchangé (grille, filtres, défi, affiches, dispos team). | Tests existants du calendrier + capture. |
| Garage et coach immédiats | 1 appui depuis la carte (bandeau, puis Moi). | Test de parcours : appuis comptés. |
| Outils Team gratuits et Premium | Aucun écran Team réécrit : on les enveloppe. Les 8 outils Premium, Discussion, Manager, Alertes restent atteignables. | Test : chaque entrée de `TeamHome` reste accessible depuis la nouvelle navigation. |
| Bandeau seulement si utile | Visible uniquement hors sortie ET s'il y a quelque chose à dire (entretien à surveiller, séance prévue aujourd'hui, dernière sortie < 24 h, alerte terrain, nouveau compte). Sinon **absent**, pas replié. Réglage : Auto / Toujours replié / Masqué. | Tests unitaires des règles d'affichage. |
| Carrousel personnalisable | Réglages, ordre et blocs masqués conservés ; le bandeau déplié **est** le carrousel actuel. | Test de non-régression `dashboardPrefs`. |
| Enregistrement unifié | Le moteur est **déjà unique** : les trois chemins (Enregistrer sur la carte, Démarrer dans Sortie, Session pilote) appellent la même fonction `begin()` puis `recorder.start()`. Les lots ne touchent que l'interface, jamais `rideRecorder.js`. Raccourcis conservés. | Test : tous les points de départ passent par `begin()` ; seule la session pilote ajoute son option `pilot`. |
| Jamais d'interruption | `rideRecorder` est un module indépendant des écrans (service de premier plan Android, état sauvegardé, `restore()` à la réouverture). Changer d'onglet, de cockpit ou d'interface ne le démonte pas. **La bascule ancienne/nouvelle interface est refusée tant qu'une sortie est en cours.** | Tests : 20 changements d'onglet/cockpit pendant une sortie simulée, 0 point perdu, chrono continu (`recorder.test.js` étendu). |
| Retour à l'ancienne interface | Interrupteur `navV2` (Paramètres › Confort), ancienne barre conservée dans le code pendant toute la transition. Lots 1 à 3 livrés **éteints par défaut** : seb les allume sur son téléphone. Suppression de l'ancienne interface seulement sur son accord explicite. | Test : bascule dans les deux sens, aucune donnée modifiée. |
| Textes 14 à 16, gants | Échelle (voir lot 0) : texte courant 14 à 16, secondaire ≥ 13, jamais < 12 ; commandes ≥ 56 px, boutons de sortie 76 px. Aujourd'hui 515 déclarations de taille sur 1 096 sont < 14 (110 sont ≤ 11). | Script d'audit déterministe (taille, cibles) avant/après. |
| Droits, tarifs, données | Interdit de toucher `src/pro/*`, `firestore.rules`, `features.js`, les prix et le schéma `mtb-v1`. Seule ajout : de nouvelles clés de préférences (échelle de texte, main, gants, `navV2`, bandeau). | Test de non-régression : matrice des droits (chaque fonction Pro/gratuit) identique avant/après ; revue de diff interdisant ces fichiers. |
| iPhone web | Aucune fonction native supposée. Voir le protocole réel (section 4). | Résultats consignés par un testeur sur iPhone. |

## 2. Lots indépendants

Chaque lot : une branche, un thread, tests ciblés, une revue, une mise à jour OTA JavaScript seule (aucun module natif), éteint par défaut quand il change la navigation. Un lot ne dépend pas du suivant pour fonctionner.

### Lot 0 : Confort général et accessibilité (visible tout de suite, utile à toute organisation)
- **Contenu** : échelle de texte (Standard / Confort / Grand) appliquée aux jetons de `theme.js` puis, écran par écran, aux ~515 tailles codées en dur sous 14 (carte, sortie, bandeau, calendrier, garage, Team d'abord) ; réglage « Main » (miroir des commandes flottantes et de la rangée du bas) ; réglage « Gants » (56 px, 76 px en sortie) ; « Réduire les animations » (suit le système + interrupteur : rotation de carte, défilement météo, transitions) ; `ConfirmDialog` à la place de 184 `Alert.alert` **sur les parcours critiques seulement** (fin et suppression de sortie, restauration, suppressions de données) ; `StateBox` pour chargements, vides et erreurs ; en-tête et retour « ‹ Carte » sur les écrans orphelins (Coach, Bien-être, Actualités, Amis) ; script d'audit `outils/audit-confort.mjs`.
- **Ne touche pas** : navigation, moteur GPS, droits.
- **Critères** : plus aucun texte important < 13, aucune commande de la carte et de la sortie < 56 px en mode Gants, Main gauche fonctionnel sur la carte et la sortie, animations coupées si le système le demande.
- **Tests** : audit avant/après, tests des préférences, captures des écrans principaux à 3 échelles de texte (pas de texte coupé), parcours de sortie complet.
- **Retour arrière** : chaque réglage a sa valeur « comme avant » ; défauts = Standard, Main droite, Gants éteint.
- **Estimation** : 8 à 11 jours-développement (le gros du coût : reprise des tailles, par script puis relecture écran par écran).

### Lot 1 : Nouvelle navigation
- **Contenu** : barre Carte · Calendrier · **Rouler** · Équipe · Moi ; Moi = Coach (séance du jour, bien-être, trophées) · Garage · Sorties (sorties passées, mes itinéraires, import et montres) · Réglages ; Équipe = Team · Amis · Fil, avec carte « Créer ou rejoindre une team » pour un compte sans team ; bouton central surélevé qui, dans ce lot, lance le départ actuel et affiche l'état « En cours » ; onglet toujours surligné ; anciens raccourcis, notifications et résultats de recherche redirigés (`routeDestination`) ; bulle « où est passé X ? » au premier lancement et recherche d'aide.
- **Ne touche pas** : l'intérieur des écrans Team, Coach, Garage, Calendrier.
- **Critères** : aucun écran orphelin, tous les points d'entrée actuels atteignables, appuis du tableau (total ≤ 25), onglet central « En cours » ramène au cockpit.
- **Tests** : `navigationHub`, `teamHome` et `piste` adaptés, test de couverture des destinations, 20 bascules d'onglet en sortie, bascule `navV2` dans les deux sens (refusée en sortie).
- **Retour arrière** : `navV2` éteint par défaut ; ancienne barre intacte.
- **Estimation** : 7 à 10 jours.

### Lot 2 : Enregistrement unifié et cockpits
- **Contenu** : feuille « Rouler » (Démarrer en tête, mode de cockpit, suivre un itinéraire, session pilote, préparation repliée, jamais bloquante) ; réglage « Démarrage direct » ; affichages « Pendant la sortie » **Carte** (existant), **Chiffres** (nouveau, chiffres ≥ 44 px) et **Écran noir** (`RideMinimal` existant), changeables en cours de sortie, dernier choix mémorisé ; raccourcis conservés (Enregistrer sur la carte, onglet Sortie, Session pilote préremplie).
- **Ne touche pas** : `rideRecorder.js`, les règles batterie (`rideLoad`, `power`), le garde d'écran du web (`WebShell`, à réutiliser et non à dupliquer).
- **Critères** : tous les chemins passent par `begin()` (la session pilote ajoute seulement son option) ; changer de cockpit ne coupe rien ; Statistiques et Minimal ne créent aucune animation en boucle.
- **Tests** : `recorder` et `arretSortieWeb` étendus, test d'équivalence des chemins vers `begin()`, rendu des 3 cockpits, parcours de sortie complet (Android) et protocole iPhone.
- **Retour arrière** : la feuille est derrière `navV2` ; les raccourcis actuels restent actifs.
- **Estimation** : 7 à 10 jours.

### Lot 3 : Bandeau contextuel et finitions
- **Contenu** : bandeau Prêt · Coach · Garage bâti sur le carrousel (déplié = carrousel actuel), règles « seulement si utile », repli dès que la carte bouge, contenu contextuel (avant sortie, après sortie « Dernière sortie », nouveau compte), compte gratuit : « Étirements du jour » à la place de la séance ; réglage Auto / Replié / Masqué ; mise à jour de l'aide, de la FAQ et des tutoriels (textes seulement ; **aucune vidéo régénérée**) ; décision finale sur « Itinéraire » en bouton flottant.
- **Critères** : budget de surface de la carte respecté, une seule couche à la fois (bandeau, feuille, menu), aucune tuile cadenassée. **Grand public** : glossaire de `proposition-finale.md` appliqué partout ; bouton « Pistes pour mon niveau » (réutilise `levelLoops.js` et `LoopPicker`, aucune donnée nouvelle) ; garage avec « Détails techniques » replié ; Team séparée en « Rouler entre amis » et « Compétition et performance » ; **test avec 5 personnes non expertes** (seuil 80 % de réussite, démarrage d'une sortie en moins de 20 s).
- **Tests** : règles d'affichage, mesure de surface, `dashboardPrefs`, captures.
- **Retour arrière** : réglage Masqué + `navV2`.
- **Estimation** : 6 à 8 jours (glossaire, « Pistes pour mon niveau », test utilisateurs inclus).

**Total : 28 à 39 jours-développement** (estimation de conception ; l'estimation du 16/12 « 20 à 28 jours » ne comptait ni l'échelle de texte appliquée à toute l'appli ni les tests iPhone). Ordre conseillé : 0, 1, 2, 3. Les lots 1 à 3 sont publiés éteints ; seb les allume, les essaie sur son téléphone, puis décide du défaut.

## 3. Maîtrise du quota et de la qualité
Un thread par lot, Sonnet effort moyen (effort élevé seulement pour un bug difficile), tests ciblés pendant le lot puis contrôles complets avant publication, scripts déterministes (audit, mesure de surface) plutôt que des relectures, une fiche `docs/modules/refonte-ui.md` mise à jour à chaque lot, aucune vidéo, voix ou 3D régénérée.

## 4. Protocole iPhone web (à exécuter sur un vrai iPhone ; je ne peux pas le faire d'ici)
Ne pas supposer que le Wake Lock fonctionne. Noter à chaque essai : modèle, version d'iOS, Safari ou application installée sur l'écran d'accueil, mode économie d'énergie.

| # | Essai | Résultat attendu | À consigner |
|---|---|---|---|
| 1 | Sortie de 30 min, écran sans toucher | Écran allumé grâce au Wake Lock, sinon repli vidéo muette ; verrouillage auto de l'appli après 20 s | Écran resté allumé ? Quel mécanisme ? |
| 2 | Mode économie d'énergie iOS activé | Même résultat, ou message clair | Le Wake Lock est-il refusé ? |
| 3 | Verrouiller l'écran 1 min puis revenir | Le GPS s'est arrêté (limite connue) ; **la sortie n'est pas perdue**, message de reprise clair, chrono cohérent | Points manquants, message affiché |
| 4 | Passer dans une autre application 2 min puis revenir | Récupération de la sortie, pas de doublon | Durée du trou GPS |
| 5 | Appel ou notification pendant la sortie | Retour à la sortie en cours | Sortie intacte ? |
| 6 | 10 changements d'onglet et 10 de cockpit | Aucune interruption, aucun point perdu | Chrono continu ? |
| 7 | Fermer l'appli de force puis rouvrir | Sortie récupérée (`restore`) | Récupérée ? |
| 8 | Bascule ancienne/nouvelle interface en sortie | Refusée avec message | Message affiché ? |

Si l'essai 1 ou 3 échoue, le cockpit Minimal est proposé sur Android seulement et iPhone affiche l'écran de garde existant. Côté Android, seb vérifie les mêmes points (hors Wake Lock) sur son téléphone, et le service de premier plan reste la référence.

## 5. À confirmer par seb avant le Lot 1 ou 2
Pro ou Premium dans les textes ; garder à la fois Rouler et Enregistrer ; « Itinéraire » en bouton flottant ou non ; météo dans le bandeau (gratuite ou Pro) ; prêt à accepter que le Minimal garde l'écran allumé sur iPhone.

## 4. Compléments après lecture de ChatGPT (16/12, 6 h)

- **Lot 0 seul d'abord** : résultats présentés à seb avant tout travail sur la nouvelle navigation.
- **Tests de non-régression à ajouter à chaque lot** : données et préférences conservées après mise à jour (clé `mtb-v1`), autorisations GPS, restauration d'une sortie interrompue (`restore()`), droits Team, anciens liens de partage.
- **Lot 2/3 (carte)** : « Pistes pour mon niveau » propose boucles **et** pistes individuelles **et** petits circuits (moins de 10 km) ; difficulté, distance et dénivelé affichés séparément ; donnée absente = « inconnu » écrit.
- **Lot 3** : accès rapide de remplacement quand le bandeau « Aujourd'hui » disparaît ; test à 5 personnes à refaire après corrections.
- **Garage** : formulation prudente, jamais « sûr » ; aucune donnée constructeur, réglage ni historique supprimé.
- **Batterie** : aucune annonce avant mesure.
- **Mesure** : relever les parcours réels (démarrer, trouver une piste, consulter ses activités) pour pondérer les appuis.
