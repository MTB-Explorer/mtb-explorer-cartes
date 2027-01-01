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
