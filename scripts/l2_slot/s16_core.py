#!/usr/bin/env python3
"""s16_core: the slot circuits under the `papst_text` art (session l2-slot).

RETIRED as a cell (task R, 8 Dec 2026; macros/s16_core/RETIRED.md): phase 3's per-sheet blocks replaced it. This
module stays in use as the router library (glue mode: build, place, KEEPOUT, FIXED_M3) of p3block / p3slotroute.

Contents (coordinator's split, docs/migration/coordinator/STATUS.md 2026-12-01 18:08): the Oguey-Aebischer core
(`oa_core_pd`) with the OA legs of the distribution (`bias_dist_pd`: PO / POC, the output switches PS0..2, the select
switches TSN / TSP / SPU, SPG), the replica bias cores (`pad_ref_rb`: `bias_tree_rb`, `vcm_rb` without RVCM,
`vref_s2d_rb`) and the OA start-up. The bandgap core, its distribution legs, RVCM and the bypass capacitors sit
outside the box (block `s16_bg`).

The cell's frame is the art box: origin = slot_16 (232.0, 187.7), size 455.25 x 37.35 um. Metal1 to Metal3 only
below the shield; Metal4 = the shield over the whole box, tied to `vss` (vss_5v0); no Via4 (the art's Metal5 stays
floating). Ports: Metal3 stubs on the bottom edge (labels 42/10), `vss` labelled on the shield (46/10).

    python3 scripts/l2_slot/prims.py fetch        # primitives at their pinned commits
    python3 scripts/l2_slot/extra_prims.py        # the four extra cells
    python3 scripts/l2_slot/s16_core.py           # layout/klayout/s16_core.gds, netlist, routing report
"""
import json
import os
import sys
import time

import klayout.db as db

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import prims  # noqa: E402
import router as R  # noqa: E402
from router import um, DBU  # noqa: E402

ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
MAC = os.path.join(ROOT, "macros", "s16_core")
BOX_W, BOX_H = 455.25, 37.35
CELL = "s16_core"


def prim_gds(cell):
    if cell.startswith("l2s_"):
        return os.path.join(MAC, "layout", "klayout", "prims", cell + ".gds")
    return prims.path(cell)


# ---- placement: name -> (cell, x, y, {pin net -> block net}) ------------------------------------------------------
I = {}


def place(name, cell, x, y, nets=None, orient=None):
    I[name] = dict(cell=cell, x=x, y=y, nets=nets or {}, orient=orient)


# replica bias (west end, toward the pads)
place("R1", "nmirror_rb_slot", 1.0, 0.6, {"ni": "ni", "vbp": "vbp", "vref": "vref_rb"})
place("R2", "nmirror_bd_slot", 83.0, 0.6, {"bd": "bd", "vcm": "vcm_rb"})
place("R5", "pmos_rb_tails", 1.0, 14.2, {"bt": "bt", "vbnc": "vbnc", "vbp": "vbp", "vdd": "vdd"})
place("R6", "pmos_rb_tubs", 27.0, 22.4, {"BA_d": "bd", "BA_g": "ivcm", "BA_s": "bt", "BB_d": "vcm_rb", "BB_s": "bt"})
place("R3", "nfold_rb_slot", 43.5, 19.4, {"vbnc": "vbnc", "vdd": "vdd", "vref": "vref_rb"})
place("R7", "capb_cb", 83.0, 19.0, {"vcm": "vcm_rb"})
place("R4", "nsw_rb_slot", 104.0, 22.0, {"en": "en5", "en_b": "en5_b", "iref": "iout0", "ni": "ni", "vcm": "vcm_rb",
                                         "vref": "vref_rb"})
place("R8", "l2s_tgp", 118.0, 24.0, {"en_b": "en5_b", "ni": "ni", "iref": "iout0", "vdd": "vdd"})
# Oguey-Aebischer core and its legs
place("A", "pmos_oa_mirror", 157.72, 0.4, {"vpg": "vpg_oa", "c2": "c2", "c8": "c8", "co0": "co0", "co1": "co1",
                                          "co2": "co2", "vdd": "vdd"})
place("M", "l2s_su_oa", 160.0, 30.4, {"en_b": "oa5_b", "ms1": "ms1", "ks": "ks_oa", "vdd": "vdd"})
place("B", "oa_triode_slot", 290.0, 0.6, {"vbr": "vbr", "vres": "vres"})
place("G", "l2s_tsn", 406.0, 0.6, {"vpc_bg": "vpc_bg", "vpcl": "vpcl", "selbg": "selbg"})
place("C", "oa_npair_slot", 290.0, 10.4, {"d10": "d10", "vnc": "vnc", "vres": "vres"})
place("D", "oa_nsmall_slot", 386.0, 10.4, {"d10": "d10", "en_b": "oa5_b", "ks": "ks_oa", "vbr": "vbr", "vpc": "vpc_oa"})
place("E", "pmos_oa_cascodes", 290.0, 27.2, {"c2": "c2", "c8": "c8", "co0": "co0", "co1": "co1", "co2": "co2",
                                             "d0": "d0", "d1": "d1", "d2": "d2", "vbr": "vbr", "vnc": "vnc",
                                             "vpc": "vpc_oa", "vpg": "vpg_oa", "vdd": "vdd"})
place("F", "pmos_slot_switches", 334.04, 27.5, {"d0": "d0", "d1": "d1", "d2": "d2", "en": "oa5", "en0_b": "en5_b",
                                               "en1_b": "en5_b", "en2_b": "en5_b", "en_bg": "bg5",
                                               "iout0": "iout0", "iout1": "iout1", "iout2": "iout2",
                                               "selbg": "selbg", "selbg_b": "selbg_b", "vpc_bg": "vpc_bg",
                                               "vpcl": "vpcl", "vpg": "vpg_oa", "vpg_bg": "vpg_bg", "vdd": "vdd"})

# ports on the bottom edge: net -> x window (um, box frame) where the router may end it
PORTS = {
    "vref_rb": (2, 60), "ivcm": (2, 60), "vcm_rb": (60, 150), "en5": (100, 160), "en5_b": (100, 160),
    "iout1": (300, 400), "iout2": (300, 400), "d0": (300, 420), "d1": (300, 420), "d2": (300, 420),
    "vpcl": (380, 454), "vpc_bg": (380, 454), "vpg_bg": (380, 454), "selbg": (380, 454), "selbg_b": (380, 454),
    "oa5": (380, 454), "oa5_b": (380, 454), "bg5": (380, 454), "vdd": (420, 454),
}
GROUND = "vss"
PORT_EDGE = "bottom"     # edge of the block where the ports end (Metal3 stubs): "bottom" or "top"
SHIELD = ((0.0, 18.375), (18.975, BOX_H))      # Metal4 shield strips (y), gap 0.6 um at the centre line
# glue-cell mode (the control blocks; off for s16_core / s16_bg, whose results it does not change): a placement's
# (x, y) is the lower left corner of the cell's outline after `orient` (R0, MX, MY, R180); the outline is the PR
# boundary (layer 0/0) if the cell has one (standard cells abut on it), else the bounding box; pins are the top cell's labels only; the cells' Metal2 / Metal3 / vias are obstacles checked exactly at every
# pin access; pins on Metal1, Metal2 and Metal3; PORTS values may be (edge, lo, hi) with edge bottom / top / left /
# right. Nets whose name starts with "_" are not routed (e.g. supply pins joined by abutted rails).
GLUE = False
GLUE_COST = {0: (3.0, 3.0), 1: (1.0, 1.8), 2: (1.8, 1.0)}    # (horizontal, vertical) per layer: M2 x, M3 y preferred
# (rotation in 90 degree steps, mirror at the x axis first): MX = M0 (y -> -y), MY = M90 (x -> -x). Until 2026-12-03
# this table held fixpoint codes passed as the rotation argument, so "MX" gave R0 and "MY" gave R180 (blocks built
# before then are labelled with the orientation they got).
ORIENT = {"R0": (0, False), "R90": (1, False), "R180": (2, False), "R270": (3, False), "MX": (0, True),
          "MY": (2, True)}
KEEPOUT = []      # (layer 0..2, x1, y1, x2, y2) in the box frame: grid nodes blocked for every net (room kept free)
FIXED_M3 = []     # glue mode: (x1, y1, x2, y2) in the box frame, foreign Metal3 (e.g. the harness wrapper's strips over
#                   the slot): an obstacle like a cell's Metal3 (grid nodes and every pin access keep the Metal3 space)
WIDTH_FIX = False    # per-net Euclidean width patch (PDK deck M1.1 / M2.1 / M3.1); phase 3 blocks set it
MIN_W = {0: 0.23, 1: 0.28, 2: 0.28}
M2_PIN_JOG = False   # glue mode: also offer a Metal2 pin an access on Metal2 (no Via2 / Metal3); phase 3 blocks set it
PORT_LAYER = 2       # router layer (0..2) on which the ports end at the block edge; 2 (Metal3) for every block until the
#                      oa_core_pd stretto (owner 12 Dec: "try not to get above metal2"), which sets 1
ACCESS_M3 = True     # glue mode: offer Metal1 / Metal2 pins a Via2 + Metal3 jog access too; the oa_core_pd stretto turns it
#                      off (Metal1 / Metal2 accesses only)


def span(lo, hi, org, n):
    """grid indices whose coordinate may lie in [lo, hi] (a superset; callers test the exact condition)"""
    a = max(0, int((lo - org) / R.P) - 1)
    return range(a, min(n, int((hi - org) / R.P) + 2))


def outline(cell):
    """the cell's PR boundary (0/0): its own top-level shapes first (a wrapper around a cell with a boundary of its
    own, e.g. stretto_pad's pad, gives its token outline), else the whole hierarchy's, else the bounding box"""
    pr = db.Region(cell.shapes(cell.layout().layer(0, 0))).bbox()
    if pr.empty():
        pr = db.Region(cell.begin_shapes_rec(cell.layout().layer(0, 0))).bbox()
    return cell.bbox() if pr.empty() else pr


def build(out_gds, report, first=()):
    t0 = time.time()
    ly = db.Layout()
    ly.dbu = DBU
    top = ly.create_cell(CELL)
    L = {k: ly.layer(*v) for k, v in R.GDS.items()}
    lab = {"M1": ly.layer(34, 10), "M2": ly.layer(36, 10), "M3": ly.layer(42, 10), "M4": ly.layer(46, 10)}
    cells = {}
    for name, ins in I.items():
        c = ins["cell"]
        if c not in cells:
            src = db.Layout()
            src.read(prim_gds(c))
            nc = ly.create_cell(c)
            nc.copy_tree(src.top_cell())
            cells[c] = nc
        tr = db.Trans(um(ins["x"]), um(ins["y"]))
        if GLUE:
            tro = db.Trans(*ORIENT[ins.get("orient") or "R0"], 0, 0)
            bb = outline(cells[c]).transformed(tro)
            tr = db.Trans(db.Vector(um(ins["x"]) - bb.left, um(ins["y"]) - bb.bottom)) * tro
        top.insert(db.CellInstArray(cells[c].cell_index(), tr))
        ins["trans"] = tr

    # outlines must stay inside the box and not overlap
    boxes = {}
    for name, ins in I.items():
        bnd = db.Region(cells[ins["cell"]].begin_shapes_rec(ly.layer(0, 0))).bbox().transformed(ins["trans"])
        if GLUE:
            bnd = outline(cells[ins["cell"]]).transformed(ins["trans"])
        boxes[name] = bnd
        assert bnd.left >= 0 and bnd.bottom >= 0 and bnd.right <= um(BOX_W) and bnd.top <= um(BOX_H), (name, bnd)
    for a in boxes:
        for b in boxes:
            if a < b:
                ov = boxes[a] & boxes[b]
                assert ov.empty() or ov.area() == 0, (a, b, ov)

    # ---- grid and fixed obstacles -----------------------------------------------------------------------------
    nx = int((BOX_W - 0.35) / R.P) + 1
    ny = int((BOX_H - 0.35) / R.P) + 1
    g = R.Grid(0.35, 0.35, nx, ny)
    fixed = {k: db.Region(top.begin_shapes_rec(L[n])).merged() for k, n in ((0, "M1"), (1, "M2"))}
    fixed_v1 = db.Region(top.begin_shapes_rec(L["V1"]))
    fv1s = fixed_v1.sized(um(0.26))          # grown once (the checks below test small shapes against it)
    g.block_region(0, fixed[0], -1)
    g.block_region(1, fixed[1], -1)
    for k, x1, y1, x2, y2 in KEEPOUT:
        g.block_box(k, x1, y1, x2, y2, -1)

    # ---- pins of every instance in the box frame --------------------------------------------------------------
    nets = {}       # block net -> list of (inst, [pin polygons (db, box frame)], layer)
    pinc = {}
    for name, ins in I.items():
        c = ins["cell"]
        if c not in pinc:
            src = db.Layout()
            src.read(prim_gds(c))
            st = src.top_cell()
            res = []
            for (ll, ld), (dl, dd) in prims.LABEL_LAYERS.items():
                li = src.find_layer(ll, ld)
                if li is None:
                    continue
                draw = db.Region(st.begin_shapes_rec(src.layer(dl, dd))).merged()
                itr = st.begin_shapes_rec(li)
                if GLUE:
                    itr.max_depth = 0
                for it in itr.each():
                    sh = it.shape()
                    if not sh.is_text():
                        continue
                    tx = sh.text.transformed(it.trans())
                    p = db.Point(tx.x, tx.y)
                    hit = [q for q in draw.each() if q.inside(p)]
                    if hit:
                        res.append((tx.string, (dl, dd), hit[0]))
            pinc[c] = res
        for pn, lay, poly in pinc[c]:
            bn = ins["nets"].get(pn, GROUND if pn in ("vss", "sub") else None)
            if bn is None:
                raise SystemExit(f"{name}/{c}: pin {pn} has no block net")
            if bn.startswith("_"):
                continue
            nets.setdefault(bn, {}).setdefault(name if (bn == GROUND and SHIELD) else f"{name}.{pn}", []).append(
                (lay, poly.transformed(ins["trans"])))

    # ---- net ids -------------------------------------------------------------------------------------------------
    names = sorted(nets) + [p for p in PORTS if p not in nets]
    nid = {n: k + 1 for k, n in enumerate(names)}
    rep = {"nets": {}, "vss_stacks": 0, "failed": []}

    vias = []                 # (kind, x, y)
    metal = {0: db.Region(), 1: db.Region(), 2: db.Region()}
    hp = R.PAD / 2
    if GLUE:
        pin3 = db.Region()
        for net, d in nets.items():
            for lst in d.values():
                for lay, poly in lst:
                    if lay == (42, 0):
                        pin3.insert(poly)
        fixed[2] = db.Region(top.begin_shapes_rec(L["M3"]))
        for x1, y1, x2, y2 in FIXED_M3:
            fixed[2].insert(db.Box(um(x1), um(y1), um(x2), um(y2)))
        fixed[2].merge()
        fixed_v2 = db.Region(top.begin_shapes_rec(L["V2"]))
        fv2s = fixed_v2.sized(um(0.26))
        g.block_region(2, fixed[2] - pin3, -1)
        for net, d in nets.items():
            for lst in d.values():
                for lay, poly in lst:
                    if lay == (42, 0):
                        g.commit(2, nid[net], db.Region(poly))

    def sq(x, y, h=hp):
        return db.Box(um(x - h), um(y - h), um(x + h), um(y + h))

    # ---- ring access: points on the centre lines of a ring's bars (Metal1) ----------------------------------
    m2_all = fixed[1]

    def bar_points(poly, minw=0.36):
        pts = []
        for tz in poly.decompose_trapezoids():
            bb = tz.bbox()
            l, b, r, t = bb.left * DBU, bb.bottom * DBU, bb.right * DBU, bb.top * DBU
            w, h = r - l, t - b
            if min(w, h) < minw - 1e-6:
                continue
            if w >= h:
                yc = (b + t) / 2
                for i in range(nx):
                    x = g.x(i)
                    if l + 0.2 <= x <= r - 0.2:
                        pts.append((x, yc))
            else:
                xc = (l + r) / 2
                for j in range(ny):
                    y = g.y(j)
                    if b + 0.2 <= y <= t - 0.2:
                        pts.append((xc, y))
        return pts

    def stack_ok(x, y, net_k):
        pad = db.Region(sq(x, y))
        if not (m2_all.sized(um(0.28)) & pad).is_empty():
            return False
        if not (fv1s & db.Region(sq(x, y, 0.13))).is_empty():
            return False
        if g.clash(1, net_k, pad) or g.clash(2, net_k, pad):
            return False
        return True

    # ---- ground: Via1 / Via2 / Via3 stacks from every vss ring (Metal1) to the shield -------------------------
    if SHIELD:    # with a shield, every ring gets its stacks to Metal4; without, vss is routed like any net
        for name, d in nets.get(GROUND, {}).items():
            pts = []
            for lay, poly in d:
                if lay == (34, 0):
                    pts += [p for p in bar_points(poly) if True]
            ok = [p for p in pts if stack_ok(p[0], p[1], nid[GROUND])
                  and any(a + 0.19 <= p[1] <= b - 0.19 for a, b in SHIELD)]
            picked = []
            # spread: walk the candidates along x, keep those at least 8 um from every kept one, at most 6
            for x, y in sorted(ok):
                if all((x - px) ** 2 + (y - py) ** 2 > 64.0 for px, py in picked):
                    picked.append((x, y))
            if len(picked) > 6:
                step = len(picked) / 6.0
                picked = [picked[int(k * step)] for k in range(6)]
            for x, y in picked:
                if not stack_ok(x, y, nid[GROUND]):
                    continue
                pad = db.Region(sq(x, y))
                g.commit(1, nid[GROUND], pad)
                g.commit(2, nid[GROUND], pad)
                metal[1] += pad
                metal[2] += pad
                vias += [("V1", x, y), ("V2", x, y), ("V3", x, y)]
            rep["vss_stacks"] += len(picked)
            rep.setdefault("vss_per_inst", {})[name] = len(picked)

    # ---- terminals: one access per (instance, net) -----------------------------------------------------------
    def port_specs(net):
        """a net's port windows: PORTS[net] is one window, (lo, hi) or (edge, lo, hi), or a list of windows (a net
        with ports on several edges, e.g. a feed-through)"""
        v = PORTS[net]
        if isinstance(v, list):
            return [(PORT_EDGE, w[0], w[1]) if len(w) == 2 else tuple(w) for w in v]
        return [(PORT_EDGE, v[0], v[1]) if len(v) == 2 else v]

    def port_spec(net):
        return port_specs(net)[0]

    def port_point(net):
        e, a, b = port_spec(net)
        m = (a + b) / 2
        if not GLUE:
            return (m, 0)       # what s16_core / s16_bg were built with (y 0 for either edge), kept for them
        return {"bottom": (m, 0), "top": (m, BOX_H), "left": (0, m), "right": (BOX_W, m)}[e]

    def centroid(net):
        xs, ys = [], []
        for d in nets[net].values():
            for lay, poly in d:
                c = poly.bbox().center()
                xs.append(c.x * DBU)
                ys.append(c.y * DBU)
        if net in PORTS:
            px, py = port_point(net)
            xs.append(px)
            ys.append(py)
        return sum(xs) / len(xs), sum(ys) / len(ys)

    def accesses(net, lay, poly):
        """Candidate accesses (Via2 on the pin's centre line, Metal3 jog to the nearest grid node) for one pin."""
        out = []
        reg = db.Region(poly)
        pts = []
        for tz in poly.decompose_trapezoids():
            bb = tz.bbox()
            l, b, r, t = bb.left * DBU, bb.bottom * DBU, bb.right * DBU, bb.top * DBU
            w, h = r - l, t - b
            if min(w, h) < 0.38 - 1e-6:
                continue
            if w >= h - 1e-6:
                for i in range(nx):
                    x = g.x(i)
                    if l + 0.19 <= x <= r - 0.19:
                        pts.append((x, (b + t) / 2))
            if h >= w - 1e-6:
                for j in range(ny):
                    y = g.y(j)
                    if b + 0.19 <= y <= t - 0.19:
                        pts.append(((l + r) / 2, y))
        for x, y in pts:
            box = sq(x, y, 0.19)
            if not (reg & db.Region(box)).area() == box.area():         # 0.38 square on the pin
                continue
            i, j = g.ci(x), g.cj(y)
            if not (0 <= i < nx and 0 <= j < ny):
                continue
            gx, gy = g.x(i), g.y(j)
            m3 = db.Region(db.Box(um(min(x, gx) - hp), um(min(y, gy) - hp), um(max(x, gx) + hp), um(max(y, gy) + hp)))
            out.append(dict(x=x, y=y, node=(2, i, j), m3=m3, m2=db.Region(sq(x, y, 0.19)),
                            vias=[("V2", x, y)]))
        return out

    def ring_accesses(net, poly):
        """vdd rings (Metal1): Via1 + Metal2 pad + Via2 + Metal3 jog to the grid."""
        out = []
        for x, y in bar_points(poly):
            if not stack_ok(x, y, nid[net]):
                continue
            i, j = g.ci(x), g.cj(y)
            if not (0 <= i < nx and 0 <= j < ny):
                continue
            gx, gy = g.x(i), g.y(j)
            m3 = db.Region(db.Box(um(min(x, gx) - hp), um(min(y, gy) - hp), um(max(x, gx) + hp), um(max(y, gy) + hp)))
            out.append(dict(x=x, y=y, node=(2, i, j), m3=m3, m2=db.Region(sq(x, y)), vias=[("V1", x, y), ("V2", x, y)]))
        return out

    def glue_accesses(net, lay, poly, m3=None):
        """Pin access in glue mode, any pin layer: Via1 + Metal2 pad + Via2 (Metal1 pin), Via2 (Metal2 pin) or
        nothing (Metal3 pin), then a Metal3 jog to the nearest grid node; each checked against the cells' metal.
        m3: offer the Metal3 jogs of Metal1 / Metal2 pins (default ACCESS_M3)."""
        m3 = ACCESS_M3 if m3 is None else m3
        out = []
        reg = db.Region(poly)
        k = nid[net]

        def inside(b):
            return (reg & db.Region(b)).area() == b.area()
        pts = []
        for tz in poly.decompose_trapezoids():
            bb = tz.bbox()
            l, b, r, t = bb.left * DBU, bb.bottom * DBU, bb.right * DBU, bb.top * DBU
            w, h = r - l, t - b
            if min(w, h) < 0.28 - 1e-6:
                continue
            if w >= h - 1e-6:
                pts += [(g.x(i), (b + t) / 2) for i in span(l, r, g.x0, nx) if l + 0.2 <= g.x(i) <= r - 0.2]
            if h >= w - 1e-6:
                pts += [((l + r) / 2, g.y(j)) for j in span(b, t, g.y0, ny) if b + 0.2 <= g.y(j) <= t - 0.2]
            pts.append(((l + r) / 2, (b + t) / 2))
        win = db.Region(poly.bbox().enlarged(um(4.0), um(4.0)))
        other3 = (fixed[2] & win) - reg if lay == (42, 0) else fixed[2] & win
        other2 = (fixed[1] & win) - reg if lay == (36, 0) else fixed[1] & win
        o3s, o2s = other3.sized(um(0.28)), other2.sized(um(0.28))
        why = dbg.setdefault(id(poly), {})

        def no(r):
            why[r] = why.get(r, 0) + 1

        def cand(x, y, i, j, m3):
            v = glue_vias(lay, x, y, no, o2s)
            if v is None:
                return
            # the node must keep a free neighbour on Metal3 (or Metal2 below it), else the net is walled in
            free = [(i + a, j + b) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)) if 0 <= i + a < nx and 0 <= j + b < ny
                    and g.node[2, i + a, j + b] in (0, k)]
            if not free and g.node[1, i, j] not in (0, k):
                no("walled")
                return
            out.append(dict(x=x, y=y, node=(2, i, j), m3=m3, m2=v[0], vias=v[1],
                            jog=abs(g.x(i) - x) + abs(g.y(j) - y)))
        for x, y in pts:
            x, y = round(x / 0.005) * 0.005, round(y / 0.005) * 0.005
            if lay == (42, 0):
                if not inside(sq(x, y, 0.14)):
                    no("fit")
                    continue
            elif not (inside(db.Box(um(x - 0.14), um(y - 0.19), um(x + 0.14), um(y + 0.19)))
                      or inside(db.Box(um(x - 0.19), um(y - 0.14), um(x + 0.19), um(y + 0.14)))):
                no("fit")
                continue
            i0, j0 = g.ci(x), g.cj(y)
            for di, dj in (JOGS if (m3 or lay == (42, 0)) else ()):
                i, j = i0 + di, j0 + dj
                if not (0 <= i < nx and 0 <= j < ny) or g.node[2, i, j] not in (0, k):
                    no("node")
                    continue
                gx, gy = g.x(i), g.y(j)
                # L-shaped Metal3 jog: along the pin's centre line to the node's column, then to the node
                m3 = db.Region(db.Box(um(min(x, gx) - hp), um(y - hp), um(max(x, gx) + hp), um(y + hp)))
                m3 += db.Region(db.Box(um(gx - hp), um(min(y, gy) - hp), um(gx + hp), um(max(y, gy) + hp)))
                m3.merge()
                if not (o3s & m3).is_empty():
                    no("cell M3")
                    continue
                cand(x, y, i, j, m3)
            if lay == (36, 0) and M2_PIN_JOG:   # a Metal2 pin can stay on Metal2: an L-shaped Metal2 jog, no via
                for di, dj in JOGS:
                    i, j = i0 + di, j0 + dj
                    if not (0 <= i < nx and 0 <= j < ny) or g.node[1, i, j] not in (0, k):
                        no("node2")
                        continue
                    gx, gy = g.x(i), g.y(j)
                    m2 = db.Region(db.Box(um(min(x, gx) - hp), um(y - hp), um(max(x, gx) + hp), um(y + hp)))
                    m2 += db.Region(db.Box(um(gx - hp), um(min(y, gy) - hp), um(gx + hp), um(max(y, gy) + hp)))
                    m2.merge()
                    if not (o2s & m2).is_empty():
                        no("cell M2")
                        continue
                    nb = [(a, b) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)) if 0 <= i + a < nx and 0 <= j + b < ny
                          and g.node[1, i + a, j + b] in (0, k)]
                    if not nb and g.node[2, i, j] not in (0, k):
                        no("walled")
                        continue
                    out.append(dict(x=x, y=y, node=(1, i, j), m3=None, m2=m2, vias=[],
                                    jog=abs(gx - x) + abs(gy - y) - 0.01))
            if lay == (34, 0):         # a Metal1 pin can also end on Metal2: Via1 and an L-shaped Metal2 jog
                for di, dj in JOGS:
                    i, j = i0 + di, j0 + dj
                    if not (0 <= i < nx and 0 <= j < ny) or g.node[1, i, j] not in (0, k):
                        no("node2")
                        continue
                    gx, gy = g.x(i), g.y(j)
                    m2 = db.Region(db.Box(um(min(x, gx) - hp), um(y - hp), um(max(x, gx) + hp), um(y + hp)))
                    m2 += db.Region(db.Box(um(gx - hp), um(min(y, gy) - hp), um(gx + hp), um(max(y, gy) + hp)))
                    m2.merge()
                    if not (o2s & m2).is_empty():
                        no("cell M2")
                        continue
                    if not (fv1s & db.Region(sq(x, y, 0.13))).is_empty():
                        no("cell V1")
                        continue
                    nb = [(a, b) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)) if 0 <= i + a < nx and 0 <= j + b < ny
                          and g.node[1, i + a, j + b] in (0, k)]
                    if not nb and g.node[2, i, j] not in (0, k):
                        no("walled")
                        continue
                    out.append(dict(x=x, y=y, node=(1, i, j), m3=None, m2=m2, vias=[("V1", x, y)],
                                    jog=abs(gx - x) + abs(gy - y)))
        return out

    # straight (same column) jogs first: a pin reached in its own column can leave along that column
    JOGS = sorted([(a, b) for a in range(-2, 3) for b in range(-2, 3)], key=lambda t: (2 * abs(t[0]) + abs(t[1]), t))
    used_cols = {}            # instance -> grid columns its pins' accesses already use

    def glue_vias(lay, x, y, no, o2s):
        """(m2 pad, vias) of an access at (x, y) on a pin of layer `lay`, or None if a cell's metal / vias forbid it"""
        if True:
            m2, vs = None, []
            if lay in ((34, 0), (36, 0)):
                if not (fv2s & db.Region(sq(x, y, 0.13))).is_empty():
                    no("cell V2")
                    return None
                vs = [("V2", x, y)]
            if lay == (34, 0):         # Metal1 pin: Via1 and a Metal2 pad (none on a Metal2 pin: the pin encloses Via2)
                m2 = db.Region(sq(x, y, 0.19))
                if not (o2s & m2).is_empty():
                    no("cell M2")
                    return None
                if not (fv1s & db.Region(sq(x, y, 0.13))).is_empty():
                    no("cell V1")
                    return None
                vs = [("V1", x, y), ("V2", x, y)]
            return m2, vs

    dbg = {}

    def guard(L, k, reg, keep):
        """glue mode: a node pad or wire of the net itself that would come near an off-grid access shape without a
        solid overlap (at least the minimum width both ways) leaves a gap or a neck: block those for the net too"""
        bb = reg.bbox()
        w = um(0.28)
        i0, i1 = max(0, g.ci(bb.left * DBU) - 2), min(nx - 1, g.ci(bb.right * DBU) + 2)
        j0, j1 = max(0, g.cj(bb.bottom * DBU) - 2), min(ny - 1, g.cj(bb.top * DBU) + 2)
        near = reg.sized(w)

        def bad(box):
            rb = db.Region(box)
            if (rb & near).is_empty():
                return False
            ov = (rb & reg).bbox()
            return ov.empty() or ov.width() < w or ov.height() < w
        hw = R.WW / 2
        for i in range(i0, i1 + 1):
            for j in range(j0, j1 + 1):
                if (L, i, j) == keep:
                    continue
                if g.node[L, i, j] == k and bad(sq(g.x(i), g.y(j))):
                    g.node[L, i, j] = -1
                if i < nx - 1 and g.he[L, i, j] == k and (L, i + 1, j) != keep and \
                        bad(db.Box(um(g.x(i) - hw), um(g.y(j) - hw), um(g.x(i + 1) + hw), um(g.y(j) + hw))):
                    g.he[L, i, j] = -1
                if j < ny - 1 and g.ve[L, i, j] == k and (L, i, j + 1) != keep and \
                        bad(db.Box(um(g.x(i) - hw), um(g.y(j) - hw), um(g.x(i) + hw), um(g.y(j + 1) + hw))):
                    g.ve[L, i, j] = -1
    terms = {}     # net -> list of terminal nodes
    reqs = [(net, inst, d) for net in names if not (net == GROUND and SHIELD) for inst, d in nets.get(net, {}).items()]
    pre = {}
    if GLUE:       # most constrained pin first: fewest candidate accesses
        for net, inst, d in reqs:
            pre[(net, inst)] = [a for lay, poly in d for a in glue_accesses(net, lay, poly)]
            if not pre[(net, inst)] and not ACCESS_M3:     # no Metal1 / Metal2 access: allow the Metal3 jog here
                pre[(net, inst)] = [a for lay, poly in d for a in glue_accesses(net, lay, poly, m3=True)]
                rep.setdefault("m3_access", []).append(f"{inst}.{net}")
        reqs.sort(key=lambda r: (r[0] not in first, len(pre[(r[0], r[1])])))   # failed nets of a previous attempt first
    for net in names:
        if not (net == GROUND and SHIELD):
            terms[net] = []
    for net, inst, d in reqs:
        k = nid[net]
        cx0, cy0 = centroid(net) if net in nets else port_point(net)
        tl = terms[net]
        if True:
            cands = []
            for lay, poly in d:
                if GLUE:
                    cands = pre[(net, inst)]
                    break
                elif lay == (34, 0):
                    cands += ring_accesses(net, poly)
                else:
                    cands += accesses(net, lay, poly)
            if GLUE:
                uc = used_cols.get(inst.split(".")[0], set())
                cands.sort(key=lambda a: 4.0 * a["jog"] + 0.05 * (abs(a["x"] - cx0) + 2.0 * abs(a["y"] - cy0))
                           + (3.0 if a["node"][1] in uc else 0.0))
            else:
                cands.sort(key=lambda a: abs(a["x"] - cx0) + 2.0 * abs(a["y"] - cy0))
            ok = None
            cw = {}
            for a in cands:
                if (a["m3"] is not None and g.clash(2, k, a["m3"])) or g.node[a["node"]] not in (0, k):
                    cw["net M3"] = cw.get("net M3", 0) + 1
                    continue
                if a["m2"] is not None and g.clash(1, k, a["m2"]):
                    cw["net M2"] = cw.get("net M2", 0) + 1
                    continue
                ok = a
                break
            if ok is None:
                if GLUE:
                    for lay, poly in d:
                        for r_, c_ in dbg.get(id(poly), {}).items():
                            cw[r_] = cw.get(r_, 0) + c_
                    rep["failed"].append(f"{net}: no access on {inst} {cw}")
                else:
                    rep["failed"].append(f"{net}: no access on {inst}")
                continue
            if ok["m3"] is not None:
                g.commit(2, k, ok["m3"])
                metal[2] += ok["m3"]
            if GLUE:
                used_cols.setdefault(inst.split(".")[0], set()).add(ok["node"][1])
                if ok["m2"] is not None:
                    guard(1, k, ok["m2"], ok["node"])
                if ok["m3"] is not None:
                    guard(2, k, ok["m3"], ok["node"])
            if ok["m2"] is not None:
                g.commit(1, k, ok["m2"])
                metal[1] += ok["m2"]
            vias += ok["vias"]
            tl.append(ok["node"])
        terms[net] = tl

    # ---- routing ---------------------------------------------------------------------------------------------------
    order = sorted([n for n in terms], key=lambda n: (-(len(terms[n]) + (n in PORTS)), n))
    order = [n for n in first if n in terms] + [n for n in order if n not in first]
    rep["order"] = order
    port_at = {}
    def window_nodes(k, spec):
        edge, xa, xb = spec
        if edge in ("bottom", "top"):
            jp = 0 if edge == "bottom" else ny - 1
            return {(PORT_LAYER, i, jp) for i in range(nx) if xa <= g.x(i) <= xb and g.node[PORT_LAYER, i, jp] in (0, k)}
        ip = 0 if edge == "left" else nx - 1
        return {(PORT_LAYER, ip, j) for j in range(ny) if xa <= g.y(j) <= xb and g.node[PORT_LAYER, ip, j] in (0, k)}

    def port_stub(k, edge, node):
        x, y = g.x(node[1]), g.y(node[2])
        if edge == "bottom":
            stub = db.Region(db.Box(um(x - hp), 0, um(x + hp), um(g.y(0) + hp)))
        elif edge == "top":
            stub = db.Region(db.Box(um(x - hp), um(g.y(ny - 1) - hp), um(x + hp), um(BOX_H)))
        elif edge == "left":
            stub = db.Region(db.Box(0, um(y - hp), um(g.x(0) + hp), um(y + hp)))
        else:
            stub = db.Region(db.Box(um(g.x(nx - 1) - hp), um(y - hp), um(BOX_W), um(y + hp)))
        g.commit(PORT_LAYER, k, stub)
        metal[PORT_LAYER] += stub
        return round(x, 3) if edge in ("bottom", "top") else (edge, round(y, 3))

    def route_to(k, src, tgt):
        """g.route, None when either side is empty (a port window with no free node)"""
        if not src or not tgt:
            return None
        return g.route(k, src, tgt, cost=GLUE_COST if GLUE else None)

    def commit_path(k, p):
        nonlocal vias
        regs, pv = g.path_geometry(p)
        for Lr in regs:
            if not regs[Lr].is_empty():
                g.commit(Lr, k, regs[Lr])
                metal[Lr] += regs[Lr]
        vias += pv

    multi = {}                # net -> list of port positions (nets with several port windows)
    for net in order:
        k = nid[net]
        tl = list(terms[net])
        if not tl and net in PORTS and len(port_specs(net)) >= 2:
            # a feed-through without device terminals: from the first window to the second, then the others
            sp = port_specs(net)
            p = route_to(k, window_nodes(k, sp[0]), window_nodes(k, sp[1]))
            if p is None:
                rep["failed"].append(f"{net}: no path between its port windows {sp[0]} {sp[1]}")
                rep["nets"][net] = dict(terminals=0, ok=False)
                continue
            commit_path(k, p)
            multi[net] = [port_stub(k, sp[0][0], p[0]), port_stub(k, sp[1][0], p[-1])]
            tree = set(p)
            okn = True
            for spx in sp[2:]:
                q = route_to(k, tree, window_nodes(k, spx))
                if q is None:
                    rep["failed"].append(f"{net}: no path to its port window {spx}")
                    okn = False
                    continue
                commit_path(k, q)
                tree |= set(q)
                multi[net].append(port_stub(k, spx[0], q[-1]))
            rep["nets"][net] = dict(terminals=0, ok=okn)
            continue
        if not tl:
            continue
        tree = {tl[0]}
        rest = tl[1:]
        okn = True
        path_all = []
        while rest:
            rest.sort(key=lambda t: min(abs(t[1] - s[1]) + abs(t[2] - s[2]) for s in tree))
            t = rest.pop(0)
            p = g.route(k, {t}, tree, cost=GLUE_COST if GLUE else None)
            if p is None:
                rep["failed"].append(f"{net}: no path to terminal {t}")
                okn = False
                continue
            regs, pv = g.path_geometry(p)
            for Lr in regs:
                if not regs[Lr].is_empty():
                    g.commit(Lr, k, regs[Lr])
                    metal[Lr] += regs[Lr]
            vias += pv
            tree |= set(p)
            path_all.append(p)
        if net in PORTS and len(port_specs(net)) >= 2:
            multi[net] = []
            for spx in port_specs(net):
                q = route_to(k, tree, window_nodes(k, spx))
                if q is None:
                    rep["failed"].append(f"{net}: no path to its port window {spx}")
                    okn = False
                    continue
                commit_path(k, q)
                tree |= set(q)
                multi[net].append(port_stub(k, spx[0], q[-1]))
        elif net in PORTS:
            edge, xa, xb = port_spec(net)
            if edge in ("bottom", "top"):
                jp = 0 if edge == "bottom" else ny - 1
                tgt = {(PORT_LAYER, i, jp) for i in range(nx) if xa <= g.x(i) <= xb and g.node[PORT_LAYER, i, jp] in (0, k)}
            else:
                ip = 0 if edge == "left" else nx - 1
                tgt = {(PORT_LAYER, ip, j) for j in range(ny) if xa <= g.y(j) <= xb and g.node[PORT_LAYER, ip, j] in (0, k)}
            p = route_to(k, tree, tgt)
            if p is None:
                rep["failed"].append(f"{net}: no path to its port window {PORTS[net]}")
                okn = False
            else:
                regs, pv = g.path_geometry(p)
                for Lr in regs:
                    if not regs[Lr].is_empty():
                        g.commit(Lr, k, regs[Lr])
                        metal[Lr] += regs[Lr]
                vias += pv
                end = p[-1]
                x, y = g.x(end[1]), g.y(end[2])
                if edge == "bottom":
                    stub = db.Region(db.Box(um(x - hp), 0, um(x + hp), um(g.y(0) + hp)))
                elif edge == "top":
                    stub = db.Region(db.Box(um(x - hp), um(g.y(ny - 1) - hp), um(x + hp), um(BOX_H)))
                elif edge == "left":
                    stub = db.Region(db.Box(0, um(y - hp), um(g.x(0) + hp), um(y + hp)))
                else:
                    stub = db.Region(db.Box(um(g.x(nx - 1) - hp), um(y - hp), um(BOX_W), um(y + hp)))
                g.commit(PORT_LAYER, k, stub)
                metal[PORT_LAYER] += stub
                port_at[net] = round(x, 3) if edge in ("bottom", "top") else (edge, round(y, 3))
        rep["nets"][net] = dict(terminals=len(tl), ok=okn)

    # ---- write geometry --------------------------------------------------------------------------------------------
    # per net and layer: close gaps below the space rule between the net's own shapes (an off-grid pin jog next to
    # a wire of the same net leaves a notch otherwise)
    for Lr, nm in ((0, "M1"), (1, "M2"), (2, "M3")):
        out = db.Region()
        for n, reg in g.shapes[Lr].items():
            c = reg.merged().sized(um(0.15)).sized(-um(0.15))
            if WIDTH_FIX:
                # a via pad overlapping a wire end at one corner leaves an S-step whose two concave corners are
                # closer than the width rule (Euclidean, as the PDK deck measures; the closing above keeps concave
                # corners): put a square of the minimum width, on the 5 nm grid, on the centre of each pair
                cn = (c | reg).merged()
                h = um(MIN_W[Lr]) // 2
                for _ in range(3):
                    ep = cn.width_check(um(MIN_W[Lr]), False, db.Region.Euclidian)
                    if ep.is_empty():
                        break
                    patch = db.Region()
                    for e in ep.each():
                        ce = e.bbox().center()
                        x, y = round(ce.x / 5) * 5, round(ce.y / 5) * 5
                        patch.insert(db.Box(x - h, y - h, x + h, y + h))
                    cn = (cn + patch).merged()
                out += cn
                continue
            out += c | reg
        top.shapes(L[nm]).insert(out.merged())
    if GLUE:
        # an off-grid pin access and a router via of the same net closer than the via space (their pads overlap or
        # are closed by the per-net closing above): keep the first (the access)
        kept = []
        for kind, x, y in vias:
            if any(k2 == kind and (x, y) != (x2, y2) and abs(x - x2) < 0.52 - 1e-6 and abs(y - y2) < 0.52 - 1e-6
                   for k2, x2, y2 in kept):
                continue
            kept.append((kind, x, y))
        vias = kept
    seen = set()
    for kind, x, y in vias:
        key = (kind, round(x, 3), round(y, 3))
        if key in seen:
            continue
        seen.add(key)
        top.shapes(L[kind]).insert(sq(x, y, R.VIA / 2))
    # shield: Metal4 over the whole box, tied to vss by the Via3 of the ground stacks
    # two strips, each below the 30 um of MSLOT4.1 (maximum width without slotting), 0.6 um apart
    for a, b in (SHIELD or ()):
        top.shapes(L["M4"]).insert(db.Box(0, um(a), um(BOX_W), um(b)))
        top.shapes(lab["M4"]).insert(db.Text("vss", db.Trans(um(BOX_W - 2.0), um((a + b) / 2))))
    rep["vss_per_strip"] = [sum(1 for k, x, y in set(vias) if k == "V3" and a + 0.19 <= y <= b - 0.19)
                            for a, b in (SHIELD or ())]
    for net, lst in multi.items():
        for x in lst:
            if isinstance(x, tuple):
                e, y = x
                top.shapes(lab["M%d" % (PORT_LAYER + 1)]).insert(
                    db.Text(net, db.Trans(um(0.2 if e == "left" else BOX_W - 0.2), um(y))))
            else:
                e = [w for w in port_specs(net) if w[0] in ("bottom", "top")][0][0]
                top.shapes(lab["M%d" % (PORT_LAYER + 1)]).insert(
                    db.Text(net, db.Trans(um(x), um(0.2 if e == "bottom" else BOX_H - 0.2))))
        port_at[net] = lst
    for net, x in port_at.items():
        if net in multi:
            continue
        if isinstance(x, tuple):
            e, y = x
            top.shapes(lab["M%d" % (PORT_LAYER + 1)]).insert(db.Text(net, db.Trans(um(0.2 if e == "left" else BOX_W - 0.2), um(y))))
            continue
        e = port_spec(net)[0]
        top.shapes(lab["M%d" % (PORT_LAYER + 1)]).insert(db.Text(net, db.Trans(um(x), um(0.2 if e == "bottom" else BOX_H - 0.2))))
    top.shapes(ly.layer(0, 0)).insert(db.Box(0, 0, um(BOX_W), um(BOX_H)))
    os.makedirs(os.path.dirname(out_gds), exist_ok=True)
    ly.write(out_gds)
    rep["ports"] = port_at
    inv = {v: k for k, v in nid.items()}
    rep["metal_um2"] = {inv.get(n, str(n)): {R.LAYER_NAMES[Lr]: round(g.shapes[Lr][n].area() * DBU * DBU, 2)
                                             for Lr in (0, 1, 2) if n in g.shapes[Lr]}
                         for n in sorted({n for Lr in (0, 1, 2) for n in g.shapes[Lr]})}
    rep["time_s"] = round(time.time() - t0, 1)
    rep["instances"] = {n: dict(cell=v["cell"], x=v["x"], y=v["y"], **({"orient": v["orient"]} if v.get("orient") else {}))
                        for n, v in I.items()}
    with open(report, "w") as f:
        json.dump(rep, f, indent=1)
    return rep


if __name__ == "__main__":
    out = os.path.join(MAC, "layout", "klayout", "s16_core.gds")
    first = []
    for attempt in range(12):
        r = build(out, os.path.join(MAC, "layout", "klayout", "s16_core_route.json"), first)
        bad = [f.split(":")[0] for f in r["failed"]]
        print(f"attempt {attempt}: failed {r['failed']}", flush=True)
        if not bad:
            break
        first = list(dict.fromkeys(bad + first))
    print(json.dumps({k: r[k] for k in ("failed", "vss_stacks", "vss_per_strip", "time_s")}))
    print({n: v for n, v in r.get("vss_per_inst", {}).items()})
