#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Figure for docs/pad_diff_range/PAD_DIFF_RANGE.md: the differential voltage vd = vinp - vinn that the input pad
delivers (linear, INL <= 2 mV) against the range the output pad accepts (linear output within 10 mV), per supply,
with the specified targets as dashed outlines. Numbers from the simulation summaries on `migration` (sources in the
data sheet); nothing is simulated here.

    python3 docs/pad_diff_range/plot_pad_diff_range.py
"""
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyBboxPatch, Rectangle  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
BLUE, ORANGE = "#257de0", "#f47230"            # categorical slots 1 / 2 of the reference palette (validated)
INK, INK2, GRID = "#191919", "#666666", "#e6e6e6"

# per supply: (input pad vd window, output pad vd window, target vd window or None, target label)
# input pad: vd = 2u, u = INL <= 2 mV window, worst of the joint corners (vcm 1.12 V at 3.0 / 3.3 V, 1.15 V at 5.0 V)
# output pad: vd = 2 (pad - vref), linear output (within 10 mV of the line) at vref 1.0 V, every corner
ROWS = [
    ("3.0 V", (-0.78, 0.88), (-1.38, 1.38), (-1.0, 1.0), "output-pad INL spec, vd +-1 V"),
    ("3.3 V", (-0.80, 0.92), (-1.90, 2.02), (-0.8, 1.0), "IHP input window u -0.4..+0.5 V"),
    ("5.0 V", (-0.90, 0.94), (-1.94, 2.10), (-1.516, 1.516), "scaled 5 V window u +-0.758 V"),
]


def bar(ax, y, lo, hi, color, h=0.26):
    ax.add_patch(FancyBboxPatch((lo, y - h / 2), hi - lo, h, boxstyle="round,pad=0,rounding_size=0.04",
                                fc=color, ec="white", lw=2, mutation_aspect=0.25, zorder=3))
    for x, ha in ((lo, "right"), (hi, "left")):
        ax.text(x + (-0.05 if ha == "right" else 0.05), y, f"{x:+.2f}", ha=ha, va="center", fontsize=9, color=INK,
                zorder=4, bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none"))


def main():
    fig, ax = plt.subplots(figsize=(9.2, 5.0), dpi=160)
    fig.patch.set_facecolor("white")
    ys = []
    for k, (sup, ipad, opad, tgt, tlabel) in enumerate(ROWS):
        y0 = 1.4 * (len(ROWS) - 1 - k)
        ys.append(y0)
        lo, hi = tgt
        ax.add_patch(Rectangle((lo, y0 - 0.40), hi - lo, 0.80, fill=False, ls=(0, (4, 3)), lw=1.2, ec=INK2, zorder=2))
        ax.text(lo, y0 + 0.50, "target: " + tlabel, ha="left", va="center", fontsize=8, color=INK2)
        bar(ax, y0 + 0.16, *opad, ORANGE)
        bar(ax, y0 - 0.16, *ipad, BLUE)
    ax.axvline(0, color=INK2, lw=0.8, zorder=1)
    ax.set_yticks(ys, [r[0] for r in ROWS], fontsize=10, color=INK)
    ax.set_ylim(-0.65, 1.4 * (len(ROWS) - 1) + 0.75)
    ax.set_xlim(-2.6, 2.6)
    ax.set_xlabel("differential voltage  vd = vinp - vinn  (V)", fontsize=10, color=INK)
    ax.set_ylabel("pad supply DVDD", fontsize=10, color=INK)
    ax.grid(axis="x", color=GRID, lw=0.8, zorder=0)
    ax.set_axisbelow(True)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(INK2)
    ax.tick_params(axis="x", colors=INK2, labelsize=9)
    ax.tick_params(axis="y", length=0)
    handles = [Rectangle((0, 0), 1, 1, fc=BLUE, ec="white"), Rectangle((0, 0), 1, 1, fc=ORANGE, ec="white"),
               Rectangle((0, 0), 1, 1, fill=False, ls=(0, (4, 3)), ec=INK2)]
    ax.legend(handles, ["input pad delivers (vd = 2u, INL <= 2 mV)",
                        "output pad accepts (linear within 10 mV)", "specified target"],
              loc="upper center", bbox_to_anchor=(0.5, -0.17), ncol=3, frameon=False, fontsize=8.5,
              labelcolor=INK)
    ax.set_title("The input pad delivers about half the differential range the output pad accepts",
                 fontsize=11.5, color=INK, loc="left", pad=10)
    fig.tight_layout()
    out = os.path.join(HERE, "pad_diff_range.png")
    fig.savefig(out, facecolor="white")
    print(out)


if __name__ == "__main__":
    main()
