#!/usr/bin/env python3
"""Floorplan sketch (to scale) for the s16_switch_matrix clean-up: block level only."""
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

out = sys.argv[1]
P = 12.6                       # slice pitch
SL_W, SL_H = 10.0, 31.0        # slice body (hv_inv_1 / level_shift_5v / std_inv_2 stacked)
XG_W, XG_H = 6.67, 4.9
PD_W, PD_H = 3.5, 3.68
ROW_H, ROW_GAP = 3.92, 7.0

ROW_T = ["en_rb", "irb_oa", "irb_bg", "irb_hb", "irb_ext", "s2d_oa", "s2d_bg", "s2d_hb", "s2d_ext", "d2s_oa",
         "d2s_bg", "d2s_hb", "d2s_ext", "iref_oa", "iref_bg", "bch_s2d", "bch_d2s", "en_rxe", "en_rxh0", "en_rxh1"]
ROW_B = ["en_oa", "en_bg", "ld", "lx", "sb", "bd", "vcm_rep", "vcm_hb", "vcm_ext", "vcm_off", "vref_rep", "vref_hb",
         "vref_ext", "vref_off", "mon_vcm", "mon_vref", "ext_in"]
XG = {"ld": 2, "lx": 2, "sb": 2, "bd": 2, "vcm_rep": 1, "vcm_hb": 1, "vcm_ext": 1, "vref_rep": 1, "vref_hb": 1,
      "vref_ext": 1, "mon_vcm": 1, "mon_vref": 1, "ext_in": 1}
PD = {"vcm_off", "vref_off"}

XW = 4.0                         # west pin lanes
x0 = XW                          # slice column origin
W_ROWS = len(ROW_T) * P
XE = 7.0                         # east: vertical channel (bus3, rx_ext_in) + pin lanes
W = round(x0 + W_ROWS + XE, 1)

# bottom-up stack
y_an0, y_an1 = 0.0, 16.0                      # analog channel
y_x2 = 17.5                                   # second xgate row (pair partners)
y_x1 = y_x2 + XG_H + 2.6                      # first xgate row
y_b0 = y_x1 + XG_H + 3.6                      # row B (outputs down)
y_b1 = y_b0 + SL_H
y_l0 = y_b1 + ROW_GAP                         # logic rows
y_l1 = y_l0 + 4 * ROW_H + 3 * ROW_GAP
y_t0 = y_l1 + ROW_GAP                         # row T (outputs up)
y_t1 = y_t0 + SL_H
H = round(y_t1 + 2.8, 1)

C = dict(ls="#c9b3e6", ls_e="#7a5aa6", logic="#bfe3c4", logic_e="#3c8a49", xg="#ffd59e", xg_e="#b7791f",
         pd="#f4b6b6", rb="#a8d0f0", rb_e="#2f6ea0", an="#2f6ea0", sel="#7a5aa6", dig="#3c8a49", sup="#888888")

fig, ax = plt.subplots(figsize=(15, 7.4))
ax.set_aspect("equal")

# old outline for scale

# new outline
ax.add_patch(Rectangle((0, 0), W, H, fill=False, ec="black", lw=1.6))
ax.text(W / 2, H + 12, f"s16_switch_matrix, clean-up floorplan (proposal): about {W:.0f} x {H:.0f} um",
        ha="center", fontsize=11, weight="bold")

# decoder sub-block extent
ax.add_patch(Rectangle((x0 - 1.5, y_b0 - 1.2), W_ROWS + 3.0, y_t1 - y_b0 + 2.4, fill=False, ec=C["ls_e"], lw=1,
                       ls=(0, (6, 3))))
ax.text(W + 2, y_b0 + 2, "dashed: s16_sm_decoder\n(sub-block, checked alone)", fontsize=7.5, color=C["ls_e"],
        va="bottom")


def slice_col(i, y0, name, up):
    x = x0 + i * P + (P - SL_W) / 2
    ax.add_patch(Rectangle((x, y0), SL_W, SL_H, fc=C["ls"], ec=C["ls_e"], lw=0.6))
    ax.text(x + SL_W / 2, y0 + SL_H / 2, name, rotation=90, ha="center", va="center", fontsize=6.3)
    # inputs (3.3 V side) toward the logic, outputs (5 V) away from it
    return x + SL_W / 2


# row T: outputs straight up to the top edge
for i, n in enumerate(ROW_T):
    xc = slice_col(i, y_t0, n, True)
    if n == "en_rb":
        ax.annotate("", xy=(0.3, y_t1 - 4), xytext=(xc - 2, y_t1 - 4),
                    arrowprops=dict(arrowstyle="-|>", color=C["sel"], lw=0.8))
        ax.plot([xc + 1.2, xc + 1.2], [y_t1, H], color=C["sel"], lw=0.8)       # en_rb_b up
        continue
    pair = n.startswith(("irb", "s2d", "d2s", "iref"))
    for dx in ((-1.2, 1.2) if pair else (1.2,)):
        ax.plot([xc + dx, xc + dx], [y_t1, H], color=C["sel"], lw=0.8)
ax.text(x0 + W_ROWS / 2, H + 2.5, "top edge: 34 pins straight above their slices (28 select lines, en_rb_b, bch_*, "
        "en_rx*); they rise without a jog", ha="center", fontsize=8, color=C["sel"])

# logic rows
for r in range(4):
    y = y_l0 + r * (ROW_H + ROW_GAP)
    ax.add_patch(Rectangle((x0 + 8, y), 202, ROW_H, fc=C["logic"], ec=C["logic_e"], lw=0.6))
ax.text(x0 + 8 + 101, y_l0 + 2 * (ROW_H + ROW_GAP) - ROW_GAP / 2,
        "3.3 V logic, 0xBAD: 136 standard cells in 4 abutted rows (122 gates, 12 mux4, 2 tie)\n"
        "channels between rows; each driving gate placed over / under its slice", ha="center", va="center",
        fontsize=7.5, color="#1f5a2a", bbox=dict(fc="white", ec="none", alpha=0.85, pad=1.0))
# dig pins east, at the logic
for k in range(37):
    y = y_l0 - 6 + k * 1.4
    ax.plot([x0 + 8 + 202, W], [y, y], color=C["dig"], lw=0.25, alpha=0.7)
ax.text(W + 2, (y_l0 + y_l1) / 2, "east: dig_in[23:0], enable,\ndig_out[11:0] (harness side),\n1.4 um pitch, "
        "at the logic", fontsize=7.5, color=C["dig"], va="center")
ax.text(-2, (y_l0 + y_l1) / 2, "west: en_s2d,\nen_d2s (3.3 V)", fontsize=7.5, color=C["dig"], va="center", ha="right")
ax.annotate("", xy=(0.3, (y_l0 + y_l1) / 2), xytext=(x0 + 8, (y_l0 + y_l1) / 2),
            arrowprops=dict(arrowstyle="-|>", color=C["dig"], lw=0.8))

# row B: outputs straight down to its xgates
xc_b = {}
for i, n in enumerate(ROW_B):
    xc_b[n] = slice_col(i, y_b0, n, False)
ax.text(-2, y_b0 + SL_H / 2, "west: en_oa(_b),\nen_bg(_b), en_rb", fontsize=7.5, color=C["sel"], va="center",
        ha="right")
ax.annotate("", xy=(0.3, y_b0 + SL_H / 2), xytext=(x0 + 2, y_b0 + SL_H / 2),
            arrowprops=dict(arrowstyle="-|>", color=C["sel"], lw=0.8))

# xgates / pull-downs under their slices
for n, xc in xc_b.items():
    if n in XG:
        ax.plot([xc - 1.2, xc - 1.2], [y_x1 + XG_H, y_b0], color=C["sel"], lw=0.7)
        ax.plot([xc + 1.2, xc + 1.2], [y_x1 + XG_H, y_b0], color=C["sel"], lw=0.7)
        ax.add_patch(Rectangle((xc - XG_W / 2, y_x1), XG_W, XG_H, fc=C["xg"], ec=C["xg_e"], lw=0.6))
        if XG[n] == 2:
            ax.add_patch(Rectangle((xc - XG_W / 2, y_x2), XG_W, XG_H, fc=C["xg"], ec=C["xg_e"], lw=0.6))
            ax.plot([xc + XG_W / 2 + 0.6] * 2, [y_x2 + XG_H / 2, y_x1 + XG_H / 2], color=C["sel"], lw=0.6)
    elif n in PD:
        ax.plot([xc, xc], [y_x1 + PD_H, y_b0], color=C["sel"], lw=0.7)
        ax.add_patch(Rectangle((xc - PD_W / 2, y_x1), PD_W, PD_H, fc=C["pd"], ec="#a33", lw=0.6))
ax.text(x0 + 17 * P + 1, y_x1 + XG_H + 0.5, "17 xgates; pair\npartners one row\ndown; 2 pull-downs", fontsize=6.3,
        va="top", color=C["xg_e"])

# analog channel: trunks, grouped by the xgates that use them
nets = ["vinp", "vinn", "outp", "outn", "bus0", "bus1", "vcm", "vcm_rb", "vref", "vref_rb", "vbias", "bus2",
        "bus3", "rx_ext_in"]
for k, n in enumerate(nets):
    y = y_an0 + 1.4 + k * 1.0
    east = n.startswith("bus") or n == "vbias"
    xa, xb = (x0 + 2 * P, W - XE - 26) if east else (0, x0 + 16 * P)
    ax.plot([xa, xb], [y, y], color=C["an"], lw=0.5)
ax.text(-2, 7, "west: vinp, vinn, outp, outn,\nvcm, vref, vcm_rb, vref_rb", fontsize=7.5, color=C["an"],
        va="center", ha="right")
# resistors at the east end of the analog channel, next to the analog_bus pins
for k, (n, h) in enumerate((("RB0", 10.4), ("RB1", 10.4), ("RB2", 7.4), ("RB3", 7.4))):
    x = W - XE - 25 + k * 6.2
    ax.add_patch(Rectangle((x, 2.0), 5.0, h, fc=C["rb"], ec=C["rb_e"], lw=0.6))
    ax.text(x + 2.5, 2.0 + h / 2, n, ha="center", va="center", rotation=90, fontsize=5.5, color=C["rb_e"])
ax.text(W + 2, 7, "east: analog_bus0..3 (through RB0..RB3),\nvbias (harness side)", fontsize=7.5, color=C["an"],
        va="center")
ax.text(x0 + 0.5, y_an1 + 0.4, "analog channel:\n14 trunks", fontsize=6.3, va="bottom", color=C["an"])
# bus3 / rx_ext_in up the east channel to the top
ax.plot([W - 3.5, W - 3.5], [y_an0 + 13.4, H], color=C["an"], lw=0.6)
ax.plot([W - 2.5, W - 2.5], [y_an0 + 14.4, H], color=C["an"], lw=0.6)
ax.text(W + 1, H - 1.0, "bus3, rx_ext_in (top, from XEXT / RB3)", fontsize=7, color=C["an"], ha="left", va="top")

# supplies
ax.text(W / 2 + 40, -7, "supplies: vdd5 / vss rails along each slice row and the xgate rows, vdd3 / vss along the logic "
        "rows; one strap per rail group to Metal3 pads on the edge that l2-slot names", ha="center", fontsize=7.5,
        color=C["sup"])

# legend for flow
ax.text(W + 72, y_t1 - 2, "signal flow:\nharness (east) -> logic\n-> level shifters ->\n"
        "  up: select lines\n  down: xgates -> analog", fontsize=7.5, va="top")

ax.set_xlim(-62, 440)
ax.set_ylim(-16, 168)
# scale comparison with today's block
ia = fig.add_axes([0.745, 0.27, 0.15, 0.2]); ia.set_aspect("equal"); ia.axis("off")
ia.add_patch(Rectangle((0, 0), 578.2, 210.14, fill=False, ls=(0, (4, 3)), ec="#999999", lw=0.8))
ia.add_patch(Rectangle((0, 0), W, H, fc="#eeeeee", ec="black", lw=0.8))
ia.set_xlim(-5, 585); ia.set_ylim(-5, 250)
ia.text(0, 225, f"same scale: today 578 x 210 (dashed)\nproposal {W:.0f} x {H:.0f} um: {W * H / (578.2 * 210.14):.0%} of the area",
        fontsize=7, va="bottom")
ax.set_xlabel("x (um)")
ax.set_ylabel("y (um)")
ax.text(-60, -13.5, "Pin edges as drawn follow the signal flow; where they end up in the slot is l2-slot's choice.",
        fontsize=7.5, color="#555555")
fig.savefig(out, dpi=150)
print(W, H)
