#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Equivalence of cap_nmos_06v0_bq (make_v_deck.py, the PDK cap_nmos_06v0_b written as its charge) and the PDK model,
one Miller capacitor (20 x 20 um, as CMA / CMB), ngspice, sm141064 moscap_typical / _ss / _ff:

  small signal  C = Im(I) / (2 pi f v) at 1 MHz, at DC biases -3 .. +6 V (the two forms side by side)
  large signal  a 0 -> 5 V ramp in 1 us through 0 Ohm (driven, where the PDK form runs): current of both

    python3 scripts/l2_output_pad/qcap_check.py   ->  macros/gf180mcu_IOPadDiff2Single/verification/cace/results/qcap_check/
"""
import os
import re
import subprocess
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(R, "macros", "gf180mcu_IOPadDiff2Single", "verification", "cace", "results", "qcap_check")
PDK = os.path.join(os.environ.get("PDK_ROOT", "/foss/pdks"), os.environ.get("PDK", "gf180mcuD"), "libs.tech", "ngspice")
import make_v_deck as M  # noqa: E402

BIAS = [-3, -2, -1.5, -1, -0.7, -0.5, 0, 0.5, 1, 2, 3, 4, 5, 6]


def run(corner):
    lines = [f"* qcap_check {corner}", f".include {PDK}/design.ngspice", f".lib {PDK}/sm141064.ngspice typical",
             f".lib {PDK}/sm141064.ngspice moscap_{corner}", M.QCAP,
             "V1 a 0 dc 0 ac 1", "X1 a 0 cap_nmos_06v0_b c_width=20u c_length=20u",
             "V2 b 0 dc 0 ac 1", "X2 b 0 cap_nmos_06v0_bq c_width=20u c_length=20u",
             "V3 c 0 PWL(0 0 1u 5)", "X3 c 0 cap_nmos_06v0_b c_width=20u c_length=20u",
             "V4 d 0 PWL(0 0 1u 5)", "X4 d 0 cap_nmos_06v0_bq c_width=20u c_length=20u", ".control"]
    for v in BIAS:
        lines += [f"alter V1 dc = {v}", f"alter V2 dc = {v}", "ac lin 1 1meg 1meg",
                  "let ca = abs(imag(i(V1)))", "let cb = abs(imag(i(V2)))", f"echo ACROW {v} $&ca $&cb"]
    lines += ["tran 2n 1u", "let i3 = -i(V3)", "let i4 = -i(V4)", "let d = abs(i3 - i4)",
              "meas tran dmax max d from=10n to=1u", "meas tran i3avg avg i3 from=10n to=1u",
              "echo TRROW $&dmax $&i3avg", ".endc", ".end"]
    with tempfile.TemporaryDirectory() as w:
        f = os.path.join(w, "q.spice")
        open(f, "w").write("\n".join(lines) + "\n")
        p = subprocess.run(["ngspice", "-b", f], capture_output=True, text=True, timeout=600)
    rows = [tuple(float(x) for x in m.groups()) for m in re.finditer(r"^ACROW (\S+) (\S+) (\S+)", p.stdout, re.M)]
    tr = re.search(r"^TRROW (\S+) (\S+)", p.stdout, re.M)
    return rows, (float(tr.group(1)), float(tr.group(2))) if tr else None, p.stdout


def main():
    os.makedirs(OUT, exist_ok=True)
    w = 2 * 3.141592653589793 * 1e6
    md = ["# cap_nmos_06v0_bq against the PDK cap_nmos_06v0_b (20 x 20 um)", "",
          "Made by `python3 scripts/l2_output_pad/qcap_check.py`. Small-signal C = Im(I) / (2 pi 1 MHz 1 V) at each DC "
          "bias; large signal: both driven by the same 0 -> 5 V ramp in 1 us.", ""]
    worst = 0.0
    for corner in ("typical", "ss", "ff"):
        rows, tr, log = run(corner)
        if not rows or tr is None:
            open(os.path.join(OUT, f"ngspice_{corner}.log"), "w").write(log)
            raise SystemExit(f"{corner}: no result, see ngspice_{corner}.log")
        md += [f"## moscap_{corner}", "", "| V (V) | C PDK (pF) | C charge form (pF) | difference |", "| ---: | ---: | ---: | ---: |"]
        for v, a, b in rows:
            ca, cb = a / w * 1e12, b / w * 1e12
            d = (cb - ca) / ca
            worst = max(worst, abs(d))
            md.append(f"| {v:g} | {ca:.5f} | {cb:.5f} | {d * 100:+.4f} % |")
        md += ["", f"Ramp: largest current difference {tr[0] * 1e9:.3f} nA against a mean current "
               f"{tr[1] * 1e6:.3f} uA ({tr[0] / tr[1] * 100:.3f} %).", ""]
        worst = max(worst, tr[0] / tr[1])
    md.insert(4, f"**Largest relative difference over all rows: {worst * 100:.3f} %.**\n")
    open(os.path.join(OUT, "README.md"), "w").write("\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    main()
