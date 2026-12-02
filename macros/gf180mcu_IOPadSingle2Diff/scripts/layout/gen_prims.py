#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Primitives the integration of s2d_core regenerates or adds with the generators of l1-pmos-arrays
(scripts/primitives/pmos_arrays.py, pmos_slot.py, outline convention pmos_build.finalize), session l2-input-pad.

  pmos_unit_array6_g56 : pmos_unit_array6 with a 56 um resistor channel instead of 46.5 um, so that the six source
                         pairs of the array can jog onto the pins of deg_r6_ab (l1-passives) inside the channel
                         (a pins top, b pins bottom, at 2.8 um pitch; the array's sources are at 6.94 um pitch).
  pmos_unit_array4_g53 / pmos_unit_array2_g50 : the same for the wide pad (FLOORPLAN.md section 0): A1 A2 F1 F2 in
                         one array with deg_r4_ab, M1 M2 in one with deg_r2_ab (made here: deg_r.py --units 2 --ab
                         --dummies 1, so that it fits the 2-unit channel)
  pmos_s2d_ip          : IP of s2d_en (g2-input-pad s2d_pd.spice): pfet_06v0 W 1 L 50, gate vss, drain en_b, source
                         = bulk vdd; no primitive of l1-pmos-arrays holds it (as of migration b49b44e).
Each is checked like the l1 primitives (l1_checks: KLayout DRC, KLayout LVS with combine / check_ports).

usage: gen_prims.py [outdir]   (default macros/gf180mcu_IOPadSingle2Diff/layout/klayout/prims)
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
    "pmos_unit_array4_g53": (pmos_arrays.unit_array,
                             dict(n_units=4, l_tail=4.0, r_gap=53.0, sub_ring=False, cell_name="pmos_unit_array4_g53")),
    "pmos_unit_array2_g50": (pmos_arrays.unit_array,
                             dict(n_units=2, l_tail=4.0, r_gap=50.0, sub_ring=False, cell_name="pmos_unit_array2_g50")),
    "pmos_s2d_ip": (functools.partial(pmos_slot.switch_row, [("IP", 1.0, 50.0, "vdd", "en_b", "vss")]),
                    dict(cell_name="pmos_s2d_ip")),
}


def sink_9x2(out):
    """Stand-in narrow sink group S (SX 5, SY 5, SXC 3, SYC 3, BN 1 fingers of 6/6) for the wide pad's strip EL:
    l1-nmos-arrays' generator nsink_s2d_pad on a 9 x 2 grid (35.26 x 91.73 um), checked like their primitives
    (run_nmos.one: KLayout DRC + LVS, Magic DRC, netgen). Replaced by l1-nmos-arrays' own narrow form when it lands."""
    sys.path.insert(0, os.path.join(ROOT, "scripts/primitives/nmos"))
    import nmos_arrays
    import run_nmos
    nmos_arrays.PRIMITIVES["nsink_s2d_9x2"] = lambda **k: nmos_arrays.nsink_s2d_pad(rows=9, cols=2,
                                                                                   name="nsink_s2d_9x2", **k)
    row = run_nmos.one("nsink_s2d_9x2", os.path.join(out, "nmos"))
    import shutil
    shutil.copy(os.path.join(out, "nmos/layout/gds/nsink_s2d_9x2.gds"), os.path.join(out, "nsink_s2d_9x2.gds"))
    print(f"nsink_s2d_9x2: {row}", flush=True)


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "macros/gf180mcu_IOPadSingle2Diff/layout/klayout/prims")
    os.makedirs(out, exist_ok=True)
    sink_9x2(out)
    # deg_r2_ab with the passives generator (l1-passives' deg_r.py), into <out>/passives/
    import subprocess
    subprocess.run([sys.executable, "-m", "passives.deg_r", "--units", "2",
                    "--l", "36.3", "--ab", "--dummies", "1", "--name", "deg_r2_ab", "--out",
                    os.path.join(out, "passives")], check=True, cwd=os.path.join(ROOT, "scripts/primitives"))
    po = os.path.join(out, "passives")
    subprocess.run([sys.executable, "-m", "passives.checks", f"{po}/layout/gds/deg_r2_ab.gds", "deg_r2_ab",
                    f"{po}/netlist/source/deg_r2_ab.spice", f"{po}/verification/deg_r2_ab"], check=False,
                   cwd=os.path.join(ROOT, "scripts/primitives"))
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
