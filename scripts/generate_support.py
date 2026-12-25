import argparse
import itertools
import json
import math
import os

import FreeCAD as App
import Part
import Mesh


ROWS = [
    ("section", "Appareils et coques", None, None, None),
    ("tablet_w", "MagicPad4 — largeur paysage", 273.4, "mm", "Constructeur HONOR"),
    ("tablet_h", "MagicPad4 — hauteur dans le plan", 178.8, "mm", "Constructeur HONOR"),
    ("tablet_t", "MagicPad4 — épaisseur", 4.8, "mm", "Constructeur HONOR"),
    ("tablet_case_w", "MagicPad4 — surlargeur coque", 0.0, "mm", "Mesurer si coque"),
    ("tablet_case_h", "MagicPad4 — surhauteur coque", 0.0, "mm", "Mesurer si coque"),
    ("tablet_case_t", "MagicPad4 — surepaisseur coque", 0.0, "mm", "Mesurer si coque"),
    ("tablet_corner", "MagicPad4 — rayon des coins", 8.0, "mm", "Valeur de gabarit"),
    ("phone_w", "Galaxy S23 — largeur paysage", 146.3, "mm", "Constructeur Samsung"),
    ("phone_h", "Galaxy S23 — hauteur dans le plan", 70.9, "mm", "Constructeur Samsung"),
    ("phone_t", "Galaxy S23 — épaisseur", 7.6, "mm", "Constructeur Samsung"),
    ("phone_case_w", "Galaxy S23 — surlargeur coque", 0.0, "mm", "Mesurer si coque"),
    ("phone_case_h", "Galaxy S23 — surhauteur coque", 0.0, "mm", "Mesurer si coque"),
    ("phone_case_t", "Galaxy S23 — surepaisseur coque", 0.0, "mm", "Mesurer si coque"),
    ("phone_corner", "Galaxy S23 — rayon des coins", 6.0, "mm", "Valeur de gabarit"),
    ("section", "Implantation", None, None, None),
    ("angle", "Inclinaison par rapport à la verticale", 18.0, "deg", "Modifiable"),
    ("origin_y", "Origine du plan des écrans — Y", -48.0, "mm", "Modifiable"),
    ("origin_z", "Origine du plan des écrans — Z", 12.0, "mm", "Modifiable"),
    ("device_gap", "Écart tablette / téléphone dans le plan", 12.0, "mm", "Modifiable"),
    ("clearance", "Jeu appareil / support", 0.4, "mm", "Modifiable"),
    ("lip_gap", "Jeu frontal des butées", 0.8, "mm", "Modifiable"),
    ("tablet_lip_h", "Recouvrement butée tablette", 4.0, "mm", "Inférieur à la bordure active"),
    ("phone_lip_h", "Recouvrement butée téléphone", 4.0, "mm", "Inférieur à la bordure active"),
    ("tablet_screen_margin", "Bordure basse active tablette", 10.0, "mm", "À mesurer"),
    ("phone_screen_margin", "Bordure basse active téléphone", 6.0, "mm", "À mesurer"),
    ("section", "Structure en quatre pièces", None, None, None),
    ("base_w", "Largeur de base entre flancs", 220.0, "mm", "Modifiable"),
    ("base_depth", "Profondeur de la base", 120.0, "mm", "Modifiable"),
    ("base_h", "Épaisseur de la base", 6.0, "mm", "Modifiable"),
    ("base_corner", "Rayon de la base en plan", 10.0, "mm", "Modifiable"),
    ("cheek_t", "Épaisseur des flancs", 10.0, "mm", "Modifiable"),
    ("shelf_t", "Épaisseur des tablettes d’appui", 6.0, "mm", "Modifiable"),
    ("lip_t", "Épaisseur des butées", 3.0, "mm", "Modifiable"),
    ("phone_lip_w", "Largeur de la butée téléphone", 160.0, "mm", "Modifiable"),
    ("pad_t", "Épaisseur des patins arrière", 3.0, "mm", "Modifiable"),
    ("tablet_pad_h", "Hauteur des patins tablette", 24.0, "mm", "Modifiable"),
    ("tablet_pad_low", "Position patin bas / hauteur tablette", 0.20, "", "Position à valider"),
    ("tablet_pad_high", "Position patin haut / hauteur tablette", 0.80, "", "Position à valider"),
    ("phone_pad_x", "Déport des patins téléphone", 45.0, "mm", "Position à valider"),
    ("phone_pad_w", "Largeur des patins téléphone", 20.0, "mm", "Modifiable"),
    ("phone_pad_h", "Hauteur des patins téléphone", 32.0, "mm", "Modifiable"),
    ("side_stop_h", "Hauteur des butées latérales basses", 12.0, "mm", "Position à valider"),
    ("side_stop_t", "Épaisseur des butées latérales", 2.5, "mm", "Modifiable"),
    ("assembly_clearance", "Jeu tenon / mortaise", 0.20, "mm", "Modifiable"),
    ("snap_h", "Saillie des ergots de retenue", 0.5, "mm", "Modifiable"),
    ("fillet_edge", "Congé courant", 1.0, "mm", "Appliqué si le noyau le permet"),
    ("fillet_contact", "Congé des contacts", 1.2, "mm", "Appliqué si le noyau le permet"),
    ("section", "USB-C et câbles à droite", None, None, None),
    ("tablet_port_ratio", "Port tablette / hauteur dans le plan", 0.50, "", "PROVISOIRE — mesurer"),
    ("phone_port_ratio", "Port téléphone / hauteur dans le plan", 0.50, "", "PROVISOIRE — mesurer"),
    ("tablet_guide_length", "Longueur du guide tablette", 32.0, "mm", "Modifiable"),
    ("phone_guide_length", "Longueur du guide téléphone", 47.0, "mm", "Modifiable"),
    ("port_clearance", "Jeu entre appareil et entrée de guide", 1.5, "mm", "Modifiable"),
    ("connector_v", "Enveloppe connecteur dans le plan", 18.0, "mm", "PROVISOIRE — mesurer"),
    ("connector_n", "Enveloppe connecteur en épaisseur", 12.0, "mm", "PROVISOIRE — mesurer"),
    ("cable_slot", "Largeur de la fente de câble", 6.0, "mm", "Supérieure au câble réel"),
    ("bellmouth", "Longueur de l’entrée évasée", 6.0, "mm", "Modifiable"),
    ("section", "Boutons et zones à garder libres", None, None, None),
    ("tablet_power_ratio", "Alimentation tablette / hauteur", 0.68, "", "PROVISOIRE — mesurer"),
    ("tablet_volume_ratio", "Volume tablette / hauteur", 0.40, "", "PROVISOIRE — mesurer"),
    ("phone_power_x", "Alimentation téléphone — X depuis centre", 40.0, "mm", "Bord supérieur en paysage"),
    ("phone_volume_x", "Volume téléphone — X depuis centre", -40.0, "mm", "Bord supérieur en paysage"),
    ("button_relief_l", "Longueur des dégagements boutons", 30.0, "mm", "PROVISOIRE — mesurer"),
    ("button_relief_w", "Largeur des dégagements boutons", 24.0, "mm", "PROVISOIRE — mesurer"),
    ("section", "Impression Bambu Lab A1", None, None, None),
    ("build_size", "Volume machine par axe", 256.0, "mm", "Constructeur Bambu Lab"),
    ("print_margin", "Marge réservée par côté et en Z", 8.0, "mm", "Jupe et supports à vérifier"),
]


def default_parameters():
    return {alias: float(value) for alias, label, value, unit, note in ROWS if alias != "section"}


def read_parameters(path):
    values = default_parameters()
    doc = App.openDocument(path)
    sheet = doc.getObject("Parametres")
    if sheet is None:
        raise RuntimeError("Feuille Parametres absente")
    for alias, label, value, unit, note in ROWS:
        if alias == "section":
            continue
        raw = sheet.get(alias)
        if hasattr(raw, "Value"):
            values[alias] = float(raw.Value)
        elif isinstance(raw, str):
            values[alias] = float(App.Units.Quantity(raw).Value)
        else:
            values[alias] = float(raw)
    App.closeDocument(doc.Name)
    return values


def derive(p):
    d = dict(p)
    d["tw"] = p["tablet_w"] + p["tablet_case_w"]
    d["th"] = p["tablet_h"] + p["tablet_case_h"]
    d["tt"] = p["tablet_t"] + p["tablet_case_t"]
    d["pw"] = p["phone_w"] + p["phone_case_w"]
    d["ph"] = p["phone_h"] + p["phone_case_h"]
    d["pt"] = p["phone_t"] + p["phone_case_t"]
    d["phone_v0"] = d["th"] + p["device_gap"]
    d["phone_top"] = d["phone_v0"] + d["ph"]
    d["inner_x"] = p["base_w"] / 2.0
    d["outer_x"] = d["inner_x"] + p["cheek_t"]
    d["tenon_outer"] = d["outer_x"] - 2.5
    d["tablet_port_v"] = d["th"] * p["tablet_port_ratio"]
    d["phone_port_v"] = d["phone_v0"] + d["ph"] * p["phone_port_ratio"]
    d["tablet_guide_inner"] = d["tw"] / 2.0 + p["port_clearance"]
    d["tablet_guide_outer"] = d["tablet_guide_inner"] + p["tablet_guide_length"]
    d["phone_guide_inner"] = d["pw"] / 2.0 + p["port_clearance"]
    d["phone_guide_outer"] = d["phone_guide_inner"] + p["phone_guide_length"]
    d["origin"] = App.Vector(0, p["origin_y"], p["origin_z"])
    d["reserved"] = p["build_size"] - 2.0 * p["print_margin"]
    return d


def point(d, x, v, n):
    a = math.radians(d["angle"])
    return App.Vector(
        x,
        d["origin"].y + v * math.sin(a) - n * math.cos(a),
        d["origin"].z + v * math.cos(a) + n * math.sin(a),
    )


def placement(d):
    return App.Placement(d["origin"], App.Rotation(App.Vector(1, 0, 0), 90.0 - d["angle"]))


def globalize(shape, d):
    result = shape.copy()
    result.Placement = placement(d).multiply(result.Placement)
    return result


def parallel_edges(shape, axis):
    result = []
    for edge in shape.Edges:
        if len(edge.Vertexes) != 2:
            continue
        a = edge.Vertexes[0].Point
        b = edge.Vertexes[1].Point
        delta = b.sub(a)
        if delta.Length < 1e-7:
            continue
        delta.normalize()
        if abs(delta.dot(App.Vector(*axis))) > 0.9999:
            result.append(edge)
    return result


def fillet(shape, edges, radius):
    if not edges or radius <= 0:
        return shape, 0
    try:
        result = shape.makeFillet(radius, edges)
        if result.isValid() and len(result.Solids) == 1:
            return result, len(edges)
    except Exception:
        pass
    return shape, 0


def box(x, y, z, w, h, d, radius=0.0, axis=(0, 0, 1), edge_radius=0.0):
    shape = Part.makeBox(w, h, d, App.Vector(x, y, z))
    count = 0
    if radius > 0:
        shape, count = fillet(shape, parallel_edges(shape, axis), radius)
    if edge_radius > 0:
        candidates = [e for e in shape.Edges if e.Length > 2.0 * edge_radius]
        shaped, added = fillet(shape, candidates, edge_radius)
        shape = shaped
        count += added
    return shape, count


def local_box(d, x, v, n, w, h, depth, radius=0.0, axis=(0, 0, 1), edge_radius=0.0):
    shape, count = box(x, v, n, w, h, depth, radius, axis, edge_radius)
    return globalize(shape, d), count


def fuse(shapes):
    result = shapes[0]
    if len(shapes) > 1:
        result = result.multiFuse(shapes[1:])
    return result.removeSplitter()


def cut(shape, tools):
    result = shape
    for tool in tools:
        result = result.cut(tool)
    return result.removeSplitter()


def yz(value):
    return App.Vector(0, value[0], value[1])


def device_shape(d, device):
    if device == "tablet":
        w, h, t, v0, corner = d["tw"], d["th"], d["tt"], 0.0, d["tablet_corner"]
    else:
        w, h, t, v0, corner = d["pw"], d["ph"], d["pt"], d["phone_v0"], d["phone_corner"]
    shape, count = box(-w / 2.0, v0, -t, w, h, t, corner, (0, 0, 1), 0.5)
    return globalize(shape, d)


def make_base(d):
    counts = {}
    inner = d["inner_x"]
    fit_x = -inner + d["assembly_clearance"]
    fit_w = 2.0 * inner - 2.0 * d["assembly_clearance"]
    base, counts["base"] = box(fit_x, -d["base_depth"] / 2.0, 0, fit_w, d["base_depth"], d["base_h"], d["base_corner"], (0, 0, 1), d["fillet_edge"])
    shelf, counts["shelf"] = local_box(d, fit_x, -d["shelf_t"] - d["clearance"], -d["tt"] - 3.0, fit_w, d["shelf_t"], d["tt"] + 6.0, 2.0, (0, 1, 0), d["fillet_contact"])
    lip, counts["lip"] = local_box(d, fit_x, -d["clearance"] - 0.8, d["lip_gap"], fit_w, d["tablet_lip_h"] + d["clearance"] + 0.8, d["lip_t"], 2.0, (0, 0, 1), d["fillet_contact"])
    pieces = [base, shelf, lip]
    tenon_z = 0.0
    for sign in (-1, 1):
        x = inner - 2.0 if sign > 0 else -d["tenon_outer"]
        w = d["tenon_outer"] - inner + 2.0
        tenon, counts["tenon"] = box(x, -45.0, tenon_z, w, 20.0, d["base_h"], 0.8, (0, 0, 1), 0.4)
        snap, counts["snap"] = box(x, -28.0, d["base_h"], w, 2.0, d["snap_h"], 0.4, (0, 0, 1), 0.0)
        pieces.extend([tenon, snap])
    shape = fuse(pieces)
    return shape, counts


def guide_geometry(d, device):
    if device == "tablet":
        thick = d["tt"]
        port_v = d["tablet_port_v"]
        inner = d["tablet_guide_inner"]
        outer = d["tablet_guide_outer"]
        arm_x = d["inner_x"]
        arm_back = -d["tt"] - 2.2
    else:
        thick = d["pt"]
        port_v = d["phone_port_v"]
        inner = d["phone_guide_inner"]
        outer = d["phone_guide_outer"]
        arm_x = d["phone_pad_x"] - d["phone_pad_w"] / 2.0
        arm_back = -d["pt"] - 2.4
    port_n = -thick / 2.0
    head, c1 = local_box(d, inner, port_v - 15.0, port_n - 12.0, outer - inner, 30.0, 24.0, 3.0, (1, 0, 0), d["fillet_edge"])
    arm, c2 = local_box(d, arm_x, port_v - 10.0, -25.0, outer - arm_x, 20.0, arm_back + 25.0, 1.5, (1, 0, 0), d["fillet_edge"])
    channel, c3 = local_box(d, inner - 2.0, port_v - d["connector_v"] / 2.0, port_n - d["connector_n"] / 2.0, outer - inner + 4.0 + d["bellmouth"], d["connector_v"], d["connector_n"], 3.2, (1, 0, 0), 0.0)
    slot, c4 = local_box(d, inner - 2.5, port_v + d["connector_v"] / 2.0 - 4.0, port_n - d["cable_slot"] / 2.0, outer - inner + 5.0 + d["bellmouth"], 9.0, d["cable_slot"], 1.5, (1, 0, 0), 0.0)
    bell, c5 = local_box(d, outer - d["bellmouth"], port_v - (d["connector_v"] + 4.0) / 2.0, port_n - (d["connector_n"] + 4.0) / 2.0, d["bellmouth"] + 2.0, d["connector_v"] + 4.0, d["connector_n"] + 4.0, 4.0, (1, 0, 0), 0.0)
    bell_slot, c6 = local_box(d, outer - d["bellmouth"] - 0.5, port_v + d["connector_v"] / 2.0 - 4.0, port_n - (d["cable_slot"] + 2.0) / 2.0, d["bellmouth"] + 3.0, 9.0, d["cable_slot"] + 2.0, 1.5, (1, 0, 0), 0.0)
    return [head, arm], [channel, slot, bell, bell_slot], c1 + c2 + c3 + c4 + c5 + c6


def side_stop_geometry(d, device, sign):
    if device == "tablet":
        half = d["tw"] / 2.0
        thick = d["tt"]
        v0 = 0.0
    else:
        half = d["pw"] / 2.0
        thick = d["pt"]
        v0 = d["phone_v0"]
    pad_n = -thick - d["clearance"] - d["pad_t"]
    edge = sign * (half + d["clearance"])
    tab_x = edge if sign > 0 else edge - d["side_stop_t"]
    tab_v = v0 - d["clearance"]
    tab_h = d["side_stop_h"] + d["clearance"]
    tab_n = pad_n - 1.0
    tab, c1 = local_box(d, tab_x, tab_v, tab_n, d["side_stop_t"], tab_h, d["lip_gap"] - tab_n, 0.8, (1, 0, 0), 0.0)
    if device == "tablet":
        arm_x = d["inner_x"] + 0.5 if sign > 0 else tab_x
        arm_end = tab_x + d["side_stop_t"] if sign > 0 else -d["inner_x"] - 0.5
    else:
        arm_x = d["phone_pad_x"] - d["phone_pad_w"] / 2.0 - 2.0 if sign > 0 else tab_x
        arm_end = tab_x + d["side_stop_t"] if sign > 0 else -d["phone_pad_x"] + d["phone_pad_w"] / 2.0 + 2.0
    arm, c2 = local_box(d, arm_x, tab_v, pad_n - 3.0, arm_end - arm_x, tab_h, 4.0, 0.8, (1, 0, 0), 0.0)
    return [tab, arm], c1 + c2


def make_crossbar(d):
    counts = {}
    inner = d["inner_x"]
    v0 = d["phone_v0"]
    fit_x = -inner + d["assembly_clearance"]
    fit_w = 2.0 * inner - 2.0 * d["assembly_clearance"]
    shelf, counts["shelf"] = local_box(d, fit_x, v0 - d["shelf_t"] - d["clearance"], -d["pt"] - 3.0, fit_w, d["shelf_t"], d["pt"] + 6.0, 2.0, (0, 1, 0), d["fillet_contact"])
    lip, counts["lip"] = local_box(d, -d["phone_lip_w"] / 2.0, v0 - d["clearance"] - 0.8, d["lip_gap"], d["phone_lip_w"], d["phone_lip_h"] + d["clearance"] + 0.8, d["lip_t"], 2.0, (0, 0, 1), d["fillet_contact"])
    pieces = [shelf, lip]
    pad_n = -d["pt"] - d["clearance"] - d["pad_t"]
    for sign in (-1, 1):
        x = sign * d["phone_pad_x"] - d["phone_pad_w"] / 2.0
        pad, counts["pads"] = local_box(d, x, v0 - d["shelf_t"], pad_n - 0.5, d["phone_pad_w"], d["shelf_t"] + d["phone_pad_h"], d["pad_t"] + 0.5, 3.0, (0, 0, 1), d["fillet_contact"])
        pieces.append(pad)
        stops, added = side_stop_geometry(d, "phone", sign)
        pieces.extend(stops)
        counts["side_stops"] = counts.get("side_stops", 0) + added
    guides, cuts, counts["guide"] = guide_geometry(d, "phone")
    pieces.extend(guides)
    center = point(d, 0, v0 - 3.0, -d["pt"] / 2.0)
    tenon_y = center.y - 5.0
    tenon_z = shelf.BoundBox.ZMin + 4.0
    d["cross_tenon_y"] = tenon_y
    d["cross_tenon_z"] = tenon_z
    for sign in (-1, 1):
        x = inner - 2.0 if sign > 0 else -d["tenon_outer"]
        w = d["tenon_outer"] - inner + 2.0
        tenon, counts["tenons"] = box(x, tenon_y, tenon_z, w, 26.0, 6.0, 0.8, (0, 0, 1), 0.4)
        snap, counts["snaps"] = box(x, tenon_y + 22.0, tenon_z + 6.0, w, 2.0, d["snap_h"], 0.4, (0, 0, 1), 0.0)
        pieces.extend([tenon, snap])
    shape = fuse(pieces)
    tools = list(cuts)
    for x in (d["phone_power_x"], d["phone_volume_x"]):
        tool, count = local_box(d, x - d["button_relief_w"] / 2.0, d["phone_top"] - d["button_relief_l"] / 2.0, -25.0, d["button_relief_w"], d["button_relief_l"], 40.0, 3.0, (0, 0, 1), 0.0)
        tools.append(tool)
    shape = cut(shape, tools)
    return shape, counts


def cheek_profile(d, x, thickness):
    pad_n = -d["tt"] - d["clearance"] - d["pad_t"]
    f0 = point(d, 0, -4.0, pad_n)
    f1 = point(d, 0, d["phone_v0"] + 12.0, pad_n)
    a = (f0.y - 18.0, 0.0)
    top = (f1.y + 8.0, f1.z + 8.0)
    outer_points = [
        a,
        (55.0, 0.0),
        (64.0, 10.0),
        (68.0, 30.0),
        (68.0, 55.0),
        (64.0, 95.0),
        (58.0, 140.0),
        (50.0, 180.0),
        (f1.y + 20.0, f1.z + 6.0),
        top,
        (f1.y, f1.z),
        (f0.y, f0.z),
        (f0.y - 12.0, f0.z + 3.0),
        (a[0], 6.0),
    ]
    outer_wire = Part.makePolygon([yz(v) for v in outer_points] + [yz(outer_points[0])])
    shape = Part.Face(outer_wire).extrude(App.Vector(thickness, 0, 0))
    shape, count = fillet(shape, parallel_edges(shape, (1, 0, 0)), 2.5)
    shape.translate(App.Vector(x, 0, 0))
    def front_y(z):
        return f0.y + (f1.y - f0.y) * (z - f0.z) / (f1.z - f0.z)
    inner_points = [
        (front_y(24.0) + 14.0, 24.0),
        (44.0, 24.0),
        (54.0, 45.0),
        (56.0, 85.0),
        (50.0, 130.0),
        (40.0, 170.0),
        (front_y(185.0) + 22.0, 185.0),
        (front_y(185.0) + 12.0, 185.0),
        (front_y(170.0) + 13.0, 170.0),
        (front_y(130.0) + 13.0, 130.0),
        (front_y(90.0) + 13.0, 90.0),
        (front_y(50.0) + 13.0, 50.0),
    ]
    inner_wire = Part.makePolygon([yz(v) for v in inner_points] + [yz(inner_points[0])])
    opening = Part.Face(inner_wire).extrude(App.Vector(thickness + 4.0, 0, 0))
    opening, added = fillet(opening, parallel_edges(opening, (1, 0, 0)), 3.0)
    count += added
    opening.translate(App.Vector(x - 2.0, 0, 0))
    shape = shape.cut(opening).removeSplitter()
    return shape, count


def make_cheek(d, side):
    sign = 1 if side == "right" else -1
    x = d["inner_x"] if sign > 0 else -d["outer_x"]
    shape, count = cheek_profile(d, x, d["cheek_t"])
    counts = {"profile": count}
    pieces = [shape]
    pad_n = -d["tt"] - d["clearance"] - d["pad_t"]
    for ratio in (d["tablet_pad_low"], d["tablet_pad_high"]):
        v = d["th"] * ratio
        px = sign * (d["inner_x"] + d["cheek_t"] / 2.0) - d["cheek_t"] / 2.0
        pad, added = local_box(d, px, v - d["tablet_pad_h"] / 2.0, pad_n - 0.5, d["cheek_t"], d["tablet_pad_h"], d["pad_t"] + 0.5, 3.0, (0, 0, 1), d["fillet_contact"])
        pieces.append(pad)
        counts["pads"] = counts.get("pads", 0) + added
    stops, added = side_stop_geometry(d, "tablet", sign)
    pieces.extend(stops)
    counts["side_stops"] = added
    tools = []
    if side == "right":
        guides, cuts, added = guide_geometry(d, "tablet")
        pieces.extend(guides)
        counts["guide"] = added
        tools.extend(cuts)
        for ratio in (d["tablet_power_ratio"], d["tablet_volume_ratio"]):
            x0 = d["tw"] / 2.0 - 4.0
            tool, added = local_box(d, x0, d["th"] * ratio - d["button_relief_l"] / 2.0, -25.0, d["tablet_guide_outer"] - x0 + 5.0, d["button_relief_l"], 40.0, 3.0, (0, 0, 1), 0.0)
            tools.append(tool)
    shape = fuse(pieces)
    slot_x = d["inner_x"] - d["assembly_clearance"] if sign > 0 else -d["tenon_outer"] - d["assembly_clearance"]
    slot_w = d["tenon_outer"] - d["inner_x"] + 2.0 * d["assembly_clearance"]
    base_slot, added = box(slot_x, -d["base_depth"] / 2.0 - 1.0, -0.2, slot_w, 37.0, d["base_h"] + d["snap_h"] + 0.4, 0.8, (0, 0, 1), 0.0)
    cross_slot, added2 = box(slot_x, 0.0, d["cross_tenon_z"] - d["assembly_clearance"], slot_w, d["cross_tenon_y"] + 26.0 + d["assembly_clearance"], 6.0 + d["snap_h"] + 2.0 * d["assembly_clearance"], 0.8, (0, 0, 1), 0.0)
    tools.extend([base_slot, cross_slot])
    shape = cut(shape, tools)
    return shape, counts


def build_shapes(p):
    d = derive(p)
    base, base_counts = make_base(d)
    crossbar, cross_counts = make_crossbar(d)
    left, left_counts = make_cheek(d, "left")
    right, right_counts = make_cheek(d, "right")
    shapes = {"base": base, "left": left, "right": right, "crossbar": crossbar}
    counts = {"base": base_counts, "left": left_counts, "right": right_counts, "crossbar": cross_counts}
    d["assembly_reliefs"] = {}
    for moving in ("base", "crossbar"):
        for side in ("left", "right"):
            common = shapes[moving].common(shapes[side])
            tools = []
            for solid in common.Solids:
                if solid.Volume <= 1e-7:
                    continue
                bounds = solid.BoundBox
                margin = d["assembly_clearance"]
                tools.append(Part.makeBox(bounds.XLength + 2.0 * margin, bounds.YLength + 2.0 * margin, bounds.ZLength + 2.0 * margin, App.Vector(bounds.XMin - margin, bounds.YMin - margin, bounds.ZMin - margin)))
            if tools:
                shapes[moving] = cut(shapes[moving], tools)
                d["assembly_reliefs"][moving + "_" + side] = sum(tool.Volume for tool in tools)
    return d, shapes, counts


def print_shape(shape, name, d):
    result = shape.copy()
    if name == "crossbar":
        rotation = App.Rotation(App.Vector(1, 0, 0), d["angle"])
    elif name == "right":
        rotation = App.Rotation(App.Vector(0, 1, 0), -90.0)
    elif name == "left":
        rotation = App.Rotation(App.Vector(0, 1, 0), 90.0)
    else:
        rotation = App.Rotation()
    result.Placement = App.Placement(App.Vector(), rotation).multiply(result.Placement)
    vertices, triangles = result.tessellate(0.12)
    result.translate(App.Vector(-min(v.x for v in vertices), -min(v.y for v in vertices), -min(v.z for v in vertices)))
    return result


def mesh_metrics(shape):
    vertices, triangles = shape.tessellate(0.5)
    minimum = min(v.z for v in vertices)
    overhang = 0.0
    contact = 0.0
    total = 0.0
    for triangle in triangles:
        a, b, c = (vertices[i] for i in triangle)
        cross = b.sub(a).cross(c.sub(a))
        area = cross.Length / 2.0
        if area < 1e-9:
            continue
        normal = cross.normalize()
        total += area
        on_bed = all(abs(v.z - minimum) < 1e-4 for v in (a, b, c))
        if normal.z < -math.cos(math.radians(45.0)) and not on_bed:
            overhang += area
        if on_bed and normal.z < -0.99:
            contact += area
    return overhang, contact, total


def add_sheet(doc, p, d):
    sheet = doc.addObject("Spreadsheet::Sheet", "Parametres")
    sheet.Label = "Paramètres — modifier puis régénérer"
    for cell, value in (("A1", "Paramètre"), ("B1", "Valeur"), ("C1", "Unité"), ("D1", "Source / action")):
        sheet.set(cell, value)
    row = 2
    for alias, label, value, unit, note in ROWS:
        sheet.set("A%d" % row, label)
        if alias == "section":
            for column in "ABCD":
                sheet.setBackground(column + str(row), (0.82, 0.86, 0.90, 1.0))
        else:
            sheet.set("B%d" % row, ("%.6f" % p[alias]).rstrip("0").rstrip(".") + ((" " + unit) if unit else ""))
            sheet.set("C%d" % row, unit)
            sheet.set("D%d" % row, note)
            sheet.setAlias("B%d" % row, alias)
            if "PROVISOIRE" in note or "mesurer" in note.lower() or "valider" in note.lower():
                sheet.setBackground("B%d" % row, (1.0, 0.84, 0.55, 1.0))
        row += 1
    row += 1
    sheet.set("A%d" % row, "Valeurs dérivées")
    derived = [
        ("Largeur totale tablette", d["tw"], "mm"),
        ("Hauteur totale tablette", d["th"], "mm"),
        ("Épaisseur totale tablette", d["tt"], "mm"),
        ("Largeur totale téléphone", d["pw"], "mm"),
        ("Hauteur totale téléphone", d["ph"], "mm"),
        ("Épaisseur totale téléphone", d["pt"], "mm"),
        ("Bas du téléphone dans le plan", d["phone_v0"], "mm"),
        ("Haut du téléphone dans le plan", d["phone_top"], "mm"),
        ("Encombrement maximal par axe avec marge", d["reserved"], "mm"),
    ]
    for label, value, unit in derived:
        row += 1
        sheet.set("A%d" % row, label)
        sheet.set("B%d" % row, "%.4f %s" % (value, unit))
        sheet.setBackground("B%d" % row, (0.88, 0.88, 0.88, 1.0))
    sheet.setColumnWidth("A", 340)
    sheet.setColumnWidth("B", 150)
    sheet.setColumnWidth("C", 80)
    sheet.setColumnWidth("D", 330)
    sheet.set("F1", "Régénération")
    sheet.set("F2", "Modifier les cellules puis lancer : SUPPORT_INPUT=Support_2_en_1_parametrique.FCStd SUPPORT_OUTPUT=. freecadcmd scripts/generate_support.py")
    sheet.set("F3", "Les formes sont reconstruites par le script ; les cellules dérivées grisées sont informatives.")
    sheet.set("F4", "Les cellules orange demandent une mesure sur les appareils, coques et connecteurs réels.")
    sheet.setColumnWidth("F", 650)
    return sheet


def add_object(doc, name, label, shape, group=None):
    obj = doc.addObject("Part::Feature", name)
    obj.Label = label
    obj.Shape = shape
    if group is not None:
        group.addObject(obj)
    return obj


def save_document(path, p, d, shapes, printed, counts, reports):
    doc = App.newDocument("Support_2_en_1")
    doc.Label = "Support 2-en-1 MagicPad4 + Galaxy S23 — quatre pièces"
    add_sheet(doc, p, d)
    assembly = doc.addObject("App::Part", "Assemblage")
    assembly.Label = "Assemblage en position d’usage"
    names = {"base": "01_Base", "left": "02_Flanc_gauche", "right": "03_Flanc_droit", "crossbar": "04_Traverse_telephone"}
    for key in ("base", "left", "right", "crossbar"):
        obj = add_object(doc, names[key], names[key], shapes[key], assembly)
        obj.addProperty("App::PropertyString", "OrientationImpression", "Fabrication")
        obj.OrientationImpression = reports[key]["orientation"]
        obj.addProperty("App::PropertyInteger", "CongesAppliques", "Fabrication")
        obj.CongesAppliques = sum(counts[key].values())
    add_object(doc, "Reference_MagicPad4", "MagicPad4 — référence non structurelle", device_shape(d, "tablet"), assembly)
    add_object(doc, "Reference_Galaxy_S23", "Galaxy S23 — référence non structurelle", device_shape(d, "phone"), assembly)
    print_group = doc.addObject("App::Part", "Orientations_impression")
    print_group.Label = "Copies orientées pour export STL"
    for key in ("base", "left", "right", "crossbar"):
        obj = add_object(doc, "Impression_" + names[key], "STL — " + names[key], printed[key], print_group)
        obj.Visibility = False
    doc.addObject("App::FeaturePython", "Regeneration")
    doc.getObject("Regeneration").addProperty("App::PropertyString", "Commande", "Documentation")
    doc.getObject("Regeneration").Commande = "SUPPORT_INPUT=Support_2_en_1_parametrique.FCStd SUPPORT_OUTPUT=. freecadcmd scripts/generate_support.py"
    doc.recompute()
    doc.saveAs(path)
    App.closeDocument(doc.Name)


def export_step(path, shapes):
    import Import

    names = {
        "base": ("Base", "01_Base"),
        "left": ("FlancGauche", "02_Flanc_gauche"),
        "right": ("FlancDroit", "03_Flanc_droit"),
        "crossbar": ("TraverseTelephone", "04_Traverse_telephone"),
    }
    doc = App.newDocument("SupportStepExport")
    objects = []
    for key in ("base", "left", "right", "crossbar"):
        internal, label = names[key]
        obj = doc.addObject("Part::Feature", internal)
        obj.Label = label
        obj.Shape = shapes[key]
        objects.append(obj)
    doc.recompute()
    Import.export(objects, path)
    App.closeDocument(doc.Name)
    check = App.newDocument("SupportStepCheck")
    Import.insert(path, check.Name)
    imported = [obj for obj in check.Objects if obj.TypeId == "Part::Feature" and hasattr(obj, "Shape") and not obj.Shape.isNull() and len(obj.Shape.Solids) > 0]
    imported_shapes = [obj.Shape for obj in imported]
    solid_count = sum(len(shape.Solids) for shape in imported_shapes)
    valid = all(shape.isValid() for shape in imported_shapes)
    source_volume = sum(shape.Volume for shape in shapes.values())
    imported_volume = sum(shape.Volume for shape in imported_shapes)
    def limits(items):
        vertices = [vertex for shape in items for vertex in shape.tessellate(0.12)[0]]
        return (
            min(vertex.x for vertex in vertices), max(vertex.x for vertex in vertices),
            min(vertex.y for vertex in vertices), max(vertex.y for vertex in vertices),
            min(vertex.z for vertex in vertices), max(vertex.z for vertex in vertices),
        )
    source_bounds = limits(shapes.values())
    imported_bounds = limits(imported_shapes)
    bounds_delta = max(abs(a - b) for a, b in zip(source_bounds, imported_bounds))
    App.closeDocument(check.Name)
    if len(imported) != 4 or solid_count != 4 or not valid:
        raise RuntimeError("STEP : réimportation invalide, %d objets et %d solides" % (len(imported), solid_count))
    if abs(source_volume - imported_volume) > max(0.01, source_volume * 1e-7) or bounds_delta > 0.01:
        raise RuntimeError("STEP : volume ou positions modifiés — source %.9f, import %.9f, écart bornes %.9f" % (source_volume, imported_volume, bounds_delta))
    return {
        "file": os.path.basename(path),
        "imported_objects": len(imported),
        "imported_solids": solid_count,
        "valid": valid,
        "volume_mm3": imported_volume,
        "max_bounds_delta_mm": bounds_delta,
    }


def render_views(path, d, shapes):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection

    def triangles(shape):
        vertices, faces = shape.tessellate(0.8)
        return [[(vertices[i].x, vertices[i].y, vertices[i].z) for i in face] for face in faces]

    def draw(axis, objects):
        points = []
        for shape, color, alpha in objects:
            tris = triangles(shape)
            points.extend([p for tri in tris for p in tri])
            axis.add_collection3d(Poly3DCollection(tris, facecolor=color, edgecolor=(0.12, 0.14, 0.17, 0.16), linewidth=0.12, alpha=alpha))
        xs, ys, zs = zip(*points)
        center = ((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2, (min(zs) + max(zs)) / 2)
        span = max(max(xs) - min(xs), max(ys) - min(ys), max(zs) - min(zs)) * 0.56
        axis.set_xlim(center[0] - span, center[0] + span)
        axis.set_ylim(center[1] - span, center[1] + span)
        axis.set_zlim(center[2] - span, center[2] + span)
        axis.set_box_aspect((1, 1, 1))
        axis.view_init(elev=18, azim=-58)
        axis.set_axis_off()

    fig = plt.figure(figsize=(11, 8))
    axis = fig.add_subplot(111, projection="3d")
    objects = [(shape, "#f2f2f0", 1.0) for shape in shapes.values()]
    objects.extend([(device_shape(d, "tablet"), "#4c78a8", 0.68), (device_shape(d, "phone"), "#59a14f", 0.72)])
    draw(axis, objects)
    axis.set_title("Support 2-en-1 — appareils en paysage dans un même plan incliné")
    fig.tight_layout()
    fig.savefig(path, dpi=180)
    plt.close(fig)


def validate_and_export(output, d, shapes, counts):
    stl_dir = os.path.join(output, "STL")
    views_dir = os.path.join(output, "views")
    docs_dir = os.path.join(output, "docs")
    for directory in (stl_dir, views_dir, docs_dir):
        os.makedirs(directory, exist_ok=True)
    filenames = {"base": "01_Base.stl", "left": "02_Flanc_gauche.stl", "right": "03_Flanc_droit.stl", "crossbar": "04_Traverse_telephone.stl"}
    orientations = {
        "base": "Base sur Z=0, sans retournement",
        "left": "Face interne sur le plateau, rotation Y +90°",
        "right": "Face interne sur le plateau, rotation Y -90° ; guide vertical",
        "crossbar": "Rotation X de l’angle d’inclinaison ; fentes USB-C ouvertes vers Z+",
    }
    printed = {key: print_shape(shape, key, d) for key, shape in shapes.items()}
    tablet = device_shape(d, "tablet")
    phone = device_shape(d, "phone")
    reports = {}
    errors = []
    assembly_intersections = {}
    for first, second in itertools.combinations(shapes, 2):
        volume = shapes[first].common(shapes[second]).Volume
        key = first + "_" + second
        assembly_intersections[key] = volume
        if volume > 1e-4:
            errors.append("Intersection assemblage %s / %s : %.6f mm³" % (first, second, volume))
    for key, shape in shapes.items():
        if not shape.isValid() or len(shape.Solids) != 1:
            errors.append("%s : solide CAO invalide ou non connexe" % key)
        tablet_intersection = shape.common(tablet).Volume
        phone_intersection = shape.common(phone).Volume
        if tablet_intersection > 1e-5 or phone_intersection > 1e-5:
            errors.append("%s : intersection appareil %.6f / %.6f mm³" % (key, tablet_intersection, phone_intersection))
        path = os.path.join(stl_dir, filenames[key])
        mesh = Mesh.Mesh(printed[key].tessellate(0.12))
        mesh.removeDuplicatedPoints()
        mesh.removeDuplicatedFacets()
        mesh.harmonizeNormals()
        mesh.write(path)
        mesh = Mesh.Mesh(path)
        bounds = mesh.BoundBox
        dimensions = [bounds.XLength, bounds.YLength, bounds.ZLength]
        fit = all(value <= d["reserved"] + 1e-4 for value in dimensions)
        if not fit:
            errors.append("%s : encombrement %.2f × %.2f × %.2f mm" % (key, *dimensions))
        solid = mesh.isSolid()
        nonmanifolds = mesh.hasNonManifolds()
        intersections = mesh.hasSelfIntersections()
        if not solid or nonmanifolds or intersections:
            errors.append("%s : contrôle STL solide=%s non-variétés=%s intersections=%s" % (key, solid, nonmanifolds, intersections))
        overhang, contact, area = mesh_metrics(printed[key])
        if abs(bounds.ZMin) > 0.01:
            errors.append("%s : minimum Z du STL = %.4f mm au lieu de 0" % (key, bounds.ZMin))
        if contact < 100.0:
            errors.append("%s : contact plateau insuffisant (%.2f mm²)" % (key, contact))
        reports[key] = {
            "file": "STL/" + filenames[key],
            "orientation": orientations[key],
            "dimensions_mm": dimensions,
            "fit_with_margin": fit,
            "facets": mesh.CountFacets,
            "solid": solid,
            "nonmanifolds": nonmanifolds,
            "self_intersections": intersections,
            "volume_mm3": shape.Volume,
            "tablet_intersection_mm3": tablet_intersection,
            "phone_intersection_mm3": phone_intersection,
            "overhang_area_mm2": overhang,
            "bed_contact_area_mm2": contact,
            "surface_area_mm2": area,
            "fillets": counts[key],
        }
    render_views(os.path.join(views_dir, "assemblee.png"), d, shapes)
    report = {
        "status": "CONFORME_AUX_CONTROLES_CAO" if not errors else "ECHEC_CONTROLES_CAO",
        "errors": errors,
        "reserved_dimensions_mm": d["reserved"],
        "machine_dimensions_mm": [d["build_size"]] * 3,
        "screen_plane": "Faces avant tablette et téléphone dans le plan local N=0",
        "angle_from_vertical_deg": d["angle"],
        "assembly_intersections_mm3": assembly_intersections,
        "assembly_reliefs_mm3": d.get("assembly_reliefs", {}),
        "parts": reports,
        "limits": "Contrôles CAO et maillage seulement ; mesures réelles et aperçu Bambu Studio avec jupe/supports requis avant impression.",
    }
    with open(os.path.join(docs_dir, "verification.json"), "w", encoding="utf-8") as handle:
        json.dump(report, handle, ensure_ascii=False, indent=2)
    lines = [
        "# Vérification CAO et STL",
        "",
        "**%s**" % report["status"],
        "",
        "Volume A1 : 256 × 256 × 256 mm. Encombrement maximal contrôlé avec marge : %.1f mm par axe." % d["reserved"],
        "",
        "| Pièce | Dimensions STL orientée (mm) | Facettes | Solide | Marge | Intersection appareils |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for key, item in reports.items():
        lines.append("| %s | %.2f × %.2f × %.2f | %d | %s | %s | %.6f mm³ |" % (item["file"], *item["dimensions_mm"], item["facets"], item["solid"], item["fit_with_margin"], item["tablet_intersection_mm3"] + item["phone_intersection_mm3"]))
    lines.extend([
        "",
        "Intersection volumique maximale entre pièces dans l’assemblage : **%.6f mm³**." % max(assembly_intersections.values()),
        "",
        "Les écrans sont dans le même plan par construction. Les contacts sont limités au châssis inférieur et à des patins arrière ; aucun cadre n’entoure les dalles.",
        "",
        "Les surfaces de surplomb sont indicatives et ne remplacent pas l’aperçu des couches. Vérifier dans Bambu Studio chaque STL avec jupe et supports, puis confirmer les dégagements sur les appareils et connecteurs réels.",
        "",
    ])
    if errors:
        lines.extend(["## Erreurs", ""] + ["- " + error for error in errors])
    with open(os.path.join(docs_dir, "VERIFICATION.md"), "w", encoding="utf-8") as handle:
        handle.write("\n".join(lines) + "\n")
    return printed, reports, errors


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default=os.environ.get("SUPPORT_INPUT"))
    parser.add_argument("--output", default=os.environ.get("SUPPORT_OUTPUT", "."))
    parser.add_argument("--smoke-test", action="store_true", default=os.environ.get("SUPPORT_SMOKE_TEST") == "1")
    args, unknown = parser.parse_known_args()
    output = os.path.abspath(args.output)
    os.makedirs(output, exist_ok=True)
    p = read_parameters(os.path.abspath(args.input)) if args.input else default_parameters()
    d, shapes, counts = build_shapes(p)
    printed, reports, errors = validate_and_export(output, d, shapes, counts)
    fcstd = os.path.join(output, "Support_2_en_1_parametrique.FCStd")
    save_document(fcstd, p, d, shapes, printed, counts, reports)
    step_report = export_step(os.path.join(output, "Support_2_en_1_assemble.step"), shapes)
    verification_path = os.path.join(output, "docs", "verification.json")
    with open(verification_path, encoding="utf-8") as handle:
        verification = json.load(handle)
    verification["step"] = step_report
    with open(verification_path, "w", encoding="utf-8") as handle:
        json.dump(verification, handle, ensure_ascii=False, indent=2)
    with open(os.path.join(output, "docs", "VERIFICATION.md"), "a", encoding="utf-8") as handle:
        handle.write("\n## Assemblage STEP\n\n- Fichier : `%s`.\n- Réimportation FreeCAD : **%d objets, %d solides valides**.\n- Volume : **%.3f mm³** ; écart maximal de boîte englobante : **%.6f mm**.\n- Les appareils de référence ne sont pas inclus dans ce STEP.\n" % (step_report["file"], step_report["imported_objects"], step_report["imported_solids"], step_report["volume_mm3"], step_report["max_bounds_delta_mm"]))
    if args.smoke_test and not errors:
        changed = dict(p)
        changed["angle"] += 1.0
        changed["tablet_case_w"] += 2.0
        changed["phone_case_t"] += 1.0
        test_d, test_shapes, test_counts = build_shapes(changed)
        if not all(shape.isValid() and len(shape.Solids) == 1 for shape in test_shapes.values()):
            errors.append("Test paramétrique échoué")
    summary = {
        "fcstd": os.path.basename(fcstd),
        "step": step_report,
        "stl": [reports[key]["file"] for key in reports],
        "errors": errors,
        "dimensions": {key: reports[key]["dimensions_mm"] for key in reports},
        "smoke_test": bool(args.smoke_test),
    }
    with open(os.path.join(output, "docs", "generation_summary.json"), "w", encoding="utf-8") as handle:
        json.dump(summary, handle, ensure_ascii=False, indent=2)
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    if errors:
        raise RuntimeError(" ; ".join(errors))


if __name__ == "__main__" or __name__ == os.path.splitext(os.path.basename(__file__))[0]:
    main()
