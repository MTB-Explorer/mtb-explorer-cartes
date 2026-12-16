import sys; sys.path.insert(0,'/tmp/work')
import gen,gen2
body=open('/tmp/work/site/convergence_body.html').read()
html=gen.page('<div class="rep"><h1>Horizon Bronze B : maquette de convergence</h1>'+body+'</div>').replace('</style>',open('/tmp/work/site/convergence_css.css').read()+'body{max-width:none}</style>').replace(gen.JS,gen2.JS2)
html=html.replace('</title>','</title><meta name="claude:search" content="Huit écrans de téléphone en maquette (ouverture, carte au repos, itinéraire, filtres, fond de carte, sortie en cours, en pause, gaucher, plein soleil) pour une appli de VTT, sur un fond de carte réel sombre avec des tons bronze.">',1)
open('/tmp/work/site/convergence.html','w').write(html)
