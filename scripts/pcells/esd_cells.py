# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""The ESD cell families: which reference cells are the templates, what their parameters are, where the cuts go.

Pure Python (uses esd_stretch_engine only). Lengths in the interface are micrometres, inside database units (nm).
The gates of a template are recorded in its reference data: the rectangles where Poly2 lies over COMP. The finger
width W is their height, the gate length L their width.
"""
import os
from esd_stretch_engine import load, auto_stretch, drop_layers, StretchError

HERE = os.path.dirname(os.path.abspath(__file__))
COMP, POLY, M3, V2 = "22/0", "30/0", "42/0", "38/0"
GRID = 5   # nm

FAMILIES = {
    # output NMOS: nfet_06v0_dss, 4 legs of 2 fingers (shared drain in the middle of a leg), guard ring, metal stacks
    "esd_nmos": {"templates": {"4T": "comp018green_out_paddrv_4T_NMOS_GROUP", "6T": "comp018green_out_paddrv_6T_NMOS_GROUP"},
                 "l_free": True},
    # output PMOS: pfet_06v0_dss, 12 fingers
    "esd_pmos": {"templates": {"4T": "comp018green_out_paddrv_4T_PMOS_GROUP", "6T": "comp018green_out_paddrv_6T_PMOS_GROUP"},
                 "l_free": True},
}
# Foundry design manual (google/gf180mcu-pdk de3240d, docs/physical_verification/design_manual/tables_clear/
# 58_HV_SAB_MOSFET_168.csv and 59_HV2_SAB_MOSFET_170.csv), rules HVNESD / HVPESD .3, .4(b), .4(c), .6(b), .6(c).
# These rules are not in the KLayout DRC deck, so they are checked here. Lengths in um.
GUIDELINE = {"esd_nmos": {"rule": "HVNESD", "l_min": 0.8, "w_min": 20, "w_max": 60, "total_min": 200, "total_max": 720, "w_rec": 25, "total_rec": 300},
             "esd_pmos": {"rule": "HVPESD", "l_min": 0.7, "w_min": 20, "w_max": 60, "total_min": 300, "total_max": 720, "w_rec": 25, "total_rec": 450}}
_cache = {}


def guideline_check(family, w_um, l_um, nf):
    """List of the manual's ESD transistor rules that a size breaks (empty list: inside the rules)."""
    g = GUIDELINE[family]; r = g["rule"]; out = []
    if l_um < g["l_min"]: out.append(f"G_{r}.3: channel length {l_um:g} < {g['l_min']:g}")
    if w_um < g["w_min"]: out.append(f"{r}.4(b): finger width {w_um:g} < {g['w_min']:g}")
    if w_um > g["w_max"]: out.append(f"{r}.4(c): finger width {w_um:g} > {g['w_max']:g}")
    if w_um * nf < g["total_min"]: out.append(f"{r}.6(b): total width {w_um * nf:g} < {g['total_min']:g}")
    if w_um * nf > g["total_max"]: out.append(f"{r}.6(c): total width {w_um * nf:g} > {g['total_max']:g}")
    return out


def template(family, name):
    key = (family, name)
    if key not in _cache:
        geo = load(os.path.join(HERE, "refdata", FAMILIES[family]["templates"][name] + ".json.gz"))
        _cache[key] = (geo, analyse(geo))
    return _cache[key]


def analyse(geo):
    """The gates of a template (recorded by extract_refdata.py): dict(w, l, gates=[x centre], ycut, nf)."""
    gates = [tuple(g) for g in geo.get("gates", [])]
    if not gates:
        raise ValueError("no gate recorded in template")
    ws = {g[3] - g[1] for g in gates}; ls = {g[2] - g[0] for g in gates}; ys = {(g[1], g[3]) for g in gates}
    assert len(ws) == 1 and len(ls) == 1 and len(ys) == 1, (ws, ls, ys)
    y0, y1 = ys.pop()
    return {"w": ws.pop(), "l": ls.pop(), "gates": sorted((g[0], g[2]) for g in gates), "y": (y0, y1), "nf": len(gates)}


def nearest_template(family, w_um, l_um):
    """Among the templates whose gate is not longer than asked for (a gate is never shrunk), the one whose finger
    width is nearest; a tie goes to the wider one. None if the gate length asked for is below every template's."""
    best = None
    for name in FAMILIES[family]["templates"]:
        _, info = template(family, name)
        if l_um is not None and info["l"] > round(l_um * 1000):
            continue
        d = (abs(info["w"] - round(w_um * 1000)), -info["w"])
        if best is None or d < best[0]:
            best = (d, name)
    return best[1] if best else None


def generate(family, w_um=None, l_um=None, tmpl="auto", metal3=True, guideline=True):
    """Geometry of a cell of the family. None for w_um / l_um means the template's own value."""
    if tmpl == "auto":
        tmpl = nearest_template(family, w_um, l_um) if w_um is not None else sorted(FAMILIES[family]["templates"])[0]
    if tmpl is None:
        raise StretchError(f"gate length {l_um:g} um is below that of every template of {family}")
    geo, info = template(family, tmpl)
    w = info["w"] if w_um is None else int(round(w_um * 1000))
    l = info["l"] if l_um is None else int(round(l_um * 1000))
    if w % GRID or l % GRID:
        raise StretchError("w and l must be multiples of 0.005 um")
    if l < info["l"]:
        raise StretchError(f"gate length {l / 1000:g} um is below template {tmpl}'s {info['l'] / 1000:g} um; gates are not shrunk")
    broken = guideline_check(family, w / 1000, l / 1000, info["nf"])
    if broken and guideline:
        raise StretchError("outside the foundry's ESD transistor rules: " + "; ".join(broken))
    cuts = {}
    g, cuts["w"] = auto_stretch(geo, "y", info["y"][0], info["y"][1], w - info["w"])
    for (x0, x1) in sorted(info["gates"], reverse=True):       # from the right, so the gates further left stay put
        g, cuts["l"] = auto_stretch(g, "x", x0, x1, l - info["l"], keep=300)
    if not metal3:
        g = drop_layers(g, {M3, V2})
    meta = {"family": family, "template": tmpl, "reference_cell": FAMILIES[family]["templates"][tmpl], "w_um": w / 1000, "l_um": l / 1000,
            "nf": info["nf"], "w_total_um": w * info["nf"] / 1000, "template_w_um": info["w"] / 1000, "template_l_um": info["l"] / 1000,
            "origin_gate_corner": (info["gates"][0][0], info["y"][0]), "cuts": cuts, "guideline_broken": broken}
    return g, meta
