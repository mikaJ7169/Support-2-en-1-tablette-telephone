import argparse
import csv
import math
import os
import sys

import FreeCAD as App
import Part


PARAMETERS = [
    ("Général", None, None, None, None),
    ("Angle par rapport à la verticale", "20 deg", "angle_inclinaison", "Modifiable", "Donnée de conception"),
    ("Jeu de montage", "0.8 mm", "jeu_montage", "Modifiable", "Choix de conception"),
    ("Jeu sous la traverse arrière", "2 mm", "jeu_base", "Modifiable", "Choix de conception"),
    ("Écart tablette/téléphone", "6 mm", "ecart_appareils", "Modifiable", "Choix de conception"),
    ("Marge latérale device/rail", "2 mm", "marge_laterale", "Modifiable", "Choix de conception"),
    ("Paroi courante", "3 mm", "paroi", "Minimum 3 mm", "Choix de conception"),
    ("Largeur des rails", "6 mm", "rail_largeur", "Modifiable", "Choix de conception"),
    ("Profondeur des rails", "8 mm", "rail_profondeur", "De z=15 à z=23 mm", "Choix de conception"),
    ("Altitude arrière des rails", "23 mm", "z_arriere", "Modifiable", "Choix de conception"),
    ("Altitude avant des rails", "15 mm", "z_rail_avant", "Modifiable", "Choix de conception"),
    ("Bas des traverses", "=-6 mm", "y_cross_bas", "Modifiable", "Choix de conception"),
    ("Hauteur des traverses basses", "6 mm", "cross_bas_h", "Modifiable", "Choix de conception"),
    ("Hauteur de la traverse haute", "4 mm", "cross_haut_h", "Modifiable", "Choix de conception"),
    ("Profondeur de base", "140 mm", "base_depth", "Modifiable", "Choix de conception"),
    ("Minimum Y de la base", "=-100 mm", "base_y_min", "Modifiable", "Choix de conception"),
    ("Épaisseur de base", "12 mm", "base_h", "Zone porteuse ≥ 5 mm", "Choix de conception"),
    ("Débord de base", "6 mm", "base_overhang", "Modifiable", "Choix de conception"),
    ("Congé extérieur de base", "4 mm", "fillet_exterieur", "3 à 5 mm", "Choix de conception"),
    ("Congé des zones de contact", "1.5 mm", "fillet_contact", "Minimum 1,5 mm", "Choix de conception"),
    ("Recouvrement des butées basses", "2.5 mm", "butee_bas_h", "Maximum 4 mm, dalle à valider", "Choix provisoire"),
    ("Épaisseur des butées", "1.5 mm", "butee_t", "Modifiable", "Choix de conception"),
    ("Tableau HONOR MagicPad4 globale", None, None, None, None),
    ("Largeur paysage", "273.4 mm", "tablet_w", "Nominale fournie", "Donnée utilisateur"),
    ("Hauteur paysage", "178.8 mm", "tablet_h", "Nominale fournie", "Donnée utilisateur"),
    ("Épaisseur", "4.8 mm", "tablet_t", "Nominale fournie", "Donnée utilisateur"),
    ("Masse", "450 g", "tablet_mass", "Nominale fournie", "Donnée utilisateur"),
    ("Surlargeur de coque", "0 mm", "tablet_case_w", "0 = sans coque", "À mesurer si coque"),
    ("Surhauteur de coque", "0 mm", "tablet_case_h", "0 = sans coque", "À mesurer si coque"),
    ("Surepaisseur de coque", "0 mm", "tablet_case_t", "0 = sans coque", "À mesurer si coque"),
    ("Téléphone Samsung Galaxy S23 standard", None, None, None, None),
    ("Largeur paysage", "146.3 mm", "phone_w", "Nominale fournie", "Donnée utilisateur"),
    ("Hauteur paysage", "70.9 mm", "phone_h", "Nominale fournie", "Donnée utilisateur"),
    ("Épaisseur", "7.6 mm", "phone_t", "Nominale fournie", "Donnée utilisateur"),
    ("Masse", "168 g", "phone_mass", "Nominale fournie", "Donnée utilisateur"),
    ("Surlargeur de coque", "0 mm", "phone_case_w", "0 = sans coque", "À mesurer si coque"),
    ("Surhauteur de coque", "0 mm", "phone_case_h", "0 = sans coque", "À mesurer si coque"),
    ("Surepaisseur de coque", "0 mm", "phone_case_t", "0 = sans coque", "À mesurer si coque"),
    ("Positions provisoires — remplacer par les mesures", None, None, None, None),
    ("Centre port tablette, coordonnée Y", "=tablet_h_total / 2", "tablet_port_y", "PROVISOIRE — centre géométrique", "Bloquant : mesurer"),
    ("Centre port tablette, coordonnée Z", "=tablet_t_total / 2", "tablet_port_z", "PROVISOIRE — mi-épaisseur", "Bloquant : mesurer"),
    ("Centre port téléphone, coordonnée Y", "=phone_y + phone_h_total / 2", "phone_port_y", "PROVISOIRE — centre géométrique", "Bloquant : mesurer"),
    ("Centre port téléphone, coordonnée Z", "=phone_t_total / 2", "phone_port_z", "PROVISOIRE — mi-épaisseur", "Bloquant : mesurer"),
    ("Bouton alimentation tablette Y", "=tablet_h_total * 0.68", "tablet_power_y", "PROVISOIRE — pas une mesure", "Bloquant : mesurer"),
    ("Bouton volume tablette Y", "=tablet_h_total * 0.40", "tablet_volume_y", "PROVISOIRE — pas une mesure", "Bloquant : mesurer"),
    ("Bouton alimentation téléphone Y", "=phone_y + phone_h_total * 0.72", "phone_power_y", "PROVISOIRE — pas une mesure", "Bloquant : mesurer"),
    ("Bouton volume téléphone Y", "=phone_y + phone_h_total * 0.28", "phone_volume_y", "PROVISOIRE — pas une mesure", "Bloquant : mesurer"),
    ("Longueur des dégagements boutons", "24 mm", "button_cut_length", "PROVISOIRE", "Bloquant : mesurer"),
    ("Largeur connecteur complet", "14 mm", "connector_w", "ENVELOPPE DE GABARIT", "Bloquant : mesurer les deux connecteurs"),
    ("Épaisseur connecteur complet", "9 mm", "connector_t", "ENVELOPPE DE GABARIT", "Bloquant : mesurer les deux connecteurs"),
    ("Diamètre câble", "4 mm", "cable_d", "ENVELOPPE DE GABARIT", "Bloquant : mesurer les deux câbles"),
    ("Jeu connecteur", "1 mm", "connector_clearance", "Modifiable", "Choix de conception"),
    ("Jeu câble", "0.5 mm", "cable_clearance", "Modifiable", "Choix de conception"),
    ("Jeu latéral de sortie", "2 mm", "cable_side_clearance", "Modifiable", "Choix de conception"),
    ("Rayon de courbure utile minimal", "20 mm", "rayon_courbure", "Exigence utilisateur", "À valider avec câble réel"),
    ("Frottement base/bureau", "0.30", "friction", "HYPOTHÈSE NON MESURÉE", "Bloquant : mesurer"),
    ("Poussée horizontale", "10 N", "push_force", "Exigence utilisateur", "Donnée utilisateur"),
    ("Coefficient de sécurité exigé", "2", "safety_required", "Exigence utilisateur", "Donnée utilisateur"),
    ("Mesures réelles validées (0/1)", "0", "measures_validated", "PROVISOIRE — 0 par défaut", "Passer à 1 après relevés et essais"),
    ("Encombrement slicer validé (0/1)", "0", "slicer_validated", "PROVISOIRE — 0 par défaut", "Passer à 1 après aperçu supports/jupe"),
    ("Stabilité réelle validée (0/1)", "0", "stability_validated", "PROVISOIRE — 0 par défaut", "Passer à 1 après calcul avec masse et μ réels"),
    ("Densité PLA en g/cm³ pour cas favorable", "1.24", "pla_density", "Hypothèse de calcul", "À confirmer"),
    ("Géométrie dérivée", None, None, None, None),
    ("Largeur totale tablette", "=tablet_w + tablet_case_w", "tablet_w_total", "Calculée", "Formule"),
    ("Hauteur totale tablette", "=tablet_h + tablet_case_h", "tablet_h_total", "Calculée", "Formule"),
    ("Épaisseur totale tablette", "=tablet_t + tablet_case_t", "tablet_t_total", "Calculée", "Formule"),
    ("Largeur totale téléphone", "=phone_w + phone_case_w", "phone_w_total", "Calculée", "Formule"),
    ("Hauteur totale téléphone", "=phone_h + phone_case_h", "phone_h_total", "Calculée", "Formule"),
    ("Épaisseur totale téléphone", "=phone_t + phone_case_t", "phone_t_total", "Calculée", "Formule"),
    ("Dos tablette", "=tablet_t_total + jeu_montage", "tablet_back", "Calculé", "Formule"),
    ("Dos téléphone", "=phone_t_total + jeu_montage", "phone_back", "Calculé", "Formule"),
    ("Bas du téléphone", "=tablet_h_total + ecart_appareils", "phone_y", "Calculé", "Formule"),
    ("Haut du téléphone", "=phone_y + phone_h_total", "phone_top", "Calculé", "Formule"),
    ("X intérieur rail droit", "=tablet_w_total / 2 + marge_laterale", "right_rail_x", "Calculé", "Formule"),
    ("X extérieur rail droit", "=right_rail_x + rail_largeur", "right_rail_outer", "Calculé", "Formule"),
    ("X rail gauche", "=-right_rail_outer", "left_rail_x", "Calculé", "Formule"),
    ("Largeur du support", "=2 * right_rail_outer", "support_w", "Calculée", "Formule"),
    ("Largeur de la base", "=support_w + base_overhang", "base_w", "Calculée", "Formule"),
    ("Origine Y du plan des écrans", "0 mm", "origin_y", "Calculée", "Formule"),
    ("Origine Z du plan des écrans", "=0 mm - cos(angle_inclinaison) * y_cross_bas + sin(angle_inclinaison) * z_arriere + jeu_base", "origin_z", "Calculée", "Formule"),
    ("X du port tablette", "=tablet_w_total / 2 + cable_side_clearance", "tablet_port_x", "Bord droit supposé", "Bloquant : valider le bord du port"),
    ("X du port téléphone", "=phone_w_total / 2 + cable_side_clearance", "phone_port_x", "Bord droit supposé", "Bloquant : valider le bord du port"),
    ("Largeur du canal", "=connector_w + 2 * connector_clearance", "channel_w", "Gabarit", "À valider"),
    ("Rayon intérieur du guide", "=rayon_courbure + cable_d / 2 + cable_clearance", "cable_inner_r", "Garantit le rayon utile", "Formule"),
    ("Rayon extérieur du guide", "=cable_inner_r + paroi", "cable_outer_r", "Calculé", "Formule"),
    ("Centre X guide tablette", "=tablet_port_x", "tablet_cable_cx", "Calculé", "Formule"),
    ("Centre Z guide tablette", "=tablet_port_z + rayon_courbure", "tablet_cable_cz", "Calculé", "Formule"),
    ("Centre X guide téléphone", "=phone_port_x", "phone_cable_cx", "Calculé", "Formule"),
    ("Centre Z guide téléphone", "=phone_port_z + rayon_courbure", "phone_cable_cz", "Calculé", "Formule"),
]


def p(alias):
    return "Parametres." + alias


def val(sheet, alias):
    quantity = sheet.get(alias)
    return quantity.Value if hasattr(quantity, "Value") else float(quantity)


def add_parameter_sheet(doc):
    sheet = doc.addObject("Spreadsheet::Sheet", "Parametres")
    sheet.Label = "Parametres — GABARIT NON VALIDE"
    sheet.set("A1", "Paramètre")
    sheet.set("B1", "Valeur")
    sheet.set("C1", "Statut")
    sheet.set("D1", "Source / action")
    row = 2
    provisional_rows = []
    formulas = []
    for label, value, alias, status, source in PARAMETERS:
        if value is None:
            sheet.set("A%d" % row, label)
            sheet.setBackground("A%d" % row, (0.82, 0.86, 0.90, 1.0))
            sheet.setBackground("B%d" % row, (0.82, 0.86, 0.90, 1.0))
            sheet.setBackground("C%d" % row, (0.82, 0.86, 0.90, 1.0))
            sheet.setBackground("D%d" % row, (0.82, 0.86, 0.90, 1.0))
        else:
            sheet.set("A%d" % row, label)
            sheet.set("B%d" % row, "0 mm" if value.startswith("=") else value)
            sheet.set("C%d" % row, status)
            sheet.set("D%d" % row, source)
            sheet.setAlias("B%d" % row, alias)
            if value.startswith("="):
                formulas.append(("B%d" % row, value))
            if "PROVISOIRE" in status or "GABARIT" in status or "HYPOTHÈSE" in status or "supposé" in status:
                provisional_rows.append(row)
                sheet.setBackground("B%d" % row, (1.0, 0.82, 0.55, 1.0))
        row += 1
    for cell, formula in formulas:
        sheet.set(cell, formula)
    for r in provisional_rows:
        sheet.setBackground("C%d" % r, (1.0, 0.82, 0.55, 1.0))
    sheet.setColumnWidth("A", 270)
    sheet.setColumnWidth("B", 150)
    sheet.setColumnWidth("C", 230)
    sheet.setColumnWidth("D", 260)
    sheet.set("F1", "AVERTISSEMENT")
    sheet.set("F2", "Cellules orange = valeurs provisoires ou hypothèses. Mesurer avant impression.")
    sheet.set("F3", "Les deux appareils sont en paysage. Le bord USB-C à droite est une hypothèse à valider.")
    sheet.set("F4", "Le Body est l'unique pièce structurelle. Les appareils des vues ne sont pas enregistrés.")
    sheet.setColumnWidth("F", 500)
    doc.recompute()
    return sheet


def set_expression(obj, prop, expression):
    obj.setExpression(prop, expression)


def device_point(x, y, z):
    return (
        x,
        "%s - sin(%s) * (%s) - cos(%s) * (%s)" % (p("origin_y"), p("angle_inclinaison"), y, p("angle_inclinaison"), z),
        "%s + cos(%s) * (%s) - sin(%s) * (%s)" % (p("origin_z"), p("angle_inclinaison"), y, p("angle_inclinaison"), z),
    )


def set_frame(obj, frame, point):
    if frame == "device":
        obj.Placement = App.Placement(App.Vector(), App.Rotation(App.Vector(1, 0, 0), 110))
        set_expression(obj, "Placement.Rotation.Angle", "%s + 90 deg" % p("angle_inclinaison"))
        coordinates = device_point(*point)
    elif frame == "cylinder_y":
        obj.Placement = App.Placement(App.Vector(), App.Rotation(App.Vector(1, 0, 0), 20))
        set_expression(obj, "Placement.Rotation.Angle", p("angle_inclinaison"))
        coordinates = device_point(*point)
    else:
        obj.Placement = App.Placement()
        coordinates = point
    for axis, expression in zip(("x", "y", "z"), coordinates):
        set_expression(obj, "Placement.Base." + axis, expression)


def check_feature(doc, obj):
    doc.recompute()
    if "Invalid" in obj.State or "Error" in obj.State:
        raise RuntimeError("%s : %s" % (obj.Name, obj.State))
    if hasattr(obj, "Shape") and not obj.Shape.isNull():
        if not obj.Shape.isValid():
            raise RuntimeError("%s : forme invalide" % obj.Name)
        if len(obj.Shape.Solids) != 1:
            raise RuntimeError("%s : %d solides au lieu de 1" % (obj.Name, len(obj.Shape.Solids)))


def add_box(doc, body, name, label, dimensions, point, frame="device", subtract=False):
    kind = "PartDesign::SubtractiveBox" if subtract else "PartDesign::AdditiveBox"
    obj = body.newObject(kind, name)
    obj.Label = label
    for prop, expression in zip(("Length", "Width", "Height"), dimensions):
        set_expression(obj, prop, expression)
    set_frame(obj, frame, point)
    check_feature(doc, obj)
    return obj


def add_cylinder(doc, body, name, label, radius, height, point, subtract=False):
    kind = "PartDesign::SubtractiveCylinder" if subtract else "PartDesign::AdditiveCylinder"
    obj = body.newObject(kind, name)
    obj.Label = label
    set_expression(obj, "Radius", radius)
    set_expression(obj, "Height", height)
    set_frame(obj, "cylinder_y", point)
    check_feature(doc, obj)
    return obj


def add_fillet(doc, body, name, label, base, edges, radius):
    if not edges:
        return None
    obj = body.newObject("PartDesign::Fillet", name)
    obj.Label = label
    obj.Base = (base, edges)
    set_expression(obj, "Radius", radius)
    doc.recompute()
    if obj.Shape.isNull() or not obj.Shape.isValid() or len(obj.Shape.Solids) != 1 or "Invalid" in obj.State:
        body.removeObject(obj)
        body.Tip = base
        doc.recompute()
        return None
    return obj


def vertical_base_edges(shape, height):
    result = []
    for index, edge in enumerate(shape.Edges, 1):
        vertices = edge.Vertexes
        if len(vertices) != 2:
            continue
        a = vertices[0].Point
        b = vertices[1].Point
        if abs(a.x - b.x) < 1e-6 and abs(a.y - b.y) < 1e-6 and abs(abs(a.z - b.z) - height) < 1e-5:
            result.append("Edge%d" % index)
    return result


def global_to_local(point, angle_deg, origin_y, origin_z):
    angle = math.radians(angle_deg)
    y = point.y - origin_y
    z = point.z - origin_z
    return (
        point.x,
        -math.sin(angle) * y + math.cos(angle) * z,
        -math.cos(angle) * y - math.sin(angle) * z,
    )


def contact_edges(shape, pads, angle_deg, origin_y, origin_z):
    result = []
    for index, edge in enumerate(shape.Edges, 1):
        if not edge.Vertexes:
            continue
        local = [global_to_local(v.Point, angle_deg, origin_y, origin_z) for v in edge.Vertexes]
        for pad in pads:
            x, y, z, w, h = pad
            if all(abs(q[2] - z) < 1e-4 for q in local):
                if all(x - 1e-4 <= q[0] <= x + w + 1e-4 and y - 1e-4 <= q[1] <= y + h + 1e-4 for q in local):
                    result.append("Edge%d" % index)
                    break
    return result


def local_z_edges_at_x(shape, x, angle_deg, origin_y, origin_z):
    result = []
    for index, edge in enumerate(shape.Edges, 1):
        if len(edge.Vertexes) != 2:
            continue
        local = [global_to_local(v.Point, angle_deg, origin_y, origin_z) for v in edge.Vertexes]
        if all(abs(q[0] - x) < 1e-4 for q in local) and abs(local[0][1] - local[1][1]) < 1e-4 and abs(local[0][2] - local[1][2]) > 1.0:
            result.append("Edge%d" % index)
    return result


def build_body(doc):
    body = doc.addObject("PartDesign::Body", "Support_Monobloc")
    body.Label = "Support monobloc — GABARIT NON VALIDE"
    body.addProperty("App::PropertyString", "Statut", "Documentation")
    body.Statut = "Gabarit non validé : mesures réelles, encombrement slicer et stabilité à valider"
    body.addProperty("App::PropertyString", "Orientation", "Documentation")
    body.Orientation = "MagicPad4 paysage en bas ; Galaxy S23 standard paysage au-dessus ; USB-C à droite sous réserve de mesure"
    body.addProperty("App::PropertyString", "PlanEcrans", "Documentation")
    body.PlanEcrans = "Les deux faces avant sont dans le plan local Z=0 ; les dos sont décalés selon leurs épaisseurs"

    base = add_box(
        doc, body, "Base", "Base large à congés",
        (p("base_w"), p("base_depth"), p("base_h")),
        ("-%s / 2" % p("base_w"), p("base_y_min"), "0 mm"), "global",
    )
    sheet = doc.getObject("Parametres")
    base_h = val(sheet, "base_h")
    edges = vertical_base_edges(base.Shape, base_h)
    add_fillet(doc, body, "Conges_Base", "Congés extérieurs R4", base, edges, p("fillet_exterieur"))

    add_box(doc, body, "Traverse_Bas_Tablette", "Traverse arrière basse tablette",
            (p("support_w"), p("cross_bas_h"), p("rail_profondeur")),
            (p("left_rail_x"), p("y_cross_bas"), p("z_rail_avant")))
    add_box(doc, body, "Rail_Gauche", "Rail arrière gauche",
            (p("rail_largeur"), "%s - %s + %s + 5 mm" % (p("phone_top"), p("y_cross_bas"), "1 mm"), p("rail_profondeur")),
            (p("left_rail_x"), p("y_cross_bas"), p("z_rail_avant")))
    add_box(doc, body, "Rail_Droit", "Rail arrière droit",
            (p("rail_largeur"), "%s - %s + %s + 5 mm" % (p("phone_top"), p("y_cross_bas"), "1 mm"), p("rail_profondeur")),
            (p("right_rail_x"), p("y_cross_bas"), p("z_rail_avant")))
    add_box(doc, body, "Traverse_Bas_Telephone", "Traverse arrière du téléphone",
            (p("support_w"), p("cross_bas_h"), p("rail_profondeur")),
            (p("left_rail_x"), "%s - %s" % (p("phone_y"), p("cross_bas_h")), p("z_rail_avant")))
    add_box(doc, body, "Traverse_Haut", "Traverse haute ouverte",
            (p("support_w"), p("cross_haut_h"), p("rail_profondeur")),
            (p("left_rail_x"), "%s + 1 mm" % p("phone_top"), p("z_rail_avant")))

    for device in ("tablet", "phone"):
        if device == "tablet":
            width = p("tablet_w_total")
            y0 = "0 mm"
            offset = "18 mm"
            pad_w = "22 mm"
        else:
            width = p("phone_w_total")
            y0 = p("phone_y")
            offset = "15 mm"
            pad_w = "18 mm"
        for side, sign in (("G", "-"), ("D", "")):
            if side == "D":
                x = "%s / 2 - %s - %s" % (width, offset, pad_w)
            else:
                x = "-%s / 2 + %s" % (width, offset)
            add_box(doc, body, "Ledge_%s_%s" % (device, side), "Butée basse %s %s" % (device, side),
                    (pad_w, "5 mm", "%s + 1 mm - (-%s)" % (p("z_rail_avant"), p("butee_t"))),
                    (x, "%s - 5 mm" % y0, "-%s" % p("butee_t")))
            add_box(doc, body, "Lip_%s_%s" % (device, side), "Recouvrement bas %s %s" % (device, side),
                    (pad_w, "%s + 0.5 mm" % p("butee_bas_h"), p("butee_t")),
                    (x, "%s - 0.5 mm" % y0, "-%s" % p("butee_t")))
            if side == "D":
                retainer_x = "%s / 2 + %s" % (width, p("jeu_montage"))
                inner_x = retainer_x
            else:
                retainer_x = "-%s / 2 - %s - %s" % (width, p("jeu_montage"), p("paroi"))
                inner_x = "-%s / 2 - %s" % (width, p("jeu_montage"))
            retainer = add_box(doc, body, "Retainer_%s_%s" % (device, side), "Retenue latérale châssis %s %s" % (device, side),
                               (p("paroi"), "13 mm", "%s + 1 mm" % p("z_rail_avant")),
                               (retainer_x, "%s - 5 mm" % y0, "0 mm"))
            sheet = doc.getObject("Parametres")
            inner_value = evaluate_length_expression(doc, inner_x)
            edges = local_z_edges_at_x(retainer.Shape, inner_value, val(sheet, "angle_inclinaison"), val(sheet, "origin_y"), val(sheet, "origin_z"))
            add_fillet(doc, body, "Fillet_Retainer_%s_%s" % (device, side), "Congé de retenue %s %s" % (device, side),
                       retainer, edges, p("fillet_contact"))

    pads = []
    for device in ("tablet", "phone"):
        if device == "tablet":
            width = p("tablet_w_total")
            height = p("tablet_h_total")
            back = p("tablet_back")
            y_base = "0 mm"
            x_offset = "35 mm"
            pad_w = "28 mm"
            pad_h = "22 mm"
            pad_back = p("z_rail_avant")
            arm_z = "13 mm"
            rows = ("35 mm", "%s - 35 mm" % height)
        else:
            width = p("phone_w_total")
            height = p("phone_h_total")
            back = p("phone_back")
            y_base = p("phone_y")
            x_offset = "25 mm"
            pad_w = "24 mm"
            pad_h = "16 mm"
            pad_back = "20 mm"
            arm_z = "16 mm"
            rows = ("%s + 18 mm" % p("phone_y"), "%s - 18 mm" % p("phone_top"))
        for row_index, y_center in enumerate(rows):
            for side in ("G", "D"):
                if side == "D":
                    pad_x = "%s / 2 - %s - %s" % (width, x_offset, pad_w)
                    arm_x = "%s / 2 - %s - 1 mm" % (width, x_offset)
                    arm_len = "%s - (%s) + 1 mm" % (p("right_rail_x"), arm_x)
                else:
                    pad_x = "-%s / 2 + %s" % (width, x_offset)
                    arm_x = "%s - 1 mm" % p("left_rail_x")
                    arm_len = "-%s / 2 + %s + 1 mm - (%s)" % (width, x_offset, arm_x)
                arm_y = "%s - 4 mm" % y_center
                add_box(doc, body, "Arm_%s_%d_%s" % (device, row_index, side), "Bras de renfort %s" % device,
                        (arm_len, "8 mm", "5 mm"), (arm_x, arm_y, arm_z))
                pad_y = "%s - %s / 2" % (y_center, pad_h)
                pad_depth = "%s - (%s)" % (pad_back, back)
                pad = add_box(doc, body, "Pad_%s_%d_%s" % (device, row_index, side), "Patin arrière localisé %s" % device,
                              (pad_w, pad_h, pad_depth), (pad_x, pad_y, back))
                pads.append((pad_x, pad_y, back, pad_w, pad_h))

    for device in ("tablet", "phone"):
        add_cable_guide(doc, body, device)

    for device in ("tablet", "phone"):
        for button in ("power", "volume"):
            alias = "%s_%s_y" % (device, button)
            rail_x = p("right_rail_x") if button == "power" else p("left_rail_x")
            add_box(doc, body, "Cut_%s_%s" % (device, button), "Dégagement bouton %s %s" % (device, button),
                    ("%s + 4 mm" % p("rail_largeur"), "%s + 4 mm" % p("button_cut_length"), "%s + 4 mm" % p("z_rail_avant")),
                    ("%s - 2 mm" % rail_x, "%s - %s / 2 - 2 mm" % (p(alias), p("button_cut_length")), "-2 mm"), subtract=True)

    sheet = doc.getObject("Parametres")
    numeric_pads = []
    for pad in pads:
        values = []
        for expression in pad:
            values.append(evaluate_length_expression(doc, expression))
        numeric_pads.append(values)
    tip = body.Tip
    edges = contact_edges(tip.Shape, numeric_pads, val(sheet, "angle_inclinaison"), val(sheet, "origin_y"), val(sheet, "origin_z"))
    add_fillet(doc, body, "Conges_Contacts", "Congés R1,5 des zones de contact", tip, edges, p("fillet_contact"))
    doc.recompute()
    return body


def evaluate_length_expression(doc, expression):
    obj = doc.addObject("App::FeaturePython", "EvalTemp")
    obj.addProperty("App::PropertyLength", "Value")
    try:
        obj.setExpression("Value", expression)
        doc.recompute()
        return obj.Value.Value
    finally:
        doc.removeObject(obj.Name)
        doc.recompute()


def add_cable_guide(doc, body, device):
    prefix = device
    cx = p("%s_cable_cx" % prefix)
    cz = p("%s_cable_cz" % prefix)
    port_y = p("%s_port_y" % prefix)
    channel = p("channel_w")
    inner = p("cable_inner_r")
    outer = p("cable_outer_r")
    wall = p("paroi")
    arm_start = "min(%s; %s - %s - 2 mm)" % (p("right_rail_x"), cx, outer)
    arm_end = "max(%s; %s + %s + 2 mm)" % (p("right_rail_outer"), cx, outer)
    arm_y = "%s - %s / 2 - %s" % (port_y, channel, wall)
    add_box(doc, body, "Cable_Arm_%s" % device, "Bras latéral du guide %s" % device,
            ("%s - (%s)" % (arm_end, arm_start), wall, wall),
            (arm_start, arm_y, "%s - %s / 2" % (cz, wall)))
    add_cylinder(doc, body, "Cable_Outer_%s" % device, "Guide courbe extérieur %s" % device,
                 outer, "%s + %s" % (channel, wall),
                 (cx, arm_y, cz))
    add_cylinder(doc, body, "Cable_Inner_%s" % device, "Alésage du guide %s" % device,
                 inner, "%s + 2 mm" % channel,
                 (cx, "%s - %s / 2 - 1 mm" % (port_y, channel), cz), subtract=True)
    full_y = "%s + %s + 4 mm" % (channel, wall)
    start_y = "%s - %s / 2 - %s - 2 mm" % (port_y, channel, wall)
    add_box(doc, body, "Cable_Left_%s" % device, "Ouverture du quart de guide %s" % device,
            ("%s + 5 mm" % outer, full_y, "2 * (%s + 5 mm)" % outer),
            ("%s - %s - 5 mm" % (cx, outer), start_y, "%s - %s - 5 mm" % (cz, outer)), subtract=True)
    add_box(doc, body, "Cable_Top_%s" % device, "Ouverture supérieure du guide %s" % device,
            ("2 * (%s + 5 mm)" % outer, full_y, "%s + 5 mm" % outer),
            ("%s - %s - 5 mm" % (cx, outer), start_y, cz), subtract=True)
    cable_x = "%s + %s + %s" % (cx, p("rayon_courbure"), p("cable_clearance"))
    bridge_x = "%s - %s / 2 - %s" % (cable_x, p("cable_d"), wall)
    add_box(doc, body, "Cable_Bridge_%s" % device, "Pont de retenue %s" % device,
            ("%s + 2 * %s" % (p("cable_d"), wall), "%s + %s" % (channel, wall), "%s + 2 mm" % wall),
            (bridge_x, arm_y, cz))
    slot_x = "%s - %s / 2 - %s" % (cable_x, p("cable_d"), p("cable_clearance"))
    slot_y = "%s - %s / 2 - %s" % (port_y, p("cable_d"), p("cable_clearance"))
    slot_len = "%s / 2 + %s + %s + 2 mm" % (channel, wall, p("cable_d"))
    add_box(doc, body, "Cable_Slot_%s" % device, "Fente de retenue ouverte %s" % device,
            ("%s + 2 * %s" % (p("cable_d"), p("cable_clearance")), slot_len, "%s + 4 mm" % wall),
            (slot_x, slot_y, "%s - 1 mm" % cz), subtract=True)


def rotated_shape(shape, rotation):
    result = shape.copy()
    result.Placement = App.Placement(App.Vector(), rotation).multiply(result.Placement)
    return result


def orientation_candidates():
    candidates = []
    seen = set()
    for rx in (0, 20, -20, 70, -70, 90, -90, 180):
        for ry in (0, 45, -45, 90, -90):
            for rz in (0, 15, 30, 45, 60, 75, 90):
                key = (rx, ry, rz)
                seen.add(key)
                candidates.append(key)
    for rx in range(-60, 61, 30):
        for ry in range(-60, 61, 30):
            for rz in range(0, 91, 30):
                key = (rx, ry, rz)
                if key not in seen:
                    candidates.append(key)
    return candidates


def euler_rotation(angles):
    rx, ry, rz = angles
    return App.Rotation(App.Vector(0, 0, 1), rz).multiply(
        App.Rotation(App.Vector(0, 1, 0), ry)
    ).multiply(App.Rotation(App.Vector(1, 0, 0), rx))


def mesh_metrics(shape, rotation):
    vertices, triangles = shape.tessellate(0.8)
    rotated = [rotation.multVec(v) for v in vertices]
    min_z = min(v.z for v in rotated)
    overhang = 0.0
    contact = 0.0
    total = 0.0
    for triangle in triangles:
        a, b, c = (rotated[i] for i in triangle)
        ab = b.sub(a)
        ac = c.sub(a)
        cross = ab.cross(ac)
        area = cross.Length / 2.0
        if area < 1e-9:
            continue
        normal = cross.normalize()
        total += area
        if normal.z < -math.cos(math.radians(45)):
            overhang += area
        if abs(a.z - min_z) < 1e-4 and abs(b.z - min_z) < 1e-4 and abs(c.z - min_z) < 1e-4 and normal.z < -0.99:
            contact += area
    return overhang, contact, total


def verify_orientations(shape, output_dir):
    rows = []
    for angles in orientation_candidates():
        rotation = euler_rotation(angles)
        candidate = rotated_shape(shape, rotation)
        box = candidate.BoundBox
        dx, dy, dz = box.XLength, box.YLength, box.ZLength
        score = max(dx / 246.0, dy / 246.0, dz / 251.0)
        rows.append({"rx": angles[0], "ry": angles[1], "rz": angles[2], "dx": dx, "dy": dy, "dz": dz,
                     "score": score, "raw_fit": dx <= 256 and dy <= 256 and dz <= 256,
                     "reserved_fit": dx <= 246 and dy <= 246 and dz <= 251})
    rows.sort(key=lambda row: row["score"])
    detailed = []
    for row in rows[:36]:
        rotation = euler_rotation((row["rx"], row["ry"], row["rz"]))
        candidate = rotated_shape(shape, rotation)
        overhang, contact, total = mesh_metrics(candidate, App.Rotation())
        row["overhang"] = overhang
        row["contact"] = contact
        row["area"] = total
        detailed.append(row)
    fitting = [row for row in detailed if row["reserved_fit"] and row["contact"] >= 100]
    raw_fitting = [row for row in detailed if row["raw_fit"] and row["contact"] >= 100]
    if fitting:
        best = min(fitting, key=lambda row: (row["overhang"], -row["contact"], row["score"]))
        status = "Orientation géométrique avec réserve de 5 mm trouvée ; validation slicer encore requise"
    elif raw_fitting:
        best = min(raw_fitting, key=lambda row: (row["overhang"], -row["contact"], row["score"]))
        status = "Tient sans réserve, mais pas avec la réserve de jupe/support de 5 mm"
    else:
        stable = [row for row in detailed if row["contact"] >= 100]
        pool = stable if stable else detailed
        best = min(pool, key=lambda row: (row["score"], row.get("overhang", 1e30)))
        raw_count = sum(1 for row in rows if row["raw_fit"])
        if raw_count == 0:
            status = "Aucune des %d orientations testées ne tient même dans le volume brut de 256 mm" % len(rows)
        else:
            status = "Aucune orientation avec contact stable ne satisfait la réserve de jupe/support"
    best["status"] = status
    best["tested_count"] = len(rows)
    best["raw_fit_count"] = sum(1 for row in rows if row["raw_fit"])
    best["reserved_fit_count"] = sum(1 for row in rows if row["reserved_fit"])
    best["minimum_score"] = rows[0]["score"]
    best["minimum_rx"] = rows[0]["rx"]
    best["minimum_ry"] = rows[0]["ry"]
    best["minimum_rz"] = rows[0]["rz"]
    best["minimum_dx"] = rows[0]["dx"]
    best["minimum_dy"] = rows[0]["dy"]
    best["minimum_dz"] = rows[0]["dz"]
    fields = ["rx", "ry", "rz", "dx", "dy", "dz", "score", "raw_fit", "reserved_fit", "overhang", "contact", "area"]
    with open(os.path.join(output_dir, "orientations_impression.csv"), "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore", lineterminator="\n")
        writer.writeheader()
        for row in detailed:
            writer.writerow(row)
    return best, detailed, status


def export_stl(shape, best, path):
    rotation = euler_rotation((best["rx"], best["ry"], best["rz"]))
    oriented = rotated_shape(shape, rotation)
    box = oriented.BoundBox
    oriented.Placement = App.Placement(App.Vector(-box.XMin, -box.YMin, -box.ZMin), rotation)
    temp_doc = App.newDocument("ExportSTL")
    obj = temp_doc.addObject("Part::Feature", "SupportOriente")
    obj.Shape = oriented
    temp_doc.recompute()
    import Mesh
    Mesh.export([obj], path)
    App.closeDocument(temp_doc.Name)
    return oriented


def device_shape(device, sheet):
    if device == "tablet":
        w = val(sheet, "tablet_w_total")
        h = val(sheet, "tablet_h_total")
        t = val(sheet, "tablet_t_total")
        x = -w / 2
        y = 0.0
    else:
        w = val(sheet, "phone_w_total")
        h = val(sheet, "phone_h_total")
        t = val(sheet, "phone_t_total")
        x = -w / 2
        y = val(sheet, "phone_y")
    angle = val(sheet, "angle_inclinaison") + 90.0
    origin = App.Vector(0, val(sheet, "origin_y"), val(sheet, "origin_z"))
    global_placement = App.Placement(origin, App.Rotation(App.Vector(1, 0, 0), angle))
    shape = Part.makeBox(w, h, t)
    shape.Placement = global_placement.multiply(App.Placement(App.Vector(x, y, 0), App.Rotation()))
    return shape


def render_views(shape, sheet, output_dir):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection

    views_dir = os.path.join(output_dir, "views")
    os.makedirs(views_dir, exist_ok=True)
    tablet = device_shape("tablet", sheet)
    phone = device_shape("phone", sheet)

    def triangles(obj):
        vertices, faces = obj.tessellate(0.8)
        return [[(vertices[i].x, vertices[i].y, vertices[i].z) for i in face] for face in faces]

    def render(objects, title, stem):
        fig = plt.figure(figsize=(11, 8))
        axis = fig.add_subplot(111, projection="3d")
        all_points = []
        for obj, color, alpha in objects:
            tris = triangles(obj)
            all_points.extend([point for tri in tris for point in tri])
            collection = Poly3DCollection(tris, facecolor=color, edgecolor=(0.15, 0.17, 0.20, 0.18), linewidth=0.15, alpha=alpha)
            axis.add_collection3d(collection)
        xs, ys, zs = zip(*all_points)
        center = ((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2, (min(zs) + max(zs)) / 2)
        span = max(max(xs) - min(xs), max(ys) - min(ys), max(zs) - min(zs)) * 0.55
        axis.set_xlim(center[0] - span, center[0] + span)
        axis.set_ylim(center[1] - span, center[1] + span)
        axis.set_zlim(center[2] - span, center[2] + span)
        axis.set_box_aspect((1, 1, 1))
        axis.view_init(elev=18, azim=-58)
        axis.set_title(title)
        axis.set_xlabel("X (mm)")
        axis.set_ylabel("Y (mm)")
        axis.set_zlabel("Z (mm)")
        fig.tight_layout()
        fig.savefig(os.path.join(views_dir, stem + ".png"), dpi=180)
        svg_path = os.path.join(views_dir, stem + ".svg")
        fig.savefig(svg_path)
        with open(svg_path, "r", encoding="utf-8") as handle:
            svg_lines = [line.rstrip() for line in handle.read().splitlines()]
        with open(svg_path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write("\n".join(svg_lines) + "\n")
        plt.close(fig)

    render([(shape, "#e8e8e8", 1.0), (tablet, "#4c78a8", 0.72), (phone, "#59a14f", 0.78)],
           "Vue assemblée de référence — tablette et Galaxy S23 en paysage\nGabarit non validé ; appareils non structurels", "vue_assemblee")
    render([(shape, "#eeeeee", 1.0)],
           "Support monobloc seul — dos ouvert et guides à droite\nGabarit non validé", "vue_support_seul")


def stability_report(shape, sheet):
    support_volume = shape.Volume
    support_mass = support_volume / 1000.0 * val(sheet, "pla_density")
    tablet_mass = val(sheet, "tablet_mass") * 1000.0
    phone_mass = val(sheet, "phone_mass") * 1000.0
    support_cg = shape.CenterOfMass
    tablet = device_shape("tablet", sheet)
    phone = device_shape("phone", sheet)
    tablet_cg = tablet.CenterOfMass
    phone_cg = phone.CenterOfMass
    total_mass = support_mass + tablet_mass + phone_mass
    cg = App.Vector(
        (support_cg.x * support_mass + tablet_cg.x * tablet_mass + phone_cg.x * phone_mass) / total_mass,
        (support_cg.y * support_mass + tablet_cg.y * tablet_mass + phone_cg.y * phone_mass) / total_mass,
        (support_cg.z * support_mass + tablet_cg.z * tablet_mass + phone_cg.z * phone_mass) / total_mass,
    )
    base_w = val(sheet, "base_w")
    base_y_min = val(sheet, "base_y_min")
    base_y_max = base_y_min + val(sheet, "base_depth")
    force = val(sheet, "push_force") / 1000.0
    gravity = 9.81
    weight = total_mass * gravity / 1000.0
    device_top = max(tablet.BoundBox.ZMax, phone.BoundBox.ZMax)
    height = max(0.001, device_top / 1000.0)
    distances = {
        "+X": base_w / 2000.0 - cg.x / 1000.0,
        "-X": cg.x / 1000.0 + base_w / 2000.0,
        "+Y": base_y_max / 1000.0 - cg.y / 1000.0,
        "-Y": cg.y / 1000.0 - base_y_min / 1000.0,
    }
    overturning = {}
    for direction, distance in distances.items():
        overturning[direction] = weight * max(0.0, distance) / (force * height)
    worst_direction = min(overturning, key=overturning.get)
    worst_overturning = overturning[worst_direction]
    friction = val(sheet, "friction")
    sliding = friction * weight / force
    required_friction = val(sheet, "safety_required") * force / weight
    worst_distance = distances[worst_direction]
    required_distance = val(sheet, "safety_required") * force * height / weight
    required_mass_sliding = val(sheet, "safety_required") * force / (friction * gravity) * 1000.0
    required_mass_overturning = val(sheet, "safety_required") * force * height / (gravity * worst_distance) * 1000.0 if worst_distance > 0 else float("inf")
    return {
        "support_volume_mm3": support_volume,
        "support_mass_full_g": support_mass,
        "total_mass_full_g": total_mass,
        "cg": cg,
        "weight_n": weight,
        "force_n": force,
        "height_m": height,
        "distances": distances,
        "overturning": overturning,
        "worst_direction": worst_direction,
        "worst_overturning": worst_overturning,
        "sliding": sliding,
        "friction": friction,
        "required_friction": required_friction,
        "required_distance": required_distance,
        "required_mass_sliding": required_mass_sliding,
        "required_mass_overturning": required_mass_overturning,
        "required": val(sheet, "safety_required"),
    }


def write_reports(doc, body, best, detailed, orientation_status, output_dir, docs_dir):
    sheet = doc.getObject("Parametres")
    shape = body.Shape
    box = shape.BoundBox
    stability = stability_report(shape, sheet)
    tablet_intersection = shape.common(device_shape("tablet", sheet)).Volume
    phone_intersection = shape.common(device_shape("phone", sheet)).Volume
    import Mesh
    mesh = Mesh.read(os.path.join(output_dir, "Support_2_en_1_GABARIT_NON_VALIDE.stl"))
    mesh_nonmanifolds = mesh.hasNonManifolds()
    mesh_self_intersections = mesh.hasSelfIntersections()
    mesh_solid = mesh.isSolid()
    required_fillets = ["Conges_Base", "Conges_Contacts"] + ["Fillet_Retainer_%s_%s" % (device, side) for device in ("tablet", "phone") for side in ("G", "D")]
    missing_fillets = [name for name in required_fillets if doc.getObject(name) is None]
    best_dx = best["dx"]
    best_dy = best["dy"]
    best_dz = best["dz"]
    raw_fit = best_dx <= 256 and best_dy <= 256 and best_dz <= 256
    reserved_fit = best_dx <= 246 and best_dy <= 246 and best_dz <= 251
    required_safety = val(sheet, "safety_required")
    stability_ok = stability["worst_overturning"] >= required_safety and stability["sliding"] >= required_safety
    measures_ok = val(sheet, "measures_validated") == 1
    slicer_ok = val(sheet, "slicer_validated") == 1
    stability_validated = val(sheet, "stability_validated") == 1
    mesh_dimensions_ok = abs(mesh.BoundBox.XLength - best_dx) < 0.05 and abs(mesh.BoundBox.YLength - best_dy) < 0.05 and abs(mesh.BoundBox.ZLength - best_dz) < 0.05
    geometry_ok = tablet_intersection < 1e-6 and phone_intersection < 1e-6 and mesh_solid and not mesh_nonmanifolds and not mesh_self_intersections and mesh_dimensions_ok and not missing_fillets
    printable = geometry_ok and raw_fit and reserved_fit and stability_ok and measures_ok and slicer_ok and stability_validated
    status = "CONFORME SOUS RÉSERVE DES MESURES" if printable else "NON VALIDÉ POUR IMPRESSION"
    body.Statut = status
    sheet.set("F5", status)
    doc.recompute()

    lines = [
        "# Rapport de vérification du gabarit",
        "",
        "## Verdict",
        "",
        "**%s.**" % status,
        "",
        "Le solide CAO peut être valide sans que le support soit imprimable ou stable. Les cellules orange de `Parametres`, les mesures de `MESURES_A_VALIDER.md` et le contrôle Bambu Studio restent bloquants.",
        "",
        "## Solide et paramétrage",
        "",
        "- Type du Body : `%s`." % shape.ShapeType,
        "- Solides connexes : **%d**." % len(shape.Solids),
        "- Validité noyau OpenCascade : **%s**." % shape.isValid(),
        "- Intersection volumique support/tablette : **%.6f mm³** ; support/téléphone : **%.6f mm³**." % (tablet_intersection, phone_intersection),
        "- STL : **%d facettes**, solide=%s, non-variétés=%s, auto-intersections=%s, cotes identiques à l’orientation=%s." % (mesh.CountFacets, mesh_solid, mesh_nonmanifolds, mesh_self_intersections, mesh_dimensions_ok),
        "- Congés requis manquants : **%s**." % (", ".join(missing_fillets) if missing_fillets else "aucun"),
        "- Contrôle géométrique global : **%s**." % geometry_ok,
        "- Volume CAO : **%.1f mm³**." % shape.Volume,
        "- Dimensions en position d’usage : **%.2f × %.2f × %.2f mm**." % (box.XLength, box.YLength, box.ZLength),
        "- Tablette et téléphone : **paysage**, tablette en bas et téléphone au-dessus.",
        "- Plan des faces avant : plan local Z=0 commun ; écart théorique **0,000 mm**, donc conforme à la tolérance de 0,5 mm par construction CAO, hors tolérances FDM.",
        "- Dos tablette et téléphone : décalés indépendamment de `tablet_back` et `phone_back` pour tenir compte des épaisseurs et coques.",
        "- Butée basse : **%.2f mm** de recouvrement maximal, à valider contre la bordure active de la dalle." % val(sheet, "butee_bas_h"),
        "- Paroi courante : **%.2f mm** ; zones porteuses : base %.2f mm et patins supérieurs à 5 mm." % (val(sheet, "paroi"), val(sheet, "base_h")),
        "- Rayon utile de guidage câble : **%.2f mm** par construction, sous réserve du diamètre et du connecteur réels." % (val(sheet, "cable_inner_r") - val(sheet, "cable_d") / 2 - val(sheet, "cable_clearance")),
        "- Retenues latérales : **4**, épaisseur **%.2f mm**, agissant sur le châssis en bas sur 8 mm ; jeu théorique avant contact **%.2f mm** par côté, zones et tolérances à valider." % (val(sheet, "paroi"), val(sheet, "jeu_montage")),
        "- Indicateurs de validation : mesures=%d, slicer=%d, stabilité réelle=%d (1 requis pour chacun)." % (val(sheet, "measures_validated"), val(sheet, "slicer_validated"), val(sheet, "stability_validated")),
        "",
        "## Encombrement et orientations d’impression",
        "",
        "- Volume machine : **256 × 256 × 256 mm**.",
        "- Réserve de contrôle : **5 mm par côté en X/Y** et **5 mm en Z**, soit 246 × 246 × 251 mm, pour tenir compte de la jupe et des supports. Cette réserve ne remplace pas le calcul Bambu Studio.",
        "- Orientations Euler testées : **%d** ; orientations tenant dans le volume brut : **%d**, avec réserve : **%d**. Les 36 meilleures sont dans `orientations_impression.csv`." % (best["tested_count"], best["raw_fit_count"], best["reserved_fit_count"]),
        "- Encombrement minimal observé parmi les orientations testées : RX **%s°**, RY **%s°**, RZ **%s°** → **%.2f × %.2f × %.2f mm**." % (best["minimum_rx"], best["minimum_ry"], best["minimum_rz"], best["minimum_dx"], best["minimum_dy"], best["minimum_dz"]),
        "- Orientation exportée, compromis contact/encombrement : RX **%s°**, RY **%s°**, RZ **%s°**." % (best["rx"], best["ry"], best["rz"]),
        "- Encombrement exporté : **%.2f × %.2f × %.2f mm** ; dépassements bruts X/Y/Z : **%.2f / %.2f / %.2f mm**." % (best_dx, best_dy, best_dz, max(0, best_dx - 256), max(0, best_dy - 256), max(0, best_dz - 256)),
        "- Tient dans le volume brut : **%s** ; avec réserve : **%s**." % (raw_fit, reserved_fit),
        "- Surplomb estimé des triangles à plus de 45° : **%.1f mm²** ; contact plan bas estimé : **%.1f mm²**." % (best.get("overhang", float("nan")), best.get("contact", float("nan"))),
        "- Conclusion : **%s**." % orientation_status,
        "",
        "Le STL unique est exporté dans cette orientation, avec Z minimum à zéro. Si les cotes dépassent 256 mm ou la réserve, **il n’est pas déclaré imprimable**. Les supports générés par le slicer peuvent aggraver le dépassement.",
        "",
        "## Stabilité rigide sous poussée horizontale de 10 N",
        "",
        "Le calcul ci-dessous utilise volontairement le support **plein** à 1,24 g/cm³ : c’est un cas favorable de masse, pas une estimation de la pièce imprimée à 30–40 % de remplissage.",
        "",
        "- Masse support plein : **%.1f g** ; masse totale avec appareils : **%.1f g**." % (stability["support_mass_full_g"], stability["total_mass_full_g"]),
        "- Centre de gravité global : X **%.1f mm**, Y **%.1f mm**, Z **%.1f mm**." % (stability["cg"].x, stability["cg"].y, stability["cg"].z),
        "- Point haut des appareils : **%.1f mm** ; bras de levier horizontal : **%.3f m**." % (stability["height_m"] * 1000, stability["height_m"]),
        "- Coefficients de sécurité au renversement : +X %.3f, -X %.3f, +Y %.3f, -Y %.3f." % tuple(stability["overturning"][key] for key in ("+X", "-X", "+Y", "-Y")),
        "- Cas défavorable : **%s**, CS **%.3f** ; exigé **2,000**." % (stability["worst_direction"], stability["worst_overturning"]),
        "- Glissement avec μ = **%.2f** (hypothèse non mesurée) : CS **%.3f** ; exigé **2,000**." % (stability["friction"], stability["sliding"]),
        "- Frottement minimal nécessaire pour CS=2 au glissement avec cette masse : **μ ≥ %.3f**." % stability["required_friction"],
        "- Masse totale minimale pour CS=2 au glissement avec μ=0,30 : **%.0f g** ; au renversement dans le cas défavorable avec la géométrie actuelle : **%.0f g**." % (stability["required_mass_sliding"], stability["required_mass_overturning"]),
        "- Distance horizontale minimale entre CdG et bord de bascule pour CS=2 avec la masse actuelle : **%.1f mm**." % (stability["required_distance"] * 1000),
        "- Verdict stabilité : **%s**." % ("CONFORME dans ce cas favorable" if stability_ok else "NON CONFORME"),
        "",
        "Le cas plein surestime généralement la masse imprimée et ne constitue pas une borne conservative pour toutes les distributions de remplissage. Un calcul avec la masse et le centre de gravité réels est indispensable. Il faut revoir la base, un lest éventuel autorisé par le cahier des charges, le frottement ou le niveau de poussée ; aucune validation ne doit être déduite du seul fichier STL.",
        "",
        "## Boutons, capteurs et câbles",
        "",
        "- Quatre dégagements de boutons et deux guides indépendants sont paramétrés.",
        "- Leur position est **provisoire** : les valeurs orange ne sont pas des mesures des appareils.",
        "- L’hypothèse de ports USB-C sur le bord droit en paysage doit être confirmée pour les deux appareils.",
        "- Les patins arrière localisés doivent être déplacés hors des caméras, microphones, haut-parleurs, capteurs et zones de chauffe après relevés.",
        "- L’insertion/retrait, l’action des boutons, l’absence d’appui accidentel et le branchement sans dépose doivent être testés physiquement avant validation.",
        "",
        "## Réglages et validation restante",
        "",
        "Voir `BAMBU_STUDIO.md`. Le présent rapport est un contrôle CAO et un calcul de corps rigide, pas une certification mécanique, pas un calcul de tranchage et pas une validation des tolérances FDM.",
    ]
    with open(os.path.join(docs_dir, "VERIFICATION.md"), "w", encoding="utf-8") as handle:
        handle.write("\n".join(lines) + "\n")

    bambu = """# Réglages Bambu Studio recommandés — gabarit non validé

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
"""
    with open(os.path.join(docs_dir, "BAMBU_STUDIO.md"), "w", encoding="utf-8") as handle:
        handle.write(bambu)
    return status, stability_ok, raw_fit, reserved_fit


def parameter_smoke_test(doc, body):
    sheet = doc.getObject("Parametres")
    cell = None
    for row in range(2, 120):
        try:
            if sheet.getAlias("B%d" % row) == "angle_inclinaison":
                cell = "B%d" % row
                break
        except Exception:
            pass
    if cell is None:
        return "Non testé : cellule angle introuvable"
    original = sheet.getContents(cell)
    try:
        sheet.set(cell, "21 deg")
        doc.recompute()
        valid = body.Shape.isValid() and len(body.Shape.Solids) == 1 and "Invalid" not in body.State
        return "Angle 20° → 21° : %s ; restauration 20°" % ("solide valide" if valid else "ÉCHEC")
    finally:
        sheet.set(cell, original)
        doc.recompute()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default=os.environ.get("SUPPORT_OUTPUT", "."))
    args, unknown = parser.parse_known_args()
    output_dir = os.path.abspath(args.output)
    os.makedirs(output_dir, exist_ok=True)
    doc = App.newDocument("Support_2_en_1")
    doc.Label = "Support 2-en-1 MagicPad4 + Galaxy S23 — gabarit paramétrique"
    sheet = add_parameter_sheet(doc)
    body = build_body(doc)
    doc.recompute()
    if body.Shape.ShapeType != "Solid" or len(body.Shape.Solids) != 1 or not body.Shape.isValid():
        raise RuntimeError("Le Body final n’est pas un seul solide valide")
    smoke = parameter_smoke_test(doc, body)
    docs_dir = os.path.join(output_dir, "docs")
    os.makedirs(docs_dir, exist_ok=True)
    best, detailed, orientation_status = verify_orientations(body.Shape, docs_dir)
    stl_path = os.path.join(output_dir, "Support_2_en_1_GABARIT_NON_VALIDE.stl")
    export_stl(body.Shape, best, stl_path)
    render_views(body.Shape, sheet, output_dir)
    status, stability_ok, raw_fit, reserved_fit = write_reports(doc, body, best, detailed, orientation_status, output_dir, docs_dir)
    fcstd_path = os.path.join(output_dir, "Support_2_en_1_parametrique.FCStd")
    doc.saveAs(fcstd_path)
    App.closeDocument(doc.Name)
    check = App.openDocument(fcstd_path)
    check_body = check.getObject("Support_Monobloc")
    reopened = check_body.Shape.isValid() and len(check_body.Shape.Solids) == 1
    expression_count = sum(len(obj.ExpressionEngine) for obj in check.Objects if hasattr(obj, "ExpressionEngine"))
    App.closeDocument(check.Name)
    summary = [
        "Statut : " + status,
        "FCStd : " + os.path.basename(fcstd_path),
        "STL : " + os.path.basename(stl_path),
        "Solide rouvert valide : " + str(reopened),
        "Expressions : " + str(expression_count),
        "Test paramétrique : " + smoke,
        "Orientation : RX %s RY %s RZ %s" % (best["rx"], best["ry"], best["rz"]),
        "Encombrement orienté : %.2f x %.2f x %.2f mm" % (best["dx"], best["dy"], best["dz"]),
        "Volume brut / réserve : %s / %s" % (raw_fit, reserved_fit),
        "Stabilité : " + str(stability_ok),
    ]
    with open(os.path.join(docs_dir, "generation_summary.txt"), "w", encoding="utf-8") as handle:
        handle.write("\n".join(summary) + "\n")
    print("\n".join(summary))


try:
    main()
except Exception:
    import traceback
    traceback.print_exc()
    raise
