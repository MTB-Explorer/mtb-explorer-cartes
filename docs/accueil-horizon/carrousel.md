# Carrousel et haut de la carte : 4 propositions comparées

Étude seulement : aucune ligne de code de l'appli n'a été changée pour ce sujet. Maquettes statiques (360 × 740, même fond de carte réel, thème bronze, données fictives). Chaque proposition est montrée ouverte et réduite. Rien n'est mesuré sur téléphone.

En bref. Le « gros bandeau noir » n'est pas le carrousel : c'est l'en-tête de l'appli (62 px sur toutes les pages). Le carrousel est une carte flottante qui s'ouvre toute seule. Je recommande la proposition D (ma contre-proposition) : une seule pastille « Aujourd'hui » qui remplace l'en-tête sur la carte et le carrousel, et qui s'ouvre en 3 lignes qui mènent aux pages au lieu de les copier.

## 1. Ce que le code fait aujourd'hui

- Le bandeau noir = l'en-tête (App.js, HeaderPodium.js, HeaderDefi.js) : logo, classement des 20 premiers qui défilent, défi du mois avec ma jauge. 62 px, présent sur toutes les pages. Il avait été validé par seb le 10/12 (« Oui parfait », le défi du mois « en haut sur toutes les pages »).

- Le carrousel (Dashboard.js) : carte flottante d'environ 150 px posée sur la carte, qui s'ouvre toute seule 15 s après le lancement (réglable, ou « à la reprise », ou jamais). 8 fenêtres : Ma semaine, Dernière sortie, Mon coach, Mon programme, Étirements, Mes chiffres, Découvertes, Ma pratique. On glisse ou on touche les flèches. Déjà personnalisable : ordre, masquer, couleur, transparence, titre, délai.

- Deux entrées pour la même chose : l'ouverture automatique et la pastille « Aujourd'hui » (lot 3) qui rouvre le même carrousel.

- En haut de la carte, on empile donc : en-tête (62 px) + recherche + pastilles + carrousel (150 px). C'est cet empilement qui étouffe la carte.

## 2. Doublons : ce que dit le code

Ce qu'on veut y mettre | Où ça existe déjà | Verdict | 

Défi du mois, classement | En-tête (podium + jauge) ; Calendrier (bloc Défi, classement complet) | Déjà affiché 2 fois. Ne pas ajouter une 3e copie. | 

Dernière sortie, Performances (Ma semaine, Mes chiffres) | Moi (page d'accueil et Sorties) | Doublon du carrousel actuel. | 

Coach sportif (séance, programme, étirements) | Moi › Coach, Moi › Bien-être | Doublon du carrousel actuel. Seule la séance du jour a un intérêt au premier coup d'œil. | 

Prochains événements | Calendrier | N'est pas dans le carrousel actuel : l'ajouter crée un doublon. | 

Activités de la Team | Équipe | N'est pas dans le carrousel actuel : l'ajouter crée un doublon. | 

Ma pratique | Réglages | Doublon, aucune raison de la voir sur la carte. | 

Découvertes | Nulle part ailleurs | Seule fenêtre vraiment propre au carrousel. | 

Conséquence : la liste « informations à conserver » demandée par ChatGPT (défi, classement, dernière sortie, performances, coach, événements, Team) recopierait sur la carte presque tout ce que Calendrier, Équipe et Moi montrent déjà. Mon principe : la carte donne 3 infos qui servent maintenant, chacune est un raccourci vers sa page. Rien n'est supprimé de l'appli, rien n'est recopié.

## 3. Comparaison

Encombrement : hauteur de carte masquée, mesurée sur ces maquettes 360 × 740 (en-tête compris tant qu'il reste). Notes de 1 (mauvais) à 3 (bon). La colonne performance est une estimation par lecture du code, pas une mesure : à mesurer avec le protocole du rapport avant d'annoncer quoi que ce soit.

 | Fermé | Ouvert | Lisibilité | Accessibilité | Performance (estimée) | Facilité | Doublons | 

0 · Actuel | 62 px (en-tête) | 62 + 125 px | 2 | 1 glisser, auto-ouverture | 1 défilement des 20 photos + carte flottante | 2 | 1 | 

A · Horizon Widget | 40 px, 0 d'en-tête | ~105 px | 3 une info, gros chiffres | 2 glisser = geste caché ; ajouter ‹ › de 48 px | 2 | 2 5 fenêtres à faire défiler pour tout voir | 2 si on reste sur les fenêtres actuelles | 

B · Tableau rétractable | 34 px pleine largeur | ~255 px, pousse la recherche | 1 texte de 11-12 px, 4 tuiles | 1 dense, mal adapté gants / texte agrandi | 2 4-5 blocs à calculer d'un coup | 2 | 1 recopie Calendrier, Équipe, Moi | 

C · Carte immersive | 48 px (un bouton) | ~330 px | 3 en panneau | 2 bouton sans mot : à étiqueter | 3 rien tant qu'on n'ouvre pas | 1 on ne sait pas ce qu'il cache | 1 5 lignes = presque toute l'appli | 

D · Aujourd'hui (Claude) | 40 px, 0 d'en-tête | ~170 px (3 lignes) | 3 3 lignes de 14 px, cibles de 52 px | 3 pas de glissé, ordre de lecture simple, repli sûr si animations réduites | 3 un texte, 3 lignes calculées à l'ouverture | 3 c'est la pastille déjà publiée | 3 raccourcis, aucune copie | 

## 4. Mon avis sur les trois propositions

- Horizon Widget / A : bonne idée (surface graphite + finition bronze, repli automatique quand on touche la carte, logo discret). Deux réserves : « une info à la fois » oblige à glisser pour voir le reste (geste invisible, mal adapté aux gants), et sur 8 fenêtres on retrouve les doublons avec Moi. Garder le style et le repli automatique.

- B : le bandeau de 34 px est élégant fermé, mais déplié il redevient un mini-tableau de bord de 255 px qui repousse la recherche, avec du texte petit. C'est le plus fort en doublons. À écarter.

- C : le plus libre pour la carte, mais un bouton sans mot cache tout, y compris le défi du mois que seb voulait visible. Pour le grand public, « ce que je ne vois pas n'existe pas ». À garder seulement comme réglage « Masqué » (il existe déjà dans le bandeau Aujourd'hui).

- Le vrai gain commun : retirer l'en-tête noir de la carte (62 px, soit 9 % de l'écran), plus que n'importe quel carrousel plié.

## 5. Ma contre-proposition : D « Aujourd'hui »

- Une seule pastille sur la carte (celle qui existe déjà, « Aujourd'hui · … »), qui remplace l'en-tête noir sur la carte, le carrousel et l'auto-ouverture. Le logo y reste, discret.

- Ouverte : 3 lignes, pas plus : séance du jour (Coach), défi du mois et ma place, semaine en km. Chaque ligne est un raccourci vers Moi › Coach, Calendrier, Moi › Sorties : on ne recopie rien, donc aucun doublon et rien à entretenir.

- Se comporte bien : s'ouvre seule 4 s une fois par jour au lancement puis se replie ; se replie dès qu'on touche la carte ; jamais pendant une sortie ; pas d'ouverture si « réduire les animations ». Les modes Auto / Replié / Masqué déjà codés restent.

- Personnalisable avec les réglages déjà là (quelles lignes, ordre, masquer) : on réutilise la logique de Dashboard.js au lieu de la jeter.

- Style de ChatGPT repris : graphite semi-transparent, liseré bronze satiné (transparence simple à ~90 %, pas de flou : il n'existe pas sans recompiler l'appli).

Risques à connaître : (1) l'en-tête avec le podium des 20 visages a été choisi par seb le 10/12 ; le retirer de la carte déplace le classement vers le Calendrier (où le classement complet s'ouvre déjà). (2) Sur les autres pages (Calendrier, Équipe, Moi) je ne propose pas de toucher à l'en-tête pour l'instant. (3) Maquettes statiques : le comportement réel (repli au toucher, ouverture de 4 s) est à essayer sur téléphone.

## 6. Trois décisions pour seb

Question | Ma recommandation | 

1. Retirer l'en-tête noir (logo, podium, défi) sur la carte seulement ? | Oui. Le défi et ma place passent dans la pastille ouverte ; le classement complet reste dans le Calendrier. Les autres pages ne changent pas. | 

2. Que fait le carrousel de 8 fenêtres ? | Le remplacer par les 3 lignes de D. Ses contenus restent dans Moi. Alternative : le garder dans « Personnaliser » pour ceux qui l'aiment. | 

3. L'ouverture automatique au lancement ? | 4 s une fois par jour, puis repli ; ou jamais (la pastille suffit). | 

Si seb valide D : petit chantier (réutilise todayBanner.js et les calculs de Dashboard.js), à livrer éteint puis allumé après essai sur téléphone, comme les lots précédents. Aucun code ni publication avant son accord.



Maquettes interactives : carrousel.html (même dossier). Générateur : source/carrousel.py.
