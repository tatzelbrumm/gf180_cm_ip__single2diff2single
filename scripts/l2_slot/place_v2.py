#!/usr/bin/env python3
"""slot_16 floorplan v2 placement (owner 13 Dec 07:00 GO): the blocks at p3slot.PLACE (with PLACE_SM applied by
p3slotroute in switch-matrix mode) from their real GDS outlines, before routing.

    python3 scripts/l2_slot/place_v2.py            # overlap / frame checks, supply pins, render

Prints each block's box and supply-pin positions (slot frame) and writes
docs/migration/l2-slot/render/slot_v2_placement.png: blocks, the fixed strips, the supply trunks and spines, the
art window, papst_text with its plate, the supply taps and their Metal4 drops / straps, and the planned analog band S."""
import os
import sys

import klayout.db as db
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Polygon, Rectangle  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
import p3slotroute as R  # noqa: E402

SL = R.SL
OUT = os.path.join(ROOT, "docs", "migration", "l2-slot", "render", "slot_v2_placement.png")
SUPPLY_LABELS = ("vdd", "vss", "vdd5", "vdd3", "VDD", "VSS")
SHOWN = ("XOA", "XBG", "XD", "XR", "XCBR", "XCBM", "XSM", "XIS", "XID")


def placed():
    """{instance: (cell, DBox, {supply label: [DPoint]})} for the blocks of SHOWN"""
    out = {}
    for name, cell, x, y, orient in SL.PLACE:
        if name not in SHOWN:
            continue
        src = db.Layout()
        src.read(R.prim_gds(cell))
        c = src.cell(cell) if src.has_cell(cell) else src.top_cell()
        tro = db.Trans(*SL.ORIENT[orient], 0, 0)
        bb = SL.outline(c).transformed(tro)
        tr = db.Trans(db.Vector(int(round(x * 1000)) - bb.left, int(round(y * 1000)) - bb.bottom)) * tro
        box = SL.outline(c).transformed(tr).to_dtype(src.dbu)
        pins = {}
        for li in src.layer_indexes():
            for s in c.shapes(li).each():
                if s.is_text() and s.text.string in SUPPLY_LABELS:
                    p = (tr * db.Point(s.text.x, s.text.y)).to_dtype(src.dbu)
                    pins.setdefault(s.text.string, []).append(p)
        out[name] = (cell, box, pins)
    return out


def main():
    blocks = placed()
    W, H = 1274.27, 412.71
    fixed = {"XS2D": db.DBox(*SL.S2D), "XD2S": db.DBox(*SL.D2S), "ART": db.DBox(*R.ART_WINDOW),
             "PAPST": db.DBox(*R.PAPST_PLATE)}
    allb = {n: b for n, (c, b, p) in blocks.items()}
    allb.update(fixed)
    bad = []
    ns = list(allb)
    for i, a in enumerate(ns):
        A = allb[a]
        if A.left < -1e-6 or A.bottom < -1e-6 or A.right > W + 1e-6 or A.top > H + 1e-6:
            bad.append(("frame", a))
        for b in ns[i + 1:]:
            ov = A & allb[b]
            if not ov.empty() and ov.area() > 1e-9:
                bad.append((a, b, ov))
    for n, (c, b, p) in blocks.items():
        pins = "  ".join(f"{k} " + " ".join(f"({q.x:.2f},{q.y:.2f})" for q in v) for k, v in sorted(p.items()))
        print(f"{n:5s} {c:20s} {b.left:8.2f} {b.bottom:7.2f} {b.right:8.2f} {b.top:7.2f}  {pins}")
    print("overlaps / frame:", bad or "none")

    fig, ax = plt.subplots(figsize=(15, 5.6), dpi=130)
    ax.add_patch(Rectangle((0, 0), W, H, fill=False, ec="#444", lw=1.2))
    for net, (y0, y1) in R.TRUNK.items():
        if net == "vss_3v3":
            continue
        ax.add_patch(Rectangle((0.5, y0), W - 8, y1 - y0, fc="#bbbbbb", alpha=0.35, lw=0))
        ax.text(560, (y0 + y1) / 2, f"{net} trunk M5", fontsize=6, ha="center", va="center", color="#555")
    for net, (x0, x1) in R.SPINE.items():
        ax.add_patch(Rectangle((x0, 20.0), x1 - x0, 356.0, fc="#999999", alpha=0.18, lw=0))
    ax.text(307.5, 14, "spines M5", fontsize=5, ha="center", color="#555")
    col = {"XOA": "#f4a261", "XBG": "#f4a261", "XD": "#e76f51", "XR": "#ffd166", "XCBR": "#e9c46a",
           "XCBM": "#e9c46a", "XSM": "#cdb4db", "XIS": "#555555", "XID": "#555555"}
    for n, (c, b, p) in blocks.items():
        ax.add_patch(Rectangle((b.left, b.bottom), b.width(), b.height(), fc=col[n], ec="#333", alpha=0.45, lw=0.8))
        lab = f"{c}\n{b.width():.1f} x {b.height():.1f}" if b.width() > 30 else n
        ax.text(b.center().x, b.center().y, lab, fontsize=6.5 if b.width() > 30 else 5, ha="center", va="center")
        for k, v in p.items():
            for q in v:
                ax.plot(q.x, q.y, marker="o", ms=2.2, color="#c1121f" if k.lower().startswith("vss") else "#023e8a")
    for k, (lab, fc) in {"XS2D": ("input strip (fixed)", "#8ecae6"), "XD2S": ("output strip (fixed)", "#8ecae6"),
                         "ART": ("aloisius_art\n(nothing underneath)", "#90be6d"),
                         "PAPST": ("papst_text + vss_5v0 Metal4 plate, no-fill\n(nothing underneath)", "#adb5bd")}.items():
        b = fixed[k]
        ax.add_patch(Rectangle((b.left, b.bottom), b.width(), b.height(), fc=fc, ec="#333", alpha=0.45, lw=0.8))
        ax.text(b.center().x, b.center().y, lab, fontsize=7, ha="center", va="center")
    # taps and their Metal4 drops / straps
    for (iname, port), (x, y) in R.taps().items():
        net = R.TAP_NET.get((iname, port)) or R.SUPPLY_PORT[port]
        c = "#c1121f" if net.startswith("vss") else ("#2a9d8f" if net == "vdd_3v3" else "#023e8a")
        ax.add_patch(Rectangle((x, y), 1.4, 1.4, fc=c, lw=0))
        if R.TAP_ROUTE[(iname, port)] == "v":
            y0, y1 = R.TRUNK[net]
            ax.plot([x + 0.7] * 2, [min(y, y0), max(y + 1.4, y1)], color=c, lw=0.6)
        else:
            x0, x1 = R.SPINE[net]
            ax.plot([min(x, x0), max(x + 1.4, x1)], [y + 0.7] * 2, color=c, lw=0.6)
    smp = blocks["XSM"][2] if "XSM" in blocks else {}
    for net, yh in R.SM_TOP_STRAP.items():             # the matrix's top supply pads: stub up, strap west to the spine
        q = (smp.get({"vdd_5v0": "vdd5", "vss_5v0": "vss"}[net]) or [None])[0]
        if q is None:
            continue
        c = "#c1121f" if net.startswith("vss") else "#023e8a"
        ax.plot([q.x, q.x, R.SPINE[net][0]], [q.y, yh, yh], color=c, lw=0.6)
    ps = R.PAPST_STRAP
    ax.add_patch(Rectangle((ps[0], ps[1]), ps[2] - ps[0], ps[3] - ps[1], fc="#c1121f", alpha=0.6, lw=0))
    # planned analog band S (built in the routing pass): east pins north, west under the vdd_5v0 trunk, down beside
    # bias_dist_pd to its iin pins
    band = Polygon([(1270.0, 177.0), (1150.0, 177.0), (1150.0, 398.0), (348.0, 398.0), (348.0, 246.0), (369.0, 246.0),
                    (369.0, 377.0), (1170.0, 377.0), (1170.0, 206.5), (1270.0, 206.5)], closed=True, fc="#2a9d8f",
                   ec="#1d6f65", alpha=0.35, lw=0.6, hatch="////")
    ax.add_patch(band)
    ax.text(760, 387.8, "analog band S (planned): ibias0 / ibias1 now, vbias + analog_bus0..3 with the cleaned-up matrix",
            fontsize=6, ha="center", va="center", color="#08332e")
    ax.set_xlim(-10, W + 10)
    ax.set_ylim(-10, H + 10)
    ax.set_aspect("equal")
    ax.set_xlabel("x (um)")
    ax.set_ylabel("y (um)")
    ax.set_title("slot_16 v2 placement (l2-slot, 13 Dec): real block outlines, supply pins (dots), taps with Metal4 "
                 "drops / straps; not yet routed", fontsize=9.5)
    plt.tight_layout()
    plt.savefig(OUT)
    print("wrote", OUT)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
