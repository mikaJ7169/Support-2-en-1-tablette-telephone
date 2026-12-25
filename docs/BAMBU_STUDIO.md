# Impression Bambu Lab A1 — PLA blanc

## Réglages de départ

- Imprimante : Bambu Lab A1, volume 256 × 256 × 256 mm.
- Buse : 0,4 mm ; matériau : PLA blanc.
- Couche initiale et couches courantes : 0,20 mm.
- Parois : 4 périmètres ; dessus et dessous : 4 à 5 couches.
- Remplissage : gyroïde 20 %, sans ajout de renfort massif.
- Jupe : 5 mm, à adapter après aperçu. Ne pas utiliser de radeau sauf nécessité constatée.

Ces réglages sont un point de départ, pas une validation de tranchage.

## Orientations des STL

Importer chaque fichier sans le tourner. Les STL ont été translatés pour que leur minimum Z réel soit à zéro.

| Pièce | Orientation | Appui et supports |
|---|---|---|
| `01_Base.stl` | Base sur le plateau, sans retournement | Grande face inférieure ; contrôler les petites zones sous la butée et les tenons |
| `02_Flanc_gauche.stl` | Face interne sur le plateau, rotation Y +90° | Grande face interne ; supports locaux seulement si l’aperçu en signale |
| `03_Flanc_droit.stl` | Face interne sur le plateau, rotation Y -90° | Guide USB-C orienté verticalement ; contrôler les congés et mortaises |
| `04_Traverse_telephone.stl` | Rotation X de 18°, fentes USB-C ouvertes vers Z+ | Grande face d’appui ; supports arborescents probables sous le bras et le logement du guide supérieur |

La traverse est dans l’orientation qui conserve à la fois une large face sur le plateau et les fentes de câbles vers le haut. Ne pas la coucher sur le côté pour supprimer les supports sans recalculer l’encombrement et les surplombs.

## Contrôle de chaque job

1. Sélectionner le profil A1 et le PLA blanc.
2. Vérifier que la pièce est bien posée à Z=0 et centrée sur la plaque.
3. Activer la jupe et les supports nécessaires, de préférence arborescents pour la traverse.
4. Inspecter les couches sous les guides, les butées, les patins et les mortaises.
5. Confirmer que la pièce, la jupe et les supports tiennent dans le volume machine. La réserve CAO de 240 mm par axe n’inclut pas, à elle seule, la géométrie générée par le trancheur.
6. Vérifier le temps, la masse et la facilité de retrait des supports sans fragiliser les parois fines.
7. Imprimer une première série à vitesse modérée, assembler à sec, puis ajuster les jeux si nécessaire.

## Ordre conseillé

Imprimer d’abord la base et le flanc gauche pour valider le comportement du PLA et les congés. Imprimer ensuite le flanc droit et la traverse, dont les guides demandent plus d’attention. Faire l’essai d’assemblage complet avant de fixer les réglages définitifs.
