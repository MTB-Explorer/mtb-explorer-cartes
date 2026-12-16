# Écran d'accueil « Horizon Bronze » : étude de Claude

*16 décembre 2026 · étude seulement : l'appli n'a pas été modifiée, rien n'est fusionné ni publié.*

## 1. Le résumé en 30 secondes

- **Ma recommandation : la maquette B « Horizon ».** La montagne devient le bouton **Rouler** (une médaille dans la barre du bas), la recherche devient une vraie barre, « Me localiser » descend sous le pouce, et trois boutons qui faisaient doublon disparaissent (**Enregistrer**, la **montagne « Menu »**, **Tutoriel**). On passe de **11 éléments flottants à 8** sans rien perdre.
- **Le bronze : oui, mais en réglage, pas imposé.** Le bronze exact de l'appli est **#C99A62** (sombre) et **#8A5E34** (clair). Le thème bronze existe déjà depuis le 07/12. Je propose « Horizon Bronze » comme préréglage et comme choix par défaut des **nouveaux** comptes seulement, jamais appliqué de force à ceux qui ont déjà choisi leurs couleurs.
- **Ma montagne** : un vrai relief alpin (données d'altitude ouvertes déjà utilisées par l'appli), rendu une fois en 3D avec une lumière chaude, puis enregistré comme **image de 13 Ko** : zéro calcul sur le téléphone. La montagne actuelle du bouton Menu est une image de 104 × 43 pixels, donc floue sur les écrans récents.
- **L'animation d'entrée** est **déjà** interruptible, désactivable et compatible avec « réduire les animations ». Ce que je change : la durée (**8,5 s → 4,2 s**), plus d'écran photo à attendre, et une vraie carte utilisable dès la première image.
- **Ce que je ne peux pas affirmer** : l'effet réel sur la batterie et la fluidité d'un vrai téléphone. Rien n'est annoncé sans mesure ; le protocole de mesure est au §9.

## 2. Ce que j'ai constaté sur l'écran actuel (code du 16/12)

- **11 éléments flottants** sur la carte avant même la barre du bas : ☰, loupe, localiser, 3D, 3 pastilles (Tutoriel, Aujourd'hui, Pistes pour mon niveau), indicateur de zoom, Itinéraire, montagne « Menu », Enregistrer.
- **Doublons** : « Enregistrer » et « Rouler » démarrent la même sortie. La montagne « Menu » ouvre Coach, Team, Bien-être, Actualités, Amis et Publier, tous déjà accessibles par **Équipe** et **Moi** depuis Cap Terrain. Trois entrées pour préparer un trajet : Itinéraire, Pistes pour mon niveau, « Suivre un itinéraire » dans Rouler.
- **Animation d'entrée** : 8,5 s de vol (5 images clés avec nuages) après un écran photo ; réglage « Animation d'entrée » existant ; « Réduire les animations » la coupe ; un toucher la passe.
- **Mode gaucher, boutons de 48/56 px** (gants) et textes agrandis : déjà gérés par le lot 0 ; toute nouvelle disposition doit les respecter.

## 3. L'avis de ChatGPT et le mien, point par point

| Sujet | ChatGPT | Moi | Pourquoi |
|---|---|---|---|
| Identité graphite + bronze + sable | Adopter | **D'accord** | Le logo MTBE est déjà bronze, le thème bronze existe. Contrastes calculés : texte sable sur fond 16,9:1 ; bronze sur fond 7,8:1 ; texte sur bronze 7,3:1 (norme la plus stricte = 7). |
| Bronze sur les commandes principales | Partout | **Réservé** : plein bronze = Rouler + élément actif | Sur la carte, le bronze est **déjà un signal** (lueur des sentiers populaires, liseré du pied des massifs, anneau du dernier point). Si chaque bouton est bronze, ce signal se noie. |
| Couleurs de difficulté et d'alerte | Ne pas toucher | **D'accord** | Bronze ≠ jaune (écart de couleur 46), ≠ point GPS orange (43), ≠ rouge (64). Les dangers restent rouges. |
| Effets métalliques satinés, surfaces transparentes | Oui, discrets | **Transparence oui, flou et dégradés non** | Le flou et les dégradés demandent des modules natifs absents de l'appli (compilation Play au lieu d'une mise à jour instantanée) et coûtent du GPU sur la carte. Un liseré clair de 1 px en haut des boutons suffit pour le « satin » ; la transparence simple existe déjà (`overlay`). |
| Montagne 3D réaliste, précalculée | Oui | **D'accord sur le principe** | Image fixe = aucun GPU en continu. Je change la résolution et l'usage (voir §6). |
| Montagne liée au bouton Rouler | À étudier | **Oui, c'est le cœur de ma proposition** | Une seule action principale, une seule image de marque. En médaille de 58 px, pas en grande scène (la maquette C le montre : beau mais il cache ~130 px de carte). |
| Animation en 3 phases | Oui, courte | **D'accord, plus courte** | Voir §7. |
| Widgets, bandeaux rétractables, gaucher, gants, plein soleil, texte agrandi | Conserver | **D'accord** | Tout est conservé et testé dans les maquettes (boutons Main et Texte). |
| Itinéraire / Enregistrer / montagne centrale | À repenser | **Enregistrer disparaît, la montagne devient Rouler, Itinéraire reste** | Plus de doublon avec Rouler. |

Je n'ai lu que le texte de ChatGPT, pas ses maquettes éventuelles : là où il ne tranche pas (durée de l'animation, taille de la montagne), je donne mon choix et la raison.

## 4. Ma vision de l'accueil : « une carte calme, un seul geste évident »

1. **Une action principale par écran** : Rouler, la médaille bronze au centre de la barre.
2. **Le bronze veut dire « important »** : action principale et sélection. Le reste reste graphite et sable.
3. **Sous le pouce** : Me localiser, Itinéraire, Rouler en bas ; la recherche en haut, large et lisible.
4. **Un nouveau comprend sans explication** : mots courants, icône + mot, barre de recherche qui dit ce qu'elle fait.
5. **Tout ce qui est rare est replié** (Couches, filtres, aide), jamais supprimé.

Palette **Horizon Bronze** (tirée du thème existant, rien d'inventé) : fond #0E0A06 · surface #1A120C · bord #3A2A1B · texte sable #F6ECDF · texte discret #B9A48C · **bronze #C99A62** · bronze clair #E8C08A (détails) · texte sur bronze #1A120C. Sur fond clair : bronze profond #8A5E34 (5,6:1 sur blanc).

<!--MAQ-->

## 5. Organisation des boutons (sans doublon avec Rouler)

| Zone | Contenu | Remarque |
|---|---|---|
| Haut | **Barre de recherche** large + **Couches** (Fond, Lieux, Couleurs, Affichage, Hors ligne) | Remplace ☰ et la loupe ; mêmes écrans qu'aujourd'hui |
| Sous la recherche | Bandeau **Aujourd'hui** rétractable (chevron) | Auto / Replié / Masqué existent déjà |
| Côté du pouce | **3D** et **Filtres** (raccourci vers « Lieux à afficher ») | Miroir en mode gaucher. « Filtres » est un petit ajout, à valider |
| Bas de carte | **Itinéraire** (en contour) à un bord, **Me localiser** (grand) à l'autre | Le plein bronze est gardé pour Rouler |
| Barre du bas | Carte · Calendrier · **Rouler (médaille montagne)** · Équipe · Moi | Pendant la sortie : la médaille affiche le chrono et revient à la sortie |
| Retirés | Enregistrer, montagne « Menu », Tutoriel | Enregistrer = Rouler ; Menu = Équipe/Moi (Publier = Équipe › Fil) ; Tutoriel → Aide dans Moi › Réglages |

## 6. Ma montagne 3D

- **Relief réel** des Alpes (Oisans), tiré des données d'altitude déjà utilisées par l'appli, modelé en 3D une seule fois hors de l'appli, éclairé comme le relief de la carte (lumière chaude #FFD9A8), avec ombres douces, roche, végétation, neige en haut, et un **sentier bronze** qui monte au sommet. Le bas se fond dans le fond : **aucun cadre**.
- **Poids** : 13 Ko (version large 560 × 280) et 5 Ko (médaille 200 × 200), contre 2 Ko aujourd'hui. Aucune dépendance, aucun GPU en continu, compatible mise à jour instantanée.
- J'ai essayé le Ventoux, Sainte-Victoire, le Mont Blanc et l'Oisans : l'Oisans donne la silhouette la plus lisible en petit. **Choix de seb** : un massif générique (cette image) ou, plus tard, **une image par massif** découvert (même méthode, ~5 Ko chacune).

## 7. Animation d'entrée proposée (4,2 s)

| Temps | Phase | Ce qui se passe |
|---|---|---|
| 0 – 1,2 s | Découverte | Vue rasante du relief sur la vraie carte, dès la première image (plus d'écran photo) |
| 1,2 – 2,6 s | Prise de hauteur | La caméra monte et tourne de 40° |
| 2,6 – 3,6 s | Vue d'ensemble | Point haut, sans nuages à dessiner |
| 3,6 – 4,2 s | Ta carte | Atterrissage sur **ta position**, boutons qui apparaissent un à un, médaille qui s'allume une fois |

Règles : **un toucher passe l'animation à tout moment** ; la carte répond dès la première image ; coupée par « Réduire les animations » et par l'option existante ; jouée seulement au démarrage à froid, jamais pendant une sortie. Trois choix proposés dans Réglages : **Courte (défaut), Complète** (la version actuelle avec rotation 360° autour de ta position, que seb avait demandée le 08/12), **Aucune**. Si la carte met plus de 2,5 s à charger, on saute directement à la fin.

## 8. Contraintes Android et iPhone

- **Android** : toute la nouvelle interface se fait en JavaScript et en images : **mise à jour instantanée possible**, sans compilation Play. Pas de flou ni de dégradé natif (modules absents). Les boutons au-dessus de la carte (WebView) restent peu transparents (≈ 90 %) pour limiter le travail de composition.
- **iPhone (version web)** : Safari accepte le WebP ; zones sûres haut et bas à respecter (encoche, barre d'accueil) ; pas de vibration ; l'option « réduire les animations » du système devrait être lue par la page (à vérifier sur un iPhone réel). Le flou existerait en web mais ne serait pas identique à Android : je l'écarte aussi.
- **Accessibilité conservée** : mode gaucher (colonne de boutons et boutons du bas inversés), gants (48/56 px minimum), texte agrandi (la barre de recherche tronque son texte, les pastilles passent à la ligne), plein soleil (palette blanche existante ; l'anneau de la médaille reste visible), couleurs de difficulté et d'alerte inchangées.
- **Médaille Rouler** : l'image est décorative ; le bouton garde le nom « Rouler » lu par TalkBack/VoiceOver.

## 9. Performances et batterie : ce qui est sûr et ce qui ne l'est pas

**Sûr (compté)** : images ajoutées +16 Ko ; plus aucune montagne étirée à 2,2× ; 11 → 8 éléments flottants ; animation d'entrée divisée par 2 en durée (donc environ moitié moins de temps de rendu 3D incliné au démarrage, calcul sur la durée, pas sur l'énergie) ; pas de nuages à dessiner.

**Non mesuré (à ne pas annoncer)** : gain ou perte de batterie, fluidité sur téléphone d'entrée de gamme. Un point d'attention : la **pulsation de la médaille pendant la sortie** est une animation continue. Je propose **3 pulsations puis fixe** tant que la mesure n'a pas prouvé qu'elle est négligeable.

**Protocole de mesure** (1 h pour seb, sur son téléphone) : 3 démarrages à froid chronométrés (lancement → carte utilisable), ancienne et nouvelle version, même téléphone chargé à 100 % ; puis 30 min de sortie avec chaque version et comparaison du pourcentage de batterie. iPhone : même test sur la version web.

## 10. Avantages et inconvénients

| | A · Bronze sobre | **B · Horizon (reco)** | C · Sommet |
|---|---|---|---|
| Idée | Même écran nettoyé, passé en bronze | La montagne devient Rouler ; recherche visible | Grande montagne derrière la barre |
| Plus | Très peu de risque ; réalisable vite | Un seul bouton Rouler, reconnaissable ; recherche claire ; pouce | Effet de marque maximal |
| Moins | Pas de signature « montagne » sur la carte ; recherche toujours une loupe | Un nouveau comprend-il que la médaille est Rouler ? → mot « Rouler » dessous + test à 5 | Cache ~130 px de carte ; difficile en gants, texte agrandi, plein soleil ; plus lourd à maintenir |
| Effort (estimation, sans engagement) | 1–2 jours | 3–4 jours | 4–6 jours + tests de lisibilité |
| Risque batterie | Nul | Faible (médaille) | Faible à moyen (grande image) |

## 11. Décisions à prendre (avec ma recommandation)

1. **Disposition** : **B** (ou A si tu veux le minimum).
2. **Bronze** : préréglage « Horizon Bronze » + défaut des **nouveaux** comptes seulement. Les comptes existants gardent leur choix.
3. **Montagne** : image générique Oisans (ci-dessus), une image par massif plus tard.
4. **Animation** : Courte par défaut, Complète en option, Aucune.
5. **Retraits** : Enregistrer, montagne « Menu », Tutoriel (déplacé dans Aide).
6. **Bouton Filtres** : OK / pas OK.
7. **Pulsation** de la médaille : 3 fois puis fixe, jusqu'à mesure.
8. **Test de compréhension à 5 personnes** avant toute mise en route : « où démarres-tu une sortie ? ».

## 12. Garde-fous respectés

Aucune modification de l'appli, du moteur GPS, des abonnements ni des données utilisateur ; aucune fusion ni publication ; aucun outil payant (rendu 3D fait localement avec Three.js et MapLibre, données ouvertes). Maquettes : fond de carte réel (© contributeurs OpenStreetMap, OpenFreeMap, OpenMapTiles ; relief Mapzen/AWS Terrain Tiles), **couleurs de difficulté des sentiers fictives**, sortie du jour fictive. Dépôt public : aucune donnée commerciale privée.
