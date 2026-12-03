#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Contact check of the kept ESD blocks (task L2 acceptance, the check of scripts/pad_gut/gut_pad.py): inside the
kept blocks of the pad (output driver with replica legs gf180_cm_io__asig_out_outdrv*, resistor-and-diode block comp018green_esd_cdm*, with
the gut script's 2 um margin), every contact on a supply or on the pad net is on the same net in the integrated layout
as in the gutted wide pad, and the set of contacts there is unchanged.

    python3 scripts/l2_output_pad/esd_contacts.py [<integrated gds> <top>]
"""
import os
import sys

import klayout.db as kdb

R0 = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(R0, "scripts", "pad_gut"))
import gut_pad

BASE = os.path.join(R0, "macros/gf180mcu_IOPadDiff2Single/layout/klayout/gf180_cm_io__asig_out_wr4_4.gds.gz")
BASE_TOP = "gf180_cm_io__asig_out_wr4_4"   # the gutted wide pad in use (ring widened, make_pad_wr.py)
NETS = ("DVDD", "DVSS", "VDD", "VSS", "PAD")


def kept_window(ly, top):
    w = kdb.Region()
    it = top.begin_instances_rec()
    while not it.at_end():
        c = ly.cell(it.inst_cell().cell_index())
        if gut_pad.is_keep(c.name) or c.name.startswith("gf180_cm_io__asig_out_outdrv"):
            w.insert((it.trans() * it.inst_trans()) * c.bbox())
        it.next()
    return w.sized(int(gut_pad.MARGIN / ly.dbu)).merged()


def contacts(path, top_name):
    ly = kdb.Layout(); ly.read(path)
    top = ly.cell(top_name)
    l2n, R = gut_pad.extract(ly, top)
    win = kept_window(ly, top)
    named = gut_pad.named_contacts(l2n, R, top.name, win)
    allc = kdb.Region(top.begin_shapes_rec(ly.layer(33, 0))) & win
    return named, allc.merged(), win


def main():
    gds = sys.argv[1] if len(sys.argv) > 1 else os.path.join(R0, "macros/gf180mcu_IOPadDiff2Single/layout/klayout/"
                                                                   "gf180mcu_IOPadDiff2Single.gds.gz")
    top = sys.argv[2] if len(sys.argv) > 2 else "gf180mcu_IOPadDiff2Single"
    b, ball, win = contacts(BASE, BASE_TOP)
    a, aall, _ = contacts(gds, top)
    ok = True
    print(f"window: kept blocks + {gut_pad.MARGIN} um, {win.area() * 1e-6:.0f} um2")
    for n in NETS:
        x = b.get(n, kdb.Region()) ^ a.get(n, kdb.Region())
        print(f"{n:5s} contacts before {b.get(n, kdb.Region()).count():5d}  after {a.get(n, kdb.Region()).count():5d}"
              f"  XOR {x.count()}")
        ok &= x.is_empty()
    x = ball ^ aall
    print(f"all contacts in the window: before {ball.count()}, after {aall.count()}, XOR {x.count()}")
    ok &= x.is_empty()
    print("CONTACT CHECK", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
