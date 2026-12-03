#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Fail-safe check of the output pad's enable path on the extracted layout (coordinator's condition for the
re-laid level shifter, 2026-12-01): the pad must be inactive (output stage off: pad follows its load, DVDD current
small) when
  A  the slot's 3.3 V drops with the ring up: en_3v3 high until 5 us, its driver's supply ramps to 0 by 6 us
     (en_3v3 driven through 10 kOhm, then left to the pad's pull-down); iref stops with the slot;
  B  the ring ramps 0 -> DVDD in 10 us with the slot off: en_3v3 undriven (1 GOhm to ground), iref 0;
and active in the control case
  C  ring up, en_3v3 = 3.3 V, iref 5 uA (DC sources only: an operating point).
Always: VDD (always-on 3.3 V) up, vref 1.0 V, vd = vinp - vinn = 0.6 V (an active pad drives pad - vref = 0.3 V),
load 1 kOhm to vref. Values at t = 60 us.

    python3 scripts/l2_output_pad/sim_failsafe.py [--pex <extracted .spice>] [--vdd 5.0]
"""
import argparse
import subprocess

_run0 = subprocess.run


def _run_long(*a, **k):
    """d2s_sim.run allows ngspice 180 s; the flat extracted netlist needs longer (sweeps, 60 us transients)."""
    if k.get("timeout"):
        k["timeout"] = 3600
    return _run0(*a, **k)


subprocess.run = _run_long
import os
import re
import sys

R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
MAC = os.path.join(R, "macros", "gf180mcu_IOPadDiff2Single")
sys.path.insert(0, os.path.join(MAC, "scripts"))
sys.path.insert(0, os.path.dirname(__file__))
import d2s_sim as S
from sim_extracted import wrap_pex

CASES = {
    "A": dict(dvdd="DC {v}", en="PWL(0 3.3 5u 3.3 6u 0)", ren="10k", iref="PWL(0 5u 5u 5u 6u 0)"),
    "B": dict(dvdd="PWL(0 0 10u {v})", en="DC 0", ren="1G", iref="DC 0"),
    "C": dict(dvdd="DC {v}", en="DC 3.3", ren="10k", iref="DC 5u"),
}


def deck(case, v):
    c = CASES[case]
    return S.head("typical", "typical", 27) + f"""
VDVDD DVDD 0 {c['dvdd'].format(v=v)}
VVDD VDD 0 3.3
VREF vref 0 1.0
EINP vinp vref vd 0 0.5
EINN vinn vref vd 0 -0.5
VD vd 0 0.6
VEN ens 0 {c['en']}
REN ens en {c['ren']}
IREF 0 iref {c['iref']}
RL pad vref 1k
X1 DVDD 0 VDD 0 pad vinp vinn vref iref en 0 gf180mcu_IOPadDiff2Single
.control
{ANALYSIS[case == "C"]}
.endc
.end
"""


# C (control) has DC sources only: its state at 60 us is the operating point; the 60 us transient of the active pad
# does not finish within an hour on the flat extracted netlist (2026-12-02), so C is an operating point.
ANALYSIS = {False: """tran 50n 60u
let idd = -i(VDVDD)
meas tran vo FIND v(pad) AT=60u
meas tran id FIND idd AT=60u
meas tran ven FIND v(en) AT=60u""",
            True: """op
let vo = v(pad)
let id = -i(VDVDD)
let ven = v(en)
print vo
print id
print ven"""}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pex", default=os.path.join(MAC, "verification", "pex", "gf180mcu_IOPadDiff2Single.pex.spice"))
    ap.add_argument("--vdd", default="5.0")
    a = ap.parse_args()
    S.DUT_FILES = [wrap_pex(os.path.abspath(a.pex))]
    print("| case | DVDD (V) | pad - vref at 60 us (V) | I(DVDD) at 60 us | en_3v3 at 60 us (V) | verdict |")
    print("|---|---|---|---|---|---|")
    for v in [float(x) for x in a.vdd.split(",")]:
        for case in "ABC":
            d, out = S.run(deck(case, v), f"fs{case}")
            m = {k: float(x) for k, x in re.findall(r"^(vo|id|ven)\s*=\s*(\S+)", out, re.M)}
            if len(m) < 3:
                print(case, v, "ERROR", out[-800:]); continue
            dv = m["vo"] - 1.0
            active = abs(dv - 0.3) < 0.05
            ok = active if case == "C" else (abs(dv) < 0.01 and m["id"] < 5e-6)
            print(f"| {case} | {v} | {dv:.4f} | {m['id']*1e6:.2f} uA | {m['ven']:.3f} | "
                  f"{'pass' if ok else 'FAIL'} ({'active' if active else 'inactive'}) |", flush=True)


if __name__ == "__main__":
    main()
