#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""s2d_dda: the six DDA units of the input pad as one block in the pad's free left column (owner, 13 Dec: "all six
DDA units in the input pad's free left column"; session l2-input-pad). Routed sub-block, placed by build_pad75.py.

Cells (read at pinned commits into .cache/l1_rework, not merged):
  P  pmos_dda_pairs6_narrow 37.00 x 27.68 (l1-pmos-arrays 52fd4122): all input transistors, 2 x 2 quads
  T  pmos_dda_tails6_narrow 36.72 x 45.08 (same commit): the tail sources, under the pairs
  R  deg_r6_slim 36.00 x 43.65 (l1-passives b8244125): the six degeneration resistors, a / b pins on top
Unit assignment: u0 = A1, u1 = A2 (the inner quad), u2 = M1, u3 = M2 (west quad), u4 = F1, u5 = F2 (east quad).
Box = pad x 1.0 .. 52.0, y 213.2 .. 348.4 (local origin at pad (1.0, 213.2)); devices inside D0' (pad x 2.5 .. 39.75).
The pad's own Metal1 / Metal2 in the box are fixed obstacles (cell s2d_padobs); its Metal2 plate at x 39.33 .. 52,
y 273.5 .. 304.4 is the node ana (the pad's resistor-and-diode block output) and the ana terminal here.
Pins at the box top (core edge, Metal2): the nets go on to y = 350 in build_pad75.py. vss: a tap pin (Via2 / Metal3
pad) on a DVSS rail band in the east lane; vdd: Via1 / Via2 stacks from the tails' bottom vdd bar to the DVDD rail
band above it (no routing). Routing: l2-slot's glue-mode router (as build_strip.py), Metal1 / Metal2.

usage: build_dda.py [out.gds] [--place-only]
"""
import os
import sys

import klayout.db as kdb

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_slot as S  # noqa: E402
import l2lib as L  # noqa: E402
from gf180prim.geom import Box  # noqa: E402

RW = os.path.join(S.CACHE, "l1_rework")
PINNED = {"52fd4122": [f"macros/l1_pmos_primitives/{d}/{c}.{e}" for c in ("pmos_dda_pairs6_narrow", "pmos_dda_tails6_narrow")
                        for d, e in (("layout", "gds"), ("layout", "json"), ("netlist/schematic", "spice"))],
          "b8244125": [f"macros/passives/{d}/{c}.{e}" for c in ("deg_r6_slim", "rtie_pair")
                       for d, e in (("layout/gds", "gds"), ("layout/gds", "json"), ("netlist/source", "spice"))]}


def fetch_l1():
    """The reworked l1 cells at their pinned commits (owner's release, 13 Dec), read with git show, not merged."""
    import subprocess
    os.makedirs(RW, exist_ok=True)
    for rev, files in PINNED.items():
        for f in files:
            dst = os.path.join(RW, os.path.basename(f))
            if not os.path.exists(dst):
                data = subprocess.run(["git", "show", f"{rev}:{f}"], cwd=S.ROOT, capture_output=True, check=True).stdout
                open(dst, "wb").write(data)
OX, OY = 1.0, 213.2                      # local origin in pad coordinates
BOX = (51.0, 135.2)                      # pad x 1.0 .. 52.0, y 213.2 .. 348.4
PAD_GDS = os.path.join(S.ROOT, "macros/gf180_cm_io/layout/variants/cdm_right/gf180_cm_io__asig_in_cdmr.gds.gz")
UNITS = {"u0": ("ana", "vref", "x", "y"), "u1": ("ana", "vref", "x", "y"),          # A1, A2: (gp, gn, x, y)
         "u2": ("outp", "vcm", "xc", "yc"), "u3": ("outn", "vcm", "xc", "yc"),      # M1, M2
         "u4": ("vcm", "outp", "x", "y"), "u5": ("outn", "vcm", "x", "y")}          # F1, F2
CORE = {"xc": 10.0, "yc": 15.0, "outn": 20.0, "outp": 25.0, "vref": 30.0, "vbp": 35.0, "vcm": 39.8,
        "x": 45.0, "y": 50.0}            # core-edge pin x (pad coordinates)
X_DEV = 2.5 - OX                         # devices from pad x 2.5 (D0' west edge)
Y_R, Y_T, Y_P = 0.65, 261.0 - OY, 312.3 - OY      # lower edges of R, T, P (local)
DVSS_TAP = (40.6 - OX, 237.0 - OY)       # vss tap pin centre, DVSS band 230 .. 245
DVDD_BAND = (262.0, 285.0)               # the tails' bottom vdd bar sits in it (pad y 262.69)


def obstacle_cell(path):
    """The pad's own Metal1 / Via1 / Metal2 inside the box, east cluster only (the moved resistor-and-diode block);
    label ana on its Metal2 plate. Outline = the cluster's box."""
    src = kdb.Layout()
    src.read(PAD_GDS)
    st = src.top_cell()
    d = src.dbu
    clip = kdb.Region(kdb.DBox(39.0, 212.5, 52.0, 348.4).to_itype(d))
    b = L.Builder("s2d_padobs")
    ly = b.layout
    bb = kdb.Box()
    for ld in ((34, 0), (35, 0), (36, 0)):
        r = (kdb.Region(st.begin_shapes_rec(src.layer(*ld))) & clip).merged()
        r.transform(kdb.Trans(-int(round(OX / d)), -int(round(OY / d))))
        if not r.is_empty():
            b.cell.shapes(ly.layer(*ld)).insert(r)
            bb += r.bbox()
    L.label(b, "m2", 40.5 - OX, 293.35 - OY, "ana")
    b.cell.shapes(ly.layer(0, 0)).insert(bb)
    b.write(path)
    return path


def tpin_cell(path, net):
    """A Metal2 pin at the box top: 0.38 wide, 1.2 long, label at its top end."""
    b = L.Builder(f"ddapin_{net}")
    L.m_box(b, "m2", 0, 0, S.PIN_W, S.PIN_L)
    L.label(b, "m2", S.PIN_W / 2, S.PIN_L - 0.2, net)
    b.cell.shapes(b.layout.layer(0, 0)).insert(kdb.DBox(0, 0, S.PIN_W, S.PIN_L))
    b.write(path)
    return path


def tap_cell(path, net):
    """A supply tap pin: 1.2 x 1.2 Metal1 / Metal2 / Metal3 with Via1 / Via2; the Metal3 lands on the pad's rail."""
    b = L.Builder(f"ddatap_{net}")
    bx = Box(0, 0, 1.2, 1.2)
    L.via(b, bx, "m1", "m2")
    L.via(b, bx, "m2", "m3")
    L.label(b, "m2", 0.6, 0.6, net)
    b.cell.shapes(b.layout.layer(0, 0)).insert(kdb.DBox(0, 0, 1.2, 1.2))
    b.write(path)
    return path


def vdd_stacks(ly, top, t_x, t_y, t_json_vdd_y=1.69, gap=0.3):
    """Via1 / Via2 / Metal3 stacks on the tails' bottom vdd bar (Metal1) under the DVDD band, wherever Metal2 of other
    nets keeps `gap`: the bar goes straight to the pad's DVDD rail (Metal3) above it."""
    d = ly.dbu
    yb = t_y + t_json_vdd_y
    assert DVDD_BAND[0] + 0.6 <= yb + OY <= DVDD_BAND[1] - 0.6, yb + OY
    m1 = kdb.Region(top.begin_shapes_rec(ly.layer(34, 0))).merged()
    m2 = kdb.Region(top.begin_shapes_rec(ly.layer(36, 0))).merged()
    bar = [p for p in m1.each() if p.inside(kdb.Point(int(round((t_x + 18.36) / d)), int(round(yb / d))))]
    assert bar, "no vdd bar"
    bb = bar[0].bbox()                   # the n-well ring: its bottom bar is centred on the vdd pin
    y1 = bb.bottom * d
    y2 = 2 * yb - y1
    n = 0
    x = bb.left * d + 0.3
    b = L.Builder("tmp")
    while x + 0.8 <= bb.right * d - 0.3:
        s = kdb.Region(kdb.DBox(x - 0.1, y1, x + 0.9, y2).to_itype(d))
        if (s.sized(int(gap / d)) & m2).is_empty():
            L.via(b, Box(x, y1, x + 0.8, y2), "m1", "m2")
            L.via(b, Box(x, y1, x + 0.8, y2), "m2", "m3")
            n += 1
            x += 2.0
        else:
            x += 0.2
    for li in b.layout.layer_indexes():
        info = b.layout.get_info(li)
        top.shapes(ly.layer(info.layer, info.datatype)).insert(b.cell.shapes(li))
    return n


def finish(raw, out, r):
    ly = kdb.Layout()
    ly.read(raw)
    top = ly.cell("s2d_dda")
    for c in ly.each_cell():
        if c.cell_index() == top.cell_index() or c.name.startswith(("ddapin_", "ddatap_")):
            continue
        for li in ly.layer_indexes():
            sh = c.shapes(li)
            for s in list(sh.each(kdb.Shapes.STexts)):
                sh.erase(s)
    # the pad's own metal is not part of this block: drop the obstacle cell before flattening
    for inst in list(top.each_inst()):
        if inst.cell.name == "s2d_padobs":
            inst.delete()
    ly.prune_cell(ly.cell("s2d_padobs").cell_index(), -1)
    top.flatten(-1, True)
    nst = vdd_stacks(ly, top, X_DEV, Y_T)
    # ISOSUB over the resistors (as build_pad75 did for deg_r4_ab): their body tap goes to DVSS, not to the pad's
    # VSS substrate
    top.shapes(ly.layer(23, 5)).insert(kdb.DBox(X_DEV, Y_R, X_DEV + 36.0, Y_R + 43.65))
    fills = S.fill_notches(ly, top)
    lb = ly.layer(0, 0)
    top.shapes(lb).clear()
    top.shapes(lb).insert(kdb.DBox(0, 0, *BOX))
    ly.write(out)
    print(f"wrote {out}; failed {r['failed']}; vdd stacks {nst}; notch fills {fills}")


def main():
    args = sys.argv[1:]
    place_only = "--place-only" in args
    args = [a for a in args if not a.startswith("--")]
    return build(args[0] if args else os.path.join(S.CACHE, "s2d_dda.gds"), place_only)


def build(out, place_only=False):
    fetch_l1()
    C = S.CACHE
    gds = dict(S.GDS)
    gds["pairs"] = os.path.join(RW, "pmos_dda_pairs6_narrow.gds")
    gds["tails"] = os.path.join(RW, "pmos_dda_tails6_narrow.gds")
    gds["res6"] = os.path.join(RW, "deg_r6_slim.gds")
    gds["s2d_padobs"] = obstacle_cell(os.path.join(C, "s2d_padobs.gds"))
    pn = {}
    for u, (gp, gn, x, y) in UNITS.items():
        pn.update({f"{u}_gp": gp, f"{u}_gn": gn, f"{u}_x": x, f"{u}_y": y,
                   f"{u}_sa": f"{u}_sa", f"{u}_sb": f"{u}_sb"})
    tn = {f"{u}_{s}": f"{u}_{s}" for u in UNITS for s in ("sa", "sb")}
    tn.update(vbp="vbp", vdd="_vdd")
    rn = {f"{a}{u[1]}": f"{u}_s{a}" for u in UNITS for a in ("a", "b")}
    rn.update(vss="vss")
    place = [("R", "res6", X_DEV, Y_R, None, rn), ("T", "tails", X_DEV, Y_T, None, tn),
             ("P", "pairs", X_DEV, Y_P, None, pn), ("OBS", "s2d_padobs", None, None, None, {"ana": "ana"})]
    for net, xc in CORE.items():
        gds[f"ddapin_{net}"] = tpin_cell(os.path.join(C, f"ddapin_{net}.gds"), net)
        place.append((f"PT_{net}", f"ddapin_{net}", xc - OX - S.PIN_W / 2, BOX[1] - S.PIN_L, None, {net: net}))
    gds["ddatap_vss"] = tap_cell(os.path.join(C, "ddatap_vss.gds"), "vss")
    place.append(("TAP_vss", "ddatap_vss", DVSS_TAP[0] - 0.6, DVSS_TAP[1] - 0.6, None, {"vss": "vss"}))
    B = S.load_router()
    B.I.clear()
    for inst, cell, x, y, orient, nets in place:
        if inst == "OBS":
            ly = kdb.Layout()
            ly.read(gds[cell])
            bb = kdb.Region(ly.top_cell().begin_shapes_rec(ly.layer(0, 0))).bbox().to_dtype(ly.dbu)
            x, y = bb.left, bb.bottom
        B.place(inst, cell, x, y, nets, orient)
    B.BOX_W, B.BOX_H, B.CELL = BOX[0], BOX[1], "s2d_dda"
    B.PORTS, B.GROUND, B.SHIELD, B.GLUE = {}, "vss", None, True
    B.GLUE_COST = {0: (3.0, 3.0), 1: (1.0, 1.6), 2: (50.0, 50.0)}
    B.KEEPOUT = [(2, 0.0, 0.0, BOX[0], BOX[1]),                         # no Metal3: the pad's rails
                 (1, 0.0, 0.0, 1.76 - OX, 245.0 - OY),                  # the pad ring's Metal2 strips (west)
                 (1, 0.0, 254.0 - OY, 1.95 - OX, 317.0 - OY)]
    B.PORT_EDGE = "top"
    B.M2_PIN_JOG = True
    B.prim_gds = lambda c: gds[c]
    raw = os.path.join(C, "s2d_dda_routed.gds")
    first, r = [], None
    for attempt in range(8):
        r = B.build(raw, os.path.join(C, "s2d_dda_route.json"), first)
        print(f"attempt {attempt}: failed {r['failed']}", flush=True)
        bad = [f.split(":")[0] for f in r["failed"]]
        if not bad or place_only:
            break
        first = list(dict.fromkeys(bad + first))
    finish(raw, out, r)
    return 1 if r["failed"] else 0


if __name__ == "__main__":
    sys.exit(main())
