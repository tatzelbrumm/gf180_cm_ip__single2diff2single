#!/usr/bin/env python3
"""Slot-level routing of slot_16 (session l2-slot): every net between the blocks (s16_core, s16_bg, s16_ctrl), the
bypass capacitors, the bus resistors and the wrapper pins, on Metal1..Metal3 (scripts/l2_slot/router.py), plus the
control row's supply straps. Called by slot16_top.py; the constants (positions, pins) live there.

Terminals, by kind:
  core   a port of s16_core (Metal3 stub on the box's bottom edge): a node on the row just below the box
  bg     a port of s16_bg (stub on its top edge): a node on the channel's bottom row
  cap    a bypass capacitor's gate bar (Metal2, top edge): Via2 0.4 um below its top, node on the first row above
  ctrl   a port of s16_ctrl (stub on its left / right / top edge): a node one column / row outside the block
  pin    a wrapper pin (Metal3, west or east edge): a Metal3 stub as high as the pin to a column of its own
         (neighbouring pins on staggered columns), Via2, Metal2 jog to the nearest row
  rb     a slot-side pin of the bus resistors (Metal2 stub on the cell's west edge): Metal2 stub west to a column of
         its own, Metal2 jog to the nearest row
"""
import math
import os
import sys

import klayout.db as db

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import router as R  # noqa: E402
from router import um, DBU  # noqa: E402

NETS = {
    "iout1": [("core", "iout1"), ("pin", "s16_an_0_iref")],
    "iout2": [("core", "iout2"), ("pin", "s16_an_1_iref")],
    "vref_rb": [("core", "vref_rb"), ("cap", "CBR"), ("ctrl", "vref_rb")],
    "vcm_rb": [("core", "vcm_rb"), ("cap", "CBM"), ("ctrl", "vcm_rb")],
    "en5": [("ctrl", "en5"), ("core", "en5"), ("core", "bg5")],
    "en5_b": [("ctrl", "en5_b"), ("core", "en5_b"), ("bg", "bg5_b"), ("cell", "PD", "en_b")],
    "oa5": [("ctrl", "oa5"), ("core", "oa5")],
    "oa5_b": [("ctrl", "oa5_b"), ("core", "oa5_b")],
    "bs5": [("ctrl", "bs5"), ("core", "selbg")],
    "bs5_b": [("ctrl", "bs5_b"), ("core", "selbg_b")],
    "outp": [("ctrl", "outp"), ("pin", "s16_an_0_outp")],
    "outn": [("ctrl", "outn"), ("pin", "s16_an_0_outn")],
    "vinp": [("ctrl", "vinp"), ("pin", "s16_an_1_vinp")],
    "vinn": [("ctrl", "vinn"), ("pin", "s16_an_1_vinn")],
    "en_3v3": [("ctrl", "en_3v3"), ("pin", "s16_an_0_en_3v3"), ("pin", "s16_an_1_en_3v3")],
    "en_3v3_b": [("ctrl", "en_3v3_b"), ("pin", "s16_an_0_en_3v3_b"), ("pin", "s16_an_1_en_3v3_b")],
    # g2-slot slot_16.spice: Vsv0 / Vsv1: vcm to s16_an_0_vcm and s16_an_1_vref; Vsr0: vref to s16_an_0_vref
    "vcm_pad": [("ctrl", "vcm_pad"), ("pin", "s16_an_0_vcm"), ("pin", "s16_an_1_vref"), ("rb", "vcm"),
                ("cell", "PD", "vcm")],
    "vref_pad": [("ctrl", "vref_pad"), ("pin", "s16_an_0_vref"), ("rb", "vref"), ("cell", "PD", "vref")],
    "vdd3": [("strap", "vdd3"), ("cell", "DO", "g")],
    **{f"dout{k}": [("cell", "DO", f"do{k}"), ("pin", f"dig_out[{k}]")] for k in range(12)},
    "bus0": [("ctrl", "bus0"), ("rb", "bus0_i")],
    "bus1": [("ctrl", "bus1"), ("rb", "bus1_i")],
    "enable": [("ctrl", "enable"), ("pin", "enable")],
    **{f"d{k}": [("ctrl", f"d{k}"), ("pin", f"dig_in[{k}]")] for k in range(7)},
}
RB_PINS = {"bus0_i": 201.8, "bus1_i": 200.4, "vcm": 199.0, "vref": 197.6}     # slot y of the cell's slot-side pins


def route_slot(T, ly, top, core_ports, bg_ports, ctrl_ports, rep, cap_boxes, first=(), slot_cells=None):
    """T: the slot16_top module (constants). Draws into `top`; failures go to rep["failed"]."""
    hp = R.PAD / 2
    x0, y0 = 0.65, 0.45                                     # s16_core's columns and the channel's rows
    nx = int((1268.6 - x0) / R.P) + 1
    ny = int((345.0 - y0) / R.P) + 1                       # up to s16_an_0_vref (335.33)
    g = R.Grid(x0, y0, nx, ny)
    names = list(NETS)
    nid = {n: k + 1 for k, n in enumerate(names)}
    CX, CY = T.CTRL_ORIGIN
    CW, CH = T.CTRL_SIZE
    vias = []

    # ---- wrapper pins (Metal3 rectangles at the west / east edge) and which of them are terminals
    lab = ly.layer(42, 10)
    m3 = ly.layer(42, 0)
    pinbox = {}
    pin_shapes = [s.bbox() for s in top.shapes(m3).each() if s.bbox().left == 0 or s.bbox().right * DBU > 1269.0]
    for s in top.shapes(lab).each():
        if not s.is_text():
            continue
        p = db.Point(s.text.x, s.text.y)
        for bb in pin_shapes:
            if bb.contains(p):
                pinbox[s.text_string] = bb
    want = {t[1] for ts in NETS.values() for t in ts if t[0] == "pin"}
    cellpins = {}                     # (cell key, pin) -> bar (db.Box, slot frame), from the cells' Metal2 labels
    for key, (c, (cx0, cy0)) in (slot_cells or {}).items():
        draw = db.Region(c.begin_shapes_rec(ly.layer(36, 0))).merged()
        for it in c.begin_shapes_rec(ly.layer(36, 10)):
            if it.shape().is_text():
                tx = it.shape().text.transformed(it.trans())
                hit = [q for q in draw.each() if q.inside(db.Point(tx.x, tx.y))]
                cellpins[(key, tx.string)] = hit[0].bbox().moved(um(cx0), um(cy0))
    missing = want - set(pinbox)
    assert not missing, missing

    # ---- supply straps of the control row (fixed metal, not routed): vdd3 east to its Metal5 pin, vss up to the
    # Metal4 spine, vdd5 up to the Metal5 drop from the vdd_5v0 pin
    sup = {2: db.Region()}
    e, yv3 = ctrl_ports["vdd3"]
    yv3 += CY
    vdd3_strap = db.Region(db.Box(um(CX + CW), um(yv3 - hp), um(1266.3), um(yv3 + hp)))   # routed net vdd3
    vias += [("V3", 1265.9, yv3), ("V4", 1265.9, yv3)]
    top.shapes(ly.layer(46, 0)).insert(db.Box(um(1265.5), um(yv3 - 0.4), um(1266.3), um(yv3 + 0.4)))
    top.shapes(ly.layer(81, 0)).insert(db.Box(um(1265.3), um(yv3 - 0.6), um(1270.5), um(yv3 + 0.6)))
    ytop = CY + CH
    for n in ("vss", "vdd5"):
        x = CX + ctrl_ports[n]
        sup[2].insert(db.Box(um(x - hp), um(ytop - 0.1), um(x + hp), um(ytop + 0.55)))
        vias.append(("V3", x, ytop + 0.3))
        if n == "vss":
            top.shapes(ly.layer(46, 0)).insert(db.Box(um(x - 0.5), um(ytop + 0.0), um(x + 0.5), um(T.SPINE[1] + 1.0)))
        else:
            vias.append(("V4", x, ytop + 0.3))
            top.shapes(ly.layer(46, 0)).insert(db.Box(um(x - 0.35), um(ytop - 0.05), um(x + 0.35), um(ytop + 0.65)))
            m5 = db.Region(db.Box(um(T.VDD_M5[0]), um(ytop - 0.3), um(T.VDD_M5[1]), um(T.CHANNEL_VDD_Y)))
            m5 += db.Region(db.Box(um(min(x - 0.6, T.VDD_M5[0])), um(ytop - 0.3), um(max(x + 0.6, T.VDD_M5[1])),
                                   um(ytop + 0.9)))          # Metal5 from the port east to the drop
            top.shapes(ly.layer(81, 0)).insert(m5.merged())
    top.shapes(m3).insert(sup[2].merged())

    # ---- obstacles
    term_cut = {1: db.Region(), 2: db.Region()}             # terminal shapes taken out of the obstacles
    for net, ts in NETS.items():
        for t in ts:
            kind, p, pin = t[0], t[1], (t[2] if len(t) > 2 else None)
            if kind == "core":
                xc = T.BOX[0] + core_ports[p]
                term_cut[2].insert(db.Box(um(xc - hp), um(T.BOX[1]), um(xc + hp), um(T.BOX[1] + 0.35 + hp)))
            elif kind == "bg":
                xb = T.BG_X + bg_ports[p]
                term_cut[2].insert(db.Box(um(xb - hp), um(T.BG_Y + T.BG_H - 0.35 - hp), um(xb + hp),
                                          um(T.BG_Y + T.BG_H)))
            elif kind == "pin":
                term_cut[2].insert(pinbox[p])
    for L, (ll, dd) in ((0, (34, 0)), (1, (36, 0)), (2, (42, 0))):
        obs = db.Region(top.begin_shapes_rec(ly.layer(ll, dd))).merged()
        if L in term_cut:
            obs -= term_cut[L]
        g.block_region(L, obs, -1)
        g.block_box(L, T.BOX[0], T.BOX[1] + 0.6, T.BOX[2], T.BOX[3], -1)
        g.block_box(L, T.BG_X, T.BG_Y, T.BG_X + T.BG_W, T.BG_Y + T.BG_H - 0.6, -1)
        g.block_box(L, *T.ALOISIUS, -1)
        for (cx0, cy0, cx1, cy1) in cap_boxes:
            g.block_box(L, cx0, cy0, cx1, cy1 - 0.6, -1)
        g.block_box(L, CX, CY, CX + CW, CY + CH, -1)
        g.block_box(L, T.RBUS_T[0], T.RBUS_T[1] - 15.4, T.RBUS_T[0] + 55.4, T.RBUS_T[1], -1)

    # ---- terminals
    def commit(net, L, reg):
        g.commit(L, nid[net], reg)

    def clusters(items):
        """rank of each pin within its run of neighbours (< 3 um apart), for the staggered stub columns"""
        out, prev, r = {}, None, 0
        for n, y in sorted(items, key=lambda t: t[1]):
            r = r + 1 if prev is not None and y - prev < 3.0 else 0
            out[n] = r
            prev = y
        return out

    pins_used = [(p, (pinbox[p].bottom + pinbox[p].top) / 2 * DBU) for p in want]
    west = clusters([(p, y) for p, y in pins_used if pinbox[p].left == 0])
    east = clusters([(p, y) for p, y in pins_used if pinbox[p].left > 0])
    rbr = clusters(list(RB_PINS.items()))
    terms = {n: [] for n in names}
    for net, ts in NETS.items():
        for t in ts:
            kind, p, pin = t[0], t[1], (t[2] if len(t) > 2 else None)
            if kind == "core":
                xc = T.BOX[0] + core_ports[p]
                i, j = g.ci(xc), g.cj(T.BOX[1] - 0.35)
                assert abs(g.x(i) - xc) < 1e-6, (net, p)
                commit(net, 2, db.Region(db.Box(um(xc - hp), um(g.y(j) - hp), um(xc + hp), um(T.BOX[1]))))
                terms[net].append((2, i, j))
            elif kind == "bg":
                xb = T.BG_X + bg_ports[p]
                i, j = g.ci(xb), g.cj(T.BG_Y + T.BG_H + 0.35)
                assert abs(g.x(i) - xb) < 1e-6, (net, p)
                commit(net, 2, db.Region(db.Box(um(xb - hp), um(T.BG_Y + T.BG_H), um(xb + hp), um(g.y(j) + hp))))
                terms[net].append((2, i, j))
            elif kind == "cap":
                _, (cx, cy), _, px = T.CAPS[p]
                xp, yt = cx + px, cy + T.CAP_H[p]
                i = g.ci(xp)
                j = int((yt - g.y0) / R.P + 1e-9) + 1
                ya = yt - 0.4
                commit(net, 2, db.Region(db.Box(um(xp - hp), um(ya - hp), um(xp + hp), um(g.y(j) + hp))))
                vias.append(("V2", xp, ya))
                terms[net].append((2, i, j))
            elif kind == "ctrl":
                v = ctrl_ports[p]
                if isinstance(v, (list, tuple)):
                    e, c = v
                    y = CY + c
                    j = g.cj(y)
                    assert abs(g.y(j) - y) < 1e-6, (net, p, y)
                    if e == "left":
                        i = g.ci(CX)
                        while g.x(i) > CX - 0.3:
                            i -= 1
                        reg = db.Box(um(g.x(i)), um(y - hp), um(CX), um(y + hp))
                    else:
                        i = g.ci(CX + CW)
                        while g.x(i) < CX + CW + 0.3:
                            i += 1
                        reg = db.Box(um(CX + CW), um(y - hp), um(g.x(i)), um(y + hp))
                else:
                    x = CX + v
                    i = g.ci(x)
                    assert abs(g.x(i) - x) < 1e-6, (net, p, x)
                    j = g.cj(CY + CH)
                    while g.y(j) < CY + CH + 0.3:
                        j += 1
                    reg = db.Box(um(x - hp), um(CY + CH), um(x + hp), um(g.y(j)))
                # the node one step outside the block lies in the block's blocking halo: open it and the step
                # toward the outside for this net (its stub at the block edge is this net's own metal)
                g.node[2, i, j] = 0
                if not isinstance(v, (list, tuple)):
                    g.ve[2, i, j] = 0
                elif e == "left":
                    g.he[2, i - 1, j] = 0
                else:
                    g.he[2, i, j] = 0
                commit(net, 2, db.Region(reg))
                terms[net].append((2, i, j))
            elif kind == "pin":
                bb = pinbox[p]
                yb5 = math.ceil(bb.bottom * DBU / 0.005 - 1e-6) * 0.005      # the stub inside the pin's height, on
                yt5 = math.floor(bb.top * DBU / 0.005 + 1e-6) * 0.005        # the 5 nm grid
                yp = round((yb5 + yt5) / 2 / 0.005) * 0.005
                commit(net, 2, db.Region(bb))                                 # the pin itself is this net's metal
                if bb.left == 0:
                    i = g.ci(bb.right * DBU) + 3 + 2 * west[p]
                    xa, xb = bb.right * DBU, g.x(i) + 0.19
                else:
                    i = g.ci(bb.left * DBU) - 3 - 2 * east[p]
                    xa, xb = g.x(i) - 0.19, bb.left * DBU
                x = g.x(i)
                j = g.cj(yp)
                commit(net, 2, db.Region(db.Box(um(xa), um(yb5), um(xb), um(yt5))))
                m2 = db.Region(db.Box(um(x - 0.19), um(yp - 0.19), um(x + 0.19), um(yp + 0.19)))
                m2 += db.Region(db.Box(um(x - 0.15), um(min(yp, g.y(j)) - 0.15), um(x + 0.15),
                                       um(max(yp, g.y(j)) + 0.15)))
                commit(net, 1, m2.merged())
                vias.append(("V2", x, yp))
                for jj in (j - 1, j, j + 1):  # no router Via2 within the via space of the access via
                    if 0 <= jj < ny and abs(g.y(jj) - yp) < 0.52 + 1e-6:
                        g.node[2, i, jj] = -1
                terms[net].append((1, i, j))
            elif kind == "strap":
                commit(net, 2, vdd3_strap)
                i, j = g.ci(1250.0), g.cj(yv3)
                assert abs(g.y(j) - yv3) < 1e-6
                terms[net].append((2, i, j))
            elif kind == "cell":
                bars = sorted([k2 for k2 in cellpins if k2[0] == p], key=lambda k2: cellpins[k2].bottom)
                rank = bars.index((p, pin))
                bb = cellpins[(p, pin)]
                i = g.ci(bb.left * DBU + 0.7)
                while g.x(i) < bb.left * DBU + 0.6:
                    i += 1
                i += rank                                     # one column per bar of the cell
                x = g.x(i)
                yc = round((bb.bottom + bb.top) / 2 * DBU / 0.005) * 0.005
                j = g.cj(yc)
                vias.append(("V2", x, yc))
                commit(net, 2, db.Region(db.Box(um(x - hp), um(min(yc, g.y(j)) - hp), um(x + hp),
                                                um(max(yc, g.y(j)) + hp))))
                terms[net].append((2, i, j))
            elif kind == "rb":
                yp = RB_PINS[p]
                i = g.ci(T.RBUS_T[0]) - 3 - 2 * rbr[p]
                x = g.x(i)
                j = g.cj(yp)
                m2 = db.Region(db.Box(um(x - 0.19), um(yp - 0.19), um(T.RBUS_T[0]), um(yp + 0.19)))
                m2 += db.Region(db.Box(um(x - 0.15), um(min(yp, g.y(j)) - 0.15), um(x + 0.15),
                                       um(max(yp, g.y(j)) + 0.15)))
                commit(net, 1, m2.merged())
                terms[net].append((1, i, j))

    # ---- routing: longest first (or the previous attempt's failures first)
    def span(n):
        t = terms[n]
        return max(abs(a[1] - b[1]) + abs(a[2] - b[2]) for a in t for b in t)
    order = sorted(names, key=lambda n: -span(n))
    order = [n for n in first if n in names] + [n for n in order if n not in first]
    for n in order:
        tl = list(terms[n])
        tree = {tl[0]}
        rest = tl[1:]
        while rest:
            rest.sort(key=lambda t: min(abs(t[1] - s[1]) + abs(t[2] - s[2]) for s in tree))
            t = rest.pop(0)
            p = g.route(nid[n], {t}, tree, max_exp=4000000)
            if p is None:
                rep["failed"].append(n)
                continue
            regs, pv = g.path_geometry(p)
            for L in regs:
                if not regs[L].is_empty():
                    g.commit(L, nid[n], regs[L])
            vias += pv
            tree |= set(p)
    for Lr, (ll, dd) in ((0, (34, 0)), (1, (36, 0)), (2, (42, 0))):
        out = db.Region()
        for n, reg in g.shapes[Lr].items():
            out += reg.merged().sized(um(0.15)).sized(-um(0.15)) | reg
        top.shapes(ly.layer(ll, dd)).insert(out.merged())
    gds = dict(R.GDS, V4=(41, 0))
    for kind, x, y in set(vias):
        top.shapes(ly.layer(*gds[kind])).insert(db.Box(um(x - 0.13), um(y - 0.13), um(x + 0.13), um(y + 0.13)))
    rep["slot_nets"] = {n: len(terms[n]) for n in names}
