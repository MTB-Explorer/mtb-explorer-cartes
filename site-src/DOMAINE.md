# Brancher mtbexplorer.fr (à faire seulement après l'achat par seb)
1. seb achète mtbexplorer.fr (registrar au choix) et ajoute chez lui 4 enregistrements A vers GitHub Pages
   (185.199.108.153, .109.153, .110.153, .111.153) + CNAME `www` vers `mtb-explorer.github.io`.
2. Générer le site officiel à la racine du dépôt cartes :
   `python3 site-src/build.py --out . --base https://mtbexplorer.fr --cname mtbexplorer.fr`
   (écrit index/fonctions/pro/telecharger/faq-site/contact/testeurs, CNAME, canonical, og:url, sitemap.xml, robots.txt).
3. GitHub › dépôt › Settings › Pages › Custom domain = mtbexplorer.fr, cocher « Enforce HTTPS » (certificat automatique).
4. Ajouter mtbexplorer.fr dans Firebase Auth › domaines autorisés ; remplacer l'e-mail éventuel dans legal/editeur.js.
5. Vérifier qu'aucun fichier n'est supprimé avant fusion (git diff --stat ; piège de l'incident du 24/12).
Aperçu sans indexation : `--out /tmp/apercu --preview`.

# Lier compte téléphone et site (statut Pro)
Le site « Mon compte » (compte/) se connecte avec le MÊME compte Firebase que l'appli. RevenueCat identifie déjà l'abonné par l'uid Firebase
(appUserID = uid), donc le statut Pro est le même sur téléphone et site. Le navigateur ne doit jamais détenir la clé secrète RevenueCat :
un petit Worker Cloudflare (gratuit) vérifie le jeton Firebase puis interroge RevenueCat (`site-src/worker/pro-status.js`, testé).
À faire par seb (secrets et comptes = lui) :
1. Cloudflare › Workers › créer `mtbe-pro-status`, coller pro-status.js.
2. Variables : ALLOWED_ORIGINS = https://mtbexplorer.fr,https://mtb-explorer.github.io ; OPEN_BETA = 1 (tout compte connecté = Pro tant que la vente est fermée) ;
   secret RC_SECRET = clé secrète V1 de RevenueCat (saisie par seb dans Cloudflare, jamais dans le chat).
3. Renseigner l'adresse du Worker dans la page : variable MTBE_PRO_API de site-src/build.py (page compte), puis régénérer.
4. Firebase Auth › Domaines autorisés : mtbexplorer.fr. À l'ouverture de la vente : OPEN_BETA = 0.
