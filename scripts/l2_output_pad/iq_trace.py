#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Where the extracted output pad's extra supply current comes from (BACKANNOTATION.md item 10): the output stage's
quiescent current (pad NMOS fingers, d2s_sim.NFING) and I(DVDD) at typical / 27 C for
  source   the design schematic (g2-output-pad source netlists),
  struct   the structural reference of the layout (lvs_ref.py: the cells' own netlists, no parasitics),
  struct, BN nf 1   the same with the vbn diode BN of nmirror_tree_pad as one 6 um finger (as in the schematic).

    python3 scripts/l2_output_pad/iq_trace.py   ->  stdout (docs/migration/l2-output-pad/results/iq_trace_tt.txt)
"""
import os
import re
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import sim_extracted as X

S = X.S
STRUCT = os.path.join(X.MAC, "netlist", "layout", "gf180mcu_IOPadDiff2Single_struct.spice")
BN4 = "XM2 vbn vbn vss vss nfet_06v0 L=6u W=6u nf=4"


def wrap_struct(text):
    t = re.sub(r"^(\.subckt\s+)gf180mcu_IOPadDiff2Single\b", r"\1struct_top", text, flags=re.M)
    t = re.sub(r"^(\.ends\s+)gf180mcu_IOPadDiff2Single\b", r"\1struct_top", t, flags=re.M)
    t += ("\n.subckt gf180mcu_IOPadDiff2Single DVDD DVSS VDD VSS pad vinp vinn vref iref en_3v3 en_3v3_b\n"
          "Xs pad vinp vinn vref iref en_3v3 en_3v3_b DVDD DVSS VDD VSS struct_top\n.ends gf180mcu_IOPadDiff2Single\n")
    f = tempfile.NamedTemporaryFile("w", suffix=".spice", delete=False)
    f.write(t); f.close()
    return f.name


def iq(files, prefix, vdd):
    S.DUT_FILES = files
    deck = S.head("typical", "typical", 27) + S.bench(vdd) + f"""
RL pad vref 1k
.control
op
let iq_n = {S.isum(0, S.NFING, prefix)}
let idd = -i(VDVDD)
print iq_n > op.txt
print idd >> op.txt
.endc
.end
"""
    d, out = S.run(deck, "iq")
    r = {}
    for line in open(os.path.join(d, "op.txt")):
        m = re.match(r"\s*(\S+)\s*=\s*(\S+)", line)
        if m:
            r[m.group(1)] = float(m.group(2))
    return r


def main():
    src = list(S.DUT_FILES)
    st = open(STRUCT).read()
    sets = [("source", src, "x1"), ("struct", [wrap_struct(st)], "x1.xs")]
    if BN4 in st:     # the tree before l1-nmos-arrays 2fb5dac: compare with BN as one finger
        sets.append(("struct, BN nf 1", [wrap_struct(st.replace(BN4, BN4[:-1] + "1"))], "x1.xs"))
    print("BN in the structural reference:", "4 x 1.5 um" if BN4 in st else "one finger 6 um (nmirror_tree_pad 2fb5dac)")
    print("| netlist | DVDD (V) | I_Q output stage (uA) | I(DVDD) (uA) |\n|---|---|---|---|")
    for tag, files, pre in sets:
        for v in (3.0, 3.3, 5.5):
            r = iq(files, pre, v)
            print(f"| {tag} | {v} | {r['iq_n'] * 1e6:.1f} | {r['idd'] * 1e6:.1f} |", flush=True)


if __name__ == "__main__":
    main()
