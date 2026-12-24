---
titre: Registre des sources et licences — coachs 3D (état au 2026-12-15)
---
Règle : original ou CC0 d'abord. Chaque ressource réellement utilisée sera ajoutée ici AVEC son lien et la date de téléchargement. « À vérifier » = ne pas utiliser avant contrôle.

| Ressource | Source officielle | Licence | Usage commercial | Remarques |
|---|---|---|---|---|
| Blender 4.5 LTS | blender.org / download.blender.org (sha vérifié par seb) | GPL-3 (logiciel) | Oui ; les images/vidéos/.blend produits t'appartiennent | Testé ici : 4.5.18 fonctionne en ligne de commande |
| MPFB 2.0.18 | extensions.blender.org/add-ons/mpfb (sha256 de l'archive = celui du lien officiel, vérifié) | Code GPL-3 ; **assets système (cibles, maillages, rigs, textures de base) CC0** (LICENSE.ASSETS.md du dépôt) | Oui (humains générés = CC0) | Les packs additionnels (vêtements, peaux, cheveux de la communauté MakeHuman) ont chacun leur licence : ne prendre que **CC0** ; vérifier la licence dans le fichier .mhclo/.mhmat de chaque asset |
| Blender MCP (ahujasid/blender-mcp) | github.com/ahujasid/blender-mcp | GPL-3 depuis 2.4.0 (MIT avant) | Oui | **Optionnel, non recommandé ici** (voir FAISABILITE.md §3). L'adresse « mcp-for-blender » donnée dans la mission n'est pas le dépôt cité par les docs ; utiliser le dépôt officiel ci-dessus |
| Mixamo (Adobe) | mixamo.com, compte Adobe gratuit | Conditions Adobe : animations/personnages utilisables dans des projets commerciaux, **redistribution des fichiers bruts interdite** | À reconfirmer dans les conditions en vigueur lors de l'inscription | Ne JAMAIS commiter les .fbx Mixamo bruts dans le dépôt public. On ne publie que les vidéos rendues. Animations retapées sur nos personnages = dérivés : garder dans un dépôt privé / sur le PC de seb |
| Textures, HDRI, décor | Poly Haven, ambientCG | CC0 | Oui | Préférés. HDRI d'atelier sobre ou décor 100 % procédural |
| Logo MTBE | /mnt/project-files/design/logo/mtbe/ (original seb) | Propriété seb | Oui | Texture du torse du vêtement, décalque |
| Polices | Aucune nouvelle prévue (texte ajouté en dehors de Blender : ffmpeg/Pillow avec la police déjà utilisée par les vidéos) | À reprendre de l'existant | | |
| Voix off | Existantes (Piper/Kyutai/…) : crédits déjà dans « Créations et crédits » de l'appli | Voir videos-coach-mannequin | | Inchangé |
| Vélo 3D | GLB de l'appli (Sketchfab, CC-BY, crédités) | CC-BY | Oui avec crédit | Pour les vidéos sur vélo, plus tard |

À ajouter en même temps que les personnages : mention des licences dans « Créations et crédits » de l'appli (Blender, MPFB, Poly Haven/ambientCG si utilisés) — une petite OTA texte.

## Voix off du coach Léo (squat, 18/12/2026)
Synthèse Piper (MIT) avec la voix « Pierre » du modèle fr_FR-upmc-medium, jeu de données UPMC, licence CC BY-SA 4.0 : https://huggingface.co/rhasspy/piper-voices/tree/main/fr/fr_FR/upmc/medium . Crédit à afficher dans « Créations et crédits » de l'appli (à ajouter lors de la prochaine mise à jour de l'appli).
