# Mesures à valider avant l’impression définitive

Le modèle nominal utilise les dimensions constructeur des appareils sans coque. Les valeurs orange de la feuille `Parametres` sont des enveloppes de conception, pas des mesures des accessoires réels.

## 1. Appareils et coques

Pour la HONOR MagicPad4 globale et le Samsung Galaxy S23 **standard** :

- largeur, hauteur et épaisseur maximales avec chaque coque envisagée ;
- rayon des coins et éventuel déport de la coque ;
- bordures actives autour des dalles, notamment les bordures basses ;
- zones arrière planes pouvant recevoir les patins sans deformation.

Renseigner `tablet_case_w`, `tablet_case_h`, `tablet_case_t` et les paramètres équivalents `phone_case_*`. Les valeurs nulles correspondent aux appareils seuls. Vérifier après régénération que les quatre pièces conservent leur marge d’impression.

## 2. Ports USB-C et connecteurs complets

Les guides sont placés à droite par construction, avec une position de port initialement centrée sur le bord droit de chaque appareil. Relever pour chaque appareil :

- bord portant réellement l’USB-C dans l’orientation paysage choisie ;
- position du centre du port dans le plan et dans l’épaisseur ;
- espace disponible autour du port ;
- course nécessaire pour brancher et débrancher sans retirer l’appareil.

Pour chacun des deux connecteurs réellement utilisés :

- largeur, épaisseur et longueur du surmoulage complet ;
- diamètre maximal du câble et de sa protection ;
- longueur rigide derrière le connecteur ;
- rayon de courbure acceptable.

Ajuster `tablet_port_ratio`, `phone_port_ratio`, `connector_v`, `connector_n`, `cable_slot` et les longueurs de guides. Les enveloppes initiales de 18 × 12 mm et la fente de 6 mm ne sont pas des mesures constructeur. Essayer les deux branchements et retraits sans démonter le support.

## 3. Boutons d’alimentation et de volume

Relever la position et la saillie de chaque bouton avec les coques :

- tablette : `tablet_power_ratio`, `tablet_volume_ratio` ;
- téléphone en paysage : `phone_power_x`, `phone_volume_x` sur le bord supérieur ;
- longueur et largeur des zones libres : `button_relief_l`, `button_relief_w`.

Vérifier l’appui avec un doigt, l’absence de déclenchement accidentel pendant l’insertion et l’accessibilité téléphone installé en paysage.

## 4. Caméras, capteurs, micros et haut-parleurs

Cartographier les ouvertures et zones sensibles sur les châssis et à l’arrière. Déplacer si nécessaire :

- les patins tablette avec `tablet_pad_low`, `tablet_pad_high` et `tablet_pad_h` ;
- les patins téléphone avec `phone_pad_x`, `phone_pad_w` et `phone_pad_h` ;
- les butées latérales avec `side_stop_h` et `side_stop_t`, en vérifiant les haut-parleurs et micros des bords inférieurs ;
- les guides et dégagements de boutons.

Le dos ouvert ne suffit pas à garantir qu’un patin localisé ne masque pas une caméra, un microphone ou une grille. Contrôler aussi les connecteurs autres que les deux USB-C utilisés.

## 5. Assemblage et impression

- Essayer les tenons et ergots après impression, sans appareils, puis ajuster `assembly_clearance` et `snap_h` si nécessaire.
- Vérifier que les appareils se posent sur les châssis, butées latérales et patins sans contacter les dalles ni se décaler latéralement.
- Dans Bambu Studio, importer chaque STL sans le tourner et contrôler le tranchage avec jupe et supports.
- Confirmer que chaque job complet tient dans 256 × 256 × 256 mm et que la pièce se détache sans déformation.
- Essayer enfin la mise en place, le retrait et les manipulations courantes avec les deux appareils et les deux câbles.
