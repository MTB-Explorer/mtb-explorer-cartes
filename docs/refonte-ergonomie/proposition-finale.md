# Proposition finale de Claude : Cap Terrain, pensée pour le grand public

Date : 16/12/2026. Statut : **proposition à soumettre à ChatGPT. Rien n'est commencé, aucune décision n'est prise sans seb.**

## Message à coller dans ChatGPT

> Voici la proposition finale de Claude pour la refonte de MTB Explorer. Elle doit être pensée pour le **grand public** : facile, compréhensible, sans jargon. Tu as déjà recommandé Cap Terrain avec les amendements A1 à A4. Pour chaque numéro de la section 8, réponds par **Accord**, **Accord avec réserve** ou **Désaccord**, avec une justification courte et, en cas de désaccord, ta contre-proposition. Signale aussi tout mot de l'appli qui te paraît encore trop technique, et dis, écran par écran (section 3), si tu es d'accord avec ma réponse à la question : « une personne qui n'a jamais utilisé MTB Explorer comprend-elle immédiatement où aller et quoi faire ? ». Documents : `rapport-pour-chatgpt.md`, `plan-par-lots.md`, `decisions.md`, `maquettes/comparatif.html`.

## 1. En six lignes (pour tout le monde)

1. Cinq boutons toujours en bas, toujours les mêmes : **Carte · Calendrier · Rouler · Équipe · Moi**.
2. L'appli s'ouvre sur la **carte**, comme aujourd'hui. Un petit bandeau « **Aujourd'hui** » n'apparaît que s'il a quelque chose d'utile à dire (un vélo à vérifier, la séance du jour, ta dernière sortie).
3. **Rouler** : un gros bouton au centre. On appuie, on démarre. Les options (itinéraire, session pilote, affichage) sont à côté, jamais obligatoires.
4. Pendant la sortie, trois affichages au choix : **Carte**, **Chiffres**, **Écran noir**.
5. Le garage et le coach sont à **un appui** depuis la carte. Rien n'est supprimé : tous les outils Team, gratuits et Premium, restent là.
6. On construit en 4 étapes indépendantes, **les trois dernières cachées derrière un interrupteur** pour revenir à l'ancienne interface à tout moment.

## 2. Règles « grand public » de cette refonte

| Règle | Concrètement |
|---|---|
| Un écran, une action principale | Un gros bouton évident par écran ; 5 choix visibles au plus ; jamais plus de 2 niveaux avant d'agir. |
| Des mots de tous les jours | Voir le glossaire ci-dessous. Pas d'abréviation sans explication (« D+ » devient « Dénivelé » en première lecture). Phrases courtes, le bénéfice d'abord. |
| Icône **et** mot | Jamais une icône seule. La barre du bas ne change jamais et ne cache aucun onglet. |
| Débutant d'abord, rien de caché | La question de départ « Tu roules comment ? » règle ce qui est mis en avant : un débutant voit le bandeau « Partir rouler » et la feuille Rouler avec un seul gros bouton ; un confirmé voit tout. Aucune fonction n'est retirée. |
| Texte lisible dehors | 14 à 16 pour le texte courant, jamais moins de 12 ; boutons faciles avec des gants. |
| Des erreurs qui expliquent | Ce qui s'est passé, puis quoi faire, en français simple (`StateBox`). Pas de message technique. |
| Premium sans pression | Le bénéfice en une phrase, une seule carte par écran, la mention de ce qui reste gratuit. Aucun blocage surprise. |
| Tester avec de vraies personnes | Avant d'activer par défaut : 5 personnes non expertes (dont un débutant et une personne de plus de 50 ans) font 6 tâches sans aide : démarrer une sortie, voir l'événement du week-end, ouvrir le garage, ouvrir le coach, inviter un ami dans la team, signaler un danger. Seuil : au moins 80 % de réussite, démarrage d'une sortie en moins de 20 secondes. |

**Glossaire : ce que la personne lit**

| Mot interne | Mot affiché |
|---|---|
| Cockpit | « Pendant la sortie » : Carte, Chiffres, Écran noir |
| Bandeau | « Aujourd'hui » |
| Feuille de départ | « Rouler » |
| Démarrage direct | « Partir en un appui » |
| Confort | « Confort et lisibilité » |
| Prêt à rouler | « Avant de partir » |
| Pisteur, Pilote, Trackwall | Noms conservés (décidés par seb), chacun avec une phrase d'explication sous le titre |

## 3. Les exigences « grand public » de seb, une par une

Maquettes : `maquettes/option-4-cap-terrain.html` (16 écrans) et la vue interactive `maquettes/comparatif.html`. Les organisations 1 à 3 n'ont pas été repensées pour le grand public : elles servent de point de comparaison.

| Exigence de seb | Réponse dans Cap Terrain | Où la voir |
|---|---|---|
| Interface moderne, accueillante, intuitive | La carte reste l'accueil ; une seule action principale orange par écran ; une phrase d'aide en clair (« Pour partir, touche le bouton orange Rouler »), sans fenêtre qui s'ouvre | Accueil, Rouler |
| Vocabulaire simple | Glossaire section 2 ; Facile / Moyen / Difficile au lieu de codes ; « Dénivelé » au lieu de « D+ » en première lecture | Tous |
| Icônes reconnaissables **avec** libellés | Aucune icône seule ; boutons de sortie = icône + mot (Pause, Danger, Terminer) ; barre du bas toujours avec mots | Sortie, barre du bas |
| Essentiel d'abord | Garage : « Presque prêt : 1 chose à vérifier » ; coach : la séance du jour ; sortie : chrono en grand | Garage, Coach |
| Fonctions avancées progressives | « Détails techniques » replié (garage), « Avant de partir » replié (Rouler), outils de course regroupés (Team) | Garage, Rouler, Équipe |
| Navigation cohérente | Même barre à 5 boutons partout, même retour, Moi toujours découpé en 4 | Tous |
| Pas de menu inutilement compliqué | 5 choix en bas, 4 dans Moi, 3 dans Équipe ; aucun menu à 2 niveaux avant d'agir | Moi, Équipe |
| Texte confortable | 14 à 16 pour le courant, option « Confort et lisibilité » (texte plus grand, main gauche, gants) | Réglages |
| Aucune connaissance technique | Démarrer = 1 gros bouton ; pas de réglage obligatoire | Rouler |
| Aide sans fenêtre intrusive | Phrases d'aide **dans la page**, repliables, jamais de fenêtre par-dessus | Accueil, Garage, Équipe |
| **Garage** | Mécanique complète conservée sous « Détails techniques (pour les passionnés) » ; réglages de suspension (Premium) et entretien restent à un appui | Garage |
| **Coach** | « Ta séance du jour », 3 étapes numérotées, un bouton « Commencer la séance » ; le pourquoi et la progression sont dessous | Coach |
| **Team** | Deux blocs séparés : « Rouler entre amis · gratuit » (Discussion, Nos sorties, Inviter) et « Compétition et performance » (Chronométrer, Analyser, Suivre ; Pisteur et Pilote expliqués en une phrase) | Équipe gratuit, Premium |
| **Carte** : un débutant trouve une piste à son niveau | Bouton « Pistes pour mon niveau » sur la carte : Je débute / Je roule / Confirmé, boucles vertes, bleues, rouges, noires. **Réutilise la fonction existante « Prépare un itinéraire »** (aucune donnée nouvelle) | Accueil, Pistes pour mon niveau |
| Fonctions professionnelles conservées | Aucun outil retiré (Pisteur, Pilote, Trackwall, Vidéo, En direct, Alertes, Garmin, import, réglages suspension) ; juste regroupés et repliés | Équipe Premium, Moi |

### La question de seb, écran par écran

« Une personne qui n'a jamais utilisé MTB Explorer comprend-elle immédiatement où aller et quoi faire ? »

| Écran | Réponse | Pourquoi |
|---|---|---|
| Accueil | Oui | Le bouton « Rouler » est indiqué par écrit ; « Pistes pour mon niveau » est visible sans chercher |
| Première visite | Oui | Un seul geste proposé : « Trouver une piste pour mon niveau » ; le reste attend |
| Carte et commandes | Oui | Bandeau replié en une ligne, « Itinéraire » et « Enregistrer » nommés |
| Rouler | Oui | « Démarrer » est le seul gros bouton |
| Pendant la sortie | Oui | Trois boutons avec un mot, utilisables avec des gants |
| Garage | Oui | « Presque prêt, 1 chose à vérifier » |
| Coach | Oui | Une séance, trois étapes, un bouton |
| Équipe gratuit | Oui | Un groupe d'amis n'a pas à comprendre les outils de course |
| Équipe Premium | **Oui, avec réserve** | Les mots Pisteur, Pilote, Trackwall restent du jargon de course : une phrase d'explication, à valider par un test |
| Calendrier | Oui | « Touche un jour pour le voir » |
| Réglages | Oui | « Confort et lisibilité » en tête |

**Limite honnête** : ces réponses sont **mon jugement sur des maquettes**, pas un test avec de vraies personnes. Le test à 5 personnes (section 2) est la seule vraie réponse ; il est prévu au lot 3 avant d'activer quoi que ce soit.

## 4. L'organisation retenue

- **Barre fixe** : Carte · Calendrier · **Rouler** · Équipe · Moi. Carte en accueil, calendrier réel conservé.
- **Aujourd'hui** : visible seulement s'il est utile, replié dès que la carte bouge, absent pendant une sortie ; il est bâti sur le carrousel personnalisable, conservé tel quel quand on le déplie. Compte gratuit : « Étirements du jour » à la place de la séance Premium, jamais de tuile cadenassée.
- **Rouler** : « Démarrer » en premier, préparation repliée et jamais bloquante ; le bouton central montre « En cours » pendant une sortie ; le raccourci « Enregistrer » reste sur la carte.
- **Équipe** : Team, Amis, Fil ; carte d'accueil pour qui n'a pas de team. **Moi** : Coach, Garage, Sorties, Réglages (mots courants, plus de « Progrès » ni de « Parcours »).

## 5. Les 4 lots

| Lot | Contenu | Estimation | Par défaut |
|---|---|---|---|
| 0 | Texte 14-16, gants, main gauche, animations réduites, messages d'erreur clairs, retour sur les écrans orphelins, audit automatique | 8 à 11 j | Actif (lisibilité) |
| 1 | Nouvelle barre, Moi, Équipe, état « En cours » | 7 à 10 j | Éteint |
| 2 | « Rouler », 3 affichages de sortie, « Partir en un appui » | 7 à 10 j | Éteint |
| 3 | Bandeau « Aujourd'hui », glossaire appliqué partout, aide et finitions, **test avec 5 personnes** | 6 à 8 j | Éteint |

Total **28 à 39 jours-développement** (estimation, non mesurée ; +1 jour pour le glossaire et le test utilisateurs).

## 6. Garde-fous

Aucune sortie interrompue (changement d'interface refusé en sortie) ; retour à l'ancienne interface à tout moment ; interdit de toucher aux droits, aux prix, aux données ; surface de carte libre ≥ 65 % ; pas de vidéo, voix ni 3D régénérée. **iPhone web** : aucune fonction native supposée, écran allumé non présumé, 8 essais sur un vrai iPhone avant toute activation (`plan-par-lots.md`).

## 7. Réponses par défaut aux points restés ouverts

Pro (et non Premium) dans l'appli tant que seb n'a pas tranché ; Rouler et Enregistrer gardés tous les deux ; « Itinéraire » reste en bas à gauche ; pas de météo dans « Aujourd'hui » au départ ; « Écran noir » sur iPhone web seulement si les essais d'écran allumé passent.

## 8. Points soumis à ChatGPT (répondre par numéro)

1. Commencer par le lot 0 seul, avant toute navigation ?
2. « Aujourd'hui » visible seulement s'il est utile (et absent sinon) plutôt que toujours replié ?
3. Garder Rouler **et** Enregistrer, à réévaluer après quelques semaines ?
4. « Itinéraire » reste en bas à gauche ?
5. Pro plutôt que Premium pour l'instant ?
6. Pas de météo dans « Aujourd'hui » au départ ?
7. Mes totaux d'appuis (aujourd'hui 26, Cap Terrain 25, non pondérés) sont-ils justes ? Quelle pondération par fréquence ?
8. « Écran noir » sur iPhone web seulement après essai réel ?
9. Mes estimations (28 à 39 jours, batterie) sont-elles optimistes ?
10. Quel risque de régression ai-je oublié (notifications, liens profonds, tutoriels, anciens raccourcis) ?
11. **Grand public** : le glossaire et les règles de la section 2 sont-ils suffisants ? Quels mots ou écrans restent trop techniques ? Le test à 5 personnes est-il bien dimensionné ?
12. **Carte** : « Pistes pour mon niveau » réutilise les boucles par niveau existantes (vert à noir, 10 à 40 km). Est-ce suffisant pour un débutant, ou faut-il aussi des pistes isolées ?
13. **Team** : la séparation « amis / compétition » te paraît-elle claire, et faut-il renommer Pisteur / Pilote / Trackwall pour le grand public (décision de seb) ?
14. **Garage** : le contenu de « Détails techniques » est-il bien celui que les passionnés attendent, sans rien perdre ?

## Annexe pour les développeurs

Le moteur d'enregistrement est déjà unique : tous les départs passent par `begin()` puis `recorder.start` (la session pilote ajoute l'option `pilot`). Les lots ne modifient pas `rideRecorder.js`. Interrupteur `navV2` (préférences locales, nouvelle clé uniquement). Garde d'écran web existant (`WebShell`, Wake Lock + vidéo de secours) à réutiliser. Détail, critères et tests : `plan-par-lots.md`.

## Réponse de ChatGPT (16/12/2026, 6 h) et ce qui en découle

ChatGPT recommande **définitivement Cap Terrain Grand Public** comme direction. Plus aucune autre organisation générale n'est à produire. Après validation explicite de seb : **commencer uniquement le lot 0**, présenter les résultats, puis seulement envisager la navigation.

| Point | Réponse | Suite retenue |
|---|---|---|
| 1, 3, 4, 6, 8, 12, 13 | Accord | Lot 0 d'abord ; Rouler et Enregistrer gardés ; Itinéraire en bas à gauche ; pas de météo dans « Aujourd'hui » ; écran noir iPhone après essai réel ; Pisteur, Pilote, Trackwall conservés avec sous-titres ; garage complet sous « Détails techniques » avec accès direct aux réglages de suspension |
| 2 | Accord | « Aujourd'hui » seulement s'il est utile, **avec un autre accès rapide aux outils quand il disparaît** (à prévoir au lot 3) |
| 5 | Réserve | Pro conservé pour l'instant ; ChatGPT préfère Premium commercialement, **à faire valider par seb** |
| 7 | Réserve | Mesurer les parcours réels ; pondérer : démarrer une sortie, trouver une piste, consulter ses activités |
| 9 | Réserve | 28 à 39 j = estimation, pas un délai ; **aucun gain de batterie annoncé avant mesure** |
| 10 | Complément | Vérifier aussi : données conservées après mise à jour, préférences personnalisées, autorisations GPS, restauration d'une sortie interrompue, droits Team, anciens liens de partage |
| 11 | Réserve | Test à 5 personnes = première évaluation qualitative ; corriger puis **refaire les essais** |
| 12 | Complément | Proposer aussi des **pistes individuelles et de petits circuits** : 10 km peut être trop long pour un débutant |

**Exigences de fond ajoutées**
- Ne jamais confondre difficulté technique, pente et longueur d'une piste. Un parcours conseillé à un débutant tient compte de la difficulté, de la distance, du dénivelé et des informations de terrain ; **une information inconnue est signalée clairement**.
- Garage : ne jamais dire qu'un vélo est « mécaniquement sûr » d'après le seul historique d'entretien (la phrase « Presque prêt » devient « Rien d'urgent d'après ton entretien », à formuler avec prudence).
- Sortie : Pause, Danger et Terminer restent toujours accessibles (exception assumée au principe d'un seul bouton principal).
- La simplicité ne passe jamais par la suppression d'une fonction ni le masquage d'une information de sécurité.
- Réglages : rubriques classées par besoin de la personne.
- ChatGPT précise que ses avis reposent sur la documentation et les maquettes, à confirmer par des essais réels.
