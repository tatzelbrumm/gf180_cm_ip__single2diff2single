# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Receiver PMOS arrays of bias_dist_pd (owner, 13 Dec 07:00: "The s16_bias_rx must get absorbed into matched
transistor arrays on l1 level"; specs from l2-slot, sheet g2-slot bias_dist_pd 1c3f2489).

One cell per receiver x (h0, h1, e): the legs PM_* of its gate line vpg_x plus the receiver's reference MPR_x
(diode, D = G = vpg_x), all W 24 L 4 as 4 islands of 6 um, common centroid; the legs' cascodes PC_* (W 12 L 1 as 2
islands of 6 um, gates vpcl_*) plus the receiver's cascode diode MPRC_x (D = G = vpc_x, S = vpg_x); the series nodes
c_* stay inside the cell. All pfet_06v0, bulk vdd. Rules: skill gate-line-mos-primitives (R1 gate lines, R2 via strips,
R3 one bus per net per channel and buses only as long as their landings, R5 local series nodes, R7 one 1 um end
dummy per line end, R8 taps, R10 pins where the nets are).

Bottom to top, one n-well, ring around:
  C0      bus channel: the cascode drains (d_*, ivcm) and vpc_x                  -> pins toward the bottom edge
  casc    one gate line, L 1: one poly segment per cascode gate net, each with one gate head (2 x 2 vias): the first
          segment's head at the west end, the middle segments' heads at their west starts, the MPRC segment last
          with its head at the east end; drains down (C0), sources up (C1)
  C1      c_* and vpg_x
  mirror A  gate line L 4, drains down (C1), sources up onto the tap strip
  tap     n+ strip with the facing source rows of both mirror lines on one Metal1 plate (R8)
  mirror B  gate line L 4, sources down onto the tap strip, drains up (C2)
  C2      c_* and vpg_x
The mirror lines carry 2 islands per device each, in the cascode line's columns: line A has in every column the leg
of the cascode below it (template rule G18), line B is line A turned by 180 degrees (point symmetry: every device's
centroid at the array centre, 2-D common centroid). Gate heads of the mirror lines at both ends, joined by a
vertical Metal2 line at each end inside the ring (owner, 9 Dec: "DO NOT REPLACE WITH ONLY POLY"); the east one runs
on to the vpg_x buses of C1 and C2 (diode join of MPR, and vpg_x's tie between the two channels; vpg_x pin). The c_*
buses of C1 and C2 are tied by one Metal1 strap each at the west side (R3). MPRC's drain bus (vpc_x, C0) goes up to its
gate head at the east end on Metal2 (diode join, vpc_x pin).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pmos_draw import Geo, R, fingers, new_layout, positions, snap, tap_ring  # noqa: E402
from pmos_rework import nvias, via_col, via_row  # noqa: E402

GX = 0.36            # island to island (DF.3a_MV)
TB = 0.25            # COMP edge to the first bus
BW, BP = 0.38, 0.66  # Metal2 bus width, pitch
WD = 1.0             # end dummy width
HG = 0.40            # gate pad to the outer island
PE = 0.22            # poly end cap
PS = 0.24            # poly space
M1S = 0.23


def rx_stack(mirror, casc, cell_name, bulk="vdd", ring_rows=1, port_order=None):
    """mirror: dict(gate, l, w, rows=[row A (bottom line), row B], devs={key: (device name, drain net)}).
    casc: dict(l, w, segs=[dict(gate, islands=[(device, source net, drain net)])]), the last segment is the cascode
    diode (its gate head at the east end, its drain bus joined to it)."""
    ly = new_layout()
    top = ly.create_cell(cell_name)
    g = Geo(ly, top)
    gate_m, Lm, wm = mirror["gate"], mirror["l"], mirror["w"]
    Lc, wc = casc["l"], casc["w"]
    rowA, rowB = mirror["rows"]
    assert len(rowA) == len(rowB)
    segs = casc["segs"]
    diode_c = segs[-1]
    vpc = diode_c["gate"]
    pins, devs = [], []

    def pin(lay, name, x, y):
        g.label(lay + "_label", name, x, y)
        pins.append(dict(name=name, layer=lay, x=round(x, 3), y=round(y, 3)))

    # ---- x layout ---------------------------------------------------------------------------------------------
    # the cascode line sets the columns: W dummy, segments (head pads in the gaps before the middle segments), E dummy,
    # MPRC head; both mirror lines use the same island columns, with the same leg in each column above its cascode
    # (template rule G18: per column the mirror drain and the cascode source are one node, the stubs merge in C1)
    pw_c = 0.90
    isl_c, seg_x, heads_c = [], [], []
    x = 0.0
    for i, sg in enumerate(segs):
        if i > 0:
            head_here = i < len(segs) - 1
            prev_end = isl_c[-1][1]
            if head_here:
                p1 = round(prev_end + PE + PS, 3)
                heads_c.append((i, p1, round(p1 + pw_c, 3)))
                x = round(p1 + pw_c + HG, 3)
            else:
                x = round(prev_end + PE + PS + PE, 3)
        x1s = x
        for (dev, sn, dn) in sg["islands"]:
            isl_c.append((x, round(x + wc, 3), dev, sn, dn, i))
            x = round(x + wc + GX, 3)
        seg_x.append((x1s, round(x - GX, 3)))
    dcW, dcE = round(isl_c[0][0] - GX - WD, 3), round(isl_c[-1][1] + GX, 3)
    heads_c.insert(0, (0, round(dcW - HG - pw_c, 3), round(dcW - HG, 3)))
    heads_c.append((len(segs) - 1, round(dcE + WD + HG, 3), round(dcE + WD + HG + pw_c, 3)))
    nm = len(rowA)
    assert nm == len(isl_c) and wm == wc, "one mirror island per cascode island and column"
    dn_of = {k: v[1] for k, v in mirror["devs"].items()}
    for k in range(nm):
        assert dn_of[rowA[k]] == isl_c[k][3], ("column", k, "mirror A drain must be its cascode's source")
    xm = [isl_c[k][0] for k in range(nm)]
    dmW, dmE = dcW, dcE                                           # mirror dummies in the same columns
    pw_m = 0.38
    hmW = (round(dmW - HG - pw_m, 3), round(dmW - HG, 3))         # mirror head pads
    hmE = (round(dmE + WD + HG, 3), round(dmE + WD + HG + pw_m, 3))

    # ---- nets per channel --------------------------------------------------------------------------------------
    c_nets = list(dict.fromkeys([dn_of[k] for k in rowA]))                    # C1 / C2 nets (c_* and vpg)
    c0_nets = list(dict.fromkeys([d for (_, _, _, _, d, _) in isl_c]))
    straps = [n for n in c_nets if n != gate_m]                               # c_* tied C1 <-> C2 at the west

    # ---- y layout ----------------------------------------------------------------------------------------------
    def chan(nb):
        return TB + nb * BP - (BP - BW) + TB
    y = 0.0
    yb0 = round(y + M1S, 3)                                       # C0: first bus 0.23 above the ring's Metal1
    yc = round(yb0 + len(c0_nets) * BP - (BP - BW) + TB, 3)       # cascode line COMP bottom
    hc = round(0.88 + Lc, 3)
    yb1 = round(yc + hc + TB, 3)                                  # C1 first bus
    ya = round(yc + hc + chan(len(c_nets)), 3)                    # mirror A COMP bottom
    hm = round(0.88 + Lm, 3)
    tw = R["ring_w"]
    yt1 = round(ya + hm + R["ring_gap"], 3)                       # tap strip
    yt2 = round(yt1 + tw, 3)
    yb_ = round(yt2 + R["ring_gap"], 3)                           # mirror B COMP bottom
    yb2 = round(yb_ + hm + TB, 3)                                 # C2 first bus
    ytop = round(yb2 + len(c_nets) * BP - (BP - BW) + M1S, 3)     # ring inner edge at the top

    def bus_y(base, nets, net):
        return round(base + nets.index(net) * BP, 3)              # bottom of the bus

    # ---- lines ---------------------------------------------------------------------------------------------------
    stubs = {0: [], 1: [], 2: []}           # channel -> (x1, x2, net, side "lo"/"hi", strip y)

    def island(x1, x2, yb, L):
        f = fingers(g, x1, yb, round(x2 - x1, 3), L, 1, "p", "h", implant=False)
        return f["sd_c"][0], f["sd_c"][1]                         # bottom / top strip centres
    # cascode line: drains down (C0), sources up (C1)
    ga_c, gb_c = round(yc + 0.44, 3), round(yc + 0.44 + Lc, 3)
    for (x1, x2, dev, sn, dn, si) in isl_c:
        sb, st = island(x1, x2, yc, Lc)
        stubs[0].append((x1, x2, dn, "hi", sb))
        stubs[1].append((x1, x2, sn, "lo", st))
    for (x1, _) in ((dcW, 0), (dcE, 0)):
        island(x1, round(x1 + WD, 3), yc, Lc)
        g.box("m1", x1, 0.0, round(x1 + WD, 3), round(yc + hc, 3))      # dummy plate down to the ring
    # cascode poly segments with their heads
    for i, sg in enumerate(segs):
        sx1, sx2 = seg_x[i]
        hs = [h for h in heads_c if h[0] == i]
        x_lo = min([sx1 - PE] + [h[1] for h in hs])
        x_hi = max([sx2 + PE] + [h[2] for h in hs])
        if i == 0:
            x_lo = min(x_lo, dcW - PE)
        if i == len(segs) - 1:
            x_hi = max(x_hi, dcE + WD + PE)
        g.box("poly", round(x_lo, 3), ga_c, round(x_hi, 3), gb_c)
    vias_head = []
    for (i, p1, p2) in heads_c:
        for xx in positions(p1, p2, R["co"], R["co_pitch"], 0.07):
            for yy in positions(ga_c, gb_c, R["co"], R["co_pitch"], 0.07):
                g.box("contact", xx, yy, xx + R["co"], yy + R["co"])
        g.box("m1", p1, ga_c, p2, gb_c)
        nx, ny = nvias(p2 - p1, 4), nvias(Lc, 4)
        for k in range(ny):
            yv = round((ga_c + gb_c) / 2 + (k - (ny - 1) / 2) * 0.52, 3)
            via_row(g, p1, p2, yv, nx)
        h2 = round(ny * 0.52 - 0.26 + 0.12, 3)
        g.box("m2", p1, round((ga_c + gb_c) / 2 - h2 / 2, 3), p2, round((ga_c + gb_c) / 2 + h2 / 2, 3))
        vias_head.append((segs[i]["gate"], nx * ny))
    # mirror lines
    yA_s, yB_s = None, None
    for r_, (row, yl, o) in enumerate(((rowA, ya, "A"), (rowB, yb_, "B"))):
        for k, key in enumerate(row):
            sb, st = island(xm[k], round(xm[k] + wm, 3), yl, Lm)
            dn = dn_of[key]
            if o == "A":                                          # drains down, sources up
                stubs[1].append((xm[k], round(xm[k] + wm, 3), dn, "hi", sb))
                yA_s = st
            else:                                                 # sources down, drains up
                stubs[2].append((xm[k], round(xm[k] + wm, 3), dn, "lo", st))
                yB_s = sb
        for x1 in (dmW, dmE):
            island(x1, round(x1 + WD, 3), yl, Lm)
        ga, gb = round(yl + 0.44, 3), round(yl + 0.44 + Lm, 3)
        g.box("poly", hmW[0], ga, hmE[1], gb)
        for (p1, p2) in (hmW, hmE):
            xc_ = round((p1 + p2) / 2, 3)
            for yy in positions(ga, gb, R["co"], R["co_pitch"], 0.07):
                g.box("contact", xc_ - 0.11, yy, xc_ + 0.11, yy + 0.22)
            g.box("m1", p1, ga, p2, gb)
            nv = nvias(Lm, 7)
            via_col(g, xc_, ga, gb, nv)
            vias_head.append((gate_m, nv))
    # tap strip and the source plate between the mirror lines (dummies included)
    xp1, xp2 = dmW, round(dmE + WD, 3)
    g.box("comp", xp1, yt1, xp2, yt2)
    g.box("nplus", xp1 - R["imp_enc"], yt1 - R["imp_enc"], xp2 + R["imp_enc"], yt2 + R["imp_enc"])
    for xx in positions(xp1, xp2, R["co"], R["co_pitch"], R["co_enc"]):
        g.box("contact", xx, yt1 + (tw - R["co"]) / 2, xx + R["co"], yt1 + (tw + R["co"]) / 2)
    g.box("m1", xp1, round(yA_s - 0.19, 3), xp2, round(yB_s + 0.19, 3))
    for x1 in (dmW, dmE):                                         # mirror dummies: plates over both islands
        g.box("m1", x1, ya, round(x1 + WD, 3), round(yb_ + hm, 3))
    # p+ implant per line
    for (yl, h, x1, x2) in ((yc, hc, dcW, dcE + WD), (ya, hm, dmW, dmE + WD), (yb_, hm, dmW, dmE + WD)):
        # along the gate poly the implant reaches 0.23 beyond the COMP (PP.5a), across it 0.16
        g.box("pplus", round(x1 - R["imp_gate"], 3), round(yl - R["imp_enc"], 3), round(x2 + R["imp_gate"], 3),
              round(yl + h + R["imp_enc"], 3))

    # ---- stubs and buses ---------------------------------------------------------------------------------------
    base = {0: yb0, 1: yb1, 2: yb2}
    nets_of = {0: c0_nets, 1: c_nets, 2: c_nets}
    land = {c: {} for c in base}
    reduced = []
    for c in base:
        los = [s for s in stubs[c] if s[3] == "lo"]
        his = [s for s in stubs[c] if s[3] == "hi"]
        out = []
        for (x1, x2, net, side, sy) in los:
            out.append((x1, x2, net, side, sy))
        for (x1, x2, net, side, sy) in his:
            # an upper stub must not cross a lower stub of another net that reaches a higher bus (R2: move first,
            # then shrink): keep the largest part of the island clear of such stubs by 0.23 um
            by = bus_y(base[c], nets_of[c], net)
            free = [(x1, x2)]
            for (a1, a2, n2, _, _) in los:
                if n2 == net or bus_y(base[c], nets_of[c], n2) < by:
                    continue
                nf_ = []
                for (f1, f2) in free:
                    if a2 + M1S <= f1 or a1 - M1S >= f2:
                        nf_.append((f1, f2))
                        continue
                    if a1 - M1S > f1:
                        nf_.append((f1, round(a1 - M1S, 3)))
                    if a2 + M1S < f2:
                        nf_.append((round(a2 + M1S, 3), f2))
                free = nf_
            free = [f for f in free if f[1] - f[0] >= 0.38]
            assert free, ("no room for a stub", net, x1)
            f1, f2 = max(free, key=lambda f: f[1] - f[0])
            if (f1, f2) != (x1, x2):
                reduced.append((net, round(x2 - x1, 2), round(f2 - f1, 2)))
            out.append((f1, f2, net, side, sy))
        for (x1, x2, net, side, sy) in out:
            by = bus_y(base[c], nets_of[c], net)
            if side == "hi":                                      # from the line above, down to the bus
                g.box("m1", x1, by, x2, round(sy + 0.19, 3))
            else:
                g.box("m1", x1, round(sy - 0.19, 3), x2, round(by + BW, 3))
            n = nvias(x2 - x1, 40)
            via_row(g, x1, x2, round(by + BW / 2, 3), n)
            a, b = land[c].get(net, (1e9, -1e9))
            land[c][net] = (min(a, x1), max(b, x2))
    # straps (west): c_* of C1 and C2
    xs_ = []
    xw = min(hmW[0], heads_c[0][1])
    for k, net in enumerate(straps):
        xs_.append(round(xw - 0.30 - 0.45 - k * 0.90, 3))         # strap centres, 0.90 pitch (2-via pads)
    for c in (1, 2):
        for k, net in enumerate(straps):
            a, b = land[c][net]
            land[c][net] = (min(a, xs_[k] - 0.45), b)
    xg_e = round((hmE[0] + hmE[1]) / 2, 3)
    for c in (1, 2):
        a, b = land[c][gate_m]
        land[c][gate_m] = (a, max(b, xg_e + 0.19))
    x_vpc = round((heads_c[-1][1] + heads_c[-1][2]) / 2, 3)
    a, b = land[0][vpc]
    land[0][vpc] = (a, max(b, x_vpc + 0.19))
    for c in base:
        for net, (a, b) in land[c].items():
            by = bus_y(base[c], nets_of[c], net)
            g.box("m2", round(a, 3), by, round(b, 3), round(by + BW, 3))
    for k, net in enumerate(straps):
        y1 = bus_y(yb1, c_nets, net)
        y2 = bus_y(yb2, c_nets, net)
        g.box("m1", xs_[k] - 0.19, y1, xs_[k] + 0.19, round(y2 + BW, 3))
        for by in (y1, y2):
            g.box("m1", xs_[k] - 0.45, by, xs_[k] + 0.45, round(by + BW, 3))
            via_row(g, xs_[k] - 0.45, xs_[k] + 0.45, round(by + BW / 2, 3), 2)
    # gate lines (Metal2 over the head vias): west from head A to head B, east from the vpg bus of C1 to that of C2
    xg_w = round((hmW[0] + hmW[1]) / 2, 3)
    g.box("m2", xg_w - 0.19, round(ya + 0.44, 3), xg_w + 0.19, round(yb_ + 0.44 + Lm, 3))
    yv1 = bus_y(yb1, c_nets, gate_m)
    yv2 = bus_y(yb2, c_nets, gate_m)
    g.box("m2", xg_e - 0.19, yv1, xg_e + 0.19, round(yv2 + BW, 3))
    # MPRC diode: vpc bus up to its head
    yvc = bus_y(yb0, c0_nets, vpc)
    g.box("m2", x_vpc - 0.19, yvc, x_vpc + 0.19, round((ga_c + gb_c) / 2, 3))

    # ---- ring --------------------------------------------------------------------------------------------------
    x1r = round(min(xs_[-1] - 0.45 if xs_ else xw, xw) - 0.30, 3)
    x2r = round(max(hmE[1], heads_c[-1][2]) + 0.30, 3)
    ring = tap_ring(g, x1r, 0.0, x2r, ytop, "p", rows=ring_rows)
    rw = round(0.0 - ring[1], 3)

    # ---- pins, devices -----------------------------------------------------------------------------------------
    pin("m1", bulk, (ring[0] + ring[2]) / 2, ring[1] + rw / 2)
    pin("m2", gate_m, xg_e, round((yv1 + yv2 + BW) / 2, 3))
    pin("m2", vpc, x_vpc, round(yvc + BW / 2, 3))
    for net in c0_nets:
        if net == vpc:
            continue
        a, b = land[0][net]
        pin("m2", net, round(a + 0.30, 3), round(bus_y(yb0, c0_nets, net) + BW / 2, 3))
    for (i, p1, p2) in heads_c[:-1]:
        pin("m2", segs[i]["gate"], round((p1 + p2) / 2, 3), round((ga_c + gb_c) / 2, 3))
    for key, (dev, dn) in mirror["devs"].items():
        n = sum(row.count(key) for row in (rowA, rowB))
        devs.append((dev, dn, gate_m, bulk, bulk, round(n * wm, 3), Lm, n))
    devs.append(("DM", bulk, gate_m, bulk, bulk, 4 * WD, Lm, 4))
    cdev = {}
    for (x1, x2, dev, sn, dn, si) in isl_c:
        e = cdev.setdefault(dev, dict(s=sn, d=dn, g=segs[si]["gate"], n=0))
        e["n"] += 1
    for dev, e in cdev.items():
        devs.append((dev, e["d"], e["g"], e["s"], bulk, round(e["n"] * wc, 3), Lc, e["n"]))
    devs.append(("DCW", bulk, segs[0]["gate"], bulk, bulk, WD, Lc, 1))
    devs.append(("DCE", bulk, vpc, bulk, bulk, WD, Lc, 1))
    ports = list(port_order) if port_order else list(dict.fromkeys(p["name"] for p in pins))
    bb = top.dbbox()
    info = dict(cell=cell_name, kind="rx_stack", mirror_rows=[rowA, rowB], mirror_devs=mirror["devs"],
                casc=[dict(gate=s["gate"], islands=[i[0] for i in s["islands"]]) for s in segs],
                vias_heads=vias_head, stubs_reduced=reduced,
                dummies=[dict(name="DM", d=bulk, g=gate_m, s=bulk, w=4 * WD, l=Lm, nf=4,
                              note="4 islands of 1 um: one at each end of both mirror lines"),
                         dict(name="DCW", d=bulk, g=segs[0]["gate"], s=bulk, w=WD, l=Lc, nf=1,
                              note="west end of the cascode line"),
                         dict(name="DCE", d=bulk, g=vpc, s=bulk, w=WD, l=Lc, nf=1, note="east end of the cascode line")],
                bbox=[round(bb.left, 3), round(bb.bottom, 3), round(bb.right, 3), round(bb.top, 3)],
                size=[round(bb.width(), 3), round(bb.height(), 3)], pins=pins, devices=devs)
    return ly, top, info, ports


# ---- the three receivers (l2-slot's specs, 13 Dec) -----------------------------------------------------------------
def _mirror(gate, devs, rowA, rowB):
    return dict(gate=gate, l=4.0, w=6.0, rows=[rowA, rowB], devs=devs)


def bd_rxh0_pmos(cell_name="bd_rxh0_pmos"):
    m = _mirror("vpg_h0", {"X": ("PM_s2d_iref_hb", "c_s2d_iref_hb"), "Y": ("PM_d2s_iref_hb", "c_d2s_iref_hb"),
                           "R": ("MPR_h0", "vpg_h0")},
                list("XXYYRR"), list("RRYYXX"))
    c = dict(l=1.0, w=6.0, segs=[
        dict(gate="vpcl_s2d_hb", islands=[("PC_s2d_iref_hb", "c_s2d_iref_hb", "d_s2d_iref")] * 2),
        dict(gate="vpcl_d2s_hb", islands=[("PC_d2s_iref_hb", "c_d2s_iref_hb", "d_d2s_iref")] * 2),
        dict(gate="vpc_h0", islands=[("MPRC_h0", "vpg_h0", "vpc_h0")] * 2)])
    return rx_stack(m, c, cell_name, port_order=["vpg_h0", "vpc_h0", "vpcl_s2d_hb", "vpcl_d2s_hb", "d_s2d_iref",
                                                 "d_d2s_iref", "vdd"])


def bd_rxh1_pmos(cell_name="bd_rxh1_pmos"):
    m = _mirror("vpg_h1", {"I": ("PM_irb_hb", "c_irb_hb"), "V": ("PM_ivcm_hb", "c_ivcm_hb"),
                           "R": ("MPR_h1", "vpg_h1")},
                list("IVVIRR"), list("RRIVVI"))
    pi, pv = ("PC_irb_hb", "c_irb_hb", "d_irb"), ("PC_ivcm_hb", "c_ivcm_hb", "ivcm")
    c = dict(l=1.0, w=6.0, segs=[
        dict(gate="vpcl_irb_hb", islands=[pi, pv, pv, pi]),
        dict(gate="vpc_h1", islands=[("MPRC_h1", "vpg_h1", "vpc_h1")] * 2)])
    return rx_stack(m, c, cell_name, port_order=["vpg_h1", "vpc_h1", "vpcl_irb_hb", "d_irb", "ivcm", "vdd"])


def bd_rxe_pmos(cell_name="bd_rxe_pmos"):
    m = _mirror("vpg_e", {"I": ("PM_irb_ext", "c_irb_ext"), "V": ("PM_ivcm_ext", "c_ivcm_ext"),
                          "S": ("PM_s2d_iref_ext", "c_s2d_iref_ext"), "D": ("PM_d2s_iref_ext", "c_d2s_iref_ext"),
                          "R": ("MPR_e", "vpg_e")},
                list("IVVISSDDRR"), list("RRDDSSIVVI"))
    pi, pv = ("PC_irb_ext", "c_irb_ext", "d_irb"), ("PC_ivcm_ext", "c_ivcm_ext", "ivcm")
    c = dict(l=1.0, w=6.0, segs=[
        dict(gate="vpcl_irb_ext", islands=[pi, pv, pv, pi]),
        dict(gate="vpcl_s2d_ext", islands=[("PC_s2d_iref_ext", "c_s2d_iref_ext", "d_s2d_iref")] * 2),
        dict(gate="vpcl_d2s_ext", islands=[("PC_d2s_iref_ext", "c_d2s_iref_ext", "d_d2s_iref")] * 2),
        dict(gate="vpc_e", islands=[("MPRC_e", "vpg_e", "vpc_e")] * 2)])
    return rx_stack(m, c, cell_name, port_order=["vpg_e", "vpc_e", "vpcl_irb_ext", "vpcl_s2d_ext", "vpcl_d2s_ext",
                                                 "d_irb", "ivcm", "d_s2d_iref", "d_d2s_iref", "vdd"])
