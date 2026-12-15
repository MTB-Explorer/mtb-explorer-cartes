# Infos pratiques des bike parks

`infos.json` est lu par l'appli MTB Explorer à l'ouverture de la fiche d'un bike park (saison, horaires des remontées, prix du forfait, webcam). Le modifier ici suffit : pas de mise à jour de l'appli nécessaire.

Règles :
- uniquement des infos lues sur des sources officielles (station, exploitant, office de tourisme), citées dans `sources` ;
- champ absent si l'info n'est pas connue, jamais d'estimation ;
- changer `maj` (AAAA-MM-JJ) à chaque mise à jour : l'appli garde la copie la plus récente ;
- clé = identifiant du bike park dans l'appli (`bp-…`, voir src/data/poisFr.js) ;
- `debut`/`fin` = période d'ouverture continue de la saison `saison` ; le reste (pré-ouvertures, week-ends) va dans `periode`.

Après une modification, recopier dans l'appli avec `node scripts/bikeparks/sync.mjs` (copie hors ligne livrée à la prochaine OTA).

## Relevé des pistes (`pistes.json`, `COUVERTURE.md`)
Pistes de chaque bike park relevées sur les plans officiels (15/12/2026) : nom, couleur, difficulté officielle telle que publiée, source et millésime. `statut` : complet / partiel / illisible / introuvable. Une valeur `null` = non lisible ou non publiée (jamais estimée). Les parcs « introuvable » ou « illisible » sont à compléter quand le parc publie un plan lisible.
