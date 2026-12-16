import markdown,sys
sys.path.insert(0,'/tmp/work'); import gen
md=open('/tmp/work/site/rapport.md').read()
a,b=md.split('<!--MAQ-->')
H=lambda t: markdown.markdown(t,extensions=['tables'])
toolbar='<div class="bar"><label>Couleur :</label><button data-t="t-bronze" class="on">Bronze Horizon</button><button data-t="t-orange">Orange actuel</button><label>Main :</label><button data-h="d" class="on">Droite</button><button data-h="g">Gauche</button><label>Texte :</label><button data-x="n" class="on">Normal</button><button data-x="xl">Très grand</button></div>'
cells=''.join([
 gen.cell('0 · Actuel (publié 16/12)','Orange + graphite. Même fond de carte.',gen.actuel(),['« Enregistrer » ET « Rouler » : deux boutons pour la même action','Montagne « Menu » : ouvre Coach, Team… déjà dans Équipe / Moi','11 éléments flottants avant la barre du bas']),
 gen.cell('A · Bronze sobre','Le même écran, nettoyé et passé en bronze.',gen.va(),['Retire Enregistrer, la montagne-menu et « Tutoriel »','Recherche · Me localiser · 3D réunis en une capsule','Itinéraire en contour : le plein bronze est réservé à Rouler']),
 gen.cell('B · Horizon (recommandée)','La montagne devient le bouton Rouler.',gen.vb(),['Barre de recherche visible : un nouveau comprend sans deviner','« Me localiser » en bas, sous le pouce ; couches et filtres à portée','Médaille montagne = Rouler ; chrono pendant la sortie']),
 gen.cell('B · pendant la sortie','Même écran, sortie en cours.',gen.vb(True),['La médaille devient « 12:41 » : un seul bouton pour rouvrir la sortie','Rien d’autre ne bouge : mêmes boutons, mêmes places']),
 gen.cell('C · Sommet (immersion)','La montagne en grand, derrière la barre.',gen.vc(),['Effet « waouh » maximal, proche de l’idée de ChatGPT','Cache ~130 px de carte, là où l’on lit le plus','Plus fragile en gants, texte agrandi, plein soleil'])])
maq=f'<h2 id="maquettes">Les maquettes (mêmes dimensions, même fond de carte)</h2><p>Boutons ci-dessous : change la <b>couleur</b> (bronze ou orange actuel), la <b>main</b> (gaucher) et la <b>taille du texte</b> : toutes les maquettes suivent. Fais défiler vers la droite.</p>{toolbar}<div class="grid">{cells}</div><h3 style="margin-top:14px">Animation d’entrée proposée (4,2 s) : 4 images clés sur le vrai moteur de carte</h3>{gen.story()}'
html=gen.page(f'<div class="rep">{H(a)}{maq}{H(b)}</div>').replace('</style>','.rep table{display:block;overflow-x:auto}.rep h1{margin-top:0}</style>')
open('/tmp/work/site/index.html','w').write(html)
