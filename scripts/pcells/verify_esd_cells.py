#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Checks of the ESD cell generator against the PDK cells.
  identity : every template at its own W and L, XOR against the PDK cell (must be empty)
  cross    : every template stretched to the other reference's W and L, XOR against that reference, the two aligned
             at the lower left corner of the first gate (not expected to be empty: shows what differs between the
             hand-drawn references beyond W and L)
usage: verify_esd_cells.py <pdk gds> [identity|cross|all]
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import klayout.db as kdb
from esd_cells import FAMILIES, template, generate
from esd_klayout import to_cell, regions, xor_counts


def regs(g, dbu, shift=(0, 0)):
    ly = kdb.Layout(); ly.dbu = dbu; c = ly.create_cell("x"); to_cell(g, ly, c)
    r = regions(ly, c)
    return {k: v.transformed(kdb.Trans(*shift)) for k, v in r.items()} if shift != (0, 0) else r


def main():
    gds = sys.argv[1]; what = sys.argv[2] if len(sys.argv) > 2 else "all"
    src = kdb.Layout(); src.read(gds); ok = True
    for fam, f in FAMILIES.items():
        names = list(f["templates"])
        if what in ("identity", "all"):
            for t in names:
                g, meta = generate(fam, tmpl=t)
                x = xor_counts(regs(g, src.dbu), regions(src, src.cell(f["templates"][t])))
                print(f"identity {fam} {t} (W {meta['w_um']} L {meta['l_um']} nf {meta['nf']}):", "XOR empty" if not x else f"DIFFERS {x}")
                ok &= not x
        if what in ("cross", "all") and len(names) == 2:
            for a, b in ((names[0], names[1]), (names[1], names[0])):
                gb, ib = template(fam, b)
                try:
                    g, meta = generate(fam, w_um=ib["w"] / 1000, l_um=ib["l"] / 1000, tmpl=a)
                except Exception as e:
                    print(f"cross {fam} {a} -> {b}: refused: {e}"); continue
                oa = meta["origin_gate_corner"]; ob = (ib["gates"][0][0], ib["y"][0])
                x = xor_counts(regs(g, src.dbu, (ob[0] - oa[0], ob[1] - oa[1])), regions(src, src.cell(f["templates"][b])))
                print(f"cross {fam} {a} -> {b}:", {k: (n, round(ar * 1e-6, 2)) for k, (n, ar) in x.items()} or "XOR empty")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
