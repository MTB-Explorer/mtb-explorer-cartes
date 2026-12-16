# Proposition finale de Claude : Cap Terrain, à soumettre à ChatGPT

Date : 16/12/2026. Statut : **proposition, rien n'est commencé, aucune décision prise sans seb.**

## Message à coller dans ChatGPT

> Voici la proposition finale de Claude pour la refonte ergonomique de MTB Explorer. Tu as déjà recommandé Cap Terrain avec les amendements A1 à A4. Pour chaque numéro de la section 6, réponds par **Accord**, **Accord avec réserve** ou **Désaccord**, avec une justification courte et, si tu es en désaccord, ta contre-proposition. Signale tout chiffre ou affirmation que tu juges faux. Documents : `rapport-pour-chatgpt.md`, `plan-par-lots.md`, `decisions.md`, `maquettes/comparatif.html`.

## 1. Proposition en une phrase

Réaliser **Cap Terrain** en 4 lots indépendants, **d'abord le confort commun (lot 0)**, les trois lots de navigation et de sortie étant publiés **éteints** derrière un interrupteur `navV2` que seb allume lui-même, sans jamais toucher au moteur GPS, aux droits, aux prix ni aux données.

## 2. L'organisation retenue

- **Barre fixe** : Carte · Calendrier · **Rouler** (bouton central) · Équipe · Moi.
- **Carte immersive** en accueil ; calendrier réel conservé en onglet (1 appui pour l'événement du week-end).
- **Bandeau contextuel** (A1) Prêt · Coach · Garage, affiché seulement quand il y a quelque chose d'utile (entretien à surveiller, séance du jour, dernière sortie de moins de 24 h, alerte, nouveau compte), replié dès que la carte bouge, absent en sortie. Il est bâti sur le carrousel personnalisable, qui est conservé tel quel quand on le déplie. Compte gratuit : « Étirements du jour » à la place de la séance Pro, jamais de tuile cadenassée.
- **Rouler** : feuille avec « Démarrer » en tête, préparation repliée et jamais bloquante (A3), cockpit au choix Carte / Statistiques / Minimal, « Démarrage direct » en réglage ; le bouton central affiche « En cours » pendant une sortie (A2). Le raccourci « Enregistrer » reste sur la carte.
- **Équipe** : Team, Amis, Fil ; tous les outils gratuits et Premium conservés ; carte d'accueil pour un compte sans team (A4).
- **Moi** : Progrès (coach, bien-être), Garage, Parcours (sorties passées, import, montres), Réglages avec une section Confort.

## 3. Pourquoi c'est la bonne option (chiffres du code)

- Total d'appuis sur 11 tâches fréquentes : aujourd'hui 26, Terrain 27, Contextes 27, Cap 29, **Cap Terrain 25** (seule en dessous de l'existant).
- Elle respecte les décisions déjà prises (carrousel du 12/12, consigne « ne pas recréer de page d'accueil », boutons de carte du 07/12).
- Le moteur d'enregistrement est **déjà unique** (`begin()` puis `recorder.start`), donc unifier le départ est un travail d'interface, pas de GPS.

## 4. Les 4 lots (détail dans `plan-par-lots.md`)

| Lot | Contenu | Estimation | Par défaut |
|---|---|---|---|
| 0 | Échelle de texte 14-16, gants, main, animations réduites, boîtes de dialogue critiques, états de chargement, retour sur les écrans orphelins, script d'audit | 8 à 11 j | Actif (lisibilité) |
| 1 | Nouvelle barre, Moi, Équipe, état « En cours » | 7 à 10 j | Éteint (`navV2`) |
| 2 | Feuille Rouler, 3 cockpits, démarrage direct | 7 à 10 j | Éteint |
| 3 | Bandeau contextuel, aide et finitions | 5 à 7 j | Éteint |

Total **27 à 38 jours-développement** (estimation de conception, non mesurée).

## 5. Garde-fous

Aucune interruption d'une sortie (bascule d'interface refusée en sortie) ; retour à l'ancienne interface à tout moment ; interdit de toucher `src/pro/*`, `firestore.rules`, les prix et le schéma de données ; test de non-régression de la matrice des droits ; surface de carte libre ≥ 65 % ; textes courants 14-16, jamais < 12 ; commandes ≥ 56 px et boutons de sortie 76 px ; pas de vidéo, voix ni 3D régénérée. **iPhone web** : aucune fonction native supposée, Wake Lock non présumé, protocole de 8 essais sur un vrai iPhone avant toute activation.

## 6. Points soumis à ChatGPT (répondre par numéro)

1. **Ordre** : commencer par le lot 0 seul, avant toute navigation. D'accord ?
2. **Bandeau** : « seulement si utile » (absent sinon, pas replié) est-il préférable à un bandeau toujours replié ?
3. **Rouler + Enregistrer** : garder les deux comme raccourcis distincts, à réévaluer après quelques semaines ?
4. **« Itinéraire »** reste en bas à gauche (choix du 07/12), et non en bouton flottant. D'accord ?
5. **Pro ou Premium** : garder « Pro » dans l'appli tant que seb n'a pas tranché ?
6. **Météo** : ne pas l'afficher dans le bandeau au départ (fonction Pro, licence à vérifier) ?
7. **Appuis** : mes totaux non pondérés (section 3) sont-ils corrects ? Quelle pondération par fréquence d'usage proposes-tu ?
8. **Minimal sur iPhone web** : à proposer seulement si les essais d'écran allumé et de reprise passent. D'accord ?
9. **Estimation** de 27 à 38 jours et de l'effet sur la batterie (non mesurés) : trop optimistes ?
10. Y a-t-il un risque de **régression** que j'ai oublié (notifications, liens profonds, tutoriels, anciens raccourcis) ?
