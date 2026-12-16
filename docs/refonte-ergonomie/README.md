# Refonte ergonomique de MTB Explorer : étude (documentation seulement)

Étude de conception demandée par seb le 15/12/2026. **Aucune modification de l'appli, aucun déploiement.** En attente du choix de seb.

| Fichier | Contenu |
|---|---|
| [rapport-pour-chatgpt.md](rapport-pour-chatgpt.md) | Rapport complet (critique de A, B, C, proposition D, 3 organisations, recommandation, désaccords). À transmettre à ChatGPT. |
| [etat-des-lieux.md](etat-des-lieux.md) | Base vérifiée (m003 c5943a7), 13 défauts avec preuves, acquis, contraintes techniques. |
| [proposition-finale.md](proposition-finale.md) | Proposition finale de Claude, pensée pour le grand public : règles et glossaire, réponse à chaque exigence de seb, message prêt à coller dans ChatGPT et 14 points à valider. |
| [plan-par-lots.md](plan-par-lots.md) | Plan de réalisation de Cap Terrain en 4 lots indépendants : garanties, critères, tests, retour arrière, protocole iPhone. **Rien n'est commencé.** |
| [decisions.md](decisions.md) | Décisions déjà validées et 14 points à ré-arbitrer. |
| [maquettes/comparatif.html](maquettes/comparatif.html) | Comparatif interactif (4 organisations × 11 écrans + compléments (Cap Terrain version grand public : 16 écrans), mêmes données fictives et dimensions ; main gauche, zones sûres, texte +15 %). Pages séparées : `option-1-terrain.html`, `option-2-contextes.html`, `option-3-cap.html`, `option-4-cap-terrain.html`. |
| `maquettes/source/` | Générateur Python (`python3 generer.py`), sans service externe. |
