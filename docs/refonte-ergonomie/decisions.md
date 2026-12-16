# Décisions : déjà validées par seb / à ré-arbitrer

Source : mémoire du projet au 15/12/2026. Dépôt public : aucun prix ni identifiant de paiement ici. Rien n'est modifié par cette étude (ni prix, ni droits, ni abonnements).

## A. Déjà validées (la refonte doit les respecter)

| Sujet | Décision | Date |
|---|---|---|
| Offres | Gratuit + Pro uniquement. Modules à l'unité supprimés (PR 459). Massifs, Famille, Club inchangés. | 15/12 |
| Prix Pro | Tranché par seb le 15/12 (montants dans la mémoire privée du projet, volontairement absents de ce dépôt public). Vente éteinte jusqu'au « publie ». | 15/12 |
| Gratuit « réellement utile » | Carte complète, enregistrement et historique illimités, import Strava/Komoot/GPX, 1 vélo + 3D, entretien de base et jauges, calendrier (filtres et alertes compris), amis et fil, **toute la sécurité** (immobilité, Suis-moi, urgence, dépannage), Team (être ensemble + Discussion, manager gratuit : paramètres et invitations), étirements, heatmap verts/bleus. | 06-11/12 |
| Pro | Coach, programme, progression, cardio, bien-être complet, Pisteur / Pilote / chronos / vidéo / direct / compétitions de team, outils du team manager, réglages de suspension et garage multi-vélos, calendrier team et amis, sorties mythiques, météo des lieux, bilan du dimanche, couleur Type + difficulté, heatmap des rouges et noirs. | 06-12/12 |
| Pastilles PRO | Posées une seule fois par `ProLock` ; interrupteur dans Réglages › Options. | 11/12 |
| Team | Ouverte à tous (11/12). Accueil en cartes avec bénéfices, retour « ‹ Accueil Team ». Trackwall, droits par rôle en cours. | 15/12 |
| Accueil | Carrousel personnalisable décidé par seb le 12/12. Le guide de repérage dit : « ne pas recréer de page d'accueil ». | 12-15/12 |
| Boutons de carte | « Itinéraire » en bas à gauche, « Enregistrer » en bas à droite (choix de seb, 07/12). | 07/12 |
| Principes | Fiabilité avant quantité, aucune perte de fonction ni de donnée, Android natif + iPhone en version web, pas de dépendance native sans nécessité (casse l'OTA), aucun service payant. | permanent |
| Zones protégées | Suivi GPS, ordre des points, styles de difficulté, falaises, enrichissement carto de ChatGPT, découverte des massifs. | 15/12 |

## B. À ré-arbitrer par seb avant de lancer la refonte

1. **Vocabulaire : « Pro » ou « Premium » ?** Le code et Google Play disent Pro (`mtb_pro`), la demande et les cartes Team disent Premium. Une seule étiquette partout.
2. **Une vraie page d'accueil ?** La proposition D (« Aujourd'hui ») contredit la consigne « ne pas recréer de page d'accueil » et remplace le carrousel du 12/12. Variante prudente : garder le carrousel et ne l'ouvrir que depuis un onglet.
3. **Position de « Enregistrer » / « Rouler »** : en bas à droite (décision du 07/12) ou bouton central unique (D) ? Et mode gaucher par défaut ?
4. **Calendrier : onglet ou vue de la carte ?** Il est gratuit et central pour la fidélisation ; D le range en 3e vue de la carte.
5. **Météo sur « Aujourd'hui »** : la météo des lieux est Pro et sa licence reste à vérifier. Gratuit avec une source libre, ou ligne affichée seulement aux abonnés ?
6. **Batterie dans « Prêt à rouler ? »** : demande un module natif (`expo-battery`) donc une compilation Play ; absente sur la version web iPhone. Acceptable ou ligne supprimée ?
7. **Équipe visible dans la barre pour tout le monde** (D, Contextes) : cohérent avec « Team ouverte à tous », mais un compte sans équipe voit un onglet vide. Écran d'invitation à prévoir.
8. **Migration** des préférences du carrousel et des raccourcis du menu montagne vers la nouvelle organisation.
9. **Interrupteur de retour** (`navV2`) pendant la transition : oui/non.
10. **Ordre de passage** : accepter le « Lot 0 » (confort, tailles, boîtes de dialogue, onglet actif) tout de suite, indépendamment du choix d'organisation ?
11. **Cap Terrain (16/12)** : retenir l'organisation 4 comme cible, avec les amendements A1 à A4 du rapport (bandeau contextuel, état « En cours » du bouton central, feuille Rouler avec « Démarrer » en tête, carte d'accueil pour les comptes sans team).
12. **Deux démarrages (Rouler et Enregistrer)** : les garder tous les deux, ou ne garder que Rouler après une période d'essai ?
13. **« Itinéraire » dans les boutons flottants** (libère 52 px en bas) : accepter de modifier le choix du 07/12 ?
14. **Wake Lock sur iPhone web** : accepter que le mode Minimal garde l'écran allumé, en le disant clairement.
