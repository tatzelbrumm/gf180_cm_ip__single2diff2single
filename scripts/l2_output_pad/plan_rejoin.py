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

    python3 scripts/l2_output_pad/plan_rejoin.py [--variant A|B|A2|B2|auto|autoB] [--ref <git ref>] [--sizes f.json]
                                                 [--case name] [--pack N] [--png f]
      -> macros/gf180mcu_IOPadDiff2Single/render/plan_rejoin[_<variant>][_<case>].png, stdout table

Variants: A / B (first draft) and A2 / B2 (evening draft) are fixed plans; auto / autoB search the templates T1 .. T6
(TEMPLATES) with free orientations and keep the best by score() (B: section A in the pad cell's D1 zone).
Outline cases for the l1 step-1 reports: docs/migration/l2-output-pad/rejoin_sizes/{base,v,vi}.json.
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
CELLS["Xinvs"] = "std_inv_2_pair"           # Xinv1 + Xinv2 as one block (l1-logic-macros P4: abutted, 7.58 x 4.78)
ALIAS = {"Xinv1": "Xinvs", "Xinv2": "Xinvs"}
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
        elif cell == "std_inv_2_pair":      # default: two std_inv_2 side by side, GAP apart (not abutted)
            w, h = self("std_inv_2")
            w = 2 * w + GAP
            self.src[cell] = "2 x std_inv_2 + GAP"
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
ASSIGN = {}                                 # orientation of the free blocks (rot=None) of the plan being evaluated


class X:
    """One block. rot: True = turned by 90 deg, False = as drawn, None = free (chosen by optimise())."""
    def __init__(self, inst, rot=None):
        self.inst, self.rot = inst, rot

    @property
    def turned(self):
        return ASSIGN.get(self.inst, False) if self.rot is None else self.rot

    def leaves(self):
        return [self]

    def size(self, sz):
        w, h = sz(CELLS[self.inst])
        return (h, w) if self.turned else (w, h)

    def place(self, sz, u, v):
        du, dv = self.size(sz)
        return [(self.inst, CELLS[self.inst], self.turned, db.DBox(u, v, u + du, v + dv))]


class H:
    def __init__(self, *items):
        self.items = items

    def leaves(self):
        return [x for i in self.items for x in i.leaves()]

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
SEC_A = V(X("Xnabs", False), X("Xptails2", False), X("Xlcasc", False), X("Xpabs", True))
# two lanes: south = fold cascodes (b), loads, the unit array (vfb; vinp / vinn / vref at its east end);
#            north = bias tree (vabp), sinks, nmisc (iref), the small cells in their spare width
LANES = V(H(X("Xncasc", True), X("Xloads", True), X("Xunits", True)),
          H(V(X("Xtree", False), H(X("Xinv1", False), X("Xinv2", False))), V(X("Xsink", False), X("Xbpc", True)),
            V(X("Xnmisc", False), X("Xedn", True))))
# section B at the east end: bias tails, level shifter, en_delay (the en_3v3, en_3v3_b, vdd3 ports here)
SEC_B = V(X("Xptails", True), X("Xlsp", True), X("Xlsn", True), H(X("Xedc", False), X("Xedp", True)))
# variant A2: the units alone in the south lane; loads (pl, pr, l2 to lcasc), ncasc (l1, b; x, y over the units), bpc
# and tree (vbpc, vbn) in the north lane; sink (x, y, vbn) and nmisc (iref, en_*) turned into full-width columns at the
# units' east end, small cells on their tops; the en_delay trio together at the east end (edc + edn in section B, edp
# on top of the nmisc column next to it). The lane order is the best of the 96 orders tried for the HPWL below
# (signal nets x3), at the same length.
LANES2 = V(X("Xunits", True), H(X("Xloads", True), X("Xncasc", True), X("Xbpc", True), X("Xtree", False)))
COLS2 = H(V(X("Xsink", True), H(X("Xinv1", False), X("Xinv2", False))), V(X("Xnmisc", True), X("Xedp", True)))
SEC_B2 = V(X("Xptails", True), X("Xlsp", True), X("Xlsn", True), H(X("Xedc", False), X("Xedn", True)))
PLANS = {"A": H(SEC_A, LANES, SEC_B),       # pad cell unchanged (the 8 Dec draft)
         "B": H(LANES, SEC_B),              # section A moved into the pad cell's D1 zone (FLOORPLAN_REJOIN.md)
         "A2": H(SEC_A, LANES2, COLS2, SEC_B2),
         "B2": H(LANES2, COLS2, SEC_B2)}


# ---- templates with free orientations (variants auto / autoB): which block goes in which section is fixed by the
# template, the orientation of every block is chosen by optimise(). Section A: a1 (one column) or a2 (pabs beside nabs).
def _sec_a(kind):
    if kind == "a1":
        return V(X("Xnabs"), X("Xptails2"), X("Xlcasc"), X("Xpabs"))
    return V(H(X("Xnabs"), X("Xpabs")), X("Xptails2"), X("Xlcasc"))


def _east(kind):
    """Everything east of section A: the units' lane, the north lane, columns, section B."""
    if kind == "T1":    # A2: tree in the north lane; sink and nmisc columns
        return [V(X("Xunits"), H(X("Xloads"), X("Xncasc"), X("Xbpc"), X("Xtree"))),
                V(X("Xsink"), X("Xinvs")), V(X("Xnmisc"), X("Xedp")),
                V(X("Xptails"), X("Xlsp"), X("Xlsn"), H(X("Xedc"), X("Xedn")))]
    if kind == "T2":    # sink in the north lane; tree column with edc / edn on top
        return [V(X("Xunits"), H(X("Xloads"), X("Xncasc"), X("Xbpc"), X("Xsink"))),
                V(X("Xtree"), X("Xedc"), X("Xedn")), V(X("Xnmisc"), X("Xedp")),
                V(X("Xptails"), X("Xlsp"), X("Xlsn"), X("Xinvs"))]
    if kind == "T3":    # sink in the north lane with edc / edn after it; tree column
        return [V(X("Xunits"), H(X("Xloads"), X("Xncasc"), X("Xbpc"), X("Xsink"), V(X("Xedc"), X("Xedn")))),
                V(X("Xtree"), X("Xinvs")), V(X("Xnmisc"), X("Xedp")),
                V(X("Xptails"), X("Xlsp"), X("Xlsn"))]
    if kind == "T4":    # tree and sink stacked in one column
        return [V(X("Xunits"), H(X("Xloads"), X("Xncasc"), X("Xbpc"), V(X("Xedc"), X("Xedn")))),
                V(X("Xtree"), X("Xsink")), V(X("Xnmisc"), X("Xedp")),
                V(X("Xptails"), X("Xlsp"), X("Xlsn"), X("Xinvs"))]
    if kind == "T5":    # sink in the north lane, the level shifter in its slack; tree column with edc / edn on top
        return [V(X("Xunits"), H(X("Xloads"), X("Xncasc"), X("Xbpc"), X("Xsink"), V(X("Xlsp"), X("Xlsn")))),
                V(X("Xtree"), X("Xedc"), X("Xedn")), V(X("Xnmisc"), X("Xedp")),
                V(X("Xptails"), X("Xinvs"))]
    if kind == "T6":    # sink in the north lane, en_delay / inverters in its slack; tree column with the bias tails
        return [V(X("Xunits"), H(X("Xloads"), X("Xncasc"), X("Xbpc"), X("Xsink"),
                                 V(X("Xedc"), X("Xedn"), X("Xinvs")))),
                V(X("Xtree"), X("Xptails")), V(X("Xnmisc"), X("Xedp")), V(X("Xlsp"), X("Xlsn"))]
    if kind == "T7":    # a flat fold-cascode cell (ncasc_d2s_pad) in the north lane, en_delay / bpc / inverters on it
        return [V(X("Xunits"), H(X("Xloads"), V(X("Xncasc"), H(X("Xedc"), X("Xedn"), V(X("Xbpc"), X("Xinvs")))),
                                 X("Xtree"))),
                V(X("Xsink"), X("Xedp")), V(X("Xnmisc")), V(X("Xptails"), X("Xlsp"), X("Xlsn"))]
    if kind == "T8":    # a flat fold-cascode cell in the north lane, the level shifter on it
        return [V(X("Xunits"), H(X("Xloads"), V(X("Xncasc"), H(X("Xlsp"), X("Xlsn"))), X("Xtree"))),
                V(X("Xsink"), X("Xinvs")), V(X("Xnmisc"), X("Xedp")),
                V(X("Xptails"), X("Xedc"), X("Xedn"), X("Xbpc"))]
    if kind == "T9":    # a flat fold-cascode cell with bpc on it; all enable logic (shifter, en_delay, inverters) east
        return [V(X("Xunits"), H(X("Xloads"), V(X("Xncasc"), X("Xbpc")), X("Xtree"))),
                V(X("Xsink"), X("Xedp")), V(X("Xnmisc"), H(X("Xedn"), X("Xinvs"))),
                V(X("Xptails"), X("Xlsp"), X("Xlsn"), X("Xedc"))]
    raise KeyError(kind)


TEMPLATES = [(a, e) for e in ("T1", "T2", "T3", "T4", "T5", "T6", "T7", "T8", "T9") for a in ("a1", "a2")]


def template(a, e, with_a=True):
    return H(*(([_sec_a(a)] if with_a else []) + _east(e)))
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


def in_pad(variant):
    """Variants with section A inside the pad cell (D1)."""
    return variant in ("B", "B2", "autoB")


def hpwl(bx, length, variant):
    """Half-perimeter wire length over the block centres and the pins (west pins at u = 0; in variant B* the nets that
    then cross the edge from section A in the pad cell; east ports at u = L, v = 37.5). Supplies excluded."""
    c = {i: ((b.left + b.right) / 2, (b.bottom + b.top) / 2) for i, *_, b in bx}
    for i, j in ALIAS.items():
        if i not in c and j in c:
            c[i] = c[j]
    west = {n: (0.0, WIDTH - p) for n, p in PINS}
    if in_pad(variant):                 # section A sits in the pad cell: its nets enter at the edge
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


SIGNAL = ("a", "b", "l1", "l2", "pl", "pr", "x", "y", "vfb")    # weighted x3 in the score


def score(plan, sz, variant):
    """(score, length, HPWL, boxes, errors). score = L + 0.002 x HPWL with the signal nets x3 (500 um of weighted
    wiring count as 1 um of strip); a plan that fails check() scores 1e6 per error."""
    bx = plan.place(sz, U_A, MARGIN)
    err = check(bx)
    length = max(b.right for *_, b in bx) + MARGIN
    tot, per = hpwl(bx, length, variant)
    w = sum(x * (3 if n in SIGNAL else 1) for n, x in per.items())
    return (1e6 * len(err) if err else 0) + length + 0.002 * w, length, tot, bx, err


def optimise(plan, sz, variant, starts=30, seed=1):
    """Orientations of the plan's free blocks by coordinate descent (turn one block, keep it if the score drops) from
    `starts` random starts; the first start has every block as drawn. Leaves the best orientations in ASSIGN."""
    free = [x.inst for x in plan.leaves() if x.rot is None]
    rng = random.Random(seed)
    best = None
    for s in range(starts):
        ASSIGN.clear()
        ASSIGN.update({i: (s > 0 and rng.random() < 0.5) for i in free})
        cur = score(plan, sz, variant)[0]
        improved = True
        while improved:
            improved = False
            for i in rng.sample(free, len(free)):
                ASSIGN[i] = not ASSIGN[i]
                n = score(plan, sz, variant)[0]
                if n < cur - 1e-9:
                    cur, improved = n, True
                else:
                    ASSIGN[i] = not ASSIGN[i]
        if best is None or cur < best[0] - 1e-9:
            best = (cur, dict(ASSIGN))
    ASSIGN.clear()
    ASSIGN.update(best[1])
    return score(plan, sz, variant)


def search(sz, with_a=True):
    """Every template, orientations optimised; returns [(score, length, hpwl, name, plan, assign)], best first."""
    out = []
    variant = "auto" if with_a else "autoB"
    for a, e in TEMPLATES:
        if not with_a and a != "a1":
            continue
        plan = template(a, e, with_a)
        sc, length, tot, _, err = optimise(plan, sz, variant)
        name = f"{e}" + (f"/{a}" if with_a else "")
        out.append((sc, length, tot, name, plan, dict(ASSIGN), err))
    out.sort(key=lambda r: r[0])
    return out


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
def render(bx, length, png, variant, label=None):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    fig, ax = plt.subplots(figsize=(18, 4.2))
    # pad cell: pad y 0..350 runs along slot x -350..0 (r270 in the frame, core edge at slot x = 0)
    ax.add_patch(Rectangle((-350, 0), 350, WIDTH, fill=True, fc="#eeeeee", ec="k", lw=1))
    ax.text(-345, WIDTH - 6, "pad cell gf180mcu_IOPadDiff2Single (75 x 350, unchanged outline; "
            + ("section A moved into D1)" if in_pad(variant) else "pad part as delivered)"), fontsize=8)
    for zy0, zy1, lab in ((209.75, 264.25, "D0: pad part (OP/ON drive, class-AB, Miller caps)"),
                          (311.75, 346.75, "D1: section A (nabs, ptails2, lcasc, pabs)" if in_pad(variant)
                           else "D1")):
        ax.add_patch(Rectangle((zy0 - 350, 2.5), zy1 - zy0, 70, fill=False, ec="0.5", ls="--", lw=0.8))
        ax.text(zy0 - 348, 4, lab, fontsize=6, color="0.3")
    ax.add_patch(Rectangle((0, 0), length, WIDTH, fill=False, ec="tab:blue", lw=1.5))
    ax.add_patch(Rectangle((KEEPOUT[0], KEEPOUT[2]), KEEPOUT[1], KEEPOUT[3] - KEEPOUT[2], fc="tab:red", alpha=0.15))
    if in_pad(variant):
        ax.text(-2, WIDTH / 2, "10 crossing nets, positions open:\nen_hvd vfb vabp b l1 l2\npl pr vbpc vbp", fontsize=5,
                ha="right", va="center", color="tab:red")
    for net, px in ([] if in_pad(variant) else PINS):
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
    ax.set_title(f"Re-joined output pad, plan variant {label or variant}: pad cell 350 + strip {length:.1f} um, "
                 "75 um wide")
    plt.savefig(png, dpi=140, bbox_inches="tight")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--variant", default="A", choices=sorted(PLANS) + ["auto", "autoB"],
                    help="A / B: first draft; A2 / B2: evening draft; auto / autoB: template search (B: section A in "
                         "the pad cell)")
    ap.add_argument("--case", default="", help="label of the outline case (title, render name)")
    ap.add_argument("--ref", help="read the cell GDS files at this git ref (e.g. origin/claude/l1-pmos-arrays)")
    ap.add_argument("--sizes", help='JSON {"<cell>": [width, height]} (um, unrotated) replacing the GDS outlines')
    ap.add_argument("--pack", type=int, default=0, help="also run the pure-packing reference with N restarts")
    ap.add_argument("--png", help="render file (default macros/gf180mcu_IOPadDiff2Single/render/plan_rejoin[_B].png)")
    a = ap.parse_args()
    over = None
    if a.sizes:
        js = json.load(open(a.sizes))
        over = {k: v for k, v in js.items() if not k.startswith("_")}
        CELLS.update(js.get("_cells", {}))          # e.g. {"Xncasc": "ncasc_d2s_pad"}
    sz = Sizes(a.ref, over)
    ASSIGN.clear()
    if a.variant.startswith("auto"):
        res = search(sz, a.variant == "auto")
        print(f"template search ({a.variant}{', case ' + a.case if a.case else ''}): template, strip length, HPWL, "
              "checks")
        for sc, length, tot, name, _, _, err in res:
            print(f"  {name:6s} L {length:7.1f} um  HPWL {tot:5.0f} um  score {sc:8.1f}  "
                  + ("pass" if not err else f"{len(err)} errors"))
        _, _, _, name, plan, asg, _ = res[0]
        ASSIGN.update(asg)
        print("best:", name)
    else:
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
    tag = ("" if a.variant == "A" else f"_{a.variant}") + (f"_{a.case}" if a.case else "")
    png = a.png or os.path.join(R, "macros", "gf180mcu_IOPadDiff2Single", "render", f"plan_rejoin{tag}.png")
    render(bx, length, png, a.variant, a.variant + (f", outlines {a.case}" if a.case else ""))
    print("render:", os.path.relpath(png, R))
    return 0 if not err else 1


if __name__ == "__main__":
    sys.exit(main())
