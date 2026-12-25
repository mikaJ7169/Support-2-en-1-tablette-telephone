# Mesures réelles à valider avant toute impression

Le gabarit ne doit pas être imprimé tant que les lignes marquées « bloquantes » ne sont pas renseignées et que les dégagements n’ont pas été contrôlés avec les appareils et les câbles réellement utilisés.

## 1. Appareils et coques — bloquant

Pour la HONOR MagicPad4 globale 12,3 pouces et le Samsung Galaxy S23 **standard**, sans confusion avec les versions Plus, Ultra ou FE :

- largeur, hauteur et épaisseur maximales, appareils seuls ;
- largeur, hauteur et épaisseur maximales avec chaque coque envisagée ;
- rayon des coins et déport éventuel des coques ;
- masse réelle de chaque ensemble appareil + coque ;
- planéité et zones du châssis arrière pouvant recevoir un appui sans déformation ;
- largeur des bordures actives autour de chaque dalle, notamment en bas, pour vérifier que les butées ne recouvrent aucun pixel.

Les dimensions nominales utilisées pour le prédimensionnement sont uniquement 273,4 × 178,8 × 4,8 mm pour la tablette et 146,3 × 70,9 × 7,6 mm pour le téléphone. En orientation paysage, la largeur du support utilise 273,4 mm pour la tablette et 146,3 mm pour le téléphone ; leurs hauteurs dans le plan sont respectivement 178,8 mm et 70,9 mm.

## 2. USB-C et câbles — bloquant

Pour chaque appareil :

- bord portant le port USB-C dans l’orientation paysage retenue ;
- position du centre du port depuis les bords gauche, bas et face avant ;
- largeur et hauteur de l’ouverture du port ;
- espace disponible autour du port pour le connecteur complet ;
- sens d’insertion et course nécessaire pour brancher et débrancher sans retirer l’appareil.

Pour chacun des **deux connecteurs USB-C complets réellement utilisés** :

- longueur, largeur et épaisseur maximales du surmoulage ;
- rayon et forme de la sortie de câble ;
- diamètre maximal du câble, y compris gaine et éventuelle protection ;
- longueur rigide derrière le connecteur ;
- effort de traction admissible sans endommager le port.

Il faut confirmer que les deux ouvertures indépendantes acceptent les connecteurs complets, que le rayon de courbure utile reste au moins égal à 20 mm et que la retenue ne transmet pas la traction au port.

## 3. Boutons et commandes — bloquant

Relever pour l’alimentation et chaque partie de la bascule de volume, sur les deux appareils :

- bord concerné ;
- position du centre et longueur de chaque bouton depuis deux bords de référence ;
- largeur, hauteur et saillie du bouton ou de la coque ;
- course d’appui et espace nécessaire pour un doigt ;
- zone à garder libre pour éviter tout appui accidentel lors de l’insertion et du retrait.

Les cotes correspondantes dans `Parametres` sont provisoires. Les dégagements doivent être déplacés et redimensionnés à partir de ces mesures, puis testés avec les appareils installés.

## 4. Zones à ne pas masquer — bloquant

Cartographier sur chaque appareil, avec coque le cas échéant :

- caméras avant et arrière, flash et capteurs ;
- microphones et haut-parleurs ;
- connecteurs autres que les deux USB-C utilisés ;
- grilles d’aération et zones de dissipation ;
- boutons, dalles et bords sensibles au toucher ;
- étiquettes ou surfaces arrière incompatibles avec un appui localisé.

Déplacer les patins arrière et butées hors de ces zones. Un dos ouvert ne suffit pas à garantir qu’un patin localisé ne masque pas une caméra ou un microphone.

## 5. Stabilité et impression — bloquant

- coefficient de frottement réel entre la base PLA et le bureau, à sec et avec poussière ;
- effort horizontal maximal raisonnablement applicable et point d’application ;
- masse réelle imprimée, obtenue dans Bambu Studio avec les réglages retenus ;
- centre de gravité de l’ensemble support + appareils + câbles ;
- orientation d’impression, jupe, supports et encombrement calculés dans Bambu Studio ;
- adhérence de la première couche et possibilité de retirer la pièce sans la déformer.

Le calcul de stabilité fourni avec le gabarit utilise une poussée de 10 N et un coefficient de sécurité exigé de 2. Toute valeur inférieure à 2 constitue un échec, même si le solide CAO et le STL sont géométriquement valides.
