#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Task R, step 2 (docs/launch/L2_REJOIN_STRETTO_TASK.md): floorplan PROPOSAL of the re-joined output pad. The pad cell
(75 x 350 um, unchanged outline and frame position) and the slot part become one 75 um-wide rectangle: the slot part is
a strip cell at slot x = 0 in the output band y = 87.355 .. 162.355 um, continuing the pad cell straight into slot_16.

PLAN ONLY: block outlines, no routing, no layout file. The outlines come from the cells' GDS files (build_d2s_slot's
B.CELLS), optionally read at another git ref (--ref, e.g. an l1 session's branch) or replaced by reported numbers
(--sizes JSON: {"<cell>": [width, height]}, um, as the cell is drawn, unrotated).

The plan is a composition of rows (H: blocks side by side along u, GAP apart) and columns (V: stacked along v, GAP
apart), so it follows new outlines by itself. --pack adds a reference: the shortest strip a pure rectangle packing
(skyline, random restarts, both orientations) finds for the same blocks, ignoring signal flow, i.e. what the order of
the proposal costs.

Strip coordinates: u along the strip from the slot's west edge (u = slot x), v across it from the band's south edge
(v = slot y - 87.355). Pad pin at pad x p crosses at v = 75 - p (pad x 26 .. 56 -> v 49 .. 19).

    python3 scripts/l2_output_pad/plan_rejoin.py [--variant A|B] [--ref <git ref>] [--sizes f.json] [--pack N] [--png f]
      -> macros/gf180mcu_IOPadDiff2Single/render/plan_rejoin[_B].png, stdout table
"""
import argparse
import json
import os
import random
import subprocess
import sys
import tempfile

import klayout.db as db

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_d2s_slot as S  # noqa: E402  (cells and their files, as delivered)

B = S.B
R = B.R
WIDTH, BAND_Y0 = 75.0, 87.355
MARGIN, GAP = 1.0, 1.5
U_A = 2.0                                   # blocks start east of the pin stubs (u 0 .. 2)
PINS = [("en_hvd", 26.0), ("vfb", 31.0), ("vabp", 36.0), ("a", 41.0), ("vcn2", 46.0), ("b", 51.0), ("vabn", 56.0)]
KEEPOUT = (0.0, 4.52, 102.4 - BAND_Y0, 147.3 - BAND_Y0)     # Tim's Metal3 / Via2 strip at the slot's west edge
CELLS = {n: c for n, c, *_ in B.PLACE}
INNER = {"Xdeg": "Xunits"}                  # deg_r4_ab sits inside the units' channel, as today


# ---- outlines --------------------------------------------------------------------------------------------------------
class Sizes:
    def __init__(self, ref=None, override=None):
        self.ref, self.override, self.cache, self.src = ref, override or {}, {}, {}

    def __call__(self, cell):
        if cell in self.cache:
            return self.cache[cell]
        if cell in self.override:
            w, h = self.override[cell]
            self.src[cell] = "--sizes"
        else:
            path = B.CELLS[cell]
            ly = db.Layout()
            if self.ref:
                with tempfile.NamedTemporaryFile(suffix=".gds") as f:
                    f.write(subprocess.check_output(["git", "-C", R, "show", f"{self.ref}:{path}"]))
                    f.flush()
                    ly.read(f.name)
                self.src[cell] = f"{self.ref}:{path}"
            else:
                ly.read(os.path.join(R, path))
                self.src[cell] = path
            bb = ly.top_cells()[0].dbbox()
            w, h = bb.width(), bb.height()
        self.cache[cell] = (round(w, 2), round(h, 2))
        return self.cache[cell]


# ---- composition: X (one block), H (row along u), V (column along v) -------------------------------------------------
class X:
    def __init__(self, inst, rot=False):
        self.inst, self.rot = inst, rot

    def size(self, sz):
        w, h = sz(CELLS[self.inst])
        return (h, w) if self.rot else (w, h)

    def place(self, sz, u, v):
        du, dv = self.size(sz)
        return [(self.inst, CELLS[self.inst], self.rot, db.DBox(u, v, u + du, v + dv))]


class H:
    def __init__(self, *items):
        self.items = items

    def size(self, sz):
        s = [i.size(sz) for i in self.items]
        return sum(a for a, _ in s) + GAP * (len(s) - 1), max(b for _, b in s)

    def place(self, sz, u, v):
        out = []
        for i in self.items:
            out += i.place(sz, u, v)
            u += i.size(sz)[0] + GAP
        return out


class V(H):
    def size(self, sz):
        s = [i.size(sz) for i in self.items]
        return max(a for a, _ in s), sum(b for _, b in s) + GAP * (len(s) - 1)

    def place(self, sz, u, v):
        out = []
        for i in self.items:
            out += i.place(sz, u, v)
            v += i.size(sz)[1] + GAP
        return out


# section A at the pad edge: the drivers of the crossing nets vabn / vcn2 (PABN PCN2, NCL FNL), a (PCR), vabp copy (FPL)
SEC_A = V(X("Xnabs"), X("Xptails2"), X("Xlcasc"), X("Xpabs", True))
# two lanes: south = fold cascodes (b), loads, the unit array (vfb; vinp / vinn / vref at its east end);
#            north = bias tree (vabp), sinks, nmisc (iref), the small cells in their spare width
LANES = V(H(X("Xncasc", True), X("Xloads", True), X("Xunits", True)),
          H(V(X("Xtree"), H(X("Xinv1"), X("Xinv2"))), V(X("Xsink"), X("Xbpc", True)), V(X("Xnmisc"), X("Xedn", True))))
# section B at the east end: bias tails, level shifter, en_delay (the en_3v3, en_3v3_b, vdd3 ports here)
SEC_B = V(X("Xptails", True), X("Xlsp", True), X("Xlsn", True), H(X("Xedc"), X("Xedp", True)))
# variant A2: the units alone in the south lane; loads (pl, pr, l2 to lcasc), ncasc (l1, b; x, y over the units), bpc
# and tree (vbpc, vbn) in the north lane; sink (x, y, vbn) and nmisc (iref, en_*) turned into full-width columns at the
# units' east end, small cells on their tops; the en_delay trio together at the east end (edc + edn in section B, edp
# on top of the nmisc column next to it). The lane order is the best of the 96 orders tried for the HPWL below
# (signal nets x3), at the same length.
LANES2 = V(X("Xunits", True), H(X("Xloads", True), X("Xncasc", True), X("Xbpc", True), X("Xtree")))
COLS2 = H(V(X("Xsink", True), H(X("Xinv1"), X("Xinv2"))), V(X("Xnmisc", True), X("Xedp", True)))
SEC_B2 = V(X("Xptails", True), X("Xlsp", True), X("Xlsn", True), H(X("Xedc"), X("Xedn", True)))
PLANS = {"A": H(SEC_A, LANES, SEC_B),       # pad cell unchanged (the 8 Dec draft)
         "B": H(LANES, SEC_B),              # section A moved into the pad cell's D1 zone (FLOORPLAN_REJOIN.md)
         "A2": H(SEC_A, LANES2, COLS2, SEC_B2),
         "B2": H(LANES2, COLS2, SEC_B2)}
# slot-side ports at the east end (u = L, mid band) unless l2-slot wants them elsewhere; supplies not counted
EAST_PORTS = ("vinp", "vinn", "vref", "iref", "en_3v3", "en_3v3_b")
SUPPLIES = ("vdd", "vss", "vdd3")


def nets():
    """net -> instances, from build_d2s_slot's B.PLACE port maps (the d2s_slot connectivity)."""
    out = {}
    for inst, _, _, _, _, m in B.PLACE:
        for net in m.values():
            if net and net not in SUPPLIES and inst not in INNER:
                out.setdefault(net, set()).add(inst)
    return out


def hpwl(bx, length, variant):
    """Half-perimeter wire length over the block centres and the pins (west pins at u = 0; in variant B* the nets that
    then cross the edge from section A in the pad cell; east ports at u = L, v = 37.5). Supplies excluded."""
    c = {i: ((b.left + b.right) / 2, (b.bottom + b.top) / 2) for i, *_, b in bx}
    west = {n: (0.0, WIDTH - p) for n, p in PINS}
    if variant.startswith("B"):                 # section A sits in the pad cell: its nets enter at the edge
        for inst in ("Xnabs", "Xptails2", "Xlcasc", "Xpabs"):
            c[inst] = (-20.0, WIDTH / 2)
    tot, per = 0.0, {}
    for net, insts in nets().items():
        pts = [c[i] for i in insts if i in c] + ([west[net]] if net in west else []) + \
              ([(length, WIDTH / 2)] if net in EAST_PORTS else [])
        if len(pts) < 2:
            continue
        us, vs = [p[0] for p in pts], [p[1] for p in pts]
        per[net] = max(us) - min(us) + max(vs) - min(vs)
        tot += per[net]
    return tot, per


def check(bx):
    err = []
    for inst, _, _, b in bx:
        if b.bottom < MARGIN - 1e-6 or b.top > WIDTH - MARGIN + 1e-6 or b.left < U_A - 1e-6:
            err.append(f"{inst} leaves the strip ({b})")
    for i in range(len(bx)):
        for j in range(i + 1, len(bx)):
            a, b = bx[i][3], bx[j][3]
            gap = max(b.left - a.right, a.left - b.right, b.bottom - a.top, a.bottom - b.top)
            if gap < GAP - 1e-6:
                err.append(f"{bx[i][0]} / {bx[j][0]}: gap {gap:.2f} < {GAP}")
    return err


# ---- reference: pure rectangle packing (skyline, bottom-left along u), ignoring signal flow --------------------------
def skyline(rects, height, where=None):
    """rects: [(w, h, name)] already grown by GAP; height: usable v (grown by GAP). Each rect goes where its far edge
    along u is lowest, in either orientation. Returns the packed length along u or None if a rect fits nowhere;
    `where` (a list) receives (name, u0, v0, du, dv)."""
    sky = [(0.0, height, 0.0)]                       # segments (v0, v1, u_top)
    length = 0.0
    for w, h, name in rects:
        best = None
        for du, dv in ((w, h), (h, w)):
            if dv > height + 1e-9:
                continue
            for k, (v0, _, _) in enumerate(sky):
                if v0 + dv > height + 1e-9:
                    break
                top = max(t for a, b, t in sky if b > v0 + 1e-9 and a < v0 + dv - 1e-9)
                key = (top + du, top, v0)
                if best is None or key < best[0]:
                    best = (key, v0, dv, top + du, top, du)
        if best is None:
            return None
        _, v0, dv, newtop, u0, du = best
        if where is not None:
            where.append((name, u0, v0, du, dv))
        v1 = v0 + dv
        new = []
        for a, b, t in sky:
            if b <= v0 + 1e-9 or a >= v1 - 1e-9:
                new.append((a, b, t))
                continue
            if a < v0:
                new.append((a, v0, t))
            if b > v1:
                new.append((v1, b, t))
        new.append((v0, v1, newtop))
        new.sort()
        merged = [new[0]]
        for a, b, t in new[1:]:
            if abs(t - merged[-1][2]) < 1e-9 and abs(a - merged[-1][1]) < 1e-9:
                merged[-1] = (merged[-1][0], b, t)
            else:
                merged.append((a, b, t))
        sky = merged
        length = max(length, newtop)
    return length


def pack_reference(blocks, sz, tries, seeds=(1, 2, 3, 4)):
    """Shortest strip found by the skyline packer under a local search (swap two blocks in the order, keep the change
    unless the strip grows; back to the best after 2000 steps without gain), `tries` steps per seed. Returns the strip
    length L with the plan's margins and the placement [(inst, DBox)]. A reference, not an optimum."""
    height = WIDTH - 2 * MARGIN + GAP
    base = [(sz(CELLS[i])[0] + GAP, sz(CELLS[i])[1] + GAP, i) for i in blocks]
    best_all, best_seq = None, None
    for seed in seeds:
        rng = random.Random(seed)
        cur = sorted(base, key=lambda r: -max(r[0], r[1]))
        cur_l = skyline(cur, height) or 1e9
        best, best_l, stale = list(cur), cur_l, 0
        for _ in range(tries):
            nxt = list(cur)
            i, j = rng.sample(range(len(nxt)), 2)
            nxt[i], nxt[j] = nxt[j], nxt[i]
            n = skyline(nxt, height)
            if n is not None and n <= cur_l + 1e-9:
                cur, cur_l = nxt, n
                if n < best_l - 1e-9:
                    best, best_l, stale = list(nxt), n, 0
                    continue
            stale += 1
            if stale > 2000:
                cur, cur_l, stale = list(best), best_l, 0
        if best_all is None or best_l < best_all:
            best_all, best_seq = best_l, best
    if best_all is None or best_all >= 1e9:
        return None, []
    where = []
    skyline(best_seq, height, where)
    return U_A + best_all - GAP + MARGIN, [(n, db.DBox(U_A + u, MARGIN + v, U_A + u + du - GAP, MARGIN + v + dv - GAP))
                                            for n, u, v, du, dv in where]


# ---- render -----------------------------------------------------------------------------------------------------------
def render(bx, length, png, variant):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    fig, ax = plt.subplots(figsize=(18, 4.2))
    # pad cell: pad y 0..350 runs along slot x -350..0 (r270 in the frame, core edge at slot x = 0)
    ax.add_patch(Rectangle((-350, 0), 350, WIDTH, fill=True, fc="#eeeeee", ec="k", lw=1))
    ax.text(-345, WIDTH - 6, "pad cell gf180mcu_IOPadDiff2Single (75 x 350, unchanged outline; "
            + ("section A moved into D1)" if variant.startswith("B") else "pad part as delivered)"), fontsize=8)
    for zy0, zy1, lab in ((209.75, 264.25, "D0: pad part (OP/ON drive, class-AB, Miller caps)"),
                          (311.75, 346.75, "D1: section A (nabs, ptails2, lcasc, pabs)" if variant.startswith("B")
                           else "D1")):
        ax.add_patch(Rectangle((zy0 - 350, 2.5), zy1 - zy0, 70, fill=False, ec="0.5", ls="--", lw=0.8))
        ax.text(zy0 - 348, 4, lab, fontsize=6, color="0.3")
    ax.add_patch(Rectangle((0, 0), length, WIDTH, fill=False, ec="tab:blue", lw=1.5))
    ax.add_patch(Rectangle((KEEPOUT[0], KEEPOUT[2]), KEEPOUT[1], KEEPOUT[3] - KEEPOUT[2], fc="tab:red", alpha=0.15))
    if variant.startswith("B"):
        ax.text(-2, WIDTH / 2, "10 crossing nets, positions open:\nen_hvd vfb vabp b l1 l2\npl pr vbpc vbp", fontsize=5,
                ha="right", va="center", color="tab:red")
    for net, px in ([] if variant.startswith("B") else PINS):
        v = WIDTH - px
        ax.plot([-1.6, 2.0], [v, v], color="tab:red", lw=1.5)
        ax.text(-2, v, net, fontsize=5, ha="right", va="center", color="tab:red")
    for inst, cell, rot, b in bx:
        ax.add_patch(Rectangle((b.left, b.bottom), b.width(), b.height(), fc="tab:green", alpha=0.25, ec="g"))
        ax.text(b.left + 0.5, b.bottom + b.height() / 2, f"{inst[1:]}\n{b.width():.0f}x{b.height():.0f}", fontsize=5,
                va="center")
    ax.text(length + 2, 40, "slot-side ports: vinp vinn vref iref en_3v3 en_3v3_b vdd3\n(east end; or north edge, "
            "as l2-slot needs)", fontsize=6)
    ax.set_xlim(-355, length + 70)
    ax.set_ylim(-3, WIDTH + 3)
    ax.set_aspect("equal")
    ax.set_xlabel("slot x (um); the strip v axis = slot y - 87.355")
    ax.set_title(f"Re-joined output pad, plan variant {variant}: pad cell 350 + strip {length:.1f} um, 75 um wide")
    plt.savefig(png, dpi=140, bbox_inches="tight")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--variant", default="A", choices=sorted(PLANS))
    ap.add_argument("--ref", help="read the cell GDS files at this git ref (e.g. origin/claude/l1-pmos-arrays)")
    ap.add_argument("--sizes", help='JSON {"<cell>": [width, height]} (um, unrotated) replacing the GDS outlines')
    ap.add_argument("--pack", type=int, default=0, help="also run the pure-packing reference with N restarts")
    ap.add_argument("--png", help="render file (default macros/gf180mcu_IOPadDiff2Single/render/plan_rejoin[_B].png)")
    a = ap.parse_args()
    sz = Sizes(a.ref, json.load(open(a.sizes)) if a.sizes else None)
    plan = PLANS[a.variant]
    bx = plan.place(sz, U_A, MARGIN)
    err = check(bx)
    length = max(b.right for *_, b in bx) + MARGIN
    cells = sum(b.width() * b.height() for *_, b in bx)
    inner = [f"{i} inside {o}" for i, o in INNER.items()]
    print(f"variant {a.variant}: strip length {length:.1f} um, area {length * WIDTH:.0f} um2, cell outlines {cells:.0f} "
          f"um2 ({', '.join(inner)}), fill {cells / (length * WIDTH) * 100:.1f} %")
    for inst, cell, rot, b in bx:
        print(f"  {inst:9s} {cell:24s} {'r90' if rot else '   '} u {b.left:7.2f} .. {b.right:7.2f}  "
              f"v {b.bottom:6.2f} .. {b.top:6.2f}  slot y {b.bottom + BAND_Y0:7.2f} .. {b.top + BAND_Y0:7.2f}")
    print("checks:", "pass" if not err else err)
    tot, per = hpwl(bx, length, a.variant)
    print(f"HPWL (block centres + pins, supplies excluded): {tot:.0f} um; longest: "
          + ", ".join(f"{n} {w:.0f}" for n, w in sorted(per.items(), key=lambda x: -x[1])[:6]))
    if a.ref or a.sizes:
        print("outlines from:", json.dumps(sz.src, sort_keys=True))
    if a.pack:
        ref, pk = pack_reference([i for i, *_ in bx], sz, a.pack)
        print(f"pure packing reference ({a.pack} search steps x 4 seeds, no signal flow): strip length "
              + (f"{ref:.1f} um; the proposal's order costs {length - ref:.1f} um" if ref else "none found"))
        for n, b in sorted(pk, key=lambda x: (x[1].left, x[1].bottom)):
            print(f"    {n:9s} u {b.left:7.2f} .. {b.right:7.2f}  v {b.bottom:6.2f} .. {b.top:6.2f}")
        if ref:
            print("    checks:", "pass" if not check([(n, "", False, b) for n, b in pk]) else check(
                [(n, "", False, b) for n, b in pk]))
    png = a.png or os.path.join(R, "macros", "gf180mcu_IOPadDiff2Single", "render",
                                "plan_rejoin.png" if a.variant == "A" else f"plan_rejoin_{a.variant}.png")
    render(bx, length, png, a.variant)
    print("render:", os.path.relpath(png, R))
    return 0 if not err else 1


if __name__ == "__main__":
    sys.exit(main())
