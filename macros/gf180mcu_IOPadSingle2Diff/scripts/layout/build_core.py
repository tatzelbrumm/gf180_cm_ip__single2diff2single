#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""s2d_core: the input pad's amplifier block (s2d_mpdda_pd + s2d_bias_tree + s2d_en) from the primitives of the
L1 sessions, placed and routed (session l2-input-pad; FLOORPLAN.md proposal 1: the block stands beside the pad).

Schematic: macros/gf180mcu_IOPadSingle2Diff/netlist/source/s2d_core.spice (g2-input-pad), ports
DVDD DVSS ana outp outn vcm vref iref en_3v3 (outp = voutp, outn = voutn inside).

Floorplan (origin lower left, um; rows bottom to top, cells left-aligned at X0 = 3.0):
  R0  nsink_s2d_pad                         (SX SY SXC SYC BN)
  H0  channel: the unit array's south pins
  R1  pmos_unit_array6_g56 with deg_r6_ab in its channel (6 units, 150 kOhm each); right of it: free column
  H1  channel: the unit array's north pins
  R2  pmos_s2d_loads | ncasc_s2d_pad
  H2  channel: lp, dd, ln, vcmfb, vcm
  R3  capl_pair | pmos_s2d_load_cascodes | pmos_s2d_pd_switches
  H3  channel: voutp, voutn, vcmfb, vbpc, en_3v3, vbn, vbnc, vbp
  R4  pmos_s2d_bias_tails | nmirror_tree_s2d_pad
  R5  nsw_s2d_pad (right)
  R6  nen_s2d_pad (right, if present)       (IN, KP)
  H7  channel: IP pins
  R7  pmos_s2d_ip                           (IP)
Wiring: horizontal on Metal1 (channel tracks), vertical stubs on Metal2 (pins), long vertical runs on Metal3
tracks: a band on the right (x from BAND0) for the nets that the NMOS cells' Metal2 buses carry (their buses run
across the full cell width, so a Metal3 track over the cell drops onto its bus with one Via2), plus vbn and vbp on
tracks straight over their pins. Supplies: DVSS and DVDD Metal3 tracks at the left edge (x 0.7 and 2.0) for the cells
on the left, and a DVSS / DVDD pair in the band for the cells on the right, joined by Metal1 tracks in H0.
No Metal4 / Metal5. External pins: Metal3 labels at the top edge (outp outn vcm vref iref en_3v3 DVDD DVSS) and
ana at the bottom edge.

usage: build_core.py [out.gds]   (default macros/gf180mcu_IOPadSingle2Diff/layout/klayout/s2d_core.gds)
"""
import itertools
import json
import os
import sys

import klayout.db as kdb

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import l2lib as L  # noqa: E402
from l2lib import Box  # noqa: E402

R = L.ROOT
P = os.path.join(R, "macros/l1_pmos_primitives/layout")
N = os.path.join(R, "macros/nmos_primitives/layout/gds")
PS = os.path.join(R, "macros/passives/layout/gds")
OWN = os.path.join(R, "macros/gf180mcu_IOPadSingle2Diff/layout/klayout/prims")

X0 = 3.0          # left edge of the cells (x 0 .. 3 holds the supply tracks)
PITCH = 0.66      # track pitch, Metal1 / Metal3 (0.38 wide + 0.28 space)
W = 0.38          # track and pad width
HW = W / 2
BAND0 = 54.6      # first Metal3 band track
SUP = {"DVSS": 0.7, "DVDD": 2.0}   # left supply tracks (Metal3, 0.8 wide)


def read_pins(gds):
    """net -> list of (layer, x, y) from the text labels (datatype 10); and the outline (w, h)."""
    ly = kdb.Layout()
    ly.read(gds)
    top = ly.top_cells()[0]
    out = {}
    for li in ly.layer_indexes():
        info = ly.get_info(li)
        if info.datatype != 10:
            continue
        it = top.begin_shapes_rec(li)
        while not it.at_end():
            s = it.shape()
            if s.is_text():
                p = it.trans() * s.text.trans.disp
                out.setdefault(s.text_string, []).append((info.layer, p.x * ly.dbu, p.y * ly.dbu))
            it.next()
    b = top.dbbox()
    return out, (b.width(), b.height()), top.name


class Inst:
    def __init__(self, core, name, gds, x, y):
        self.name, self.x, self.y = name, x, y
        self.pins, (self.w, self.h), cname = read_pins(gds)
        self.cell = L.load_cell(core.b, gds, cname)
        L.place(core.b, self.cell, x, y)
        core.insts[name] = self

    def pin(self, net, edge=None, layer=36):
        """Absolute (x, y) of a pin; edge 'N'/'S' (by y) or 'W'/'E' (by x), first match."""
        c = []
        for ly, px, py in self.pins.get(net, []):
            if ly != layer:
                continue
            e = ("N" if py > self.h - 1.6 else "S" if py < 1.6 else None) if edge in ("N", "S") else \
                ("W" if px < 1.0 else "E" if px > self.w - 1.0 else None)
            if edge is None or e == edge:
                c.append((self.x + px, self.y + py))
        if not c:
            raise KeyError(f"{self.name}: no pin {net} on edge {edge}")
        return c

    def buses(self, net):
        """y of the Metal2 buses (W/E pins) of an NMOS cell for one net."""
        return sorted({round(py, 3) for ly, px, py in self.pins.get(net, []) if ly == 36 and px < 1.0})

    @property
    def x1(self):
        return self.x + self.w

    @property
    def y1(self):
        return self.y + self.h


class Core:
    def __init__(self, name="s2d_core"):
        self.b = L.Builder(name)
        self.insts = {}
        self.m2v = []     # (net, x, y1, y2): vertical Metal2 stubs, for the spacing check
        self.m3 = []      # (net, x, y1, y2, w)
        self.m1h = []     # (net, y, x1, x2)

    # ---- primitives of the wiring
    def m2_stub(self, net, x, y1, y2):
        y1, y2 = min(y1, y2), max(y1, y2)
        L.m_box(self.b, "m2", x - HW, y1, x + HW, y2)
        self.m2v.append((net, x, y1, y2))

    def v12(self, x, y):
        L.via(self.b, Box(x - HW, y - HW, x + HW, y + HW), "m1", "m2")

    def v23(self, x, y):
        L.via(self.b, Box(x - HW, y - HW, x + HW, y + HW), "m2", "m3")

    def m1_track(self, net, y, xs):
        x1, x2 = min(xs) - HW, max(xs) + HW
        L.m_box(self.b, "m1", x1, y - HW, x2, y + HW)
        self.m1h.append((net, y, x1, x2))

    def m3_track(self, net, x, y1, y2, w=W):
        y1, y2 = min(y1, y2), max(y1, y2)
        L.m_box(self.b, "m3", x - w / 2, y1 - HW, x + w / 2, y2 + HW)
        self.m3.append((net, x, y1 - HW, y2 + HW, w))

    # ---- composite connections
    def pin_to_track(self, net, inst, pnet, edge, y_t):
        """North/south Metal2 pin of a PMOS-style cell down/up to the channel track at y_t, with a Via1."""
        out = []
        for px, py in inst.pin(pnet, edge):
            ye = inst.y1 - 0.30 if edge == "N" else inst.y + 0.30
            self.m2_stub(net, px, ye, y_t + (HW if edge == "S" else -HW) * 0 + (HW if y_t > ye else -HW))
            self.v12(px, y_t)
            out.append(px)
        return out

    def track_drop(self, net, x, y):
        """Channel track end at the Metal3 track x: Via1 + Via2."""
        self.v12(x, y)
        self.v23(x, y)

    def bus_tap(self, net, inst, pnet, x, which=0):
        """Via2 from the Metal3 track at x onto the Metal2 bus of an NMOS cell; extends the bus if x is outside it."""
        ys = inst.buses(pnet)
        y = ys[which]
        if x > inst.x1 - 0.14:
            L.m_box(self.b, "m2", inst.x1 - 0.5, y - 0.25, x + HW, y + 0.25)
        self.v23(x, y)
        return y

    # ---- checks
    def check(self):
        errs = []
        for (n1, x1, a1, b1), (n2, x2, a2, b2) in itertools.combinations(self.m2v, 2):
            if n1 != n2 and abs(x1 - x2) < PITCH - 1e-6 and a1 < b2 + 0.28 and a2 < b1 + 0.28:
                errs.append(f"M2 stubs {n1}@{x1:.2f} [{a1:.2f},{b1:.2f}] / {n2}@{x2:.2f} [{a2:.2f},{b2:.2f}]")
        for (n1, x1, a1, b1, w1), (n2, x2, a2, b2, w2) in itertools.combinations(self.m3, 2):
            if n1 != n2 and abs(x1 - x2) < (w1 + w2) / 2 + 0.28 - 1e-6 and a1 < b2 + 0.28 and a2 < b1 + 0.28:
                errs.append(f"M3 tracks {n1}@{x1:.2f} / {n2}@{x2:.2f}")
        for (n1, y1, a1, b1), (n2, y2, a2, b2) in itertools.combinations(self.m1h, 2):
            if n1 != n2 and abs(y1 - y2) < PITCH - 1e-6 and a1 < b2 + 0.23 and a2 < b1 + 0.23:
                errs.append(f"M1 tracks {n1}@{y1:.2f} / {n2}@{y2:.2f}")
        return errs


def channel_tracks(y0, nets, margin=0.85):
    """Track y per net, bottom to top, first at y0 + margin; returns (dict, channel top)."""
    t = {n: y0 + margin + i * PITCH for i, n in enumerate(nets)}
    return t, y0 + margin + (len(nets) - 1) * PITCH + margin


# unit assignment (l1-pmos-arrays' suggestion): A1, A2 = u0, u1; F1, F2 = u2, u3; M1, M2 (CMFB) = u4, u5
UNIT = {"u0": ("ana", "vref", "x", "y"), "u1": ("ana", "vref", "x", "y"),
        "u2": ("vcm", "voutp", "x", "y"), "u3": ("voutn", "vcm", "x", "y"),
        "u4": ("voutp", "vcm", "xc", "yc"), "u5": ("voutn", "vcm", "xc", "yc")}   # (gp, gn, x, y)


def build(c, have_nen=None):
    b = c.b
    # ------------------------------------------------------------------ placement
    sink = Inst(c, "sink", os.path.join(N, "nsink_s2d_pad.gds"), X0, 0.0)
    a_pins, (aw, ah), _ = read_pins(os.path.join(OWN, "pmos_unit_array6_g56.gds"))
    h0_nets = ["vcm", "xc", "voutp", "x", "vref", "ana", "y", "voutn", "yc", "DVDD", "DVSS"]
    h0, h0_top = channel_tracks(sink.y1, h0_nets)
    arr = Inst(c, "arr", os.path.join(OWN, "pmos_unit_array6_g56.gds"), X0, h0_top)
    h1_nets = ["voutp", "yc", "vcm", "y", "ana", "vref", "x", "xc"]
    h1, h1_top = channel_tracks(arr.y1, h1_nets)
    loads = Inst(c, "loads", os.path.join(P, "pmos_s2d_loads.gds"), X0, h1_top)
    casc_w = read_pins(os.path.join(N, "ncasc_s2d_pad.gds"))[1][0]
    ncasc = Inst(c, "ncasc", os.path.join(N, "ncasc_s2d_pad.gds"), BAND0 + 17.0 - casc_w, h1_top)
    x_right = ncasc.x1
    h2_nets = ["vcm", "ln", "lp", "dd", "vcmfb"]
    h2, h2_top = channel_tracks(max(loads.y1, ncasc.y1), h2_nets)
    capl = Inst(c, "capl", os.path.join(PS, "capl_pair.gds"), X0, h2_top)
    lcas = Inst(c, "lcas", os.path.join(P, "pmos_s2d_load_cascodes.gds"), capl.x1 + 1.5, h2_top)
    pdsw = Inst(c, "pdsw", os.path.join(P, "pmos_s2d_pd_switches.gds"), lcas.x1 + 1.5, h2_top)
    r3_top = max(capl.y1, lcas.y1, pdsw.y1)
    h3_nets = ["voutp", "voutn", "vcmfb", "vbpc", "en_3v3", "vbn", "vbnc", "vbp"]
    h3, h3_top = channel_tracks(r3_top, h3_nets)
    tails = Inst(c, "tails", os.path.join(P, "pmos_s2d_bias_tails.gds"), X0, h3_top)
    tw = read_pins(os.path.join(N, "nmirror_tree_s2d_pad.gds"))[1][0]
    tree = Inst(c, "tree", os.path.join(N, "nmirror_tree_s2d_pad.gds"), x_right - tw, h3_top)
    sww = read_pins(os.path.join(N, "nsw_s2d_pad.gds"))[1][0]
    nsw = Inst(c, "nsw", os.path.join(N, "nsw_s2d_pad.gds"), x_right - sww, max(tree.y1, tails.y1) + 1.2)
    top_y = nsw.y1
    nen_gds = os.path.join(N, "nen_s2d_pad.gds")
    nen = None
    if (have_nen is None and os.path.exists(nen_gds)) or have_nen:
        nw_ = read_pins(nen_gds)[1][0]
        nen = Inst(c, "nen", nen_gds, x_right - nw_, top_y + 1.2)
        top_y = nen.y1
    h7_nets = ["en_b", "DVSS"]
    h7, h7_top = channel_tracks(top_y, h7_nets)
    ip = Inst(c, "ip", os.path.join(OWN, "pmos_s2d_ip.gds"), X0, h7_top)
    ip.cell  # IP: pins on its north edge; mirrored so that they face the channel below
    # mirror IP about its horizontal centre line so that its pins face H7 (south)
    b.cell.each_inst()
    for inst in list(b.cell.each_inst()):
        if inst.cell.name == "pmos_s2d_ip":
            inst.transform(kdb.DTrans(0, 2 * ip.y + ip.h) * kdb.DTrans(kdb.DTrans.M0))
    ip.pins = {n: [(ly, px, ip.h - py) for ly, px, py in v] for n, v in ip.pins.items()}
    height = ip.y1

    # ------------------------------------------------------------------ Metal3 band: one track per net
    band = ["DVSS_r", "DVDD_r", "ana", "vref", "vcm", "x", "y", "xc", "yc", "voutp", "voutn", "vcmfb", "vbnc",
            "vbpc", "ni", "en_b", "en_3v3", "iref"]
    bx = {n: BAND0 + i * PITCH for i, n in enumerate(band)}
    assert max(bx.values()) + HW < x_right - 0.5, "band runs past the right edge of the block"

    # ------------------------------------------------------------------ unit array pins -> H0 / H1
    span = {}   # net -> [ymin, ymax] of its Metal3 band track

    def need(net, y):
        lo, hi = span.get(net, (y, y))
        span[net] = (min(lo, y), max(hi, y))

    for u, (gp, gn, xn, yn) in UNIT.items():
        for edge, ch in (("N", h1), ("S", h0)):
            for pn, net in (("gp", gp), ("gn", gn), ("x", xn), ("y", yn)):
                key = f"{u}_{pn}"
                try:
                    pts = arr.pin(key, edge)
                except KeyError:
                    continue
                c.pin_to_track(net, arr, key, edge, ch[net])
    for ch in (h0, h1):
        for net, y in ch.items():
            if net in ("DVDD", "DVSS"):
                continue
            xs = [x for (n, x, y1, y2) in c.m2v if n == net and (y1 <= y <= y2 + 0.5 or y1 - 0.5 <= y <= y2)]
            c.m1_track(net, y, xs + [bx[net]])
            c.track_drop(net, bx[net], y)
            need(net, y)

    # ------------------------------------------------------------------ resistor array in the unit array's channel
    ch = arr_ch = json.load(open(os.path.join(OWN, "pmos_unit_array6_g56.json")))["channel"]
    rj = json.load(open(os.path.join(PS, "deg_r6_ab.json")))
    rw, rh = rj["size_um"]
    rx = arr.x + ch[0] + (ch[2] - ch[0] - rw) / 2
    ry = arr.y + ch[1] + (ch[3] - ch[1] - rh) / 2
    res = Inst(c, "res", os.path.join(PS, "deg_r6_ab.gds"), rx, ry)
    cy0, cy1 = arr.y + ch[1], arr.y + ch[3]
    for side in ("top", "bot"):
        conns = []
        for u in UNIT:
            # array source pin on this side: the one whose label sits at the channel edge
            for s in ("sa", "sb"):
                for ly, px, py in a_pins.get(f"{u}_{s}", []):
                    yy = arr.y + py
                    if (side == "top" and yy > cy1 - 0.5) or (side == "bot" and yy < cy0 + 0.5):
                        xa = arr.x + px
            rp = rj["pins"][("a" if side == "top" else "b") + u[1]]
            conns.append((u, xa, res.x + rp[1]))
        # tracks: choose an order without Metal2 conflicts
        gap0, gap1 = (res.y1, cy1) if side == "top" else (cy0, res.y)
        ys = [gap0 + 0.85 + i * PITCH for i in range(len(conns))]
        assert ys[-1] + 0.85 <= gap1 + 1e-6, f"resistor jog channel too low ({side})"
        best = None
        for perm in itertools.permutations(range(len(conns))):
            ok = True
            for i, j in itertools.permutations(range(len(conns)), 2):
                ti, tj = ys[perm[i]], ys[perm[j]]
                _, xa_i, _ = conns[i]
                _, _, xr_j = conns[j]
                if abs(xa_i - xr_j) < PITCH:
                    # array stub of i spans [ti, edge] (top) and resistor stub of j spans [rtop, tj]
                    if (side == "top" and tj > ti - PITCH) or (side == "bot" and tj < ti + PITCH):
                        ok = False
                        break
            if ok:
                best = perm
                break
        assert best is not None, "no track order for the resistor jogs"
        for i, (u, xa, xr) in enumerate(conns):
            yt = ys[best[i]]
            net = f"{u}_s{side}"
            if side == "top":
                c.m2_stub(net, xa, yt - HW, cy1 + 0.3)
                c.m2_stub(net, xr, res.y1 - 0.3, yt + HW)
            else:
                c.m2_stub(net, xa, cy0 - 0.3, yt + HW)
                c.m2_stub(net, xr, yt - HW, res.y + 0.3)
            c.v12(xa, yt)
            c.v12(xr, yt)
            c.m1_track(net, yt, [xa, xr])

    # ------------------------------------------------------------------ sinks (R0): taps of their buses
    for net in ("x", "y", "xc", "yc"):
        yb = c.bus_tap(net, sink, net, bx[net])
        need(net, yb)

    # ------------------------------------------------------------------ R2: ncasc buses; loads north pins -> H2
    for net in ("x", "y", "xc", "yc", "voutp", "voutn", "vcmfb", "vbnc"):
        yb = c.bus_tap(net, ncasc, net, bx[net])
        need(net, yb)
    for pn in ("vcmfb", "dd", "lp", "ln"):
        c.pin_to_track(pn, loads, pn, "N", h2[pn])
    for pn in ("lp", "dd", "ln"):
        c.pin_to_track(pn, lcas, pn, "S", h2[pn])
    c.pin_to_track("vcm", pdsw, "vcm", "S", h2["vcm"])
    for net in ("ln", "lp", "dd"):
        xs = [x for (n, x, y1, y2) in c.m2v if n == net and y1 - 0.5 <= h2[net] <= y2 + 0.5]
        c.m1_track(net, h2[net], xs)
    for net in ("vcm", "vcmfb"):
        xs = [x for (n, x, y1, y2) in c.m2v if n == net and y1 - 0.5 <= h2[net] <= y2 + 0.5]
        c.m1_track(net, h2[net], xs + [bx[net]])
        c.track_drop(net, bx[net], h2[net])
        need(net, h2[net])

    # ------------------------------------------------------------------ R3 north pins and tails south pins -> H3
    c.pin_to_track("voutp", capl, "voutp", "N", h3["voutp"])
    c.pin_to_track("voutn", capl, "voutn", "N", h3["voutn"])
    for pn in ("voutp", "vcmfb", "voutn", "vbpc"):
        c.pin_to_track(pn, lcas, pn, "N", h3[pn])
    for pn in ("en_3v3", "voutp", "voutn"):
        c.pin_to_track(pn, pdsw, pn, "N", h3[pn])
    if "vbpc" in pdsw.pins:
        c.pin_to_track("vbpc", pdsw, "vbpc", "N", h3["vbpc"])
    for pn in ("vbn", "vbnc"):
        c.pin_to_track(pn, tails, pn, "S", h3[pn])
    for net in ("voutp", "voutn", "vcmfb", "vbpc", "en_3v3", "vbnc"):
        xs = [x for (n, x, y1, y2) in c.m2v if n == net and y1 - 0.5 <= h3[net] <= y2 + 0.5]
        c.m1_track(net, h3[net], xs + [bx[net]])
        c.track_drop(net, bx[net], h3[net])
        need(net, h3[net])
    # vbn: Metal3 straight down from the tails' pin to the sinks' vbn bus (track over the pin)
    xv = tails.pin("vbn", "S")[0][0]
    c.v23(xv, h3["vbn"])
    c.m1_track("vbn", h3["vbn"], [xv])
    yb = sink.buses("vbn")[0]
    c.v23(xv, yb)
    c.m3_track("vbn", xv, yb, h3["vbn"])
    # vbp: the unit array's vbp line (Metal2, left end) is under the track x of the tails' vbp pin
    xvbp = arr.x + [p for p in a_pins["vbp"] if p[1] < 5][0][1]
    xt = tails.pin("vbp", "N")[0][0]
    assert abs(xt - xvbp) < 0.02, (xt, xvbp)
    ytop_t = tails.y1 + 0.6
    c.m2_stub("vbp", xt, tails.y1 - 0.3, ytop_t + HW)
    c.v23(xt, ytop_t)
    c.v23(xvbp, arr.y + arr.h / 2)
    c.m3_track("vbp", xvbp, arr.y + arr.h / 2, ytop_t)
    # the tree's vbp bus: a Metal1 track in H3 from the vbp Metal3 track to a band-side drop onto the bus
    xb_vbp = BAND0 - PITCH
    c.v12(xvbp, h3["vbp"])
    c.v23(xvbp, h3["vbp"])
    c.m1_track("vbp", h3["vbp"], [xvbp, xb_vbp])
    c.track_drop("vbp", xb_vbp, h3["vbp"])
    yb = c.bus_tap("vbp", tree, "vbp", xb_vbp)
    c.m3_track("vbp", xb_vbp, h3["vbp"], yb)

    # ------------------------------------------------------------------ R4..R6 NMOS buses
    for net in ("ni", "vbpc"):
        need(net, c.bus_tap(net, tree, net, bx[net]))
    for pnet, net in (("iref", "iref"), ("ni", "ni"), ("voutp", "voutp"), ("vcm", "vcm"), ("voutn", "voutn"),
                      ("vbnc", "vbnc"), ("en_3v3", "en_3v3"), ("en_3v3_b", "en_b")):
        need(net, c.bus_tap(net, nsw, pnet, bx[net]))
    if nen is not None:
        for net in ("en_b", "en_3v3"):
            need(net, c.bus_tap(net, nen, net, bx[net]))

    # ------------------------------------------------------------------ IP (top, mirrored: pins face H7)
    for pn, net in (("en_b", "en_b"), ("vss", "DVSS")):
        for px, py in ip.pin(pn, "S"):
            c.m2_stub(net, px, ip.y + 0.3, h7[net] - HW)
            c.v12(px, h7[net])
    xs = [x for (n, x, y1, y2) in c.m2v if n == "en_b" and y1 - 0.5 <= h7["en_b"] <= y2 + 0.5]
    c.m1_track("en_b", h7["en_b"], xs + [bx["en_b"]])
    c.track_drop("en_b", bx["en_b"], h7["en_b"])
    need("en_b", h7["en_b"])
    xs = [x for (n, x, y1, y2) in c.m2v if n == "DVSS" and y1 - 0.5 <= h7["DVSS"] <= y2 + 0.5]
    c.m1_track("DVSS", h7["DVSS"], xs + [bx["DVSS_r"]])
    c.track_drop("DVSS", bx["DVSS_r"], h7["DVSS"])
    need("DVSS_r", h7["DVSS"])

    # ------------------------------------------------------------------ external pins and band tracks
    ext_top = {"voutp": "outp", "voutn": "outn", "vcm": "vcm", "vref": "vref", "iref": "iref", "en_3v3": "en_3v3"}
    for net, lab in ext_top.items():
        need(net, height)
        L.label(b, "m3", bx[net], height - 0.3, lab)
    need("ana", 0.0)
    L.label(b, "m3", bx["ana"], 0.3, "ana")
    for net, (lo, hi) in span.items():
        if net in bx:
            c.m3_track(net, bx[net], max(lo, 0.0 + HW), min(hi, height - HW))

    # ------------------------------------------------------------------ supplies
    # left tracks over the full height
    for net, x in SUP.items():
        c.m3_track(net, x, HW, height - HW, w=0.8)
        L.label(b, "m3", x, height - 0.3, net)
    # band supply tracks
    for net in ("DVSS_r", "DVDD_r"):
        lo, hi = span.get(net, (h0["DVSS"], h0["DVSS"]))
        c.m3_track(net, bx[net], min(lo, h0[net[:4]]), hi)
    # join left and right supplies on Metal1 tracks in H0
    for net in ("DVDD", "DVSS"):
        c.m1_track(net, h0[net], [SUP[net], bx[net + "_r"]])
        c.track_drop(net, SUP[net], h0[net])
        c.track_drop(net, bx[net + "_r"], h0[net])

    def ring_stub(inst, net, y, xr):
        """Metal1 from the left supply track to the cell's ring at x = xr (absolute), at height y."""
        x = SUP[net]
        L.m_box(b, "m1", x - HW, y - HW, xr + 0.2, y + HW)
        c.track_drop(net, x, y)

    # NMOS / passive cells on the left: ring centre 0.82 / label x from the outline
    ring_stub(sink, "DVSS", sink.y + 0.82, sink.x + 0.82)
    ring_stub(capl, "DVSS", capl.y + capl.h / 2, capl.x + 0.8)
    ring_stub(res, "DVSS", res.y + rj["pins"]["vss"][2], res.x + rj["pins"]["vss"][1])
    # PMOS cells on the left: ring centre 1.19 from the outline
    for inst in (loads, tails, ip):
        ring_stub(inst, "DVDD", inst.y + inst.h / 2, inst.x + 1.19)
    # unit array: its vdd line (Metal2, left end) -> Via2 -> Metal3 jog to the DVDD track
    xvdd = arr.x + [p for p in a_pins["vdd"] if p[1] < 5][0][1]
    yj = arr.y + arr.h / 2 - 3.0
    L.m_box(b, "m2", SUP["DVDD"] - HW, yj - HW, xvdd + HW, yj + HW)
    c.v23(SUP["DVDD"], yj)
    # cells on the right: drops from the band supply tracks onto their rings (south ring side)
    for inst, net in ((ncasc, "DVSS_r"), (tree, "DVSS_r"), (nsw, "DVSS_r")) + (((nen, "DVSS_r"),) if nen else ()):
        y = inst.y + 0.82
        c.v12(bx[net], y)
        c.v23(bx[net], y)
        need(net, y)
    for inst, net in ((pdsw, "DVDD_r"),):
        y = inst.y + 1.19
        c.v12(bx[net], y)
        c.v23(bx[net], y)
        need(net, y)
    # ncasc's vdd bus (drain of CYC) -> DVDD_r
    need("DVDD_r", c.bus_tap("DVDD", ncasc, "vdd", bx["DVDD_r"]))
    # load cascodes: Metal2 strap from their south ring side down to the loads' north ring side
    xs_ = lcas.x + 4.6
    c.m2_stub("DVDD", xs_, loads.y1 - 1.19, lcas.y + 1.19)
    c.v12(xs_, loads.y1 - 1.19)
    c.v12(xs_, lcas.y + 1.19)
    for net in ("DVSS_r", "DVDD_r"):
        lo, hi = span[net]
        c.m3_track(net, bx[net], min(lo, h0[net[:4]]), hi)

    # ------------------------------------------------------------------ outline
    L.m_box(b, "pr_bndry", 0.0, 0.0, x_right + 0.5, height)
    return dict(height=height, width=x_right + 0.5, bx=bx, insts=c.insts)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(R, "macros/gf180mcu_IOPadSingle2Diff/layout/klayout/s2d_core.gds")
    c = Core()
    info = build(c)
    errs = c.check()
    for e in errs:
        print("CHECK:", e)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    c.b.write(out)
    print(f"wrote {out}: {info['width']:.2f} x {info['height']:.2f} um, {len(errs)} spacing-check errors")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
