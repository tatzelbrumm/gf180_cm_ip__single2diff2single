# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Bandgap resistors: several resistor chains built from one unit stripe, interleaved in one matched row (IHP bg_res:
R0, R1A, R1B as chains of identical rhigh segments with the same interleave).

Each resistor is a chain of n unit stripes: pairs of adjacent stripes joined by a Metal1 U-turn at the bottom,
consecutive pairs of one resistor joined by a Metal2 track in the top channel; with n odd the chain ends in a single
stripe whose far end is a pin on the bottom edge, otherwise both ends are pins on the top edge (Metal2). Each
resistor's pairs are split evenly between a left half that interleaves the resistors and a mirrored right half; odd
pairs and single stripes go to the centre. So every resistor has its centroid at the centre of the row.

Spec: name:a:b:stripes, comma separated (see run_all.sh for the bandgap of g2-slot DEVICES.md v2):
  PYTHONPATH=scripts/primitives python3 -m passives.bg_res --unit-l 6.63 \
      --res R1A:ea:vssr:32,R1B:vssr:eb:29,R0:e2:eb:5,RC:vpc:vpg:11 --out macros/passives --name bg_res
"""
import argparse
import json
import os

try:
    import pya as kdb
except ImportError:
    import klayout.db as kdb

from . import rstripes


def arrangement(res):
    """res: list of (name, stripes). Elements are pairs ("P") and, for an odd stripe count, one single stripe ("S").
    Each resistor's pairs are split evenly into a left half that interleaves the resistors (Bresenham-like) and a
    mirrored right half; odd pairs and singles go to the centre. Returns a list of (name, kind)."""
    left, centre = {}, []
    for name, n in res:
        p = n // 2
        left[name] = p // 2
        if p % 2:
            centre.append((name, "P"))
        if n % 2:
            centre.append((name, "S"))
    total = sum(left.values())
    seq, placed = [], {k: 0 for k in left}
    for k in range(total):
        best = max(left, key=lambda nm: ((k + 1) * left[nm] / total - placed[nm]) if placed[nm] < left[nm] else -9)
        seq.append((best, "P"))
        placed[best] += 1
    # centre: singles in the middle, odd pairs around them
    cp = [e for e in centre if e[1] == "P"]
    cs = [e for e in centre if e[1] == "S"]
    mid = cp[: len(cp) // 2] + cs + cp[len(cp) // 2:]
    return seq + mid + seq[::-1]


def generate(res, unit_l, out, name, W=1.0, n_dummy=1, hv=True, sub="sub", strip=False, dummy_w=None):
    """res: list of (name, a, b, stripes). Even stripe count: a and b on the top edge. Odd: a on the top edge, b on the
    bottom edge (the chain ends in a single stripe)."""
    order = arrangement([(r[0], r[3]) for r in res])
    spec = {r[0]: r for r in res}
    # chain order per resistor: its pairs from left to right, then its single stripe
    elems = {r[0]: [] for r in res}
    for pos, (nm, kind) in enumerate(order):
        elems[nm].append((pos, kind))
    for nm in elems:
        elems[nm].sort(key=lambda e: (e[1] == "S", e[0]))
    stripe_of = {}
    for nm, lst in elems.items():
        _, a, b, n = spec[nm]
        for k, (pos, kind) in enumerate(lst):
            tin = a if k == 0 else f"{nm}_t{k}"
            last = k == len(lst) - 1
            if kind == "P":
                tout = b if last else f"{nm}_t{k + 1}"
                mid = f"{nm}_b{k}"
                stripe_of[pos] = [((mid, tin), f"{nm}.p{k}a"), ((mid, tout), f"{nm}.p{k}b")]
            else:
                stripe_of[pos] = [((b, tin), f"{nm}.s")]
    stripes, owner = [(sub, sub)] * n_dummy, ["dummy"] * n_dummy
    for pos in range(len(order)):
        for st, ow in stripe_of[pos]:
            stripes.append(st)
            owner.append(ow)
    stripes += [(sub, sub)] * n_dummy
    owner += ["dummy"] * n_dummy
    pins = {}
    for _, a, b, n in res:
        pins[a] = "top"
        pins[b] = "top" if n % 2 == 0 else "bottom"
    for _, a, b, n in res:
        for net in (a, b):
            sides = {pins[net]}
            for _, a2, b2, n2 in res:
                if a2 == net:
                    sides.add("top")
                if b2 == net:
                    sides.add("top" if n2 % 2 == 0 else "bottom")
            if len(sides) > 1:
                raise ValueError(f"net {net} would need pins on both edges; swap the ends of an odd resistor")
    ly = kdb.Layout()
    ly.dbu = 0.001
    c, info = rstripes.build(ly, name, stripes, W, unit_l, pins, hv=hv, sub=sub, strip=strip, dummy_w=dummy_w,
                             ring_gap_x=0.9 if strip else 1.2, ring_min_gap_y=1.45 if strip else 1.6)
    ports = []
    for _, s_, e_, _ in res:
        for p in (s_, e_):
            if p not in ports:
                ports.append(p)
    ports.append(sub)
    os.makedirs(f"{out}/layout/gds", exist_ok=True)
    os.makedirs(f"{out}/netlist/source", exist_ok=True)
    gds = f"{out}/layout/gds/{name}.gds"
    ly.write(gds)
    ru = rstripes.r_seg(W, unit_l)
    with open(f"{out}/netlist/source/{name}.spice", "w") as f:
        f.write(f"* {name}: bandgap resistors, unit stripe {info['device']} W {W} um L {unit_l} um = {ru:.0f} ohm "
                f"(typ, 25 C); " + ", ".join(f"{r[0]} {r[1]}-{r[2]} {r[3]} stripes = {r[3] * ru / 1e3:.2f} kOhm"
                                           for r in res) + "\n* generated by scripts/primitives/passives/bg_res.py\n")
        f.write(rstripes.spice(name, info, ports))
    x1, y1, x2, y2 = info["outline"]
    meta = {"cell": name, "gds": gds, "device": info["device"], "W_um": W, "unit_L_um": unit_l,
            "R_unit_ohm": round(ru, 1),
            "resistors": {r[0]: {"a": r[1], "b": r[2], "stripes": r[3], "R_ohm": round(r[3] * ru, 0),
                                 "b_edge": "top" if r[3] % 2 == 0 else "bottom"} for r in res},
            "arrangement": [f"{nm}{'' if k == 'P' else '.s'}" for nm, k in order], "stripe_owner": owner,
            "outline_um": info["outline"], "size_um": (round(x2 - x1, 3), round(y2 - y1, 3)),
            "area_um2": round((x2 - x1) * (y2 - y1), 1), "pins": info["pins"], "tracks_top": info["tracks"]["top"],
            "tracks_bottom": info["tracks"]["bottom"], "ports": ports, "body_y_um": info.get("body_y")}
    with open(f"{out}/layout/gds/{name}.json", "w") as f:
        json.dump(meta, f, indent=1)
    return meta


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--res", required=True, help="name:a:b:stripes,... (odd stripes: b on the bottom edge)")
    ap.add_argument("--unit-l", type=float, required=True, help="body length of the unit stripe (um)")
    ap.add_argument("--w", type=float, default=1.0)
    ap.add_argument("--dummies", type=int, default=1, help="dummy stripes per end (owner, 9 Dec: one is enough)")
    ap.add_argument("--lv", action="store_true")
    ap.add_argument("--strip", action="store_true")
    ap.add_argument("--dummy-w", type=float, default=None,
                    help="dummies as floating Poly2 lines of this width (um, >= 0.2; 0.4 suggested), not devices; strip cells get narrow sides")
    ap.add_argument("--out", default="macros/passives")
    ap.add_argument("--name", default="bg_res")
    a = ap.parse_args()
    res = []
    for x in a.res.split(","):
        nm, s_, e_, n = x.split(":")
        res.append((nm, s_, e_, int(n)))
    m = generate(res, a.unit_l, a.out, a.name, a.w, a.dummies, not a.lv, strip=a.strip, dummy_w=a.dummy_w)
    print(json.dumps({k: m[k] for k in ("cell", "device", "R_unit_ohm", "resistors", "size_um", "area_um2")}))
    print(" ".join(m["arrangement"]))
