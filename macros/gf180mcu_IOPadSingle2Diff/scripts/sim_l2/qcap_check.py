#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Equivalence of cap_nmos_06v0_q (charge form, verification/cace/models/cap_nmos_06v0_q.spice) and the PDK's
cap_nmos_06v0 (session l2-input-pad, task V; the method of l2-output-pad's qcap_check).

1. Small-signal capacitance of one 10 x 10 um capacitor (the s2d_slot load) at DC bias -1 .. 5 V in 0.25 V steps,
   for moscap typical / ss / ff, by an AC analysis at 1 MHz (C = Im(I) / (2 pi f)): PDK form vs charge form.
2. Charge through a 0 -> 3.3 V ramp of 1 us, integral of the source current: PDK form vs charge form (transient; the
   PDK form may stall, which is reported as such).
Writes the table to stdout.

usage: qcap_check.py
"""
import os
import re
import subprocess
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
MAC = os.path.abspath(os.path.join(HERE, "../.."))
QCAP = os.path.join(MAC, "verification/cace/models/cap_nmos_06v0_q.spice")
PDK = os.path.join(os.environ.get("PDK_ROOT", "/foss/pdks"), os.environ.get("PDK", "gf180mcuD"), "libs.tech/ngspice")


def deck(corner, model, body):
    return f"""* qcap_check
.include {PDK}/design.ngspice
.lib {PDK}/sm141064.ngspice typical
.lib {PDK}/sm141064.ngspice moscap_{corner}
.include {QCAP}
X1 a 0 {model} c_width=10u c_length=10u
{body}
.end
"""


def run(text, work, tag, timeout=120):
    p = os.path.join(work, tag + ".spice")
    open(p, "w").write(text)
    try:
        r = subprocess.run(["ngspice", "--batch", p], capture_output=True, text=True, cwd=work, timeout=timeout)
        return r.stdout + r.stderr
    except subprocess.TimeoutExpired:
        return "TIMEOUT"


def main():
    biases = [round(-1 + 0.25 * k, 2) for k in range(25)]
    with tempfile.TemporaryDirectory() as work:
        print("1. small-signal C at 1 MHz, fF (10 x 10 um)")
        print("| corner | bias V | PDK form | charge form | rel. diff |")
        print("| --- | ---: | ---: | ---: | ---: |")
        worst = 0
        for corner in ("typical", "ss", "ff"):
            for model in ("cap_nmos_06v0", "cap_nmos_06v0_q"):
                lines = "\n".join(f"alter v1 dc = {b}\nac lin 1 1meg 1meg\nprint imag(i(v1)) > {work}/{model}_{corner}_{k}.txt"
                                  for k, b in enumerate(biases))
                run(deck(corner, model, f"V1 a 0 dc 0 ac 1\n.control\n{lines}\n.endc"), work, f"ac_{model}_{corner}")
            for k, b in enumerate(biases):
                c = []
                for model in ("cap_nmos_06v0", "cap_nmos_06v0_q"):
                    t = open(f"{work}/{model}_{corner}_{k}.txt").read()
                    m = re.findall(r"= ([-+0-9.eE]+)", t)
                    c.append(abs(float(m[-1])) / (2 * 3.141592653589793 * 1e6) * 1e15 if m else None)
                d = abs(c[0] - c[1]) / c[0] if None not in c else None
                worst = max(worst, d or 0)
                if k % 4 == 0 or b in (1.0, 1.25):
                    print(f"| {corner} | {b} | {c[0]:.4f} | {c[1]:.4f} | {d:.2e} |")
        print(f"\nlargest relative difference over all {3 * len(biases)} points: {worst:.2e}\n")
        print("2. charge through a 0 -> 3.3 V ramp in 1 us (transient), pC")
        for corner in ("typical", "ss", "ff"):
            q = []
            for model in ("cap_nmos_06v0", "cap_nmos_06v0_q"):
                out = run(deck(corner, model, "V1 a 0 pwl(0 0 1u 3.3 2u 3.3)\n.control\ntran 1n 2u\n"
                                              "meas tran q integ i(v1) from=0 to=2u\n.endc"), work, f"tr_{model}_{corner}", 60)
                m = re.search(r"^q\s*=\s*([-+0-9.eE]+)", out, re.M)
                q.append(abs(float(m.group(1))) * 1e12 if m else ("stalled (60 s)" if out == "TIMEOUT" else "failed"))
            print(f"  {corner}: PDK form {q[0]}, charge form {q[1]}")


if __name__ == "__main__":
    main()
