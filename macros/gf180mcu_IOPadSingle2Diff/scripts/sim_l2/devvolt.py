#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""First criterion 2 on the extracted layout (session l2-input-pad): the voltage every device sees at DVDD = 5.5 V.
Operating points of the extracted netlist (pex/gf180mcu_IOPadSingle2Diff_pex.spice, typical corner, 27 C) for a few
pad voltages (enabled, iref 5 uA, vcm 1.2 V, vref 1.0 V); per device the largest |Vgs|, |Vgd|, |Vds| (MOS) and |V|
across resistors and capacitors, listed by model, and the worst device of each.
usage: devvolt.py [vdd] [outfile]"""
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
M = os.path.abspath(os.path.join(HERE, "../.."))
PEX = os.path.join(M, "verification/gf180mcu_IOPadSingle2Diff/pex/gf180mcu_IOPadSingle2Diff.pex.spc")
PDK = os.environ.get("PDKPATH", "/foss/pdks/gf180mcuD")
vdd = float(sys.argv[1]) if len(sys.argv) > 1 else 5.5
out = sys.argv[2] if len(sys.argv) > 2 else None

src = open(PEX).read().replace("\n+", " ")
ports = re.search(r"^\.subckt\s+\S+\s+(.*)$", src, re.M).group(1).split()
devs = []
for l in src.splitlines():
    if l and l[0] in "XDM":
        t = l.split()
        pos = [x for x in t[1:] if "=" not in x]
        devs.append((t[0], pos[-1], pos[:-1]))
nodes = sorted({n for _, _, ns in devs for n in ns})
volt = {"pad": None}
res = {}
for vpad in (0.0, 1.0, vdd / 2, vdd):
    sp = f"""* devvolt
.include {PDK}/libs.tech/ngspice/design.ngspice
.lib {PDK}/libs.tech/ngspice/sm141064.ngspice typical
.lib {PDK}/libs.tech/ngspice/sm141064.ngspice res_typical
.lib {PDK}/libs.tech/ngspice/sm141064.ngspice moscap_typical
.lib {PDK}/libs.tech/ngspice/sm141064.ngspice diode_typical
.include {PEX}
VDVDD DVDD 0 {vdd}
VDVSS DVSS 0 0
VVDD VDD 0 3.3
VVSS VSS 0 0
Vpad pad 0 {vpad}
Vvcm vcm 0 1.2
Vvref vref 0 1.0
Ven en_3v3 0 3.3
Venb en_3v3_b 0 0
Iref DVSS iref 5u
Xd {' '.join(ports)} gf180mcu_IOPadSingle2Diff
.control
op
"""
    pre = "xd."
    for n in nodes:
        sp += f"echo NODE {n} $&v({n if n in ports else pre + n})\n"
    sp += ".endc\n.end\n"
    with tempfile.TemporaryDirectory() as d:
        open(os.path.join(d, ".spiceinit"), "w").write("set ngbehavior=hsa\n")
        open(os.path.join(d, "t.spice"), "w").write(sp)
        r = subprocess.run(["ngspice", "-b", "t.spice"], cwd=d, capture_output=True, text=True)
    v = {}
    for line in r.stdout.splitlines():
        if line.startswith("NODE "):
            _, n, val = line.split()
            try:
                v[n] = float(val)
            except ValueError:
                pass
    for name, model, ns in devs:
        g = lambda k: v.get(ns[k], float("nan"))  # noqa: E731
        if model.startswith(("nfet", "pfet")):
            d_, gg, s_ = g(0), g(1), g(2)
            vals = {"Vgs": abs(gg - s_), "Vgd": abs(gg - d_), "Vds": abs(d_ - s_)}
        else:
            vals = {"V": abs(g(0) - g(1))}
        for k, x in vals.items():
            key = (model, k)
            if x == x and (key not in res or x > res[key][0]):
                res[key] = (x, name, vpad)
lines = [f"DVDD = {vdd} V, typical, 27 C; pad swept over 0, 1.0, {vdd/2}, {vdd} V; extracted layout", ""]
for (model, k), (x, name, vpad) in sorted(res.items()):
    lines.append(f"{model:22s} {k:4s} max {x:6.3f} V  ({name}, pad {vpad} V)")
print("\n".join(lines))
if out:
    open(out, "w").write("\n".join(lines) + "\n")
