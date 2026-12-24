---
titre: Inventaire exercices Coach/Bien-être → vidéo actuelle → animation coach 3D
date: 2026-12-15
---

Sources : `src/exerciseLibrary.js`, `src/coach.js` (dépôt Roue.caree.mtb, branche m003) et `tutoriels/index.json` (dépôt cartes). Les vidéos actuelles (mannequin gris Xbot, voix o-f/o-h) restent en place ; rien ici ne les remplace avant validation de seb.

## A. Exercices hors vélo (26) — les coachs réalistes les font à pied/au sol

| id (index.json) | Exercice | Catégorie | Durée vidéo actuelle (s) | Animation plausible |
|---|---|---|---|---|
| squat | Squat poids du corps | Renfo | 287 | Mixamo: "Squat" (à corriger genoux/dos) |
| respiration | Cohérence cardiaque (respiration) | Bien-être | 214 | Pose assise + respiration, simple |
| planche | Planche (gainage) | Renfo | 308 | Créer à la main (pose tenue) |
| gainage-lateral | Gainage latéral | Renfo | 335 | Créer à la main (pose tenue) |
| pompes | Pompes | Renfo | 244 | Mixamo: "Push Up" (à vérifier alignement) |
| mollets | Étirement mollets | Étirement | 112 | Créer à la main |
| quadriceps | Étirement quadriceps | Étirement | 112 | Créer à la main (équilibre) |
| ischios | Étirement ischio-jambiers | Étirement | 172 | Créer à la main |
| fessiers | Étirement fessiers | Étirement | 112 | Créer à la main |
| chat-vache | Chat-vache (dos) | Mobilité | 64 | Créer à la main |
| rotations-thoraciques | Rotations thoraciques | Mobilité | 158 | Créer à la main |
| pigeon | Pigeon (fessiers/hanche) | Étirement | 173 | Créer à la main |
| squat-saute | Squat sauté | Renfo explosif | 360 | Mixamo: "Jump" partiel; sinon main |
| fentes-sautees | Fentes sautées | Renfo explosif | 431 | Créer à la main |
| pompes-explosives | Pompes explosives | Renfo explosif | 348 | Créer à la main |
| gainage-dynamique | Gainage dynamique | Renfo | 387 | Créer à la main |
| tirage | Tirage élastique | Renfo dos | 399 | Créer à la main (élastique) |
| pont-fessier | Pont fessier | Renfo | 322 | Créer à la main |
| fentes | Fentes | Renfo | 395 | Mixamo: lunge/"Standing Lunge" à vérifier |
| fente-basse | Fente basse (psoas) | Étirement | 172 | Créer à la main |
| respiration-3-expirations | 3 expirations longues | Bien-être | 42 | Idem |
| echauffement | Échauffement (général) | Échauffement | 26 | Mixamo: jog/jumping jack partiels |
| alimentation | Alimentation (conseil parlé) | Bien-être | 25 | Coach face caméra, gestes simples (Mixamo: "Talking") |
| hydratation | Hydratation (conseil parlé) | Bien-être | 31 | Idem |
| sommeil | Sommeil et récupération (conseil) | Bien-être | 34 | Idem |
| saut-marche | Saut sur marche (box jump) | Renfo explosif | 431 | Créer à la main |

## B. Exercices et conseils sur vélo (54) — catégorie « Préparation VTT »

Ils montrent le pilote sur un vélo (position d'attaque, freinage, virages, sauts, pumper, manual…). **Aucune animation Mixamo adaptée** : il faut un vélo 3D rigué (le vélo 3D de l'appli existe, mais en GLB pour three.js), des poses/mouvements créés à la main (IK mains/pieds sur vélo). C'est le gros du travail : à traiter en dernier, après validation des coachs et des exercices au sol. Durées actuelles : 20 à 50 s sauf `saut-marche` (hors vélo).

| id | Titre actuel |
|---|---|
| bunny-hop | Bunny hop |
| epingles | Épingles serrées |
| frein-avant-pente | Doser le frein avant en pente |
| freinage-urgence | Freinage d’urgence |
| marches | Descendre une marche |
| pedalage-rond | Pédalage rond |
| position-attaque | Position d’attaque |
| pumper | Pumper |
| racines-pierriers | Racines et pierriers |
| repetitions-cote | Répétitions en côte |
| slalom | Slalom entre plots |
| sortie-longue | Sortie longue |
| technique-montee | Technique de montée |
| virages | Virages à plat et relevés |
| zone2 | Zone 2 (endurance fondamentale) |
| manual | Manual (roue arrière) |
| premier-drop | Premier drop |
| surplace | Surplace |
| bmx-depart-grille | Départs de grille |
| bmx-manual-bosses | Manual sur les bosses |
| bmx-position-depart | Position de départ |
| bmx-pump-bosses | Pumper la section rythmique |
| bmx-sauter-double | Sauter un double |
| bmx-sprint-ligne | Sprint de la première ligne droite |
| bmx-tour-chrono | Tour complet chronométré |
| bmx-virage-releve | Virages relevés |
| xc-relances | Relances |
| xc-seuil | Seuil en côte |
| dh-descente-chrono | Descentes complètes chronométrées |
| dh-drop | Drops |
| dh-freinage | Freiner avant, relâcher dedans |
| dh-position-attaque | Position d’attaque |
| dh-reconnaissance | Descente de reconnaissance |
| dh-tables | Sauts en table |
| dh-virage-releve | Virages relevés |
| enduro-epingles | Épingles serrées |
| enduro-marches | Marches |
| enduro-montee-technique | Montée technique assise |
| enduro-position-attaque | Position d’attaque |
| enduro-racines | Racines et pierriers |
| enduro-speciale-chrono | Spéciale chronométrée |
| pump-doubles | Sauter les doubles |
| pump-manual | Manual entre deux bosses |
| pump-position | Position active |
| pump-pumper | Pumper sans pédaler |
| pump-tour-chrono | Tour chronométré |
| pump-virage | Virages relevés |
| rando-braquet | Choisir son braquet |
| rando-descente-controle | Redescendre en contrôle |
| rando-montee-reguliere | Montée régulière |
| rando-montee-technique | Passages techniques en montée |
| xc-cadence | Pédalage rond |
| xc-cotes-courtes | Répétitions en côte |
| xc-montee-assise | Position en montée |

## C. Écarts avec la liste de la mission (à créer, absents de l'appli aujourd'hui)

- Échauffement articulaire : mobilisation des épaules, rotation des bras, mobilisation du bassin, des chevilles, montées de genoux (seul `echauffement` général existe).
- Équilibre (unipodal), renforcement du dos (superman/oiseau-chien), gainage de base présent.
- Étirements : épaules, avant-bras, poignets, mobilité cervicale douce (absents ; quadriceps, ischios, mollets, fessiers, psoas, dos déjà là).
- Prépa physique par discipline (DH/Enduro/XC-VTTAE/BMX-Pump) = séances sur vélo ou composées d'exercices au sol déjà listés ; à décider avec seb si on veut des vidéos « hors vélo » dédiées.

## D. Règles à ne pas casser

Programmes, séries/repos (`programs.json`), protections fatigue/récupération/enfants-ados (`ageGroups.js`, `KID_SKIP`, `SPEED_EXERCISES`) : les vidéos illustrent, elles ne modifient aucun algorithme. Champs lus par l'appli : `exercises.<id>.video` (coach femme) et `.videoH` (coach homme).

## E. Intégration appli (analyse rapide, à faire APRÈS validation)

Aujourd'hui `video`=voix femme, `videoH`=voix homme (réglage « Voix du coach », clé `mtb-coach-voice`). Le choix « coach homme/femme » peut réutiliser ce même réglage (une seule préférence = voix + personnage), donc aucun changement de format d'index.json : on pointe `video`/`videoH` vers les nouveaux mp4 une fois validés. Hébergement : mp4 servis depuis raw.githubusercontent via commit figé (voir site-pages-videos) ; ~21 exercices × 2 coachs ≈ 42 mp4 ; poids cible mobile 720p ≈ 5-10 Mo chacun → 0,3 à 0.4 Go, hors Pages (limite 1 Go du site) : aucun coût.