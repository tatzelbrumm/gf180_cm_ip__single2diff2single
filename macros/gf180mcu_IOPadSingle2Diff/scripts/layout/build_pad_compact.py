#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""UNFINISHED, NOT THE DELIVERED LAYOUT. gf180mcu_IOPadSingle2Diff compacted to 4 fill10 stripes on the low side and 3
on the high side (145 x 350 um), session l2-input-pad, stretto / compaction pass (owner, L2_integration_TASK
"Finalizing the layouts").

State 2026-12-02: placement complete (`--place-only` runs); routing stops in the high strip's corridor allocation.
Beside the bias tails and the fold cascodes, both about 22.5 um wide in the 28 um strip, the corridor has 7 tracks
and 9 nets must pass. Ways out are listed in docs/migration/l2-input-pad/FLOORPLAN.md section 0.4. The delivered
layout is build_pad_wide.py (155 um).

Base pad: layout/klayout/gf180_cm_io__asig_in_wr4_3.gds.gz (make_pad_lohi.py 4 3: the 75 um gutted pad with 4 + 3
rails-only stripes, VSS tap ring widened to the full width). Pad-local um. Changes against build_pad_wide.py (155 um):

  EL (x -38.85..-2.43): unchanged (4-unit array with deg_r4_ab, sink nsink_s2d_el, capl_pair, corridor c1..c4).
  EH (high strip, x 75.9..104.2): the cells are left-aligned at x 75.9 (2 um from the pad's COMP at 73.91) and the
       Metal2 corridor runs EAST of them, up to x 104.03 (the widened ring is at 104.535..105):
       bias tails (turned 270 degrees, mirrored: vbn / vbnc face the corridor, vbp hops on the pad side), fold
       cascodes, the switch cell nsw (turned 90 degrees), pd switches.
  arr2 (2-unit array, M1 M2, with deg_r2_ab) STRADDLES the pad's right edge at x 68.5..91.04: its full-height Metal2
       gap (x 71.55..76.54) holds the pad's DVDD / DVSS rail straps (Metal2 x 72.1..74.1); IP abuts it on the left.
  D0 (pad part above the stubs): the gate tree (turned 90 degrees) in the left half, the enable cell nen (turned 90
       degrees) and the clamp gate ties rtie_pair (moved) in the right half. Their bus lines run vertically, and the
       Metal3 gap wires over D0 (y 229.5 ni, 245.5 vbp, 253.5 en_b, 261.5 en_3v3) drop onto them with Via2.
  D1: loads unchanged; load cascodes moved 5 um left (x 48) to free a riser lane for vcmfb / vbpc beside arr2.

usage: build_pad_compact.py [out.gds.gz] [--place-only]
"""
import json
import os
import sys

import klayout.db as kdb

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import l2lib as L  # noqa: E402
import build_pad_in  # noqa: E402
import build_pad_wide as BW  # noqa: E402
from build_pad_wide import GAP, BAND, OWN, P, N, band_y, UNIT2  # noqa: E402
from l2route import Inst, Corridor, PITCH, HW  # noqa: E402

ROOT = L.ROOT
PAD = os.path.join(ROOT, "macros/gf180mcu_IOPadSingle2Diff/layout/klayout/gf180_cm_io__asig_in_wr4_3.gds.gz")
PAD_CELL = "gf180_cm_io__asig_in_wr4_3"
XL = 75.9                  # EH cells' left edge (below y 209.75)
X_HOP = 75.2               # Metal2 hop lane between the pad (Metal2 to x 74.01) and the EH cells
XS = [round(104.03 - PITCH * k, 3) for k in range(43)]       # EH corridor, east first
NCASC_ONLY = ("x", "y")         # bottom band wires that end at ncasc's south pins (xc, yc continue to arr2)
GAP_D0 = {"ni": 229.5, "vbp": 245.5, "en_b": 253.5, "en_3v3": 261.5}
ARR2_X, ARR2_Y = 68.5, 216.1
RTIE_AT = (39.3, 214.0)


class Compact(BW.Wide):
    # ---------------------------------------------------------------- helpers
    def ring_x(self, inst, side, y):
        """x centre of the cell's outermost Metal1 strip on `side` at height y (its guard ring there)."""
        ly = self.b.layout
        li = ly.layer(34, 0)
        r = kdb.Region(inst.cell.begin_shapes_rec(li)).transformed(inst.t.to_itrans(ly.dbu))
        u = 1.0 / ly.dbu
        line = kdb.Region(kdb.Box(int(inst.x * u) - 10, int((y - 0.01) * u), int(inst.x1 * u) + 10, int((y + 0.01) * u)))
        hits = sorted((p.bbox().left * ly.dbu, p.bbox().right * ly.dbu) for p in (r & line).merged().each())
        if not hits:
            raise RuntimeError(f"{inst.name}: no Metal1 at y {y}")
        a, b_ = hits[0] if side == "W" else hits[-1]
        return round((a + b_) / 2, 3)

    def bus_east(self, net, inst, pnet, x_to, y=None, which=0):
        """East pin of an NMOS cell's bus (or an east edge pin) to a corridor track at x_to: Metal2 out of the cell,
        Via1, Metal1 east, Via1."""
        if y is None:
            ys = sorted({py for ly, px, py in inst.pins.get(pnet, []) if ly == 36 and inst.edge_of(px, py) == "E"})
            y = ys[which]
        xe = inst.x1 + 0.45
        self.r.box("m2", net, inst.x1 - 0.5, y - HW, xe + HW, y + HW)
        self.r.via(net, xe, y, "m1", "m2")
        self.r.wire("m1", net, xe, y, x_to, y)
        self.r.via(net, x_to, y, "m1", "m2")
        return y

    def east_bus_ys(self, inst, pnet):
        return sorted({py for ly, px, py in inst.pins.get(pnet, []) if ly == 36 and inst.edge_of(px, py) == "E"})

    def sink_taps(self, sink, cpos, HB, max_band=4):
        """As build_pad_wide's search, with x, y, xc, yc on the bottom band (they meet ncasc's south pins in the
        high strip) and vbn on a full-width gap."""
        return self._sink_taps_bands(sink, cpos, HB)

    def _sink_taps_bands(self, sink, cpos, HB):
        import itertools
        nets = ["x", "y", "xc", "yc", "vbn"]
        buses = {n: sink.buses(n) for n in nets}
        top_ok = 202.2
        gaps_of = {n: list(BW.BAND_FREE) for n in ("x", "y")}
        for n in ("xc", "yc", "vbn"):
            gaps_of[n] = [117.5, 125.5, 133.5, 197.5]
        allowed_pos = {"x": cpos[:2], "y": cpos[:3], "xc": cpos, "yc": cpos, "vbn": cpos}
        c1, c2, c3, c4 = cpos
        fixed = [("x", c2, HB["x"], 332.0), ("y", c3, HB["y"], 333.0), ("vcm", c1, GAP["vcm"], 350.0),
                 ("ana", c4, HB["ana"], 337.0)]
        best = None

        def seg(net, yb, gy):
            lo, hi = min(yb, gy), max(yb, gy)
            if net in ("x", "y"):
                hi = max(hi, HB[net])
            return lo, hi

        def ok(assign):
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
            return len(set(gy_used)) == len(gy_used)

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
                    for gy in gaps_of[n]:
                        assign[n] = (yb, p, gy)
                        if ok(assign):
                            rec(k + 1, assign)
                            if best is not None:
                                return
                        del assign[n]
        rec(0, {})
        assert best is not None, "no sink tap assignment"
        return best

    # ---------------------------------------------------------------- build
    def build(self, place_only=False):
        b = self.b
        build_pad_in.RTIE_AT = RTIE_AT
        build_pad_in.build(b, pad_gds=PAD, pad_cell=PAD_CELL, ana_riser=False, drop=("ana", "IP_IN"))
        for li in b.layout.layer_indexes():
            sh = b.cell.shapes(li)
            for s in list(sh.each(kdb.Shapes.STexts)):
                if s.text_string == "PAD":
                    t = s.text
                    t.string = "pad"
                    sh.replace(s, t)
        i = self.i
        PS = BW.PS
        # ---------------- EL (as build_pad_wide)
        i["arr4"] = arr4 = Inst(b, "arr4", os.path.join(OWN, "pmos_unit_array4_g53.gds"), -38.85, 207.22)
        a4 = json.load(open(os.path.join(OWN, "pmos_unit_array4_g53.json")))
        ch = a4["channel"]
        rj4 = json.load(open(os.path.join(PS, "deg_r4_ab.json")))
        rw, rh = rj4["size_um"]
        i["res4"] = Inst(b, "res4", os.path.join(PS, "deg_r4_ab.gds"),
                         arr4.x + ch[0] + (ch[2] - ch[0] - rw) / 2, arr4.y + ch[1] + (ch[3] - ch[1] - rh) / 2,
                         isosub=True)
        sink_h = BW.R.read_pins(self.sink_gds)[1][1]
        i["sink"] = Inst(b, "sink", self.sink_gds, -38.6, 201.62 - sink_h, isosub=True)
        i["capl"] = Inst(b, "capl", os.path.join(PS, "capl_pair.gds"), -38.6, 72.0, mirror=True, isosub=True)
        # ---------------- EH strip (left-aligned, corridor east)
        i["ncasc"] = Inst(b, "ncasc", os.path.join(N, "ncasc_s2d_pad.gds"), XL, 72.0, rot=90, isosub=True)
        i["tails"] = Inst(b, "tails", os.path.join(P, "pmos_s2d_bias_tails.gds"), XL, 99.6, rot=270, mirror=True)
        i["nsw"] = Inst(b, "nsw", os.path.join(N, "nsw_s2d_pad.gds"), XL, 130.5, rot=90, isosub=True)
        i["pdsw"] = Inst(b, "pdsw", os.path.join(P, "pmos_s2d_pd_switches.gds"), XL, 165.5)
        # ---------------- arr2 straddling the right pad edge, IP beside it
        i["arr2"] = arr2 = Inst(b, "arr2", os.path.join(OWN, "pmos_unit_array2_g50.gds"), ARR2_X, ARR2_Y)
        a2 = json.load(open(os.path.join(OWN, "pmos_unit_array2_g50.json")))
        ch2 = a2["channel"]
        rj2 = json.load(open(os.path.join(OWN, "passives/layout/gds/deg_r2_ab.json")))
        rw2, rh2 = rj2["size_um"]
        i["res2"] = Inst(b, "res2", os.path.join(OWN, "passives/layout/gds/deg_r2_ab.gds"),
                         arr2.x + ch2[0] + (ch2[2] - ch2[0] - rw2) / 2,
                         arr2.y + ch2[1] + (ch2[3] - ch2[1] - rh2) / 2, isosub=True)
        i["ip"] = Inst(b, "ip", os.path.join(OWN, "pmos_s2d_ip.gds"), arr2.x - 5.94, arr2.y, rot=270, mirror=True)
        # ---------------- D0
        i["tree"] = Inst(b, "tree", os.path.join(N, "nmirror_tree_s2d_pad.gds"), 2.6, 221.0, rot=90, isosub=True)
        i["nen"] = Inst(b, "nen", os.path.join(N, "nen_s2d_pad.gds"), 45.0, 232.0, rot=90, isosub=True)
        # ---------------- D1
        i["loads"] = Inst(b, "loads", os.path.join(P, "pmos_s2d_loads.gds"), 2.5, 312.0)
        i["lcas"] = Inst(b, "lcas", os.path.join(P, "pmos_s2d_load_cascodes.gds"), 48.0, 312.0)
        if place_only:
            return
        self.route_el()
        self.route_eh()
        self.route_d0()
        self.route_d1()
        self.supplies()
        self.flatten_primitives()

    # ---------------------------------------------------------------- EH
    def route_eh(self):
        r, i = self.r, self.i
        tails, ncasc, nsw, pdsw, arr2 = (i[k] for k in ("tails", "ncasc", "nsw", "pdsw", "arr2"))
        a2 = json.load(open(os.path.join(OWN, "pmos_unit_array2_g50.json")))
        self.jogs(arr2, a2, i["res2"], json.load(open(os.path.join(OWN, "passives/layout/gds/deg_r2_ab.json"))),
                  list(UNIT2))
        cor = Corridor(XS)
        for inst in (tails, ncasc, nsw, pdsw, arr2):
            for x in XS:
                if x - HW - 0.28 < inst.x1 + 0.45 + HW:
                    cor.used[x].append((inst.y - 0.7, inst.y1 + 0.7, "#" + inst.name))
        taps = {}

        def tap(net, y):
            taps.setdefault(net, []).append(y)

        east = []           # (net, inst, pin net, y): bus_east connections
        chan = {}           # net -> [(y_track, [pin xs])]
        # tails: vbn, vbnc on the east edge; vbp on the west edge -> hop lane -> channel above tails
        for pn in ("vbn", "vbnc"):
            y = tails.pin(pn, "E")[0][1]
            east.append((pn, tails, pn, y))
        y_vbp_c = tails.y1 + 1.51
        px, py = tails.pin("vbp", "W")[0]
        r.box("m2", "vbp", X_HOP - HW, py - HW, px + 0.2, py + HW)
        r.wire("m2", "vbp", X_HOP, py, X_HOP, y_vbp_c)
        r.via("vbp", X_HOP, y_vbp_c, "m1", "m2")
        chan.setdefault("vbp", []).append((y_vbp_c, [X_HOP]))
        # ncasc (turned 90 degrees, at the bottom): its bus lines are vertical. South pins drop on Metal2 straight
        # onto the bottom band's Metal3 wires (x, y, xc, yc from the sink; voutp, voutn from capl_pair); the
        # north pins (xc, yc to arr2; vcmfb; vbnc; vdd = CYC's drain) go to the channel between ncasc and tails.
        self.drops = {}
        for net in ("x", "y", "voutp", "voutn"):
            px, py = ncasc.pin(net, "S")[0]
            r.wire("m2", net, px, py, px, BAND[net])
            r.via(net, px, BAND[net], "m2", "m3")
            self.drops[net] = px
        hn_c = {"xc": ncasc.y1 + 0.85, "yc": ncasc.y1 + 1.51, "vcmfb": ncasc.y1 + 2.17, "vbnc": ncasc.y1 + 2.83}
        assert ncasc.y1 + 3.49 + 0.85 <= tails.y + 1e-6
        # ncasc's vdd (CYC's drain): north pin straight up into the tails' guard ring (DVDD) above
        vx, vy = ncasc.pin("vdd", "N")[0]
        self.ncasc_vdd = (vx, vy)
        for net, yt in hn_c.items():
            chan.setdefault(net, []).append((yt, self.chan_pin(net, ncasc, "vdd" if net == "DVDD" else net, "N",
                                                                yt)))
        # nsw (turned): pins on S and N; nets going down on S, the others on N
        ys_s = {"vbnc": tails.y1 + 0.85}
        ys_n = {}
        order_n = ["vcm", "voutn", "voutp", "en_3v3", "en_b", "iref", "ni"]
        for k, net in enumerate(order_n):
            ys_n[net] = nsw.y1 + 0.85 + PITCH * k
        assert ys_n[order_n[-1]] + 0.85 <= pdsw.y + 1e-6, (ys_n, pdsw.y)
        pn_of = {"en_b": "en_3v3_b"}
        for net, yt in ys_s.items():
            chan.setdefault(net, []).append((yt, self.chan_pin(net, nsw, pn_of.get(net, net), "S", yt)))
        for net, yt in ys_n.items():
            chan.setdefault(net, []).append((yt, self.chan_pin(net, nsw, pn_of.get(net, net), "N", yt)))
        # pdsw: vcm on S shares nsw's N channel track of vcm; N pins -> channel above pdsw
        chan["vcm"].append((ys_n["vcm"], self.chan_pin("vcm", pdsw, "vcm", "S", ys_n["vcm"])))
        hp = {"en_3v3": pdsw.y1 + 0.85, "voutp": pdsw.y1 + 1.51, "voutn": pdsw.y1 + 2.17, "vbpc": pdsw.y1 + 2.83}
        for net, yt in hp.items():
            chan.setdefault(net, []).append((yt, self.chan_pin(net, pdsw, net, "N", yt)))
        # arr2 channels (south above the stubs' ng bar, north below the DVDD / voutp gap)
        HS = {"vcm": arr2.y - 0.85, "xc": arr2.y - 1.51, "yc": arr2.y - 2.17, "voutn": arr2.y - 2.83}
        assert HS["voutn"] - HW >= 212.8 + 0.23, HS
        HN = {"yc": arr2.y1 + 0.85, "xc": arr2.y1 + 1.51, "vcm": arr2.y1 + 2.17, "voutp": arr2.y1 + 2.83}
        assert HN["voutp"] + HW <= GAP["voutp"] - HW - 0.28 + 1e-6, HN
        for u, (gp, gn, xn, yn) in UNIT2.items():
            for edge in ("N", "S"):
                for pn, net in (("gp", gp), ("gn", gn), ("x", xn), ("y", yn)):
                    try:
                        arr2.pin(f"{u}_{pn}", edge)
                    except KeyError:
                        continue
                    yt = (HN if edge == "N" else HS)[net]
                    chan.setdefault(net, []).append((yt, self.chan_pin(net, arr2, f"{u}_{pn}", edge, yt)))
        for net, iname, pn, y in [(e[0], e[1].name, e[2], e[3]) for e in east]:
            tap(net, y)
        for net, lst in chan.items():
            for yt, xs in lst:
                tap(net, yt)
        for net, y in list(GAP.items()) + [(n, y) for n, y in BAND.items() if n not in NCASC_ONLY]:
            tap(net, y)
        for net, y in GAP_D0.items():
            tap(net, y)
        pins_top = {"voutp": "outp", "voutn": "outn", "vcm": "vcm", "iref": "iref", "en_3v3": "en_3v3"}
        for net in pins_top:
            tap(net, 350.0 - HW)
        spans = {n: (min(v), max(v)) for n, v in taps.items()}
        import copy
        base = copy.deepcopy(cor.used)
        xc_of = None
        for key in (lambda n: -(spans[n][1] - spans[n][0]), lambda n: (spans[n][0], -spans[n][1]),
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
        for net, inst, pn, y in east:
            self.bus_east(net, inst, pn, xc_of[net], y=y)
        for net, lst in chan.items():
            for yt, xs in lst:
                r.wire("m1", net, min(xs + [xc_of[net]]), yt, max(xs + [xc_of[net]]), yt)
                r.via(net, xc_of[net], yt, "m1", "m2")
        for net, y in list(GAP.items()) + [(n, y) for n, y in BAND.items() if n not in NCASC_ONLY]:
            r.via(net, xc_of[net], y, "m2", "m3")
        for net, y in GAP.items():
            if net in ("vbpc", "vcmfb"):
                continue                       # drawn in route_d1 / route_d0 (they end in D1 and D2)
            self.gap_wire(net, y, self.el_gap_x[net] if net in self.el_gap_x else 3.0, xc_of[net])
        for net, y in BAND.items():
            self.gap_wire(net, y, self.el_band_x[net], self.drops[net] if net in NCASC_ONLY else xc_of[net])
        # vbp: the gap wire from arr4 also lands on arr2's west vbp line
        xvbp2 = arr2.x + [p["x"] for p in a2["pins"] if p["name"] == "vbp" and p["x"] < 5][0]
        r.via("vbp", xvbp2, GAP["vbp"], "m2", "m3")
        # core-side pins at the top of EH
        for net, lab in pins_top.items():
            L.label(self.b, "m2", xc_of[net], 349.75, lab)
        xb = cor.allocate("en_3v3_b", 349.0, 350.0 - HW)
        r.wire("m2", "en_3v3_b", xb, 349.2, xb, 350.0 - HW)
        L.label(self.b, "m2", xb, 349.75, "en_3v3_b")
        # tails' DVDD: ring (west side, pad side) -> Via1 + Via2 to the DVDD band 118-125 over it; ncasc's vdd pin
        # -> Metal2 up into the tails' south ring side
        xr = self.ring_x(tails, "W", 120.5)
        r.wire("m1", "DVDD", tails.x - 0.6, 120.5, xr, 120.5)
        r.via("DVDD", tails.x - 0.6, 120.5, "m1", "m3")
        vx, vy = self.ncasc_vdd
        yr = tails.y + 0.5
        r.wire("m2", "DVDD", vx, vy, vx, yr)
        r.via("DVDD", vx, yr, "m1", "m2")

    # ---------------------------------------------------------------- D0: tree, nen, IP; gap wires
    def route_d0(self):
        r, i = self.r, self.i
        tree, nen, ip = i["tree"], i["nen"], i["ip"]
        land = {"ni": (tree, "ni"), "vbp": (tree, "vbp"), "en_b": (nen, "en_b"), "en_3v3": (nen, "en_3v3")}
        for net, y in GAP_D0.items():
            inst, pn = land[net]
            xs = sorted(px for px, py in inst.pin(pn, "S"))
            x = xs[0]
            r.via(net, x, y, "m2", "m3")
            self.gap_wire(net, y, x, self.eh_x[net])
        # IP's en_b (west pin near its bottom) -> Metal2 west and up to nen's nearest en_b line (south pin)
        px, py = ip.pin("en_b", "W")[0]
        nx, ny = max(nen.pin("en_b", "S"))
        r.wire("m2", "en_b", nx, py, px, py)
        r.wire("m2", "en_b", nx, py, nx, ny)
        # tree's vbpc: north pin -> Metal2 riser through D2 to the vbpc gap wire (309.5), Metal1 under ana's
        # Metal2 arm at y 293.35
        vx, vy = tree.pin("vbpc", "N")[0]
        r.wire("m2", "vbpc", vx, vy, vx, 292.4)
        r.via("vbpc", vx, 292.4, "m1", "m2")
        r.wire("m1", "vbpc", vx, 292.4, vx, 294.3)
        r.via("vbpc", vx, 294.3, "m1", "m2")
        r.wire("m2", "vbpc", vx, 294.3, vx, GAP["vbpc"])
        r.via("vbpc", vx, GAP["vbpc"], "m2", "m3")
        self.vbpc_west_x = vx

    # ---------------------------------------------------------------- D1
    def route_d1(self):
        r, i = self.r, self.i
        loads, lcas = i["loads"], i["lcas"]
        top = max(loads.y1, lcas.y1)
        H = {"dd": top + 0.85, "lp": top + 1.51, "ln": top + 2.17, "vcmfb": top + 2.83}
        for net in ("dd", "lp", "ln", "vcmfb"):
            self.chan_pin(net, loads, net, "N", H[net])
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
        # risers between the load cascodes and arr2 (x 65.3 .. 68.5)
        xv, xv2 = round(xside["ln"] + PITCH, 3), round(xside["ln"] + 2 * PITCH, 3)
        assert xv2 + HW + 0.28 <= i["arr2"].x + 1e-6, (xv2, i["arr2"].x)
        r.wire("m1", "vcmfb", lcas.pin("vcmfb", "N")[0][0], H["vcmfb"], xv, H["vcmfb"])
        r.via("vcmfb", xv, H["vcmfb"], "m1", "m2")
        r.wire("m2", "vcmfb", xv, H["vcmfb"], xv, GAP["vcmfb"])
        r.via("vcmfb", xv, GAP["vcmfb"], "m2", "m3")
        self.gap_wire("vcmfb", GAP["vcmfb"], xv, self.eh_x["vcmfb"])
        px, py = lcas.pin("vbpc", "N")[0]
        yv = H["vcmfb"] + PITCH
        r.wire("m2", "vbpc", px, lcas.y1 - 0.14, px, yv)
        r.via("vbpc", px, yv, "m1", "m2")
        r.wire("m1", "vbpc", px, yv, xv2, yv)
        r.via("vbpc", xv2, yv, "m1", "m2")
        r.wire("m2", "vbpc", xv2, yv, xv2, GAP["vbpc"])
        r.via("vbpc", xv2, GAP["vbpc"], "m2", "m3")
        # vbpc gap wire: tree's riser (D2) .. load cascodes' riser .. EH corridor
        self.gap_wire("vbpc", GAP["vbpc"], self.vbpc_west_x, self.eh_x["vbpc"])

    # ---------------------------------------------------------------- supplies
    def supplies(self):
        i, r = self.i, self.r
        # EL as before
        self.ring_tap(i["sink"], "DVSS", "W")
        self.ring_tap(i["capl"], "DVSS", "W")
        a4 = json.load(open(os.path.join(OWN, "pmos_unit_array4_g53.json")))
        for p in a4["pins"]:
            if p["name"] == "vdd":
                self.m2_tap("DVDD", i["arr4"].x + p["x"], 265.5)
                self.m2_tap("DVDD", i["arr4"].x + p["x"], 273.5)
        rj4 = json.load(open(os.path.join(BW.PS, "deg_r4_ab.json")))
        vx, vy = rj4["pins"]["vss"][1], rj4["pins"]["vss"][2]
        res4 = i["res4"]
        r.via("DVSS", res4.x + vx, band_y("DVSS", res4.y + 2, res4.y1 - 2) or 289.5, "m1", "m3")
        # EH: NMOS rings on their west side (pad side, x 75.3), Via2 to a DVSS band over them
        for k in ("ncasc", "nsw"):
            inst = i[k]
            yb = band_y("DVSS", inst.y + 1.5, inst.y1 - 1.5)
            xr = self.ring_x(inst, "W", yb)
            r.wire("m1", "DVSS", inst.x - 0.6, yb, xr, yb)
            r.via("DVSS", inst.x - 0.6, yb, "m1", "m3")
        # pd switches: ring (west side) to the DVDD band over them
        pd = i["pdsw"]
        yb = band_y("DVDD", pd.y + 1.5, pd.y1 - 1.5)
        xr = self.ring_x(pd, "W", yb)
        r.wire("m1", "DVDD", pd.x - 0.6, yb, xr, yb)
        r.via("DVDD", pd.x - 0.6, yb, "m1", "m3")
        # arr2 vdd lines, res2
        a2 = json.load(open(os.path.join(OWN, "pmos_unit_array2_g50.json")))
        for p in a2["pins"]:
            if p["name"] == "vdd":
                self.m2_tap("DVDD", i["arr2"].x + p["x"], 265.5)
                self.m2_tap("DVDD", i["arr2"].x + p["x"], 273.5)
        res2 = i["res2"]
        rj2 = json.load(open(os.path.join(OWN, "passives/layout/gds/deg_r2_ab.json")))
        r.via("DVSS", res2.x + rj2["pins"]["vss"][1], band_y("DVSS", res2.y + 2, res2.y1 - 2), "m1", "m3")
        # IP: gate on DVSS (Via2 under the DVSS band), ring to DVDD (as in build_pad_wide)
        ip = i["ip"]
        gx, gy = ip.pin("vss", "W")[0]
        r.via("DVSS", gx + 0.6, gy, "m2", "m3")
        self.ring_tap(ip, "DVDD", "E", y=band_y("DVDD", ip.y + 2, ip.y1 - 2), x_ring=ip.x1 - 1.19)
        # D0: tree and nen rings (west side) to the DVSS band 230-245
        for k in ("tree", "nen"):
            inst = i[k]
            yb = band_y("DVSS", inst.y + 1.5, inst.y1 - 1.5)
            xr = self.ring_x(inst, "W", yb)
            r.wire("m1", "DVSS", inst.x - 0.6, yb, xr, yb)
            r.via("DVSS", inst.x - 0.6, yb, "m1", "m3")
        # D1
        loads, lcas = i["loads"], i["lcas"]
        self.ring_tap(loads, "DVDD", "E", y=band_y("DVDD", loads.y + 1.5, loads.y1 - 1.5), x_ring=loads.x1 - 1.19)
        ys_ = lcas.y + lcas.h / 2
        r.wire("m1", "DVDD", loads.x1 - 1.19, ys_, lcas.x + 1.19, ys_)


def main():
    args = [a for a in sys.argv[1:]]
    place_only = "--place-only" in args
    args = [a for a in args if not a.startswith("--")]
    out = args[0] if args else os.path.join(ROOT, "macros/gf180mcu_IOPadSingle2Diff/layout/klayout/"
                                                  "gf180mcu_IOPadSingle2Diff_w4_3_wip.gds.gz")
    w = Compact(BW.SINK_DEFAULT)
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
