# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Owner's review of the PMOS primitives (2026-12-09): the loads, load cascodes, BG cascodes and the slot start-up
devices redrawn by the rules of the skill `gate-line-mos-primitives` (l1-nmos-arrays, 9 Dec):

- R1 gate lines: every finger is one COMP island with W along x; the islands of one gate net and L sit side by
  side on ONE horizontal poly line (gates connected by abutment), source row on one side, drain row on the other.
- R2 two to four vias per terminal: the Metal1 stub from a contact row to its Metal2 bus is as wide as a row of n
  vias (0.38 / 0.90 / 1.42 / 1.94 um for 1 / 2 / 3 / 4) and lands with n vias.
- R3 one bus per net per channel; a net with buses in two channels gets one Metal1 strap at the side.
- R7 narrow end dummies (1 um, same L, the line's gate), D = S = bulk, tied by one Metal1 plate.
- Pins (owner, 9 Dec: "the pins do not have to be on top"; the l2 agents move them freely): a label on the bus or
  strap where the net already is; no Metal2 line runs to an edge just to carry a pin.

gate_lines(): the generic gate-line cell (loads, load cascodes). vstack(): rows on common vertical gate fingers with
the gate strap between groups (BG cascodes: strap in the middle, the two rows mirror images; slot start-up devices:
two gates, long L, stacked).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pmos_draw import Geo, R, fingers, new_layout, positions, snap, tap_ring  # noqa: E402

GX = 0.36            # island to island (DF.3a_MV)
TB = 0.25            # COMP edge to the first bus (stub top 0.24 from the facing row's Metal1)
BUS_W, BUS_P = 0.38, 0.66   # Metal2 bus: width, pitch (space 0.28)
VP = 0.52            # via pitch (0.26 + 0.26)
G_CO = 0.45          # gate contact column centre to the neighbouring COMP (contact 0.34 from COMP, Metal1 0.26)
MID_GAP = 1.00       # island gap around a gate head in the middle of a line (its Metal2 line 0.31 from the buses)


def stub_w(n):
    return round(n * VP - 0.14, 3)


def nvias(w, nmax=4):
    return max(1, min(nmax, int((w + 0.14 + 1e-6) / VP)))


def via_row(g, x1, x2, yc, n):
    """n Via1 in a row along x, centred in [x1, x2], centre height yc."""
    span = n * 0.26 + (n - 1) * 0.26
    xs = snap((x1 + x2) / 2 - span / 2)
    for i in range(n):
        x = round(xs + i * VP, 3)
        g.box("via1", x, yc - 0.13, x + 0.26, yc + 0.13)


def via_col(g, xc, y1, y2, n):
    span = n * 0.26 + (n - 1) * 0.26
    ys = snap((y1 + y2) / 2 - span / 2)
    for i in range(n):
        y = round(ys + i * VP, 3)
        g.box("via1", xc - 0.13, y, xc + 0.13, y + 0.26)


def _tracks(intervals):
    """Greedy interval colouring: intervals {net: (x1, x2)} -> {net: track index}; non-overlapping nets share."""
    out, ends = {}, []
    for net, (a, b) in sorted(intervals.items(), key=lambda kv: kv[1][0]):
        for t, e in enumerate(ends):
            if a > e + R["m2_sp"] + 1e-6:
                out[net], ends[t] = t, b
                break
        else:
            out[net] = len(ends)
            ends.append(b)
    return out


def gate_lines(lines, cell_name, bulk="vdd", w_dum=1.0, nv_max=4, ring_rows=1, gate_at="ends", strap_side=None,
               port_order=None, gate_pin="m2", equal_buses=False):
    """Gate-line cell. lines: bottom to top, each dict(gate, l, islands=[dict(dev, w, s, d, flip=False)],
    orient=+1 (source row below the line, drain row above) or -1).
    gate_at: "ends" (contact columns beyond both end dummies; one Metal1 strip at each end joins the lines' gates) or
    "mid" (one contact column in the middle of every line, between island len//2 - 1 and len//2; one Metal1 strap in
    the vertical centre joins them).
    Channels: below line 0, between neighbouring lines, above the last line. A side whose nets are all `bulk` has no
    bus: its rows run straight into the n+ ring. Every other net gets a Metal2 bus per channel (nets that do not
    overlap in x share a track); each island's row reaches its bus by a Metal1 stub with up to nv_max vias. On a
    shared channel the lower line's stubs sit at the island's left part, the upper line's at the right part
    (`flip` swaps it, for mirror symmetry about the vertical centre line). A net with buses in two channels is
    joined by a Metal1 strap at the side given by strap_side[net] ("W" / "E").
    """
    strap_side = dict(strap_side or {})
    ly = new_layout()
    top = ly.create_cell(cell_name)
    g = Geo(ly, top)
    pins, devs = [], []

    def pin(lay, name, xx, yy):
        g.label(lay + "_label", name, xx, yy)
        pins.append(dict(name=name, layer=lay, x=round(xx, 3), y=round(yy, 3)))

    # ---- x layout of a line (all lines share the x pattern of their own islands) ----------------------------------
    plan = []
    for ln in lines:
        isl = [dict(i) for i in ln["islands"]]
        k_mid = len(isl) // 2
        x = 0.0
        dl = (0.0, w_dum)
        x = w_dum + GX
        xc_mid = None
        for k, d in enumerate(isl):
            if gate_at == "mid" and k == k_mid:
                x = round(x - GX + MID_GAP, 3)
                xc_mid = round(x - MID_GAP / 2, 3)
            d["x0"], d["x1"] = round(x, 3), round(x + d["w"], 3)
            x = round(x + d["w"] + GX, 3)
        dr = (round(x, 3), round(x + w_dum, 3))
        plan.append(dict(isl=isl, dl=dl, dr=dr, xc_mid=xc_mid))
    # centre all lines on the widest
    xmax = max(p["dr"][1] for p in plan)
    for p in plan:
        off = round((xmax - p["dr"][1]) / 2, 3)
        if off:
            p["dl"] = (p["dl"][0] + off, p["dl"][1] + off)
            p["dr"] = (p["dr"][0] + off, p["dr"][1] + off)
            for d in p["isl"]:
                d["x0"], d["x1"] = round(d["x0"] + off, 3), round(d["x1"] + off, 3)
            if p["xc_mid"] is not None:
                p["xc_mid"] = round(p["xc_mid"] + off, 3)
    x_gl = round(min(p["dl"][0] for p in plan) - G_CO, 3) if gate_at == "ends" else None
    x_gr = round(max(p["dr"][1] for p in plan) + G_CO, 3) if gate_at == "ends" else None

    # ---- sides and channels --------------------------------------------------------------------------------------
    n = len(lines)
    side_nets = []                               # per line: {"bot": [...], "top": [...]}
    for i, ln in enumerate(lines):
        o = ln.get("orient", 1)
        s_side, d_side = ("bot", "top") if o == 1 else ("top", "bot")
        sn = {"bot": [], "top": []}
        for d in plan[i]["isl"]:
            for side, net in ((s_side, d["s"]), (d_side, d["d"])):
                if net not in sn[side]:
                    sn[side].append(net)
        side_nets.append(sn)
    # channel c: below line c (c = 0 .. n), i.e. channel 0 under line 0, channel n above line n-1
    chan_nets = []
    for c in range(n + 1):
        nets = []
        if c > 0:
            nets += [x for x in side_nets[c - 1]["top"] if x not in nets]
        if c < n:
            nets += [x for x in side_nets[c]["bot"] if x not in nets]
        outer = c in (0, n)
        nets = [x for x in nets if not (outer and x == bulk)]
        chan_nets.append(nets)
    assert all(bulk not in chan_nets[c] for c in range(1, n)), "bulk on an inner channel: not supported"

    # stubs: per (channel, line, island) the x range and via count
    def stub_x(d, lower):
        nv = nvias(d["w"], nv_max)
        sw = stub_w(nv)
        left = lower != bool(d.get("flip"))
        return (d["x0"], round(d["x0"] + sw, 3), nv) if left else (round(d["x1"] - sw, 3), d["x1"], nv)

    stubs = {c: [] for c in range(n + 1)}        # (net, x1, x2, nv, line, side)
    for i, ln in enumerate(lines):
        o = ln.get("orient", 1)
        for d in plan[i]["isl"]:
            for side, net in ((("bot", d["s"]), ("top", d["d"])) if o == 1 else (("bot", d["d"]), ("top", d["s"]))):
                c = i if side == "bot" else i + 1
                if net not in chan_nets[c]:
                    continue
                x1, x2, nv = stub_x(d, lower=(side == "top"))
                stubs[c].append(dict(net=net, x1=x1, x2=x2, nv=nv, line=i, side=side))
    # strap x positions (outside everything on the line ends)
    x_lo = min(p["dl"][0] for p in plan)
    x_hi = max(p["dr"][1] for p in plan)
    if gate_at == "ends":
        x_lo, x_hi = x_gl - 0.19, x_gr + 0.19
    strap_x = {}
    multi = {net for net in set(sum(chan_nets, [])) if sum(net in cn for cn in chan_nets) > 1}
    for net in multi:
        sd_ = strap_side.get(net, "W")
        strap_x[net] = round(x_lo - 0.23 - 0.45, 3) if sd_ == "W" else round(x_hi + 0.23 + 0.45, 3)
    # tracks per channel
    trk = {}
    for c in range(n + 1):
        iv = {}
        for s_ in stubs[c]:
            a, b = iv.get(s_["net"], (1e9, -1e9))
            iv[s_["net"]] = (min(a, s_["x1"]), max(b, s_["x2"]))
        for net in list(iv):
            if net in strap_x:
                a, b = iv[net]
                iv[net] = (min(a, strap_x[net] - 0.45), max(b, strap_x[net] + 0.45))
        if equal_buses and iv:
            # owner (9 Dec, pmos_s2d_loads): "make the horizontal dd, ln, lp metal1 lines equal length (for
            # symmetry)": every bus of the channel spans the same x range (one track each)
            a = min(v[0] for v in iv.values())
            b = max(v[1] for v in iv.values())
            iv = {net: (a, b) for net in iv}
        trk[c] = (_tracks(iv), iv)

    # ---- y layout ------------------------------------------------------------------------------------------------
    def chan_h(c):
        nt = (max(trk[c][0].values()) + 1) if trk[c][0] else 0
        return nt
    y = 0.0
    ycomp = []
    chan_y = {}
    for c in range(n + 1):
        nt = chan_h(c)
        if c == 0:
            y0 = 0.0
            ybus0 = y0 + 0.23 if nt else None                 # ring inner edge at y = 0
            yc_top = (ybus0 + nt * BUS_P - (BUS_P - BUS_W) + TB) if nt else R["ring_gap"]
            chan_y[c] = ybus0
            y = round(yc_top, 3)
        else:
            ln = lines[c - 1]
            ytop = round(y + 0.88 + ln["l"], 3)
            ycomp.append((y, ytop))
            if c < n:
                ybus0 = round(ytop + TB, 3) if nt else None
                chan_y[c] = ybus0
                y = round(ytop + (TB + nt * BUS_P - (BUS_P - BUS_W) + TB if nt else GX + 0.04), 3)
            else:
                ybus0 = round(ytop + TB, 3) if nt else None
                chan_y[c] = ybus0
                y_ring_top = round((ybus0 + nt * BUS_P - (BUS_P - BUS_W) + 0.23) if nt else ytop + R["ring_gap"], 3)

    def bus_y(c, net):
        return round(chan_y[c] + trk[c][0][net] * BUS_P, 3)      # bottom of the bus

    # ---- draw lines ----------------------------------------------------------------------------------------------
    vias_per_stub = []
    for i, ln in enumerate(lines):
        yb, yt = ycomp[i]
        L = ln["l"]
        p = plan[i]
        ga, gb = round(yb + 0.44, 3), round(yb + 0.44 + L, 3)
        yr_b, yr_t = round(yb + 0.18, 3), round(yb + 0.44 + L + 0.26, 3)   # contact row centres
        allx = [p["dl"], p["dr"]] + [(d["x0"], d["x1"]) for d in p["isl"]]
        for (a, b) in allx:
            fingers(g, a, yb, round(b - a, 3), L, 1, "p", "h", implant=False)
        # poly line
        if gate_at == "ends":
            px1, px2 = x_gl - 0.18, x_gr + 0.18
        else:
            px1, px2 = p["dl"][0] - R["endcap"], p["dr"][1] + R["endcap"]
        g.box("poly", px1, ga, px2, gb)
        # gate contacts
        cols = [x_gl, x_gr] if gate_at == "ends" else [p["xc_mid"]]
        nvh = max(1, min(nv_max, int((L - 0.12 + 0.26 + 1e-6) / VP)))      # vias on each gate head
        for xc in cols:
            for yy in positions(ga, gb, R["co"], R["co_pitch"], 0.07):
                g.box("contact", xc - 0.11, yy, xc + 0.11, yy + R["co"])
            g.box("m1", xc - 0.19, ga, xc + 0.19, gb)
            via_col(g, xc, ga, gb, nvh)
            g.box("m2", xc - 0.19, (ga + gb) / 2 - stub_w(nvh) / 2, xc + 0.19, (ga + gb) / 2 + stub_w(nvh) / 2)
            vias_per_stub.append(("gate head", ln["gate"], nvh))
        # end dummies: one plate over the island, to the ring on the outer side
        o = ln.get("orient", 1)
        for (a, b) in (p["dl"], p["dr"]):
            g.box("m1", a, yb - 0.01, b, yt + 0.01)
            if i == 0:
                g.box("m1", a, 0.0, b, yb)
            if i == n - 1:
                g.box("m1", a, yt, b, y_ring_top)
        devs.append((f"DUM{i}", bulk, ln["gate"], bulk, bulk, 2 * w_dum, L, 2))
        # islands: rows to buses or to the ring
        for d in p["isl"]:
            for side, net in ((("bot", d["s"]), ("top", d["d"])) if o == 1 else (("bot", d["d"]), ("top", d["s"]))):
                c = i if side == "bot" else i + 1
                yr = yr_b if side == "bot" else yr_t
                if net not in chan_nets[c]:
                    assert net == bulk and c in (0, n), (net, c)
                    if side == "bot":
                        g.box("m1", d["x0"], 0.0, d["x1"], yr)
                    else:
                        g.box("m1", d["x0"], yr, d["x1"], y_ring_top)
                    continue
                st = [s_ for s_ in stubs[c] if s_["line"] == i and s_["side"] == side and s_["x1"] >= d["x0"] - 1e-6
                      and s_["x2"] <= d["x1"] + 1e-6][0]
                by = bus_y(c, net)
                if side == "bot":
                    g.box("m1", st["x1"], by, st["x2"], yr)
                else:
                    g.box("m1", st["x1"], yr, st["x2"], by + BUS_W)
                via_row(g, st["x1"], st["x2"], by + BUS_W / 2, st["nv"])
                vias_per_stub.append((d["dev"], net, st["nv"]))
        # devices
    devw = {}
    for i, ln in enumerate(lines):
        o = ln.get("orient", 1)
        for d in plan[i]["isl"]:
            k = d["dev"]
            if k not in devw:
                devw[k] = dict(d=d["d"], s=d["s"], g=ln["gate"], w=0.0, l=ln["l"], nf=0)
            assert devw[k]["d"] == d["d"] and devw[k]["s"] == d["s"] and devw[k]["l"] == ln["l"]
            devw[k]["w"] = round(devw[k]["w"] + d["w"], 3)
            devw[k]["nf"] += 1
    for k, v in devw.items():
        devs.append((k, v["d"], v["g"], v["s"], bulk, v["w"], v["l"], v["nf"]))
    # gate joins
    gates = sorted({ln["gate"] for ln in lines})
    assert len(gates) == 1, "one gate net per cell"
    gate = gates[0]
    # owner (9 Dec, via the coordinator): "the vertical metal2 connection within the guard ring between two horizontal
    # abutted gates is okay. DO NOT REPLACE WITH ONLY POLY": the heads of the lines are joined by a vertical Metal2
    # line over their vias, inside the ring (as rot_mirror); each head keeps its own Metal1
    yh = [round(ycomp[i][0] + 0.44 + lines[i]["l"] / 2, 3) for i in range(n)]
    xcs = [x_gl, x_gr] if gate_at == "ends" else sorted({p["xc_mid"] for p in plan})
    assert gate_at == "ends" or len(xcs) == 1, "one centre column"
    if n > 1:
        for xc in xcs:
            g.box("m2", xc - 0.19, yh[0], xc + 0.19, yh[-1])
    pin(gate_pin, gate, xcs[0], yh[0] if n == 1 else (yh[0] + yh[-1]) / 2)
    # buses, straps, pins
    for c in range(n + 1):
        tr, iv = trk[c]
        for net, t in tr.items():
            a, b = iv[net]
            by = bus_y(c, net)
            g.box("m2", a, by, b, by + BUS_W)
    for net, xs_ in strap_x.items():
        cs = [c for c in range(n + 1) if net in trk[c][0]]
        ys_ = [bus_y(c, net) for c in cs]
        g.box("m1", xs_ - 0.19, min(ys_), xs_ + 0.19, max(ys_) + BUS_W)
        for by in ys_:
            g.box("m1", xs_ - 0.45, by, xs_ + 0.45, by + BUS_W)
            via_row(g, xs_ - 0.45, xs_ + 0.45, by + BUS_W / 2, 2)
    done = set()
    for c in range(n + 1):
        tr, iv = trk[c]
        for net in tr:
            if net in done:
                continue
            done.add(net)
            a, b = iv[net]
            pin("m2", net, round(a + 0.25, 3), bus_y(c, net) + BUS_W / 2)
    # ring: 0.40 from COMP, 0.30 from field poly, 0.23 from any Metal1 that is not on the ring net
    comp_l = min(p_["dl"][0] for p_ in plan)
    comp_r = max(p_["dr"][1] for p_ in plan)
    poly_l = (x_gl - 0.18) if gate_at == "ends" else comp_l - R["endcap"]
    poly_r = (x_gr + 0.18) if gate_at == "ends" else comp_r + R["endcap"]
    m1_l = min([x_gl - 0.19] if gate_at == "ends" else [comp_l]) if True else comp_l
    m1_r = max([x_gr + 0.19] if gate_at == "ends" else [comp_r])
    for net, xs_ in strap_x.items():
        m1_l, m1_r = min(m1_l, xs_ - 0.45), max(m1_r, xs_ + 0.45)
    xl_in = min(comp_l - R["ring_gap"], poly_l - R["poly_comp"], m1_l - 0.23)
    xr_in = max(comp_r + R["ring_gap"], poly_r + R["poly_comp"], m1_r + 0.23)
    rin = (round(xl_in, 3), 0.0, round(xr_in, 3), y_ring_top)
    g.box("pplus", rin[0] + 0.20, 0.20, rin[2] - 0.20, y_ring_top - 0.20)
    ring = tap_ring(g, *rin, "p", rows=ring_rows)
    rw = round(rin[1] - ring[1], 3)
    pin("m1", bulk, (ring[0] + ring[2]) / 2, ring[1] + rw / 2)
    ports = list(dict.fromkeys(p_["name"] for p_ in pins))
    if port_order:
        assert sorted(port_order) == sorted(ports), (port_order, ports)
        ports = list(port_order)
    bb = top.dbbox()
    info = dict(cell=cell_name, kind="gate_lines", lines_spec=lines, w_dum=w_dum, gate_at=gate_at,
                vias_per_stub=vias_per_stub,
                bbox=[round(bb.left, 3), round(bb.bottom, 3), round(bb.right, 3), round(bb.top, 3)],
                size=[round(bb.width(), 3), round(bb.height(), 3)], pins=pins, devices=devs,
                detail=[round(bb.left, 3), round(bb.bottom, 3), round(bb.left + min(bb.width(), 14.0), 3),
                        round(bb.top, 3)])
    return ly, top, info, ports


# ---- the cells -------------------------------------------------------------------------------------------------

def s2d_loads(cell_name="pmos_s2d_loads", **kw):
    """Input pad loads LP (drain lp), LN (ln) and the CMFB device D (dd), W 24 L 4 each as 4 islands of 6 um, gate
    vcmfb, sources on vdd. Two gate lines facing each other with their drains (one channel: lp, ln, dd buses), the
    sources on the ring. Common centroid: line 0 LP LN D D LN LP, line 1 LN LP D D LP LN (every device has two
    islands per line, centroid in the middle); metal mirror-symmetric about the vertical centre line."""
    def isl(seq):
        out = []
        for k, dev in enumerate(seq):
            net = {"LP": "lp", "LN": "ln", "D": "dd"}[dev]
            out.append(dict(dev=dev, w=6.0, s="vdd", d=net, flip=k >= len(seq) // 2))
        return out
    lines = [dict(gate="vcmfb", l=4.0, orient=1, islands=isl(["LP", "LN", "D", "D", "LN", "LP"])),
             dict(gate="vcmfb", l=4.0, orient=-1, islands=isl(["LN", "LP", "D", "D", "LP", "LN"]))]
    kw.setdefault("equal_buses", True)
    return gate_lines(lines, cell_name, port_order=["vcmfb", "dd", "lp", "ln", "vdd"], **kw)


def d2s_loads(cell_name="pmos_d2s_loads", **kw):
    """Output pad loads PL (drain pl), PR (pr), W 24 L 4 each as 4 islands of 6 um, gate l2. Two gate lines facing
    with their drains; cross-coupled: line 0 PL PR PR PL, line 1 PR PL PL PR."""
    def isl(seq):
        return [dict(dev=dev, w=6.0, s="vdd", d=dev.lower(), flip=k >= len(seq) // 2) for k, dev in enumerate(seq)]
    lines = [dict(gate="l2", l=4.0, orient=1, islands=isl(["PL", "PR", "PR", "PL"])),
             dict(gate="l2", l=4.0, orient=-1, islands=isl(["PR", "PL", "PL", "PR"]))]
    return gate_lines(lines, cell_name, port_order=["l2", "pl", "pr", "vdd"], **kw)


def s2d_load_cascodes(cell_name="pmos_s2d_load_cascodes", **kw):
    """Input pad cascodes LPC (lp -> voutp), DC (dd -> vcmfb), LNC (ln -> voutn), W 10 L 2 each as 2 islands of
    5 um on ONE gate line vbpc (gates by abutment); order LPC LNC DC DC LNC LPC (common centroid); sources' buses
    below the line, drains' above, gate contacts at both line ends."""
    spec = {"LPC": ("lp", "voutp"), "LNC": ("ln", "voutn"), "DC": ("dd", "vcmfb")}
    seq = ["LPC", "LNC", "DC", "DC", "LNC", "LPC"]
    islands = [dict(dev=dv, w=5.0, s=spec[dv][0], d=spec[dv][1], flip=k >= 3) for k, dv in enumerate(seq)]
    lines = [dict(gate="vbpc", l=2.0, orient=1, islands=islands)]
    return gate_lines(lines, cell_name, port_order=["voutp", "lp", "vcmfb", "dd", "voutn", "ln", "vbpc", "vdd"], **kw)


def d2s_load_cascodes(cell_name="pmos_d2s_load_cascodes", **kw):
    """Output pad cascodes PCL (pl -> l2), PCR (pr -> a), W 30 L 3 each as 2 islands of 15 um (the sheet's finger
    width). Two gate lines, each PCL | vbpc contact column | PCR, the vbpc strap vertical in the centre; PCL on the
    west half, PCR its mirror image on the east half. The drains face each other in the middle channel (l2 west, a
    east, one track); the sources pl / pr have a bus below line 0 and above line 1, joined by a Metal1 strap at the
    west (pl) and east (pr) side."""
    def line(o):
        return dict(gate="vbpc", l=3.0, orient=o, islands=[dict(dev="PCL", w=15.0, s="pl", d="l2"),
                                                           dict(dev="PCR", w=15.0, s="pr", d="a", flip=True)])
    lines = [line(1), line(-1)]
    return gate_lines(lines, cell_name, gate_at="mid", strap_side={"pl": "W", "pr": "E"},
                      port_order=["l2", "pl", "a", "pr", "vbpc", "vdd"], **kw)


def _pad(g, x1, x2, yc, n, m2=True):
    """Metal1 tab [x1, x2] x yc +- 0.19 with n vias in a row and (m2) the Metal2 pad over them."""
    g.box("m1", x1, yc - 0.19, x2, yc + 0.19)
    via_row(g, x1, x2, yc, n)
    if m2:
        g.box("m2", x1, yc - 0.19, x2, yc + 0.19)


def mid_strap_pair(lower, upper, nf=2, l=1.0, gate="vpc_bg", bulk="vdd", cell_name="pmos_mid_strap_pair",
                   port_order=None, nv_max=4):
    """Two devices on common vertical gate fingers with the gate strap in the vertical middle (owner, 9 Dec, on
    pmos_bg_cascodes: "vpc_bg in the (vertical) middle, layouts connected to ca/g and cb/vpg_bg mirror symmetric under
    vertical flip"). lower / upper: (name, finger width, source net, drain net); the upper row is the lower one's
    mirror image under a flip about the strap's centre line, its nets in place of the lower one's.
    Per row (outer side = away from the strap): the source strips are joined by a Metal1 bar outside the row, with a
    two-via Metal2 pad at each end of the bar (pin on the west one); the drain strip(s) get a column of up to nv_max
    vias and a Metal2 line over the strip across the bar to the ring's inner edge (pin at its end). The strap: poly
    between the rows with a contact row, Metal1 over the device width, nv_max vias and a Metal2 pad (gate pin)."""
    assert lower[1] == upper[1]
    wf = lower[1]
    ly = new_layout()
    top = ly.create_cell(cell_name)
    g = Geo(ly, top)
    pins, devs = [], []

    def pin(lay, name, xx, yy):
        g.label(lay + "_label", name, xx, yy)
        pins.append(dict(name=name, layer=lay, x=round(xx, 3), y=round(yy, 3)))

    yA = 0.84                                   # lower COMP bottom; ring inner edge at y = 0
    yA2 = round(yA + wf, 3)
    st1, st2 = round(yA2 + 0.30, 3), round(yA2 + 0.70, 3)     # strap poly
    yB = round(yA2 + 1.00, 3)
    yB2 = round(yB + wf, 3)
    ytop_in = round(yB2 + 0.84, 3)
    fl = fingers(g, 0.0, yA, wf, l, nf, "p", "v", implant=False)
    fu = fingers(g, 0.0, yB, wf, l, nf, "p", "v", implant=False)
    lu = fl["lu"]
    for (a, b) in fl["gates"]:
        g.box("poly", a, yA - R["endcap"], b, yB2 + R["endcap"])
    ga, gb = fl["gates"][0][0], fl["gates"][-1][1]
    g.box("poly", ga, st1, gb, st2)
    for xx in positions(ga, gb, R["co"], R["co_pitch"], 0.07):
        g.box("contact", xx, (st1 + st2) / 2 - 0.11, xx + R["co"], (st1 + st2) / 2 + 0.11)
    c0, cN = fl["sd_c"][0], fl["sd_c"][-1]
    ym = round((st1 + st2) / 2, 3)
    nvs = nvias(cN - c0 + 0.38, nv_max)
    xm = (c0 + cN) / 2
    _pad(g, round(xm - stub_w(nvs) / 2, 3), round(xm + stub_w(nvs) / 2, 3), ym, nvs)
    g.box("m1", c0 - 0.19, ym - 0.19, cN + 0.19, ym + 0.19)
    pin("m2", gate, xm, ym)
    vps = [(gate, nvs)]
    for (name, _, sn, dn), f, yb, sgn in ((lower, fl, yA, -1), (upper, fu, yB, 1)):
        y_out = yb if sgn < 0 else yb + wf               # the row's outer COMP edge
        sc = [c for c, k in zip(f["sd_c"], f["kind"]) if k == "s"]
        dc = [c for c, k in zip(f["sd_c"], f["kind"]) if k == "d"]
        yb1, yb2 = sorted((y_out + sgn * 0.23, y_out + sgn * 0.61))
        for c in sc:
            g.box("m1", c - 0.19, min(y_out, yb1), c + 0.19, max(y_out, yb2))
        g.box("m1", sc[0] - 0.19, yb1, sc[-1] + 0.19, yb2)
        ybc = round((yb1 + yb2) / 2, 3)
        # two-via pads at both ends of the source bar, clear of the drain lines
        dl = min(dc) - 0.19 - 0.28
        dr = max(dc) + 0.19 + 0.28
        xl1 = sc[0] - 0.19
        xr2 = sc[-1] + 0.19
        nl = nvias(dl - xl1, 2)
        nr = nvias(xr2 - dr, 2)
        _pad(g, xl1, xl1 + stub_w(nl), ybc, nl)
        _pad(g, xr2 - stub_w(nr), xr2, ybc, nr)
        pin("m2", sn, round(xl1 + stub_w(nl) / 2, 3), ybc)
        vps.append((sn, nl + nr))
        # drain: via column on the strip near the outer edge, Metal2 over the strip to the ring's inner edge
        nd = min(nv_max, int((wf - 0.12 + 0.26) / VP))
        span = stub_w(nd)
        for c in dc:
            if sgn < 0:
                via_col(g, c, y_out, y_out + span, nd)
                g.box("m2", c - 0.19, 0.0, c + 0.19, y_out + span)
            else:
                via_col(g, c, y_out - span, y_out, nd)
                g.box("m2", c - 0.19, y_out - span, c + 0.19, ytop_in)
            vps.append((dn, nd))
        pin("m2", dn, dc[0], 0.25 if sgn < 0 else ytop_in - 0.25)
        devs.append((name, dn, gate, sn, bulk, wf * nf, l, nf))
    rin = (-R["ring_gap"], 0.0, round(lu + R["ring_gap"], 3), ytop_in)
    g.box("pplus", rin[0] + 0.20, 0.20, rin[2] - 0.20, ytop_in - 0.20)
    ring = tap_ring(g, *rin, "p")
    rw = round(rin[1] - ring[1], 3)
    pin("m1", bulk, (ring[0] + ring[2]) / 2, ring[1] + rw / 2)
    ports = list(dict.fromkeys(p_["name"] for p_ in pins))
    if port_order:
        assert sorted(port_order) == sorted(ports), (port_order, ports)
        ports = list(port_order)
    bb = top.dbbox()
    info = dict(cell=cell_name, kind="mid_strap_pair", rows_spec=[lower, upper], nf=nf, l=l, vias_per_connection=vps,
                bbox=[round(bb.left, 3), round(bb.bottom, 3), round(bb.right, 3), round(bb.top, 3)],
                size=[round(bb.width(), 3), round(bb.height(), 3)], pins=pins, devices=devs,
                detail=[round(bb.left, 3), round(st1 - 4.0, 3), round(bb.right, 3), round(st2 + 4.0, 3)])
    return ly, top, info, ports


def bg_cascodes(cell_name="pmos_bg_cascodes", **kw):
    """bg_core_pd cascodes on vpc_bg: PAC (ca -> g) below, PBC (cb -> vpg_bg) above, 12/1/2 as 2 fingers of 6 um on
    common vertical gate fingers, the vpc_bg strap in the vertical middle; the two halves mirror images."""
    return mid_strap_pair(("PAC", 6.0, "ca", "g"), ("PBC", 6.0, "cb", "vpg_bg"), nf=2, l=1.0, gate="vpc_bg",
                          cell_name=cell_name, port_order=["cb", "ca", "vpg_bg", "g", "vpc_bg", "vdd"], **kw)


def long_stack(groups, bulk="vdd", cell_name="pmos_long_stack", port_order=None):
    """Long-L single-finger devices (W along y, L along x) stacked vertically, the rows of one group on ONE gate
    finger (gates connected by abutment), groups stacked with their own gates (owner, 9 Dec, on pmos_slot_misc:
    "stack horizontally long transistors vertically, gate abutment where possible").
    groups: bottom to top, dict(gate, l, rows=[(name, w, s, d)] bottom to top, strap="bot" | "top"). Each row:
    source strip west, drain strip east. A source on `bulk` runs into the ring's west side; any other source gets a
    Metal1 tab west of its strip with two vias and a Metal2 pad (pin). Drains: rows of one group with the same drain
    are joined by a Metal1 bridge (no bus); each drain net gets a tab east of its strip with two vias and a Metal2
    pad (pin). The strap: poly along the whole gate (long contact row), Metal1, a four-via Metal2 pad at its west
    end."""
    ly = new_layout()
    top = ly.create_cell(cell_name)
    g = Geo(ly, top)
    pins, devs = [], []

    def pin(lay, name, xx, yy):
        g.label(lay + "_label", name, xx, yy)
        pins.append(dict(name=name, layer=lay, x=round(xx, 3), y=round(yy, 3)))

    x0 = 1.20                                   # room for a west tab (0.90) plus Metal1 space; ring inner edge x = 0
    y = 0.0
    lay_ = []
    for gi, grp in enumerate(groups):
        st = None
        if grp["strap"] == "bot":
            st = (round(y + 0.30, 3), round(y + 0.70, 3))    # strap poly 0.30 above the ring's inner edge
            y = round(st[1] + 0.30, 3)
        elif gi == 0:
            # the poly end cap below the first row keeps PL.5 (0.30) from the ring's COMP
            y = round(y + max(R["ring_gap"], R["endcap"] + R["poly_comp"]), 3)
        rows = []
        for k, (name, w, sn, dn) in enumerate(grp["rows"]):
            f = fingers(g, x0, y, w, grp["l"], 1, "p", "v", implant=False)
            rows.append((name, w, sn, dn, f, y))
            y = round(y + w + (R["comp_sp"] if k < len(grp["rows"]) - 1 else 0.0), 3)
        if grp["strap"] == "top":
            st = (round(y + 0.30, 3), round(y + 0.70, 3))
            y = st[1]
        lay_.append(dict(grp=grp, rows=rows, st=st))
        if gi < len(groups) - 1:
            y = round(y + 0.70, 3)              # poly end caps 0.22 + poly space 0.24, Metal1 space
    ytop_in = round(y + 0.30, 3)
    x_e = 0.0
    vps = []
    for L_ in lay_:
        grp, rows, st = L_["grp"], L_["rows"], L_["st"]
        f0 = rows[0][4]
        ga, gb = f0["gates"][0]
        ylo = min(r[5] for r in rows)
        yhi = max(r[5] + r[1] for r in rows)
        g.box("poly", ga, min(ylo - R["endcap"], st[0]), gb, max(yhi + R["endcap"], st[1]))
        for xx in positions(ga, gb, R["co"], R["co_pitch"], 0.07):
            g.box("contact", xx, (st[0] + st[1]) / 2 - 0.11, xx + R["co"], (st[0] + st[1]) / 2 + 0.11)
        ys = round((st[0] + st[1]) / 2, 3)
        g.box("m1", ga, ys - 0.19, gb, ys + 0.19)
        g.box("m2", ga, ys - 0.19, ga + stub_w(4), ys + 0.19)
        via_row(g, ga, ga + stub_w(4), ys, 4)
        pin("m2", grp["gate"], ga + 0.97, ys)
        vps.append((grp["gate"], 4))
        sc, dcx = f0["sd_c"][0], f0["sd_c"][1]
        x_e = max(x_e, dcx + 0.71)
        dnets = {}
        for (name, w, sn, dn, f, yb) in rows:
            yc = round(yb + w / 2, 3)
            if sn == bulk:
                g.box("m1", 0.0, yb, sc + 0.19, yb + w)          # to the ring's west side
            else:
                _pad(g, sc - 0.71, sc + 0.19, yc, 2)
                pin("m2", sn, sc - 0.26, yc)
                vps.append((sn, 2))
            dnets.setdefault(dn, []).append((yb, w, yc))
            devs.append((name, dn, grp["gate"], sn, bulk, w, grp["l"], 1))
        for dn, lst in dnets.items():
            if len(lst) > 1:                                         # bridge between the rows' drain strips
                g.box("m1", dcx - 0.19, min(a for a, _, _ in lst), dcx + 0.19, max(a + w for a, w, _ in lst))
            yc = lst[0][2]
            _pad(g, dcx - 0.19, dcx + 0.71, yc, 2)
            pin("m2", dn, dcx + 0.26, yc)
            vps.append((dn, 2))
    rin = (0.0, 0.0, round(x_e + 0.23, 3), ytop_in)
    g.box("pplus", rin[0] + 0.20, 0.20, rin[2] - 0.20, ytop_in - 0.20)
    ring = tap_ring(g, *rin, "p")
    rw = round(rin[1] - ring[1], 3)
    pin("m1", bulk, (ring[0] + ring[2]) / 2, ring[1] + rw / 2)
    ports = list(dict.fromkeys(p_["name"] for p_ in pins))
    if port_order:
        assert sorted(port_order) == sorted(ports), (port_order, ports)
        ports = list(port_order)
    bb = top.dbbox()
    info = dict(cell=cell_name, kind="long_stack", groups_spec=groups, vias_per_connection=vps,
                bbox=[round(bb.left, 3), round(bb.bottom, 3), round(bb.right, 3), round(bb.top, 3)],
                size=[round(bb.width(), 3), round(bb.height(), 3)], pins=pins, devices=devs,
                detail=[round(bb.left, 3), round(bb.bottom, 3), round(bb.left + 12.0, 3), round(bb.top, 3)])
    return ly, top, info, ports


def slot_misc(cell_name="pmos_slot_misc", **kw):
    """Slot start-up devices: MS1B (ks -> ms1) and MS1A (vdd -> ms1), W 0.5 L 50, in series on ONE en_b gate finger,
    strap on top, ms1 bridged. MS1 (W 0.36 L 60) is out of the cell (owner, 9 Dec), as is TGP.
    TGP (W 1 L 1, iref -> ni, gate en_b_rb) is out of the cell (owner, 9 Dec: "move small transistor out of the
    array"): the l2 agent places it as a single transistor."""
    # owner (9 Dec, second pass): "series connected transistors are good, l2 needs to break off the long single
    # transistor": MS1 (vdd -> ks_bg, W 0.36 L 60, gate en_b_bg) is out as well; the l2 agent places it
    groups = [dict(gate="en_b", l=50.0, strap="top", rows=[("MS1B", 0.5, "ks", "ms1"), ("MS1A", 0.5, "vdd", "ms1")])]
    return long_stack(groups, cell_name=cell_name, port_order=["en_b", "ms1", "ks", "vdd"], **kw)
