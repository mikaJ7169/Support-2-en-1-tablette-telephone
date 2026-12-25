# Rapport de vérification du gabarit

## Verdict

**NON VALIDÉ POUR IMPRESSION.**

Le solide CAO peut être valide sans que le support soit imprimable ou stable. Les cellules orange de `Parametres`, les mesures de `MESURES_A_VALIDER.md` et le contrôle Bambu Studio restent bloquants.

## Solide et paramétrage

- Type du Body : `Solid`.
- Solides connexes : **1**.
- Validité noyau OpenCascade : **True**.
- Intersection volumique support/tablette : **0.000000 mm³** ; support/téléphone : **0.000000 mm³**.
- STL : **6232 facettes**, solide=True, non-variétés=False, auto-intersections=False, cotes identiques à l’orientation=True.
- Congés requis manquants : **aucun**.
- Contrôle géométrique global : **True**.
- Volume CAO : **616153.2 mm³**.
- Dimensions en position d’usage : **313.90 × 151.12 × 256.29 mm**.
- Tablette et téléphone : **paysage**, tablette en bas et téléphone au-dessus.
- Plan des faces avant : plan local Z=0 commun ; écart théorique **0,000 mm**, donc conforme à la tolérance de 0,5 mm par construction CAO, hors tolérances FDM.
- Dos tablette et téléphone : décalés indépendamment de `tablet_back` et `phone_back` pour tenir compte des épaisseurs et coques.
- Butée basse : **2.50 mm** de recouvrement maximal, à valider contre la bordure active de la dalle.
- Paroi courante : **3.00 mm** ; zones porteuses : base 12.00 mm et patins supérieurs à 5 mm.
- Rayon utile de guidage câble : **20.00 mm** par construction, sous réserve du diamètre et du connecteur réels.
- Retenues latérales : **4**, épaisseur **3.00 mm**, agissant sur le châssis en bas sur 8 mm ; jeu théorique avant contact **0.80 mm** par côté, zones et tolérances à valider.
- Indicateurs de validation : mesures=0, slicer=0, stabilité réelle=0 (1 requis pour chacun).

## Encombrement et orientations d’impression

- Volume machine : **256 × 256 × 256 mm**.
- Réserve de contrôle : **5 mm par côté en X/Y** et **5 mm en Z**, soit 246 × 246 × 251 mm, pour tenir compte de la jupe et des supports. Cette réserve ne remplace pas le calcul Bambu Studio.
- Orientations Euler testées : **376** ; orientations tenant dans le volume brut : **0**, avec réserve : **0**. Les 36 meilleures sont dans `orientations_impression.csv`.
- Encombrement minimal observé parmi les orientations testées : RX **70°**, RY **-45°**, RZ **0°** → **301.60 × 289.95 × 301.60 mm**.
- Orientation exportée, compromis contact/encombrement : RX **-70°**, RY **-90°**, RZ **60°**.
- Encombrement exporté : **277.33 × 139.96 × 313.90 mm** ; dépassements bruts X/Y/Z : **21.33 / 0.00 / 57.90 mm**.
- Tient dans le volume brut : **False** ; avec réserve : **False**.
- Surplomb estimé des triangles à plus de 45° : **8733.9 mm²** ; contact plan bas estimé : **1584.0 mm²**.
- Conclusion : **Aucune des 376 orientations testées ne tient même dans le volume brut de 256 mm**.

Le STL unique est exporté dans cette orientation, avec Z minimum à zéro. Si les cotes dépassent 256 mm ou la réserve, **il n’est pas déclaré imprimable**. Les supports générés par le slicer peuvent aggraver le dépassement.

## Stabilité rigide sous poussée horizontale de 10 N

Le calcul ci-dessous utilise volontairement le support **plein** à 1,24 g/cm³ : c’est un cas favorable de masse, pas une estimation de la pièce imprimée à 30–40 % de remplissage.

- Masse support plein : **764.0 g** ; masse totale avec appareils : **1382.0 g**.
- Centre de gravité global : X **0.7 mm**, Y **-41.1 mm**, Z **79.1 mm**.
- Point haut des appareils : **255.8 mm** ; bras de levier horizontal : **0.256 m**.
- Coefficients de sécurité au renversement : +X 0.779, -X 0.786, +Y 0.430, -Y 0.312.
- Cas défavorable : **-Y**, CS **0.312** ; exigé **2,000**.
- Glissement avec μ = **0.30** (hypothèse non mesurée) : CS **0.407** ; exigé **2,000**.
- Frottement minimal nécessaire pour CS=2 au glissement avec cette masse : **μ ≥ 1.475**.
- Masse totale minimale pour CS=2 au glissement avec μ=0,30 : **6796 g** ; au renversement dans le cas défavorable avec la géométrie actuelle : **8858 g**.
- Distance horizontale minimale entre CdG et bord de bascule pour CS=2 avec la masse actuelle : **377.3 mm**.
- Verdict stabilité : **NON CONFORME**.

Le cas plein surestime généralement la masse imprimée et ne constitue pas une borne conservative pour toutes les distributions de remplissage. Un calcul avec la masse et le centre de gravité réels est indispensable. Il faut revoir la base, un lest éventuel autorisé par le cahier des charges, le frottement ou le niveau de poussée ; aucune validation ne doit être déduite du seul fichier STL.

## Boutons, capteurs et câbles

- Quatre dégagements de boutons et deux guides indépendants sont paramétrés.
- Leur position est **provisoire** : les valeurs orange ne sont pas des mesures des appareils.
- L’hypothèse de ports USB-C sur le bord droit en paysage doit être confirmée pour les deux appareils.
- Les patins arrière localisés doivent être déplacés hors des caméras, microphones, haut-parleurs, capteurs et zones de chauffe après relevés.
- L’insertion/retrait, l’action des boutons, l’absence d’appui accidentel et le branchement sans dépose doivent être testés physiquement avant validation.

## Réglages et validation restante

Voir `BAMBU_STUDIO.md`. Le présent rapport est un contrôle CAO et un calcul de corps rigide, pas une certification mécanique, pas un calcul de tranchage et pas une validation des tolérances FDM.
