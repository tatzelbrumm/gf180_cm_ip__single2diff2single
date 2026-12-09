#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Layout of ls_up_fs (macros/glue/ls_up_fs/netlist/source/ls_up_fs.spice), drawn with scripts/primitives/gf180prim.

    ls_up_fs_layout.py [--out macros/glue/ls_up_fs]      writes layout/ls_up_fs.gds

Floorplan (Metal1 and Metal2 only):
  n-well, n+ tap ring on north / east / west (vddh):
    row A  leaker XPL10..XPL6 (pfet_06v0 0.5/20 um, one diffusion strip, shared columns = the series chain),
           gate heads up to a Metal2 strap (net vss: the leaker gates are on vss, see the netlist)
    row B  leaker XPL1..XPL5, gate heads down to a Metal2 strap (vss); the l5 ends of A and B joined in Metal1
    row C  XPF, XCX, XI1P, XI2P, XI3P (separate strips), gate heads down
  routing channel: Metal2 tracks vddh, x, y, out_b, out, in, in_b, vss; Metal1 risers from every terminal
  p-substrate, p+ tap ring on south / east / west (vss):
    row D  XN1, XN2, XI1N, XI2N, XI3N, gate heads up
Pins (labels on 36/10): in, in_b, out, out_b on their tracks at the west end; vddh on the n-tap ring, vss on the p-tap ring
(34/10). Dualgate over everything (6 V devices).
"""
import argparse, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "scripts", "primitives"))
from gf180prim import tech, route, mos, guard  # noqa: E402
from gf180prim.geom import Box, Builder  # noqa: E402

R = tech.R
F = mos.Finger
VH = R["via_w"] / 2 + R["m_enc_via"]          # half size of a via1 pad
M1W = R["co_w"] + 2 * R["m1_enc_co"]          # riser width = column stub width


def via(b, x, y):
    route.via_stack(b, Box(x - VH, y - VH, x + VH, y + VH), "m1", "m2")


def build(name="ls_up_fs"):
    b = Builder(name)
    # ---- leaker rows A and B ------------------------------------------------------------------------------------
    rowA = mos.mos_row(b, "p", [F("PL10", "vss", "vddh", "l9"), F("PL9", "vss", "l9", "l8"), F("PL8", "vss", "l8", "l7"),
                                F("PL7", "vss", "l7", "l6"), F("PL6", "vss", "l6", "l5")], w=0.5, l=20.0, x0=0.0, y0=0.0)
    gA = mos.route_gates(b, rowA, nets=["vss"], x_extend=(0.0, 1.6))
    rowB = mos.mos_row(b, "p", [F("PL1", "vss", "x", "l1", "bottom"), F("PL2", "vss", "l1", "l2", "bottom"),
                                F("PL3", "vss", "l2", "l3", "bottom"), F("PL4", "vss", "l3", "l4", "bottom"),
                                F("PL5", "vss", "l4", "l5", "bottom")], w=0.5, l=20.0, x0=0.0, y0=-2.0)
    gB = mos.route_gates(b, rowB, nets=["vss"], x_extend=(0.0, 1.6))
    # l5: join the right-hand columns of A and B
    xa, na, ma = rowA.columns[-1]; xb, nb_, mb = rowB.columns[-1]
    assert na == nb_ == "l5" and abs(xa - xb) < 1e-6
    b.box("m1", Box(xa - M1W / 2, mb.y2 - 0.01, xa + M1W / 2, ma.y1 + 0.01))
    # leaker gate riser east of the rows (net vss): joins the two gate straps and goes down to the vss track
    x_in = tech.snap(rowA.comp.x2 + 1.2)
    for g in (gA, gB):                         # extend both gate straps east to the riser
        y, sb = g["vss"]
        route.strap(b, "m2", sb.x2 - 0.2, y, x_in, y, w=sb.h)
        via(b, x_in, y)
    # ---- row C: the other PMOS --------------------------------------------------------------------------------
    yC = tech.snap(gB["vss"][0] - 2.8)          # top of row C's tallest strip is placed below the `in` strap of B
    rowsC = []
    xc = 3.0
    for devs, w, l in (([F("PF", "y", "x", "vddh", "bottom")], 0.5, 5.0),
                       ([F("CX", "x", "vddh", "vddh", "bottom")], 4.0, 4.0),
                       ([F("I1P", "x", "y", "vddh", "bottom")], 1.0, 2.0),
                       ([F("I2P", "y", "out_b", "vddh", "bottom")], 2.0, 1.0),
                       ([F("I3P", "out_b", "out", "vddh", "bottom")], 2.0, 1.0)):
        r = mos.mos_row(b, "p", devs, w=w, l=l, x0=xc, y0=tech.snap(yC - w))
        rowsC.append(r)
        xc = tech.snap(r.comp.x2 + 1.6)
    # ---- n-tap ring (north, east, west) around the PMOS ------------------------------------------------------
    pm_inner = Box.around(rowA.extent, rowB.extent, gA["vss"][1], gB["vss"][1], *[r.extent for r in rowsC],
                          Box(x_in - VH, gB["vss"][0] - VH, x_in + VH, gA["vss"][0] + VH))
    nring = guard.ring(b, pm_inner, kind="ntap", width=0.60, space=0.80, sides="new")
    west = nring["sides"]["w"]
    # vddh: row A's left column to the west bar
    x0c, n0, m0 = rowA.columns[0]
    assert n0 == "vddh"
    b.box("m1", Box(west.x2 - 0.01, m0.y1, m0.x2, m0.y2))
    # ---- channel tracks ---------------------------------------------------------------------------------------
    order = ["vddh", "x", "y", "out_b", "out", "in", "in_b", "vss"]
    pitch, tw = 0.80, 0.44
    y_top = tech.snap(nring["well"].y1 - 1.0)
    ty = {n: tech.snap(y_top - k * pitch) for k, n in enumerate(order)}
    # ---- row D: NMOS, below the channel -------------------------------------------------------------------------
    yD = tech.snap(ty["vss"] - 1.6)
    rowsD = []
    xd = tech.snap(xc + 1.0)
    for devs, wn in (([F("N1", "in", "x", "vss", "top")], 1.0), ([F("N2", "in_b", "y", "vss", "top")], 2.0),
                     ([F("I1N", "x", "y", "vss", "top")], 1.0), ([F("I2N", "y", "out_b", "vss", "top")], 1.0),
                     ([F("I3N", "out_b", "out", "vss", "top")], 1.0)):
        r = mos.mos_row(b, "n", devs, w=wn, l=1.0, x0=xd, y0=tech.snap(yD - wn - 1.1))
        rowsD.append(r)
        xd = tech.snap(r.comp.x2 + 1.6)
    nm_inner = Box.around(*[r.extent for r in rowsD])
    pring = guard.ring(b, nm_inner, kind="ptap", width=0.60, space=0.80, sides="sew")
    # ---- risers to the tracks -------------------------------------------------------------------------------------
    used = {n: [] for n in order}

    def riser(x, y_from, net):
        route.strap(b, "m1", x, y_from, x, ty[net], w=M1W)
        via(b, x, ty[net])
        used[net].append(x)
    # row B's x column (left end) straight down
    xb0, nb0, mb0 = rowB.columns[0]
    assert nb0 == "x"
    riser(xb0, mb0.y1, "x")
    # leaker gate riser from the straps down to the vss track
    route.strap(b, "m1", x_in, gA["vss"][0], x_in, ty["vss"], w=2 * VH)
    via(b, x_in, ty["vss"]); used["vss"].append(x_in)
    for r in rowsC:
        for x, n, m1 in r.columns:
            riser(x, m1.y1, n)
        for x, n, m1, dev, side in r.gates:
            riser(x, m1.cy, n)
    for r in rowsD:
        for x, n, m1 in r.columns:
            riser(x, m1.y2, n)
        for x, n, m1, dev, side in r.gates:
            riser(x, m1.cy, n)
    # vddh track to the n-ring's west bar; vss track to the p-ring's west bar
    route.strap(b, "m1", west.cx, west.y1, west.cx, ty["vddh"], w=M1W); via(b, west.cx, ty["vddh"]); used["vddh"].append(west.cx)
    pw = pring["sides"]["w"]
    route.strap(b, "m1", pw.cx, pw.y2, pw.cx, ty["vss"], w=M1W); via(b, pw.cx, ty["vss"]); used["vss"].append(pw.cx)
    # tracks: from the westmost to the eastmost riser of the net; pins extend to the cell's west edge
    x_pin = tech.snap(nring["outer"].x1)
    for n in order:
        xs = used[n]
        x1 = min(xs) - VH; x2 = max(xs) + VH
        if n in ("in", "in_b", "out", "out_b"):
            x1 = x_pin
        route.strap(b, "m2", x1, ty[n], x2, ty[n], w=tw)
        if n in ("in", "in_b", "out", "out_b"):
            b.label("m2_label", x_pin + 0.3, ty[n], n)
    nb = nring["sides"]["n"]; b.label("m1_label", nb.cx, nb.cy, "vddh")
    ps = pring["sides"]["s"]; b.label("m1_label", ps.cx, ps.cy, "vss")
    # dualgate and boundary
    allb = b.bbox()
    dg = allb.grow(R["dg_enc_comp"] + 0.1)
    b.box("dualgate", dg)
    for ly in ("dualgate", "nwell", "pplus", "nplus"):
        b.merge_layer(ly)
    b.box("pr_bndry", dg)
    return b, dg


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--out", default=os.path.join(HERE, "..", "ls_up_fs"))
    a = ap.parse_args()
    b, dg = build()
    os.makedirs(os.path.join(a.out, "layout"), exist_ok=True)
    p = b.write(os.path.join(a.out, "layout", "ls_up_fs.gds"))
    print(f"wrote {p}: {dg.w:.2f} x {dg.h:.2f} um")


if __name__ == "__main__":
    main()
