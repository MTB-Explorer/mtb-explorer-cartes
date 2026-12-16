# Proposition finale : Cap Terrain (synthèse des deux analyses)

Statut au 16/12/2026 : **en attente du « go » explicite de seb. Rien n'est commencé.** Claude et ChatGPT convergent (d'après seb) sur l'organisation 4, Cap Terrain, avec les amendements A1 à A4. Cette page rassemble le tout et propose une réponse par défaut à chaque point resté ouvert, pour que seb puisse décider en un message.

## 1. Ce qui est arrêté (convergence)

- **Barre fixe** : Carte · Calendrier · **Rouler** (bouton central) · Équipe · Moi. Carte immersive en accueil, calendrier réel conservé en onglet.
- **Bandeau contextuel** (Prêt · Coach · Garage) sur la carte : visible seulement s'il y a quelque chose d'utile, replié dès que la carte bouge, jamais en sortie. Le carrousel personnalisable est conservé (le bandeau déplié est le carrousel).
- **Rouler** : feuille avec « Démarrer » en tête, préparation repliée (jamais bloquante), cockpit au choix (Carte, Statistiques, Minimal), « Démarrage direct » en réglage. Le raccourci « Enregistrer » reste sur la carte. Un seul moteur (`begin()`), jamais d'interruption d'une sortie.
- **Outils Team** tous conservés (gratuits et Premium) ; **droits, prix et données** intacts.
- **Retour arrière** : interrupteur `navV2`, lots 1 à 3 publiés éteints. Textes 14 à 16, commandes pour gants.
- **Réalisation en 4 lots indépendants** : 0 Confort et accessibilité · 1 Navigation · 2 Départ unifié et cockpits · 3 Bandeau et finitions (détail et critères : `plan-par-lots.md`). Estimation 27 à 38 jours-développement.

## 2. Points restés ouverts : ma réponse par défaut

| Point | Défaut proposé | Pourquoi |
|---|---|---|
| Pro ou Premium dans les textes | **« Pro »** pour l'instant | C'est le nom de l'abonnement déjà créé dans Google Play et des pastilles existantes ; renommer est une décision commerciale de seb, faisable plus tard en un seul endroit. |
| Rouler et Enregistrer en double | **Garder les deux** | Raccourci direct pour les habitués, feuille pour les options ; à réévaluer après quelques semaines d'usage. |
| « Itinéraire » | **Reste en bas à gauche** | Choix de seb du 07/12 conservé ; la variante « bouton flottant » n'est pas retenue. |
| Météo dans le bandeau | **Pas de météo** au départ | La météo des lieux est Pro et sa licence est à vérifier ; le bandeau n'affiche que des données locales. |
| Écran Minimal sur iPhone web | **À décider après l'essai réel** | Le Wake Lock n'est pas garanti ; Minimal est proposé sur iPhone seulement si les essais 1 à 3 du protocole passent. |

## 3. Ordre proposé

1. **Lot 0 d'abord** (confort et accessibilité) : utile quelle que soit la suite, sans toucher à la navigation ni au GPS, réglages éteints par défaut sauf la lisibilité du texte.
2. Lots 1, 2 et 3 ensuite, un par un, **publiés éteints** ; seb les allume sur son téléphone, les essaie, puis décide du défaut.
3. Protocole iPhone réel exécuté avant d'activer quoi que ce soit pour les testeurs iPhone.
