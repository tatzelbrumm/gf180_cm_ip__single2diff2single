# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Check macros/s16_ctrl/schematic/xschem/s16_switch_matrix.sch against its generator's intent: netlist with xschem
(sheet's own xschemrc), then report "IS MISSING", unnamed net<N> in the top level, and every instance pin whose net
differs from the pin -> net map that gen_s16_switch_matrix.py writes. Exit 1 on any finding.

    python3 macros/glue/scripts/gen_s16_switch_matrix.py <dir>       # writes <dir>/s16_switch_matrix.expect
    python3 macros/glue/scripts/check_s16_switch_matrix.py <dir>
"""
import json
import os
import re
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
D = os.path.join(ROOT, "macros", "s16_ctrl", "schematic", "xschem")
work = os.path.abspath(sys.argv[1])
net = os.path.join(work, "s16_switch_matrix.spice")
if os.path.exists(net):
    os.remove(net)
r = subprocess.run(["xschem", "--rcfile", os.path.join(D, "xschemrc"), "-n", "-s", "-q", "-x", "--no_x", "-o", work,
                    "-N", "s16_switch_matrix.spice", os.path.join(D, "s16_switch_matrix.sch")],
                   cwd=D, env=dict(os.environ, PWD=D), capture_output=True, text=True)
print(f"xschem status {r.returncode}")
text = open(net).read()
top = text.split("**.ends")[0].replace("\n+", " ")
missing = text.count("IS MISSING")
unnamed = sorted(set(re.findall(r"\bnet\d+\b", top)))
exp = json.load(open(os.path.join(work, "s16_switch_matrix.expect")))
order = {"xgate": ["ena_b", "vdd", "in", "out", "vss", "ena"], "s16_bias_rx": ["en", "iin", "iout", "vdd", "vss"],
         "nfet_06v0": ["D", "G", "S", "B"], "ppolyf_u_1k_6p0": ["M", "P", "B"]}
dec = re.findall(r"^B 5 \S+ \S+ \S+ \S+ \{name=(\S+)", open(os.path.join(D, "s16_sm_decoder.sym")).read(), re.M)


def expand(n):
    m = re.fullmatch(r"(\w+)\[(\d+):(\d+)\]", n)
    return [f"{m.group(1)}[{i}]" for i in range(int(m.group(2)), int(m.group(3)) - 1, -1)] if m else [n]


bad, seen = 0, set()
for line in top.splitlines():
    t = line.split()
    if not t or t[0][0] not in "xX":
        continue
    seen.add(t[0])
    if t[0] == "XDEC":
        pins = [p for n in dec for p in expand(n)]
        nets = t[1:1 + len(pins)]
        want = [p for n in dec for p in expand(exp["XDEC"][n])]
    else:
        model = next(m for m in order if m in t)
        nets, pins = t[1:t.index(model)], order[model]
        want = [exp[t[0]][p] for p in pins]
    for p, a, b in zip(pins, nets, want):
        if a != b:
            bad += 1
            print(f"MISMATCH {t[0]}.{p}: netlist {a}, intended {b}")
gone = sorted(set(exp) - seen)
print(f"IS MISSING: {missing}; unnamed nets in the top: {unnamed or 'none'}; instances {len(seen)} of {len(exp)} "
      f"intended, absent {gone or 'none'}; pin mismatches {bad}")
sys.exit(1 if missing or unnamed or bad or gone else 0)
