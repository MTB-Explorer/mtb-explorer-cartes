---
titre: Prototype coachs photoréalistes — ComfyUI + Wan 2.2 Animate (PC de seb, RTX 5070 12 Go, 32 Go RAM)
date: 2026-12-15
statut: procédure NON testée (le conteneur n'a pas de GPU) ; sources = fiches publiques, à vérifier à l'installation
---
## Principe
Wan 2.2 Animate prend (1) une **image du personnage** (la photo du coach) et (2) une **vidéo de mouvement** (nos guides Blender) et produit une vidéo où CE personnage fait CE mouvement. Les visages, tenues et coiffures viennent de la photo ; les gestes viennent du guide 3D (donc contrôlés). Aucune IA sur le téléphone : on exporte des mp4 comme aujourd'hui.

## Fichiers prêts (dossier projet `coachs-3d/prototype/`)
- `reference/coach-homme.png`, `reference/coach-femme.png` : les deux coachs séparés (image noire validée). Résolution faible (visage ~90 px) : une version plus grande de la même image améliorera nettement la fidélité.
- `guides/guide-squat-homme.mp4` (3 s, 24 i/s, 480x832, caméra fixe 3/4, corps entier) et `guides/guide-etirement-quadriceps-femme.mp4`.
- Limites du guide : mannequin 3D imparfait (bras du squat asymétriques en vue 3/4, mains rigides). Le guide sert au mouvement, pas à l'apparence.

## Installation (gratuite, ~1 h, ~60 Go de disque)
1. **ComfyUI portable pour Windows** : github.com/comfyanonymous/ComfyUI (Releases, version « portable Nvidia »). Dézipper, lancer `run_nvidia_gpu.bat`. Mettre le pilote NVIDIA à jour (RTX 5070 = architecture Blackwell, il faut la dernière version portable de ComfyUI avec PyTorch CUDA 12.8+).
2. **ComfyUI-Manager** (gestionnaire d'extensions) puis installer : **ComfyUI-GGUF** (city96) et l'extension de prétraitement de pose (DWPose / ComfyUI-WanAnimatePreprocess selon le workflow choisi). Ne cocher que des extensions open source connues ; ne jamais coller de clé API.
3. **Modèle quantifié** : Hugging Face `QuantStack/Wan2.2-Animate-14B-GGUF`. Commencer par **Q4_K_M** (≈ 10-12 Go de VRAM d'après les retours d'utilisateurs). Fichier dans `ComfyUI/models/diffusion_models/`.
4. Fichiers associés (fiche du workflow) : encodeur de texte umt5-xxl, VAE Wan 2.1, éventuellement LoRA de vitesse « lightx2v ».
5. **Workflow** : modèle « Wan2.2 Animate » intégré aux modèles de workflow de ComfyUI (menu Templates) ou workflow GGUF publié (ex. civitai « wan22 animate native comfyui fast gguf »). Mode « motion transfer » (déplacer un mouvement vers un nouveau personnage), pas « remplacement de personnage ».
6. **Mémoire** : si « out of memory » → lancer ComfyUI avec `--lowvram`, réduire la résolution (480x832), 25 images par passage, quantification plus basse ; le déchargement vers la RAM CPU (32 Go) est géré par ComfyUI/l'extension (block swap).

## Prototype demandé (à faire par seb ou en session distante guidée)
1. Image = `coach-homme.png`, mouvement = `guide-squat-homme.mp4`, 3 à 5 s, caméra fixe, corps entier. Générer 3 essais.
2. Image = `coach-femme.png`, mouvement = `guide-etirement-quadriceps-femme.mp4`. 3 essais.
3. Garder le meilleur de chaque ; l'envoyer à Claude (ou le mettre dans le dossier projet) pour contrôle.

## Contrôles obligatoires avant validation (seb décide)
- Visage identique à la photo sur toute la vidéo (pas de dérive) ; coiffure, barbe, tenue, logo MTB Explorer stables.
- Anatomie et sport : genoux dans l'axe des pieds, dos neutre, talons au sol, pas de glissement des pieds, pas de membre déformé, mains et doigts corrects, étirement avec le bon pied tenu.
- Si le logo se déforme : le recoller en post-production, ou retirer le logo de l'image d'entrée.
- Un seul défaut sérieux répété = on s'arrête (pas de série).

## Licences à vérifier (rien n'est supposé acquis)
- Poids Wan 2.2 Animate (Wan-AI/Wan2.2-Animate-14B) : lire le fichier LICENSE de la fiche officielle (annoncé Apache 2.0 pour la famille Wan 2.2 : à confirmer, usage commercial inclus). La version GGUF hérite des conditions d'origine.
- ComfyUI (GPL-3), ComfyUI-GGUF, DWPose/YOLOX, SAM2 (Apache 2.0 annoncé), umt5-xxl, VAE Wan, LoRA lightx2v : noter chaque licence ici avant tout usage commercial.
- Les photos de coachs sont des images de référence créées par seb (images générées) : conserver la preuve de leur origine et de leurs conditions d'utilisation (outil qui les a générées).
- Aucun fichier tiers (Mixamo, vidéos de mouvement) redistribué dans le dépôt public.

## Après validation
Production en série (≈ 26 exercices au sol × 2 coachs puis séquences vélo), scripts ComfyUI sauvegardés en JSON, vidéos 1080p ou 720p compressées, miniatures WebP, branchées dans `tutoriels/index.json` (`video`/`videoH`) sans changer l'appli ; hébergement et règles de `site-pages-videos` inchangés.
