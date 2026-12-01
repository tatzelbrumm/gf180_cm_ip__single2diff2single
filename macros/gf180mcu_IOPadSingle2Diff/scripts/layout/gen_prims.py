#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Primitives the integration of s2d_core regenerates or adds with the generators of l1-pmos-arrays
(scripts/primitives/pmos_arrays.py, pmos_slot.py, outline convention pmos_build.finalize), session l2-input-pad.

  pmos_unit_array6_g56 : pmos_unit_array6 with a 56 um resistor channel instead of 46.5 um, so that the six source
                         pairs of the array can jog onto the pins of deg_r6_ab (l1-passives) inside the channel
                         (a pins top, b pins bottom, at 2.8 um pitch; the array's sources are at 6.94 um pitch).
  pmos_s2d_ip          : IP of s2d_en (g2-input-pad s2d_pd.spice): pfet_06v0 W 1 L 50, gate vss, drain en_b, source
                         = bulk vdd; no primitive of l1-pmos-arrays holds it (as of migration b49b44e).
Each is checked like the l1 primitives (l1_checks: KLayout DRC, KLayout LVS with combine / check_ports).

usage: gen_prims.py [outdir]   (default macros/gf180mcu_IOPadSingle2Diff/layout/prims)
"""
import functools
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "scripts/primitives"))
import l1_checks  # noqa: E402
import pmos_arrays  # noqa: E402
import pmos_build  # noqa: E402
import pmos_slot  # noqa: E402

PRIMS = {
    "pmos_unit_array6_g56": (pmos_arrays.unit_array,
                             dict(n_units=6, l_tail=4.0, r_gap=56.0, sub_ring=False, cell_name="pmos_unit_array6_g56")),
    "pmos_s2d_ip": (functools.partial(pmos_slot.switch_row, [("IP", 1.0, 50.0, "vdd", "en_b", "vss")]),
                    dict(cell_name="pmos_s2d_ip")),
}


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "macros/gf180mcu_IOPadSingle2Diff/layout/prims")
    os.makedirs(out, exist_ok=True)
    for name, (gen, kw) in PRIMS.items():
        ly, top, info, ports = gen(**kw)
        pmos_build.finalize(ly, top, info)
        gds = os.path.join(out, name + ".gds")
        ly.write(gds)
        pmos_arrays.write_netlists(info, ports, os.path.join(out, name))
        with open(os.path.join(out, name + ".json"), "w") as f:
            json.dump(info, f, indent=1)
        vd = os.path.join(out, "verification", name)
        n, per, rep = l1_checks.drc(gds, name, vd)
        ok, log = l1_checks.lvs(gds, name, os.path.join(out, name + ".cdl"), vd)
        print(f"{name}: {info['size'][0]} x {info['size'][1]} um, DRC items {n} {per or ''}, KLayout LVS "
              f"{'match' if ok else 'MISMATCH'}", flush=True)


if __name__ == "__main__":
    main()
