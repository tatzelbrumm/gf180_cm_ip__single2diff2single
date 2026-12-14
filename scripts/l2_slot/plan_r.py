#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Task R, step 2 (docs/launch/L2_REJOIN_STRETTO_TASK.md, migration e269f33a): floorplan PROPOSAL for slot_16 with the
two re-joined pad strips. PLAN ONLY: block outlines (today's sizes), supply shapes, checks, resistance estimates and a
render; no layout file is written and no block is rebuilt (no layout commits before the coordinator confirms the l1
state).

Strips (the pads' slot parts, 75 um wide, from slot x = 0 in their bands; the pad sessions' step-2 drafts):
  input  s2d_slot  band y 257.355 .. 332.355, L = 195.0  (l2-input-pad's final, 8 Dec 17:45)
  output d2s_slot  band y  87.355 .. 162.355, L = 240.0  (l2-output-pad's final, delivered 0a6e1678)
The plan is checked for the drafts' lengths and for every length up to L_MAX (the reserve) in steps.

    python3 scripts/l2_slot/plan_r.py [--png <file>]
      -> prints the checks and the resistance tables; render docs/migration/l2-slot/render/plan_r.png
"""
import argparse
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
DELIVERED = os.path.join(ROOT, "handoff", "gf180_cm_slot16", "final", "gds", "slot_16.gds")   # md5 05e0f3ab...

SLOT = (0.0, 0.0, 1274.27, 412.71)
BANDS = {"in": (257.355, 332.355), "out": (87.355, 162.355)}   # pad frame: r270 at (26, 2088) / (26, 1918), slot at
STRIP_L = {"in": 120.985, "out": 240.0}                        # (375.76, 1755.65); pad x -0.16 .. 75.16 = the rails
L_MAX = 245.0              # reserve: either strip may grow to this length without a change of the slot plan
WEST = 380.0               # west zone x < 380: the slot circuits; x 380.5 .. 1189.5 is the art reserve
ART1 = (380.5, 18.0, 1189.5, 378.0)          # phase 3: free on every layer, Metal4 and Metal5 included
PAPST = (232.0, 187.7, 687.25, 225.05)       # original art boxes of the frame (owner 3 Dec: art ignored for now)
ALOIS = (70.0, 103.2, 207.3, 310.0)
KEEP = 0.5                 # slot shapes stay this far from a strip's outline (except the pin landings, which abut)
GAP = 1.0                  # min. distance between different supply nets on one layer in this plan (MT.2b 0.5, M4 0.3)

# Magic extract tech (gf180mcuD, typical): sheet resistance per layer, Ohm per via
RHO = {"M2": 0.09, "M3": 0.09, "M4": 0.09, "M5": 0.04}
RVIA = 4.5
VIA, VIA_PITCH = 0.26, 0.62          # V*.1 0.26; V*.2b 0.36 in 4x4 or larger arrays


def nvia(w, h):
    """vias of 0.26 um at 0.62 um pitch in a w x h box (enclosure ignored: a plan estimate)"""
    return int((w - VIA) / VIA_PITCH + 1) * int((h - VIA) / VIA_PITCH + 1)


# ---- blocks: (inst, cell, x0, y0, W, H, orientation, state, ports) -- today's outlines ----------------------------
# Row "oa + dist" (between the bands): oa_core_pd mirrored (MY, its PMOS mirror PM at its east end) and bias_dist_pd
# (R0, its mirror A at its west end) side by side, rows aligned (bias_dist_pd.y = oa.y + 27.5: A at block y 3.5, PM at
# 31.0), so that l1-pmos-arrays' P1 (one gate line through PM and A) can join them. Without P1 the blocks abut with
# their 2.1 um margins (positions below); with P1 bias_dist_pd moves 13.56 um west (block margins 2 x 2.1 + 9.36).
# pad_ref_rb: its four sub-blocks as one row (was 2 x 2, 136.44 x 98.79, too tall for any gap between the bands):
# vref_s2d_rb | bias_tree_rb (MY) | vcm_rb | bypass_rb; bias_tree_rb 15.4 um up, so that its pmos_tree_mirror row
# meets pmos_vcm_tail's row (P2; with today's cells all four sit on the channel). Row: 2.1 + 49.16 + 2.1 + 40.3 + 2.1 +
# 80.98 + 2.1 + 79.18 + 2.1 = 260.12 wide; 1.0 + 8.4 (channel) + 46.27 + 1.0 = 56.67 high (built and checked).
BLOCKS = [
    ("XC", "s16_ctrl", 16.8, 16.8, 121.8, 57.98, "MY", "moved (was 8.4, 150.5)",
     "east (MY): the pad nets; west: the others (the harness bundle comes along the bottom)"),
    ("XPD", "l2s_pd", 142.1, 63.0, 7.24, 7.53, "R0", "moved (was 128.8, 140)", "east of s16_ctrl's vcm / vref"),
    ("XBG", "bg_core_pd", 252.7, 21.0, 113.6, 58.55, "MX", "unchanged", "north (as today)"),
    ("XOA", "oa_core_pd", 104.3, 168.0, 61.6, 59.96, "R0", "moved (was 179.2, 21)", "north"),
    ("XD", "bias_dist_pd", 165.9, 195.3, 175.28, 33.08, "R0", "moved (was 179.2, 101.5)", "south (as today)"),
    ("XR", "pad_ref_rb", 8.4, 338.8, 248.08, 55.32, "R0", "re-arranged 1 x 4 (was 2 x 2 at 179.2, 151.2)", "south"),
    ("XDO", "l2s_do", 1225.0, 120.0, 14.26, 19.18, "R0", "unchanged", "as today"),
    ("XRB", "l2s_rbus", 1199.6, 192.0, 55.4, 15.4, "R270", "unchanged", "as today"),
]


def strips(L):
    return {k: (0.0, BANDS[k][0], L[k], BANDS[k][1]) for k in BANDS}


# the part of a wrapper Metal5 pin (y range) that the slot draws; the frame's pin is the full box (vdd_5v0: x 1269.94 ..
# 1274.25, y 251.145 .. 352.985), and in the chip the frame's own Metal5 covers it from x 1271.94 east
M5_PIN_Y = {"vdd_5v0": (332.985, 352.985)}


def supplies(L):
    """(net, layer, name, box) of the proposed supply network for the strip lengths L"""
    li, lo = L["in"], L["out"]
    yi0, yi1 = BANDS["in"]
    yo0, yo1 = BANDS["out"]
    s = [
        # vdd_5v0: pin bar and riser (east zone, free rectangle 3), top trunk 19.5 um, input feed plate 28 um (Metal5
        # wider than 30 um needs slots, MSLOT5.1: pin bar and riser 20 um, the feed plate 28 um),
        # spine 15 um down to R1, output feed on Metal4 (it crosses the vss spine)
        # MSLOT5.1 in the chip (harness runs 13 / 14): the frame's solid Metal5 continues the pin east to slot x 1290.86,
        # and the old riser + pin pad (x 1246 .. 1274.25, y 251.145 .. 352.985) made one plate with it. Tim (14 Dec):
        # "move the bottom edge of that connection up so that all of the wire is 20um wide". So the connection starts
        # at y 352.985 - 20: a 20 um pin bar across to the pin and a 20 um riser up to the trunk (it replaces the 3 um gap
        # of 24c56c7b); the wrapper's Metal5 pin is drawn only where the bar is (M5_PIN_Y)
        ("vdd_5v0", "M5", "pin bar", (1246.0, 332.985, 1274.25, 352.985)),
        ("vdd_5v0", "M5", "riser", (1246.0, 332.985, 1266.0, 398.0)),
        ("vdd_5v0", "M5", "trunk", (0.5, 378.5, 1266.0, 398.0)),
        ("vdd_5v0", "M5", "input feed", (li + KEEP, yi1 - 8.0, li + KEEP + 28.0, 398.0)),
        ("vdd_5v0", "M5", "spine", (310.0, 20.0, 325.0, 378.5)),
        ("vdd_5v0", "M5", "output feed", (lo + KEEP, yo1 - 10.1, 288.0, yo1 - 0.3)),
        ("vdd_5v0", "M4", "output crossing", (285.0, yo1 - 10.1, 325.0, yo1 - 0.3)),
        # vss_5v0: top trunk 12.2 um with a step onto its pin, spine 15 um (Metal4 under the vdd_5v0 trunk), feeds
        ("vss_5v0", "M5", "trunk", (0.5, 400.0, 1274.25, 412.2)),
        ("vss_5v0", "M5", "pin step", (1268.5, 368.95, 1274.25, 400.0)),
        ("vss_5v0", "M5", "spine", (290.0, 20.0, 305.0, 376.0)),
        ("vss_5v0", "M4", "spine crossing", (290.0, 371.0, 305.0, 412.0)),
        ("vss_5v0", "M5", "input feed", (li + KEEP, yi0 + 0.3, 305.0, yi0 + 12.6)),
        ("vss_5v0", "M5", "output feed", (lo + KEEP, yo0 + 0.3, 305.0, yo0 + 9.6)),
        # vdd_3v3: bottom trunk extended west to s16_ctrl; a 2 um riser to the output strip's vdd3 landing, Metal5
        # up to y 86.6 (it crosses the R1 Metal4 straps of the blocks' taps, y 82.1 .. 85.2), then Metal4
        ("vdd_3v3", "M5", "trunk", (4.5, 9.0, 1274.25, 17.0)),
        ("vdd_3v3", "M5", "output riser", (257.0, 9.0, 259.0, 86.6)),
        ("vdd_3v3", "M4", "output strap", (257.0, 85.8, 259.0, yo0 + 13.0)),
        ("vdd_3v3", "M4", "output jog", (lo + KEEP, yo0 + 10.3, 259.0, yo0 + 13.0)),
    ]
    return s


def stacks(L):
    """via stacks at the strips' east ends: (net, strip, box, levels); the box sits KEEP east of the strip's end,
    a Metal2 / Metal3 landing of KEEP width joins it to the strip's pin at x = L"""
    li, lo = L["in"], L["out"]
    yi0, yi1 = BANDS["in"]
    yo0, yo1 = BANDS["out"]
    return [
        ("vdd_5v0", "in", (li + KEEP, yi1 - 7.7, li + KEEP + 10.0, yi1 - 0.3), ("V4", "V3", "V2")),
        ("vss_5v0", "in", (li + KEEP, yi0 + 0.3, li + KEEP + 10.0, yi0 + 7.7), ("V4", "V3", "V2")),
        ("vdd_5v0", "out", (lo + KEEP, yo1 - 7.7, lo + KEEP + 10.0, yo1 - 0.3), ("V4", "V3", "V2")),
        ("vss_5v0", "out", (lo + KEEP, yo0 + 0.3, lo + KEEP + 10.0, yo0 + 7.7), ("V4", "V3", "V2")),
        ("vdd_3v3", "out", (lo + KEEP, yo0 + 10.3, lo + KEEP + 3.0, yo0 + 13.0), ("V3", "V2")),
    ]


# ---- geometry helpers -------------------------------------------------------------------------------------------------
def box_of(b):
    return (b[2], b[3], round(b[2] + b[4], 3), round(b[3] + b[5], 3))


def inter(a, b):
    return min(a[2], b[2]) - max(a[0], b[0]) > 1e-6 and min(a[3], b[3]) - max(a[1], b[1]) > 1e-6


def dist(a, b):
    dx = max(0.0, max(a[0], b[0]) - min(a[2], b[2]))
    dy = max(0.0, max(a[1], b[1]) - min(a[3], b[3]))
    return (dx * dx + dy * dy) ** 0.5


def grow(b, d):
    return (b[0] - d, b[1] - d, b[2] + d, b[3] + d)


def check(L):
    """list of (ok, text)"""
    out = []
    st = strips(L)
    blk = [(b[0], b[1], box_of(b)) for b in BLOCKS]
    sup = supplies(L)
    # 1. inside the slot
    bad = [i for i, _, bx in blk if not (bx[0] >= SLOT[0] and bx[1] >= SLOT[1] and bx[2] <= SLOT[2] and bx[3] <= SLOT[3])]
    bad += [f"{n}/{nm}" for n, _, nm, bx in sup if not (bx[0] >= 0 and bx[1] >= 0 and bx[2] <= SLOT[2] and bx[3] <= SLOT[3])]
    out.append((not bad, f"inside the slot outline: {'all' if not bad else bad}"))
    # 2. blocks do not overlap each other
    ov = [(a[0], b[0]) for k, a in enumerate(blk) for b in blk[k + 1:] if inter(a[2], b[2])]
    out.append((not ov, f"blocks overlap: {ov or 'none'}"))
    # 3. no block in a band's latitude in the west zone, none within KEEP of a band edge
    inb = [(i, k) for i, _, bx in blk for k, (y0, y1) in BANDS.items()
           if bx[0] < WEST and inter(bx, (0.0, y0 - KEEP, WEST, y1 + KEEP))]
    out.append((not inb, f"blocks in a band latitude (x < {WEST}, band +- {KEEP}): {inb or 'none'}"))
    # 4. nothing of the slot in or near a strip (the pad rectangle); landings excepted (they abut at x = L)
    ins = [(i, k) for i, _, bx in blk for k, s in st.items() if inter(bx, grow(s, KEEP))]
    ins += [(f"{n} {nm}", k) for n, _, nm, bx in sup for k, s in st.items() if inter(bx, grow(s, KEEP - 1e-3))]
    ins += [(f"{n} stack", k) for n, sk, bx, _ in stacks(L) for k, s in st.items() if inter(bx, grow(s, KEEP - 1e-3))]
    out.append((not ins, f"slot shapes within {KEEP} um of a strip: {ins or 'none'}"))
    # 5. art reserve free on every layer
    art = [i for i, _, bx in blk if inter(bx, ART1)] + [f"{n} {nm}" for n, _, nm, bx in sup if inter(bx, ART1)]
    out.append((not art, f"in the art reserve {ART1}: {art or 'none'}"))
    # 6. different supply nets on one layer apart by GAP (via stacks: their Metal4 / Metal3 landings count on M4)
    shapes = [(n, ly, nm, bx) for n, ly, nm, bx in sup]
    shapes += [(n, "M4", f"stack {sk}", bx) for n, sk, bx, lv in stacks(L) if "V4" in lv or "V3" in lv]
    shapes += [(n, "M5", f"stack {sk}", bx) for n, sk, bx, lv in stacks(L) if "V4" in lv]
    clash = [(a[0] + " " + a[2], b[0] + " " + b[2], a[1]) for k, a in enumerate(shapes) for b in shapes[k + 1:]
             if a[1] == b[1] and a[0] != b[0] and dist(a[3], b[3]) < GAP]
    out.append((not clash, f"different supplies on one layer closer than {GAP} um: {clash or 'none'}"))
    # 7. the original papst_text box: Metal4 / Metal5 through it (information; the art is ignored for now)
    pap = [f"{n} {nm} ({ly})" for n, ly, nm, bx in sup if inter(bx, PAPST)]
    out.append((True, f"info: Metal4 / Metal5 through the original papst_text box {PAPST}: {pap or 'none'}"))
    return out


# ---- resistance estimates ----------------------------------------------------------------------------------------------
def today_counts(gds):
    """Via counts on today's two vdd_5v0 paths, from the delivered GDS"""
    import klayout.db as db
    ly = db.Layout()
    ly.read(gds)
    top = ly.cell("slot_16")

    def n(layer, box):
        b = db.DBox(*box).to_itype(ly.dbu)
        return (db.Region(top.begin_shapes_rec_touching(ly.find_layer(*layer), b)) & db.Region(b)).count()
    V2, V3, V4 = (38, 0), (40, 0), (41, 0)
    return {"in": dict(v4=n(V4, (78.0, 378.5, 79.5, 387.5)), v3=n(V3, (78.0, 220.4, 79.5, 222.5)),
                       v2=n(V2, (77.5, 219.5, 80.5, 223.5))),
            "out": dict(v4=n(V4, (143.1, 378.5, 144.6, 387.5)), v3=n(V3, (143.1, 137.5, 144.6, 139.0)),
                        v2=n(V2, (142.5, 136.5, 145.5, 140.5)))}


def today_paths(cnt):
    """today's vdd_5v0 path from the slot's pin to s2d_slot / d2s_slot (delivered slot_16, md5 05e0f3ab)"""
    riser = ("Metal5 riser, 8 um, pin (y 300 .. 310) to the trunk", RHO["M5"] * 78.0 / 8.0)
    paths = {}
    for k, xd, y_tap, desc in (("in", 78.75, 221.2, "s2d_slot vdd pin (78.6, 222.4)"),
                               ("out", 143.85, 138.25, "d2s_slot vdd tap (143.85, 138.25)")):
        c = cnt[k]
        paths[k] = [riser,
                    (f"Metal5 trunk, 8 um (y 379 .. 387), x 1263 -> {xd}", RHO["M5"] * (1263.0 - xd) / 8.0),
                    (f"Via4 column, {c['v4']} vias", RVIA / c["v4"]),
                    (f"Metal4 drop, 1 um, y 383 -> {y_tap}", RHO["M4"] * (383.0 - y_tap) / 1.0),
                    (f"tap Via3, {c['v3']} vias", RVIA / c["v3"]),
                    (f"Via2 to Metal2, {c['v2']} via", RVIA / c["v2"]),
                    ("Metal2 to the pin (estimate)", 0.2)]
    return paths


def proposed_paths(L, m4_under_trunk=False):
    li, lo = L["in"], L["out"]
    yi1, yo1 = BANDS["in"][1], BANDS["out"][1]
    x_riser = 1256.0
    xin = li + KEEP + 14.0                    # input feed plate centre
    xsp = 317.5                               # vdd spine centre
    ytr = (378.5 + 398.0) / 2

    def trunk(x0, x1):
        r5 = RHO["M5"] * (x0 - x1) / 19.5
        if not m4_under_trunk:
            return r5
        span = max(0.0, min(x0, 1190.0) - max(x1, 312.0))      # Metal4 under the trunk from x 312 to 1190 (east of the vss crossing)
        r5a = RHO["M5"] * span / 19.5
        r4a = RHO["M4"] * span / 19.5
        return r5 - r5a + r5a * r4a / (r5a + r4a)
    sin = ("in", nvia(10.0, 7.4))
    p_in = [("Metal5 pin pad + riser, 28.25 um wide, pin (y 302) to the trunk", RHO["M5"] * (ytr - 302.0) / 28.25),
            (f"Metal5 trunk, 19.5 um (y 378.5 .. 398), x {x_riser:.0f} -> {xin:.1f}"
             + (" (+ Metal4 under it, x 312 .. 1190)" if m4_under_trunk else ""), trunk(x_riser, xin)),
            ("Metal5 input feed plate, 28 um wide, trunk -> stack", RHO["M5"] * (ytr - (yi1 - 4.0)) / 28.0),
            (f"via stack Via4 + Via3 + Via2, {sin[1]} vias per level (10 x 7.4 um)", 3 * RVIA / sin[1]),
            ("Metal2 + Metal3 landing, 7.4 um, to the strip's vdd pin", 0.045 * 5.0 / 7.4)]
    sout = nvia(10.0, 7.4)
    sv4 = nvia(3.0, 9.8)                      # the overlap of the crossing with each Metal5 end
    p_out = [p_in[0],
             (f"Metal5 trunk, 19.5 um, x {x_riser:.0f} -> {xsp}" + (" (+ Metal4)" if m4_under_trunk else ""),
              trunk(x_riser, xsp)),
             ("Metal5 vdd spine, 15 um, trunk -> output feed", RHO["M5"] * (ytr - (yo1 - 5.2)) / 15.0),
             (f"Via4 arrays spine -> Metal4 crossing -> Metal5 feed, 2 x {sv4} vias", 2 * RVIA / sv4),
             ("Metal4 crossing under the vss spine, 9.8 um, x 317.5 -> 286.5", RHO["M4"] * (xsp - 286.5) / 9.8),
             ("Metal5 output feed, 9.8 um, x 286.5 -> stack", RHO["M5"] * (286.5 - (lo + KEEP + 5.0)) / 9.8),
             (f"via stack Via4 + Via3 + Via2, {sout} vias per level", 3 * RVIA / sout),
             ("Metal2 + Metal3 landing, to the strip's vdd pin", 0.045 * 5.0 / 7.4)]
    return {"in": p_in, "out": p_out}


def table(rows):
    tot = sum(r for _, r in rows)
    lines = [f"    {d:78s} {r:7.3f}" for d, r in rows]
    return lines, tot


# ---- render ----------------------------------------------------------------------------------------------------------
COL = {"strip": "#257de0", "vdd_5v0": "#f47230", "vss_5v0": "#00b894", "vdd_3v3": "#f2a600"}
TEXT, TEXT2, BLOCK, SURF = "#191919", "#666666", "#c9c9c9", "#ffffff"


def render(L, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Patch, Rectangle

    fig = plt.figure(figsize=(13.0, 16.0), facecolor=SURF)
    ax0 = fig.add_axes((0.05, 0.765, 0.93, 0.20))      # whole slot, 1274 x 413
    ax1 = fig.add_axes((0.05, 0.085, 0.93, 0.64))      # west zone, 425 x 418

    def rect(ax, b, z, **kw):
        ax.add_patch(Rectangle((b[0], b[1]), b[2] - b[0], b[3] - b[1], zorder=z, **kw))

    def label(ax, x, y, t, fs, **kw):
        kw.setdefault("color", TEXT)
        ax.text(x, y, t, fontsize=fs, clip_on=True, zorder=8, **kw)

    def draw(ax, detail):
        ax.set_facecolor(SURF)
        rect(ax, SLOT, 1, fill=False, ec=TEXT, lw=1.0)
        for k, (y0, y1) in BANDS.items():
            rect(ax, (0, y0, SLOT[2], y1), 1, fc=COL["strip"], alpha=0.07, ec="none")
        rect(ax, ART1, 1, fc="none", ec=TEXT2, hatch="////", lw=0.6, alpha=0.45)
        if not detail:
            label(ax, 785, 300, "art reserve (phase 3): free on every layer", 9, ha="center", va="center",
                  color=TEXT2, bbox=dict(fc=SURF, ec="none", alpha=0.9))
            label(ax, 785, 125, "the pad bands' latitude: no slot devices west of x 380", 8, ha="center",
                  va="center", color=TEXT2, bbox=dict(fc=SURF, ec="none", alpha=0.9))
        for b, nm, xy in ((PAPST, "papst_text, original box", (236, 226.5)),
                          (ALOIS, "aloisius_art, original box", (72, 311.5))):
            rect(ax, b, 7, fill=False, ec=TEXT2, ls=(0, (4, 3)), lw=0.9)
            if detail:
                label(ax, xy[0], xy[1], nm, 7.5, color=TEXT2, va="bottom")
        for k, s in strips(L).items():
            rect(ax, s, 2, fc=COL["strip"], alpha=0.30, ec=COL["strip"], lw=1.2)
            rect(ax, (s[0], s[1], L_MAX, s[3]), 2, fill=False, ec=COL["strip"], ls=(0, (2, 2)), lw=0.9)
            if detail:
                label(ax, 6, (s[1] + s[3]) / 2,
                      f"{'input strip  s2d_slot' if k == 'in' else 'output strip  d2s_slot'}\n"
                      f"75 x {s[2]:.1f} um (draft)\nreserve to x {L_MAX:.0f}", 9, va="center")
        for b in BLOCKS:
            bx = box_of(b)
            rect(ax, bx, 3, fc=BLOCK, ec=TEXT, lw=0.8)
            if detail and bx[0] < WEST:
                fs = 9 if b[4] > 50 else 7
                lab = f"{b[1]}\n{b[4]:.1f} x {b[5]:.1f}" if b[4] > 50 else b[1]
                yy = (bx[1] + bx[3]) / 2 if b[4] > 50 else bx[3] + 1.5
                label(ax, (bx[0] + bx[2]) / 2, yy, lab, fs, ha="center", va="center" if b[4] > 50 else "bottom",
                      bbox=dict(fc=BLOCK if b[4] > 50 else SURF, ec="none", alpha=0.85, pad=0.5))
        for n, ly, nm, b in supplies(L):
            if ly == "M5":
                rect(ax, b, 4, fc=COL[n], alpha=0.45, ec=COL[n], lw=0.8)
            else:
                rect(ax, b, 5, fc="none", ec=COL[n], hatch="xxxx", lw=0.9)
        for n, sk, b, lv in stacks(L):
            rect(ax, b, 6, fc=TEXT, ec=TEXT, lw=0.5)
        if detail:
            for nm, x, y in (("R1", 2, 2.5), ("R3", 2, 248), ("R5", 2, 334.5)):
                label(ax, x, y, nm, 10, color=TEXT2, fontweight="bold")
            label(ax, 171, 232, "P1 joint (PM | A)", 7.5, ha="center", va="bottom")
            label(ax, 330, 318, "input strip:\neast-end pins,\nvdd / vss landings", 7.5, va="center")
            label(ax, 330, 135, "output strip:\neast-end pins,\nlandings", 7.5, va="center")
            label(ax, 1, 403.5, "vss_5v0 trunk 12.2 um", 7.5, va="center")
            label(ax, 1, 388, "vdd_5v0 trunk 19.5 um (Metal5)", 7.5, va="center")
            label(ax, 2, 12.5, "vdd_3v3 trunk (Metal5)", 7.5, va="center")

    draw(ax0, False)
    ax0.set_xlim(-5, SLOT[2] + 5)
    ax0.set_ylim(-5, SLOT[3] + 5)
    ax0.set_aspect("equal")
    ax0.set_title("slot_16, task R floorplan proposal (plan only, today's block outlines): whole slot",
                  fontsize=11, color=TEXT, loc="left")
    draw(ax1, True)
    ax1.set_xlim(-5, 420)
    ax1.set_ylim(-5, SLOT[3] + 5)
    ax1.set_aspect("equal")
    ax1.set_title("west zone, x 0 .. 420 um (the art reserve begins at x 380.5)", fontsize=11, color=TEXT,
                  loc="left")
    for ax in (ax0, ax1):
        ax.tick_params(colors=TEXT2, labelsize=8)
        for sp in ax.spines.values():
            sp.set_color(TEXT2)
            sp.set_linewidth(0.5)
        ax.set_xlabel("x (um)", fontsize=8, color=TEXT2)
        ax.set_ylabel("y (um)", fontsize=8, color=TEXT2)
    hand = [Patch(fc=COL["strip"], alpha=0.30, ec=COL["strip"], label="pad strip (the pad's slot part)"),
            Patch(fc="none", ec=COL["strip"], ls=(0, (2, 2)), label="strip reserve, x <= 245"),
            Patch(fc=BLOCK, ec=TEXT, label="slot block, today's outline"),
            Patch(fc="none", ec=TEXT2, ls=(0, (4, 3)), label="original art box (art ignored for now)"),
            Patch(fc=TEXT, ec=TEXT, label="via stack at a strip's east end"),
            Patch(fc=COL["vdd_5v0"], alpha=0.45, ec=COL["vdd_5v0"], label="vdd_5v0, Metal5"),
            Patch(fc="none", ec=COL["vdd_5v0"], hatch="xxxx", label="vdd_5v0, Metal4"),
            Patch(fc=COL["vss_5v0"], alpha=0.45, ec=COL["vss_5v0"], label="vss_5v0, Metal5"),
            Patch(fc="none", ec=COL["vss_5v0"], hatch="xxxx", label="vss_5v0, Metal4"),
            Patch(fc=COL["vdd_3v3"], alpha=0.45, ec=COL["vdd_3v3"], label="vdd_3v3, Metal5 / Metal4 (hatched)")]
    fig.legend(handles=hand, loc="lower center", ncol=5, fontsize=8.5, frameon=False, bbox_to_anchor=(0.5, 0.01))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    fig.savefig(path, dpi=100, facecolor=SURF)
    plt.close(fig)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--png", default=os.path.join(ROOT, "docs", "migration", "l2-slot", "render", "plan_r.png"))
    ap.add_argument("--gds", default=DELIVERED)
    a = ap.parse_args()
    ok_all = True
    lengths = [dict(STRIP_L)] + [dict(i=None) for _ in ()]
    sweep = [dict(STRIP_L)] + [{"in": li, "out": lo} for li in (175.0, 190.0, 210.0, L_MAX)
                                for lo in (190.0, 215.0, 239.4, L_MAX)]
    for L in sweep:
        res = check(L)
        bad = [t for ok, t in res if not ok]
        ok_all &= not bad
        if L is sweep[0]:
            print(f"checks for the drafts' lengths L_in {L['in']}, L_out {L['out']}:")
            for ok, t in res:
                print(f"  [{'ok' if ok else 'FAIL'}] {t}")
        elif bad:
            print(f"  FAIL at L_in {L['in']}, L_out {L['out']}: {bad}")
    print(f"length sweep L_in 175 .. {L_MAX}, L_out 190 .. {L_MAX} (16 cases): {'all pass' if ok_all else 'FAIL'}")
    del lengths

    if os.path.exists(a.gds):
        tp = today_paths(today_counts(a.gds))
    else:
        tp = None
        print(f"(no {a.gds}: today's path not measured)")
    for k, name in (("in", "input strip (s2d_slot)"), ("out", "output strip (d2s_slot)")):
        print(f"\nvdd_5v0, slot pin -> {name}")
        t_tot = None
        if tp:
            lines, t_tot = table(tp[k])
            print("  today (delivered slot_16):")
            print("\n".join(lines))
            print(f"    {'total':78s} {t_tot:7.3f}")
        for m4 in (False, True):
            lines, p_tot = table(proposed_paths(STRIP_L, m4)[k])
            print(f"  proposed{' + Metal4 under the trunk' if m4 else ''}:")
            print("\n".join(lines))
            print(f"    {'total':78s} {p_tot:7.3f}" + (f"   ({t_tot / p_tot:.1f} x less than today)" if t_tot else ""))
    render(STRIP_L, a.png)
    print(f"\nrender: {os.path.relpath(a.png, ROOT)}")
    return 0 if ok_all else 1


if __name__ == "__main__":
    raise SystemExit(main())
