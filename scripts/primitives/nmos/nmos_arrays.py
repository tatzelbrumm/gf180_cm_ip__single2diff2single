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
            terms += [drains[dev], source]; gates += [gate, gate]
    for _ in range(end_dummies):
        terms.append(source); gates.append(dummy_gate)
    return Segment(terms, gates)


def finger_row(seq, devs, dummy_gate, end_dummies=1):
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
    for i, name in enumerate(seq):
        d = devs[name]
        w, l = d.get("w"), d.get("l")
        if cur is not None and (cur[2], cur[3]) == (w, l) and cur[0][-1] in (d["s"], d["d"]):
            other = d["d"] if cur[0][-1] == d["s"] else d["s"]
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
        cur = ([a, b], [d["g"]], w, l)
    segs.append(cur)
    out = [Segment(t, g, w, l) for (t, g, w, l) in segs]
    for _ in range(end_dummies):
        f, z = out[0], out[-1]
        f.terms.insert(0, f.terms[0]); f.gates.insert(0, dummy_gate)
        z.terms.append(z.terms[-1]); z.gates.append(dummy_gate)
    return out


# ---- primitives ------------------------------------------------------------------------------------
def nmirror(name="nmirror", legs=None, drains=None, gate="ni", source="vss", w=1.5, l=6.0, rows=1,
            dummy_gate=None, end_dummies=1, ring=None, extra=None, **kw):
    """NMOS current-mirror array, common source, one gate net, ratios in legs (2 fingers of w x l).
    legs: {device: number of legs}; drains: {device: drain net}. A device whose drain net equals
    the gate net is the diode (strapped in the side gap). extra: {device: (drain, fingers, w)}:
    devices of another finger width, each as its own diffusion strip [S d S ...] at the east end of
    row 0 (not part of the common centroid; for a non-critical ratio such as a cascode bias)."""
    legs = legs or dict(NI=2, NBP=2, NABP=2, NBPC=1)
    drains = drains or dict(NI="ni", NBP="vbp", NABP="vabp", NBPC="vbpc")
    seqs = cc_rows(legs, rows)
    dg = dummy_gate or gate
    rws = []
    for r, q in enumerate(seqs):
        q = q if r % 2 == 0 else q[::-1]
        rws.append([legs_to_segment(q, drains, gate, source, dg, end_dummies)])
    for dev, (dn, nfing, wx) in (extra or {}).items():
        terms = [source]
        gates = []
        for k in range(nfing):
            terms.append(dn if k % 2 == 0 else source); gates.append(gate)
        rws[0].append(Segment(terms, gates, w=wx))
    spec = ArraySpec(name=name, rows=rws, w=w, l=l, polarity="n", ring_net=source,
                     ring=ring or dict(N=True, S=True, E=True, W=True), **kw)
    spec.meta = dict(kind="nmirror", legs=legs, drains=drains, gate=gate, source=source, rows=rows,
                     legend={d: chr(65 + i) for i, d in enumerate(legs)},
                     pattern=["".join("*" if d == "*" else chr(65 + list(legs).index(d)) for d in
                                      (q if r % 2 == 0 else q[::-1])) for r, q in enumerate(seqs)],
                     pattern_full=seqs, dummy_gate=dg, end_dummies=end_dummies,
                     extra={k: dict(drain=v[0], fingers=v[1], w=v[2]) for k, v in (extra or {}).items()})
    return spec


# GF180 sizes of the output pad's tree (claude/g2-output-pad, macros/gf180mcu_IOPadDiff2Single/netlist/source/
# bias_tree_pd.spice, 2026-12-01): NI 6/6, NBP 6/6, NABP 12/6 (nf 2), NBPC 2.4/6, all on gate ni.
TREE_LEGS = dict(NI=2, NBP=2, NABP=4)
TREE_DRAINS = dict(NI="ni", NBP="vbp", NABP="vabp")
TREE_EXTRA = dict(NBPC=("vbpc", 2, 1.2))


def nmirror_tree_slot(**k):
    """NMOS mirror of the bias tree (`bias_tree_pd` of the output pad, GF180 sizes of `g2-output-pad`):
    the diode NI that receives `iref` (drain = gate `ni`), the sinks NBP (`vbp`) and NABP (`vabp`) in
    legs of 2 x 1.5 um / 6 um (NI 6 um, NBP 6 um, NABP 12 um), common source `vss`; NBPC (`vbpc`,
    2 x 1.2 um = 2.4 um) as its own strip at the east end. Slot form: one row, 1-D common centroid."""
    args = dict(legs=TREE_LEGS, drains=TREE_DRAINS, extra=TREE_EXTRA)
    args.update(k)
    return nmirror(name="nmirror_tree_slot", rows=1, **args)


def nmirror_tree_pad(**k):
    """The same mirror, pad form: two rows, point-symmetric (2-D common centroid) for NI, NBP, NABP;
    NBPC as its own strip at the east end of row 0."""
    args = dict(legs=TREE_LEGS, drains=TREE_DRAINS, extra=TREE_EXTRA)
    args.update(k)
    return nmirror(name="nmirror_tree_pad", rows=2, **args)


def nsink_d2s_pad(**k):
    """Fold sinks of the output pad's DDA (`d2s_mpdda_pd` XSX, XSY: 36 um / 6 um each, gate `vbn`,
    drains `x`, `y`, source `vss`; `g2-output-pad` matching group G4) in legs of 2 x 4.5 um / 6 um,
    4 legs each, two rows point-symmetric."""
    args = dict(legs=dict(SX=4, SY=4), drains=dict(SX="x", SY="y"), gate="vbn", w=4.5, l=6.0)
    args.update(k)
    return nmirror(name="nsink_d2s_pad", rows=2, **args)


def ncasc_d2s_pad(w=7.5, l=3.0, **k):
    """Fold cascodes of the output pad's DDA (XCX: d `l1`, s `x`; XCY: d `b`, s `y`; 30 um / 3 um each,
    gate `vbnc`; matching group G5), each as 2 legs of 2 x 7.5 um, pattern CX CY CY CX in one row
    (the sources differ, so the strips break between CX and CY); dummies at both ends on `vbnc`."""
    devs = dict(CX=dict(s="x", d="l1", g="vbnc"), CY=dict(s="y", d="b", g="vbnc"))
    seq = ["CX", "CX", "CY", "CY", "CY", "CY", "CX", "CX"]
    rows = [finger_row(seq, devs, dummy_gate="vbnc")]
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
    """Replica tree row on gate `ni` (`bias_tree_rb`, `vcm_rb`, `vref_s2d_rb`; L 6 um): NI (diode `ni`,
    6 um), NBP (`vbp`, 2.4 um), SH1 + SH2 (both drain `gh`, 2 x 2.4 um), SY (`xp`, 6 um), in fingers of
    1.2 um (the common unit of 6 and 2.4 um): NI 5, NBP 2, SH 4, SY 5 fingers. Legs (two fingers around
    the drain) where the count allows, 1-D common centroid; the odd fingers of NI and SY sit next to the
    centre, with a diffusion break each. SF (`vref`, 2 um) as its own strip of 2 x 1.0 um at the east
    end. Source `vss`; dummies at both ends on `ni`."""
    devs = dict(I=dict(s="vss", d="ni", g="ni"), P=dict(s="vss", d="vbp", g="ni"),
                H=dict(s="vss", d="gh", g="ni"), Y=dict(s="vss", d="xp", g="ni"))
    half = symmetric(dict(I=2, Y=2, H=2, P=1))        # legs
    mid = len(half) // 2                              # the single P leg
    seq = []
    for k_, x in enumerate(half):
        if k_ == mid:
            seq += ["I", x, x, "Y"]                   # odd fingers of NI and SY around the centre leg
        else:
            seq += [x, x]
    row = finger_row(seq, devs, dummy_gate="ni")
    row.append(Segment(["vss", "vref", "vss"], ["ni", "ni"], w=1.0))
    spec = ArraySpec(name="nmirror_rb_slot", rows=[row], w=w, l=l, polarity="n", ring_net="vss", **k)
    spec.meta = dict(kind="finger_row", pattern=["".join(seq) + " + SF"],
                     legend=dict(NI="I", NBP="P", SH="H", SY="Y", SF="SF strip"),
                     devices=dict(NI=devs["I"], NBP=devs["P"], SH=devs["H"], SY=devs["Y"]),
                     dummy_gate="ni", end_dummies=1)
    return spec


def nmirror_bd_slot(**k):
    """OTA mirror of `vcm_rb`: BD (diode `bd`) and BM (`vcm`), 6 / 6 um each, gate `bd`, source `vss`,
    as legs of 2 x 1.5 um, BD BM BM BD; dummies on `bd` (IHP MDM0 / MDM1)."""
    args = dict(legs=dict(BD=2, BM=2), drains=dict(BD="bd", BM="vcm"), gate="bd", w=1.5, l=6.0)
    args.update(k)
    return nmirror(name="nmirror_bd_slot", rows=1, **args)


def nfold_rb_slot(w=10.0, l=2.0, **k):
    """Fold replicas of the replica bias on gate `vbnc`, drain `vdd`: CY (s `xp`, 10 / 2 um, one fold
    cascode unit) and F (s `vref`, 40 / 2 um = 4 units), unit finger 10 / 2 um, pattern F F CY F F;
    BNC (the `vbnc` diode, 1 / 15 um) as its own strip at the east end. Dummies on `vbnc`."""
    devs = dict(F=dict(s="vref", d="vdd", g="vbnc"), C=dict(s="xp", d="vdd", g="vbnc"),
                B=dict(s="vss", d="vbnc", g="vbnc", w=1.0, l=15.0))
    seq = ["F", "F", "C", "F", "F"]
    row = finger_row(seq, devs, dummy_gate="vbnc")
    row.append(Segment(["vss", "vbnc"], ["vbnc"], w=1.0, l=15.0))
    spec = ArraySpec(name="nfold_rb_slot", rows=[row], w=w, l=l, polarity="n", ring_net="vss", **k)
    spec.meta = dict(kind="finger_row", pattern=["FFCFF + BNC"], legend=dict(F="F", CY="C", BNC="B"),
                     devices=dict(F=devs["F"], CY=devs["C"], BNC=devs["B"]), dummy_gate="vbnc", end_dummies=1)
    return spec


def oa_nsmall_slot(**k):
    """The small NMOS of the Oguey-Aebischer core (`oa_core_pd`, claude/g2-slot): MC10 (d `vpc`, g `vbr`,
    s `d10`, 10 / 1 um), MS2 (d `ks`, g `vbr`, s `vss`, 10 / 1 um), MS3 (d `vpc`, g `ks`, s `vss`,
    0.5 / 2 um), SKS (d `ks`, g `en_b`, s `vss`, 1 / 0.7 um). Not matched: one strip each, no dummies."""
    segs = [Segment(["d10", "vpc"], ["vbr"], w=10.0, l=1.0),
            Segment(["vss", "ks"], ["vbr"], w=10.0, l=1.0),
            Segment(["vss", "ks"], ["en_b"], w=1.0, l=0.7),
            Segment(["vss", "vpc"], ["ks"], w=0.5, l=2.0)]
    spec = ArraySpec(name="oa_nsmall_slot", rows=[segs], w=10.0, l=1.0, polarity="n", ring_net="vss", **k)
    spec.meta = dict(kind="strips", pattern=["MC10 | MS2 | SKS | MS3"], legend={})
    return spec


def nsw_rb_slot(**k):
    """NMOS switches of the replica bias (1 / 0.7 um each): TGN (`iref` - `ni`, gate `en`), TDN (`ni` -
    `vss`, gate `en_b`), SPD of `vcm_rb` (`vcm` - `vss`, `en_b`), SPD of `vref_s2d_rb` (`vref` - `vss`,
    `en_b`). Strips share a terminal where the nets allow."""
    segs = [Segment(["iref", "ni", "vss", "vcm"], ["en", "en_b", "en_b"], w=1.0, l=0.7),
            Segment(["vss", "vref"], ["en_b"], w=1.0, l=0.7)]
    spec = ArraySpec(name="nsw_rb_slot", rows=[segs], w=1.0, l=0.7, polarity="n", ring_net="vss", **k)
    spec.meta = dict(kind="strips", pattern=["TGN TDN SPDcm | SPDref"], legend={})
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
