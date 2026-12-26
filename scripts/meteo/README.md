# Relais météo AROME (Météo-France)

But : fournir à l'appli la météo des lieux avec des données **gratuites et réutilisables commercialement** (Météo-France, Licence Ouverte Etalab 2.0, mention de la source), sans passer par l'offre gratuite d'Open-Meteo (non commerciale).

- `build_meteo.py` : lit AROME via le portail API Météo-France (clé), échantillonne un point tous les 0,05° et écrit une tuile JSON par carré de 0,25°.
- `.github/workflows/meteo.yml` : tâche toutes les 3 h, publication sur la branche `meteo-data` (commit unique réécrit).
- `test_build_meteo.py` : tests avec un faux serveur (aucune clé nécessaire).
- Appli : `src/map/meteoRelay.js` (dépôt Roue.caree.mtb) lit les tuiles ; si elles manquent ou sont trop vieilles (> 9 h), elle utilise le secours Open-Meteo (tant que la constante `WX_OPENMETEO_FALLBACK` le permet).

## Limites connues
- Pas d’orage ni de brouillard dans les icônes : le code météo est déduit de la nébulosité, de la pluie horaire et de la température.
- 48 h de prévision (AROME). L'onglet « 7 jours » montre les jours couverts ; ARPEGE (4 jours) pourra être ajouté ensuite.
- Les noms exacts des couvertures ne sont connus qu'avec la clé : le mode diagnostic (`--probe`) les liste ; adapter `CANDIDATES` si besoin.
- Forme des tuiles : `{v,run,at,times[48],p[25]}` ; `p` = 25 points (ligne = latitude, colonne = longitude) `{t,c,w,g,d,m}` (température °C, code météo, vent et rafales km/h, direction °, pluie mm). Case d'un point : `floor(lat*20)`, `floor(lon*20)` ; tuile = case // 5.
