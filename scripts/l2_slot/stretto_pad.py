#!/usr/bin/env python3
"""The input pad cell gf180mcu_IOPadSingle2Diff with all six DDA units inside (owner, 13 Dec, via the coordinator:
"the PAD CELL holds all 6 DDA input pairs (M1 / M2 / A1 / A2 / F1 / F2)"; the pad cell and its pad75 LVS netlist are
l2-slot's to redesign). Pad-local um, 75 x 350, core edge y = 350.

Base: g1-pad-devices' cdm_right pad (macros/gf180_cm_io/layout/variants/cdm_right/gf180_cm_io__asig_in_cdmr.gds.gz),
used as delivered (its cells keep their names and content). It has full-width supply rails on Metal3 / Metal4 /
Metal5 from y 198 to 348.4, so the units are wired in Metal1 / Metal2 only and reach the rails through Via2 taps under
the rail of their net. Free room (0.6 um from the pad's Metal1 / Metal2 / COMP / poly, 1.0 um from its n-wells):
x 2.4 .. 55.5 for y 208 .. 270, x 2.5 .. 41.8 for y 270 .. 310, x 1.1 .. 64.6 above y 310, x 58.7 .. 71.5 for
y 208 .. 265.

Cells, pinned by commit (left column, bottom to top):
    s2p_tails   pmos_dda_tails6 (l1-pmos-arrays 2fb8efe9): the twelve tail sources, vbp, vdd = DVDD
    s2p_deg     deg_r6_ab (l1-passives b8244125, thin floating poly dummies, 36.00 x 43.65): the six units'
                degeneration resistors, body DVSS
    s2p_pairs   pmos_dda_pairs6 (2fb8efe9): the twelve input devices, one tub each; u0 / u1 = A1 / A2 (inner quad),
                u2 / u3 = F2 / F1, u4 / u5 = M1 / M2
    s2p_rtie    rtie_pair (b8244125, thin dummies, 5.20 x 8.73): the clamp gate ties RN (ng - DVSS) and RP
                (pg - DVDD), body VSS
    s2p_pad     the pad, wrapped: its ana label at the wrapper's top level, the clamp gate-tie bars ng / pg of
                l2-input-pad's pad75 (labels ng / pg), a token outline at the origin (its metal is an obstacle
                everywhere)
    s2p_tap_*   Via2 taps (Metal2 / Via2 / Metal3) under the DVDD, DVSS and VSS rails

    python3 scripts/l2_slot/stretto_pad.py [<dir>/s2p_place.gds]
"""
import json
import os
import subprocess
import sys

import klayout.db as db

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import p3prims as P  # noqa: E402

ROOT = P.ROOT
PAD_GDS = "macros/gf180_cm_io/layout/variants/cdm_right/gf180_cm_io__asig_in_cdmr.gds.gz"
PAD_CELL = "gf180_cm_io__asig_in_cdmr"
PMOS, PASSIVES = "2fb8efe9", "b8244125"      # l1-passives b8244125: thin floating poly dummies (owner 13 Dec)
SRC = {
    "s2p_tails": (PMOS, "macros/l1_pmos_primitives/layout/pmos_dda_tails6.gds", "pmos_dda_tails6"),
    "s2p_pairs": (PMOS, "macros/l1_pmos_primitives/layout/pmos_dda_pairs6.gds", "pmos_dda_pairs6"),
    "s2p_deg": (PASSIVES, "macros/passives/layout/gds/deg_r6_ab.gds", "deg_r6_ab"),
    "s2p_rtie": (PASSIVES, "macros/passives/layout/gds/rtie_pair.gds", "rtie_pair"),
}
TAPS = {"s2p_tap_DVDD": "DVDD", "s2p_tap_DVSS": "DVSS", "s2p_tap_VSS": "VSS"}
CELLS = tuple(SRC) + ("s2p_pad",) + tuple(TAPS)
W, H = 75.0, 350.0
# rails (Metal3 = Metal4 = Metal5, full width), y ranges and nets
RAILS = [(198, 205, "DVSS"), (206, 229, "DVDD"), (230, 245, "DVSS"), (246, 253, "VSS"), (254, 261, "VDD"),
         (262, 285, "DVDD"), (286, 293, "DVSS"), (294, 301, "DVDD"), (302, 309, "DVSS"), (310, 317, "VDD"),
         (318, 325, "VSS"), (326, 333, "DVSS"), (334, 341, "DVDD"), (342, 348.39, "DVSS")]
TAP = 1.20         # tap cell: Metal2 / Metal3 square with 2 x 2 Via2


def copy_cell(name):
    commit, path, orig = SRC[name]
    data = subprocess.run(["git", "-C", ROOT, "show", f"{commit}:{path}"], capture_output=True, check=True).stdout
    os.makedirs(P.CACHE, exist_ok=True)
    tmp = P.path(name) + ".src"
    with open(tmp, "wb") as f:
        f.write(data)
    ly = db.Layout()
    ly.read(tmp)
    os.remove(tmp)
    top = ly.top_cell()
    top.name = name
    ly.write(P.path(name))
    ports = sorted({sh.text.string for li in ly.layer_indexes() for sh in top.shapes(li).each() if sh.is_text()})
    with open(P.path(name, "net"), "w") as f:
        f.write(f"* {name}: {orig} at {commit} ({path}), renamed\n.subckt {name} {' '.join(ports)}\n.ends\n")


def pad_cell():
    """the pad, wrapped: labels of its internal pins at the wrapper's top level, token outline at the origin"""
    ly = db.Layout()
    ly.read(os.path.join(ROOT, PAD_GDS))
    pad = ly.cell(PAD_CELL)
    w = ly.create_cell("s2p_pad")
    w.insert(db.CellInstArray(pad.cell_index(), db.Trans()))
    lab = ly.layer(36, 10)
    pins = []
    for sh in pad.shapes(lab).each():
        if sh.is_text() and sh.text.string == "ana":
            w.shapes(lab).insert(sh.text)
            pins.append(sh.text.string)
    gate_ties(ly, w)
    pins += ["ng", "pg"]
    w.shapes(ly.layer(0, 0)).insert(db.Box(0, 0, 10, 10))
    # keep only the wrapper's tree
    for c in [c for c in ly.top_cells() if c.name != "s2p_pad"]:
        c.prune_cell()
    os.makedirs(P.CACHE, exist_ok=True)
    ly.write(P.path("s2p_pad"))
    with open(P.path("s2p_pad", "net"), "w") as f:
        f.write(f"* s2p_pad: {PAD_CELL} ({PAD_GDS}) wrapped\n.subckt s2p_pad {' '.join(pins)}\n.ends\n")


NG_COMBS = ((4.9, 8.1), (66.9, 70.1))     # the NMOS gate stub groups ng0..3 / ng4..7 (tops at y 209.5)
NG_BAR = (4.875, 211.6, 70.135, 212.8)     # Metal1
PG_BAR = (11.54, 209.2, 65.49, 210.6)      # Metal1 over the PMOS stubs' Metal1 straps (to y 209.405), to rtie's pg


def gate_ties(ly, cell):
    """the clamp gate ties of l2-input-pad's s2d_pad_in / pad75 (build_pad_in.py): Metal2 combs over the two NMOS
    stub groups with Via1 onto one Metal1 bar (ng), one Metal1 bar over the eight PMOS stub straps (pg); the pg bar
    reaches rtie_pair's pg pin (RTIE_AT + 4.30). Labels ng / pg on the bars (router pins)."""
    u = lambda v: int(round(v * 1000))  # noqa: E731
    m1, m2, v1 = ly.layer(34, 0), ly.layer(36, 0), ly.layer(35, 0)
    for x1, x2 in NG_COMBS:
        cell.shapes(m2).insert(db.Box(u(x1), u(209.4), u(x2), u(NG_BAR[3])))
        x = x1 + 0.20
        while x + 0.26 <= x2 - 0.20 + 1e-9:
            for y in (211.72, 212.30):
                cell.shapes(v1).insert(db.Box(u(x), u(y), u(x + 0.26), u(y + 0.26)))
            x += 0.52
    cell.shapes(m1).insert(db.Box(*[u(v) for v in NG_BAR]))
    cell.shapes(m1).insert(db.Box(*[u(v) for v in PG_BAR]))
    cell.shapes(ly.layer(34, 10)).insert(db.Text("ng", db.Trans(u(36.0), u(212.2))))
    cell.shapes(ly.layer(34, 10)).insert(db.Text("pg", db.Trans(u(36.0), u(209.9))))


def tap_cell(name, net):
    ly = db.Layout()
    ly.dbu = 0.001
    c = ly.create_cell(name)
    u = lambda v: int(round(v * 1000))  # noqa: E731
    b = db.Box(0, 0, u(TAP), u(TAP))
    for L in ((36, 0), (42, 0), (0, 0)):
        c.shapes(ly.layer(*L)).insert(b)
    for x in (0.20, 0.74):                                   # Via2 0.26 at 0.28 space (V2.2a 0.26), 0.20 enclosure
        for y in (0.20, 0.74):
            c.shapes(ly.layer(38, 0)).insert(db.Box(u(x), u(y), u(x + 0.26), u(y + 0.26)))
    c.shapes(ly.layer(36, 10)).insert(db.Text(net, db.Trans(u(TAP / 2), u(TAP / 2))))
    ly.write(P.path(name))
    with open(P.path(name, "net"), "w") as f:
        f.write(f"* {name}: Via2 tap to the {net} rail\n.subckt {name} {net}\n.ends\n")


def generate():
    rep = {}
    for name in SRC:
        copy_cell(name)
        rep[name] = f"{SRC[name][0]} {SRC[name][1]}"
    pad_cell()
    rep["s2p_pad"] = PAD_GDS
    for name, net in TAPS.items():
        tap_cell(name, net)
        rep[name] = "scripts/l2_slot/stretto_pad.py"
    sz = sizes()
    pf = os.path.join(P.CACHE, "provenance.json")
    prov = json.load(open(pf)) if os.path.exists(pf) else {}
    for name in CELLS:
        prov[name] = dict(commit=SRC[name][0] if name in SRC else "-", source=rep[name], size=sz[name],
                          gds="generated / derived by scripts/l2_slot/stretto_pad.py", netlist="-")
    with open(pf, "w") as f:
        json.dump(prov, f, indent=1)
    return {n: dict(size=sz[n], source=rep[n]) for n in CELLS}


def sizes():
    out = {}
    for c in CELLS:
        ly = db.Layout()
        ly.read(P.path(c))
        t = ly.top_cell()
        pr = db.Region(t.shapes(ly.layer(0, 0))).bbox()
        b = (t.bbox() if pr.empty() else pr).to_dtype(ly.dbu)
        out[c] = (round(b.width(), 3), round(b.height(), 3))
    return out


# ---- placement (pad-local um) ---------------------------------------------------------------------------------------
# Column, bottom to top: deg_r6_ab, tails6, pairs6. deg_r6_ab has all twelve pins on its top edge and a fan of Metal2
# bars under them, so no vertical track crosses it: it sits at the bottom, its pins facing the tails; every sa / sb net
# then runs up through the tails' free Metal2 columns to the pairs. The tails' n-well (DVDD) keeps 1.85 um from the pad's
# n-wells at x 41.93 (y 266.6 .. 309.7), their Dualgate 0.33 um from the pad's edge guard ring (COMP x 0 .. 0.47, DV.3); the pairs' tubs
# keep 1.7 um above the pad's n-well top (y 309.73), their Metal2 0.55 um above the pad's Metal2 (y 311.73).
AT = {"DG": (2.50, 213.00), "TA": (0.80, 262.25), "PA": (2.50, 310.60)}
RTIE_AT = (61.0, 214.0)
# taps at least 0.5 um from the pad's own Via2 and 0.35 um from its Metal2 (the first positions sat 0.11 um from
# the pad's Via2 under its rails: V2.2a)
TAP_AT = {"DVDD": [(44.0, 263.6), (59.5, 225.0)], "DVSS": [(44.0, 240.0), (59.5, 231.0)], "VSS": [(59.5, 247.0)]}


def rail_net(y0, y1):
    for a, b, n in RAILS:
        if a + 0.5 <= y0 and y1 <= b - 0.5:
            return n
    return None


def place():
    S = sizes()
    pl = [("PW", "s2p_pad", 0.0, 0.0), ("DG", "s2p_deg", *AT["DG"]), ("TA", "s2p_tails", *AT["TA"]),
          ("PA", "s2p_pairs", *AT["PA"]), ("RT", "s2p_rtie", RTIE_AT[0], RTIE_AT[1])]
    assert AT["DG"][1] + S["s2p_deg"][1] <= AT["TA"][1] and AT["TA"][1] + S["s2p_tails"][1] <= AT["PA"][1]
    assert AT["PA"][1] + S["s2p_pairs"][1] <= 345.0
    for net, pts in TAP_AT.items():
        for k, (x, y) in enumerate(pts):
            assert rail_net(y, y + TAP) == net, (net, y)
            pl.append((f"T_{net}{k}", f"s2p_tap_{net}", x, y))
    return pl, (W, H)


# core-edge pins (Metal2, top edge): vbp straight up from the tails' vbp bus on the left, then the nets in the order
# of the pairs' columns (u2 / u3 F, u0 / u1 A, u4 / u5 M). The pin list is the interface to the strip (stretto_s2d.PAD_X,
# strip y = 75.005 - pad x), first routed in 733e1d4e from wider windows; each window now holds just that track.
PINS = {"vbp": 2.45, "outn": 6.65, "outp": 13.65, "y": 15.75, "x": 21.35, "vref": 26.95, "yc": 34.65, "xc": 37.45,
        "vcm": 41.65}
CORE = {n: (round(x - 0.30, 2), round(x + 0.30, 2)) for n, x in PINS.items()}


NOTCH = {(34, 0): 0.115, (36, 0): 0.135}     # half of just under M1.2a 0.23 / M2.2a 0.28


def close_notches(ly, top):
    """a router wire ending on an off-grid pin stub of a unit cell can leave a notch narrower than the space rule
    (seen: 0.19 x 0.01 um on Metal2 at the tails' pin stubs). The router closes such gaps between its own shapes only;
    here every gap below the rule in the merged Metal1 / Metal2 is filled where the fill touches one shape only (a
    notch inside one polygon, never a bridge between two), and only small fills (<= 1 um) are kept"""
    n = {}
    for (lay, dt), d in NOTCH.items():
        li = ly.layer(lay, dt)
        allm = db.Region(top.begin_shapes_rec(li)).merged()
        dd = int(round(d * 1000))
        fill = (allm.sized(dd).sized(-dd) - allm).merged()
        keep = db.Region()
        for f in fill.each():
            fr = db.Region(f)
            b = f.bbox()
            if b.width() <= 1000 and b.height() <= 1000 and allm.interacting(fr).count() == 1:
                keep.insert(f)
        top.shapes(li).insert(keep)
        n[f"{lay}/{dt}"] = keep.count()
    return n


def labels(gds, top_name):
    """post step: close notches (close_notches), then the pad cell's ports at its top level: DVDD / DVSS / VDD / VSS
    / pad, as the pad's own labels (81/10), PAD renamed pad"""
    ly = db.Layout()
    ly.read(gds)
    top = ly.cell(top_name)
    filled = close_notches(ly, top)
    pad = ly.cell(PAD_CELL)
    li = ly.layer(81, 10)
    n = 0
    for sh in pad.shapes(li).each():
        if sh.is_text() and sh.text.string in ("DVDD", "DVSS", "VDD", "VSS", "PAD"):
            t = db.Text(sh.text)
            if t.string == "PAD":
                t.string = "pad"
            top.shapes(li).insert(t)
            n += 1
    ly.write(gds)
    return {"labels": n, "notches": filled}


def assemble(gds, name="s2p_place"):
    ly = db.Layout()
    ly.dbu = 0.001
    top = ly.create_cell(name)
    pl, (Ww, Hh) = place()
    for inst, cell, x, y in pl:
        src = db.Layout()
        src.read(P.path(cell))
        c = ly.create_cell(cell) if not ly.has_cell(cell) else ly.cell(cell)
        c.copy_tree(src.top_cell())
        pr = db.Region(c.shapes(ly.layer(0, 0))).bbox()
        top.insert(db.CellInstArray(c.cell_index(), db.Trans(int(round(x * 1000)) - pr.left,
                                                             int(round(y * 1000)) - pr.bottom)))
    top.shapes(ly.layer(0, 0)).insert(db.Box(0, 0, int(Ww * 1000), int(Hh * 1000)))
    ly.write(gds)
    return Ww, Hh


if __name__ == "__main__":
    for k, v in generate().items():
        print(f"{k:14s} {v['size'][0]:7.2f} x {v['size'][1]:6.2f}  {v['source']}")
    if len(sys.argv) > 1:
        print(place())
        print("assembled", assemble(sys.argv[1]))
