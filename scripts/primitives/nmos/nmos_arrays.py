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


def cc_grid(counts, nrows, ncols, weights=None, iters=60000, seed=1, yscale=2.0, pairs=()):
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
    fill = [d for d, n in counts.items() for _ in range(n)]
    assert len(fill) <= len(cells), "grid too small"
    fill += ["*"] * (len(cells) - len(fill))
    rnd.shuffle(fill)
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
        dummies_inside = sum(1 for r in range(nrows) for c in range(1, ncols - 1) if f[r * ncols + c] == "*")
        return cc * 100 + br * 0.01 + dummies_inside * 0.05

    cur = cost(fill); best = (cur, list(fill))
    T = 1.0
    for k in range(iters):
        i, j = rnd.randrange(len(fill)), rnd.randrange(len(fill))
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
    args = dict(legs=dict(SX=4, SY=4), drains=dict(SX="x", SY="y"), gate="vbn", w=4.5, l=6.0, grid=(3, 3))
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
                extra_row=True, grid=(4, 1))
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
    from line_array import LineSpec
    spec = LineSpec(name=name, rows=[], w=w, l=l, polarity="n", ring_net="vss", **k)
    spec.lines = lines
    spec.line_opts = opts or {}
    spec.meta = dict(kind="gate lines", **(meta or {}))
    return spec


def _isl(dev, w, s, d):
    return dict(dev=dev, w=w, s=s, d=d)


def _dum(w):
    return dict(dev="dummy", w=w, s="vss", d="vss")


def bg_npair_slot_line(**k):
    """Bandgap NMOS pair NA (s `ea`, d = g = `g`) and NB (s `eb`, d `vpc`, g `g`), W 10 / L 10 um each as two
    islands of 5 um: ONE gate line, L 10 um, through dummy NA NB NB NA dummy (common centroid along the line),
    sources below, drains above."""
    isl = [_dum(5.0), _isl("NA", 5.0, "ea", "g"), _isl("NB", 5.0, "eb", "vpc"), _isl("NB", 5.0, "eb", "vpc"),
           _isl("NA", 5.0, "ea", "g"), _dum(5.0)]
    return _line_spec("bg_npair_slot", [dict(gate="g", l=10.0, islands=isl)], 5.0, 10.0,
                      meta=dict(pattern=["*  NA NB NB NA  *"]), **k)


def oa_npair_slot_line(**k):
    """Oguey-Aebischer pair M10 (A: s `vres`, d `d10`) and M11 (B: s `vss`, d = g = `vnc`), 18 : 9 islands of
    5 / 2 um: three gate lines of A B A A B A A B A (the IHP rows), each with a dummy island at both ends;
    lines alternate up / down (common centroid in x and y)."""
    A, B = _isl("M10", 5.0, "vres", "d10"), _isl("M11", 5.0, "vss", "vnc")
    row = [_dum(5.0)] + [dict(A) if c == "A" else dict(B) for c in "ABAABAABA"] + [_dum(5.0)]
    lines = [dict(gate="vnc", l=2.0, islands=[dict(x) for x in row]) for _ in range(3)]
    return _line_spec("oa_npair_slot", lines, 5.0, 2.0, meta=dict(pattern=["*ABAABAABA*"] * 3), **k)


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
    isl = [_dum(1.5)] + [dict(D) if c == "D" else dict(M) for c in "DDMMMMDD"] + [_dum(1.5)]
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


def nfold_rb_slot_line(**k):
    """Rearranged (owner: "where is this in the schematics? Needs to be completely rearranged"). Two devices, two
    sheets: F of `vref_s2d_rb` (d `vdd`, g `vbnc`, s `vref`, 40 / 2 um nf 4) as one gate line of four 10 um
    islands, and BNC of `bias_tree_rb` (the `vbnc` diode, 1 / 15 um) as a gate line of its own (other L). The
    dummies DFLD (on no sheet) are gone."""
    F = _isl("F", 10.0, "vref", "vdd")
    lines = [dict(gate="vbnc", l=2.0, islands=[dict(F) for _ in range(4)]),
             dict(gate="vbnc", l=15.0, islands=[_isl("BNC", 1.0, "vss", "vbnc")])]
    return _line_spec("nfold_rb_slot", lines, 10.0, 2.0, meta=dict(pattern=["FFFF", "BNC"]), **k)


def ncasc_d2s_pad_line(**k):
    """Fold cascodes of the output pad: CX (s `x`, d `l1`) and CY (s `y`, d `b`), gate `vbnc`, 30 / 3 um each as four
    islands of 7.5 um: two gate lines of dummy CX CY CY CX dummy (up and down: common centroid in x and y)."""
    X, Yd = _isl("CX", 7.5, "x", "l1"), _isl("CY", 7.5, "y", "b")
    row = [_dum(7.5), dict(X), dict(Yd), dict(Yd), dict(X), _dum(7.5)]
    lines = [dict(gate="vbnc", l=3.0, islands=[dict(x) for x in row]) for _ in range(2)]
    return _line_spec("ncasc_d2s_pad", lines, 7.5, 3.0, meta=dict(pattern=["*XYYX*"] * 2), **k)


def ncasc_s2d_pad_line(**k):
    """Fold cascodes of the input pad, 10 / 2 um each, gate `vbnc`: line 0 dummy CX CY dummy (CX: s `x`, d `voutp`;
    CY: s `y`, d `voutn`; the signal pair side by side), line 1 dummy CXC CYC dummy (CXC: s `xc`, d `vcmfb`;
    CYC: s `yc`, d `vdd`)."""
    l0 = [_dum(10.0), _isl("CX", 10.0, "x", "voutp"), _isl("CY", 10.0, "y", "voutn"), _dum(10.0)]
    l1 = [_dum(10.0), _isl("CXC", 10.0, "xc", "vcmfb"), _isl("CYC", 10.0, "yc", "vdd"), _dum(10.0)]
    return _line_spec("ncasc_s2d_pad", [dict(gate="vbnc", l=2.0, islands=l0), dict(gate="vbnc", l=2.0, islands=l1)],
                      10.0, 2.0, meta=dict(pattern=["*  CX CY  *", "*  CXC CYC  *"]), **k)


def nab_d2s_pad_line(**k):
    """Class-AB NMOS of the output pad, L 1 um: gate line `vcn2`: dummy NCL NCL NCA NCA NCA NCA NCL NCL dummy (NCL:
    s `ndl`, d `l2`; NCA: s `nda`, d `a`; 4 islands of 2 um each, group G10); gate line `vabn`: dummy FNL FNL FNL
    ABN RN2 dummy (FNL: s `l1`, d `ndl`, 3 x 4 um; ABN: s `b`, d `nda`, 4 um; RN2: s `dabn`, d = g = `vabn`, 3.25 um;
    group G9)."""
    Lc, Ac = _isl("NCL", 2.0, "ndl", "l2"), _isl("NCA", 2.0, "nda", "a")
    l0 = [_dum(2.0)] + [dict(Lc) if c == "L" else dict(Ac) for c in "LLAAAALL"] + [_dum(2.0)]
    l1 = [_dum(4.0), _isl("FNL", 4.0, "l1", "ndl"), _isl("FNL", 4.0, "l1", "ndl"), _isl("FNL", 4.0, "l1", "ndl"),
          _isl("ABN", 4.0, "b", "nda"), _isl("RN2", 3.25, "dabn", "vabn"), _dum(3.25)]
    return _line_spec("nab_d2s_pad", [dict(gate="vcn2", l=1.0, islands=l0), dict(gate="vabn", l=1.0, islands=l1)],
                      2.0, 1.0, meta=dict(pattern=["*LLAAAALL*", "*FFF ABN RN2*"]), **k)


RELAYOUT = {
    "bg_npair_slot": bg_npair_slot_line,
    "oa_npair_slot": oa_npair_slot_line,
    "oa_triode_slot": oa_triode_slot_line,
    "nmirror_bd_slot": nmirror_bd_slot_line,
    "nmirror_rb_slot": nmirror_rb_slot_line,
    "nfold_rb_slot": nfold_rb_slot_line,
    "ncasc_d2s_pad": ncasc_d2s_pad_line,
    "ncasc_s2d_pad": ncasc_s2d_pad_line,
    "nab_d2s_pad": nab_d2s_pad_line,
}
PRIMITIVES.update(RELAYOUT)
PRIMITIVES.pop("bg_npair_slot_r90", None)


# ---- compact alternatives (coordinator, 2026-12-03: cells 6-9 and oa_npair_slot grew; owner: "ncasc_s2d_pad
# ncasc_d2s_pad: unnecessary duplication of center routes"). Same devices; the pushed cells stay as they are.
# - share: facing lines use ONE set of buses between them (no duplicated centre routes);
# - Metal2 buses 0.38 um wide at 0.28 um space (Via1 land 0.38), COMP to first bus 0.15 um, islands 0.36 apart,
#   outermost bus to ring 0.30 um, line end to west ring 0.40 um;
# - end dummies back to their old D / S nets and old total W where the line allows (the gate is the line's).
COMPACT = dict(share=True, tb=0.15, gap=0.36, ring_gap=0.30)
CKW = dict(bus_w=0.38, bus_sp=0.28, side_gap=0.40)


def _dumn(w, net):
    return dict(dev="dummy", w=w, s=net, d=net)


def ncasc_d2s_pad_c(**k):
    """Compact `ncasc_d2s_pad`: two gate lines `vbnc`, L 3, each dummy CX CY CY CX dummy (CX: s `x`, d `l1`; CY:
    s `y`, d `b`; 7.5 um islands), drain sides facing: ONE set of centre buses `vss`, `l1`, `b`, `vbnc` for both
    lines. End dummies D = S = `vss`, 3.75 um each (15 um in total, as before the re-layout)."""
    X, Yd = _isl("CX", 7.5, "x", "l1"), _isl("CY", 7.5, "y", "b")
    row = [_dum(3.75), dict(X), dict(Yd), dict(Yd), dict(X), _dum(3.75)]
    lines = [dict(gate="vbnc", l=3.0, islands=[dict(x) for x in row]) for _ in range(2)]
    return _line_spec("ncasc_d2s_pad_c", lines, 7.5, 3.0, opts=dict(COMPACT),
                      meta=dict(pattern=["*XYYX*"] * 2), **{**CKW, **k})


def ncasc_s2d_pad_c(**k):
    """Compact `ncasc_s2d_pad`: gate lines `vbnc`, L 2: dummy CX CY dummy / dummy CXC CYC dummy (10 um islands),
    drain sides facing: ONE set of centre buses (`voutp`, `voutn`, `vss`, `vbnc`, `vdd`, `vcmfb`). End dummies
    D = S = `vss`, 5 um each (20 um in total, as before the re-layout)."""
    l0 = [_dum(5.0), _isl("CX", 10.0, "x", "voutp"), _isl("CY", 10.0, "y", "voutn"), _dum(5.0)]
    l1 = [_dum(5.0), _isl("CXC", 10.0, "xc", "vcmfb"), _isl("CYC", 10.0, "yc", "vdd"), _dum(5.0)]
    return _line_spec("ncasc_s2d_pad_c", [dict(gate="vbnc", l=2.0, islands=l0), dict(gate="vbnc", l=2.0, islands=l1)],
                      10.0, 2.0, opts=dict(COMPACT), meta=dict(pattern=["*  CX CY  *", "*  CXC CYC  *"]),
                      **{**CKW, **k})


def nab_d2s_pad_c(**k):
    """Compact `nab_d2s_pad`: both lines turned down, so that the sources `ndl`, `nda` of line `vcn2` (NCL, NCA)
    and the drains `ndl`, `nda` of line `vabn` (FNL, ABN) share ONE set of centre buses; no straps. Islands and
    dummies as in `nab_d2s_pad` (dummy W 11.25 um in total, as before)."""
    spec = nab_d2s_pad_line(**{**CKW, **k})
    spec.name = "nab_d2s_pad_c"
    spec.line_opts = dict(COMPACT, orient=[-1, -1])
    return spec


def nfold_rb_slot_c(**k):
    """Compact `nfold_rb_slot`: F (s `vref`, d `vdd`, g `vbnc`, four 10 um islands, L 2) on one gate line with the
    end dummies DFLD back (D = S = `vdd`, G = `vbnc`, 10 um each: as before the re-layout); BNC (the `vbnc`
    diode, 1 / 15 um) LYING above the line's buses (gate length along the line, W across), its source straight
    into the ring, gate and drain on the `vbnc` bus."""
    F = _isl("F", 10.0, "vref", "vdd")
    D = dict(dev="DFLD", w=10.0, s="vdd", d="vdd")
    lines = [dict(gate="vbnc", l=2.0, islands=[dict(D)] + [dict(F) for _ in range(4)] + [dict(D)],
                  lying=[dict(dev="BNC", w=1.0, l=15.0, s="vss", d="vbnc", g="vbnc", side="d")])]
    return _line_spec("nfold_rb_slot_c", lines, 10.0, 2.0, opts=dict(COMPACT),
                      meta=dict(pattern=["DFLD F F F F DFLD", "BNC lying"]), **{**CKW, **k})


def nfold_rb_slot_c0(**k):
    """As `nfold_rb_slot_c`, without the dummies DFLD (as in the pushed `nfold_rb_slot`)."""
    F = _isl("F", 10.0, "vref", "vdd")
    lines = [dict(gate="vbnc", l=2.0, islands=[dict(F) for _ in range(4)],
                  lying=[dict(dev="BNC", w=1.0, l=15.0, s="vss", d="vbnc", g="vbnc", side="d")])]
    return _line_spec("nfold_rb_slot_c0", lines, 10.0, 2.0, opts=dict(COMPACT),
                      meta=dict(pattern=["F F F F", "BNC lying"]), **{**CKW, **k})


def oa_npair_slot_c(**k):
    """Compact `oa_npair_slot`: three gate lines `vnc`, L 2, of dummy A B A A B A A B A dummy (A = M10: s `vres`,
    d `d10`; B = M11: s `vss`, d = g = `vnc`; 5 um islands), up / down / up with shared buses between facing
    lines. End dummies D = S = `vres` (as before the re-layout), 1.665 um each (9.99 um in total; was 10)."""
    A, B = _isl("M10", 5.0, "vres", "d10"), _isl("M11", 5.0, "vss", "vnc")
    row = [_dumn(1.665, "vres")] + [dict(A) if c == "A" else dict(B) for c in "ABAABAABA"] + [_dumn(1.665, "vres")]
    lines = [dict(gate="vnc", l=2.0, islands=[dict(x) for x in row]) for _ in range(3)]
    return _line_spec("oa_npair_slot_c", lines, 5.0, 2.0, opts=dict(COMPACT),
                      meta=dict(pattern=["*ABAABAABA*"] * 3), **{**CKW, **k})


COMPACT_CELLS = {
    "oa_npair_slot_c": oa_npair_slot_c,
    "nfold_rb_slot_c": nfold_rb_slot_c,
    "nfold_rb_slot_c0": nfold_rb_slot_c0,
    "ncasc_d2s_pad_c": ncasc_d2s_pad_c,
    "ncasc_s2d_pad_c": ncasc_s2d_pad_c,
    "nab_d2s_pad_c": nab_d2s_pad_c,
}
PRIMITIVES.update(COMPACT_CELLS)
