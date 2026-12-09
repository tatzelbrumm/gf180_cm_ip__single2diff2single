#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""gf180mcu_IOPadSingle2Diff: the wide input pad (155 x 350 um) with the whole amplifier (session l2-input-pad).

Base: macros/gf180_cm_io/layout/gf180_cm_io__asig_in_w4_4.gds.gz (g1-pad-devices), with the clamp gate ties of
s2d_pad_in (build_pad_in.py). Floorplan: docs/migration/l2-input-pad/FLOORPLAN.md section 0. Pad-local um.

  EL (x -38.85..-2.43): pmos_unit_array4_g53 (A1 A2 F1 F2) with deg_r4_ab in its channel; sinks below it;
       capl_pair (mirrored) at the bottom; a 4-track Metal2 corridor c1..c4 between the array and the pad edge.
  EH (x 81..113.85): from the bottom nen_s2d_pad, nsw_s2d_pad, pmos_s2d_pd_switches, pmos_s2d_bias_tails,
       nmirror_tree_s2d_pad (turned 90 degrees), ncasc_s2d_pad, pmos_unit_array2_g50 (M1 M2) with deg_r2_ab, and
       pmos_s2d_ip upright beside the array; a Metal2 corridor between the cells and the pad edge (x 75.69 + 0.66 k).
  D0: rtie_pair (gate ties, as in s2d_pad_in). D1: pmos_s2d_loads, pmos_s2d_load_cascodes.
Crossings between EL, the pad part and EH: Metal3 wires in the 1 um gaps between the pad's rail bands; ana crosses the
pad's left edge on Metal2 at y 337. Core-side pins (Metal2 to the core edge y = 350): vref at the top of EL; outp,
outn, vcm, iref, en_3v3, en_3v3_b at the top of EH.

usage: build_pad_wide.py [out.gds.gz] [--place-only] [--sink <gds>]
(--sink: another form of the sink group S, e.g. the earlier stand-in layout/klayout/prims/nsink_s2d_9x2.gds)
"""
import json
import os
import sys

import klayout.db as kdb

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import l2lib as L  # noqa: E402
import l2route as R  # noqa: E402
import build_pad_in  # noqa: E402
from l2route import Inst, Router, Corridor, PITCH, HW  # noqa: E402

ROOT = L.ROOT
P = os.path.join(ROOT, "macros/l1_pmos_primitives/layout")
N = os.path.join(ROOT, "macros/nmos_primitives/layout/gds")
PS = os.path.join(ROOT, "macros/passives/layout/gds")
OWN = os.path.join(ROOT, "macros/gf180mcu_IOPadSingle2Diff/layout/klayout/prims")
# the wide pad with its VSS tap ring widened to the full 155 um (make_pad_lohi.py 4 4; owner's rule of 03:20); the
# 75 um part keeps the coordinates of g1-pad-devices' gf180_cm_io__asig_in_w4_4
PAD = os.path.join(ROOT, "macros/gf180mcu_IOPadSingle2Diff/layout/klayout/gf180_cm_io__asig_in_wr4_4.gds.gz")
PAD_CELL = "gf180_cm_io__asig_in_wr4_4"
ABUT = (-40.0, 0.0, 115.0, 350.0)      # abutment box of the wide pad (4 + 4 fill10 stripes)
SINK_DEFAULT = os.path.join(N, "nsink_s2d_el.gds")      # l1-nmos-arrays' narrow form for strip EL (migration fdb93f9)

# Metal3 gap wires (centre y) between the rail bands, free over the whole 155 um (FLOORPLAN.md 0.1)
GAP = {"vcm": 205.5, "vbp": 293.5,
       "vbpc": 309.5, "vcmfb": 325.5, "voutn": 333.5, "voutp": 341.5}
BAND = {"voutp": 69.30, "voutn": 68.64}       # bottom band y 66..69.5: capl_pair's outputs
BAND_FREE = [67.98, 67.32, 66.66, 66.0]        # further wires in that band
GAPS_LOW = [197.5, 133.5, 125.5, 117.5]        # full-width gaps below the 4-unit array (EL) and below IP (EH)
# supply bands (Metal3), from the pad's labels: y ranges
DVDD_BANDS = [(118, 125), (134, 149), (150, 165), (166, 181), (182, 197), (206, 213), (214, 229), (262, 269),
              (270, 277), (278, 285), (294, 301), (334, 341)]
DVSS_BANDS = [(70, 85), (86, 101), (102, 117), (126, 133), (198, 205), (230, 245), (286, 293), (302, 309),
              (326, 333), (342, 348.39)]

# unit assignment, 4-unit array (order u2 u0 | u1 u3): A1 = u0, A2 = u1, F2 = u2, F1 = u3; (gp, gn, x, y)
UNIT4 = {"u0": ("ana", "vref", "x", "y"), "u1": ("ana", "vref", "x", "y"),
         "u2": ("voutn", "vcm", "x", "y"), "u3": ("vcm", "voutp", "x", "y")}
# 2-unit array (order u0 | u1): M1 = u0, M2 = u1
UNIT2 = {"u0": ("voutp", "vcm", "xc", "yc"), "u1": ("voutn", "vcm", "xc", "yc")}


def band_y(net, lo, hi):
    """A y inside a supply band of `net` within [lo, hi] (0.6 um from the band edges), or None."""
    for a, b in (DVDD_BANDS if net == "DVDD" else DVSS_BANDS):
        a2, b2 = max(a + 0.6, lo), min(b - 0.6, hi)
        if a2 <= b2:
            return round((a2 + b2) / 2, 3)
    return None


class Wide:
    def __init__(self, sink_gds):
        self.b = L.Builder("gf180mcu_IOPadSingle2Diff")
        self.r = Router(self.b)
        self.sink_gds = sink_gds
        self.i = {}

    # ---------------------------------------------------------------- helpers
    def chan_pin(self, net, inst, pnet, edge, y_t):
        """Metal2 stub from an N/S pin to the channel track y_t, Via1 there. Returns the pin x list."""
        xs = []
        for px, py in inst.pin(pnet, edge):
            # from the label point: some cells' pin lines stop short of the edge (pmos_s2d_pd_switches)
            self.r.wire("m2", net, px, py, px, y_t)
            self.r.via(net, px, y_t, "m1", "m2")
            xs.append(px)
        return xs

    def bus_west(self, net, inst, pnet, x_to, which=0, y=None):
        """West bus of an NMOS cell (or a west pin) to a corridor track at x_to: Metal2 out of the cell, Via1,
        Metal1 west to x_to, Via1 onto the corridor's Metal2. Returns the bus y."""
        if y is None:
            y = inst.buses(pnet)[which]
        xe = inst.x - 0.45
        self.r.box("m2", net, xe - HW, y - HW, inst.x + 0.5, y + HW)
        self.r.via(net, xe, y, "m1", "m2")
        self.r.wire("m1", net, x_to, y, xe, y)
        self.r.via(net, x_to, y, "m1", "m2")
        return y

    def ring_tap(self, inst, net, side, y=None, x_ring=None):
        """Supply tap of a cell's guard ring: Metal1 stub from the ring outwards (side 'W' or 'E') to 0.6 um outside
        the outline, Via1 + Via2 up to a band of the supply net there."""
        lo, hi = inst.y + 1.5, inst.y1 - 1.5
        yb = y if y is not None else band_y(net, lo, hi)
        if yb is None:
            raise RuntimeError(f"no {net} band over {inst.name} ({lo:.1f}..{hi:.1f})")
        if side == "W":
            xr = x_ring if x_ring is not None else inst.x + 0.82
            xo = inst.x - 0.45      # 0.35 um from the widened tap ring's Metal1 at the low-x cell edge (x -39.59)
        else:
            xr = x_ring if x_ring is not None else inst.x1 - 0.82
            xo = inst.x1 + 0.6
        self.r.wire("m1", net, xo, yb, xr, yb)
        self.r.via(net, xo, yb, "m1", "m3")
        return yb

    def m2_tap(self, net, x, y):
        """Via2 from a Metal2 line (e.g. an array's vdd or vbp line) to the Metal3 above at (x, y)."""
        self.r.via(net, x, y, "m2", "m3")

    def gap_wire(self, net, y, x1, x2):
        self.r.wire("m3", net, x1, y, x2, y)

    # ---------------------------------------------------------------- build
    def build(self, place_only=False):
        b, r = self.b, self.r
        # pad with gate ties (labels lifted, PAD renamed pad, internal labels dropped)
        info = build_pad_in.build(b, pad_gds=PAD, pad_cell=PAD_CELL, ana_riser=False,
                                  drop=("ana", "IP_IN"))
        for li in b.layout.layer_indexes():
            sh = b.cell.shapes(li)
            for s in list(sh.each(kdb.Shapes.STexts)):
                if s.text_string == "PAD":
                    t = s.text
                    t.string = "pad"
                    sh.replace(s, t)

        # ---------------- EL
        i = self.i
        i["arr4"] = arr4 = Inst(b, "arr4", os.path.join(OWN, "pmos_unit_array4_g53.gds"), -38.85, 207.22)
        a4 = json.load(open(os.path.join(OWN, "pmos_unit_array4_g53.json")))
        ch = a4["channel"]
        rj4 = json.load(open(os.path.join(PS, "deg_r4_ab.json")))
        rw, rh = rj4["size_um"]
        i["res4"] = res4 = Inst(b, "res4", os.path.join(PS, "deg_r4_ab.gds"),
                                arr4.x + ch[0] + (ch[2] - ch[0] - rw) / 2, arr4.y + ch[1] + (ch[3] - ch[1] - rh) / 2,
                                isosub=True)
        sink_h = R.read_pins(self.sink_gds)[1][1]
        i["sink"] = sink = Inst(b, "sink", self.sink_gds, -38.6, 201.62 - sink_h, isosub=True)   # top 0.6 below H_B
        assert sink.y > 88.5, sink.y
        i["capl"] = capl = Inst(b, "capl", os.path.join(PS, "capl_pair.gds"), -38.6, 72.0, mirror=True, isosub=True)
        # ---------------- EH (right-aligned)
        XN, XP = 113.4, 113.85
        def right(gds, w):
            return gds, w
        i["nen"] = nen = Inst(b, "nen", os.path.join(N, "nen_s2d_pad.gds"), XN - 32.18, 72.0, isosub=True)
        i["nsw"] = nsw = Inst(b, "nsw", os.path.join(N, "nsw_s2d_pad.gds"), XN - 29.18, 90.5, isosub=True)
        i["pdsw"] = pdsw = Inst(b, "pdsw", os.path.join(P, "pmos_s2d_pd_switches.gds"), XP - 17.38, 106.5)
        i["tails"] = tails = Inst(b, "tails", os.path.join(P, "pmos_s2d_bias_tails.gds"), XP - 26.48, 121.0)
        i["tree"] = tree = Inst(b, "tree", os.path.join(N, "nmirror_tree_s2d_pad.gds"), XN - 26.63, 146.0, rot=90,
                                isosub=True)
        i["ncasc"] = ncasc = Inst(b, "ncasc", os.path.join(N, "ncasc_s2d_pad.gds"), XN - 23.24, tree.y1 + 2.5,
                                  isosub=True)
        i["arr2"] = arr2 = Inst(b, "arr2", os.path.join(OWN, "pmos_unit_array2_g50.gds"), XP - 22.54, 211.22)
        a2 = json.load(open(os.path.join(OWN, "pmos_unit_array2_g50.json")))
        ch2 = a2["channel"]
        rj2 = json.load(open(os.path.join(OWN, "passives/layout/gds/deg_r2_ab.json")))
        rw2, rh2 = rj2["size_um"]
        i["res2"] = res2 = Inst(b, "res2", os.path.join(OWN, "passives/layout/gds/deg_r2_ab.gds"),
                                arr2.x + ch2[0] + (ch2[2] - ch2[0] - rw2) / 2,
                                arr2.y + ch2[1] + (ch2[3] - ch2[1] - rh2) / 2, isosub=True)
        i["ip"] = ip = Inst(b, "ip", os.path.join(OWN, "pmos_s2d_ip.gds"), arr2.x - 5.94, 211.22, rot=270, mirror=True)
        # ---------------- D1
        i["loads"] = loads = Inst(b, "loads", os.path.join(P, "pmos_s2d_loads.gds"), 2.5, 312.0)
        i["lcas"] = lcas = Inst(b, "lcas", os.path.join(P, "pmos_s2d_load_cascodes.gds"), 53.0, 312.0)
        assert ncasc.y1 < 205.0 - 0.3, ncasc.y1
        if place_only:
            return
        self.route_el()
        self.route_eh()
        self.route_d1()
        self.supplies()
        self.flatten_primitives()

    def flatten_primitives(self):
        """Flatten every primitive into the top cell (the pad stays a subcell). Magic reads Dualgate per cell: a
        subcell with 6 V devices but no Dualgate of its own (the unit arrays' tubs) extracts as *_03v3 (common
        rules, coordinator's message of 2026-12-01 18:09)."""
        for inst in list(self.b.cell.each_inst()):
            if not inst.cell.name.startswith("gf180_cm_io__asig_in"):
                inst.flatten()
        self.b.layout.cleanup()
        # the flattened primitives are no longer referenced: remove them, so that the GDS has one top cell and no
        # primitive cell names that could clash with other blocks' cells in the chip GDS
        ly = self.b.layout
        for c in list(ly.top_cells()):
            if c.cell_index() != self.b.cell.cell_index():
                ly.prune_cell(c.cell_index(), -1)
        # the primitives' PR boundaries (0/0) came along with the flattening: keep exactly one 0/0 shape in the top
        # cell, the abutment box of the wide pad (h-harness, 2026-12-02)
        lb = ly.layer(0, 0)
        self.b.cell.shapes(lb).clear()
        self.b.cell.shapes(lb).insert(kdb.DBox(*ABUT))

    # ---------------------------------------------------------------- unit arrays: source jogs to the resistor
    def jogs(self, arr, a_json, res, rj, units):
        r = self.r
        ch = a_json["channel"]
        cy0, cy1 = arr.y + ch[1], arr.y + ch[3]
        for side in ("top", "bot"):
            conns = []
            for u in units:
                xa = None
                for s in ("sa", "sb"):
                    for p in a_json["pins"]:
                        if p["name"] == f"{u}_{s}":
                            yy = arr.y + p["y"]
                            if (side == "top" and yy > cy1 - 0.5) or (side == "bot" and yy < cy0 + 0.5):
                                xa = arr.x + p["x"]
                rp = rj["pins"][("a" if side == "top" else "b") + u[1]]
                conns.append((u, xa, res.x + rp[1]))
            gap0, gap1 = (res.y1, cy1) if side == "top" else (cy0, res.y)
            ys = [gap0 + 0.85 + k * PITCH for k in range(len(conns))]
            assert ys[-1] + 0.85 <= gap1 + 1e-6, f"jog channel too low ({side}): {ys[-1] + 0.85} > {gap1}"
            import itertools
            best = None
            for perm in itertools.permutations(range(len(conns))):
                ok = True
                for a_, b_ in itertools.permutations(range(len(conns)), 2):
                    ti, tj = ys[perm[a_]], ys[perm[b_]]
                    if abs(conns[a_][1] - conns[b_][2]) < PITCH:
                        if (side == "top" and tj > ti - PITCH) or (side == "bot" and tj < ti + PITCH):
                            ok = False
                            break
                if ok:
                    best = perm
                    break
            assert best is not None, "no jog order"
            for k, (u, xa, xr) in enumerate(conns):
                yt = ys[best[k]]
                net = f"{arr.name}_{u}_s{side}"
                if side == "top":
                    r.wire("m2", net, xa, yt, xa, cy1 + 0.3)
                    r.wire("m2", net, xr, res.y1 - 0.3, xr, yt)
                else:
                    r.wire("m2", net, xa, cy0 - 0.3, xa, yt)
                    r.wire("m2", net, xr, yt, xr, res.y + 0.3)
                if abs(xa - xr) < 0.5:
                    r.box("m2", net, min(xa, xr) - HW, yt - HW, max(xa, xr) + HW, yt + HW)
                else:
                    r.via(net, xa, yt, "m1", "m2")
                    r.via(net, xr, yt, "m1", "m2")
                    r.wire("m1", net, xa, yt, xr, yt)

    def sink_taps(self, sink, cpos, HB, max_band=2):
        """Search: for each of x, y, xc, yc, vbn a bus (y), a corridor position and a gap (y). A bus is extended
        east on Metal2 at its y to its position, crossing the positions west of it; a position carries one Metal2
        segment per net from the bus to the gap (x and y up to their south-channel track as well). Segments at one
        position and segments crossed by an extension keep 0.66 um. At most max_band nets on the bottom band (EH's
        corridor beside nen has few tracks)."""
        import itertools
        nets = ["x", "y", "xc", "yc", "vbn"]
        buses = {n: sink.buses(n) for n in nets}
        top_ok = 202.2
        gaps = GAPS_LOW + BAND_FREE
        allowed_pos = {"x": cpos[:2], "y": cpos[:3], "xc": cpos, "yc": cpos, "vbn": cpos}
        best = None

        def seg(net, yb, gy):
            lo, hi = min(yb, gy), max(yb, gy)
            if net in ("x", "y"):
                hi = max(hi, HB[net])
            return lo, hi

        c1, c2, c3, c4 = cpos
        fixed = [("x", c2, HB["x"], 332.0), ("y", c3, HB["y"], 333.0), ("vcm", c1, GAP["vcm"], 350.0),
                 ("ana", c4, HB["ana"], 337.0)]

        def ok(assign):
            # assign: net -> (yb, pos, gy)
            segs = {n: (a[1],) + seg(n, a[0], a[2]) for n, a in assign.items()}
            for n, (p, lo, hi) in segs.items():
                for m, p2, a2, b2 in fixed:
                    if m != n and p == p2 and not (hi + PITCH <= a2 or b2 + PITCH <= lo):
                        return False
            for n, (p, lo, hi) in segs.items():
                if n not in ("x", "y") and hi > top_ok:
                    return False
            for (n1, (p1, a1, b1)), (n2, (p2, a2, b2)) in itertools.combinations(segs.items(), 2):
                if p1 == p2 and not (b1 + PITCH <= a2 or b2 + PITCH <= a1):
                    return False
            for n, a in assign.items():
                yb, p, gy = a
                for m, (p2, lo, hi) in segs.items():
                    if m != n and p2 < p and lo - PITCH < yb < hi + PITCH:
                        return False
            gy_used = [a[2] for a in assign.values()]
            if len(set(gy_used)) != len(gy_used):
                return False
            if sum(1 for g in gy_used if g in BAND_FREE) > max_band:
                return False
            return True

        def rec(k, assign):
            nonlocal best
            if best is not None:
                return
            if k == len(nets):
                best = dict(assign)
                return
            n = nets[k]
            for yb in sorted(buses[n], reverse=True):
                for p in allowed_pos[n]:
                    for gy in gaps:
                        assign[n] = (yb, p, gy)
                        if ok(assign):
                            rec(k + 1, assign)
                            if best is not None:
                                return
                        del assign[n]
        rec(0, {})
        assert best is not None, "no sink tap assignment"
        return best

    # ---------------------------------------------------------------- EL
    def route_el(self):
        r, i = self.r, self.i
        arr4, sink, capl = i["arr4"], i["sink"], i["capl"]
        self.el_band_x = {}
        a4 = json.load(open(os.path.join(OWN, "pmos_unit_array4_g53.json")))
        self.jogs(arr4, a4, i["res4"], json.load(open(os.path.join(PS, "deg_r4_ab.json"))), list(UNIT4))
        c1, c2, c3, c4 = -2.96, -2.30, -1.64, -0.98
        self.cl = dict(vref=c1, x=c2, y=c3, ana=c4)
        # top channel (north pins)
        HT = {"x": arr4.y1 + 0.85, "y": arr4.y1 + 1.51, "voutn": GAP["voutn"], "voutp": arr4.y1 + 3.16,
              "ana": arr4.y1 + 3.82, "vref": arr4.y1 + 4.48}
        assert HT["voutn"] - HT["y"] >= PITCH - 1e-6 and HT["voutp"] - HT["voutn"] >= PITCH - 1e-6, HT
        HB = {"x": arr4.y - 4.15, "y": arr4.y - 3.49, "ana": arr4.y - 2.83, "vcm": GAP["vcm"], "vref": arr4.y - 1.06}
        assert HB["vcm"] - HB["ana"] >= PITCH - 1e-6 and HB["vref"] - HB["vcm"] >= PITCH - 1e-6, HB
        pins = {}
        for u, (gp, gn, xn, yn) in UNIT4.items():
            for edge in ("N", "S"):
                for pn, net in (("gp", gp), ("gn", gn), ("x", xn), ("y", yn)):
                    try:
                        arr4.pin(f"{u}_{pn}", edge)
                    except KeyError:
                        continue
                    yt = (HT if edge == "N" else HB)[net]
                    xs = self.chan_pin(net, arr4, f"{u}_{pn}", edge, yt)
                    pins.setdefault((edge, net), []).extend(xs)
        # channel tracks to the corridor
        dest = {("N", "x"): c2, ("N", "y"): c3, ("N", "voutn"): c3, ("N", "voutp"): c2, ("N", "ana"): c4,
                ("N", "vref"): c1, ("S", "x"): c2, ("S", "y"): c3, ("S", "ana"): c4, ("S", "vcm"): c1,
                ("S", "vref"): c1}
        for (edge, net), xs in pins.items():
            yt = (HT if edge == "N" else HB)[net]
            xd = dest[(edge, net)]
            r.wire("m1", net, min(xs), yt, xd, yt)
            r.via(net, xd, yt, "m1", "m2")
        # sinks: choose per net (x, y, xc, yc, vbn) a bus of the sink cell, a corridor position below the array and a
        # Metal3 gap (all below the array, so that EH's corridor stays free beside IP); constraints in sink_taps()
        sol = self.sink_taps(sink, (c1, c2, c3, c4), HB)
        self.sink_sol = sol
        for net, (yb, pos, gy) in sol.items():
            r.box("m2", net, sink.x1 - 0.6, yb - HW, pos + HW, yb + HW)        # bus extension east
            lo, hi = min(yb, gy), max(yb, gy)
            if net in ("x", "y"):
                hi = max(hi, HB[net])
                r.via(net, pos, HB[net], "m1", "m2")
            r.wire("m2", net, pos, lo, pos, hi)
            r.via(net, pos, gy, "m2", "m3")
            if gy in BAND_FREE:
                BAND[net] = gy
            else:
                GAP[net] = gy
        # corridor above the array's south channel
        r.wire("m2", "vref", c1, HB["vref"], c1, 350.0 - HW)
        r.wire("m2", "x", c2, HB["x"], c2, HT["x"])
        r.wire("m2", "y", c3, HB["y"], c3, HT["y"])
        r.wire("m2", "ana", c4, HB["ana"], c4, 337.0)
        r.wire("m2", "voutp", c2, HT["voutp"], c2, GAP["voutp"])
        # vcm: H_B track ends at c1 under vref's corridor start -> Via1 + Via2 to its gap wire
        r.via("vcm", c1, GAP["vcm"], "m2", "m3")
        r.via("voutn", c3, GAP["voutn"], "m2", "m3")
        r.via("voutp", c2, GAP["voutp"], "m2", "m3")
        # vref pin at the top of EL
        L.label(self.b, "m2", c1, 349.75, "vref")
        # ana: Metal2 east across the pad edge at y 337, down the pad's left lane to the ana node of the
        # resistor-and-diode block (Metal2 stub x 19.73..37.975, y 292.1..309.805)
        r.wire("m2", "ana", c4, 337.0, 2.6, 337.0)
        r.wire("m2", "ana", 2.6, 337.0, 2.6, 293.35)
        r.wire("m2", "ana", 2.6, 293.35, 20.3, 293.35)
        # capl (mirrored: outputs on its south edge) straight down onto the bottom band wires
        for net in ("voutp", "voutn"):
            for px, py in capl.pin(net, "S"):
                r.wire("m2", net, px, capl.y + 0.14, px, BAND[net])
                r.via(net, px, BAND[net], "m2", "m3")
        self.el_gap_x = {"voutp": c2, "voutn": c3, "vcm": c1}
        for net, (yb, pos, gy) in sol.items():
            if gy in BAND_FREE:
                self.el_band_x[net] = pos
            else:
                self.el_gap_x[net] = pos
        self.el_band_x.update({n: capl.pin(n, "S")[0][0] for n in ("voutp", "voutn")})
        # vbp: gap wire drops onto the array's east vbp line (crosses the channel at gap y 293.5)
        xvbp = arr4.x + [p["x"] for p in a4["pins"] if p["name"] == "vbp" and p["x"] > 10][0]
        self.r.via("vbp", xvbp, GAP["vbp"], "m2", "m3")
        self.el_gap_x["vbp"] = xvbp

    # ---------------------------------------------------------------- EH
    def route_eh(self):
        r, i = self.r, self.i
        nen, nsw, pdsw, tails, tree, ncasc, arr2, ip = (i[k] for k in
                                                        ("nen", "nsw", "pdsw", "tails", "tree", "ncasc", "arr2", "ip"))
        a2 = json.load(open(os.path.join(OWN, "pmos_unit_array2_g50.json")))
        self.jogs(arr2, a2, i["res2"], json.load(open(os.path.join(OWN, "passives/layout/gds/deg_r2_ab.json"))),
                  list(UNIT2))
        xs_corr = [round(75.69 + PITCH * k, 3) for k in range(24)]
        cor = Corridor(xs_corr)
        # block corridor positions where cells reach (cell left edge - 0.53)
        for inst in i.values():
            if inst.x > 70:
                for x in xs_corr:
                    if x + HW + 0.28 > inst.x - 0.45 - HW:
                        cor.used[x].append((inst.y - 0.7, inst.y1 + 0.7, "#" + inst.name))
        taps = {}      # net -> list of y where the corridor track must reach

        def tap(net, y):
            taps.setdefault(net, []).append(y)

        # channels of the PMOS cells
        # pdsw: south pin vcm -> channel below (between nsw and pdsw); north pins -> channel above (shared with tails)
        y_pd_s = (nsw.y1 + pdsw.y) / 2
        self.chan_pin("vcm", pdsw, "vcm", "S", y_pd_s)
        hn = {"en_3v3": pdsw.y1 + 0.85, "voutp": pdsw.y1 + 1.51, "voutn": pdsw.y1 + 2.17, "vbpc": pdsw.y1 + 2.83,
              "vbn": pdsw.y1 + 3.49, "vbnc": pdsw.y1 + 4.15}
        assert hn["vbnc"] + 0.85 <= tails.y + 1e-6, (hn, tails.y)
        chan = {"vcm": [(y_pd_s, self.chan_pin("vcm", pdsw, "vcm", "S", y_pd_s) if False else
                         [p[0] for p in pdsw.pin("vcm", "S")])]}
        for net in ("en_3v3", "voutp", "voutn", "vbpc"):
            chan.setdefault(net, []).append((hn[net], self.chan_pin(net, pdsw, net, "N", hn[net])))
        for net in ("vbn", "vbnc"):
            chan.setdefault(net, []).append((hn[net], self.chan_pin(net, tails, net, "S", hn[net])))
        y_t_n = (tails.y1 + tree.y) / 2
        chan.setdefault("vbp", []).append((y_t_n, self.chan_pin("vbp", tails, "vbp", "N", y_t_n)))
        # arr2 channels
        HS = {"vcm": GAP["vcm"], "xc": GAP["vcm"] + 0.66, "yc": GAP["vcm"] + 1.32, "voutn": GAP["vcm"] + 1.98}
        assert HS["voutn"] + 0.85 <= arr2.y + 0.14 + 1e-6
        HN = {"yc": arr2.y1 + 0.85, "xc": arr2.y1 + 1.51, "vcm": arr2.y1 + 2.17, "voutp": arr2.y1 + 2.83}
        for u, (gp, gn, xn, yn) in UNIT2.items():
            for edge in ("N", "S"):
                for pn, net in (("gp", gp), ("gn", gn), ("x", xn), ("y", yn)):
                    try:
                        arr2.pin(f"{u}_{pn}", edge)
                    except KeyError:
                        continue
                    yt = (HN if edge == "N" else HS)[net]
                    chan.setdefault(net, []).append((yt, self.chan_pin(net, arr2, f"{u}_{pn}", edge, yt)))
        # tree, turned 90 degrees: its buses are vertical lines with pins on the south edge (and north)
        tree_pins = {}
        for net in ("ni", "vbp", "vbpc"):
            pts = [p for p in tree.pin(net) if tree.edge_of(*p) == "S"]
            tree_pins[net] = pts
        y_tr_s = (tails.y1 + tree.y) / 2
        # the tails' vbp channel is the same gap: put the tree's pins on separate tracks there
        ytr = {"vbp": y_t_n, "ni": y_t_n - PITCH, "vbpc": y_t_n + PITCH}
        assert ytr["ni"] - HW - 0.23 >= tails.y1 - 0.1 and ytr["vbpc"] + HW + 0.23 <= tree.y + 0.1, (ytr, tails.y1, tree.y)
        for net, pts in tree_pins.items():
            xs = []
            for px, py in pts[:1]:
                r.wire("m2", net, px, tree.y + 0.14, px, ytr[net])
                r.via(net, px, ytr[net], "m1", "m2")
                xs.append(px)
            chan.setdefault(net, []).append((ytr[net], xs))
        # NMOS buses (west side) and IP pins: collect taps (y) per net
        nmos_buses = [(nen, "en_b", "en_b"), (nen, "en_3v3", "en_3v3"),
                      (nsw, "iref", "iref"), (nsw, "ni", "ni"), (nsw, "voutp", "voutp"), (nsw, "vcm", "vcm"),
                      (nsw, "voutn", "voutn"), (nsw, "vbnc", "vbnc"), (nsw, "en_3v3", "en_3v3"),
                      (nsw, "en_3v3_b", "en_b"),
                      (ncasc, "xc", "xc"), (ncasc, "vcmfb", "vcmfb"), (ncasc, "x", "x"), (ncasc, "voutp", "voutp"),
                      (ncasc, "voutn", "voutn"), (ncasc, "y", "y"), (ncasc, "yc", "yc"), (ncasc, "vbnc", "vbnc")]
        bus_y = {}
        for inst, pn, net in nmos_buses:
            ys = inst.buses(pn)
            bus_y[(inst.name, pn)] = (ys[0], net)
            tap(net, ys[0])
        ip_pins = {n: ip.pin(n, "W") for n in ("en_b", "vss")}
        tap("en_b", ip_pins["en_b"][0][1])
        for net, lst in chan.items():
            for yt, xs in lst:
                tap(net, yt)
        # gap wires and band wires arriving in EH
        for net, y in GAP.items():
            if net in ("vcm",):
                tap(net, y)
            elif net == "vbp":
                tap(net, y)
            else:
                tap(net, y)
        for net, y in BAND.items():
            tap(net, y)
        pins_top = {"voutp": "outp", "voutn": "outn", "vcm": "vcm", "iref": "iref", "en_3v3": "en_3v3"}
        for net in pins_top:
            tap(net, 350.0 - HW)
        # allocate corridor tracks: longest spans first
        spans = {n: (min(v), max(v)) for n, v in taps.items() if n not in ("vbp",) or True}
        import copy
        base = copy.deepcopy(cor.used)
        xc_of = None
        for key in (lambda n: (spans[n][0], -spans[n][1]), lambda n: -(spans[n][1] - spans[n][0]),
                    lambda n: (-spans[n][1], spans[n][0])):
            cor.used = copy.deepcopy(base)
            try:
                xc_of = {net: cor.allocate(net, *spans[net]) for net in sorted(spans, key=key)}
                break
            except RuntimeError as e:
                print("corridor order failed:", e)
        assert xc_of is not None, "EH corridor: no allocation found"
        self.eh_x = xc_of
        for net, (lo, hi) in spans.items():
            r.wire("m2", net, xc_of[net], lo, xc_of[net], hi)
        # connect the taps
        for (iname, pn), (y, net) in bus_y.items():
            self.bus_west(net, i[iname], pn, xc_of[net], y=y)
        n_ip = ip.pin("en_b", "W")[0]
        self.bus_west("en_b", ip, "en_b", xc_of["en_b"], y=n_ip[1])
        for net, lst in chan.items():
            for yt, xs in lst:
                r.wire("m1", net, xc_of[net], yt, max(xs), yt)
                r.via(net, xc_of[net], yt, "m1", "m2")
        for net, y in list(GAP.items()) + list(BAND.items()):
            r.via(net, xc_of[net], y, "m2", "m3")
        # gap wires and band wires from EL to EH (Metal3)
        for net, y in GAP.items():
            self.gap_wire(net, y, self.el_gap_x[net] if net in self.el_gap_x else 3.0, xc_of[net])
        for net, y in BAND.items():
            self.gap_wire(net, y, self.el_band_x[net], xc_of[net])
        # vbp: the gap wire also lands on arr2's west vbp line
        xvbp2 = arr2.x + [p["x"] for p in a2["pins"] if p["name"] == "vbp" and p["x"] < 5][0]
        self.gap_wire("vbp", GAP["vbp"], xc_of["vbp"], xvbp2)
        r.via("vbp", xvbp2, GAP["vbp"], "m2", "m3")
        # core-side pins at the top of EH
        for net, lab in pins_top.items():
            L.label(self.b, "m2", xc_of[net], 349.75, lab)
        xb = cor.allocate("en_3v3_b", 349.0, 350.0 - HW)
        r.wire("m2", "en_3v3_b", xb, 349.2, xb, 350.0 - HW)
        L.label(self.b, "m2", xb, 349.75, "en_3v3_b")
        # IP gate on DVSS: Via2 from its pin to the DVSS band above
        gx, gy = ip.pin("vss", "W")[0]
        r.via("DVSS", gx + 0.6, gy, "m2", "m3")

    # ---------------------------------------------------------------- D1: loads and load cascodes
    def route_d1(self):
        r, i = self.r, self.i
        loads, lcas = i["loads"], i["lcas"]
        # loads' north pins and lcas' north pins -> channel above both (y 336.1..346.7)
        top = max(loads.y1, lcas.y1)
        H = {"dd": top + 0.85, "lp": top + 1.51, "ln": top + 2.17, "vcmfb": top + 2.83}
        for net in ("dd", "lp", "ln", "vcmfb"):
            self.chan_pin(net, loads, net, "N", H[net])
        # lcas: sources lp, dd, ln on its south edge -> channel below (y 309.75..312): track per net, then up
        # beside the cell (east side) to the channel above
        ys = {"lp": lcas.y - 0.6, "dd": lcas.y - 1.26, "ln": lcas.y - 1.92}
        xside = {"lp": lcas.x1 + 0.6, "dd": lcas.x1 + 1.26, "ln": lcas.x1 + 1.92}
        for net in ("lp", "dd", "ln"):
            for px, py in lcas.pin(net, "S"):
                r.wire("m2", net, px, lcas.y + 0.14, px, ys[net])
                r.via(net, px, ys[net], "m1", "m2")
                r.wire("m1", net, px, ys[net], xside[net], ys[net])
            r.via(net, xside[net], ys[net], "m1", "m2")
            r.wire("m2", net, xside[net], ys[net], xside[net], H[net])
            r.via(net, xside[net], H[net], "m1", "m2")
            xs = [p[0] for p in loads.pin(net, "N")]
            r.wire("m1", net, min(xs), H[net], xside[net], H[net])
        # lcas north pins: voutp, voutn -> Via2 onto the gap wires that pass over D1; vcmfb -> track H; vbpc -> gap 309.5
        Hc = {"voutn": GAP["voutn"], "voutp": GAP["voutp"]}
        for net in ("voutp", "voutn"):
            for px, py in lcas.pin(net, "N"):
                r.wire("m2", net, px, lcas.y1 - 0.14, px, Hc[net])
                r.via(net, px, Hc[net], "m2", "m3")
        for px, py in lcas.pin("vcmfb", "N"):
            r.wire("m2", "vcmfb", px, lcas.y1 - 0.14, px, H["vcmfb"])
            r.via("vcmfb", px, H["vcmfb"], "m1", "m2")
            xs = [p[0] for p in loads.pin("vcmfb", "N")]
            r.wire("m1", "vcmfb", min(xs), H["vcmfb"], px, H["vcmfb"])
        # vcmfb to its gap wire (y 325.5): down east of lcas at x 71.0
        xv = 70.96
        r.wire("m1", "vcmfb", lcas.pin("vcmfb", "N")[0][0], H["vcmfb"], xv, H["vcmfb"])
        r.via("vcmfb", xv, H["vcmfb"], "m1", "m2")
        r.wire("m2", "vcmfb", xv, H["vcmfb"], xv, GAP["vcmfb"])
        r.via("vcmfb", xv, GAP["vcmfb"], "m2", "m3")
        self.gap_wire("vcmfb", GAP["vcmfb"], xv, self.eh_x["vcmfb"])
        # vbpc: lcas' gate pin (north edge) -> east side down to the gap wire at 309.5
        px, py = lcas.pin("vbpc", "N")[0]
        yv = H["vcmfb"] + PITCH
        r.wire("m2", "vbpc", px, lcas.y1 - 0.14, px, yv)
        r.via("vbpc", px, yv, "m1", "m2")
        xv2 = 71.62
        r.wire("m1", "vbpc", px, yv, xv2, yv)
        r.via("vbpc", xv2, yv, "m1", "m2")
        r.wire("m2", "vbpc", xv2, yv, xv2, GAP["vbpc"])
        r.via("vbpc", xv2, GAP["vbpc"], "m2", "m3")
        # the gap wires of voutp / voutn / vbpc / vcm / x / y ... already span EL..EH (route_eh)

    # ---------------------------------------------------------------- supplies
    def supplies(self):
        i, r = self.i, self.r
        # EL: NMOS / passive rings to DVSS on their west side; array vdd lines to DVDD
        self.ring_tap(i["sink"], "DVSS", "W")
        self.ring_tap(i["capl"], "DVSS", "W")
        a4 = json.load(open(os.path.join(OWN, "pmos_unit_array4_g53.json")))
        for p in a4["pins"]:
            if p["name"] == "vdd":
                self.m2_tap("DVDD", i["arr4"].x + p["x"], 265.5)
                self.m2_tap("DVDD", i["arr4"].x + p["x"], 273.5)
        rj4 = json.load(open(os.path.join(PS, "deg_r4_ab.json")))
        vx, vy = rj4["pins"]["vss"][1], rj4["pins"]["vss"][2]
        res4 = i["res4"]
        self.r.via("DVSS", res4.x + vx, band_y("DVSS", res4.y + 2, res4.y1 - 2) or 289.5, "m1", "m3")
        # EH: NMOS rings (east side), PMOS rings (east side), array vdd line
        for k in ("nen", "nsw", "ncasc"):
            self.ring_tap(i[k], "DVSS", "E")
        # tails: west (corridor) side; on the east side the stub would touch the widened VSS tap ring at x 114.59
        self.ring_tap(i["tails"], "DVDD", "W", x_ring=i["tails"].x + 1.19)
        # pd switches: no DVDD band over them -> Metal1 strap from their ring's east side up to the tails' ring
        # east ring sides of both cells (x1 - 1.20; BPC's drain strip is at x1 - 2.4); the pd switches' east side
        # ends 6.3 um above their bottom, the tails' bottom side starts 1.55 um above theirs
        xr = i["pdsw"].x1 - 1.20
        r.wire("m1", "DVDD", xr, i["pdsw"].y + 5.0, xr, i["tails"].y + 2.0)
        a2 = json.load(open(os.path.join(OWN, "pmos_unit_array2_g50.json")))
        for p in a2["pins"]:
            if p["name"] == "vdd":
                self.m2_tap("DVDD", i["arr2"].x + p["x"], 265.5)
                self.m2_tap("DVDD", i["arr2"].x + p["x"], 273.5)
        res2 = i["res2"]
        rj2 = json.load(open(os.path.join(OWN, "passives/layout/gds/deg_r2_ab.json")))
        self.r.via("DVSS", res2.x + rj2["pins"]["vss"][1], 289.5, "m1", "m3")
        tree = i["tree"]
        # tree (turned): its ring's east side; no DVSS band over it -> join to ncasc's ring above with Metal1
        xr = tree.x1 - 0.82
        r.wire("m1", "DVSS", xr, tree.y1 - 0.82, xr, i["ncasc"].y + 0.82)
        ip = i["ip"]
        self.ring_tap(ip, "DVDD", "E", y=band_y("DVDD", ip.y + 2, ip.y1 - 2), x_ring=ip.x1 - 1.19)
        # ncasc vdd bus (CYC drain) -> Via2 to the DVDD band over it
        yb = i["ncasc"].buses("vdd")[0]
        self.r.via("DVDD", i["ncasc"].x1 - 3.0, yb, "m2", "m3")
        # D1
        loads, lcas = i["loads"], i["lcas"]
        self.ring_tap(loads, "DVDD", "E", y=338.0 if False else band_y("DVDD", loads.y + 1.5, loads.y1 - 1.5),
                      x_ring=loads.x1 - 1.19)
        # load cascodes: no DVDD band over them -> Metal1 strap from their ring's west side to the loads' east side
        ys_ = lcas.y + lcas.h / 2
        r.wire("m1", "DVDD", loads.x1 - 1.19, ys_, lcas.x + 1.19, ys_)


def main():
    args = [a for a in sys.argv[1:]]
    place_only = "--place-only" in args
    sink = SINK_DEFAULT
    if "--sink" in args:
        sink = args[args.index("--sink") + 1]
        args.remove("--sink")
        args.remove(sink)
    args = [a for a in args if not a.startswith("--")]
    out = args[0] if args else os.path.join(ROOT, "macros/gf180mcu_IOPadSingle2Diff/layout/klayout/gf180mcu_IOPadSingle2Diff.gds.gz")
    w = Wide(sink)
    w.build(place_only=place_only)
    errs = w.r.check()
    for e in errs[:40]:
        print("CHECK:", e)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    w.b.write(out)
    print(f"wrote {out}; {len(errs)} spacing-check findings")
    return 0


if __name__ == "__main__":
    sys.exit(main())
