# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""MOS capacitors cap_nmos_06v0 (inversion, n+ S/D in the substrate) and cap_nmos_06v0_b (accumulation, NMOS in an
n-well), one or more in a row inside a p+ substrate ring.

Geometry of one capacitor follows the PDK PCell draw_cap_nmos (draw_cap_mos.py:38): gate W (y) x L (x) over COMP,
S/D strips of 0.44 um on both sides with one contact column each, Poly2 end caps of 0.46 um with a contact row at the
top (gate head), N+ over COMP and end caps, MOS_CAP_MK over the COMP, Dualgate over everything (6 V devices).

- kind "n" (cap_nmos_06v0): all capacitors share one COMP strip; neighbours share their S/D strip. The S/D net
  ("plate") must be the same for all of them; if it is the substrate net, the S/D strips are tied to the ring.
- kind "nb" (cap_nmos_06v0_b): every capacitor has its own n-well (bottom plate = n-well, contacted by its S/D
  strips); wells of different nets are 2.0 um apart (NW.2b_MV 1.7 um). A plate on the substrate net is tied to the
  ring.

Pins: each gate on the top edge (Metal2 stub from a Metal2 bar over the gate head), each plate that is not the
substrate on the bottom edge (Metal2 stub from a Metal2 bar over the Metal1 bar that joins its two S/D strips).

  PYTHONPATH=scripts/primitives python3 -m passives.moscap --kind n --w 15 --l 15 --caps voutp:vss,voutn:vss \
      --out macros/passives --name capl_pair
"""
import argparse
import json
import os

try:
    import pya as kdb
except ImportError:
    import klayout.db as kdb

from . import layers as Ly
from .geom import Cell, cut_row, via1, p_ring, snap

SD = 0.52           # S/D strip, contact centred: 0.15 to the gate on either side (CO.7); PCell end strip 0.44
ENDCAP = 0.46       # Poly2 beyond COMP (PCell poly_ext); PL.4 0.22
NP_ENC = 0.16       # N+ beyond COMP in x (PCell implant_cmp_enc)
SDM1_OUT = 0.60     # S/D Metal1 column beyond the COMP edge
NW_ENC = 0.60       # n-well beyond COMP (DF.4d_MV 0.16)
NW_SPACE = 2.00     # between n-wells of different nets (NW.2b_MV 1.7)
RING_GAP = 1.00     # p+ ring inner edge to n-well / COMP / Metal1


def build(layout, name, caps, kind, W, L, sub="vss", ring_w=0.6, strip=False):
    """caps: list of (gate net, plate net). Returns (Cell, info)."""
    c = Cell(layout, name)
    dev = "cap_nmos_06v0" if kind == "n" else "cap_nmos_06v0_b"
    pitch_n = snap(L + SD)                       # kind n: gate to gate, sharing one S/D strip
    pitch_nb = snap(L + 2 * SD + 2 * NW_ENC + NW_SPACE)
    gx = []                                      # left edge of every gate
    for k in range(len(caps)):
        gx.append(snap(k * (pitch_n if kind == "n" else pitch_nb)))
    if kind == "n":
        plates = {p for _, p in caps}
        if len(plates) != 1:
            raise ValueError("kind n: all capacitors share their S/D strips, so they need one plate net")
    info = {"pins": {}, "devices": [], "device": dev}
    # S/D strips: kind n -> one strip at every gate edge (shared); kind nb -> two per capacitor
    sd_cols = []                                 # (x of the strip's outer COMP edge side, side) -> list of strip x ranges
    if kind == "n":
        x0 = gx[0] - SD
        x1 = gx[-1] + L + SD
        c.box(Ly.COMP, x0, 0, x1, W)
        c.box(Ly.NPLUS, x0 - NP_ENC, -ENDCAP, x1 + NP_ENC, W + ENDCAP)
        # LVPWELL over the COMP, as the PDK PCell draws it even outside DNWELL (draw_cap_mos.py, cap_nmos with
        # deepnwell=0: 204/0 = COMP box). The KLayout LVS deck takes it as the second plate of cap_nmos_06v0
        # (moscap_extraction.lvs:59, 'P2' => lvpwell_con); without it the device is not extracted at all.
        c.box(Ly.LVPWELL, x0, 0, x1, W)
        edges = [gx[0] - SD] + [g + L for g in gx]   # left edges of the S/D strips
        for e in edges:
            sd_cols.append((e, e + SD, caps[0][1]))
    else:
        for g, (gate, plate) in zip(gx, caps):
            x0, x1 = g - SD, g + L + SD
            c.box(Ly.COMP, x0, 0, x1, W)
            c.box(Ly.NPLUS, x0 - NP_ENC, -ENDCAP, x1 + NP_ENC, W + ENDCAP)
            c.box(Ly.NWELL, x0 - NW_ENC, -NW_ENC, x1 + NW_ENC, W + NW_ENC)
            sd_cols.append((x0, x0 + SD, plate))
            sd_cols.append((g + L, x1, plate))
    # gates
    for k, (g, (gate, plate)) in enumerate(zip(gx, caps)):
        c.box(Ly.POLY2, g, -ENDCAP, g + L, W + ENDCAP)
        c.box(Ly.MOS_CAP_MK, g - SD, 0, g + L + SD, W)
        # gate head: contact row on the top end cap (CO.8: 0.17 from COMP), Metal1 and Metal2 bars, Via1 row
        cut_row(c, Ly.CONTACT, g, W + 0.17, g + L, W + 0.39, Ly.CO_SIZE, Ly.CO_SPACE, 0.21, 0.0)
        c.box(Ly.METAL1, g + 0.21, W + 0.09, g + L - 0.21, W + 0.47)
        info["devices"].append((f"C{k}", gate, plate, W, L))
    # S/D contact columns and Metal1
    for (a, b, net) in sd_cols:
        cut_row(c, Ly.CONTACT, a, 0, b, W, Ly.CO_SIZE, Ly.CO_SPACE, 0.15, Ly.CO_COMP_ENC)
    # Metal1 of the S/D strips: from the strip's outer contact edge outward; a shared strip (kind n) gets a column
    # centred on it. Columns run from the bottom bar up to the COMP top.
    ybar = (-1.30, -0.80)                        # Metal1 bar under the end caps joining the S/D columns of a plate
    col_x = []
    for (a, b, net) in sd_cols:
        xa, xb = a + 0.09, b - 0.09
        col_x.append((xa, xb, net))
        c.box(Ly.METAL1, xa, ybar[0], xb, W)
    # group S/D columns per plate net and join them with a bar
    xs_all = [x for g in gx for x in (g - SD, g + L + SD)]
    xl, xr = min(xs_all), max(xs_all)
    if kind == "nb":
        xl, xr = xl - NW_ENC, xr + NW_ENC
    gapx = 0.6 if strip else RING_GAP
    rx1, rx2 = xl - gapx, xr + gapx
    nets = {}
    for (xa, xb, net) in col_x:
        nets.setdefault(net, []).append((xa, xb))
    bottom_pins = []
    for net, cols in nets.items():
        if kind == "nb":
            # one bar per capacitor: the two strips of a capacitor are adjacent in col_x
            pass
        xa = min(a for a, _ in cols)
        xb = max(b for _, b in cols)
        if net == sub:
            c.box(Ly.METAL1, rx1, ybar[0], rx2, ybar[1])     # tie to the ring's left and right sides
        else:
            c.box(Ly.METAL1, xa, ybar[0], xb, ybar[1])
            bottom_pins.append((net, xa, xb))
    # ring and boundary
    top_in = W + 0.47 + 1.2
    bot_in = ybar[0] - (1.2 if bottom_pins else 0.6)
    if strip:
        # tap strip on the bottom only; the substrate-plate bar reaches down to it; the block supplies any further tie
        if not bottom_pins:
            bot_in = ybar[0]
        outer = p_ring(c, rx1, bot_in, rx2, top_in, w=ring_w, sides="b")
        bb = c.cell.bbox()
        ox1, oy1 = bb.left * 0.001 - 0.3, outer[1] - 0.3
        ox2, oy2 = bb.right * 0.001 + 0.3, W + ENDCAP + 0.3 + 0.1
    else:
        outer = p_ring(c, rx1, bot_in, rx2, top_in, w=ring_w)
        marg = 0.5
        ox1, oy1, ox2, oy2 = outer[0] - marg, outer[1] - marg, outer[2] + marg, outer[3] + marg
    c.box(Ly.DUALGATE, ox1, oy1, ox2, oy2)
    c.box(Ly.PR_BNDRY, ox1, oy1, ox2, oy2)
    # gate pins: Metal2 bar over the head with Via1 row, stub to the top edge
    for g, (gate, plate) in zip(gx, caps):
        ya, yb = W + 0.09, W + 0.47
        c.box(Ly.METAL2, g + 0.21, ya, g + L - 0.21, yb)
        cut_row(c, Ly.VIA1, g + 0.21, ya, g + L - 0.21, yb, Ly.V1_SIZE, Ly.V1_SPACE + 0.04, 0.06, 0.06)
        xm = snap(g + L / 2)
        c.box(Ly.METAL2, xm - 0.19, ya, xm + 0.19, oy2)
        c.label(Ly.METAL2_LABEL, gate, xm, oy2 - 0.2)
        info["pins"][gate] = ("Metal2", round(xm, 3), round(snap(oy2 - 0.2), 3))
    for net, xa, xb in bottom_pins:
        c.box(Ly.METAL2, xa, ybar[0], xb, ybar[1])
        cut_row(c, Ly.VIA1, xa, ybar[0], xb, ybar[1], Ly.V1_SIZE, Ly.V1_SPACE + 0.04, 0.06, 0.06)
        xm = snap((xa + xb) / 2)
        c.box(Ly.METAL2, xm - 0.19, oy1, xm + 0.19, ybar[1])
        c.label(Ly.METAL2_LABEL, net, xm, oy1 + 0.2)
        info["pins"][net] = ("Metal2", round(xm, 3), round(snap(oy1 + 0.2), 3))
    if strip:
        lx, lyy = snap((rx1 + rx2) / 2), snap(bot_in - ring_w / 2)
    else:
        lx, lyy = snap(rx1 - ring_w / 2), snap((bot_in + top_in) / 2)
    c.label(Ly.METAL1_LABEL, sub, lx, lyy)
    info["pins"][sub] = ("Metal1", round(lx, 3), round(lyy, 3))
    info["outline"] = tuple(round(snap(v), 3) for v in (ox1, oy1, ox2, oy2))
    # origin at the lower-left corner of the outline
    dx, dy = -info["outline"][0], -info["outline"][1]
    from .geom import d
    t = kdb.Trans(d(dx), d(dy))
    for li in layout.layer_indexes():
        c.cell.shapes(li).transform(t)
    r = lambda v: round(v, 3)
    info["pins"] = {k: (v[0], r(v[1] + dx), r(v[2] + dy)) for k, v in info["pins"].items()}
    x1, y1, x2, y2 = info["outline"]
    info["outline"] = (0.0, 0.0, r(x2 + dx), r(y2 + dy))
    info["gate_x"] = [r(g + dx) for g in gx]
    info["comp_y"] = (r(dy), r(W + dy))
    return c, info


def spice(name, info, ports):
    lines = [f".subckt {name} " + " ".join(ports)]
    for (cn, gate, plate, W, L) in info["devices"]:
        lines.append(f"X{cn} {gate} {plate} {info['device']} c_width={W:.3f}u c_length={L:.3f}u")
    lines.append(f".ends {name}")
    return "\n".join(lines) + "\n"


def generate(kind, W, L, caps, out, name, sub="vss", strip=False):
    ly = kdb.Layout()
    ly.dbu = 0.001
    c, info = build(ly, name, caps, kind, W, L, sub=sub, strip=strip)
    ports = []
    for g, p in caps:
        for n in (g, p):
            if n not in ports and n != sub:
                ports.append(n)
    ports.append(sub)
    os.makedirs(f"{out}/layout/gds", exist_ok=True)
    os.makedirs(f"{out}/netlist/source", exist_ok=True)
    gds = f"{out}/layout/gds/{name}.gds"
    ly.write(gds)
    x1, y1, x2, y2 = info["outline"]
    cf = 2.18e-3 if kind == "n" else 2.0e-3      # pF/um2, approximate (g2-input-pad: 2.18 fF/um2 above 1 V)
    hdr = (f"* {name}: {len(caps)} x {info['device']} W {W} um x L {L} um, about {cf * W * L:.2f} pF each above 1 V; "
           f"generated by scripts/primitives/passives/moscap.py\n")
    with open(f"{out}/netlist/source/{name}.spice", "w") as f:
        f.write(hdr + spice(name, info, ports))
    meta = {"cell": name, "gds": gds, "device": info["device"], "W_um": W, "L_um": L, "caps": caps,
            "outline_um": info["outline"], "size_um": (round(x2 - x1, 3), round(y2 - y1, 3)),
            "area_um2": round((x2 - x1) * (y2 - y1), 1), "gate_area_um2_each": round(W * L, 1),
            "pins": info["pins"], "gate_x_um": info["gate_x"], "comp_y_um": info["comp_y"], "ports": ports}
    with open(f"{out}/layout/gds/{name}.json", "w") as f:
        json.dump(meta, f, indent=1)
    return meta


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--kind", choices=["n", "nb"], required=True)
    ap.add_argument("--w", type=float, required=True)
    ap.add_argument("--l", type=float, required=True)
    ap.add_argument("--caps", required=True, help="gate:plate,gate:plate,...")
    ap.add_argument("--sub", default="vss")
    ap.add_argument("--strip", action="store_true")
    ap.add_argument("--out", default="macros/passives")
    ap.add_argument("--name", required=True)
    a = ap.parse_args()
    caps = [tuple(x.split(":")) for x in a.caps.split(",")]
    m = generate(a.kind, a.w, a.l, caps, a.out, a.name, a.sub, a.strip)
    print(json.dumps({k: m[k] for k in ("cell", "device", "W_um", "L_um", "size_um", "area_um2")}))
