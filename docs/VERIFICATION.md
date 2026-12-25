# Vérification CAO et STL

**CONFORME_AUX_CONTROLES_CAO**

Volume A1 : 256 × 256 × 256 mm. Encombrement maximal contrôlé avec marge : 240.0 mm par axe.

| Pièce | Dimensions STL orientée (mm) | Facettes | Solide | Marge | Intersection appareils |
|---|---:|---:|---:|---:|---:|
| STL/01_Base.stl | 235.00 × 120.00 × 16.67 | 59232 | True | True | 0.000000 mm³ |
| STL/02_Flanc_gauche.stl | 210.16 × 127.44 × 29.60 | 27426 | True | True | 0.000000 mm³ |
| STL/03_Flanc_droit.stl | 210.16 × 127.44 × 60.20 | 45984 | True | True | 0.000000 mm³ |
| STL/04_Traverse_telephone.stl | 239.15 × 33.20 × 56.85 | 107904 | True | True | 0.000000 mm³ |

Intersection volumique maximale entre pièces dans l’assemblage : **0.000000 mm³**.

Les écrans sont dans le même plan par construction. Les contacts sont limités au châssis inférieur et à des patins arrière ; aucun cadre n’entoure les dalles.

Les surfaces de surplomb sont indicatives et ne remplacent pas l’aperçu des couches. Vérifier dans Bambu Studio chaque STL avec jupe et supports, puis confirmer les dégagements sur les appareils et connecteurs réels.


## Assemblage STEP

- Fichier : `Support_2_en_1_assemble.step`.
- Réimportation FreeCAD : **4 objets, 4 solides valides**.
- Volume : **409162.510 mm³** ; écart maximal de boîte englobante : **0.000000 mm**.
- Les appareils de référence ne sont pas inclus dans ce STEP.
