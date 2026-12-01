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


# ---- primitives ------------------------------------------------------------------------------------
def nmirror(name="nmirror", legs=None, drains=None, gate="ni", source="vss", w=1.5, l=6.0, rows=1,
            dummy_gate=None, end_dummies=1, ring=None, **kw):
    """NMOS current-mirror array, common source, one gate net, ratios in legs (2 fingers of w x l).
    legs: {device: number of legs}; drains: {device: drain net}. A device whose drain net equals
    the gate net is the diode (strapped in the side gap)."""
    legs = legs or dict(NI=2, NBP=2, NABP=2, NBPC=1)
    drains = drains or dict(NI="ni", NBP="vbp", NABP="vabp", NBPC="vbpc")
    seqs = cc_rows(legs, rows)
    dg = dummy_gate or gate
    rws = []
    for r, q in enumerate(seqs):
        q = q if r % 2 == 0 else q[::-1]
        rws.append([legs_to_segment(q, drains, gate, source, dg, end_dummies)])
    spec = ArraySpec(name=name, rows=rws, w=w, l=l, polarity="n", ring_net=source,
                     ring=ring or dict(N=True, S=True, E=True, W=True), **kw)
    spec.meta = dict(kind="nmirror", legs=legs, drains=drains, gate=gate, source=source, rows=rows,
                     legend={d: chr(65 + i) for i, d in enumerate(legs)},
                     pattern=["".join("*" if d == "*" else chr(65 + list(legs).index(d)) for d in
                                      (q if r % 2 == 0 else q[::-1])) for r, q in enumerate(seqs)],
                     pattern_full=seqs, dummy_gate=dg, end_dummies=end_dummies)
    return spec


def nmirror_tree_slot(**k):
    """NMOS mirror of the bias tree (`bias_tree_pd`): the diode NI that receives `iref` (drain = gate
    `ni`) and the sinks NBP (`vbp`), NABP (`vabp`), NBPC (`vbpc`), common source `vss`. Slot form: one
    row, 1-D common centroid, for the strip under the `papst_text` art (height <= 33 um)."""
    return nmirror(name="nmirror_tree_slot", rows=1, **k)


def nmirror_tree_pad(**k):
    """The same mirror, pad form: two rows, point-symmetric (2-D common centroid), for the about 70 um
    wide free area of a pad. NBPC has one leg, so it cannot be centred in two rows (offset below)."""
    return nmirror(name="nmirror_tree_pad", rows=2, **k)


PRIMITIVES = {
    "nmirror_tree_slot": nmirror_tree_slot,
    "nmirror_tree_pad": nmirror_tree_pad,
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
