# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""PMOS primitives of the slot (session l1-pmos-arrays), for the strip under the papst_text art (33 um high or less,
any length, Metal1 / Metal2 only). On pmos_draw.py.

Primitive `mirror_array`: a PMOS current mirror whose devices share one gate net and one source net (= bulk) and
differ only in their drain nets, e.g. the Oguey-Aebischer mirror of `g2-slot` (`oa_core_pd` P0, P2, P8 and the
distribution legs `bias_dist_pd` PO0, PO1, PO2: unit W 4 um, L 4 um, 1 finger; 1 : 2 : 8 : 20 : 20 : 20).

Structure: R rows of fingers on one diffusion each. Fingers come in pairs around a shared drain column
(S G D G S); a pair slot belongs to one device. A device with an odd number of units gets one slot whose second
finger is a dummy (gate on the source net, off). Each row has one dummy finger at both ends. Rows alternate
orientation so that neighbours share either the source bus (Metal1, below / above the diffusion) or the drain
track channel (one Metal1 track per drain net); drains go up / down to their track on Metal2, gates are joined by
a poly strap per pair and a Metal1 strap per row on the track side. Net lines (Metal2) at the ends join the
channels: gate net at the left end, drain nets at the right end, all with pins on the top edge.

Common centroid: the slots are assigned in point-symmetric pairs about the array centre, ordered by distance from
the centre and dealt to the devices by largest remaining share, so every device spreads over the whole array.
Two devices with an odd number of slots share the most central symmetric pair.

Usage: python3 -I scripts/primitives/pmos_slot.py oa_mirror --outdir <dir>
"""
import argparse
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pmos_draw import Geo, R, fingers, new_layout, positions, snap, tap_ring  # noqa: E402

TRACK_W, TRACK_P = 0.38, 0.62          # Metal1 drain tracks: width, pitch (space 0.24)


def cc_assign(rows, cols, need):
    """need: {device: number of pair slots}. Returns {(r, c): device}. Point symmetry (r, c) <-> (R-1-r, C-1-c)."""
    cr, cc = (rows - 1) / 2, (cols - 1) / 2
    pairs, seen = [], set()
    for r in range(rows):
        for c in range(cols):
            p, q = (r, c), (rows - 1 - r, cols - 1 - c)
            if p in seen:
                continue
            seen.update({p, q})
            d = math.hypot((r - cr) * 1.6, c - cc)    # rows are about 1.6 slot widths apart
            pairs.append((d, p, q))
    pairs.sort()
    assert sum(need.values()) == rows * cols, f"{sum(need.values())} slots for {rows} x {cols}"
    odd = [k for k, v in need.items() if v % 2]
    out = {}
    rest = dict(need)
    k = 0
    while len(odd) >= 2:                           # odd devices pairwise on the most central symmetric pairs
        _, p, q = pairs[k]
        a, b = odd.pop(0), odd.pop(0)
        out[p], out[q] = a, b
        rest[a] -= 1
        rest[b] -= 1
        k += 1
    if odd:
        raise ValueError("an odd number of devices with an odd slot count cannot be placed point-symmetrically")
    rem = pairs[k:]
    tot = {d: v // 2 for d, v in rest.items() if v}
    got = {d: 0 for d in tot}
    n = len(rem)
    order = list(tot)
    for i, (_, p, q) in enumerate(rem):
        dev = max(order, key=lambda d: (tot[d] * (i + 1) / n - got[d], tot[d]))
        out[p] = out[q] = dev
        got[dev] += 1
    return out


def mirror_array(devices, rows=3, w=4.0, l=4.0, gate="vpg", src="vdd", cell_name="pmos_oa_mirror", abut=False):
    """devices: list of (name, drain net, units); units of W w, L l, 1 finger each.

    abut=True (owner, 2026-12-02, s16_bg): the rows are stacked on continuous gate fingers, i.e. every gate finger is
    one poly line through all rows (gates connected by abutment, no metal between them); one poly strap with
    contacts above the whole stack joins the fingers to the gate net; the end-dummy fingers run through all rows
    too and are tied to the source net by a head below the stack. Needs devices with an even number of units."""
    need, dummy_of = {}, {}
    for name, drain, units in devices:
        need[name] = (units + 1) // 2
        if units % 2:
            dummy_of[name] = True
    nslots = sum(need.values())
    assert nslots % rows == 0, f"{nslots} pair slots do not fill {rows} rows"
    cols = nslots // rows
    place = cc_assign(rows, cols, need)
    if abut:
        assert not dummy_of, "abut: every device needs an even number of units (no dummy finger inside a row)"
    drain_of = {name: drain for name, drain, _ in devices}
    nets = [gate] + [d for _, d, _ in devices if d != gate]
    nets = list(dict.fromkeys(nets))                # track order: gate net first (it is also P0's drain)
    ntr = len(nets)

    ly = new_layout()
    top = ly.create_cell(cell_name)
    g = Geo(ly, top)
    nf = 2 * cols + 2
    lu = 2 * R["sd_end"] + nf * l + (nf - 1) * R["sd_mid"]
    bus_lo, bus_hi = 0.70, 1.40                     # source bus: distance below the diffusion
    tr0 = w + 1.00                                  # first track above the diffusion (relative)
    tr_h = tr0 + (ntr - 1) * TRACK_P + TRACK_W - w  # channel height above the diffusion top
    # row stack, y of the diffusion bottom; rows alternate 'down' (tracks below) and 'up' (tracks above).
    # Row 2i+1 ('up') shares its source bus with row 2i ('down') and its track channel with row 2i+2 ('down').
    gap_tr = 2 * (tr0 - w) + (ntr - 1) * TRACK_P + TRACK_W     # diffusion to diffusion across a shared channel
    ys, orient = [], []
    for r in range(rows):
        o = "down" if r % 2 == 0 else "up"
        orient.append(o)
        if r == 0:
            y = tr_h
        elif o == "up":
            y = ys[-1] + w + bus_lo + bus_hi
        else:
            y = ys[-1] + w + gap_tr
        ys.append(round(y, 3))
    # track channels: channel 0 below row 0; channel j (j >= 1) above row 2j-1 and below row 2j.
    # One net order per channel, the same for both rows that use it.
    chan_y = {0: [round(ys[0] - (tr0 - w) - TRACK_W - i * TRACK_P, 3) for i in range(ntr)]}
    for r in range(1, rows, 2):
        chan_y[(r + 1) // 2] = [round(ys[r] + tr0 + i * TRACK_P, 3) for i in range(ntr)]
    row_tracks = [chan_y[(r + 1) // 2] for r in range(rows)]
    y_top = ys[-1] + w + (bus_hi if orient[-1] == "down" else tr_h)
    x_gate = -1.00                                  # gate net line (Metal2) at the left end
    x_net = [round(lu + 1.00 + i * 0.70, 3) for i in range(ntr - 1)]   # drain net lines at the right end
    rin = (snap(x_gate - 0.19 - 0.06 - 0.23 - 0.20), -0.40, snap((x_net[-1] if x_net else lu) + 0.19 + 0.06 + 0.23 + 0.20),
           round(y_top + 0.40, 3))
    if abut:                                        # room for the dummy heads below, the gate strap above
        rin = (rin[0], -1.30, rin[2], round(y_top + 1.00, 3))
    devs = []
    used_tracks = {}
    for r in range(rows):
        yb, up = ys[r], orient[r] == "up"
        s = 1 if up else -1                           # direction of the track side
        f = fingers(g, 0.0, yb, w, l, nf, "p", "v", implant=False)
        gates, cols_c = f["gates"], f["sd_c"]
        yt_edge = yb + w if up else yb                # diffusion edge on the track side
        yb_edge = yb if up else yb + w                # diffusion edge on the bus side
        # source bus on the bus side
        b1, b2 = sorted((yb_edge - s * bus_lo, yb_edge - s * bus_hi))
        g.box("m1", rin[0], b1, rin[2], b2)
        # gate strap (Metal1) on the track side over all real fingers (per row; not with abut)
        st1, st2 = sorted((yt_edge + s * 0.30, yt_edge + s * 0.70))
        if not abut:
            g.box("m1", x_gate - 0.19, st1, gates[nf - 2][1], st2)
            g.via_at(x_gate, (st1 + st2) / 2, m1=False, m2=False)
        dummies = [0, nf - 1]
        for c in range(cols):
            dev = place[(r, c)]
            ga, gb = 1 + 2 * c, 2 + 2 * c
            fing = [ga, gb] if not dummy_of.get(dev) else [ga]
            if dummy_of.get(dev):
                dummies.append(gb)
            # poly: real gates extended to the strap, strap segment per slot, contacts (not with abut)
            if not abut:
                for i in fing:
                    g.box("poly", gates[i][0], min(yt_edge, yt_edge + s * 0.70), gates[i][1],
                          max(yt_edge, yt_edge + s * 0.70))
                x1, x2 = gates[fing[0]][0], gates[fing[-1]][1]
                g.box("poly", x1, st1, x2, st2)
                for xx in positions(x1, x2, R["co"], R["co_pitch"], R["co_enc"]):
                    g.box("contact", xx, (st1 + st2) / 2 - 0.11, xx + R["co"], (st1 + st2) / 2 + 0.11)
            # drain column 2c+2: via at the diffusion edge on the track side, Metal2 to the device's track
            xd = cols_c[2 + 2 * c]
            net = drain_of[dev]
            ty = row_tracks[r][nets.index(net)]
            # rows on both sides of a shared channel have drain columns at the same x: their Metal2 lines jog in
            # the strap zone (off the diffusion) by -0.35 ('up' rows) / +0.35 ('down' rows), 0.70 apart
            yv = yt_edge - s * 0.19
            yj = yt_edge + s * 0.50
            xl = round(xd + (-0.35 if up else 0.35), 3)
            yc = ty + TRACK_W / 2
            g.via_at(xd, yv, m1=False, m2=False)
            g.via_at(xl, yc, m1=False, m2=False)
            g.box("m2", xd - 0.19, min(yv, yj) - 0.19, xd + 0.19, max(yv, yj) + 0.19)
            g.box("m2", min(xd, xl) - 0.19, yj - 0.19, max(xd, xl) + 0.19, yj + 0.19)
            g.box("m2", xl - 0.19, min(yj, yc) - 0.19, xl + 0.19, max(yj, yc) + 0.19)
            nunits = 1 if dummy_of.get(dev) else 2
            devs.append((f"{dev}_r{r}c{c}", net, gate, src, src, w * nunits, l, nunits))
            if dummy_of.get(dev):
                devs.append((f"D{dev}_r{r}c{c}", net, src, src, src, w, l, 1))
        # source columns (odd columns and both end columns) to the bus
        for i, c in enumerate(cols_c):
            if i % 2 == 1 or i in (0, nf):
                g.box("m1", c - 0.19, min(yb_edge, b1, b2), c + 0.19, max(yb_edge, b1, b2))
        # dummy fingers: poly head with contacts on the bus side, Metal1 to the bus (not with abut)
        for i in (dummies if not abut else []):
            x1, x2 = gates[i]
            h1, h2 = sorted((yb_edge - s * 0.30, yb_edge - s * 0.66))
            g.box("poly", x1, min(yb_edge, h1), x2, max(yb_edge, h2))
            xs = positions(x1, x2, R["co"], R["co_pitch"], 0.20)
            for xx in xs:
                g.box("contact", xx, (h1 + h2) / 2 - 0.11, xx + R["co"], (h1 + h2) / 2 + 0.11)
            g.box("m1", cols_c[i] - 0.19, min(h1, b1), cols_c[i + 1] + 0.19, max(h2, b2))
        for i in (0, nf - 1):
            devs.append((f"DE{i}_r{r}", src, src, src, src, w, l, 1))
        # tracks of this row's channel (drawn once per channel)
        key = round(row_tracks[r][0], 3)
        if key not in used_tracks:
            used_tracks[key] = True
            for k, net in enumerate(nets):
                ty = row_tracks[r][k]
                xa = x_gate - 0.19 if net == gate else cols_c[2] - 0.35 - 0.25
                xb = cols_c[nf - 2] + 0.35 + 0.25 if net == gate else x_net[k - 1] + 0.19
                g.box("m1", xa, ty, xb, ty + TRACK_W)
                if net == gate:
                    g.via_at(x_gate, ty + TRACK_W / 2, m1=False, m2=False)
                else:
                    g.via_at(x_net[k - 1], ty + TRACK_W / 2, m1=False, m2=False)
    if abut:
        # continuous gate fingers through all rows; real ones up to one strap above the stack, the two end dummies
        # down to a head below the stack, tied to the ring (source net)
        y_bot = ys[0] - R["endcap"]
        y_end = ys[-1] + w + R["endcap"]
        st1, st2 = round(y_top + 0.30, 3), round(y_top + 0.70, 3)
        for i in range(1, nf - 1):
            g.box("poly", gates[i][0], y_bot, gates[i][1], st2)
        g.box("poly", gates[1][0], st1, gates[nf - 2][1], st2)
        for xx in positions(gates[1][0], gates[nf - 2][1], R["co"], R["co_pitch"], R["co_enc"]):
            g.box("contact", xx, (st1 + st2) / 2 - 0.11, xx + R["co"], (st1 + st2) / 2 + 0.11)
        g.box("m1", x_gate - 0.19, st1, gates[nf - 2][1], st2)
        g.via_at(x_gate, (st1 + st2) / 2, m1=False, m2=False)
        for i in (0, nf - 1):
            x1, x2 = gates[i]
            g.box("poly", x1, -0.96, x2, y_end)
            xs = positions(x1, x2, R["co"], R["co_pitch"], 0.20)
            for xx in xs:
                g.box("contact", xx, -0.89, xx + R["co"], -0.67)
            g.box("m1", xs[0] - 0.06, rin[1], xs[-1] + R["co"] + 0.06, -0.56)
    # implant, ring, well, dual gate
    g.box("pplus", rin[0] + 0.20, rin[1] + 0.20, rin[2] - 0.20, rin[3] - 0.20)
    ring = tap_ring(g, *rin, "p")
    y_pin = ring[3] + 0.6
    g.box("m2", x_gate - 0.19, 0.0, x_gate + 0.19, y_pin)
    for x in x_net:
        g.box("m2", x - 0.19, 0.0, x + 0.19, y_pin)
    ne = R["nw_enc_n"]
    g.box("dualgate", ring[0] - ne - 0.5, ring[1] - ne - 0.5, ring[2] + ne + 0.5, max(ring[3] + ne, y_pin) + 0.5)
    pins = []

    def pin(lay, name, x, yy):
        g.label(lay + "_label", name, x, yy)
        pins.append(dict(name=name, layer=lay, x=round(x, 3), y=round(yy, 3)))

    pin("m2", gate, x_gate, y_pin - 0.2)
    for k, net in enumerate(nets[1:]):
        pin("m2", net, x_net[k], y_pin - 0.2)
    pin("m1", src, (ring[0] + ring[2]) / 2, ring[1] + R["ring_w"] / 2)
    ports = list(dict.fromkeys(p["name"] for p in pins))
    bb = top.dbbox()
    grid = [[place[(r, c)] for c in range(cols)] for r in range(rows)]
    info = dict(cell=cell_name, kind="mirror_array" + ("_abut" if abut else ""), devices_spec=devices, rows=rows,
                cols=cols, w=w, l=l,
                placement=grid, bbox=[round(bb.left, 3), round(bb.bottom, 3), round(bb.right, 3), round(bb.top, 3)],
                size=[round(bb.width(), 3), round(bb.height(), 3)], pins=pins, devices=devs,
                detail=[round(bb.left, 3), round(bb.bottom, 3), round(bb.left + 40.0, 3), round(bb.top, 3)])
    return ly, top, info, ports


def device_row(devices, gate="vpc", bulk="vdd", l=1.0, gap=1.20, cell_name="pmos_device_row"):
    """One row of separate PMOS devices sharing only the gate net (and the n-well = bulk), e.g. cascodes.

    devices: list of (name, finger width, nf, source net, drain net). COMP tops aligned; gate straps on top joined by
    one Metal1 strap (the gate net); drains up on Metal2 to a bar per device and on to the top edge; sources down on
    Metal1 to a bar per device, then on Metal2 to the bottom edge. A device whose drain is the gate net (a diode)
    gets a via from its drain line to the strap. One n-well with a closed n+ ring (bulk).
    """
    ly = new_layout()
    top = ly.create_cell(cell_name)
    g = Geo(ly, top)
    wmax = max(d[1] for d in devices)
    st1, st2 = wmax + 0.30, wmax + 0.70
    db1, db2 = wmax + 1.00, wmax + 1.38          # drain bars (Metal2)
    sb1, sb2 = -0.70, -0.32                      # source bars (Metal1)
    x = 0.0
    placed, devs = [], []
    for name, wf, nf, sn, dn in devices:
        f = fingers(g, x, wmax - wf, wf, l, nf, "p", "v", implant=False)
        for (a, b) in f["gates"]:
            g.box("poly", a, wmax, b, st2)
        ga, gb = f["gates"][0][0], f["gates"][-1][1]
        g.box("poly", ga, st1, gb, st2)
        for xx in positions(ga, gb, R["co"], R["co_pitch"], R["co_enc"]):
            g.box("contact", xx, (st1 + st2) / 2 - 0.11, xx + R["co"], (st1 + st2) / 2 + 0.11)
        sc = [c for c, k in zip(f["sd_c"], f["kind"]) if k == "s"]
        dc = [c for c, k in zip(f["sd_c"], f["kind"]) if k == "d"]
        for c in sc:
            g.box("m1", c - 0.19, sb1, c + 0.19, wmax - wf)
        g.box("m1", sc[0] - 0.19, sb1, sc[-1] + 0.19, sb2)
        for c in dc:
            g.via_at(c, wmax - 0.19, m1=False, m2=False)
            g.box("m2", c - 0.19, wmax - 0.38, c + 0.19, db2)
            if dn == gate:
                g.via_at(c, (st1 + st2) / 2, m1=False, m2=False)
        g.box("m2", dc[0] - 0.19, db1, dc[-1] + 0.19, db2)
        xs_pin = round((sc[0] + sc[-1]) / 2, 3)
        xd_pin = round((dc[0] + dc[-1]) / 2, 3)
        if abs(xs_pin - xd_pin) < 0.70:              # keep the two pin lines apart (single-finger devices)
            xs_pin = sc[0]
            xd_pin = dc[-1]
        placed.append(dict(name=name, sn=sn, dn=dn, xs=xs_pin, xd=xd_pin, x1=x, x2=x + f["lu"], ga=ga, gb=gb))
        devs.append((name, dn, gate, sn, bulk, wf * nf, l, nf))
        x = round(x + f["lu"] + gap, 3)
    xend = x - gap
    g.box("m1", placed[0]["ga"], st1, placed[-1]["gb"], st2)          # gate strap
    rin = (-0.80, sb1 - 0.40, round(xend + 0.80, 3), db2 + 0.40)
    g.box("pplus", rin[0] + 0.20, rin[1] + 0.20, rin[2] - 0.20, rin[3] - 0.20)
    ring = tap_ring(g, *rin, "p")
    ytop, ybot = ring[3] + 0.6, ring[1] - 0.6
    pins = []

    def pin(lay, name, xx, yy):
        g.label(lay + "_label", name, xx, yy)
        pins.append(dict(name=name, layer=lay, x=round(xx, 3), y=round(yy, 3)))

    for d in placed:
        g.box("m2", d["xd"] - 0.19, db1, d["xd"] + 0.19, ytop)
        g.via_at(d["xs"], (sb1 + sb2) / 2, m1=False, m2=False)
        g.box("m2", d["xs"] - 0.19, ybot, d["xs"] + 0.19, (sb1 + sb2) / 2 + 0.19)
        if d["dn"] != gate:
            pin("m2", d["dn"], d["xd"], ytop - 0.2)
        pin("m2", d["sn"], d["xs"], ybot + 0.2)
    # gate net pin: a Metal2 line from the strap's left end to the top edge
    xg = placed[0]["ga"] + 0.30
    g.via_at(xg, (st1 + st2) / 2, m1=False, m2=False)
    g.box("m2", xg - 0.19, (st1 + st2) / 2 - 0.19, xg + 0.19, ytop)
    pin("m2", gate, xg, ytop - 0.2)
    pin("m1", bulk, (ring[0] + ring[2]) / 2, ring[1] + R["ring_w"] / 2)
    ne = R["nw_enc_n"]
    g.box("dualgate", ring[0] - ne - 0.5, ybot - 0.5, ring[2] + ne + 0.5, ytop + 0.5)
    ports = list(dict.fromkeys(p["name"] for p in pins))
    bb = top.dbbox()
    info = dict(cell=cell_name, kind="device_row", devices_spec=devices, l=l,
                bbox=[round(bb.left, 3), round(bb.bottom, 3), round(bb.right, 3), round(bb.top, 3)],
                size=[round(bb.width(), 3), round(bb.height(), 3)], pins=pins, devices=devs,
                detail=[round(bb.left, 3), round(bb.bottom, 3), round(bb.left + 25.0, 3), round(bb.top, 3)])
    return ly, top, info, ports


def tail_row(positions_, l=4.0, nf=4, gate="vbp", src="vdd", w_dum=1.0, gap=1.94, cell_name="pmos_tail_row",
             dummy_names=("TD0", "TD1"), open_=()):
    """A row of PMOS current sources drawn exactly like the tails of the unit array (pmos_arrays.unit_array):
    horizontal gates, nf fingers stacked in y, one continuous poly bar per finger across the row (= gate net),
    the source strips as Metal1 buses to the n+ ring (= source net = bulk), a narrow dummy at both ends.

    positions_: list of (device name, finger width, drain net), left to right; a device may take several positions
    (same name), they are joined. Each position's drain strips go right into the gap to a Metal2 line that runs to
    the bottom edge (pin). A drain that is the gate net (a diode) is joined to the gate line below the ring.
    Put diodes first (leftmost): their jumper below the ring crosses no other drain line.
    dummy_names: names of the left / right end dummies (nf fingers of w_dum each, drain = source = src): the sheet's
    dummies where it has them (2026-12-03 repartition: MDPBN as two halves, MDT0 / MDT1).
    open_: ("E",) or ("W",) (task R P2, owner 8 Dec): on that side no gate head, no gate line and no ring side (the
    end dummy stays); the gate bars, n-well, source buses and the ring's bottom / top run to the outline, 0.60 um past
    the end dummy, so that a neighbour with the opposite side open (same gate net, same row height) continues them.
    Open W moves the gate pin to the east gate line.
    """
    ly = new_layout()
    top = ly.create_cell(cell_name)
    g = Geo(ly, top)
    ne, rw, rg = R["nw_enc_n"], R["ring_w"], R["ring_gap"]
    lu = 2 * R["sd_end"] + nf * l + (nf - 1) * R["sd_mid"]
    ry1 = ne + rw
    cy = ry1 + rg
    ry2 = cy + lu + rg
    xs, x = [], 0.0
    for name, wf, dn in positions_:
        xs.append(round(x, 3))
        x = round(x + wf + gap, 3)
    open_ = tuple(open_ or ())
    assert len(open_) <= 1 and set(open_) <= {"W", "E"}, open_
    has_w, has_e = "W" not in open_, "E" not in open_
    xdl = round(-gap - w_dum, 3)
    xdr = round(xs[-1] + positions_[-1][1] + gap, 3)
    xdr2 = round(xdr + w_dum, 3)
    edge_w, edge_e = round(xdl - 0.60, 3), round(xdr2 + 0.60, 3)      # outline on an open side
    bar1 = round(xdl - 0.59, 3) if has_w else edge_w
    bar2 = round(xdr2 + 0.59, 3) if has_e else edge_e
    rx1 = round(bar1 - 0.40, 3) if has_w else edge_w
    rx2 = round(bar2 + 0.40, 3) if has_e else edge_e
    fs = [fingers(g, xs[k], cy, wf, l, nf, "p", "h", implant=False) for k, (_, wf, _) in enumerate(positions_)]
    dl = fingers(g, xdl, cy, w_dum, l, nf, "p", "h", implant=False)
    dr = fingers(g, xdr, cy, w_dum, l, nf, "p", "h", implant=False)
    f0 = fs[0]
    vg = (round(xdl - 0.41, 3) if has_w else None, round(xdr2 + 0.41, 3) if has_e else None)
    vgp = vg[0] if has_w else vg[1]                                    # the gate pin's line
    for (ga, gb) in f0["gates"]:
        g.box("poly", bar1, ga, bar2, gb)
        for (h1, h2), present in (((xdl - 0.61, xdl - 0.21), has_w), ((xdr2 + 0.21, xdr2 + 0.61), has_e)):
            if not present:
                continue
            g.box("m1", h1, ga + 0.22, h2, gb - 0.22)
            cx = snap((h1 + h2) / 2 - R["co"] / 2)
            for yy in positions(ga + 0.22, gb - 0.22, R["co"], R["co_pitch"], 0.06):
                g.box("contact", cx, yy, cx + R["co"], yy + R["co"])
            g.vias(h1, ga + 0.22, h2, gb - 0.22, enc=0.07, enc_y=0.06, max_x=1, max_y=None)
    for i, (c, kind) in enumerate(zip(f0["sd_c"], f0["kind"])):
        if kind == "s":
            g.box("m1", rx1, c - 0.19, rx2, c + 0.19)
            if i == 0:
                g.box("m1", rx1, ry1, rx2, c)
            if i == nf:
                g.box("m1", rx1, c, rx2, ry2)
    ybot = round(-0.60, 3)
    ytop = round(ry2 + rw + ne + 0.60, 3)
    lines = []
    for k, (name, wf, dn) in enumerate(positions_):
        xl = round(xs[k] + wf + gap / 2, 3)
        for c, kind in zip(fs[k]["sd_c"], fs[k]["kind"]):
            if kind == "d":
                g.box("m1", xs[k] + wf - 0.1, c - 0.19, xl + 0.19, c + 0.19)
                g.via_at(xl, c, m1=False, m2=False)
        top_d = max(c for c, kd in zip(fs[k]["sd_c"], fs[k]["kind"]) if kd == "d")
        g.box("m2", xl - 0.19, ybot, xl + 0.19, top_d + 0.19)
        lines.append((name, dn, xl))
    for d, x1 in ((dl, xdl), (dr, xdr)):
        xm = snap(x1 + w_dum / 2)
        for i, (c, kind) in enumerate(zip(d["sd_c"], d["kind"])):
            if kind == "d":
                cs = d["sd_c"][i + 1] if i + 1 < len(d["sd_c"]) else d["sd_c"][i - 1]
                g.via_at(xm, c, m1=False, m2=False)
                g.via_at(xm, cs, m1=False, m2=False)
                g.box("m2", xm - 0.19, min(c, cs) - 0.19, xm + 0.19, max(c, cs) + 0.19)
    # gate lines over the heads, from below the ring to the top edge
    for xv in vg:
        if xv is not None:
            g.box("m2", xv - 0.19, ybot, xv + 0.19, ytop)
    g.box("pplus", rx1 + 0.20, ry1 + 0.20, rx2 - 0.20, ry2 - 0.20)
    ring = tap_ring(g, rx1, ry1, rx2, ry2, "p", open_={s_: (edge_w if s_ == "W" else edge_e) for s_ in open_})
    pins, devs, seen = [], [], {}

    def pin(lay, name, xx, yy):
        g.label(lay + "_label", name, xx, yy)
        pins.append(dict(name=name, layer=lay, x=round(xx, 3), y=round(yy, 3)))

    # join the positions of one device (and a diode's drain to the gate) below the ring, Metal2
    yj = round(ybot - 0.60, 3)
    groups = {}
    for name, dn, xl in lines:
        groups.setdefault(name, []).append((dn, xl))
    for name, lst in groups.items():
        dn = lst[0][0]
        xsl = [xl for _, xl in lst]
        if dn == gate:
            xsl.append(vgp)
        if len(xsl) > 1:
            for xl in xsl:
                g.box("m2", xl - 0.19, yj - 0.19, xl + 0.19, ybot + 0.1)
            g.box("m2", min(xsl) - 0.19, yj - 0.19, max(xsl) + 0.19, yj + 0.19)
        if dn != gate:
            pin("m2", dn, lst[0][1], ybot + 0.2)
    for (name, wf, dn) in positions_:
        devs.append((f"{name}_{len(devs)}", dn, gate, src, src, wf * nf, l, nf))
    for i in range(2):
        devs.append((dummy_names[i], src, gate, src, src, w_dum * nf, l, nf))
    pin("m2", gate, vgp, ytop - 0.2)
    pin("m1", src, (ring[0] + ring[2]) / 2, ring[3] - rw / 2)
    g.box("dualgate", ring[0] - ne - 0.5, yj - 0.69, ring[2] + ne + 0.5, ytop + 0.5)
    ports = list(dict.fromkeys(p["name"] for p in pins))
    bb = top.dbbox()
    # the outline always reaches the diode jumper level, so that tail rows with and without a diode have the same
    # height and their gate bars at the same y (pmos_tree_mirror next to pmos_vcm_tail)
    info = dict(cell=cell_name, kind="tail_row", positions=positions_, l=l, nf=nf,
                outline_fix={s_: (edge_w if s_ == "W" else edge_e) for s_ in open_},
                outline_min=[round(ring[0], 3), round(yj - 0.19, 3), round(ring[2], 3), round(ring[3], 3)],
                bbox=[round(bb.left, 3), round(bb.bottom, 3), round(bb.right, 3), round(bb.top, 3)],
                size=[round(bb.width(), 3), round(bb.height(), 3)], pins=pins, devices=devs,
                detail=[round(bb.left, 3), round(bb.bottom, 3), round(bb.left + 25.0, 3), round(bb.top, 3)])
    return ly, top, info, ports


def tub_row(devices, cell_name="pmos_tub_row"):
    """A row of PMOS devices, each in an n-well of its own whose n+ ring is the device's source (bulk = source),
    drawn like the input tubs of the unit array. devices: list of (name, W, L, nf (1 or 2), diode).
    Pins per device: `<name>_g` and `<name>_d` (one pin `<name>_d` for a diode, gate joined to drain) on Metal2 at
    the top edge, `<name>_s` at the bottom edge. The nets between devices are joined by the integration.
    """
    ly = new_layout()
    top = ly.create_cell(cell_name)
    g = Geo(ly, top)
    ne, rw, rg = R["nw_enc_n"], R["ring_w"], R["ring_gap"]
    wmax = max(d[1] / d[3] for d in devices)
    y_top = round(wmax + 1.00 + rw + ne + 0.60, 3)
    y_bot = round(-0.52 - rw - ne - 0.60, 3)
    x = 0.0
    pins, devs = [], []

    def pin(name, xx, yy):
        g.label("m2_label", name, xx, yy)
        pins.append(dict(name=name, layer="m2", x=round(xx, 3), y=round(yy, 3)))

    for name, w, l, nf, diode in devices:
        assert nf in (1, 2)
        wf = w / nf
        lu = 2 * R["sd_end"] + nf * l + (nf - 1) * R["sd_mid"]
        x0 = round(x + rg + rw + ne, 3)
        f = fingers(g, x0, 0.0, wf, l, nf, "p", "v", implant=False)
        ga, gb = f["gates"][0][0], f["gates"][-1][1]
        ys1, ys2 = wf + 0.30, wf + 0.70
        for (a, b) in f["gates"]:
            g.box("poly", a, wf, b, ys2)
        g.box("poly", ga, ys1, gb, ys2)
        xs_c = positions(ga, gb, R["co"], R["co_pitch"], R["co_enc"])
        for xx in xs_c:
            g.box("contact", xx, ys1 + 0.09, xx + R["co"], ys1 + 0.09 + R["co"])
        g.box("m1", xs_c[0] - 0.06, ys1, xs_c[-1] + R["co"] + 0.06, ys2)
        rin = (x0 - rg, -R["endcap"] - R["poly_comp"], x0 + lu + rg, wf + 0.70 + R["poly_comp"])
        g.box("m1", rin[0], 0.0, f["sd_c"][0] + 0.19, wf)
        if nf == 2:
            g.box("m1", f["sd_c"][-1] - 0.19, 0.0, rin[2], wf)
        g.box("pplus", rin[0] + 0.20, rin[1] + 0.20, rin[2] - 0.20, rin[3] - 0.20)
        ring = tap_ring(g, *rin, "p")
        # owner's review (9 Dec): no Metal2 lines to the edges ("shorten RP2_d metal2 n shape"); every pin is a
        # Metal2 pad over its Via1 group where the net is: drain at the top of its strip, gate on the strap, source on
        # the ring. A diode's gate and drain are joined by Metal1 (strap extended over the drain column).
        xd = f["sd_c"][1]
        yv = wf - 0.19
        g.via_at(xd, yv, m1=False, m2=False)
        g.box("m2", xd - 0.19, yv - 0.19, xd + 0.19, yv + 0.19)
        xg = snap((f["gates"][0][0] + f["gates"][0][1]) / 2)
        if nf == 1 and abs(xg - xd) < 0.70:
            xg = round(xd - 0.70, 3)
        yg = (ys1 + ys2) / 2
        xs = round(rin[2] + rw / 2, 3)
        ysv = rin[1] - rw / 2
        g.via_at(xs, ysv, m1=False, m2=False)
        g.box("m2", xs - 0.19, ysv - 0.19, xs + 0.19, ysv + 0.19)
        if diode:
            g.box("m1", xs_c[-1] + R["co"], ys1, xd + 0.19, ys2)
            g.box("m1", xd - 0.19, wf - 0.40, xd + 0.19, ys2)
            pin(f"{name}_d", xd, yv)
            dn = gn = f"{name}_d"
        else:
            g.via_at(xg, yg, m1=False, m2=False)
            g.box("m2", xg - 0.19, yg - 0.19, xg + 0.19, yg + 0.19)
            pin(f"{name}_g", xg, yg)
            pin(f"{name}_d", xd, yv)
            dn, gn = f"{name}_d", f"{name}_g"
        pin(f"{name}_s", xs, ysv)
        devs.append((name, dn, gn, f"{name}_s", f"{name}_s", w, l, nf))
        x = round(ring[2] + ne + R["nw_sp"], 3)
    bb0 = top.dbbox()
    g.box("dualgate", bb0.left - 0.5, y_bot - 0.5, bb0.right + 0.5, y_top + 0.5)
    ports = list(dict.fromkeys(p["name"] for p in pins))
    bb = top.dbbox()
    info = dict(cell=cell_name, kind="tub_row", devices_spec=devices,
                bbox=[round(bb.left, 3), round(bb.bottom, 3), round(bb.right, 3), round(bb.top, 3)],
                size=[round(bb.width(), 3), round(bb.height(), 3)], pins=pins, devices=devs,
                detail=[round(bb.left, 3), round(bb.bottom, 3), round(bb.left + 25.0, 3), round(bb.top, 3)])
    return ly, top, info, ports


# slot replica bias, vcm_rb (g2-slot DEVICES.md v3, pad_ref_rb.spice): OTA pair BA (gate ivcm, drain bd) and BB
# (diode on vcm) = the unit's input device (W 20 L 1, 2 fingers), each in its own n-well, bulk = source (bt).
# v1/v2 had also MR, SU, SL1, SL2 (dropped in v3).
RB_TUBS = [("BA", 20.0, 1.0, 2, False), ("BB", 20.0, 1.0, 2, True)]


def pair_tub(cell_name="pmos_rb_tubs", wf=10.0, l=1.0, a=("BA", "BA_g", "BA_d"), b=("BB", "BB_d"), src="bt"):
    """Task R P7 (owner, 8 Dec): two PMOS of 2 fingers each in ONE n-well whose n+ ring is their common source = bulk
    (`src`), instead of a well each (tub_row). Both devices: W = 2 * wf, L = l. Device b is a diode (gate = drain).
    One COMP, fingers in common-centroid order A B B A, vertical gates:
        strip:  Da | A | S | B | Db | B | S | A | Da
    Sources (strips 1, 3) go to the ring sides by a Metal2 line across the device; the two Da strips are joined by a
    Metal2 line above it; A's two outer fingers have their own poly heads above the COMP, joined by a Metal1 bridge;
    B's two inner fingers share a poly strap below the COMP, which Db's Metal1 joins (diode). Pins: a's gate and
    drain on the N edge, b's drain on the S edge, `src` on the ring (Metal1).
    """
    ly = new_layout()
    top = ly.create_cell(cell_name)
    g = Geo(ly, top)
    ne, rw, rg = R["nw_enc_n"], R["ring_w"], R["ring_gap"]
    co, cp, ce = R["co"], R["co_pitch"], R["co_enc"]
    f = fingers(g, 0.0, 0.0, wf, l, 4, "p", "v", implant=False)
    lu, sx, gx = f["lu"], f["sd_c"], f["gates"]
    ys1, ys2 = -0.70, -0.30                                   # B strap below the COMP (field poly 0.30 from COMP)
    yh1, yh2 = wf + 0.30, wf + 0.70                            # A heads above it
    # B: fingers 1, 2 down to the strap, the strap, contacts, Metal1; Db's strip joins it (diode)
    for i in (1, 2):
        g.box("poly", gx[i][0], ys1, gx[i][1], -R["endcap"])
    g.box("poly", gx[1][0], ys1, gx[2][1], ys2)
    xs_c = positions(gx[1][0], gx[2][1], co, cp, ce)
    for xx in xs_c:
        g.box("contact", xx, (ys1 + ys2) / 2 - co / 2, xx + co, (ys1 + ys2) / 2 + co / 2)
    g.box("m1", xs_c[0] - 0.06, ys1, xs_c[-1] + co + 0.06, ys2)
    g.box("m1", sx[2] - 0.19, ys1, sx[2] + 0.19, 0.0)
    # A: fingers 0, 3 up to their heads, a contact on each, a Metal1 bridge
    hx = []
    for i in (0, 3):
        g.box("poly", gx[i][0], wf + R["endcap"], gx[i][1], yh2)
        cx = snap((gx[i][0] + gx[i][1]) / 2 - co / 2)
        g.box("contact", cx, (yh1 + yh2) / 2 - co / 2, cx + co, (yh1 + yh2) / 2 + co / 2)
        hx.append(cx)
    g.box("m1", hx[0] - 0.07, yh1, hx[1] + co + 0.07, yh2)
    # ring (= src), implant
    rin = (-rg, ys1 - 0.30, round(lu + rg, 3), yh2 + 0.30)
    g.box("pplus", rin[0] + 0.20, rin[1] + 0.20, rin[2] - 0.20, rin[3] - 0.20)
    ring = tap_ring(g, *rin, "p")
    y_n = round(ring[3] + ne + 0.85 - 0.14, 3)
    y_s = round(ring[1] - ne - 0.85 + 0.14, 3)
    # sources: Metal2 across at mid height, Via1 on strips 1, 3 and on both ring sides
    ym = round(wf / 2, 3)
    xl_r, xr_r = round(rin[0] - rw / 2, 3), round(rin[2] + rw / 2, 3)
    for xx in (sx[1], sx[3]):
        g.via_at(xx, ym, m1=False, m2=False)
    for xx in (xl_r, xr_r):
        g.via_at(xx, ym, m1=True, m2=False)
    g.box("m2", xl_r - 0.19, ym - 0.19, xr_r + 0.19, ym + 0.19)
    # Da: the two outer strips joined above the source line; a's drain pin up from strip 0
    yd = round(wf - 2.0, 3)
    for xx in (sx[0], sx[4]):
        g.via_at(xx, yd, m1=False, m2=False)
    g.box("m2", sx[0] - 0.19, yd - 0.19, sx[4] + 0.19, yd + 0.19)
    g.box("m2", sx[0] - 0.19, yd - 0.19, sx[0] + 0.19, y_n)
    # a's gate pin from the bridge (over Db's strip)
    yg = round((yh1 + yh2) / 2, 3)
    g.via_at(sx[2], yg, m1=False, m2=False)
    g.box("m2", sx[2] - 0.19, yg - 0.19, sx[2] + 0.19, y_n)
    # b's drain pin down from Db's strip
    yb = 2.0
    g.via_at(sx[2], yb, m1=False, m2=False)
    g.box("m2", sx[2] - 0.19, y_s, sx[2] + 0.19, yb + 0.19)
    pins = []

    def pin(lay, name, xx, yy):
        g.label(lay + "_label", name, xx, yy)
        pins.append(dict(name=name, layer=lay, x=round(xx, 3), y=round(yy, 3)))

    pin("m2", a[2], sx[0], y_n - 0.2)
    pin("m2", a[1], sx[2], y_n - 0.2)
    pin("m2", b[1], sx[2], y_s + 0.2)
    pin("m1", src, (ring[0] + ring[2]) / 2, ring[1] + rw / 2)
    devs = [(a[0], a[2], a[1], src, src, 2 * wf, l, 2), (b[0], b[1], b[1], src, src, 2 * wf, l, 2)]
    ports = [a[1], a[2], b[1], src]
    bb = top.dbbox()
    info = dict(cell=cell_name, kind="pair_tub", order="A B B A",
                bbox=[round(bb.left, 3), round(bb.bottom, 3), round(bb.right, 3), round(bb.top, 3)],
                size=[round(bb.width(), 3), round(bb.height(), 3)], pins=pins, devices=devs,
                detail=[round(bb.left, 3), round(bb.bottom, 3), round(bb.right, 3), round(bb.top, 3)])
    return ly, top, info, ports


def switch_row(devices, bulk="vdd", gap=1.20, cell_name="pmos_switch_row"):
    """Single-finger PMOS switches in one n-well (bulk) with a closed n+ ring, each with its own gate.

    devices: list of (name, W, L, source net, drain net, gate net). Gates and drains on Metal2 to the top edge,
    sources to the bottom edge; a source on the bulk net is tied to the ring instead. Pins of the same net on one
    edge are joined beyond that edge by a Metal1 bar (one level per net, Metal2 extensions with Via1).
    """
    ly = new_layout()
    top = ly.create_cell(cell_name)
    g = Geo(ly, top)
    wmax = max(d[1] for d in devices)
    st1, st2 = wmax + 0.30, wmax + 0.70
    sb1, sb2 = -0.70, -0.32
    x = 0.0
    placed, devs = [], []
    for name, w, l, sn, dn, gn in devices:
        f = fingers(g, x, wmax - w, w, l, 1, "p", "v", implant=False)
        (ga, gb), = f["gates"]
        g.box("poly", ga, wmax, gb, st2)
        g.box("poly", ga, st1, gb, st2)
        xs_c = positions(ga, gb, R["co"], R["co_pitch"], R["co_enc"])
        for xx in xs_c:
            g.box("contact", xx, (st1 + st2) / 2 - 0.11, xx + R["co"], (st1 + st2) / 2 + 0.11)
        xsrc, xd = f["sd_c"][0], f["sd_c"][1]
        xg = min(round((ga + gb) / 2, 3), round(xd - 0.70, 3))
        g.box("m1", min(xs_c[0] - 0.06, xg - 0.19), st1, xs_c[-1] + R["co"] + 0.06, st2)
        g.via_at(xg, (st1 + st2) / 2, m1=False, m2=False)
        g.via_at(xd, wmax - 0.19, m1=False, m2=False)
        g.box("m1", xd - 0.19, wmax - 0.40, xd + 0.19, wmax)          # via landing and M1.3 area on narrow devices
        if sn == bulk:
            g.box("m1", xsrc - 0.19, sb1 - 0.40, xsrc + 0.19, wmax - w)      # to the ring's bottom side
        else:
            g.box("m1", xsrc - 0.19, sb1, xsrc + 0.19, wmax - w)
            g.via_at(xsrc, (sb1 + sb2) / 2, m1=False, m2=False)
        placed.append(dict(name=name, sn=sn, dn=dn, gn=gn, xs=xsrc, xd=xd, xg=xg, yg=(st1 + st2) / 2))
        devs.append((name, dn, gn, sn, bulk, w, l, 1))
        x = round(x + f["lu"] + gap, 3)
    xend = x - gap
    rin = (round(min(-0.80, min(d["xg"] for d in placed) - 0.19 - 0.40), 3), sb1 - 0.40, round(xend + 0.80, 3),
           st2 + 0.40)
    g.box("pplus", rin[0] + 0.20, rin[1] + 0.20, rin[2] - 0.20, rin[3] - 0.20)
    ring = tap_ring(g, *rin, "p")
    ytop, ybot = ring[3] + 0.6, ring[1] - 0.6
    pins = []
    top_lines, bot_lines = [], []
    for d in placed:
        g.box("m2", d["xg"] - 0.19, d["yg"] - 0.19, d["xg"] + 0.19, ytop)
        g.box("m2", d["xd"] - 0.19, wmax - 0.38, d["xd"] + 0.19, ytop)
        top_lines += [(d["gn"], d["xg"]), (d["dn"], d["xd"])]
        if d["sn"] != bulk:
            g.box("m2", d["xs"] - 0.19, ybot, d["xs"] + 0.19, (sb1 + sb2) / 2 + 0.19)
            bot_lines.append((d["sn"], d["xs"]))

    def pin(lay, name, xx, yy):
        g.label(lay + "_label", name, xx, yy)
        pins.append(dict(name=name, layer=lay, x=round(xx, 3), y=round(yy, 3)))

    for lines, y0, sgn in ((top_lines, ytop, 1), (bot_lines, ybot, -1)):
        groups = {}
        for net, xx in lines:
            groups.setdefault(net, []).append(xx)
        level = 0
        for net, xl in groups.items():
            pin("m2", net, xl[0], y0 - sgn * 0.2)
            if len(xl) < 2:
                continue
            yb = y0 + sgn * (0.60 + 0.90 * level)
            for xx in xl:
                g.box("m2", xx - 0.19, min(y0, yb) - 0.19, xx + 0.19, max(y0, yb) + 0.19)
                g.via_at(xx, yb, m1=False, m2=False)
            g.box("m1", min(xl) - 0.19, yb - 0.19, max(xl) + 0.19, yb + 0.19)
            level += 1
    pin("m1", bulk, (ring[0] + ring[2]) / 2, ring[1] + R["ring_w"] / 2)
    ne = R["nw_enc_n"]
    bb0 = top.dbbox()
    g.box("dualgate", min(bb0.left, ring[0] - ne) - 0.5, bb0.bottom - 0.5, max(bb0.right, ring[2] + ne) + 0.5,
          bb0.top + 0.5)
    ports = list(dict.fromkeys(p["name"] for p in pins))
    bb = top.dbbox()
    info = dict(cell=cell_name, kind="switch_row", devices_spec=devices,
                bbox=[round(bb.left, 3), round(bb.bottom, 3), round(bb.right, 3), round(bb.top, 3)],
                size=[round(bb.width(), 3), round(bb.height(), 3)], pins=pins, devices=devs,
                detail=[round(bb.left, 3), round(bb.bottom, 3), round(bb.right, 3), round(bb.top, 3)])
    return ly, top, info, ports


def gate_stack(rows, nf=2, l=1.0, gate="vpc", bulk="vdd", gap=None, cell_name="pmos_gate_stack", ns_pins=False,
               src_edge="S", tracks=None, gate_x=None, ring_rows_lr=None):
    """PMOS devices that share one gate net, stacked along their width on common gate fingers (owner, 2026-12-02):
    every gate finger is one poly line through all rows (gates connected by abutment, no metal between them), one
    poly strap with contacts above the top row joins them to the gate net.

    rows: list of (device name, finger width, source net, drain net), bottom row first; each row is one device of
    `nf` fingers (S D S ... from the left). Sources leave on the west edge (Metal1 bar below the row, Via1, Metal2),
    drains on the east edge (Via1 on the drain strip, Metal2 up into the gap above the row and right, never over a
    channel); the gate on the north edge. A source on the bulk net is tied to the n+ ring instead. Two rows with the
    same drain net (adjacent rows) are joined outside the ring by Metal2. One n-well with a closed n+ ring (bulk).

    ns_pins (task R P9 for bias_dist_pd, l2-slot request 8 Dec): every pin on the N or S edge, so that the W and E ring
    sides can be shared with neighbours. Each row gets a Metal1 bar below it and one above it (row gap 1.45 um: two
    bars, 0.23 um Metal1 spacing); with src_edge "S" the sources use the lower bar and the drains the upper one, with
    "N" the other way round. Row k has one vertical Metal2 track (x: `tracks`, strip indices, default the odd strips
    when there are enough, else strips 0, 1, 2 ...): from its lower bar down to the S edge and from its upper bar up to
    the N edge; the two pieces do not overlap, so one x serves both nets of the row. The tracks run over S / D strips,
    not over channels. The gate leaves on the N edge from the strap at `gate_x` (default strip 0 when it is free,
    else the centre of finger 0, i.e. above the rows only). ring_rows_lr: contact rows of the ring's W / E sides
    (2 to match a neighbour with a two-row ring, whose side it shares).
    """
    ly = new_layout()
    top = ly.create_cell(cell_name)
    g = Geo(ly, top)
    ne, rw, rg = R["nw_enc_n"], R["ring_w"], R["ring_gap"]
    if gap is None:
        gap = 1.45 if ns_pins else 0.90
    if ns_pins:
        assert all(sn != bulk for (_, _, sn, _) in rows), "ns_pins: no source on the bulk net"
        assert len({r[3] for r in rows}) == len(rows), "ns_pins: one drain net per row"
    ys, y = [], 0.0
    for (name, wf, sn, dn) in rows:
        ys.append(round(y, 3))
        y = round(y + wf + gap, 3)
    ytop_c = ys[-1] + rows[-1][1]                              # top of the top row's diffusion
    st1, st2 = round(ytop_c + 0.95, 3), round(ytop_c + 1.35, 3)    # gate strap
    fs = [fingers(g, 0.0, ys[k], wf, l, nf, "p", "v", implant=False) for k, (_, wf, _, _) in enumerate(rows)]
    f0 = fs[0]
    lu = f0["lu"]
    rin = (-rg, round(-0.61 - 0.30, 3), round(lu + rg, 3), round(st2 + 0.30, 3))
    # gate fingers through all rows to the strap; strap, contacts, Metal1, Via1 at its left end
    for (a, b) in f0["gates"]:
        g.box("poly", a, -R["endcap"], b, st2)
    ga, gb = f0["gates"][0][0], f0["gates"][-1][1]
    g.box("poly", ga, st1, gb, st2)
    xs_c = positions(ga, gb, R["co"], R["co_pitch"], R["co_enc"])
    for xx in xs_c:
        g.box("contact", xx, (st1 + st2) / 2 - 0.11, xx + R["co"], (st1 + st2) / 2 + 0.11)
    xg = round(f0["sd_c"][0], 3)
    g.box("m1", xg - 0.19, st1, xs_c[-1] + R["co"] + 0.06, st2)
    xtr = []
    if ns_pins:
        ns_ = len(f0["sd_c"])
        if tracks is None:
            tracks = [2 * k + 1 for k in range(len(rows))] if ns_ >= 2 * len(rows) else list(range(len(rows)))
        assert len(tracks) == len(rows) and max(tracks) < ns_, tracks
        xtr = [round(f0["sd_c"][t], 3) for t in tracks]
        if gate_x is None:
            gate_x = xg if 0 not in tracks else round(sum(f0["gates"][0]) / 2, 3)
        xg = round(gate_x, 3)
    g.via_at(xg, (st1 + st2) / 2, m1=False, m2=False)
    x_w = round(rin[0] - rw - ne - 0.85 + 0.14, 3)            # pin ends: 0.14 um inside the outline (well + 0.85)
    x_e = round(rin[2] + rw + ne + 0.85 - 0.14, 3)
    y_n = round(rin[3] + rw + ne + 0.85 - 0.14, 3)
    y_s = round(rin[1] - rw - ne - 0.85 + 0.14, 3)
    g.box("m2", xg - 0.19, (st1 + st2) / 2 - 0.19, xg + 0.19, y_n)
    pins, devs, d_exits = [], [], {}

    def pin(lay, name, xx, yy):
        g.label(lay + "_label", name, xx, yy)
        pins.append(dict(name=name, layer=lay, x=round(xx, 3), y=round(yy, 3)))

    for k, (name, wf, sn, dn) in enumerate(rows):
        f, yb = fs[k], ys[k]
        if ns_pins:                                                           # bars below / above, one track
            xa = min(f["sd_c"][0], min(xtr)) - 0.19
            xb = max(f["sd_c"][-1], max(xtr)) + 0.19
            lo, hi = (("s", sn), ("d", dn)) if src_edge == "S" else (("d", dn), ("s", sn))
            yt = yb + wf
            for (kd_, net_), below in ((lo, True), (hi, False)):
                cols = [c for c, kd in zip(f["sd_c"], f["kind"]) if kd == kd_]
                ya, yz = (yb - 0.61, yb - 0.23) if below else (yt + 0.23, yt + 0.61)
                for c in cols:
                    g.box("m1", c - 0.19, ya if below else yt, c + 0.19, yb if below else yz)
                g.box("m1", xa, ya, xb, yz)
                ym = round((ya + yz) / 2, 3)
                g.via_at(xtr[k], ym, m1=False, m2=False)
                if below:
                    g.box("m2", xtr[k] - 0.19, y_s, xtr[k] + 0.19, ym + 0.19)
                    pin("m2", net_, xtr[k], y_s + 0.2)
                else:
                    g.box("m2", xtr[k] - 0.19, ym - 0.19, xtr[k] + 0.19, y_n)
                    pin("m2", net_, xtr[k], y_n - 0.2)
            devs.append((name, dn, gate, sn, bulk, wf * nf, l, nf))
            continue
        sc = [c for c, kd in zip(f["sd_c"], f["kind"]) if kd == "s"]
        dc = [c for c, kd in zip(f["sd_c"], f["kind"]) if kd == "d"]
        # sources
        if sn == bulk:
            g.box("m1", rin[0], yb, sc[0] + 0.19, yb + wf)                    # left end column to the ring
            if f["kind"][-1] == "s":
                g.box("m1", sc[-1] - 0.19, yb, rin[2], yb + wf)
            for c in sc[1:-1]:
                g.box("m1", c - 0.19, yb - 0.61, c + 0.19, yb)
            if len(sc) > 2:
                g.box("m1", sc[0] - 0.19, yb - 0.61, sc[-1] + 0.19, yb - 0.23)
        else:
            if len(sc) > 1:                                                   # bar below the row, exit at its left end
                for c in sc:
                    g.box("m1", c - 0.19, yb - 0.61, c + 0.19, yb)
                g.box("m1", sc[0] - 0.19, yb - 0.61, sc[-1] + 0.19, yb - 0.23)
                ysx = yb - 0.42
            else:                                                             # single source column: via on it
                ysx = yb + wf / 2
                g.box("m1", sc[0] - 0.19, ysx - 0.20, sc[0] + 0.19, ysx + 0.20)
            g.via_at(sc[0], ysx, m1=False, m2=False)
            g.box("m2", x_w, ysx - 0.19, sc[0] + 0.19, ysx + 0.19)
            pin("m2", sn, x_w + 0.2, ysx)
        # drains
        if f["kind"][-1] == "d" and len(dc) == 1:                             # drain column at the right end
            yd = yb + wf / 2
            g.box("m1", dc[0] - 0.19, yd - 0.20, dc[0] + 0.19, yd + 0.20)
            g.via_at(dc[0], yd, m1=False, m2=False)
            g.box("m2", dc[0] - 0.19, yd - 0.19, x_e, yd + 0.19)
        else:                                                                 # via at the strip top, up into the gap, right
            yv = yb + wf - 0.19
            yd = round(yb + wf + 0.42, 3)
            for c in dc:
                g.via_at(c, yv, m1=False, m2=False)
                g.box("m2", c - 0.19, yv - 0.19, c + 0.19, yd + 0.19)
            g.box("m2", dc[0] - 0.19, yd - 0.19, x_e, yd + 0.19)
        d_exits.setdefault(dn, []).append(yd)
        devs.append((name, dn, gate, sn, bulk, wf * nf, l, nf))
    # drains of the same net (adjacent rows): joined outside the ring; one pin per net
    x_j = round(x_e - 0.40, 3)
    for dn, yl in d_exits.items():
        if len(yl) > 1:
            g.box("m2", x_j - 0.19, min(yl) - 0.19, x_j + 0.19, max(yl) + 0.19)
        pin("m2", dn, x_e - 0.2, yl[0])
    pin("m2", gate, xg, y_n - 0.2)
    g.box("pplus", rin[0] + 0.20, rin[1] + 0.20, rin[2] - 0.20, rin[3] - 0.20)
    ring = tap_ring(g, *rin, "p", rows_lr=ring_rows_lr)
    pin("m1", bulk, (ring[0] + ring[2]) / 2, ring[1] + rw / 2)
    if ns_pins:                                   # the port order of the side-pin mode: sources, drains, gate, bulk
        ports = list(dict.fromkeys([r[2] for r in rows] + [r[3] for r in rows] + [gate, bulk]))
    else:
        ports = list(dict.fromkeys(p["name"] for p in pins))
    bb = top.dbbox()
    y_det = ys[-2] - 1.0 if len(ys) > 1 else bb.bottom                  # zoom: the top two rows and the strap
    extra = {}
    if ns_pins:
        extra = dict(ns_pins=True, src_edge=src_edge, tracks=list(tracks), gate_x=xg, gap=gap)
    if ring_rows_lr:
        extra["ring_rows_lr"] = ring_rows_lr
    info = dict(cell=cell_name, kind="gate_stack", rows_spec=rows, nf=nf, l=l, **extra,
                bbox=[round(bb.left, 3), round(bb.bottom, 3), round(bb.right, 3), round(bb.top, 3)],
                size=[round(bb.width(), 3), round(bb.height(), 3)], pins=pins, devices=devs,
                detail=[round(bb.left, 3), round(y_det, 3), round(bb.right, 3), round(bb.top, 3)])
    return ly, top, info, ports


# OA cascodes (g2-slot DEVICES.md v1): unit W 1 um L 1 um; P0C 1 (diode on vpc), P2C 2 (one 2 um finger),
# P8C 8 (2 x 4 um), POC<j> 20 (5 x 4 um). Order: legs outside, core devices in the middle.
OA_CASCODES = [("POC0", 4.0, 5, "co0", "d0"), ("POC1", 4.0, 5, "co1", "d1"), ("P8C", 4.0, 2, "c8", "vnc"),
               ("P0C", 1.0, 1, "vpg", "vpc"), ("P2C", 2.0, 1, "c2", "vbr"), ("POC2", 4.0, 5, "co2", "d2")]


def oa_cascodes(**kw):
    kw.setdefault("cell_name", "pmos_oa_cascodes")
    return device_row(OA_CASCODES, gate="vpc", **kw)


def _sym_assign(rows, cols, need, pre=None):
    """Point-symmetric dealing as cc_assign, with pre-assigned positions {pos: device} (pairs given by the caller)."""
    pre = dict(pre or {})
    cr, cc = (rows - 1) / 2, (cols - 1) / 2
    pairs, seen = [], set(pre)
    for r in range(rows):
        for c in range(cols):
            p, q = (r, c), (rows - 1 - r, cols - 1 - c)
            if p in seen:
                continue
            seen.update({p, q})
            pairs.append((math.hypot((r - cr) * 1.6, c - cc), p, q))
    pairs.sort()
    tot = {d: v // 2 for d, v in need.items() if v}
    assert all(v % 2 == 0 for v in need.values()) and sum(tot.values()) == len(pairs), (need, len(pairs))
    got = {d: 0 for d in tot}
    out = dict(pre)
    for i, (_, p, q) in enumerate(pairs):
        dev = max(tot, key=lambda d: (tot[d] * (i + 1) / len(pairs) - got[d], tot[d]))
        out[p] = out[q] = dev
        got[dev] += 1
    return out


def rot_mirror(devices, w=4.0, l=4.0, gate="vpg", src="vdd", w_dum=1.0, gap=1.94, ncols=19,
               cell_name="pmos_oa_mirror", ring_rows=1, open_=()):
    """PMOS mirror with the transistors rotated so that their gates connect by abutment (owner, 2026-12-03), sources
    on the outside on the well tap, drain wiring in the middle of the array (owner, second remark, 2026-12-03).

    Two rows of columns; each column holds per row one slot of 2 horizontal gate fingers (each W w, L l),
    S G D G S. Each gate finger is ONE poly bar through all columns and the end dummies, contacted only at the two
    row ends (gate net). The outer source strips (bottom of the lower row, top of the upper row) are joined to the
    n+ ring along the whole row (src = bulk); the inner ones are Metal1 buses to the ring sides. Between the two rows
    one channel holds one Metal1 track per drain net: each drain goes right into the gap, then on Metal2 up (lower
    row) or down (upper row) to its track; the pin lines at the right end start on the tracks.
    devices: (name, drain net, units). The device whose drain is the gate net (the diode, odd units: 1) and one
    other 2-unit device go into the centre column: lower slot the 2-unit device, upper slot the diode on the outer
    finger (source on the ring), the inner finger a dummy with all terminals on the gate net (its inner source
    strip is cut from the bus). All other devices in 2-unit slots, point-symmetric about the centre; one dummy slot
    pair (drain on src) at the outermost positions fills the grid. Without a diode device (2026-12-03 repartition:
    PO0..2, PA / PB, PB0..2 / PBV) every column is a normal one and the channel has no gate track.
    ring_rows: contact rows of the n+ ring (2 where LU.7 stays below 3 %, owner 2026-12-03).
    open_: ("E",) or ("W",) (task R P1, owner 8 Dec): that side has no end dummy, no gate head, no gate line and no
    ring side; the gate bars, the n-well, the source buses and the ring's bottom / top run to the outline there, so
    that a neighbour with the opposite side open (same gate net, rows at the same y) continues them: the gates of the
    two cells connect by abutment. Open E: the outline is 1.45 um east of the last column (its drain lines fit), the
    drain pin lines move to the west end. Open W: the outline is 0.60 um west of the first column (n-well enclosure),
    the gate pin moves to the east gate line.
    """
    diode = [d for d in devices if d[1] == gate]
    assert len(diode) <= 1, "at most one diode device"
    if diode:
        assert diode[0][2] == 1, "the diode device has 1 unit (P0)"
        rest = [d for d in devices if d[1] != gate]
        two = [d for d in rest if d[2] == 2]
        assert two, "one 2-unit device for the centre column (P2)"
        centre_lo = two[0]
        others = [d for d in rest if d is not centre_lo]
        ncn = ncols - 1                                      # normal columns
    else:
        centre_lo, others, ncn = None, list(devices), ncols
    assert all(u % 2 == 0 for (_, _, u) in others), "2-unit slots"
    need = {n: u // 2 for (n, _, u) in others}
    nslots = sum(need.values())
    ndum = 2 * ncn - nslots
    assert ndum >= 0 and ndum % 2 == 0, (nslots, ncols)
    pre = {}
    for i in range(ndum // 2):                               # dummy pairs on the outermost columns
        pre[(0, i)] = pre[(1, ncn - 1 - i)] = "DUM"
    place = _sym_assign(2, ncn, need, pre)
    if diode:
        col_of = lambda c: c if c < ncn // 2 else c + 1      # noqa: E731  normal column -> physical column
        cc = ncn // 2                                        # physical centre column
    else:
        col_of, cc = (lambda c: c), None                     # noqa: E731
    drain_of = {n: d for (n, d, _) in devices}
    drain_of["DUM"] = src

    ly = new_layout()
    top = ly.create_cell(cell_name)
    g = Geo(ly, top)
    ne, rw, rg = R["nw_enc_n"], R["ring_w"], R["ring_gap"]
    nf = 2
    lu = 2 * R["sd_end"] + nf * l + (nf - 1) * R["sd_mid"]
    nets = list(dict.fromkeys(([gate, centre_lo[1]] if diode else []) +
                              [drain_of[place[(r, c)]] for r in (0, 1) for c in range(ncn) if place[(r, c)] != "DUM"]))
    all_nets = [n for n in nets if n != gate]
    ct0 = round(rg + lu, 3)                                  # lower row: COMP from rg (ring inner edge at y = 0)
    y_tr = [round(ct0 + 0.25 + i * TRACK_P, 3) for i in range(len(nets))]
    cy1 = round(y_tr[-1] + TRACK_W + 0.25, 3)                # upper row COMP bottom
    ry2 = round(cy1 + lu + rg, 3)
    cy = (rg, cy1)
    xs = [round(k * (w + gap), 3) for k in range(ncols)]
    xl = [round(x + w + gap / 2, 3) for x in xs]             # centre of the gap right of each column
    x_st = ([round(x - 0.34, 3) for x in xl], [round(x + 0.34, 3) for x in xl])   # drain lines: lower, upper row
    open_ = tuple(open_ or ())
    assert len(open_) <= 1 and set(open_) <= {"W", "E"}, open_
    has_w, has_e = "W" not in open_, "E" not in open_
    assert has_w or not diode, "the diode's gate track starts at the west gate line"
    xdl = round(-gap - w_dum, 3)
    xdr = round(xs[-1] + w + gap, 3)
    xdr2 = round(xdr + w_dum, 3)
    edge_w, edge_e = round(xs[0] - 0.60, 3), round(xs[-1] + w + 1.45, 3)   # outline on an open side
    bar1 = round(xdl - 0.59, 3) if has_w else edge_w
    bar2 = round(xdr2 + 0.59, 3) if has_e else edge_e
    vg = (round(xdl - 0.41, 3) if has_w else None, round(xdr2 + 0.41, 3) if has_e else None)   # gate lines
    pins_west = not has_e                                    # drain pin lines at the west end when E is open
    if pins_west:
        x_net = [round(vg[0] - 0.70 * (i + 1), 3) for i in range(len(all_nets))]
        rx1 = round(x_net[-1] - 0.19 - 0.23 - 0.20, 3)
        rx2 = edge_e
    else:
        x_net = [round(vg[1] + 0.70 * (i + 1), 3) for i in range(len(all_nets))]
        rx1 = round(bar1 - 0.40, 3) if has_w else edge_w
        rx2 = round(x_net[-1] + 0.19 + 0.23 + 0.20, 3)
    rin = (rx1, 0.0, rx2, ry2)
    fs = [[fingers(g, xs[k], cy[r], w, l, nf, "p", "h", implant=False) for k in range(ncols)] for r in (0, 1)]
    ends = [(side, x1) for side, x1, present in (("L", xdl, has_w), ("R", xdr, has_e)) if present]
    dums = [[fingers(g, x1, cy[r], w_dum, l, nf, "p", "h", implant=False) for _, x1 in ends] for r in (0, 1)]
    sd = [fs[r][0]["sd_c"] for r in (0, 1)]                  # y of the S/D strips (0..2) of each row
    gates = fs[0][0]["gates"] + fs[1][0]["gates"]
    # gate bars through everything, heads with contacts at both ends, gate lines (Metal2) over the heads
    for (ga, gb) in gates:
        g.box("poly", bar1, ga, bar2, gb)
        for (h1, h2), present in (((xdl - 0.61, xdl - 0.21), has_w), ((xdr2 + 0.21, xdr2 + 0.61), has_e)):
            if not present:
                continue
            g.box("m1", h1, ga + 0.22, h2, gb - 0.22)
            cxx = snap((h1 + h2) / 2 - R["co"] / 2)
            for yy in positions(ga + 0.22, gb - 0.22, R["co"], R["co_pitch"], 0.06):
                g.box("contact", cxx, yy, cxx + R["co"], yy + R["co"])
            g.vias(h1, ga + 0.22, h2, gb - 0.22, enc=0.07, enc_y=0.06, max_x=1, max_y=None)
    # the gate line: Metal2 over the heads, inside the guard ring, joining the abutted gate bars (owner, 9 Dec: "the
    # vertical metal2 connection within the guard ring between two horizontal abutted gates is okay. DO NOT REPLACE
    # WITH ONLY POLY."); it no longer continues over the ring to the cell edge
    for xv in vg:
        if xv is not None:
            g.box("m2", xv - 0.19, gates[0][0] + 0.22, xv + 0.19, gates[-1][1] - 0.22)
    # outer sources: Metal1 from the strip onto the ring, the whole row long; inner sources: buses to the ring
    # sides (the upper one cut at the centre column, whose inner source is the gate net)
    g.box("m1", rx1, 0.0, rx2, sd[0][0] + 0.19)
    g.box("m1", rx1, sd[1][2] - 0.19, rx2, ry2)
    c = sd[0][2]
    g.box("m1", rx1, c - 0.19, rx2, c + 0.19)
    c = sd[1][0]
    if diode:
        g.box("m1", rx1, c - 0.19, xs[cc] - 0.40, c + 0.19)
        g.box("m1", x_st[1][cc] + 0.19 + 0.40, c - 0.19, rx2, c + 0.19)
    else:
        g.box("m1", rx1, c - 0.19, rx2, c + 0.19)
    pins, devs = [], []

    def track_y(net):
        return y_tr[nets.index(net)] + TRACK_W / 2

    def drain_to(k, r, net):
        """drain strip of column k, row r: Metal1 into the gap, Via1, Metal2 to the net's track in the channel."""
        c, xv = sd[r][1], x_st[r][k]
        g.box("m1", xs[k] + w - 0.1, c - 0.19, xv + 0.19, c + 0.19)
        g.via_at(xv, c, m1=False, m2=False)
        ty = track_y(net)
        g.via_at(xv, ty, m1=False, m2=False)
        g.box("m2", xv - 0.19, min(c, ty) - 0.19, xv + 0.19, max(c, ty) + 0.19)

    def jumper(x1, wd, r):
        """dummy slot: drain strip tied to the outer source strip by Metal2 inside the column."""
        xm = snap(x1 + 0.5 * wd)
        i_s = 0 if r == 0 else 2
        g.via_at(xm, sd[r][1], m1=False, m2=False)
        g.via_at(xm, sd[r][i_s], m1=False, m2=False)
        g.box("m2", xm - 0.19, min(sd[r][1], sd[r][i_s]) - 0.19, xm + 0.19, max(sd[r][1], sd[r][i_s]) + 0.19)

    grid = [["" for _ in range(ncols)] for _ in range(2)]
    for cn in range(ncn):
        k = col_of(cn)
        for r in (0, 1):
            dev = place[(r, cn)]
            grid[r][k] = dev
            if dev == "DUM":
                jumper(xs[k], w, r)
                devs.append((f"DUM_r{r}c{k}", src, gate, src, src, 2 * w, l, 2))
            else:
                drain_to(k, r, drain_of[dev])
                devs.append((f"{dev}_r{r}c{k}", drain_of[dev], gate, src, src, 2 * w, l, 2))
    # centre column: lower slot the 2-unit device; upper: the diode (outer finger, source on the ring) and a dummy
    # on the gate net (inner finger; its inner source strip goes onto the drain line, i.e. the gate net)
    if diode:
        k = cc
        drain_to(k, 0, centre_lo[1])
        devs.append((f"{centre_lo[0]}_c{k}", centre_lo[1], gate, src, src, 2 * w, l, 2))
        drain_to(k, 1, gate)
        c = sd[1][0]
        g.box("m1", xs[k] + w - 0.1, c - 0.19, x_st[1][k] + 0.19, c + 0.19)
        g.via_at(x_st[1][k], c, m1=False, m2=False)
        devs.append((f"{diode[0][0]}_c{k}", gate, gate, src, src, w, l, 1))
        devs.append((f"D{diode[0][0]}_c{k}", gate, gate, gate, src, w, l, 1))
        if not has_e and k + 1 < ncols:
            # E open: the piece of the upper inner source bus east of the cut has no ring side to reach; tie it to
            # the outer source strip (on the ring) by Metal2 inside the next column
            xm = snap(xs[k + 1] + 0.5 * w)
            g.via_at(xm, sd[1][0], m1=False, m2=False)
            g.via_at(xm, sd[1][2], m1=False, m2=False)
            g.box("m2", xm - 0.19, sd[1][0] - 0.19, xm + 0.19, sd[1][2] + 0.19)
        grid[0][k], grid[1][k] = centre_lo[0], diode[0][0] + "+d"
    # end dummies: all strips on src
    for side, x1 in ends:
        for r in (0, 1):
            jumper(x1, w_dum, r)
        devs.append((f"DE{side}", src, gate, src, src, 2 * nf * w_dum, l, 2 * nf))
    # tracks in the channel; the gate track (diode only) from the left gate line to the centre column
    for net, ty in zip(nets, y_tr):
        if net == gate and diode:
            g.box("m1", vg[0] - 0.19, ty, x_st[1][cc] + 0.25, ty + TRACK_W)
            g.via_at(vg[0], ty + TRACK_W / 2, m1=False, m2=False)
        else:
            xn = x_net[all_nets.index(net)]
            if pins_west:
                g.box("m1", xn - 0.19, ty, x_st[1][-1] + 0.25, ty + TRACK_W)
            else:
                g.box("m1", x_st[0][0] - 0.25, ty, xn + 0.19, ty + TRACK_W)
            g.via_at(xn, ty + TRACK_W / 2, m1=False, m2=False)
    g.box("pplus", rx1 + 0.20, 0.20, rx2 - 0.20, ry2 - 0.20)
    ring = tap_ring(g, *rin, "p", rows=ring_rows,
                    open_={s_: (edge_w if s_ == "W" else edge_e) for s_ in open_})
    rw = round(rin[1] - ring[1], 3)                          # ring width (one or two contact rows)
    vgp = vg[0] if has_w else vg[1]                          # the gate pin: on the gate line, at its top head
    ga, gb = gates[-1]
    # drain pins: a Metal2 pad over the Via1 group at each track's end (the integration routes from there)
    for net, xn in zip(all_nets, x_net):
        ty = track_y(net)
        g.box("m2", xn - 0.19, ty - 0.19, xn + 0.19, ty + 0.19)

    def pin(lay, name, xx, yy):
        g.label(lay + "_label", name, xx, yy)
        pins.append(dict(name=name, layer=lay, x=round(xx, 3), y=round(yy, 3)))

    pin("m2", gate, vgp, round((ga + gb) / 2, 3))
    for net, xn in zip(all_nets, x_net):
        pin("m2", net, xn, round(track_y(net), 3))
    pin("m1", src, (ring[0] + ring[2]) / 2, ring[1] + rw / 2)
    ports = list(dict.fromkeys(p["name"] for p in pins))
    bb = top.dbbox()
    info = dict(cell=cell_name, kind="rot_mirror", devices_spec=devices, w=w, l=l, ncols=ncols, placement=grid,
                outline_fix={s_: (edge_w if s_ == "W" else edge_e) for s_ in open_},
                bbox=[round(bb.left, 3), round(bb.bottom, 3), round(bb.right, 3), round(bb.top, 3)],
                size=[round(bb.width(), 3), round(bb.height(), 3)], pins=pins, devices=devs,
                detail=[round(bb.left, 3), round(bb.bottom, 3), round(xs[min(2, ncols - 1)] + w + gap, 3), round(bb.top, 3)])
    return ly, top, info, ports


def rot_row(devices, w=4.0, l=1.0, gate="vpc", bulk="vdd", gap=0.40, cell_name="pmos_rot_row"):
    """Single-finger PMOS transistors rotated (gate horizontal) and set side by side on ONE poly gate bar, so that
    all gates connect by abutment (owner, 2026-12-03). devices: list of (name, fingers, source net, drain net); each
    finger is its own COMP island w wide (x), L l; a device's fingers are adjacent, its source strips (bottom) and
    drain strips (top) are joined by Metal1 bars. Drains leave on Metal2 to the N edge, sources to the S edge, the
    gate bar is contacted at both ends (gate pin on the N edge at the left). One n-well, closed n+ ring (bulk)."""
    ly = new_layout()
    top = ly.create_cell(cell_name)
    g = Geo(ly, top)
    ne, rw = R["nw_enc_n"], R["ring_w"]
    x, pos = 0.0, []
    for (name, n, sn, dn) in devices:
        xs = [round(x + i * (w + gap), 3) for i in range(n)]
        pos.append((name, n, sn, dn, xs))
        x = round(xs[-1] + w + gap, 3)
    x_end = round(x - gap, 3)
    fs = {}
    for (name, n, sn, dn, xs) in pos:
        fs[name] = [fingers(g, xx, 0.0, w, l, 1, "p", "h", implant=False) for xx in xs]
    f0 = fs[pos[0][0]][0]
    (ga, gb), = f0["gates"]
    ys_, yd_ = f0["sd_c"][0], f0["sd_c"][1]                 # y of the source (bottom) and drain (top) strips
    lu = f0["lu"]
    bar1, bar2 = -0.59, round(x_end + 0.59, 3)
    g.box("poly", bar1, ga, bar2, gb)                        # the gate bar through all transistors
    heads = ((-0.61, -0.21), (x_end + 0.21, x_end + 0.61))
    for (h1, h2) in heads:
        g.box("m1", h1, ga + 0.22, h2, gb - 0.22)
        cxx = snap((h1 + h2) / 2 - R["co"] / 2)
        for yy in positions(ga + 0.22, gb - 0.22, R["co"], R["co_pitch"], 0.06):
            g.box("contact", cxx, yy, cxx + R["co"], yy + R["co"])
    rin = (round(bar1 - 0.40, 3), -0.40, round(bar2 + 0.40, 3), round(lu + 0.40, 3))
    y_n = round(rin[3] + rw + ne + 0.85 - 0.14, 3)
    y_s = round(rin[1] - rw - ne - 0.85 + 0.14, 3)
    xg = round((heads[0][0] + heads[0][1]) / 2, 3)
    g.via_at(xg, (ga + gb) / 2, m1=False, m2=False)
    g.box("m2", xg - 0.19, (ga + gb) / 2 - 0.19, xg + 0.19, y_n)
    pins, devs = [], []

    def pin(lay, name, xx, yy):
        g.label(lay + "_label", name, xx, yy)
        pins.append(dict(name=name, layer=lay, x=round(xx, 3), y=round(yy, 3)))

    for (name, n, sn, dn, xs) in pos:
        x1, x2 = xs[0], xs[-1] + w
        g.box("m1", x1, ys_ - 0.19, x2, ys_ + 0.19)          # source bar
        g.box("m1", x1, yd_ - 0.19, x2, yd_ + 0.19)          # drain bar
        xc = snap((x1 + x2) / 2)
        g.via_at(xc, yd_, m1=False, m2=False)
        g.box("m2", xc - 0.19, yd_ - 0.19, xc + 0.19, y_n)
        g.via_at(xc, ys_, m1=False, m2=False)
        g.box("m2", xc - 0.19, y_s, xc + 0.19, ys_ + 0.19)
        pin("m2", dn, xc, y_n - 0.2)
        pin("m2", sn, xc, y_s + 0.2)
        devs.append((name, dn, gate, sn, bulk, n * w, l, n))
    pin("m2", gate, xg, y_n - 0.2)
    g.box("pplus", rin[0] + 0.20, rin[1] + 0.20, rin[2] - 0.20, rin[3] - 0.20)
    ring = tap_ring(g, *rin, "p")
    pin("m1", bulk, (ring[0] + ring[2]) / 2, ring[1] + rw / 2)
    ports = list(dict.fromkeys(p["name"] for p in pins))
    bb = top.dbbox()
    info = dict(cell=cell_name, kind="rot_row", devices_spec=devices, w=w, l=l,
                bbox=[round(bb.left, 3), round(bb.bottom, 3), round(bb.right, 3), round(bb.top, 3)],
                size=[round(bb.width(), 3), round(bb.height(), 3)], pins=pins, devices=devs,
                detail=[round(bb.left, 3), round(bb.bottom, 3), round(bb.left + 16.0, 3), round(bb.top, 3)])
    return ly, top, info, ports


# OA cascodes after the re-layout (owner, 2026-12-03: "abut gates, maybe rotate transistors, break out small
# transistors"): POC0..2 (5 x 4 um) and P8C (2 x 4 um), L 1, on one gate bar vpc. P0C (W 1, diode on vpc) and P2C
# (W 2) are broken out: placed by the integration at stretto level.
OA_CASCODES_ROT = [("POC0", 5, "co0", "d0"), ("POC1", 5, "co1", "d1"), ("P8C", 2, "c8", "vnc"), ("POC2", 5, "co2", "d2")]


def oa_cascodes_rot(**kw):
    kw.setdefault("cell_name", "pmos_oa_cascodes")
    return rot_row(OA_CASCODES_ROT, w=4.0, l=1.0, gate="vpc", **kw)


# OA cascodes stacked (owner, 2026-12-03: "rotated back 90 degrees for better aspect ratio"): vertical gate fingers
# again, the devices as rows on 5 common gate fingers (gate_stack). Repartition (2026-12-03, one cell per sheet):
# only bias_dist_pd's POC0..2 (5 fingers of 4 um); P8C, P0C, P2C are single transistors placed by l2-slot.
OA_CASCODES_STACK = [("POC0", 4.0, "co0", "d0"), ("POC1", 4.0, "co1", "d1"), ("POC2", 4.0, "co2", "d2")]


def oa_cascodes_stack(**kw):
    kw.setdefault("cell_name", "pmos_oa_cascodes")
    return gate_stack(OA_CASCODES_STACK, nf=5, l=1.0, gate="vpc_oa", **kw)


OA_DEVICES = [("P0", "vpg", 1), ("P2", "c2", 2), ("P8", "c8", 8), ("PO0", "co0", 20), ("PO1", "co1", 20),
              ("PO2", "co2", 20)]


def oa_mirror(**kw):
    return mirror_array(OA_DEVICES, **kw)


def oa_mirror_rot(**kw):
    return rot_mirror(OA_DEVICES, **kw)


def main(argv=None):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from pmos_arrays import write_netlists
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("primitive", choices=["oa_mirror", "oa_cascodes"])
    ap.add_argument("--rows", type=int, default=3)
    ap.add_argument("--outdir", default=".")
    a = ap.parse_args(argv)
    ly, top, info, ports = oa_mirror(rows=a.rows) if a.primitive == "oa_mirror" else oa_cascodes()
    os.makedirs(a.outdir, exist_ok=True)
    base = os.path.join(a.outdir, info["cell"])
    ly.write(base + ".gds")
    write_netlists(info, ports, base)
    with open(base + ".json", "w") as f:
        json.dump(info, f, indent=1)
    print(f"{info['cell']}: {info['size'][0]} x {info['size'][1]} um -> {base}.gds")
    for row in reversed(info.get("placement", [])):
        print("   ", " ".join(f"{d:>4}" for d in row))


if __name__ == "__main__":
    main()
