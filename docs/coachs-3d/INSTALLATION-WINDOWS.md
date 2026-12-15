---
titre: Installation locale Windows 11 (gratuit) — Blender + MPFB (+ Mixamo)
---
1. **Blender** : va sur https://www.blender.org/download/ → « Blender 4.5 LTS » (installeur Windows). Vérifie que l'adresse est bien blender.org. Ouvre Blender une fois.
2. **GPU RTX 5070** : Edit › Preferences › System › Cycles Render Devices → choisis **OptiX**, coche la RTX 5070. (Mets à jour le pilote NVIDIA si Blender ne la voit pas : la 5070 demande un pilote récent.)
3. **MPFB** : Edit › Preferences › Get Extensions → cherche « MPFB » (éditeur MakeHuman Community, v2.0.x) → Install. Active-le. Ne coche PAS « Allow online access » sauf besoin : il est inutile.
4. **Assets MPFB** (peaux, vêtements CC0) : MPFB › « Assets » › Download (ou makehumancommunity.org) ; ne garder que les packs CC0.
5. **Mixamo** : https://www.mixamo.com avec un compte Adobe gratuit (ne me donne jamais le mot de passe). Aucune offre payante nécessaire.
6. **Récupérer les scripts** : dépôt mtb-explorer-cartes › docs/coachs-3d/scripts/. Test : dans le dossier Blender, `blender -b --python smoke_mpfb.py` doit écrire un PNG.
7. **Blender MCP** : facultatif, déconseillé (voir FAISABILITE.md §3).
Rien ne coûte d'argent. Dis-moi seulement si une étape affiche un prix.
