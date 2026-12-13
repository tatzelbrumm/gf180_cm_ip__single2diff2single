# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""NMOS matching primitives of the gf180mcuD migration (session l1-nmos-arrays), on mos_array.py.

Every primitive is a function returning an ArraySpec; `build()` turns it into GDS, reference
netlists and a pin table. Sizes are parameters; the defaults are the provisional sizes stated in
docs/migration/l1-nmos-arrays/PRIMITIVES.md and are replaced when the schematic sessions publish
their device tables (docs/migration/g2-*/DEVICES.md).

    python3 scripts/primitives/nmos_arrays.py <primitive> [--out DIR] [key=value ...]
    python3 scripts/primitives/nmos_arrays.py --list

key=value overrides a parameter of the primitive function, e.g. w=2 l=4 rows=1.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mos_array import ArraySpec, MosArray, Segment   # noqa: E402

try:
    import pya as kdb
except ImportError:
    import klayout.db as kdb


# ---- pattern helpers ------------------------------------------------------------------------------
def spread(counts):
    """Interleave devices so that each one's legs are evenly spread: key (k + 0.5) / c per leg."""
    keyed = []
    for order, (dev, c) in enumerate(counts.items()):
        for k in range(c):
            keyed.append(((k + 0.5) / c, order, dev))
    return [d for _, _, d in sorted(keyed)]


def symmetric(counts, central=()):
    """1-D common-centroid sequence: left half spread, odd legs in the middle, mirrored right half.
    Exactly symmetric when at most one device has an odd count. Devices in `central` are put
    nearest to the middle among the odd ones."""
    half = {d: c // 2 for d, c in counts.items() if c // 2}
    odd = [d for d, c in counts.items() if c % 2]
    cen = [d for d in odd if d in central]
    rest = [d for d in odd if d not in central]
    k = len(rest) // 2
    odd = rest[:k] + cen + rest[k:]
    left = spread(half) if half else []
    return left + odd + left[::-1]


def cc_rows(counts, nrows):
    """Legs over rows for a 2-D common centroid (the caller reverses every odd row).
    1 row: symmetric(). 2 rows: row 0 gets ceil(c / 2) legs of each device, arranged by symmetric()
    with the devices of odd total count nearest the middle; row 1 is the same sequence with those
    devices' extra leg replaced by a dummy leg ('*'), so that after reversal row 1 is the point
    mirror of row 0. More rows: count // nrows per row, the remainder in the middle row(s), rows
    padded with dummy legs at both ends."""
    if nrows == 1:
        return [symmetric(counts)]
    if nrows == 2:
        r0 = {d: (c + 1) // 2 for d, c in counts.items()}
        oddtot = [d for d, c in counts.items() if c % 2]
        q0 = symmetric(r0, central=oddtot)
        q1 = list(q0)
        mid = (len(q0) - 1) / 2
        for d in oddtot:
            idx = min((i for i, x in enumerate(q1) if x == d), key=lambda i: abs(i - mid))
            q1[idx] = "*"
        return [q0, q1]
    rows = [dict() for _ in range(nrows)]
    mid = [nrows // 2] if nrows % 2 else [nrows // 2 - 1, nrows // 2]
    for d, c in counts.items():
        base, rem = divmod(c, nrows)
        for r in range(nrows):
            rows[r][d] = base
        order = mid + [r for r in range(nrows) if r not in mid]
        for k in range(rem):
            rows[order[k % nrows]][d] += 1
    seqs = [symmetric({d: c for d, c in r.items() if c}) for r in rows]
    n = max(len(q) for q in seqs)
    out = []
    for q in seqs:
        pad = n - len(q)
        out.append(["*"] * (pad // 2) + q + ["*"] * (pad - pad // 2))
    return out


def cc_grid(counts, nrows, ncols, weights=None, iters=60000, seed=1, yscale=2.0, pairs=(), fixed=None):
    """Place single fingers on an nrows x ncols grid (rest: dummies '*') so that every device's centroid
    is as close as possible to the grid centre (x in finger pitches, y in rows; y counts 2x, as a row is
    about two finger pitches high), weighted by weights[device]; then, among equal centroids, as few
    neighbours of different devices as possible (fewer diffusion breaks). Simulated annealing,
    deterministic (seed). Returns the rows as lists of device names, west to east."""
    import math
    import random
    rnd = random.Random(seed)
    w = weights or {}
    cells = [(r, c) for r in range(nrows) for c in range(ncols)]
    fixed = dict(fixed or {})                      # {(row, col): device or '*'}: not moved by the search
    left = dict(counts)
    for d in fixed.values():
        if d != "*":
            left[d] -= 1
    fill = [d for d, n in left.items() for _ in range(n)]
    free = [k for k, rc in enumerate(cells) if rc not in fixed]
    assert len(fill) <= len(free), "grid too small"
    fill += ["*"] * (len(free) - len(fill) - 0)
    rnd.shuffle(fill)
    full = [None] * len(cells)
    for k, rc in enumerate(cells):
        if rc in fixed:
            full[k] = fixed[rc]
    for k, d in zip(free, fill):
        full[k] = d
    fill = full
    xc, yc = (ncols - 1) / 2, (nrows - 1) / 2

    def cost(f):
        acc = {}
        for (r, c), d in zip(cells, f):
            if d == "*":
                continue
            a = acc.setdefault(d, [0.0, 0.0, 0])
            a[0] += c - xc; a[1] += yscale * (r - yc); a[2] += 1
        cc = sum(w.get(d, 1.0) * ((a[0] / a[2]) ** 2 + (a[1] / a[2]) ** 2) for d, a in acc.items())
        for (p1, p2, pw) in pairs:     # matched pair: the difference of the two centroids counts as well
            if p1 in acc and p2 in acc:
                a1, a2 = acc[p1], acc[p2]
                cc += pw * ((a1[0] / a1[2] - a2[0] / a2[2]) ** 2 + (a1[1] / a1[2] - a2[1] / a2[2]) ** 2)
        br = sum(1 for r in range(nrows) for c in range(ncols - 1)
                 if f[r * ncols + c] != f[r * ncols + c + 1])
        dummies_inside = sum(1 for r in range(nrows) for c in range(1, ncols - 1) if f[r * ncols + c] == "*"
                             and (r, c) not in fixed)
        return cc * 100 + br * 0.01 + dummies_inside * 0.05

    cur = cost(fill); best = (cur, list(fill))
    T = 1.0
    for k in range(iters):
        i, j = rnd.choice(free), rnd.choice(free)
        if fill[i] == fill[j]:
            continue
        fill[i], fill[j] = fill[j], fill[i]
        new = cost(fill)
        if new <= cur or rnd.random() < math.exp((cur - new) / max(T, 1e-9)):
            cur = new
            if cur < best[0]:
                best = (cur, list(fill))
        else:
            fill[i], fill[j] = fill[j], fill[i]
        T = 1.0 * (1 - k / iters) + 1e-4
    f = best[1]
    return [f[r * ncols:(r + 1) * ncols] for r in range(nrows)]


def legs_to_segment(seq, drains, gate, source, dummy_gate, end_dummies=1):
    """Common-source legs: S g D g S g D ... ; '*' is a dummy leg (both fingers on S, gate dummy_gate).
    end_dummies: dummy fingers (D = S = source, gate = dummy_gate) at each end of the row."""
    terms, gates = [source], []
    for _ in range(end_dummies):
        terms.append(source); gates.append(dummy_gate)
    for dev in seq:
        if dev == "*":
            terms += [source, source]; gates += [dummy_gate, dummy_gate]
        else:
            g = gate.get(dev) if isinstance(gate, dict) else gate
            terms += [drains[dev], source]; gates += [g, g]
    for _ in range(end_dummies):
        terms.append(source); gates.append(dummy_gate)
    return Segment(terms, gates)


def finger_row(seq, devs, dummy_gate, end_dummies=1, outer=("vss", "vdd"), dummy_strip=None):
    """Finger-level row: seq is a list of device names, one finger each ('*' = dummy finger on
    dummy_gate). devs[name] = dict(s=source, d=drain, g=gate, w=None, l=None). Each finger is
    oriented so that it shares its left terminal with the previous finger when the nets (and w, l)
    allow; otherwise a new diffusion strip starts. A new strip in the left half of the row starts
    with the source, in the right half with the drain, so that a symmetric sequence gives a mirror-
    symmetric layout (equal current directions on both halves). End dummies: D = S = the outer
    terminal, gate dummy_gate, same w / l as their neighbour."""
    n = len(seq)
    segs = []
    cur = None          # (terms, gates, w, l)

    def quiet(d):       # the device's terminal that may carry an end dummy (D = S on it): ground or supply
        for o in outer:
            if o in (d["s"], d["d"]):
                return o
        return None

    for i, name in enumerate(seq):
        d = devs[name]
        w, l = d.get("w"), d.get("l")
        if cur is not None and (cur[2], cur[3]) == (w, l) and cur[0][-1] in (d["s"], d["d"]):
            other = d["d"] if cur[0][-1] == d["s"] else d["s"]
            q = quiet(d)
            if i == n - 1 and end_dummies and q is not None and other != q:
                pass        # last finger would end on a signal net: start a new strip that ends on q
            else:
                cur[0].append(other); cur[1].append(d["g"])
                continue
        if cur is not None:
            segs.append(cur)
        left_src = (i + 0.5) <= n / 2
        a, b = (d["s"], d["d"]) if left_src else (d["d"], d["s"])
        if i + 1 < n:                     # look ahead: let the next finger share this finger's far side
            nx = devs[seq[i + 1]]
            if (nx.get("w"), nx.get("l")) == (w, l):
                if nx is d:               # a leg: source outside, drain shared in the middle
                    a, b = d["s"], d["d"]
                elif b not in (nx["s"], nx["d"]) and a in (nx["s"], nx["d"]):
                    a, b = b, a
        q = quiet(d)
        if end_dummies and q is not None:
            if i == 0 and a != q:
                a, b = b, a         # first finger of the row: the quiet terminal outward
            if i == n - 1 and b != q:
                a, b = b, a         # last finger of the row: the quiet terminal outward
        cur = ([a, b], [d["g"]], w, l)
    segs.append(cur)
    out = [Segment(t, g, w, l) for (t, g, w, l) in segs]
    if dummy_strip:      # end dummies as strips of their own, off: D = S = G = dummy_strip
        w0, l0 = out[0].w, out[0].l
        w1, l1 = out[-1].w, out[-1].l
        for _ in range(end_dummies):
            out.insert(0, Segment([dummy_strip, dummy_strip], [dummy_strip], w0, l0))
            out.append(Segment([dummy_strip, dummy_strip], [dummy_strip], w1, l1))
        return out
    for _ in range(end_dummies):
        f, z = out[0], out[-1]
        f.terms.insert(0, f.terms[0]); f.gates.insert(0, dummy_gate)
        z.terms.append(z.terms[-1]); z.gates.append(dummy_gate)
    return out


# ---- primitives ------------------------------------------------------------------------------------
def nmirror(name="nmirror", legs=None, drains=None, gate="ni", source="vss", w=1.5, l=6.0, rows=1,
            dummy_gate=None, end_dummies=1, ring=None, extra=None, extra_row=False, gates=None,
            side=None, grid=None, strips=None, **kw):
    """NMOS current-mirror array, common source, one gate net, ratios in legs (2 fingers of w x l).
    legs: {device: number of legs}; drains: {device: drain net}. A device whose drain net equals
    the gate net is the diode (strapped in the side gap). extra: {device: (drain, fingers, w)}:
    devices of another finger width, each as its own diffusion strip [S d S ...] at the east end of
    row 0 (not part of the common centroid; for a non-critical ratio such as a cascode bias)."""
    legs = legs or dict(NI=2, NBP=2, NABP=2, NBPC=1)
    drains = drains or dict(NI="ni", NBP="vbp", NABP="vabp", NBPC="vbpc")
    if grid:      # legs placed on a rows x cols grid by search (cc_grid), rows physical west to east
        seqs = cc_grid(legs, grid[0], grid[1], weights=dict.fromkeys(legs, 1.0), yscale=0.7)
        seqs = [q if r % 2 == 0 else q[::-1] for r, q in enumerate(seqs)]   # undone below
    else:
        seqs = cc_rows(legs, rows)
    dg = dummy_gate or gate
    gmap = dict(gates or {})
    for d in list(legs) + list(side or {}):
        gmap.setdefault(d, gate)
    rws = []
    for r, q in enumerate(seqs):
        q = q if r % 2 == 0 else q[::-1]
        rws.append([legs_to_segment(q, drains, gmap, source, dg, end_dummies)])
    if (extra and extra_row) or side or strips:
        rws.append([])
    for seg in (strips or []):    # strips of their own (own w / l / gate) at the start of the extra row
        rws[-1].append(seg)
    if side:      # devices of their own gate (e.g. a diode of another bias line) as legs in the extra row
        q = symmetric(side)
        rws[-1].append(legs_to_segment(q, drains, gmap, source, gmap[q[0]], end_dummies))
    for dev, (dn, nfing, wx) in (extra or {}).items():
        terms = [source]
        gates = []
        for k in range(nfing):
            terms.append(dn if k % 2 == 0 else source); gates.append(gate)
        (rws[-1] if (extra_row or side or strips) else rws[0]).append(Segment(terms, gates, w=wx))
    spec = ArraySpec(name=name, rows=rws, w=w, l=l, polarity="n", ring_net=source,
                     ring=ring or dict(N=True, S=True, E=True, W=True), **kw)
    spec.meta = dict(kind="nmirror", legs=legs, drains=drains, gate=gate, source=source, rows=rows,
                     legend={d: chr(65 + i) for i, d in enumerate(legs)},
                     pattern=["".join("*" if d == "*" else chr(65 + list(legs).index(d)) for d in
                                      (q if r % 2 == 0 else q[::-1])) for r, q in enumerate(seqs)],
                     pattern_full=seqs, dummy_gate=dg, end_dummies=end_dummies,
                     extra={k: dict(drain=v[0], fingers=v[1], w=v[2]) for k, v in (extra or {}).items()},
                     side=dict(side or {}), gates=gmap)
    return spec


# GF180 sizes of the output pad's tree (claude/g2-output-pad, macros/gf180mcu_IOPadDiff2Single/netlist/source/
# bias_tree_pd.spice, 2026-12-01): NI 6/6, NBP 6/6, NABP 12/6 (nf 2), NBPC 2.4/6, all on gate ni.
TREE_LEGS = dict(NI=2, NBP=2, NABP=4)
TREE_DRAINS = dict(NI="ni", NBP="vbp", NABP="vabp", BN="vbn")
TREE_EXTRA = dict(NBPC=("vbpc", 2, 1.2))


def nmirror_tree_slot(**k):
    """NMOS mirror of the bias tree (`bias_tree_pd` of the output pad, GF180 sizes of `g2-output-pad`):
    the diode NI that receives `iref` (drain = gate `ni`), the sinks NBP (`vbp`) and NABP (`vabp`) in
    legs of 2 x 1.5 um / 6 um (NI 6 um, NBP 6 um, NABP 12 um), and BN (the `vbn` diode, own gate `vbn`,
    6 um; matching group G13 of `g2-output-pad`), common source `vss`; NBPC (`vbpc`, 2 x 1.2 um = 2.4 um)
    as its own strip at the east end. Slot form: one row, 1-D common centroid."""
    args = dict(legs=dict(TREE_LEGS, BN=2), drains=TREE_DRAINS, extra=TREE_EXTRA, gates=dict(BN="vbn"))
    args.update(k)
    return nmirror(name="nmirror_tree_slot", rows=1, **args)


def nmirror_tree_pad(**k):
    """The same mirror, pad form: NI, NBP, NABP (8 legs and one dummy leg) on a 3 x 3 grid of legs placed by
    search for common centroids (cc_grid); BN (the `vbn` diode, ONE finger 6 / 6 um as in the schematic and
    near the fold sinks' 4.5 um fingers: narrow fingers raised the output stage's I_Q by 15 %, l2-output-pad
    BACKANNOTATION.md item 10) and NBPC (strip) in a fourth, short row.
    Width under 70 um for the pad's device zone."""
    args = dict(legs=TREE_LEGS, drains=TREE_DRAINS, extra=TREE_EXTRA, gates=dict(BN="vbn"),
                strips=[Segment(["vss", "vbn"], ["vbn"], w=6.0)],   # BN: one finger 6 / 6 um, as in the schematic
                grid=(3, 3))
    args.update(k)
    args.setdefault("extra_row", True)
    return nmirror(name="nmirror_tree_pad", rows=3, **args)


def nsink_d2s_pad(**k):
    """Fold sinks of the output pad's DDA (`d2s_mpdda_pd` XSX, XSY: 36 um / 6 um each, gate `vbn`,
    drains `x`, `y`, source `vss`; `g2-output-pad` matching group G4) in legs of 2 x 4.5 um / 6 um,
    4 legs each, on a 3 x 3 grid of legs (one dummy leg in the centre) placed by search: SX and SY both
    centred. Width under 70 um."""
    args = dict(legs=dict(SX=4, SY=4), drains=dict(SX="x", SY="y"), gate="vbn", w=4.5, l=6.0, grid=(3, 3),
                taps_after=[1])     # P+ tap strip as the vss track of the merged channel of rows 1 / 2 (LU.3 / LU.7)
    args.update(k)
    return nmirror(name="nsink_d2s_pad", rows=3, **args)


def ncasc_d2s_pad(w=7.5, l=3.0, **k):
    """Fold cascodes of the output pad's DDA (XCX: d `l1`, s `x`; XCY: d `b`, s `y`; 30 um / 3 um each,
    gate `vbnc`; matching group G5), each as 2 legs of 2 x 7.5 um, pattern CX CY CY CX in one row
    (the sources differ, so the strips break between CX and CY); end dummies as strips of their own, off
    (D = S = G = `vss`), so that no dummy loads the fold nodes `x`, `y`."""
    devs = dict(CX=dict(s="x", d="l1", g="vbnc"), CY=dict(s="y", d="b", g="vbnc"))
    seq = ["CX", "CX", "CY", "CY", "CY", "CY", "CX", "CX"]
    rows = [finger_row(seq, devs, dummy_gate="vbnc", dummy_strip="vss")]
    spec = ArraySpec(name="ncasc_d2s_pad", rows=rows, w=w, l=l, polarity="n", ring_net="vss", **k)
    spec.meta = dict(kind="finger_row", pattern=["AABBBBAA"], legend=dict(CX="A", CY="B"), devices=devs,
                     dummy_gate="vbnc", end_dummies=1)
    return spec


def oa_npair_slot(w=5.0, l=2.0, reps=3, **k):
    """Oguey-Aebischer NMOS pair (`oa_core_pd` of `g2-slot`): M10 (d `d10`, g `vnc`, s `vres`, 18 fingers
    of 5 um / 2 um) and M11 (diode `vnc`, s `vss`, 9 fingers), M10 : M11 = 2 : 1. Pattern A B A A B A A B A
    (A = M10, B = M11, the IHP layout's row), repeated `reps` times in ONE row for the strip under the art;
    the sources differ, so every A-B boundary is a diffusion break; A A pairs share their drain.
    Dummies at both ends on `vnc`."""
    devs = dict(A=dict(s="vres", d="d10", g="vnc"), B=dict(s="vss", d="vnc", g="vnc"))
    seq = list("ABAABAABA" * reps)
    rows = [finger_row(seq, devs, dummy_gate="vnc")]
    spec = ArraySpec(name="oa_npair_slot", rows=rows, w=w, l=l, polarity="n", ring_net="vss", **k)
    spec.meta = dict(kind="finger_row", pattern=["".join(seq)], legend=dict(M10="A", M11="B"),
                     devices=dict(M10=devs["A"], M11=devs["B"]), dummy_gate="vnc", end_dummies=1)
    return spec


def oa_triode_slot(w=1.0, l=17.5, **k):
    """Oguey-Aebischer triode pair (`oa_core_pd`): MCS (diode `vbr`, s `vss`) and MCL (d `vres`, g `vbr`,
    s `vss`), W 2 um / L 17.5 um each, drawn as 2 fingers of 1 um each in ONE strip
    vbr | MCS | vss | MCL | vres | MCL | vss | MCS | vbr: common centroid, each device one finger in each
    current direction. Dummies at both ends on `vbr` (D = S = `vbr`). Layout decision: nf 2 instead of 1."""
    devs = dict(S=dict(s="vss", d="vbr", g="vbr"), L=dict(s="vss", d="vres", g="vbr"))
    seg = Segment(["vbr", "vss", "vres", "vss", "vbr"], ["vbr"] * 4)
    seg.terms.insert(0, "vbr"); seg.gates.insert(0, "vbr")
    seg.terms.append("vbr"); seg.gates.append("vbr")
    spec = ArraySpec(name="oa_triode_slot", rows=[[seg]], w=w, l=l, polarity="n", ring_net="vss", **k)
    spec.meta = dict(kind="segment", pattern=["*SLLS*"], legend=dict(MCS="S", MCL="L"), devices=devs,
                     dummy_gate="vbr", end_dummies=1)
    return spec


# Replica bias of the slot (claude/g2-slot, macros/pad_ref_rb/netlist/source/pad_ref_rb.spice, DEVICES.md v2,
# 0c6abd5; sizes provisional there: they copy the input pad).
def nmirror_rb_slot(w=1.2, l=6.0, **k):
    """Replica tree row on gate `ni` (`bias_tree_rb`, `vref_s2d_rb`; `g2-slot` DEVICES.md v3, L 6 um): NI
    (diode `ni`, 6 um) and NBP (`vbp`, 2.4 um) in fingers of 1.2 um (their common unit): NI 5, NBP 2, in
    the order NI NI NBP NI NBP NI NI, which centres both exactly (two diffusion breaks); SF (`vref`, 2 um) as
    its own strip of 2 x 1.0 um at the east end. Source `vss`; dummies at both ends on `ni`."""
    devs = dict(I=dict(s="vss", d="ni", g="ni"), P=dict(s="vss", d="vbp", g="ni"))
    seq = list("IIPIPII")
    row = finger_row(seq, devs, dummy_gate="ni")
    row.append(Segment(["vss", "vref", "vss"], ["ni", "ni"], w=1.0))
    spec = ArraySpec(name="nmirror_rb_slot", rows=[row], w=w, l=l, polarity="n", ring_net="vss", **k)
    spec.meta = dict(kind="finger_row", pattern=["".join(seq) + " + SF"],
                     legend=dict(NI="I", NBP="P", SF="SF strip"), devices=dict(NI=devs["I"], NBP=devs["P"]),
                     dummy_gate="ni", end_dummies=1)
    return spec


def nmirror_bd_slot(**k):
    """OTA mirror of `vcm_rb`: BD (diode `bd`) and BM (`vcm`), 6 / 6 um each, gate `bd`, source `vss`,
    as legs of 2 x 1.5 um, BD BM BM BD; dummies on `bd` (IHP MDM0 / MDM1)."""
    args = dict(legs=dict(BD=2, BM=2), drains=dict(BD="bd", BM="vcm"), gate="bd", w=1.5, l=6.0)
    args.update(k)
    return nmirror(name="nmirror_bd_slot", rows=1, **args)


def nfold_rb_slot(w=10.0, l=2.0, **k):
    """Fold replica of the `vref` follower (`vref_s2d_rb`, `g2-slot` DEVICES.md v3): F (d `vdd`, g `vbnc`,
    s `vref`, 40 / 2 um = 4 fingers of 10 um, the pad's fold cascode unit); BNC (the `vbnc` diode, 1 / 15 um)
    as its own strip at the east end. End dummies on `vdd`."""
    devs = dict(F=dict(s="vref", d="vdd", g="vbnc"))
    row = finger_row(list("FFFF"), devs, dummy_gate="vbnc")
    row.append(Segment(["vss", "vbnc"], ["vbnc"], w=1.0, l=15.0))
    spec = ArraySpec(name="nfold_rb_slot", rows=[row], w=w, l=l, polarity="n", ring_net="vss", **k)
    spec.meta = dict(kind="finger_row", pattern=["FFFF + BNC"], legend=dict(F="F", BNC="strip"),
                     devices=dict(F=devs["F"]), dummy_gate="vbnc", end_dummies=1)
    return spec


def oa_nsmall_slot(**k):
    """The small NMOS of the Oguey-Aebischer core (`oa_core_pd`, claude/g2-slot): MC10 (d `vpc`, g `vbr`,
    s `d10`, 10 / 1 um), MS2 (d `ks`, g `vbr`, s `vss`, 10 / 1 um), MS3 (d `vpc`, g `ks`, s `vss`,
    0.5 / 2 um), SKS (d `ks`, g `en_b`, s `vss`, 1 / 1 um, v3). Not matched: one strip each, no dummies."""
    segs = [Segment(["d10", "vpc"], ["vbr"], w=10.0, l=1.0),
            Segment(["vss", "ks"], ["vbr"], w=10.0, l=1.0),
            Segment(["vss", "ks"], ["en_b"], w=1.0, l=1.0),
            Segment(["vss", "vpc"], ["ks"], w=0.5, l=2.0)]
    spec = ArraySpec(name="oa_nsmall_slot", rows=[segs], w=10.0, l=1.0, polarity="n", ring_net="vss", **k)
    spec.meta = dict(kind="strips", pattern=["MC10 | MS2 | SKS | MS3"], legend={})
    return spec


def nsw_rb_slot(**k):
    """NMOS switches of the replica bias (1 / 1 um each, `g2-slot` DEVICES.md v3): TGN (`iref` - `ni`, gate `en`), TDN (`ni` -
    `vss`, gate `en_b`), SPD of `vcm_rb` (`vcm` - `vss`, `en_b`), SPD of `vref_s2d_rb` (`vref` - `vss`,
    `en_b`). Strips share a terminal where the nets allow."""
    segs = [Segment(["iref", "ni", "vss", "vcm"], ["en", "en_b", "en_b"], w=1.0, l=1.0),
            Segment(["vss", "vref"], ["en_b"], w=1.0, l=1.0)]
    spec = ArraySpec(name="nsw_rb_slot", rows=[segs], w=1.0, l=1.0, polarity="n", ring_net="vss", **k)
    spec.meta = dict(kind="strips", pattern=["TGN TDN SPDcm | SPDref"], legend={})
    return spec


# Input pad (claude/g2-input-pad, docs/migration/g2-input-pad/DEVICES.md, macros/gf180mcu_IOPadSingle2Diff/
# netlist/source/s2d_mpdda.spice and s2d_pd.spice, 2026-12-01).
def nsink_s2d_pad(rows=3, cols=6, name="nsink_s2d_pad", **k):
    """Matching group S of the input pad: 17 identical fingers 6 / 6 um on gate `vbn`, source `vss`:
    SX 5 (`x`), SY 5 (`y`), SXC 3 (`xc`), SYC 3 (`yc`), BN 1 (the `vbn` diode). All counts are odd, so
    no symmetric pattern centres them all; cc_grid places them on a 3 x 6 grid by search (for the pad's device
    zone D0, 70 x 54.75 um), SX and SY weighted most, and the difference of their centroids weighted again
    (it sets the offset). `nsink_s2d_narrow`
    is the same group on a 6 x 3 grid. Neighbours of different devices share their
    source where the orientation allows, else the diffusion breaks. Dummies at the row ends on `vbn`."""
    devs = dict(X=dict(s="vss", d="x", g="vbn"), Y=dict(s="vss", d="y", g="vbn"),
                P=dict(s="vss", d="xc", g="vbn"), Q=dict(s="vss", d="yc", g="vbn"),
                B=dict(s="vss", d="vbn", g="vbn"), **{"*": dict(s="vss", d="vss", g="vbn")})
    grid = cc_grid(dict(X=5, Y=5, P=3, Q=3, B=1), rows, cols, weights=dict(X=10, Y=10, P=2, Q=2, B=1),
                   pairs=[("X", "Y", 40.0), ("P", "Q", 4.0)])
    rws = [finger_row(q, devs, dummy_gate="vbn") for q in grid]          # grid rows are physical (west to east)
    # P+ substrate tap strips between rows (owner, 2026-12-03, "tap strip"): LU.3 (MV 15 um) with margin and the
    # LU.7 guideline (tap contacts / gate area > 3 %) with the one-row ring. After an odd row the strip is the vss
    # track of the merged S/D channel (no extra height); after an even row it sits between the gate heads.
    k.setdefault("taps_after", {3: [0, 1], 6: [0, 1, 2, 3, 4], 9: [0, 1, 3, 4, 5, 6, 7]}.get(rows, []))
    spec = ArraySpec(name=name, rows=rws, w=6.0, l=6.0, polarity="n", ring_net="vss", **k)
    spec.meta = dict(kind="cc_grid", pattern=["".join(q) for q in grid],
                     legend=dict(SX="X", SY="Y", SXC="P", SYC="Q", BN="B"),
                     devices=dict(SX=devs["X"], SY=devs["Y"], SXC=devs["P"], SYC=devs["Q"], BN=devs["B"]),
                     dummy_gate="vbn", end_dummies=1)
    return spec


def nsink_s2d_narrow(**k):
    """Input pad sink group S (as `nsink_s2d_pad`) on a 6 x 3 grid: narrower and taller, for the narrow strip of
    the input pad's moved-block variant (still wider than 37 um at L 6 um with end dummies)."""
    return nsink_s2d_pad(rows=6, cols=3, name="nsink_s2d_narrow", **k)


def nsink_s2d_el(**k):
    """Input pad sink group S (as `nsink_s2d_pad`) for the side strip EL of the wide input pad (at most 35.0 um
    wide, request of `l2-input-pad`): two fingers per row in nine rows (cc_grid 9 x 2, one dummy position),
    Metal1 straps at 0.28 um space."""
    k.setdefault("strap_sp", 0.28)
    return nsink_s2d_pad(rows=9, cols=2, name="nsink_s2d_el", **k)


def ncasc_s2d_pad(**k):
    """Fold cascodes of the input pad (group CN), 10 / 2 um, one finger each, gate `vbnc`: CX (`voutp`
    from `x`), CY (`voutn` from `y`), CXC (`vcmfb` from `xc`), CYC (`vdd` from `yc`). Order
    CXC CX CY CYC (the signal pair in the middle); the sources differ, so each is its own strip;
    end dummies as strips of their own, off (D = S = G = `vss`)."""
    devs = dict(A=dict(s="xc", d="vcmfb", g="vbnc"), X=dict(s="x", d="voutp", g="vbnc"),
                Y=dict(s="y", d="voutn", g="vbnc"), B=dict(s="yc", d="vdd", g="vbnc"))
    row = finger_row(["A", "X", "Y", "B"], devs, dummy_gate="vbnc", dummy_strip="vss")
    spec = ArraySpec(name="ncasc_s2d_pad", rows=[row], w=10.0, l=2.0, polarity="n", ring_net="vss", **k)
    spec.meta = dict(kind="finger_row", pattern=["AXYB"], legend=dict(CXC="A", CX="X", CY="Y", CYC="B"),
                     devices=dict(CXC=devs["A"], CX=devs["X"], CY=devs["Y"], CYC=devs["B"]),
                     dummy_gate="vbnc", end_dummies=1)
    return spec


def nmirror_tree_s2d_pad(**k):
    """Input pad tree on gate `ni` (`s2d_bias_tree`): NI (diode, 6 / 6 um) and NBP (`vbp`, 6 / 6 um) in legs of
    2 x 1.5 um, one leg per row in four rows (NI, NBP centred in y: narrow, for the 37 um strip of the input
    pad); NBPC (`vbpc`, 2.4 / 6 um) as a strip of 2 x 1.2 um in a fifth row."""
    args = dict(legs=dict(NI=2, NBP=2), drains=dict(NI="ni", NBP="vbp"), extra=dict(NBPC=("vbpc", 2, 1.2)),
                extra_row=True, grid=(4, 1),
                # no west ring side: abuts nsink_s2d_pad's east ring, which serves both (l2-input-pad, task R, 8 Dec)
                ring=dict(N=True, S=True, E=True, W=False))
    args.update(k)
    return nmirror(name="nmirror_tree_s2d_pad", rows=4, **args)


def nsw_s2d_pad(**k):
    """Small NMOS of the input pad, not matched: TGN (`iref` - `ni`, gate `en_3v3`, 2 / 1 um), TDN (`ni` -
    `vss`, `en_3v3_b`, 1 / 1 um), TPN / TNN (`voutp` / `voutn` - `vcm`, `en_3v3_b`, 1 / 1 um), BNC (the
    `vbnc` diode, 1 / 15 um)."""
    segs = [Segment(["iref", "ni"], ["en_3v3"], w=2.0, l=1.0),
            Segment(["ni", "vss"], ["en_3v3_b"], w=1.0, l=1.0),
            Segment(["voutp", "vcm", "voutn"], ["en_3v3_b", "en_3v3_b"], w=1.0, l=1.0),
            Segment(["vss", "vbnc"], ["vbnc"], w=1.0, l=15.0)]
    # no guard ring: the input pad's block supplies the substrate tap (l2-input-pad, task R, 8 Dec); vss on Metal2 pins
    k.setdefault("ring", dict(N=False, S=False, E=False, W=False))
    spec = ArraySpec(name="nsw_s2d_pad", rows=[segs], w=1.0, l=1.0, polarity="n", ring_net="vss", **k)
    spec.meta = dict(kind="strips", pattern=["TGN | TDN | TPN TNN | BNC"], legend={})
    return spec


def nen_s2d_pad(**k):
    """Enable devices of the input pad (`s2d_en`, `g2-input-pad`): IN (d `en_b`, g `en_3v3`, s `vss`, 2 / 1 um) and
    the keeper KP (d `en_3v3`, g `en_b`, s `vss`, 1 / 50 um). Layout decision: KP is drawn as two fingers of
    1 / 25 um in series (internal node `kpm`), one per row, so that the cell fits the 37 um strip; the
    schematic should be back-annotated (two series devices, or L 50 um kept if the simulation shows no
    difference)."""
    r0 = [Segment(["vss", "en_b"], ["en_3v3"], w=2.0, l=1.0)]
    r1 = [Segment(["en_3v3", "kpm"], ["en_b"], w=1.0, l=25.0)]
    r2 = [Segment(["kpm", "vss"], ["en_b"], w=1.0, l=25.0)]
    # no guard ring: the input pad's block supplies the substrate tap (l2-input-pad, task R, 8 Dec); vss on Metal2 pins
    k.setdefault("ring", dict(N=False, S=False, E=False, W=False))
    spec = ArraySpec(name="nen_s2d_pad", rows=[r0, r1, r2], w=1.0, l=25.0, polarity="n", ring_net="vss", **k)
    spec.meta = dict(kind="strips", pattern=["IN", "KP (upper half)", "KP (lower half)"], legend={})
    return spec


def nab_d2s_pad(**k):
    """Class-AB NMOS of the output pad's DDA (`d2s_mpdda_pd`, `g2-output-pad`), L 1 um:
    row 0, group G10 (NCL = NCA, gate `vcn2`): NCL (d `l2`, s `ndl`) and NCA (d `a`, s `nda`), 8 um each as
    4 fingers of 2 um, NCL NCL NCA NCA NCA NCA NCL NCL (the sources differ: strips break between them);
    row 1, group G9 (gate `vabn`): FNL (d `ndl`, s `l1`, 12 um, 3 fingers of 4 um), ABN (d `nda`, s `b`,
    4 um), RN2 (the `vabn` diode, s `dabn`, 3.25 um), one strip each, ABN next to RN2. End dummies of both
    rows are off strips on `vss`."""
    d10 = dict(L=dict(s="ndl", d="l2", g="vcn2"), A=dict(s="nda", d="a", g="vcn2"))
    r0 = finger_row(list("LLAAAALL"), d10, dummy_gate="vcn2", dummy_strip="vss")
    r1 = [Segment(["vss", "vss"], ["vss"], w=4.0),
          Segment(["l1", "ndl", "l1", "ndl"], ["vabn"] * 3, w=4.0),
          Segment(["b", "nda"], ["vabn"], w=4.0),
          Segment(["dabn", "vabn"], ["vabn"], w=3.25),
          Segment(["vss", "vss"], ["vss"], w=3.25)]
    spec = ArraySpec(name="nab_d2s_pad", rows=[r0, r1], w=2.0, l=1.0, polarity="n", ring_net="vss", **k)
    spec.meta = dict(kind="rows", pattern=["LLAAAALL (NCL, NCA)", "FNL | ABN | RN2"],
                     legend=dict(NCL="L", NCA="A"), devices=d10, dummy_gate="vss (off strips)", end_dummies=1)
    return spec


def nmisc_d2s_pad(**k):
    """Small NMOS of the output pad, not matched (`g2-output-pad` DEVICES.md): row 0: tree switches TGN
    (`iref` - `ni`, gate `en_hv`, 2 / 0.7 um), TDN (`ni` - `vss`, `en_b`, 1 / 0.7), SABN (`vabn` - `vss`, `en_b`,
    1 / 0.7), IEN (`en_b` - `vss`, `en_hv`, 1 / 0.7), BNC (the `vbnc` diode, 1 / 12 um), the `vcn2` stack DC3,
    DC2, DC1 (diodes 2 / 2 um in series `vcn2` - `dc2` - `dc1` - `vss`); rows 1 and 2: the enable pull-down
    PDE1, PDE2 (0.5 / 50 um in series, `en_3v3` - `pde` - `vss`, gates `en_3v3`), one per row so that the
    cell stays narrower than a pad. Not here: SB (bulk on `vsso`)."""
    r0 = [Segment(["iref", "ni", "vss", "vabn"], ["en_hv", "en_b", "en_b"], w=2.0, l=0.7),
          Segment(["vss", "en_b"], ["en_hv"], w=1.0, l=0.7),
          Segment(["vss", "vbnc"], ["vbnc"], w=1.0, l=12.0),
          Segment(["vss", "dc1", "dc2", "vcn2"], ["dc1", "dc2", "vcn2"], w=2.0, l=2.0)]
    r1 = [Segment(["pde", "en_3v3"], ["en_3v3"], w=0.5, l=50.0)]
    r2 = [Segment(["vss", "pde"], ["en_3v3"], w=0.5, l=50.0)]
    spec = ArraySpec(name="nmisc_d2s_pad", rows=[r0, r1, r2], w=1.0, l=0.7, polarity="n", ring_net="vss", **k)
    spec.meta = dict(kind="strips", pattern=["TGN TDN SABN | IEN | BNC | DC1 DC2 DC3", "PDE1", "PDE2"], legend={})
    return spec


# Bandgap of the slot (claude/g2-slot, macros/bg_core_pd/netlist/source/bg_core_pd.spice, fde9cd5).
def bg_npair_slot(dummies=1, **k):
    """Bandgap NMOS pair (`bg_core_pd`): NA (diode `g`, s `ea`) and NB (d `vpc`, g `g`, s `eb`), W 10 / L 10 um
    each, as ONE vertical stack with abutted gates (owner, 2026-12-02): a single poly finger, L 10 um, runs
    through four islands of 5 um, NA NB NB NA from the bottom (common centroid in y, same x), every island with
    its source on the left (same orientation for NA and NB). The two NB islands are joined by Metal1 across
    their gap. Dummy columns (one finger through four 5 um islands each, D = S = G = `vss`) on both sides;
    `dummies=0` leaves them out. Layout decision: NA and NB nf 2 as two 5 um islands each, as in the schematic
    (W 10 nf 2)."""
    from stack_array import StackSpec
    spec = StackSpec(name="bg_npair_slot", rows=[], w=5.0, l=10.0, polarity="n", ring_net="vss", **k)
    spec.stack = dict(dummies=dummies, levels=[
        dict(dev="NA", s="ea", d="g", g="g", route="down"),
        dict(dev="NB", s="eb", d="vpc", g="g", route="join"),
        dict(dev="NB", s="eb", d="vpc", g="g", route="down"),
        dict(dev="NA", s="ea", d="g", g="g", route="down")])
    spec.meta = dict(kind="stack", pattern=["NA / NB / NB / NA (bottom to top), one finger, abutted gates"],
                     legend=dict(NA="level 0, 3", NB="level 1, 2"), dummy_gate="vss (dummy columns)",
                     end_dummies=dummies)
    return spec


def bg_npair_slot_r90(**k):
    """`bg_npair_slot` turned by 90 degrees (owner, 2026-12-02: "rotate the transistors to allow abutment of the
    gates", for review): the shared L 10 um gate runs horizontally, NA NB NB NA sit side by side from the west
    (a 90-degree rotation of the stack: NA at the east end ... ), dummy rows below and above. Pins become Metal2
    lines on the S / N edges."""
    spec = bg_npair_slot(**k)
    spec.name = "bg_npair_slot_r90"
    spec.stack["rotate"] = 90
    return spec


def bg_nsmall_slot(**k):
    """Small NMOS of the bandgap (`bg_core_pd`): MS2 (d `ks`, g `g`, s `vss`, 10 / 1 um), SKS (d `ks`, g `en_b`,
    s `vss`, 1 / 1 um), MS3 (d `vpg`, g `ks`, s `vss`, 0.5 / 2 um). One strip each."""
    segs = [Segment(["vss", "ks"], ["g"], w=10.0, l=1.0),
            Segment(["vss", "ks"], ["en_b"], w=1.0, l=1.0),
            Segment(["vss", "vpg"], ["ks"], w=0.5, l=2.0)]
    spec = ArraySpec(name="bg_nsmall_slot", rows=[segs], w=10.0, l=1.0, polarity="n", ring_net="vss", **k)
    spec.meta = dict(kind="strips", pattern=["MS2 | SKS | MS3"], legend={})
    return spec


PRIMITIVES = {
    "nmirror_tree_slot": nmirror_tree_slot,
    "nmirror_tree_pad": nmirror_tree_pad,
    "oa_npair_slot": oa_npair_slot,
    "oa_triode_slot": oa_triode_slot,
    "nsink_d2s_pad": nsink_d2s_pad,
    "ncasc_d2s_pad": ncasc_d2s_pad,
    "nmirror_rb_slot": nmirror_rb_slot,
    "nmirror_bd_slot": nmirror_bd_slot,
    "nfold_rb_slot": nfold_rb_slot,
    "oa_nsmall_slot": oa_nsmall_slot,
    "nsw_rb_slot": nsw_rb_slot,
    "nsink_s2d_pad": nsink_s2d_pad,
    "nsink_s2d_narrow": nsink_s2d_narrow,
    "nsink_s2d_el": nsink_s2d_el,
    "ncasc_s2d_pad": ncasc_s2d_pad,
    "nmirror_tree_s2d_pad": nmirror_tree_s2d_pad,
    "nsw_s2d_pad": nsw_s2d_pad,
    "nen_s2d_pad": nen_s2d_pad,
    "nab_d2s_pad": nab_d2s_pad,
    "nmisc_d2s_pad": nmisc_d2s_pad,
    "bg_npair_slot": bg_npair_slot,
    "bg_npair_slot_r90": bg_npair_slot_r90,
    "bg_nsmall_slot": bg_nsmall_slot,
}


# ---- build -----------------------------------------------------------------------------------------
def build(spec, outdir):
    os.makedirs(outdir, exist_ok=True)
    arr = MosArray(spec)
    gds = os.path.join(outdir, f"{spec.name}.gds")
    arr.ly.write(gds)
    with open(os.path.join(outdir, f"{spec.name}.spice"), "w") as fh:
        fh.write(f"* {spec.name}: reference netlist (M cards) for layout-versus-schematic\n")
        fh.write(arr.spice("M"))
    with open(os.path.join(outdir, f"{spec.name}_pdk.spice"), "w") as fh:
        fh.write(f"* {spec.name}: PDK subcircuit calls with nf, for simulation (include sm141064.ngspice)\n")
        fh.write(arr.spice("X"))
    info = dict(arr.info)
    info["meta"] = getattr(spec, "meta", {})
    with open(os.path.join(outdir, f"{spec.name}.json"), "w") as fh:
        json.dump(info, fh, indent=1, default=str)
    return arr, gds


def _parse(v):
    for t in (int, float):
        try:
            return t(v)
        except ValueError:
            pass
    if v.startswith("{") or v.startswith("["):
        return json.loads(v)
    return v


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] == "--list":
        for k, f in PRIMITIVES.items():
            print(k)
        sys.exit(0)
    prim = a[0]
    out = "."
    if "--out" in a:
        out = a[a.index("--out") + 1]
    kw = {}
    for x in a[1:]:
        if "=" in x and not x.startswith("--"):
            k, v = x.split("=", 1)
            kw[k] = _parse(v)
    spec = PRIMITIVES[prim](**kw)
    arr, gds = build(spec, out)
    i = arr.info
    print(f"{spec.name}: {i['width']:.2f} x {i['height']:.2f} um, area {i['area']} um2 -> {gds}")


# ---- re-layout with gates connected by abutment (owner, 2026-12-03, docs/launch/PRIMITIVE_RELAYOUT_TASK.md) --------
# Every transistor (finger) is an island on a horizontal poly line shared by all devices of the same gate net and L
# (line_array.py). Device content as before (devices, W, L, total nf, nets); dummies are islands at the line ends,
# D = S = vss, gate = the line's gate.
def _line_spec(name, lines, w, l, opts=None, meta=None, **k):
    """Gate-line cell. Guard ring: ONE contact row, 0.38 um (owner, 2026-12-03: "DOUBLE GUARD RING MAY BE
    EXCESSIVE"); LU.3 (MV): every NCOMP edge point within 15 um of a Psub tap, checked per cell."""
    from line_array import LineSpec
    k = dict(dict(ring_w=0.38), **k)
    spec = LineSpec(name=name, rows=[], w=w, l=l, polarity="n", ring_net="vss", **k)
    spec.lines = lines
    spec.line_opts = opts or {}
    spec.meta = dict(kind="gate lines", **(meta or {}))
    return spec


def _isl(dev, w, s, d):
    return dict(dev=dev, w=w, s=s, d=d)


def _dum(w):
    return dict(dev="dummy", w=w, s="vss", d="vss")


# End dummies of the gate lines: 1 um islands (owner, task R step 1, 8 Dec: proposal 1, "narrow end dummies"); the
# outer device still sees an island 0.36 um away (STI), the dummy's gate is the line's gate.
END_DUM = 1.0


def bg_npair_slot_line(**k):
    """Bandgap NMOS pair NA (s `ea`, d = g = `g`) and NB (s `eb`, d `vpc`, g `g`), W 10 / L 10 um each as two
    islands of 5 um: ONE gate line, L 10 um, through dummy NA NB NB NA dummy (common centroid along the line),
    sources below, drains above."""
    isl = [_dum(END_DUM), _isl("NA", 5.0, "ea", "g"), _isl("NB", 5.0, "eb", "vpc"), _isl("NB", 5.0, "eb", "vpc"),
           _isl("NA", 5.0, "ea", "g"), _dum(END_DUM)]
    return _line_spec("bg_npair_slot", [dict(gate="g", l=10.0, islands=isl)], 5.0, 10.0,
                      meta=dict(pattern=["*  NA NB NB NA  *"]), **k)


def oa_triode_slot_line(**k):
    """Oguey-Aebischer triode pair MCS (s `vss`, d = g = `vbr`) and MCL (s `vss`, d `vres`, g `vbr`), W 2 / L 17.5 um
    each as two islands of 1 um: ONE gate line through dummy MCS MCL MCL MCS dummy."""
    S, Lx = _isl("MCS", 1.0, "vss", "vbr"), _isl("MCL", 1.0, "vss", "vres")
    isl = [_dum(1.0), dict(S), dict(Lx), dict(Lx), dict(S), _dum(1.0)]
    return _line_spec("oa_triode_slot", [dict(gate="vbr", l=17.5, islands=isl)], 1.0, 17.5,
                      meta=dict(pattern=["*  MCS MCL MCL MCS  *"]), **k)


def nmirror_bd_slot_line(**k):
    """OTA mirror of `vcm_rb`: BD (s `vss`, d = g = `bd`) and BM (s `vss`, d `vcm`), 6 / 6 um each as four islands
    of 1.5 um: ONE gate line through dummy BD BD BM BM BM BM BD BD dummy."""
    D, M = _isl("BD", 1.5, "vss", "bd"), _isl("BM", 1.5, "vss", "vcm")
    isl = [_dum(END_DUM)] + [dict(D) if c == "D" else dict(M) for c in "DDMMMMDD"] + [_dum(END_DUM)]
    return _line_spec("nmirror_bd_slot", [dict(gate="bd", l=6.0, islands=isl)], 1.5, 6.0,
                      meta=dict(pattern=["*DDMMMMDD*"]), **k)


def nmirror_rb_slot_line(**k):
    """Replica tree on gate `ni`, L 6 um: NI (s `vss`, d = g = `ni`, 5 islands of 1.2 um), NBP (`vbp`, 2 islands of
    1.2 um), SF (`vref`, 2 islands of 1.0 um): ONE gate line through dummy I I P I P I I SF SF dummy."""
    I, P = _isl("NI", 1.2, "vss", "ni"), _isl("NBP", 1.2, "vss", "vbp")
    F = _isl("SF", 1.0, "vss", "vref")
    isl = [_dum(1.2)] + [dict(I) if c == "I" else dict(P) for c in "IIPIPII"] + [dict(F), dict(F), _dum(1.2)]
    return _line_spec("nmirror_rb_slot", [dict(gate="ni", l=6.0, islands=isl)], 1.2, 6.0,
                      meta=dict(pattern=["*IIPIPII FF*"]), **k)


# ---- compact gate-line cells (owner decisions, 2026-12-03, relayed by the coordinator): the five cells that grew
# in the first re-layout use the compact form under their original names. Owner: "ncasc_s2d_pad ncasc_d2s_pad:
# unnecessary duplication of center routes". Dummies on a gate line take the line's gate net, whatever is more
# compact; DFLD is removed.
# - share: facing lines use ONE set of buses between them (no duplicated centre routes);
# - Metal2 buses 0.38 um wide at 0.28 um space (Via1 land 0.38), COMP to first bus 0.15 um, islands 0.36 apart,
#   outermost bus to ring 0.30 um, line end to west ring 0.40 um.
COMPACT = dict(share=True, tb=0.15, gap=0.36, ring_gap=0.30)
CKW = dict(bus_w=0.38, bus_sp=0.28, side_gap=0.40)


def oa_npair_slot_line(**k):
    """Oguey-Aebischer pair M10 (A: s `vres`, d `d10`) and M11 (B: s `vss`, d = g = `vnc`), 18 : 9 islands of
    5 / 2 um: three gate lines `vnc`, L 2, of dummy A B A A B A A B A dummy, up / down / up (common centroid in x
    and y), ONE set of buses between facing lines. End dummies D = S = `vss`, G = `vnc`, 1 um each (with
    `vss` the outer drain side needs no bus; `vres` would need one)."""
    A, B = _isl("M10", 5.0, "vres", "d10"), _isl("M11", 5.0, "vss", "vnc")
    row = [_dum(END_DUM)] + [dict(A) if c == "A" else dict(B) for c in "ABAABAABA"] + [_dum(END_DUM)]
    lines = [dict(gate="vnc", l=2.0, islands=[dict(x) for x in row]) for _ in range(3)]
    return _line_spec("oa_npair_slot", lines, 5.0, 2.0, opts=dict(COMPACT),
                      meta=dict(pattern=["*ABAABAABA*"] * 3), **{**CKW, **k})


def nfold_rb_slot_line(**k):
    """Rearranged (owner: "where is this in the schematics? Needs to be completely rearranged"; "maybe the long
    narrow transistor on top should be taken out of the array structure"). F of `vref_s2d_rb` (s `vref`, d `vdd`,
    g `vbnc`, 40 / 2 um) as ONE 40 um island on a gate line (owner, task R step 1: proposal 2; was four 10 um
    islands, nf 4 -> nf 1, to back-annotate). BNC (the `vbnc` diode of `bias_tree_rb`,
    1 / 15 um) is no longer in this cell: l2-slot places it as a single transistor. The dummies DFLD (on no sheet)
    are removed (owner decision), so the line has no end dummies."""
    F = _isl("F", 10.0, "vref", "vdd")
    lines = [dict(gate="vbnc", l=2.0, islands=[dict(F, w=40.0)])]
    return _line_spec("nfold_rb_slot", lines, 40.0, 2.0, opts=dict(COMPACT),
                      meta=dict(pattern=["F (one island)"]), **{**CKW, **k})


def ncasc_d2s_pad_line(**k):
    """Fold cascodes of the output pad: CX (s `x`, d `l1`) and CY (s `y`, d `b`), gate `vbnc`, 30 / 3 um each as four
    islands of 7.5 um: two gate lines of dummy CX CY CY CX dummy (up and down: common centroid in x and y), drain
    sides facing: ONE set of centre buses `vss`, `l1`, `b`, `vbnc` for both lines. End dummies D = S = `vss`,
    G = `vbnc`, 1 um each."""
    X, Yd = _isl("CX", 7.5, "x", "l1"), _isl("CY", 7.5, "y", "b")
    row = [_dum(END_DUM), dict(X), dict(Yd), dict(Yd), dict(X), _dum(END_DUM)]
    lines = [dict(gate="vbnc", l=3.0, islands=[dict(x) for x in row]) for _ in range(2)]
    return _line_spec("ncasc_d2s_pad", lines, 7.5, 3.0, opts=dict(COMPACT),
                      meta=dict(pattern=["*XYYX*"] * 2), **{**CKW, **k})


def ncasc_s2d_pad_line(**k):
    """Fold cascodes of the input pad, 10 / 2 um each, gate `vbnc`: line 0 dummy CX CY dummy (CX: s `x`, d `voutp`;
    CY: s `y`, d `voutn`; the signal pair side by side), line 1 dummy CXC CYC dummy (CXC: s `xc`, d `vcmfb`;
    CYC: s `yc`, d `vdd`); drain sides facing: ONE set of centre buses. End dummies D = S = `vss`, G = `vbnc`,
    1 um each."""
    l0 = [_dum(END_DUM), _isl("CX", 10.0, "x", "voutp"), _isl("CY", 10.0, "y", "voutn"), _dum(END_DUM)]
    l1 = [_dum(END_DUM), _isl("CXC", 10.0, "xc", "vcmfb"), _isl("CYC", 10.0, "yc", "vdd"), _dum(END_DUM)]
    return _line_spec("ncasc_s2d_pad", [dict(gate="vbnc", l=2.0, islands=l0), dict(gate="vbnc", l=2.0, islands=l1)],
                      10.0, 2.0, opts=dict(COMPACT), meta=dict(pattern=["*  CX CY  *", "*  CXC CYC  *"]),
                      **{**CKW, **k})


def nab_d2s_pad_line(**k):
    """Class-AB NMOS of the output pad, L 1 um: gate line `vcn2`: dummy NCL NCL NCA NCA NCA NCA NCL NCL dummy (NCL:
    s `ndl`, d `l2`; NCA: s `nda`, d `a`; 4 islands of 2 um each, group G10); gate line `vabn`: dummy FNL FNL FNL
    ABN RN2 dummy (FNL: s `l1`, d `ndl`, 3 x 4 um; ABN: s `b`, d `nda`, 4 um; RN2: s `dabn`, d = g = `vabn`, 3.25 um;
    group G9). Both lines turned down, so that the sources `ndl`, `nda` of line `vcn2` and the drains `ndl`, `nda`
    of line `vabn` share ONE set of centre buses (no straps). End dummies D = S = `vss`, G = the line's gate."""
    Lc, Ac = _isl("NCL", 2.0, "ndl", "l2"), _isl("NCA", 2.0, "nda", "a")
    l0 = [_dum(END_DUM)] + [dict(Lc) if c == "L" else dict(Ac) for c in "LLAAAALL"] + [_dum(END_DUM)]
    l1 = [_dum(END_DUM), _isl("FNL", 4.0, "l1", "ndl"), _isl("FNL", 4.0, "l1", "ndl"), _isl("FNL", 4.0, "l1", "ndl"),
          _isl("ABN", 4.0, "b", "nda"), _isl("RN2", 3.25, "dabn", "vabn"), _dum(END_DUM)]
    return _line_spec("nab_d2s_pad", [dict(gate="vcn2", l=1.0, islands=l0), dict(gate="vabn", l=1.0, islands=l1)],
                      2.0, 1.0, opts=dict(COMPACT, orient=[-1, -1]),
                      meta=dict(pattern=["*LLAAAALL*", "*FFF ABN RN2*"]), **{**CKW, **k})


def nmirror_tree_rb_line(**k):
    """Bias tree of `bias_tree_rb` without SF (owner decision 3, 2026-12-03: SF separate from NI; l2-slot places SF
    as a single transistor). Sheet: claude/g2-slot 11839d6e, `macros/pad_ref_rb/netlist/source/pad_ref_rb.spice`:
    NI (d = g = `ni`, s `vss`, 6 / 6 um nf 5), NBP (d `vbp`, g `ni`, s `vss`, 2.4 / 6 um nf 2), MDTN6 (D = S = `vss`,
    G = `ni`, 2 / 6 um) and MDTN7 (D = S = `vss`, G = `ni`, 2.4 / 6 um). ONE gate line `ni`, L 6 um: MDTN7 MDTN6 NI NI
    NBP NI NBP NI NI MDTN6 MDTN7, islands of 1.2 um (NI, NBP, MDTN7) and 1.0 um (MDTN6): NI and NBP centred, MDTN7
    the end islands, MDTN6 where SF was, split over both ends (layout split: MDTN6 and MDTN7 nf 2 each)."""
    I, P = _isl("NI", 1.2, "vss", "ni"), _isl("NBP", 1.2, "vss", "vbp")
    D7, D6 = _isl("MDTN7", 1.2, "vss", "vss"), _isl("MDTN6", 1.0, "vss", "vss")
    isl = [dict(D7), dict(D6)] + [dict(I) if c == "I" else dict(P) for c in "IIPIPII"] + [dict(D6), dict(D7)]
    return _line_spec("nmirror_tree_rb", [dict(gate="ni", l=6.0, islands=isl)], 1.2, 6.0, opts=dict(COMPACT),
                      meta=dict(pattern=["7 6 IIPIPII 6 7"]), **{**CKW, **k})


RELAYOUT = {
    "bg_npair_slot": bg_npair_slot_line,
    "oa_npair_slot": oa_npair_slot_line,
    "oa_triode_slot": oa_triode_slot_line,
    "nmirror_bd_slot": nmirror_bd_slot_line,
    "nfold_rb_slot": nfold_rb_slot_line,
    "ncasc_d2s_pad": ncasc_d2s_pad_line,
    "ncasc_s2d_pad": ncasc_s2d_pad_line,
    "nab_d2s_pad": nab_d2s_pad_line,
    "nmirror_tree_rb": nmirror_tree_rb_line,
}
PRIMITIVES.update(RELAYOUT)
PRIMITIVES.pop("bg_npair_slot_r90", None)
# Retired (coordinator, 2026-12-03: nmirror_tree_rb accepted, 6a567e6a): nmirror_rb_slot (NI, NBP and SF on one line).
# Its generator functions stay above; its files stay in macros/nmos_primitives, marked in RETIRED.md.
PRIMITIVES.pop("nmirror_rb_slot", None)


# ---- rework, owner 2026-12-09 ("accepting your step-1 work was completely premature"): ------------------------------
# finger-row cells turned into gate lines ("rotate transistors by 90 degrees, connect poly by abutment"), Metal1 stubs
# wide enough for 2 to 4 vias (line_array.py), small or differently sized transistors out of the arrays (the l2 stages
# place them as single devices), series nodes as short local bridges ("reverse direction of one long transistor").
# Template: the IHP primitive skills (sg13cmos5l_cm_ip__single2diff2single, sudel_buecher,
# agents/A3_oa_nmos_primitives/out/skill and agents/A4_oa_pmos_primitives/out/skill): rotated fingers on one gate
# strip, narrow end dummies with a Metal1 strap (D = S), ties only where latch-up needs them, small devices out of the
# matched array or as a coda.
# tb 0.22 um: a via landing of the facing line on the bus next to a line keeps M1.2a (0.23 um) from that line's
# contact pads (with 0.15 um only a same-net pad could sit under it).
REWORK_OPTS = dict(COMPACT, dummy_strap=True, taps=True, tb=0.22)


def _leg_lines(rows, drains, gate, w, l, fingers=2, coda=None):
    """Lines from a placement pattern of legs (one row of the pattern = one gate line, same order): every leg is
    `fingers` islands of w (its drain, source `vss`), '*' a dummy leg (D = S = `vss`, strapped), narrow end dummies.
    coda: {line index: [islands]} appended after that line's east end dummy (not part of the matched pattern)."""
    lines = []
    for r, q in enumerate(rows):
        isl = [_dum(END_DUM)]
        for d in q:
            for _ in range(fingers):
                isl.append(_dum(w) if d == "*" else _isl(d, w, "vss", drains[d]))
        isl.append(_dum(END_DUM))
        isl += [dict(x) for x in (coda or {}).get(r, [])]
        lines.append(dict(gate=gate, l=l, islands=isl))
    return lines


def nmirror_tree_pad_line(**k):
    """Output pad tree on gate `ni` (NI diode `ni`, NBP `vbp`, NABP `vabp`; legs of 2 x 1.5 / 6 um) in the same
    3 x 3 leg pattern as before (cc_grid), each pattern row one gate line `ni`, L 6 um; NBPC (`vbpc`, 2 x 1.2 um) as a
    coda at the east end of line 2; BN (`vbn` diode, one island 6 / 6 um) on its own gate line `vbn` on top.
    Lines up / down / up / down: drain sides of lines 0-1 and 2-3 share one set of buses, the `vss` sources of
    lines 1-2 share a P+ tap strip."""
    rows = cc_grid(TREE_LEGS, 3, 3, weights=dict.fromkeys(TREE_LEGS, 1.0), yscale=0.7)
    lines = _leg_lines(rows, TREE_DRAINS, "ni", 1.5, 6.0,
                       coda={2: [_isl("NBPC", 1.2, "vss", "vbpc"), _isl("NBPC", 1.2, "vss", "vbpc")]})
    lines.append(dict(gate="vbn", l=6.0, islands=[_isl("BN", 6.0, "vss", "vbn")]))
    lg = {d: chr(65 + i) for i, d in enumerate(TREE_LEGS)}
    return _line_spec("nmirror_tree_pad", lines, 1.5, 6.0, opts=dict(REWORK_OPTS),
                      meta=dict(pattern=["".join(lg.get(d, d) for d in q) for q in rows] + ["BN"],
                                legend=lg), **{**CKW, **k})


def nmirror_tree_slot_line(**k):
    """Output pad tree, slot form: the 1-D pattern of legs as before (cc_rows); NI, NBP, NABP on gate line `ni`
    (NBPC 2 x 1.2 um as the coda at its east end), BN (2 legs, gate `vbn`) on its own line above; drain sides facing
    (one set of buses)."""
    legs = dict(TREE_LEGS, BN=2)
    seq = cc_rows(legs, 1)[0]
    ni = [d for d in seq if d != "BN"]
    lines = _leg_lines([ni], TREE_DRAINS, "ni", 1.5, 6.0,
                       coda={0: [_isl("NBPC", 1.2, "vss", "vbpc"), _isl("NBPC", 1.2, "vss", "vbpc")]})
    lines += _leg_lines([["BN", "BN"]], TREE_DRAINS, "vbn", 1.5, 6.0)
    lg = {d: chr(65 + i) for i, d in enumerate(legs)}
    return _line_spec("nmirror_tree_slot", lines, 1.5, 6.0, opts=dict(REWORK_OPTS),
                      meta=dict(pattern=["".join(lg[d] for d in ni), "DD"], legend=lg), **{**CKW, **k})


def nmirror_tree_s2d_pad_line(**k):
    """Input pad tree on gate `ni`: NI (diode) and NBP (`vbp`), 2 legs of 2 x 1.5 / 6 um each, on ONE gate line
    (dummy NI NBP NBP NI dummy, common centroid along the line), NBPC (`vbpc`, 2 x 1.2 um) as the coda. No west ring
    side (abuts the sink cell's east ring, l2-input-pad, task R)."""
    lines = _leg_lines([["NI", "NBP", "NBP", "NI"]], dict(NI="ni", NBP="vbp"), "ni", 1.5, 6.0,
                       coda={0: [_isl("NBPC", 1.2, "vss", "vbpc"), _isl("NBPC", 1.2, "vss", "vbpc")]})
    k.setdefault("ring", dict(N=True, S=True, E=True, W=False))
    return _line_spec("nmirror_tree_s2d_pad", lines, 1.5, 6.0, opts=dict(REWORK_OPTS),
                      meta=dict(pattern=["*IIPPPPII* CC"]), **{**CKW, **k})


def nsink_d2s_pad_line(**k):
    """Fold sinks SX (`x`), SY (`y`) of the output pad, gate `vbn`, legs of 2 x 4.5 / 6 um, 4 legs each, in the same
    3 x 3 leg pattern as before (one dummy leg in the centre), each pattern row one gate line."""
    legs = dict(SX=4, SY=4)
    rows = cc_grid(legs, 3, 3, weights=dict.fromkeys(legs, 1.0), yscale=0.7)
    lines = _leg_lines(rows, dict(SX="x", SY="y"), "vbn", 4.5, 6.0)
    return _line_spec("nsink_d2s_pad", lines, 4.5, 6.0, opts=dict(REWORK_OPTS),
                      meta=dict(pattern=["".join(dict(SX="X", SY="Y").get(d, d) for d in q) for q in rows]),
                      **{**CKW, **k})


def nsink_s2d_line(rows=3, cols=6, name="nsink_s2d_pad", **k):
    """Input pad sink group S (17 fingers 6 / 6 um on gate `vbn`: SX 5, SY 5, SXC 3, SYC 3, BN 1) in the same
    cc_grid pattern as before, each pattern row one gate line of islands 6 um wide (pattern dummies keep 6 um,
    end dummies 1 um, all strapped D = S = `vss`)."""
    grid = cc_grid(dict(X=5, Y=5, P=3, Q=3, B=1), rows, cols, weights=dict(X=10, Y=10, P=2, Q=2, B=1),
                   pairs=[("X", "Y", 40.0), ("P", "Q", 4.0)])
    drains = dict(X="x", Y="y", P="xc", Q="yc", B="vbn")
    names = dict(X="SX", Y="SY", P="SXC", Q="SYC", B="BN")
    lines = []
    for q in grid:
        isl = [_dum(END_DUM)] + [_dum(6.0) if d == "*" else _isl(names[d], 6.0, "vss", drains[d]) for d in q] \
            + [_dum(END_DUM)]
        lines.append(dict(gate="vbn", l=6.0, islands=isl))
    return _line_spec(name, lines, 6.0, 6.0, opts=dict(REWORK_OPTS),
                      meta=dict(pattern=["".join(q) for q in grid], legend=names), **{**CKW, **k})


def nsink_s2d_pad_line(**k):
    """Three lines leave one `vss` channel: its tap strip has two contact rows (LU.7 guideline 3 %: 2.9 % with one)."""
    spec = nsink_s2d_line(3, 6, "nsink_s2d_pad", **k)
    spec.line_opts["tap_rows"] = 2
    return spec


def nsink_s2d_narrow_line(**k):
    return nsink_s2d_line(6, 3, "nsink_s2d_narrow", **k)


def nsink_s2d_el_line(**k):
    return nsink_s2d_line(9, 2, "nsink_s2d_el", **k)


def nsw_rb_slot_line(**k):
    """Switches of the replica bias, 1 / 1 um each: gate line `en_b` with TDN (s `vss`, d `ni`), SPD (s `vss`,
    d `vcm`), SPD (s `vss`, d `vref`); gate line `en` with TGN (s `ni`, d `iref`) above it, its source `ni` facing
    the `ni` drain of TDN (one shared bus)."""
    l0 = [_isl("TDN", 1.0, "vss", "ni"), _isl("SPD_vcm", 1.0, "vss", "vcm"), _isl("SPD_vref", 1.0, "vss", "vref")]
    l1 = [_isl("TGN", 1.0, "ni", "iref")]
    return _line_spec("nsw_rb_slot", [dict(gate="en_b", l=1.0, islands=l0), dict(gate="en", l=1.0, islands=l1)],
                      1.0, 1.0, opts=dict(COMPACT, orient=[1, 1], tb=0.22), meta=dict(pattern=["TDN SPD SPD", "TGN"]),
                      **{**CKW, **k})


def nsw_s2d_pad_line(**k):
    """Input pad enable switches of one size (1 / 1 um) on ONE gate line `en_3v3_b`: TDN (s `vss`, d `ni`), TPN
    (s `voutp`, d `vcm`), TNN (s `voutn`, d `vcm`); one Metal2 bus per net. TGN (2 / 1 um, gate `en_3v3`) and BNC
    (`vbnc` diode, 1 / 15 um) are out of this cell (owner, 9 Dec: "break up array of differently sized
    transistors"): the l2 stage places them as single transistors. No guard ring (abuts its neighbours)."""
    isl = [_isl("TDN", 1.0, "vss", "ni"), _isl("TPN", 1.0, "voutp", "vcm"), _isl("TNN", 1.0, "voutn", "vcm")]
    k.setdefault("ring", dict(N=False, S=False, E=False, W=False))
    return _line_spec("nsw_s2d_pad", [dict(gate="en_3v3_b", l=1.0, islands=isl)], 1.0, 1.0,
                      opts=dict(COMPACT, min_ext=0.30), meta=dict(pattern=["TDN TPN TNN"]), **{**CKW, **k})


def nen_s2d_pad_line(**k):
    """Input pad enable keeper: KP1 (`en_3v3` - `kpm`) and KP2 (`kpm` - `vss`), 1 / 25 um each, on ONE gate line
    `en_b`; KP2 turned the other way (owner, 9 Dec: "reverse direction of one long transistor"), so that both `kpm`
    terminals are side by side and joined by a Metal1 bridge (no bus). IN (2 / 1 um) is out of this cell: the l2
    stage places it. No guard ring; cell turned 90 degrees (gate line vertical)."""
    isl = [_isl("KP1", 1.0, "kpm", "en_3v3"), _isl("KP2", 1.0, "kpm", "vss")]
    k.setdefault("ring", dict(N=False, S=False, E=False, W=False))
    return _line_spec("nen_s2d_pad", [dict(gate="en_b", l=25.0, islands=isl, local=["kpm"])], 1.0, 25.0,
                      opts=dict(COMPACT, min_ext=0.30, rotate=90), meta=dict(pattern=["KP1 KP2 (kpm bridged)"]),
                      **{**CKW, **k})


def nmisc_d2s_pad_line(**k):
    """Output pad power-down pair PDE1 (`en_3v3` - `pde`, diode-connected) and PDE2 (`pde` - `vss`), 0.5 / 50 um,
    on ONE gate line `en_3v3`; PDE2 turned the other way, both `pde` terminals joined by a Metal1 bridge. The short
    transistors (DC1, DC2, DC3, IEN, TGN, TDN, SABN) and the `vbnc` diode BNC are out of this cell (owner, 9 Dec):
    the l2 stage places them as single transistors. Cell turned 90 degrees (gate line vertical)."""
    isl = [_isl("PDE1", 0.5, "pde", "en_3v3"), _isl("PDE2", 0.5, "pde", "vss")]
    return _line_spec("nmisc_d2s_pad", [dict(gate="en_3v3", l=50.0, islands=isl, local=["pde"])], 0.5, 50.0,
                      opts=dict(COMPACT, rotate=90), meta=dict(pattern=["PDE1 PDE2 (pde bridged)"]),
                      **{**CKW, **k})


REWORK = {
    "nmirror_tree_pad": nmirror_tree_pad_line,
    "nmirror_tree_slot": nmirror_tree_slot_line,
    "nmirror_tree_s2d_pad": nmirror_tree_s2d_pad_line,
    "nsink_d2s_pad": nsink_d2s_pad_line,
    "nsink_s2d_pad": nsink_s2d_pad_line,
    "nsink_s2d_narrow": nsink_s2d_narrow_line,
    "nsink_s2d_el": nsink_s2d_el_line,
    "nsw_rb_slot": nsw_rb_slot_line,
    "nsw_s2d_pad": nsw_s2d_pad_line,
    "nen_s2d_pad": nen_s2d_pad_line,
    "nmisc_d2s_pad": nmisc_d2s_pad_line,
}
PRIMITIVES.update(REWORK)


# ---- second review of 9 Dec (owner, "reviewing in detail ..."): ----------------------------------------------------
# - one end dummy per side, "the one with matching width": as wide as its neighbour for narrow units (<= 1.5 um),
#   1 um for wide units (narrow end dummies, owner decision of 8 Dec);
# - NBPC (`vbpc`) at the ends of the matched array, inside the dummies; no dummies in the middle of an array;
# - BN (`vbn` diode, 6 / 6 um, one finger as in the schematic) out of the tree cells (l2 places it);
# - the sinks' diode BN and their one full-size dummy together in the middle of the array;
# - different widths are not lined up in one array (oa_nsmall_slot: MC10 + MS2 only; bg_nsmall_slot retired);
# - builder (line_array.py): via strips over the full contact line, one contact line per run of same-net islands,
#   2 or 3 vias on gate connections, buses only as long as their landings.


def _dw(w):
    return w if w <= 1.5 else END_DUM


def _ends(isl):
    return [_dum(_dw(isl[0]["w"]))] + isl + [_dum(_dw(isl[-1]["w"]))]


def _legs(seq, drains, w, fingers=2):
    out = []
    for d in seq:
        for _ in range(fingers):
            out.append(_dum(w) if d == "*" else _isl(d, w, "vss", drains[d]))
    return out


def _nbpc():
    return _isl("NBPC", 1.2, "vss", "vbpc")


def nmirror_tree_pad_r2(**k):
    """Output pad tree on gate `ni` (sheet `bias_tree_pd`, claude/g2-output-pad: NI 6/6, NBP 6/6, NABP 12/6 nf 2, NBPC
    2.4/6), legs of 2 x 1.5 / 6 um (NI 2, NBP 2, NABP 4) on a 2 x 4 leg pattern NI NABP NBP NABP / NABP NBP NABP NI
    (every device centred, the two lines point images of each other), NBPC (2 x 1.2 um) at the array ends inside the
    dummies (west end of line 0, east end of line 1). One dummy per line end, as wide as its neighbour. BN (`vbn`
    diode, 6 / 6 um) is no longer in this cell: the l2 stage places it as a single transistor."""
    rows = [["NI", "NABP", "NBP", "NABP"], ["NABP", "NBP", "NABP", "NI"]]
    l0 = _ends([_nbpc()] + _legs(rows[0], TREE_DRAINS, 1.5))
    l1 = _ends(_legs(rows[1], TREE_DRAINS, 1.5) + [_nbpc()])
    return _line_spec("nmirror_tree_pad", [dict(gate="ni", l=6.0, islands=l0), dict(gate="ni", l=6.0, islands=l1)],
                      1.5, 6.0, opts=dict(REWORK_OPTS),
                      meta=dict(pattern=["* C AACCBBCC *", "* CCBBCCAA C *"],
                                legend=dict(A="NI", B="NBP", C="NABP / NBPC (end)")), **{**CKW, **k})


def nmirror_tree_slot_r2(**k):
    """Output pad tree, slot form: NI, NBP, NABP in the 1-D leg pattern (cc_rows) on ONE gate line `ni`, NBPC at both
    ends inside the dummies. BN (the former upper line, gate `vbn`) is out: one 6 / 6 um transistor as in the
    schematic, placed by the l2 stage."""
    seq = cc_rows(TREE_LEGS, 1)[0]
    isl = _ends([_nbpc()] + _legs(seq, TREE_DRAINS, 1.5) + [_nbpc()])
    lg = dict(NI="I", NBP="P", NABP="A")
    return _line_spec("nmirror_tree_slot", [dict(gate="ni", l=6.0, islands=isl)], 1.5, 6.0, opts=dict(REWORK_OPTS),
                      meta=dict(pattern=["* C " + "".join(lg[d] * 2 for d in seq) + " C *"], legend=lg),
                      **{**CKW, **k})


def nmirror_tree_s2d_pad_r2(**k):
    """Input pad tree on gate `ni`: NI and NBP, 2 legs of 2 x 1.5 / 6 um each, NI NBP NBP NI on ONE line, NBPC
    (2 x 1.2 um) at the ends of the matched array inside the dummies (owner, 9 Dec). West ring side open."""
    isl = _ends([_nbpc()] + _legs(["NI", "NBP", "NBP", "NI"], dict(NI="ni", NBP="vbp"), 1.5) + [_nbpc()])
    k.setdefault("ring", dict(N=True, S=True, E=True, W=False))
    return _line_spec("nmirror_tree_s2d_pad", [dict(gate="ni", l=6.0, islands=isl)], 1.5, 6.0,
                      opts=dict(REWORK_OPTS), meta=dict(pattern=["* C IIPPPPII C *"]), **{**CKW, **k})


def nmirror_tree_rb_r2(**k):
    """Bias tree of `bias_tree_rb` without SF: NI (5 x 1.2 um), NBP (2 x 1.2 um) on ONE line `ni`, L 6 um, as
    I I P I P I I, one dummy per side, the one with the matching width: MDTN7 (2.4 / 6 um, D = S = `vss`) as one
    1.2 um island at each end. MDTN6 (2 / 6 um, on the sheet) is no longer drawn (owner, 9 Dec)."""
    I, P = _isl("NI", 1.2, "vss", "ni"), _isl("NBP", 1.2, "vss", "vbp")
    D7 = _isl("MDTN7", 1.2, "vss", "vss")
    isl = [dict(D7)] + [dict(I) if c == "I" else dict(P) for c in "IIPIPII"] + [dict(D7)]
    return _line_spec("nmirror_tree_rb", [dict(gate="ni", l=6.0, islands=isl)], 1.2, 6.0,
                      opts=dict(COMPACT, dummy_strap=True), meta=dict(pattern=["7 IIPIPII 7"]), **{**CKW, **k})


def nmirror_rb_slot_r2(**k):
    """Replica tree on gate `ni`, L 6 um: NI (5 x 1.2 um), NBP (2 x 1.2 um), SF (`vref`, 2 x 1.0 um) on ONE line,
    SF at the two ends of the array just inside the dummies, the dummies as narrow as SF (1.0 um) (owner, 9 Dec)."""
    I, P = _isl("NI", 1.2, "vss", "ni"), _isl("NBP", 1.2, "vss", "vbp")
    F = _isl("SF", 1.0, "vss", "vref")
    isl = [_dum(1.0), dict(F)] + [dict(I) if c == "I" else dict(P) for c in "IIPIPII"] + [dict(F), _dum(1.0)]
    return _line_spec("nmirror_rb_slot", [dict(gate="ni", l=6.0, islands=isl)], 1.2, 6.0,
                      opts=dict(COMPACT, dummy_strap=True), meta=dict(pattern=["* F IIPIPII F *"]), **{**CKW, **k})


def nsink_d2s_pad_r2(**k):
    """Fold sinks SX (`x`), SY (`y`) of the output pad, gate `vbn`, legs of 2 x 4.5 / 6 um, 4 legs each, on two gate
    lines SX SY SY SX / SY SX SX SY (common centroid, point symmetric): no dummies in the middle of the array (owner,
    9 Dec: "what's the point of the dummies in the middle of the array?"), one 1 um dummy per line end."""
    rows = [["SX", "SY", "SY", "SX"], ["SY", "SX", "SX", "SY"]]
    lines = [dict(gate="vbn", l=6.0, islands=_ends(_legs(q, dict(SX="x", SY="y"), 4.5))) for q in rows]
    k.setdefault("ring_w", 0.84)   # two contact rows: both lines send their sources into the ring; LU.7 2.7 % with one
    return _line_spec("nsink_d2s_pad", lines, 4.5, 6.0, opts=dict(REWORK_OPTS),
                      meta=dict(pattern=["*XXYYYYXX*", "*YYXXXXYY*"]), **{**CKW, **k})


def nsink_s2d_line_r2(rows=3, cols=6, name="nsink_s2d_pad", **k):
    """Input pad sink group S (17 fingers 6 / 6 um on gate `vbn`: SX 5, SY 5, SXC 3, SYC 3, BN 1) on a rows x cols
    grid, each grid row one gate line. The diode BN and the one full-size dummy that completes the grid sit together
    in the middle of the array (owner, 9 Dec); the rest is placed by cc_grid (SX / SY weighted most and their centroid
    difference again). One 1 um dummy per line end. Row count: the width of the input pad's strip (3 x 6: zone D0;
    6 x 3: 37 um strip; 9 x 2: side strip EL, at most 35 um)."""
    centre = {(3, 6): ((1, 2), (1, 3)), (6, 3): ((2, 1), (3, 1)), (9, 2): ((4, 0), (4, 1))}[(rows, cols)]
    grid = cc_grid(dict(X=5, Y=5, P=3, Q=3, B=1), rows, cols, weights=dict(X=10, Y=10, P=2, Q=2, B=1),
                   pairs=[("X", "Y", 40.0), ("P", "Q", 4.0)], yscale=1.5, fixed={centre[0]: "B", centre[1]: "*"})
    drains = dict(X="x", Y="y", P="xc", Q="yc", B="vbn")
    names = dict(X="SX", Y="SY", P="SXC", Q="SYC", B="BN")
    lines = []
    for q in grid:
        isl = [_dum(6.0) if d == "*" else _isl(names[d], 6.0, "vss", drains[d]) for d in q]
        lines.append(dict(gate="vbn", l=6.0, islands=_ends(isl)))
    return _line_spec(name, lines, 6.0, 6.0, opts=dict(REWORK_OPTS),
                      meta=dict(pattern=["".join(q) for q in grid], legend=names), **{**CKW, **k})


def nsink_s2d_pad_r2(**k):
    spec = nsink_s2d_line_r2(3, 6, "nsink_s2d_pad", **k)
    spec.line_opts["tap_rows"] = 2
    return spec


def nsink_s2d_narrow_r2(**k):
    return nsink_s2d_line_r2(6, 3, "nsink_s2d_narrow", **k)


def nsink_s2d_el_r2(**k):
    return nsink_s2d_line_r2(9, 2, "nsink_s2d_el", **k)


def oa_nsmall_slot_r2(**k):
    """The two 10 / 1 um NMOS of the Oguey-Aebischer core on gate `vbr`, ONE gate line: MC10 (s `d10`, d `vpc`) and
    MS2 (s `vss`, d `ks`). SKS (1 / 1 um, gate `en_b`) and MS3 (0.5 / 2 um, gate `ks`) are out (owner, 9 Dec:
    "lining up transistors of different width in an array makes no sense"): the l2 stage places them."""
    isl = [_isl("MC10", 10.0, "d10", "vpc"), _isl("MS2", 10.0, "vss", "ks")]
    return _line_spec("oa_nsmall_slot", [dict(gate="vbr", l=1.0, islands=isl)], 10.0, 1.0,
                      opts=dict(COMPACT, tb=0.22), meta=dict(pattern=["MC10 MS2"]), **{**CKW, **k})


REWORK2 = {
    "nmirror_tree_pad": nmirror_tree_pad_r2,
    "nmirror_tree_slot": nmirror_tree_slot_r2,
    "nmirror_tree_s2d_pad": nmirror_tree_s2d_pad_r2,
    "nmirror_tree_rb": nmirror_tree_rb_r2,
    "nmirror_rb_slot": nmirror_rb_slot_r2,
    "nsink_d2s_pad": nsink_d2s_pad_r2,
    "nsink_s2d_pad": nsink_s2d_pad_r2,
    "nsink_s2d_narrow": nsink_s2d_narrow_r2,
    "nsink_s2d_el": nsink_s2d_el_r2,
    "oa_nsmall_slot": oa_nsmall_slot_r2,
}
PRIMITIVES.update(REWORK2)
# bg_nsmall_slot: MS2 (10 / 1), SKS (1 / 1), MS3 (0.5 / 2) are three single transistors of different size: retired,
# the l2 stage places them (owner, 9 Dec). nsw_rb_slot stays as a staging cell: l2 breaks it up (owner, 9 Dec).
PRIMITIVES.pop("bg_nsmall_slot", None)
# nsink_s2d_el, nsink_s2d_narrow: retired (owner, 9 Dec). Their row counts came from the 35 / 37 um strips of the old
# wide input pad build, which is gone; the current input design uses only nsink_s2d_pad (l2-input-pad).
PRIMITIVES.pop("nsink_s2d_el", None)
PRIMITIVES.pop("nsink_s2d_narrow", None)
# oa_nsmall_slot, nsw_rb_slot: retired (owner, 9 Dec). l2-slot places MC10, MS2, SKS, MS3, TGN, TDN and SPD as its own
# single transistors, so neither cell has a user.
PRIMITIVES.pop("oa_nsmall_slot", None)
PRIMITIVES.pop("nsw_rb_slot", None)


# ---- receiver NMOS of bias_dist_pd (owner, 13 Dec: "The s16_bias_rx must get absorbed into matched transistor arrays
# on l1 level"; spec from l2-slot). Sheet: claude/g2-slot 1c3f2489, macros/bias_dist_pd/netlist/source/bias_dist_pd.spice,
# three receivers x = h0, h1, e: MN1_x (iin_x diode, 6/6), MN2_x (n2_x, gate iin_x, 6/6), MSN_x (vpc_x / en_x / n2_x,
# 1/1). ONE receiver per cell (R14: the three receivers do not match each other), placed three times by l2-slot;
# generic net names iin, n2, vpc, en, vss.
def _rx_line():
    M1, M2 = _isl("MN1", 3.0, "vss", "iin"), _isl("MN2", 3.0, "vss", "n2")
    return dict(gate="iin", l=6.0, islands=[_dum(1.0), dict(M1), dict(M2), dict(M2), dict(M1), _dum(1.0)])


def bd_rx_nmos(**k):
    """Receiver mirror MN1 (diode on `iin`) / MN2 (drain `n2`), 6 / 6 um each as two islands of 3 um (layout split:
    nf 2 each), ONE gate line `iin`, L 6 um, common centroid: dummy MN1 MN2 MN2 MN1 dummy; end dummies 1 / 6 um,
    D = S = `vss`, G = `iin`, strapped. MSN (the enable switch, 1 / 1 um, gate `en`) is not in this cell (another size
    and gate; l2-slot places it); `n2` is a pin."""
    return _line_spec("bd_rx_nmos", [_rx_line()], 3.0, 6.0, opts=dict(COMPACT, tb=0.22),
                      meta=dict(pattern=["* MN1 MN2 MN2 MN1 *"]), **{**CKW, **k})


def bd_rx_nmos_sw(**k):
    """As `bd_rx_nmos`, with MSN (s `n2`, d `vpc`, g `en`, 1 / 1 um) on its own gate line `en` above the mirror, at
    the east end; `n2` is internal (no pin), `en` and `vpc` come out at the east end. Costs 3.44 um of cell height
    (19.68 x 14.04 instead of 19.68 x 10.60), most of it an empty band west of MSN."""
    l1 = dict(gate="en", l=1.0, islands=[_isl("MSN", 1.0, "n2", "vpc")], align="east")
    return _line_spec("bd_rx_nmos_sw", [_rx_line(), l1], 3.0, 6.0,
                      opts=dict(COMPACT, orient=[1, 1], tb=0.22, internal=["n2"]),
                      meta=dict(pattern=["* MN1 MN2 MN2 MN1 *", "MSN (east)"]), **{**CKW, **k})


PRIMITIVES.update({"bd_rx_nmos": bd_rx_nmos})
# bd_rx_nmos_sw retired at once (owner, 13 Dec: "the switch transistor in bd_rx_nmos_sw has ABSOLUTELY NO BUSINESS TO BE
# IN THE GUARD RING"); the function stays for reference.


# ---- the matched NMOS array of bias_dist_pd (owner, 13 Dec: "bd_rx_nmos MUST NOT BE A SEPARATE MACRO", "absorb into an
# existing matched nmos array of bias_dist_pd"; bias_dist_pd has no other matched NMOS, so the array holds the three
# receiver mirrors; the owner OK'd this combined array, relayed by the coordinator). Switches stay out of it.
def bd_nmos(**k):
    """The receiver mirrors of `bias_dist_pd` (claude/g2-slot 1c3f2489): MN1_x (diode on `iin_x`) and MN2_x (drain
    `n2_x`), 6 / 6 um each, x = h0, h1, e, in ONE cell and one guard ring: three gate lines `iin_h0`, `iin_h1`,
    `iin_e`, L 6 um, each dummy MN1 MN2 MN2 MN1 dummy (3 um islands, nf 2 each, common centroid per receiver), end
    dummies 1 / 6 um (D = S = `vss`, G = the line's `iin_x`). Lines h0 / h1 face each other with their drains (one
    channel), h1 / e with their sources (a P+ tap strip). MSN_x (switches) are not in the cell (owner: no switch
    inside the ring). Pins: `iin_x` at both ends of its bus, `n2_x` over its MN2 pair, `vss` on the ring."""
    lines = []
    for x in ("h0", "h1", "e"):
        M1, M2 = _isl("MN1_" + x, 3.0, "vss", "iin_" + x), _isl("MN2_" + x, 3.0, "vss", "n2_" + x)
        lines.append(dict(gate="iin_" + x, l=6.0,
                          islands=[_dum(1.0), dict(M1), dict(M2), dict(M2), dict(M1), _dum(1.0)]))
    return _line_spec("bd_nmos", lines, 3.0, 6.0, opts=dict(REWORK_OPTS),
                      meta=dict(pattern=["* MN1_h0 MN2_h0 MN2_h0 MN1_h0 *", "* MN1_h1 MN2_h1 MN2_h1 MN1_h1 *",
                                         "* MN1_e MN2_e MN2_e MN1_e *"]), **{**CKW, **k})


PRIMITIVES["bd_nmos"] = bd_nmos
# bd_rx_nmos (one receiver per cell, placed three times) retired: owner, "bd_rx_nmos MUST NOT BE A SEPARATE MACRO".
PRIMITIVES.pop("bd_rx_nmos", None)
