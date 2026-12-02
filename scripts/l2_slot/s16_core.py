#!/usr/bin/env python3
"""s16_core: the slot circuits under the `papst_text` art (session l2-slot).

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


def place(name, cell, x, y, nets=None):
    I[name] = dict(cell=cell, x=x, y=y, nets=nets or {})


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
        top.insert(db.CellInstArray(cells[c].cell_index(), tr))
        ins["trans"] = tr

    # outlines must stay inside the box and not overlap
    boxes = {}
    for name, ins in I.items():
        bnd = db.Region(cells[ins["cell"]].begin_shapes_rec(ly.layer(0, 0))).bbox().transformed(ins["trans"])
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
    g.block_region(0, fixed[0], -1)
    g.block_region(1, fixed[1], -1)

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
                for it in st.begin_shapes_rec(li):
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
            nets.setdefault(bn, {}).setdefault(name if (bn == GROUND and SHIELD) else f"{name}.{pn}", []).append(
                (lay, poly.transformed(ins["trans"])))

    # ---- net ids -------------------------------------------------------------------------------------------------
    names = sorted(nets) + [p for p in PORTS if p not in nets]
    nid = {n: k + 1 for k, n in enumerate(names)}
    rep = {"nets": {}, "vss_stacks": 0, "failed": []}

    vias = []                 # (kind, x, y)
    metal = {0: db.Region(), 1: db.Region(), 2: db.Region()}
    hp = R.PAD / 2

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
        if not (fixed_v1.sized(um(0.26)) & db.Region(sq(x, y, 0.13))).is_empty():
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
    def centroid(net):
        xs, ys = [], []
        for d in nets[net].values():
            for lay, poly in d:
                c = poly.bbox().center()
                xs.append(c.x * DBU)
                ys.append(c.y * DBU)
        if net in PORTS:
            xs.append(sum(PORTS[net]) / 2)
            ys.append(0)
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

    terms = {}     # net -> list of terminal nodes
    for net in names:
        if net == GROUND and SHIELD:
            continue
        k = nid[net]
        cx0, cy0 = centroid(net) if net in nets else (sum(PORTS[net]) / 2, 0)
        tl = []
        for inst, d in nets.get(net, {}).items():
            cands = []
            for lay, poly in d:
                if lay == (34, 0):
                    cands += ring_accesses(net, poly)
                else:
                    cands += accesses(net, lay, poly)
            cands.sort(key=lambda a: abs(a["x"] - cx0) + 2.0 * abs(a["y"] - cy0))
            ok = None
            for a in cands:
                if g.clash(2, k, a["m3"]) or g.node[2, a["node"][1], a["node"][2]] not in (0, k):
                    continue
                if a["m2"] is not None and g.clash(1, k, a["m2"]):
                    continue
                ok = a
                break
            if ok is None:
                rep["failed"].append(f"{net}: no access on {inst}")
                continue
            g.commit(2, k, ok["m3"])
            metal[2] += ok["m3"]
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
    for net in order:
        k = nid[net]
        tl = list(terms[net])
        if not tl:
            continue
        tree = {tl[0]}
        rest = tl[1:]
        okn = True
        path_all = []
        while rest:
            rest.sort(key=lambda t: min(abs(t[1] - s[1]) + abs(t[2] - s[2]) for s in tree))
            t = rest.pop(0)
            p = g.route(k, {t}, tree)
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
        if net in PORTS:
            xa, xb = PORTS[net]
            jp = 0 if PORT_EDGE == "bottom" else ny - 1
            tgt = {(2, i, jp) for i in range(nx) if xa <= g.x(i) <= xb and g.node[2, i, jp] in (0, k)}
            p = g.route(k, tree, tgt)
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
                x = g.x(end[1])
                if PORT_EDGE == "bottom":
                    stub = db.Region(db.Box(um(x - hp), 0, um(x + hp), um(g.y(0) + hp)))
                else:
                    stub = db.Region(db.Box(um(x - hp), um(g.y(ny - 1) - hp), um(x + hp), um(BOX_H)))
                g.commit(2, k, stub)
                metal[2] += stub
                port_at[net] = round(x, 3)
        rep["nets"][net] = dict(terminals=len(tl), ok=okn)

    # ---- write geometry --------------------------------------------------------------------------------------------
    # per net and layer: close gaps below the space rule between the net's own shapes (an off-grid pin jog next to
    # a wire of the same net leaves a notch otherwise)
    for Lr, nm in ((0, "M1"), (1, "M2"), (2, "M3")):
        out = db.Region()
        for n, reg in g.shapes[Lr].items():
            c = reg.merged().sized(um(0.15)).sized(-um(0.15))
            out += c | reg
        top.shapes(L[nm]).insert(out.merged())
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
    for net, x in port_at.items():
        top.shapes(lab["M3"]).insert(db.Text(net, db.Trans(um(x), um(0.2 if PORT_EDGE == "bottom" else BOX_H - 0.2))))
    top.shapes(ly.layer(0, 0)).insert(db.Box(0, 0, um(BOX_W), um(BOX_H)))
    os.makedirs(os.path.dirname(out_gds), exist_ok=True)
    ly.write(out_gds)
    rep["ports"] = port_at
    rep["time_s"] = round(time.time() - t0, 1)
    rep["instances"] = {n: dict(cell=v["cell"], x=v["x"], y=v["y"]) for n, v in I.items()}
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
