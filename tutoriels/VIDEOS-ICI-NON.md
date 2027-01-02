# Vidéos : pas dans ce dossier

Le site GitHub Pages est limité à 1 Go : les fichiers .mp4 des tutoriels et du coach
ne sont plus publiés ici depuis le 11/12/2026 (l'archive faisait 2,8 Go, déploiements expirés).

Ils sont servis par raw.githubusercontent.com depuis un commit figé de l'historique de main :
https://raw.githubusercontent.com/MTB-Explorer/mtb-explorer-cartes/bc1c6d5b0c6a0127f855a4abe94ac68f062de81f/tutoriels/<fichier>.mp4
(jsDelivr essayé puis abandonné : limite de 50 Mo par dépôt, erreurs 403.)

Ajouter ou remplacer une vidéo :
1. commit A qui ajoute le .mp4 dans tutoriels/ (< 100 Mo) ;
2. commit B qui le retire et met l'URL raw `/<sha de A>/tutoriels/...mp4` dans index.json
   (le sha change à chaque version : pas besoin de `?v=`) ;
3. fusionner la PR en mode « merge » (JAMAIS squash ni rebase) pour garder A dans l'historique de main.
Les affiches .jpg restent sur le site.

## Mise à jour 22/12/2026 : nouvelles adresses des vidéos
Les 243 vidéos sont maintenant servies par GitHub Pages depuis 3 dépôts publics : `mtb-explorer-tutos` (tutoriels), `mtb-explorer-coach-1` et `mtb-explorer-coach-2` (exercices du coach), à l'adresse `https://mtb-explorer.github.io/<dépôt>/<fichier>.mp4`. `index.json` pointe vers ces adresses. Les anciennes adresses (commit figé bc1c6d5 et autres) restent valides tant que l'historique de ce dépôt n'est pas réécrit. Ajouter une vidéo : la déposer à la racine du dépôt le moins rempli (Pages = 1 Go maximum par dépôt) et mettre son adresse dans `index.json`.

## Mise à jour 02/01/2027 : plus aucun lien vers un commit figé
Les 3 vidéos du coach qui n'étaient lisibles que via un commit figé (quadriceps v3, ischios v3, fessiers v4, ~9 Mo) sont maintenant dans `tutoriels/coach/` et servies par Pages. `index.json` et `index.html` ne contiennent plus aucune adresse `raw.githubusercontent.com/<sha>/` : l'historique du dépôt peut donc être réécrit sans casser les vidéos.
