#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""DIAGNOSTIC ONLY (session l2-input-pad): copies of the extracted and the source netlist in which the two built-in
load capacitors (cap_nmos_06v0, 10 x 10 um, gate on the output) are linear 0.22 pF capacitors.

Why: the deck's transient tests (enable, step) stop with "Timestep too small ... vcm#branch" on the extracted netlist
(enable) and on the source netlist (step). ngspice-47 turns the PDK's voltage-dependent capacitor
(sm141064.ngspice, c='...tanh(v(1,2))...') into a 1 F auxiliary capacitor plus a 1e9 controlled source; at the
tiny time steps that the extracted wiring capacitors force, the round-off of that construction (about 1e-4 A on
1.2e9 A) does not converge. With linear capacitors both tests run. These copies are NOT the design and NOT an
acceptance result; they show what the tests measure once the simulator gets through.
usage: lincl.py   (writes verification/acceptance/models/diag/*.spice)
"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
B = os.path.abspath(os.path.join(HERE, "../.."))
OUT = os.path.join(B, "verification/acceptance/models/diag")
PAT = re.compile(r"^(X\w+) (\S+) (\S+) cap_nmos_06v0 c_width=10u c_length=10u\s*$", re.M)


def lin(src, dst):
    txt = open(src).read()
    new, n = PAT.subn(r"C\1 \2 \3 0.22p", txt)
    assert n == 2, f"{src}: {n} load capacitors found, 2 expected"
    with open(dst, "w") as f:
        f.write(f"* DIAGNOSTIC copy of {os.path.relpath(src, B)}: the 2 cap_nmos_06v0 loads as linear 0.22 pF "
                "(scripts/sim_l2/lincl.py)\n" + new)
    print("wrote", os.path.relpath(dst, B))


os.makedirs(OUT, exist_ok=True)
lin(os.path.join(B, "verification/gf180mcu_IOPadSingle2Diff/pex/gf180mcu_IOPadSingle2Diff_pex.spice"),
    os.path.join(OUT, "gf180mcu_IOPadSingle2Diff_pex_lincl.spice"))
lin(os.path.join(B, "netlist/source/s2d_mpdda.spice"), os.path.join(OUT, "s2d_mpdda_lincl.spice"))
