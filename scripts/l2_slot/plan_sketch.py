#!/usr/bin/env python3
"""slot_16 floorplan sketch v2 with the analog-line plan (owner 13 Dec 06:50: "start worrying about the width and
shielding of analog lines from the infrastructure side of the slot to the business (pad) end").

Writes docs/migration/l2-slot/render/slot_plan_v2.png: the v2 block placement (as sent at 06:40, a53112af), the
shielded analog band from the harness pins (east edge) to the west cluster, and the line table.

Numbers: harness pins from magic/slot16_wrapper.mag of the harness fork (vbias y 177.1..179.4, ibias0 180.5..182.8,
ibias1 183.9..186.2, analog_bus3..0 193.5..206.0, digital pins dig_out / dig_in / reset / enable / clk y 150.4..173.6,
all Metal3 at x 1271.9..1274.3); ibias0 / ibias1 = idac1 / idac2 of the harness biasgen, integer counts of 250 nA,
5 bit (verilog/dv/README); bias_dist_pd outputs 5 uA (its sheet); vcm / vref of the input pad: gates only (its
unsplit sheet); Metal1..4 90 mOhm/sq, Metal5 40 mOhm/sq (gf180mcuD-extract.tech, typical)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon

OUT = "docs/migration/l2-slot/render/slot_plan_v2.png"
W, H = 1274.27, 412.71

fig = plt.figure(figsize=(15, 10.2), dpi=130)
ax = fig.add_axes([0.05, 0.42, 0.93, 0.53])
tx = fig.add_axes([0.02, 0.0, 0.96, 0.40])
tx.axis("off")

ax.add_patch(Rectangle((0, 0), W, H, fill=False, ec="#444", lw=1.2))


def box(x, y, w, h, label, fc, ec="#333", alpha=0.35, ls="-", fs=8, hatch=None):
    ax.add_patch(Rectangle((x, y), w, h, fc=fc, ec=ec, alpha=alpha, lw=1.0, ls=ls, hatch=hatch))
    if label:
        ax.text(x + w / 2, y + h / 2, label, ha="center", va="center", fontsize=fs, color="#111")


for y0, y1, n in ((400.0, 412.2, "vss_5v0 trunk M5"), (378.5, 398.0, "vdd_5v0 trunk M5"),
                  (9.0, 17.0, "vdd_3v3 trunk M5")):
    ax.add_patch(Rectangle((0.5, y0), W - 8, y1 - y0, fc="#bbbbbb", alpha=0.35, lw=0))
    ax.text(200, (y0 + y1) / 2, n, fontsize=7, ha="center", va="center", color="#555")
# fixed: the pads' strips
box(0, 257.355, 120.985, 75, "input strip\ns2d_slot (fixed)", "#8ecae6")
box(0, 87.355, 240, 75, "output strip\nd2s_slot (fixed)", "#8ecae6")
# west: references and bias next to the pads
box(8.4, 338.8, 71.1, 46.41, "pad_ref_rb", "#ffd166", fs=7)
box(84.0, 338.8, 39.76, 39.06, "cap", "#e9c46a", fs=7)
box(128.1, 338.8, 27.76, 27.06, "cap", "#e9c46a", fs=7)
box(162.4, 245.0, 205.8, 106.4, "bias_dist_pd\n(receivers absorbed)\n205.8 x 106.4\niin_h0 / iin_h1 -> east edge", "#e76f51")
box(162.4, 180.6, 106.6, 41.87, "bg_core_pd", "#f4a261", fs=7)
box(275.1, 178.5, 56.92, 45.55, "oa_core_pd", "#f4a261", fs=7)
box(128.1, 270.2, 4.2, 4.8, "", "#555", alpha=0.8)
ax.text(131, 263, "XIS", fontsize=6, ha="center")
box(245.0, 140.0, 4.2, 4.8, "", "#555", alpha=0.8)
ax.text(247, 133, "XID", fontsize=6, ha="center")
# option: the pad-signal switches split out between the strips
box(126.0, 168.0, 30.0, 82.0, "", "#ffffff", ec="#6a4c93", alpha=1.0, ls="--")
ax.text(141, 209, "option:\nswap /\nmon /\nfeed\nswitches", fontsize=5.5, ha="center", va="center", color="#6a4c93")
# east: matrix, papst, art
box(390.6, 21.0, 578.2, 210.14, "s16_switch_matrix  578.2 x 210.14\n\nwest edge: analog switch column\n(vbias, bus0..3, vcm / vref, pad signals,"
    " bias select lines)\neast edge: digital pins (dig_in, enable, dig_out)", "#cdb4db")
box(395.0, 245.0, 461.35, 43.35, "papst_text + vss_5v0 Metal4 plate, no-fill over the plate\n(nothing underneath)", "#adb5bd")
box(1000.0, 160.0, 145.0, 215.0, "aloisius_art\n(nothing underneath)", "#90be6d")
# the shielded analog band S (Metal3 lines, Metal3 vss guards, vss planes Metal2 below / Metal4 above)
band = dict(fc="#2a9d8f", ec="#1d6f65", alpha=0.55, lw=0.8, hatch="////")
ax.add_patch(Polygon([(1270.0, 177.0), (1150.0, 177.0), (1150.0, 398.0), (370.0, 398.0), (370.0, 160.0),
                      (390.6, 160.0), (390.6, 377.0), (1170.0, 377.0), (1170.0, 206.5), (1270.0, 206.5)],
                     closed=True, **band))
ax.text(760, 387.8, "analog band S (7 lines, ~21 um): ibias0, ibias1, vbias, analog_bus0..3", fontsize=7, ha="center",
        va="center", color="#08332e", fontweight="bold")
ax.annotate("ibias0 / ibias1\ninto bias_dist_pd", xy=(368.2, 300), xytext=(405, 318), fontsize=6, color="#1d6f65",
            arrowprops=dict(arrowstyle="->", color="#1d6f65"))
ax.annotate("vbias, bus0..3 into\nthe matrix's west edge", xy=(392, 190), xytext=(240, 238), fontsize=6,
            color="#1d6f65", arrowprops=dict(arrowstyle="->", color="#1d6f65"))
# harness pins and the digital fan
ax.plot([1273.1] * 2, [177.0, 206.0], color="#1d6f65", lw=3.5)
ax.plot([1273.1] * 2, [150.4, 173.6], color="#000", lw=3.5)
ax.text(1262, 213, "analog pins", fontsize=6.5, ha="right", color="#1d6f65")
ax.text(1262, 141, "digital pins", fontsize=6.5, ha="right")
ax.plot([1205, 1274], [175.3, 175.3], color="#d62828", lw=1.2)
ax.text(1200, 175.3, "vss guard", fontsize=5.5, ha="right", va="center", color="#d62828")
ax.annotate("", xy=(975, 140), xytext=(1268, 160), arrowprops=dict(arrowstyle="->", color="#333"))
ax.text(1120, 128, "digital fan-in: south of the art, into the matrix's east edge", fontsize=6, ha="center")
ax.set_xlim(-10, W + 10)
ax.set_ylim(-10, H + 10)
ax.set_aspect("equal")
ax.set_xlabel("x (um)")
ax.set_ylabel("y (um)")
ax.set_title("slot_16 floorplan v2 + analog lines (l2-slot, 13 Dec 07:00 UTC): bias / reference blocks west next to the "
             "pad strips; matrix, papst_text, art east; analog lines in a shielded band north, digital south",
             fontsize=9.5)

rows = [
    ["line(s)", "from -> to", "DC current", "width, layer", "shielding"],
    ["ibias0, ibias1", "harness pins -> bias_dist_pd iin_h0 / iin_h1\n(NMOS diode receivers)",
     "sourced in, 0..7.75 uA\n(31 x 250 nA)", "1.0 um Metal3; ~1.15 mm:\n~100 Ohm, 0.8 mV at 7.75 uA", "band S"],
    ["vbias, analog_bus2", "harness -> matrix vcm select", "0 (gates)", "1.0 um Metal3", "band S"],
    ["analog_bus3", "harness <-> matrix vref select;\nIREF out (OA or BG copy)", "5 uA out (IREF)", "1.0 um Metal3",
     "band S"],
    ["analog_bus0, analog_bus1", "harness -> mon / feed switches -> pad signals", "0 (monitor high-Z,\nfeed into gates)",
     "1.0 um Metal3", "band S"],
    ["s16_an_0_outp / outn ->\nd2s_vinp / vinn", "input strip -> swap switches -> output strip\n(the signal path)",
     "0 (gates), AC", "1.0 um Metal3 pair,\nequal length", "vss guard on both sides, vss Metal4 above;\nno digital line in "
     "the channel"],
    ["vcm_rb, vref_rb -> vcm, vref", "pad_ref_rb -> matrix select -> strips", "0 (gates);\nbypass caps at pad_ref_rb",
     "1.0 um Metal3", "vss guards, vss Metal4 above"],
    ["irb, rb_ivcm, s2d_iref,\nd2s_iref", "bias_dist_pd -> pad_ref_rb / strips (west, short)", "5 uA each",
     "0.6 um Metal2", "vss guard where a digital line runs alongside"],
    ["band S, built as", "pins west 100 um, north at x 1150..1170,\nwest at y 377..398 under the vdd_5v0 trunk, "
     "down at x 370..390", "~1.15 mm per line", "lines 1.0 um, vss guards 1.0 um\nbetween (0.4 um space)", "vss planes Metal2 below /"
     " Metal4 above,\nguards via-tied every 10 um"],
]
tb = tx.table(cellText=rows[1:], colLabels=rows[0], loc="upper center", cellLoc="left",
              colWidths=[0.15, 0.30, 0.14, 0.17, 0.24])
tb.auto_set_font_size(False)
tb.set_fontsize(7.2)
tb.scale(1.0, 2.15)
for (r, c), cell in tb.get_celld().items():
    cell.set_edgecolor("#999")
    if r == 0:
        cell.set_text_props(fontweight="bold")
        cell.set_facecolor("#eeeeee")
tx.text(0.0, 0.035, "Width: every analog line carries <= 7.75 uA DC (<= 7.75 uA/um at 1 um width), so current density is far below "
        "any metal limit and the width is set by resistance and capacitance, not by current: 1.0 um Metal3 = ~90 Ohm/mm. "
        "Band S: ~0.2 fF/um to the planes (~230 fF per line), adjacent lines separated by a grounded guard.\n"
        "Digital lines (decoder select lines, enables, dig_in / dig_out) never run alongside an analog line; they cross only at "
        "90 degrees, on the far side of a vss plane. The vdd_5v0 drops cross band S on Metal4 through gaps in the vss plane.\n"
        "Option (needs a sheet split by g2-slot / l1-logic-macros): the pad-signal switches as a small block between the "
        "strips (dashed): the signal pair shrinks from ~550 um to ~200 um.", fontsize=7, va="bottom", wrap=True)
plt.savefig(OUT)
print("wrote", OUT)
