---
titre: Piste vidéo IA locale pour les coachs photoréalistes (décision de seb, 15/12)
statut: à tester sur le PC de seb (RTX 5070), rien n'est testable dans le conteneur cloud (pas de GPU)
---
## Idée
Partir des images validées de seb (coach homme et femme, tenue noire) et les animer avec un modèle vidéo **ouvert et gratuit** qui tourne en local, en s'appuyant sur une animation 3D (Blender/Mixamo, déjà préparée) comme guide de mouvement pour que genoux, dos et pieds restent corrects.

## Candidats (à vérifier sur les fiches officielles avant tout usage commercial)
- **Wan 2.2** (Alibaba) : cité sous licence Apache 2.0 (usage commercial permis) ; version 5B réaliste sur 12 Go de VRAM. À confirmer sur la fiche Hugging Face.
- **LTX-2 / 2.3** (Lightricks) : tourne sur 12 Go en FP8 dans ComfyUI, rapide ; la licence est annoncée permissive par des blogs seulement → lire la licence officielle.
- Le guidage par pose/mouvement (vidéo vers vidéo, type « Fun-Control »/VACE pour Wan) n'est PAS confirmé dans les sources trouvées : c'est le point clé à tester.

## Risques honnêtes
- Un modèle vidéo génératif invente : mains, dents, vêtements et logo qui bougent, visage qui dérive d'une image à l'autre, jambes qui glissent. La vérification sportive des exercices reste obligatoire image par image.
- Le logo MTB Explorer risque de se déformer : prévoir de le recoller en post-production (Blender/ffmpeg) si besoin.
- Clips courts (quelques secondes), bouclés, 720p puis agrandis : pas de longue vidéo d'une traite.
- Les images de référence sont petites (visage ~90 px) : demander une version plus grande de la même image.
- Aucune dépense : modèles, ComfyUI et extensions gratuits ; seul coût = électricité du PC de seb.

## Test minimal (1 heure sur le PC de seb)
1. Installer ComfyUI (version portable Windows, gratuite) + modèle Wan 2.2 5B (ou LTX-2 FP8).
2. Image de départ = coach homme ; vidéo guide = squat 3D (Blender, faite par Claude, fond neutre, 4-6 s).
3. Générer 3 essais ; comparer à la photo : visage stable ? genoux alignés ? pieds sans glissement ?
4. Si bon : même chose pour la coach, puis un étirement. Sinon : abandon, retour aux robots gris, rien de perdu.
