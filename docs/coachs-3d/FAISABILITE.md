---
titre: Faisabilité des coachs photoréalistes (MPFB + Blender) et plan de la première étape
date: 2026-12-15
---
## 1. Ce qui a été vérifié ici (conteneur cloud, 4 cœurs, sans GPU)
- Blender 4.5.18 LTS s'installe et tourne en ligne de commande (`blender -b`).
- MPFB 2.0.18 (extension officielle) s'installe en ligne de commande ; un humain de base est créé (19 158 sommets) avec squelette « default_no_toes » en 0,3 s ; rendu Cycles CPU 540×960, 64 échantillons : **13 s** (scène nue). Script : `scripts/smoke_mpfb.py`. Rien de payant, aucun compte.
- Donc tout ce qui est scripté (création, pose, animation, rendu, encodage) peut se faire ici ou chez seb **sans interface**.

## 2. Photoréalisme : ce qui est réaliste d'attendre
- MPFB donne un corps et un visage crédibles « humain 3D de jeu/pub », avec peau (SSS), yeux, cheveux en cartes ou particules, vêtements CC0. Résultat : bon, mais pas indiscernable d'une photo (vallée dérangeante possible sur les visages en gros plan, mains et cheveux = points faibles).
- **Ressembler à l'image de référence** : MPFB n'importe pas une photo. On règle les curseurs (morphologie, visage, teint) et on compare à l'œil sur rendus face/profil ; on obtiendra une « ressemblance d'esprit » (barbe courte, cheveux bruns, queue-de-cheval, carrure), pas un clone du visage. À dire franchement à seb avant qu'il valide.
- Cycles : ici CPU, un plan 1080p fixe ~ 30-90 s/image (non bruité, 128-256 éch.) → une vidéo de 30 s à 30 i/s = 900 images ≈ 8-20 h CPU : **trop lent ici**. Sur le PC de seb (RTX 5070, OptiX) : ~2-6 s/image → 1 à 1,5 h par vidéo longue en 1080p. Astuce économe : rendre les boucles courtes (2-6 s, 1 répétition) en Cycles puis boucler/monter avec ffmpeg ; ou EEVEE (temps réel, très rapide, rendu un peu moins réaliste) pour les plans moyens.
- Vêtements : « noir + logo MTBE » = tee-shirt/legging CC0 de MPFB, logo en décalque sur la texture (faisable). Montre = petit objet modélisé à la main dans Blender (facile). Chaussures : asset CC0 MPFB.
- Limites : déformation des tissus sur mouvements extrêmes (squat profond, pompes) à corriger par poids de peau ; pas de simulation de tissu sauf besoin (coût de rendu).

## 3. Blender MCP : avis sécurité
Dépôt officiel `ahujasid/blender-mcp` lu en partie. Points : un outil `execute_code` exécute du Python arbitraire dans Blender (c'est le principe) ; écoute sur localhost:9876 ; intègre des services externes (Hyper3D/Rodin, Sketchfab, Meshy, fal… à clé API, souvent payants) ; télémétrie **désactivée par défaut** (consentement dans les préférences) ; mode sûr `BLENDER_MCP_SAFE_MODE=1` ; GPL-3 ; 10 000 lignes d'addon. Verdict : **utilisable mais inutile ici** : nos besoins se couvrent par des scripts Python `blender -b` versionnés et relus, qui sont plus reproductibles et moins chers en jetons que le pilotage interactif. Si seb tient à le connecter : installer depuis le dépôt officiel, laisser télémétrie et services externes éteints, `BLENDER_MCP_SAFE_MODE=1`, ne jamais mettre de clé.

## 4. Ce qui se fait ici / chez seb
| Tâche | Ici (cloud) | PC de seb (Win 11, RTX 5070) |
|---|---|---|
| Scripts de création des 2 personnages (MPFB), rig, vêtements, éclairage | oui | relance/retouche |
| Rendus de contrôle face/profil basse qualité | oui (~15-60 s) | |
| Choix final du visage (comparaison à l'image) | propose 2-3 variantes | **seb tranche** |
| Animations Mixamo (compte Adobe, téléchargement FBX) | non (compte Adobe de seb, conditions à accepter) | oui, ~5 min par animation |
| Animations à la main (squat, étirements…) | oui, en Python (poses clés + IK) | |
| Rendus finaux 1080p Cycles | non (trop lent) | oui, script `render_all.py` en un clic |
| Encodage mp4/WebP, intégration index.json | oui | |
| Test Android / iPhone | iPhone : version web ; Android : seb | oui |

## 5. Plan de la première étape (jalons, validation de seb à chaque *)
1. **Image de référence** reçue (BLOQUANT : introuvable dans le projet, voir rapport).
2. Génération des 2 personnages : variantes de visage 2-3 par coach en rendu de contrôle → *seb choisit*.
3. Habillage (noir + logo MTBE, chaussures, montre), cheveux/barbe/queue-de-cheval, éclairage studio sobre.
4. Rendus face + profil 1080p (sur PC de seb ou ici en 540p) → *validation visuelle* : STOP tant que seb n'a pas dit oui.
5. Squat (Mixamo si convenable, sinon main) + un étirement (quadriceps) par coach, boucle 4-6 s, vérification : alignement genoux/pieds, absence de glissement, pas de traversée.
6. Test d'intégration : un seul mp4 branché sur `squat` en environnement de test, lecture Android + iPhone web.
7. Seulement après accord : production en série des ~21-26 exercices au sol, puis (option) exercices sur vélo.

Estimation de jetons : scripts écrits une fois (~2 fils), le reste = rendus locaux gratuits.
