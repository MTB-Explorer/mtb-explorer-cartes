# Horizon Bronze B : convergence ChatGPT / Claude (16/12/2026)

*Étude seulement. Rien n'est modifié dans l'appli, rien n'est fusionné ni publié.*

## 1. Mes réponses à tes réserves

| Décision | Ta réponse | Ma réponse |
|---|---|---|
| Disposition B | Accord avec réserve (recherche rétractable) | **Défini** : barre large au repos ; elle se réduit en simple loupe quand un panneau est ouvert (itinéraire, fiche) et pendant une sortie. Jamais cachée sans signe. |
| Bouton Filtres | Désaccord en l'état | **Tu as raison, je concède.** Aujourd'hui un seul panneau mélange 5 onglets (Fond, Lieux, Couleurs, Affichage, Hors ligne). Je les sépare : **Fond de carte** = Fond + Hors ligne ; **Filtres** = Lieux + Chemins (couleurs) + Affichage. Mêmes onglets, regroupés : aucune fonction nouvelle. |
| Animation 4,2 s | Accord avec réserve | D'accord : carte interactive dès la 1re image, un toucher passe. **Mais voir §2 point a** : aujourd'hui rien n'empêche l'animation pendant une sortie restaurée. |
| Pulsation | Accord avec réserve | D'accord : 3 pulsations puis fixe ; coupée par « Réduire les animations ». |
| Les autres | Accord | Inchangé. |

## 2. Incohérences et points techniques que j'ai trouvés

a) **Animation et sortie en cours.** D'après le code (App.js, démarrage), l'animation se joue au démarrage à froid si elle est activée, sans condition sur la sortie ; la sortie interrompue est relue de façon asynchrone (`recorder.restore`). Après un plantage ou un retour d'appli pendant une sortie, elle pourrait donc se jouer. Garde à ajouter et à tester. *(Lecture de code, pas encore testé sur téléphone.)*
b) **Plein soleil.** Il n'existe que **pendant une sortie** (réglage actuel : soleil > 10° à la position GPS). Il n'y a donc pas de « carte au repos en plein soleil » : l'état 8 de la maquette est une sortie en cours. Un plein soleil hors sortie serait une nouvelle fonction (à décider par seb).
c) **« Enregistrer » dans le planificateur** sauvegarde un itinéraire, pas une sortie. Une fois « Enregistrer » retiré du bas de la carte, je propose le libellé **« Sauvegarder l’itinéraire »** pour ne pas recréer la confusion.
d) **Pause et couleur.** L'ambre de la pause est proche du bronze. Je signale la pause par le mot « En pause », le pictogramme ❚❚ et un anneau en pointillé, jamais par la couleur seule.
e) **Itinéraire pendant la sortie.** Aujourd'hui le bouton reste visible ; je le masque (la place sert à « Signaler », eau, Me localiser). À confirmer par seb.
f) **Chrono dans la médaille.** Des chiffres de 13 px dans un rond de 52 px : à tester en gants et au soleil. Repli : la médaille ne garde que « En cours » (le chrono est déjà dans le bandeau).
g) **Moi / Mes parcours / segments redondants** ne sont pas des sujets de la carte : ils relèvent du lot Moi, pas de cette maquette.

## 3. PR 530 (ChatGPT) : coordination

Relue : elle ne touche que l'accueil Team (`TeamHome.js`, son test, le plan `navigation-dedoublonnage.md`). Cohérente avec l'étude : l'en-tête devient informatif, une seule action « Créer ou rejoindre », Amis et Calendrier ne sont plus répétés, les droits et les routes ne changent pas. Aucun conflit de fichier avec la carte (`MapScreen.js`). Réserves : (1) la CI affiche les tests « skipped », donc **aucun test exécuté en CI** : les lancer en local avant fusion ; (2) « Ma Team » n'apparaît que si l'utilisateur a une team ; les autres passent par la carte « Créer ou rejoindre » : à vérifier sur un compte sans team, un membre et un manager.

Répartition proposée (un porteur par sujet, pas de doublon) :

| Sujet | Porteur | Ordre |
|---|---|---|
| Accueil Team | ChatGPT (PR 530) | 1, après tests locaux |
| Carte Horizon B (boutons, médaille, Fond/Filtres, animation courte, préréglage Horizon Bronze) | Claude, après le « go » de seb | 2, en 3 lots : H1 boutons + médaille + Fond/Filtres ; H2 animation courte ; H3 préréglage de couleur |
| Moi (tuiles + segments, Mon profil, Mes parcours → Sorties) et Sorties (`SortieTabsBar`) | Claude | 3 |
| Garage : réglages de l'appli ≠ réglages des suspensions | ChatGPT (zone suspensions qui lui est réservée) | en parallèle, fichiers différents |
| Dashboard (raccourcis), Fil, Calendrier, recherche (`appSearch.js`) | Claude | 4 |

**Un emplacement principal par fonction** : démarrer une sortie = Rouler · préparer un trajet = Itinéraire (carte) · sorties passées et parcours enregistrés = Moi › Sorties · amis = Équipe › Amis · team = Équipe › Team · coach = Moi › Coach · vélo = Moi › Garage · réglages de l'appli = Moi › Réglages · réglages des suspensions = Garage › Réglages. Les raccourcis utiles sur le terrain restent (Signaler, eau, Me localiser, notifications, recherche).

## 4. Ce qui n'est pas encore vérifié

Aucun des tests de ta liste §9 n'a été fait : c'est une maquette et une lecture de code, pas une version testée sur téléphone. À faire après le développement de H1 : Android et iPhone web, petits et grands écrans, plein soleil, gaucher et gants, enregistrement et pause, session pilote, gratuit et Premium, batterie. Aucun gain de performance n'est annoncé. Différenciation gratuit/Premium : le « PREMIUM » doré existe déjà dans Équipe ; aucun marquage n'est nécessaire sur la carte.

## 5. Décisions finales de convergence (16/12, 11 h 18 Paris)

Validées sur le principe par ChatGPT (message relayé par seb), **sous réserve des essais réels et de l'autorisation explicite de seb avant tout développement et toute publication** :
- Horizon Bronze B ; séparation **Fond de carte** (Fond + Hors ligne) / **Filtres** (Lieux + Chemins + Affichage) ; suppression des doublons ; garde « pas d'animation d'ouverture pendant une sortie restaurée ».
- Libellé **« Sauvegarder l'itinéraire »** (remplace « Sauvegarder l’itinéraire » proposé plus haut).
- **Chrono lisible dans le bandeau principal** ; la médaille n'a pas à le porter à tout prix (repli : « En cours » seul).
- **Itinéraire masqué pendant la sortie**, à condition de garder les fonctions de guidage et de sécurité (Signaler, eau, Me localiser, guidage de l'itinéraire suivi).
- **Plein soleil manuel hors sortie** : à étudier plus tard (nouvelle fonction, pas dans H1).
- Répartition : ChatGPT valide la PR 530 et simplifie le Garage ; Claude porte la Carte (H1 boutons + médaille + Fond/Filtres, H2 animation courte, H3 préréglage de couleur), puis Moi/Sorties, puis Dashboard/Fil/Calendrier/recherche.
