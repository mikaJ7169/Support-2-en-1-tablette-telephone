# Réglages Bambu Studio recommandés — gabarit non validé

## Machine et matière

- Imprimante : Bambu Lab A1.
- Buse : 0,4 mm.
- Matière : PLA blanc.
- Couche initiale : 0,2 mm, à ajuster après essai d’adhérence.
- Couches courantes : 0,2 mm.

## Parois et remplissage

- Périmètres : 5.
- Couches supérieures : 5.
- Couches inférieures : 5.
- Remplissage : gyroïde 35 % ; plage admise 30–40 %.
- Ne pas augmenter le remplissage pour masquer un échec de stabilité : reprise du calcul avec la masse réellement affichée par Bambu Studio.

## Orientation et supports

- Importer l’unique STL fourni, déjà orienté avec le minimum Z à zéro.
- Ne pas le tourner sans refaire les contrôles d’encombrement et de surplomb.
- Utiliser les valeurs RX/RY/RZ et les cotes de `VERIFICATION.md` pour identifier l’orientation.
- Activer les supports uniquement après inspection des zones à plus de 45° ; privilégier les supports arborescents s’ils restent dans le volume.
- Jupe : 5 mm de réserve testée dans le rapport, à confirmer dans l’aperçu du slicer.
- Vérifier la hauteur totale, les collisions avec le chariot et l’adhérence de la première couche.

## Contrôle bloquant avant lancement

1. Renseigner toutes les mesures réelles et régénérer les fichiers.
2. Contrôler les boutons, capteurs, dalles, ports et connecteurs complets.
3. Dans l’aperçu Bambu Studio, supports et jupe compris, confirmer que toute la pièce tient dans 256 × 256 × 256 mm.
4. Relever la masse et le centre de gravité estimés, puis refaire le calcul de stabilité avec μ mesuré.
5. N’imprimer que si les CS renversement et glissement sont au moins égaux à 2 et si tous les dégagements sont validés.

Le fichier fourni est un **gabarit géométrique**, pas une autorisation d’impression.
