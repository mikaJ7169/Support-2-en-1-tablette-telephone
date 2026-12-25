# Support de bureau 2-en-1 — HONOR MagicPad4 + Samsung Galaxy S23

Gabarit paramétrique FreeCAD d’un support monobloc pour une tablette HONOR MagicPad4 globale 12,3 pouces et un Samsung Galaxy S23 standard, tous deux en paysage.

## Statut

**Gabarit de conception — ne pas imprimer avant validation des mesures réelles et des rapports de vérification.**

Les seules dimensions d’appareils utilisées comme données nominales sont :

- MagicPad4 globale : 273,4 × 178,8 × 4,8 mm, 450 g ;
- Galaxy S23 standard : 146,3 × 70,9 × 7,6 mm, 168 g.

Les positions des ports, boutons, caméras, microphones et haut-parleurs, les dimensions des coques et des connecteurs complets ne sont pas fournies. Les valeurs géométriques provisoires correspondantes sont identifiées dans la feuille `Parametres` et dans `docs/MESURES_A_VALIDER.md`. Elles ne constituent pas des mesures constructeur.

## Contenu prévu

- `Support_2_en_1_parametrique.FCStd` : feuille de paramètres et un Body Part Design contenant le support en un seul solide ;
- `Support_2_en_1_GABARIT_NON_VALIDE.stl` : unique STL dans l’orientation d’impression la moins défavorable trouvée, sans valeur de validation si le volume ou la stabilité ne sont pas conformes ;
- `views/` : vue assemblée avec appareils de référence et vue du support seul ;
- `docs/` : mesures à valider, réglages Bambu Studio, vérification du volume et de la stabilité ;
- `scripts/generate_support.py` : générateur et contrôles reproductibles avec FreeCAD 1.0.

## Régénération

```bash
SUPPORT_OUTPUT=. freecadcmd scripts/generate_support.py
```

Le document est construit avec des primitifs Part Design natifs dont les dimensions et placements sont liés par expressions à la feuille `Parametres`. Les appareils représentés uniquement dans les vues ne sont pas des pièces structurelles et ne sont pas enregistrés comme solides dans le document FreeCAD.

## Contraintes de conception

- une seule pièce, sans visserie, colle, inserts ou assemblage ;
- tablette en bas et téléphone au-dessus, tous deux en paysage ;
- écrans dans un même plan incliné, angle initial de 20° par rapport à la verticale ;
- câbles à droite avec deux chemins indépendants et rayon de guidage nominal d’au moins 20 mm ;
- dos ouvert, parois courantes d’au moins 3 mm et zones porteuses d’au moins 5 mm ;
- impression cible Bambu Lab A1, buse 0,4 mm, PLA blanc, volume 256 × 256 × 256 mm.

La conformité finale ne peut être déclarée qu’après mesures sur les appareils et câbles réels, contrôle dans Bambu Studio avec jupe et supports, et validation des calculs de stabilité avec les matériaux et frottements réels.
