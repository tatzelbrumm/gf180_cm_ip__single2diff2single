#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Task R, step 2 (docs/launch/L2_REJOIN_STRETTO_TASK.md): floorplan PROPOSAL of the re-joined output pad. The pad cell
(75 x 350 um, unchanged outline and frame position) and the slot part become one 75 um-wide rectangle: the slot part is
a strip cell at slot x = 0 in the output band y = 87.355 .. 162.355 um, continuing the pad cell straight into slot_16.

PLAN ONLY: block outlines of today's cells (the delivered d2s_slot, 914eea3 / 7d37b47f), no routing, no layout file.
The final numbers follow the l1 reports of step 1.

Strip coordinates: u along the strip from the slot's west edge (u = slot x), v across it from the band's south edge
(v = slot y - 87.355). Pad pin at pad x p crosses at v = 75 - p (pad x 26 .. 56 -> v 49 .. 19).

    python3 scripts/l2_output_pad/plan_rejoin.py   ->  macros/gf180mcu_IOPadDiff2Single/render/plan_rejoin.png, stdout table
"""
import os
import sys

import klayout.db as db

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_d2s_slot as S  # noqa: E402  (cells and their files, as delivered)

B = S.B
R = B.R
WIDTH, BAND_Y0 = 75.0, 87.355
MARGIN, GAP = 1.0, 1.5
PINS = [("en_hvd", 26.0), ("vfb", 31.0), ("vabp", 36.0), ("a", 41.0), ("vcn2", 46.0), ("b", 51.0), ("vabn", 56.0)]
KEEPOUT = (0.0, 4.52, 102.4 - BAND_Y0, 147.3 - BAND_Y0)     # Tim's Metal3 / Via2 strip at the slot's west edge
CELLS = {n: c for n, c, *_ in B.PLACE}


def size(inst):
    ly = db.Layout()
    ly.read(os.path.join(R, B.CELLS[CELLS[inst]]))
    bb = ly.top_cells()[0].dbbox()
    return round(bb.width(), 2), round(bb.height(), 2)


# (instance, u0, v0, rotated by 90 deg) -- section by section, see FLOORPLAN_REJOIN.md
U_A, U_L = 2.0, 27.34                       # section A after the pin stubs; the two lanes after section A
LANE_S, LANE_N = 1.0, 38.22                 # v of the south / north lane
PLAN = [
    # section A at the pad edge: the drivers of the crossing nets vabn / vcn2 (PABN PCN2, NCL FNL), a (PCR), vabp (FPL)
    ("Xnabs", U_A, 1.0, False), ("Xptails2", U_A, 19.36, False), ("Xlcasc", U_A, 44.13, False),
    ("Xpabs", U_A, 66.25, True),
    # south lane: fold cascodes (b), loads, the unit array (vfb, vinp / vinn / vref at its east end)
    ("Xncasc", U_L, LANE_S, True), ("Xloads", 58.30, LANE_S, True), ("Xunits", 82.68, LANE_S, True),
    # north lane: bias tree (vabp), sinks, nmisc (iref), small cells in their spare width
    ("Xtree", U_L, LANE_N, False), ("Xinv1", U_L + 2.0, 67.2, False), ("Xinv2", U_L + 8.0, 67.2, False),
    ("Xsink", 88.08, LANE_N, False), ("Xbpc", 90.08, 64.83, True),
    ("Xnmisc", 148.04, LANE_N, False), ("Xedn", 150.04, 63.13, True),
    # section B at the east end: bias tails, level shifter, en_delay (en_3v3, en_3v3_b, vdd3 ports here)
    ("Xptails", 208.26, 1.0, True), ("Xlsp", 208.26, 28.98, True), ("Xlsn", 208.26, 44.54, True),
    ("Xedc", 208.26, 59.44, False), ("Xedp", 223.57, 59.44, True),
]


def boxes():
    out = []
    for inst, u, v, rot in PLAN:
        w, h = size(inst)
        du, dv = (h, w) if rot else (w, h)
        out.append((inst, CELLS[inst], db.DBox(u, v, u + du, v + dv)))
    return out


def check(bx):
    err = []
    for inst, _, b in bx:
        if b.bottom < MARGIN - 1e-6 or b.top > WIDTH - MARGIN + 1e-6 or b.left < U_A - 1e-6:
            err.append(f"{inst} leaves the strip ({b})")
    for i in range(len(bx)):
        for j in range(i + 1, len(bx)):
            a, b = bx[i][2], bx[j][2]
            if a.enlarged(GAP / 2 - 1e-6, GAP / 2 - 1e-6).overlaps(b.enlarged(GAP / 2 - 1e-6, GAP / 2 - 1e-6)):
                if a.overlaps(b) or True:
                    gap = max(b.left - a.right, a.left - b.right, b.bottom - a.top, a.bottom - b.top)
                    if gap < GAP - 1e-6:
                        err.append(f"{bx[i][0]} / {bx[j][0]}: gap {gap:.2f} < {GAP}")
    return err


def render(bx, length, png):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    fig, ax = plt.subplots(figsize=(18, 4.2))
    # pad cell: pad y 0..350 runs along slot x -350..0 (r270 in the frame, core edge at slot x = 0)
    ax.add_patch(Rectangle((-350, 0), 350, WIDTH, fill=True, fc="#eeeeee", ec="k", lw=1))
    ax.text(-345, WIDTH - 6, "pad cell gf180mcu_IOPadDiff2Single (75 x 350, unchanged outline; pad part as delivered)",
            fontsize=8)
    for zy0, zy1, lab in ((209.75, 264.25, "D0: pad part (OP/ON drive, class-AB, Miller caps)"), (311.75, 346.75, "D1")):
        ax.add_patch(Rectangle((zy0 - 350, 2.5), zy1 - zy0, 70, fill=False, ec="0.5", ls="--", lw=0.8))
        ax.text(zy0 - 348, 4, lab, fontsize=6, color="0.3")
    ax.add_patch(Rectangle((0, 0), length, WIDTH, fill=False, ec="tab:blue", lw=1.5))
    ax.add_patch(Rectangle((KEEPOUT[0], KEEPOUT[2]), KEEPOUT[1], KEEPOUT[3] - KEEPOUT[2], fc="tab:red", alpha=0.15))
    for net, px in PINS:
        v = WIDTH - px
        ax.plot([-1.6, 2.0], [v, v], color="tab:red", lw=1.5)
        ax.text(-2, v, net, fontsize=5, ha="right", va="center", color="tab:red")
    cols = {"X": "tab:green"}
    for inst, cell, b in bx:
        ax.add_patch(Rectangle((b.left, b.bottom), b.width(), b.height(), fc="tab:green", alpha=0.25, ec="g"))
        ax.text(b.left + 0.5, b.bottom + b.height() / 2, f"{inst[1:]}\n{b.width():.0f}x{b.height():.0f}", fontsize=5,
                va="center")
    ax.text(length + 2, 40, "slot-side ports: vinp vinn vref iref en_3v3 en_3v3_b vdd3\n(east end; or north edge, "
            "as l2-slot needs)", fontsize=6)
    ax.set_xlim(-355, length + 70)
    ax.set_ylim(-3, WIDTH + 3)
    ax.set_aspect("equal")
    ax.set_xlabel("slot x (um); the strip v axis = slot y - 87.355")
    ax.set_title(f"Re-joined output pad, plan (today's cells): pad cell 350 + strip {length:.1f} um, 75 um wide")
    plt.savefig(png, dpi=140, bbox_inches="tight")


def main():
    bx = boxes()
    err = check(bx)
    length = max(b.right for _, _, b in bx) + MARGIN
    cells = sum(b.width() * b.height() for _, _, b in bx)
    print(f"strip length {length:.1f} um, area {length * WIDTH:.0f} um2, cell outlines {cells:.0f} um2 "
          f"(+ deg_r4_ab 1367 um2 inside the units' channel), fill {cells / (length * WIDTH) * 100:.1f} %")
    for inst, cell, b in bx:
        print(f"  {inst:9s} {cell:24s} u {b.left:7.2f} .. {b.right:7.2f}  v {b.bottom:6.2f} .. {b.top:6.2f}  "
              f"slot y {b.bottom + BAND_Y0:7.2f} .. {b.top + BAND_Y0:7.2f}")
    print("checks:", "pass" if not err else err)
    png = os.path.join(R, "macros", "gf180mcu_IOPadDiff2Single", "render", "plan_rejoin.png")
    render(bx, length, png)
    print("render:", os.path.relpath(png, R))
    return 0 if not err else 1


if __name__ == "__main__":
    sys.exit(main())
