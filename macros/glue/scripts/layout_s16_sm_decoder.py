#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Layout of s16_sm_decoder (macros/s16_ctrl/layout/s16_sm_decoder.gds) as one checked block, from the sheet
macros/s16_ctrl/schematic/xschem/s16_sm_decoder.sch (its xschem netlist), with the glue cells of this branch.

Placement (this script; the clean floorplan of 13 Dec, docs/migration/l1-logic-macros/S16_SWITCH_MATRIX_CLEANUP_PLAN.md)
and routing (l2-slot's builder and router, scripts/l2_slot/s16_core.py + router.py, glue mode, imported unchanged;
Metal1 to Metal3 on a 0.70 um grid), bottom-up in signal-flow order:
- level-shifter row B: 20 slices (hv_inv_1 / level_shift_5v R180 / std_inv_2), 5 V outputs DOWN on the bottom edge,
  each straight above the xgate it drives in the switch matrix; the enable slices (en_oa, en_bg, en_rb, bch_*) at the
  west end;
- the 3.3 V logic: 136 standard cells in 4 abutted rows, each cell placed toward the slices and pins it connects to;
- level-shifter row T: 17 slices, vertically mirrored, 5 V outputs UP on the top edge (the select lines and en_rx*);
- pins: one grid node each with a Metal3 lane: harness pins east, en_s2d / en_d2s west, supplies on the bottom edge.
Checks (p3block's chain, imported): KLayout DRC and LVS, negative LVS, Magic DRC + netgen, latch-up (lu_check.py).

    python3 macros/glue/scripts/layout_s16_sm_decoder.py [build|check|all]
"""
import json, os, re, subprocess, sys, types

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts", "l2_slot"))
sys.path.insert(0, os.path.join(ROOT, "macros", "s16_ctrl", "verification", "sm_decoder"))
import p3prims  # noqa: E402
import s16_core as B  # noqa: E402
import p3block as PB  # noqa: E402
_argv, sys.argv = sys.argv, [sys.argv[0], __import__("tempfile").mkdtemp()]   # verify_logic reads argv[1] as its
import verify_logic as V  # noqa: E402                                     # output folder: give it a scratch one
sys.argv = _argv

NAME = "s16_sm_decoder"
MAC = os.path.join(ROOT, "macros", "s16_ctrl")
GLUE = os.path.join(ROOT, "macros", "glue")
LEAVES = ["std_inv_2", "std_nand2_2", "std_nor2_2", "std_mux4_2", "std_tieh_4", "std_tiel_4", "level_shift_5v",
          "hv_inv_1"]
WIDTH = {"std_inv_2": 3.36, "std_nand2_2": 5.04, "std_nor2_2": 5.04, "std_mux4_2": 19.60, "std_tieh_4": 3.36,
         "std_tiel_4": 3.36}


def gpath(c, kind="gds"):
    d = os.path.join(GLUE, c)
    return {"gds": f"{d}/layout/{c}.gds", "net": f"{d}/netlist/schematic/{c}_klayout.cdl",
            "mspice": f"{d}/netlist/schematic/{c}_magic.spice"}[kind]


PRIMS = types.SimpleNamespace(path=gpath, LABEL_LAYERS=p3prims.LABEL_LAYERS,
                              subckt_ports=lambda c: next(l.split()[2:] for l in open(gpath(c, "net"))
                                                          if l.lower().startswith(".subckt " + c.lower() + " ")))


# ---- the sheet: leaf instances with their nets ----------------------------------------------------------------------
def sheet():
    sp = V.netlist()
    ports, subckts, top = V.parse(sp)
    leaves, ls = [], []
    for name, sub, nets in top:
        pins = dict(zip(subckts[sub], nets))
        if sub == "s16_ls5":
            ls.append((name, pins))
        else:
            leaves.append((name, sub, pins))
    return ports, leaves, ls


def skip(n):
    """nets not routed: deliberately open outputs"""
    return n.endswith("_unused")


# ---- placement (clean floorplan, owner 13 Dec: "clean up the HORRIFIC switch matrix layout and its s16_sm_decoder";
# floorplan docs/migration/l1-logic-macros/S16_SWITCH_MATRIX_CLEANUP_PLAN.md, GO ~07:00) ----------------------------
# bottom-up, in signal-flow order: level-shifter row B (5 V outputs DOWN to the xgates below the block), the 3.3 V logic,
# level-shifter row T (5 V outputs UP, straight to the top edge: select lines and the other bias_dist_pd lines). Both
# slice rows turn their 3.3 V input (std_inv_2) toward the logic, so every logic -> slice connection is a short hop.
G = 0.7
PLS = 12.6                      # level-shifter slice pitch (18 grid steps)
X0 = 3.5                        # west margin (keeps the first slice's pins out of the west edge lanes)
XE = 7.0                        # east margin: fan-in channel of the harness pins beside the logic rows
HV_H, LS_H, INV_H, LS_W = 7.09, 16.30, 3.92, 9.75
GAP_HV, GAP_INV = 1.8, 1.05
SL_H = round(HV_H + GAP_HV + LS_H + GAP_INV + INV_H, 3)      # one slice, 30.16 um
M_B = M_T = 3.5                 # room between a slice row and the top / bottom edge (port lanes)
CH = float(os.environ.get("SMD_CH", 7.0))                   # channel between a slice row and the logic
NROWS = int(os.environ.get("SMD_NROWS", 4))
ROW_GAP = float(os.environ.get("SMD_ROW_GAP", 7.0))          # routing room between logic rows (10 tracks)
LANE = 2.6                      # Metal3 lane kept free in front of every edge pin
# slice order (west to east); the names are the sheet's XLS_<name>. ROW_T order = the order of bias_dist_pd's bottom
# ports as far as agreed (sheet order otherwise); ROW_B order groups the xgates that share analog nets
# (l2-slot, 13 Dec ~07:08: the select lines and en_rx* on the top edge, west end; every other enable west)
ROW_T = ["irb_oa", "irb_bg", "irb_hb", "irb_ext", "s2d_oa", "s2d_bg", "s2d_hb", "s2d_ext", "d2s_oa", "d2s_bg",
         "d2s_hb", "d2s_ext", "iref_oa", "iref_bg", "en_rxe", "en_rxh0", "en_rxh1"]
ROW_B = ["en_oa", "en_bg", "en_rb", "bch_s2d", "bch_d2s", "ld", "lx", "sb", "bd", "vcm_rep", "vcm_hb", "vcm_ext",
         "vcm_off", "vref_rep", "vref_hb", "vref_ext", "vref_off", "mon_vcm", "mon_vref", "ext_in"]
EAST = [f"dig_out[{k}]" for k in range(12)] + [f"dig_in[{k}]" for k in range(24)] + ["enable"]


def geometry():
    W = round(X0 + max(len(ROW_T), len(ROW_B)) * PLS + XE, 2)
    y_b = M_B
    y_l0 = round(y_b + SL_H + CH, 3)
    y_l1 = round(y_l0 + NROWS * INV_H + (NROWS - 1) * ROW_GAP, 3)
    y_t = round(y_l1 + CH, 3)
    H = round(y_t + SL_H + M_T, 2)
    return W, H, y_b, y_l0, y_l1, y_t


_PINS = {}


def pin_pos(cell, orient, x, y, gds=None):
    """label positions (um) of a glue cell placed like s16_core places it: (x, y) = lower left of the outline after
    the orientation"""
    import klayout.db as db
    if cell not in _PINS:
        ly = db.Layout(); ly.read(gds or gpath(cell))
        t = ly.top_cell()
        labs = []
        for (ll, ld) in p3prims.LABEL_LAYERS:
            li = ly.find_layer(ll, ld)
            if li is not None:
                labs += [(s.text.string, s.text.x, s.text.y) for s in t.shapes(li).each() if s.is_text()]
        _PINS[cell] = (B.outline(t), labs, ly.dbu)
    bb0, labs, dbu = _PINS[cell]
    tro = db.Trans(*B.ORIENT[orient or "R0"], 0, 0)
    bb = bb0.transformed(tro)
    tr = db.Trans(db.Vector(int(round(x / dbu)) - bb.left, int(round(y / dbu)) - bb.bottom)) * tro
    out = {}
    for n, px, py in labs:
        p = tr * db.Point(px, py)
        out[n] = (round(p.x * dbu, 3), round(p.y * dbu, 3))
    return out


def slice_cells(name, pins, x0, y0, up):
    """one s16_ls5 as three cells; up = row T (vertically mirrored: std_inv_2 at the bottom, hv_inv_1 at the top)"""
    nb = f"{name}_in_b"
    ob = pins["out_b"] if not skip(pins["out_b"]) else f"{name}_ob"      # LS out also drives hv A: always a net
    hv = {"vdd": "vdd5", "A": ob, "X": "_" + pins["out"] if skip(pins["out"]) else pins["out"], "vss": "vss"}
    lsn = {"in_n": pins["in"], "in_p": nb, "out": ob, "vdd": "vdd5", "vss": "vss"}
    inv = {"A": pins["in"], "Y": nb, "VDD": "vdd3", "VSS": "vss"}
    xi = round(x0 + LS_W - WIDTH["std_inv_2"], 2)
    if not up:
        return [(f"{name}_O", "hv_inv_1", x0, y0, None, hv),
                (f"{name}_L", "level_shift_5v", x0, round(y0 + HV_H + GAP_HV, 3), "R180", lsn),
                (f"{name}_I", "std_inv_2", xi, round(y0 + HV_H + GAP_HV + LS_H + GAP_INV, 3), None, inv)]
    return [(f"{name}_I", "std_inv_2", xi, y0, "MX", inv),
            (f"{name}_L", "level_shift_5v", x0, round(y0 + INV_H + GAP_INV, 3), "MY", lsn),
            (f"{name}_O", "hv_inv_1", x0, round(y0 + INV_H + GAP_INV + LS_H + GAP_HV, 3), "MX", hv)]


def logic_place(leaves, anchors, W, y_l0):
    """rows of abutted standard cells. Each cell gets an x target and an up / down score from its connections
    (relaxation: anchors are the slice inputs it drives, the east harness pins, the west en_s2d / en_d2s pins); the
    cells nearest row T fill the top rows, each row is sorted by x target. A std_mux4_2 never ends a row (its only tap
    sits at its west end; the next cell's tap ties its east end down: LU.3 / LU.4)."""
    from collections import defaultdict
    cells = {n: (c, p) for n, c, p in leaves}
    on = defaultdict(list)
    for n, (c, p) in cells.items():
        for k, net in p.items():
            if k not in ("VDD", "VSS"):
                on[net].append(n)
    x = {n: W / 2 for n in cells}
    s = {n: 0.0 for n in cells}
    for _ in range(80):
        nx, ns = {}, {}
        for n, (c, p) in cells.items():
            xs, ss = [], []
            for k, net in p.items():
                if k in ("VDD", "VSS"):
                    continue
                for ax, asc, w in anchors.get(net, []):
                    xs += [ax] * w
                    ss += [asc] * w
                for o in on[net]:
                    if o != n:
                        xs.append(x[o])
                        ss.append(s[o])
            nx[n] = sum(xs) / len(xs) if xs else x[n]
            ns[n] = sum(ss) / len(ss) if ss else s[n]
        x, s = nx, ns
    order = sorted(cells, key=lambda n: -s[n])
    total = sum(WIDTH[cells[n][0]] for n in cells)
    rows, acc = [[] for _ in range(NROWS)], 0.0
    for n in order:
        r = min(NROWS - 1, int(acc / (total / NROWS)))
        rows[NROWS - 1 - r].append(n)                      # highest score -> top row
        acc += WIDTH[cells[n][0]]
    place, xpos = [], {}
    lim = W - XE
    for r, row in enumerate(rows):
        row.sort(key=lambda n: x[n])
        if cells[row[-1]][0] == "std_mux4_2":
            k = max(i for i, n in enumerate(row) if cells[n][0] != "std_mux4_2")
            row.append(row.pop(k))
        wid = sum(WIDTH[cells[n][0]] for n in row)
        cen = sum(x[n] for n in row) / len(row)
        x0 = min(max(X0 + 0.7, round((cen - wid / 2) / G) * G), lim - wid)
        y = round(y_l0 + r * (INV_H + ROW_GAP), 3)
        xc = x0
        for k, n in enumerate(row):
            c, p = cells[n]
            nets = {q: v for q, v in p.items() if q not in ("VDD", "VSS")}
            nets["VDD"] = "vdd3" if k == 0 else f"_{n}_VDD"        # rails joined by abutment
            nets["VSS"] = "vss" if k == 0 else f"_{n}_VSS"
            place.append((n, c, round(xc, 2), y, None, nets))
            xc += WIDTH[c]
        assert xc <= lim + 1e-6, (r, xc, lim)
    return place, [[n for n in row] for row in rows]


def placement(leaves, ls):
    W, H, y_b, y_l0, y_l1, y_t = geometry()
    by = {name[len("XLS_"):]: (name, pins) for name, pins in ls}
    assert sorted(by) == sorted(ROW_T + ROW_B), sorted(set(by) ^ set(ROW_T + ROW_B))
    place, slices, anchors = [], [], {}
    for row, up, y0 in ((ROW_T, True, y_t), (ROW_B, False, y_b)):
        x_row = X0                         # both rows start at the west end (row B: en_oa / en_bg next to the west edge)
        for k, key in enumerate(row):
            name, pins = by[key]
            x0 = round(x_row + k * PLS, 2)
            cs = slice_cells(name, pins, x0, y0, up)
            place += cs
            inv = next(c for c in cs if c[1] == "std_inv_2")
            ax = pin_pos("std_inv_2", inv[4], inv[2], inv[3])["A"][0]
            anchors.setdefault(pins["in"], []).append((ax, 1.0 if up else -1.0, 3))
            slices.append((name, key, x0, up, pins, cs))
    for p in EAST:
        anchors.setdefault(p, []).append((W, 0.0, 1))
    for p in ("en_s2d", "en_d2s"):
        anchors.setdefault(p, []).append((0.0, 0.0, 1))
    lp, rows = logic_place(leaves, anchors, W, y_l0)
    return lp + place, W, H, slices, rows


def gx(x):
    """nearest router grid coordinate"""
    return round(0.35 + G * round((x - 0.35) / G), 2)


def ports_of(ports, slices, W, H):
    """one grid node per pin: row T outputs on the top edge straight above their pins, row B outputs on the bottom edge
    straight below theirs, the harness pins on the east edge at the logic, en_s2d / en_d2s and the supplies west"""
    _, _, y_b, y_l0, y_l1, y_t = geometry()
    P = {}
    win = lambda edge, v: (edge, round(v - 0.35, 2), round(v + 0.35, 2))   # noqa: E731
    for name, key, x0, up, pins, cs in slices:
        hv = next(c for c in cs if c[1] == "hv_inv_1")
        ls_ = next(c for c in cs if c[1] == "level_shift_5v")
        xs = {}
        if not skip(pins["out"]):
            xs[pins["out"]] = pin_pos("hv_inv_1", hv[4], hv[2], hv[3])["X"][0]
        if not skip(pins["out_b"]):
            xs[pins["out_b"]] = pin_pos("level_shift_5v", ls_[4], ls_[2], ls_[3])["out"][0]
        used = set()
        for net, xp in sorted(xs.items(), key=lambda t: t[1]):
            g = gx(xp)
            while g in used:
                g = round(g + G, 2)
            used.add(g)
            P[net] = win("top" if up else "bottom", g)
    ym = (y_l0 + y_l1) / 2
    k0 = int(round((ym - 0.35) / G)) - len(EAST) + 1          # 1.4 um pitch, centred on the logic
    for i, n in enumerate(EAST):
        P[n] = win("right", round(0.35 + G * (k0 + 2 * i), 2))
    kw = int(round((ym - 0.35) / G))
    P["en_s2d"] = win("left", round(0.35 + G * kw, 2))
    P["en_d2s"] = win("left", round(0.35 + G * (kw + 2), 2))
    # supplies on the bottom edge, in the gaps of the first row B slices (the enable slices: no xgate below them in the
    # switch matrix), so the matrix takes them straight down / round its west side
    for k, net in enumerate(("vdd5", "vss", "vdd3")):
        P[net] = win("bottom", gx(X0 + k * PLS + 7.7))
    missing = [p for p in ports if p not in P and not skip(p)]
    assert not missing, missing
    return P


def edge_keepout(P, W, H, lane=LANE):
    """every edge with pins: Metal1 / Metal2 blocked along the edge (0.5 um), Metal3 blocked in a band `lane` deep
    except a lane in front of each pin (the router prefers vertical Metal3 and would otherwise run along the edge and
    shut the next pins off)"""
    ko = []
    for edge in ("left", "right", "top", "bottom"):
        vs = sorted((a + b) / 2 for (e, a, b) in P.values() if e == edge)
        if not vs:
            continue
        horiz = edge in ("top", "bottom")
        L = W if horiz else H
        if edge == "left":
            e1, e2, l1, l2 = (0.0, 0.5, 0.0, lane)
        elif edge == "right":
            e1, e2, l1, l2 = (round(W - 0.5, 2), W, round(W - lane, 2), W)
        elif edge == "bottom":
            e1, e2, l1, l2 = (0.0, 0.5, 0.0, lane)
        else:
            e1, e2, l1, l2 = (round(H - 0.5, 2), H, round(H - lane, 2), H)

        def box(layer, a, b, c, d):          # a..b along the edge, c..d across it
            ko.append((layer, a, c, b, d) if horiz else (layer, c, a, d, b))
        for lay in (0, 1):
            box(lay, 0.0, L, e1, e2)
        lo = 0.0
        for v in vs:
            box(2, lo, round(v - 0.65, 3), l1, l2)
            lo = round(v + 0.65, 3)
        box(2, lo, L, l1, l2)
    return ko


# ---- finishing step: Metal2 notches of the router's pin accesses ----------------------------------------------------
def m2_notch_fill(gds, top_name, space=0.28):
    """Fill Metal2 gaps narrower than the space rule (M2.2a) that lie inside ONE connected Metal2 shape of the top cell
    (a notch of one net, e.g. a pin access pad meeting its wire corner to corner). A fill touching two shapes is not
    drawn (it could join two nets); it is reported, and DRC then shows it."""
    import klayout.db as db
    ly = db.Layout(); ly.read(gds)
    top = ly.cell(top_name)
    li = ly.layer(36, 0)
    m2 = db.Region(top.shapes(li)).merged()
    h = int(round(space / 2 / ly.dbu)) + 1
    fills = (m2.sized(h).sized(-h) - m2).merged()
    added, skipped = 0, []
    for f in fills.each():
        touch = m2.interacting(db.Region(f.sized(1)))
        if touch.count() == 1 and f.area() < int(1.0 / ly.dbu ** 2):
            top.shapes(li).insert(f); added += 1
        else:
            skipped.append(f.bbox().to_dtype(ly.dbu).center().to_s())
    ly.write(gds)
    return {"m2_notch_fills": added, "skipped": skipped}


# ---- references (KLayout CDL, netgen SPICE, negative) ---------------------------------------------------------------
def write_refs(ports, place, d):
    os.makedirs(d, exist_ok=True)
    port_list = [p for p in ports]
    lines = [f".subckt {NAME} {' '.join(port_list)}"]
    for name, cell, x, y, o, nets in place:
        pl = PRIMS.subckt_ports(cell)
        lines.append(f"X{name.lstrip('X')} " + " ".join(nets[p].lstrip("_") if not nets[p].startswith("_")
                                                         else ("vdd3" if p == "VDD" else "vss" if p == "VSS" else
                                                               nets[p].lstrip("_")) for p in pl) + f" {cell}")
    lines.append(f".ends {NAME}")
    top = "\n".join(lines) + "\n"
    hdr = f"* {NAME}: layout reference from s16_sm_decoder.sch (xschem netlist), written by layout_s16_sm_decoder.py\n"
    lib = "\n".join(open(gpath(c, "net")).read() for c in LEAVES)
    cdl = os.path.join(d, f"{NAME}.cdl")
    open(cdl, "w").write(hdr + PB.flatten_glue(top, lib))
    spice = os.path.join(d, f"{NAME}.spice")
    open(spice, "w").write(hdr + top + "".join(f"* {c}\n" + open(gpath(c, "mspice")).read().rstrip() + "\n"
                                               for c in LEAVES))
    txt = open(cdl).read()
    m = re.search(r"^([MX]\S+ .*fet\S* .*?W=)([0-9.e+-]+)(u|e-6)?", txt, re.M | re.I)
    neg = os.path.join(d, f"{NAME}_negative.cdl")
    open(neg, "w").write(txt[:m.start(2)] + f"{float(m.group(2)) * 2:g}" + txt[m.end(2):])
    return dict(cdl=cdl, spice=spice, neg=neg, neg_dev=m.group(1).split()[0], rev="working tree")


def pins_report(gds):
    """Top-level port labels on the block edges, in order: [(edge, x or y, net, layer)]"""
    import klayout.db as db
    ly = db.Layout(); ly.read(gds)
    top = ly.cell(NAME)
    box = top.bbox().to_dtype(ly.dbu)
    names = {"34": "M1", "36": "M2", "42": "M3"}
    out = []
    for (l, d) in ((34, 10), (36, 10), (42, 10)):
        li = ly.find_layer(l, d)
        if li is None:
            continue
        for sh in top.shapes(li).each():
            if not sh.is_text():
                continue
            x, y = sh.dtext.x, sh.dtext.y
            e = min((abs(y - box.bottom), "bottom"), (abs(box.top - y), "top"), (abs(x - box.left), "left"),
                    (abs(box.right - x), "right"))
            if e[0] < 1.0:
                out.append((e[1], round(x if e[1] in ("bottom", "top") else y, 2), sh.text.string, names[str(l)]))
    return sorted(out)


def main():
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    if what == "pins":
        gds = os.path.join(os.environ.get("SMD_OUT", os.path.join(MAC, "layout")), NAME + ".gds")
        for edge in ("top", "bottom", "left", "right"):
            ps = [p for p in pins_report(gds) if p[0] == edge]
            if ps:
                print(f"{edge} ({len(ps)}, west to east / south to north): " + ", ".join(f"{n} {v}" for _, v, n, _ in ps))
        return
    ports, leaves, ls = sheet()
    place, W, H, slices, rows = placement(leaves, ls)
    P = ports_of(ports, slices, W, H)
    blk = dict(name=NAME, W=W, H=H, place=place, ports=P, cost={0: (3.0, 3.0), 1: (1.0, 1.6), 2: (1.6, 1.0)},
               keepout=edge_keepout(P, W, H), port_layer=2, access_m3=True, detail=(0.0, 0.0, 80.0, H),
               post=m2_notch_fill, join={})
    print(f"{NAME}: {len(place)} cells ({len(leaves)} logic, {len(ls)} slices x 3), {W} x {H} um, "
          f"rows {[len(r) for r in rows]}", flush=True)
    refs = write_refs(ports, place, os.path.join(MAC, "netlist", "lvs"))
    B.prim_gds = gpath
    out_dir = os.environ.get("SMD_OUT", os.path.join(MAC, "layout"))   # trial builds elsewhere
    gds = os.path.join(out_dir, NAME + ".gds")
    if what in ("build", "all"):
        orig_build = PB.build
        PB.B.prim_gds = gpath
        PB.block_gds = gpath
        PB.P = PRIMS
        gds, r = orig_build(blk, out_dir)
        B.prims = PRIMS
        if r["failed"]:
            raise SystemExit(f"{NAME}: routing failed: {r['failed']}")
    if what in ("check", "all"):
        vdir = os.path.join(MAC, "verification", "sm_decoder_layout")   # own folder: check() empties it first
        import tempfile
        PB.P = types.SimpleNamespace(CACHE=tempfile.mkdtemp())          # provenance outside vdir (emptied by check)
        json.dump({c: {"gds": os.path.relpath(gpath(c), ROOT)} for c in LEAVES},
                  open(os.path.join(PB.P.CACHE, "provenance.json"), "w"), indent=1)
        PB.check(blk, gds, refs, vdir, os.path.join(out_dir, "render"))


if __name__ == "__main__":
    main()
