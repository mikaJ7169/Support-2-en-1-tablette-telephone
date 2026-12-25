# Support de bureau 2-en-1 — HONOR MagicPad4 + Galaxy S23

Support paramétrique FreeCAD en **quatre pièces**, inspiré de la référence fournie : base large et basse, flancs galbés, dos ouvert, fine butée inférieure et traverse supérieure. La tablette et le téléphone sont en **paysage**, avec leurs faces avant dans le même plan incliné à **18° par rapport à la verticale**.

## Statut

Prototype CAO pour appareils **sans coque** par défaut. Les dimensions nominales des appareils sont renseignées, mais les positions des ports, des boutons et des zones de contact ainsi que les enveloppes de connecteurs sont des valeurs de gabarit à mesurer. Les cellules orange de `Parametres` identifient ces valeurs. Faire ces relevés et contrôler le tranchage avant l’impression définitive.

Aucun calcul de charge, de pression, de renversement ou coefficient de sécurité n’est utilisé.

## Pièces et STL

Les STL sont déjà orientés, avec le minimum Z réel du maillage à zéro.

| Pièce | Fichier | Encombrement orienté |
|---|---|---:|
| Base avec butée tablette | `STL/01_Base.stl` | 235,00 × 120,00 × 16,67 mm |
| Flanc gauche avec butée tablette | `STL/02_Flanc_gauche.stl` | 210,16 × 127,44 × 29,60 mm |
| Flanc droit avec guide tablette | `STL/03_Flanc_droit.stl` | 210,16 × 127,44 × 60,20 mm |
| Traverse avec appui et guide téléphone | `STL/04_Traverse_telephone.stl` | 239,15 × 33,20 × 56,85 mm |

Chaque pièce respecte la réserve de conception de **240 mm par axe**, soit 8 mm par côté dans le volume Bambu Lab A1 de 256 × 256 × 256 mm. La jupe et les supports doivent néanmoins être compris dans l’aperçu Bambu Studio.

## Contenu

- `Support_2_en_1_parametrique.FCStd` : feuille `Parametres`, assemblage, appareils de référence et copies orientées pour impression ;
- `Support_2_en_1_assemble.step` : assemblage STEP des quatre pièces du support, sans les appareils de référence ;
- `STL/` : un STL par pièce ;
- `views/assemblee.png` : aperçu de l’implantation ;
- `scripts/generate_support.py` : générateur FreeCAD 1.0 et contrôles reproductibles ;
- `docs/NOTICE_ASSEMBLAGE.md` : assemblage sans visserie ;
- `docs/BAMBU_STUDIO.md` : orientations et réglages de départ ;
- `docs/MESURES_A_VALIDER.md` : relevés nécessaires pour les coques, ports, boutons et capteurs ;
- `docs/VERIFICATION.md` et `docs/verification.json` : résultats CAO et maillage.

## Conception

- MagicPad4 globale : **273,4 × 178,8 × 4,8 mm** ; Galaxy S23 standard : **146,3 × 70,9 × 7,6 mm**.
- Surlargeur, surhauteur et surepaisseur de coque modifiables séparément pour chaque appareil.
- Tablette en bas, téléphone centré au-dessus, tous deux en paysage.
- Contacts sur le châssis inférieur, deux fines butées latérales basses par appareil et des patins arrière localisés, jamais sur la dalle.
- Dos très ouvert et absence de cadre autour des écrans.
- Deux guides USB-C indépendants à droite, avec entrées évasées et fentes supérieures pour les câbles.
- Dégagements de boutons paramétrables ; le bord supérieur du téléphone reste libre en paysage.
- Assemblage par tenons, mortaises et ergots, avec **0,20 mm** de jeu ; ni vis ni colle.
- Congés appliqués sur les contours et contacts lorsque le noyau OpenCascade les accepte.

## Régénération

Avec FreeCAD 1.0 et Python + Matplotlib disponibles :

```bash
SUPPORT_OUTPUT=. freecadcmd scripts/generate_support.py
```

Après modification de la feuille `Parametres` dans le fichier FCStd :

```bash
SUPPORT_INPUT=Support_2_en_1_parametrique.FCStd SUPPORT_OUTPUT=. freecadcmd scripts/generate_support.py
```

Le script reconstruit les formes à partir des cellules d’entrée. Les valeurs grisées sont des résultats dérivés informatifs. Pour inclure le test de variation de l’angle et des coques :

```bash
SUPPORT_OUTPUT=. SUPPORT_SMOKE_TEST=1 freecadcmd scripts/generate_support.py
```

## Sources dimensionnelles

- [HONOR MagicPad4 — spécifications officielles](https://www.honor.com/global/tablets/honor-magicpad-4/spec/)
- [Samsung Galaxy S23 — spécifications officielles](https://www.samsungmobilepress.com/media-assets/galaxy-s23?tab=specs)
- [Bambu Lab A1 — spécifications officielles](https://bambulab.com/en/a1/tech-specs)

Les contrôles CAO ne remplacent ni les mesures sur les appareils réels ni la vérification des couches, de la jupe et des supports dans Bambu Studio.
