#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Simulate the first cell from its reference netlist and from its extracted (PEX) netlist, side by side.

    python3 scripts/primitives/cells/sim_pmos_pair_res.py <macro dir> [--pex <pex.spice>]

Testbench (ngspice, PDK models sm141064.ngspice, corners typical + res_typical, 27 C): VDD 5.0 V on B, SUB at 0,
tail currents 10 uA from VDD into S1 and into S2 (split tails), drains held at 1.0 V by voltage sources (their
currents are the outputs), gates at 2.5 V common mode with +/- 0.5 AC differential. Prints the operating point
(I(D1), I(D2), V(S1), V(S2)) and the differential transconductance |d(I(D1)-I(D2))/dVid| at 1 kHz, 10 MHz, 1 GHz. The point is that the extracted netlist simulates and agrees with the
reference at DC; the AC difference is the extracted capacitance.
"""
import argparse
import os
import re
import subprocess
import sys

MODELS = os.path.join(os.environ.get("PDKPATH", "/foss/pdks/gf180mcuD"), "libs.tech/ngspice")

TB = """* testbench of {cell}: {tag}
.include {models}/design.ngspice
.lib {models}/sm141064.ngspice typical
.lib {models}/sm141064.ngspice res_typical
.include {dut}
.option scale=1
.temp 27
VDD vdd 0 5.0
VSUB sub 0 0
I1 vdd s1 10u
I2 vdd s2 10u
VCM cm 0 2.5
EP g1 cm vin 0 0.5
EN g2 cm vin 0 -0.5
VIN vin 0 0 AC 1
VD1 d1 0 1.0
VD2 d2 0 1.0
X1 g1 g2 d1 d2 s1 s2 vdd sub {cell}
.control
op
let id1 = -i(VD1)
let id2 = -i(VD2)
print id1
print id2
print v(s1)
print v(s2)
ac dec 20 1k 10G
let gmd = mag(i(VD2) - i(VD1))
meas ac gm1k find gmd at=1k
meas ac gm10meg find gmd at=10e6
meas ac gm1g find gmd at=1e9
.endc
.end
"""

PORTS = ["G1", "G2", "D1", "D2", "S1", "S2", "B", "SUB"]


def reorder(src, dst, cell):
    """Write a copy of `src` whose .subckt port order is PORTS (the PEX writer orders them alphabetically)."""
    txt = open(src).read()
    lines = txt.splitlines()
    out = []
    i = 0
    while i < len(lines):
        ln = lines[i]
        if re.match(rf"\s*\.subckt\s+{cell}\b", ln, re.I):
            # join continuation lines of the header
            hdr = ln
            while i + 1 < len(lines) and lines[i + 1].lstrip().startswith("+"):
                i += 1
                hdr += " " + lines[i].lstrip()[1:]
            ports = hdr.split()[2:]
            if sorted(p.upper() for p in ports) != sorted(PORTS):
                raise SystemExit(f"ports {ports} of {src} are not {PORTS}")
            byu = {p.upper(): p for p in ports}
            out.append(f".subckt {cell} " + " ".join(byu[p] for p in PORTS))
        else:
            out.append(ln)
        i += 1
    open(dst, "w").write("\n".join(out) + "\n")


def run(dut, cell, tag, workdir):
    tb = os.path.join(workdir, f"tb_{tag}.spice")
    open(tb, "w").write(TB.format(cell=cell, tag=tag, models=MODELS, dut=dut))
    log = os.path.join(workdir, f"tb_{tag}.log")
    # the PDK models need ngspice's HSPICE-compatible expression handling (as the PDK's xschem setup sets)
    open(os.path.join(workdir, ".spiceinit"), "w").write("set ngbehavior=hsa\nset ng_nomodcheck\n")
    with open(log, "w") as f:
        subprocess.run(["ngspice", "-b", tb], stdout=f, stderr=subprocess.STDOUT, cwd=workdir)
    txt = open(log).read()
    vals = {}
    for k, pat in (("I(D1)", r"^id1\s*=\s*(\S+)"), ("I(D2)", r"^id2\s*=\s*(\S+)"),
                   ("V(S1)", r"^v\(s1\)\s*=\s*(\S+)"), ("V(S2)", r"^v\(s2\)\s*=\s*(\S+)"),
                   ("gm_d(1k)", r"^gm1k\s*=\s*(\S+)"), ("gm_d(10M)", r"^gm10meg\s*=\s*(\S+)"),
                   ("gm_d(1G)", r"^gm1g\s*=\s*(\S+)")):
        m = re.search(pat, txt, re.I | re.M)
        vals[k] = float(m.group(1)) if m else None
    return vals, log


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("macro")
    ap.add_argument("--cell", default="g1_pmos_pair_res")
    ap.add_argument("--pex", help="extracted netlist (default: verification/pex/<cell>_kpex25d_CC.spice)")
    a = ap.parse_args(argv)
    cell = a.cell
    wd = os.path.abspath(os.path.join(a.macro, "verification", "sim"))
    os.makedirs(wd, exist_ok=True)
    ref = os.path.abspath(os.path.join(a.macro, "netlist", "schematic", f"{cell}_magic.spice"))
    pex = os.path.abspath(a.pex or os.path.join(a.macro, "verification", "pex", f"{cell}_kpex25d_CC.spice"))
    ref2, pex2 = os.path.join(wd, "dut_ref.spice"), os.path.join(wd, "dut_pex.spice")
    reorder(ref, ref2, cell)
    reorder(pex, pex2, cell)
    rows = []
    res = {}
    for tag, dut in (("reference", ref2), ("extracted", pex2)):
        res[tag], log = run(dut, cell, tag, wd)
        rows.append((tag, log))
    keys = ["I(D1)", "I(D2)", "V(S1)", "V(S2)", "gm_d(1k)", "gm_d(10M)", "gm_d(1G)"]
    out = ["| quantity | reference netlist | extracted netlist (kpex 2.5D) |", "| --- | --- | --- |"]
    for k in keys:
        f = lambda v: "n/a" if v is None else f"{v:.4g}"  # noqa: E731
        out.append(f"| {k} | {f(res['reference'][k])} | {f(res['extracted'][k])} |")
    table = "\n".join(out)
    open(os.path.join(wd, "compare.md"), "w").write(table + "\n\nlogs: " + ", ".join(l for _, l in rows) + "\n")
    print(table)
    ok = all(res[t][k] is not None for t in res for k in keys[:5])
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
