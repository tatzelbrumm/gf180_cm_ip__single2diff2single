#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Partition proposal for the 75 um pad (docs/migration/l2-output-pad/PARTITION_75UM.md, cut G): the source netlist with a
pi line (C/2 to DVSS at each end, series R) on each net that would cross pad <-> slot (a, b, dabp, dabn, vfb = ana) and
neighbour coupling; loop gain, phase margin and closed-loop bandwidth at typical, 27 C, 3.0 and 5.5 V.

    python3 scripts/l2_output_pad/sim_partition_lines.py  ->  stdout (docs/migration/l2-output-pad/results/partition_lines_tt.txt)
"""
import os, shutil, sys, tempfile
R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, R + "/scripts/l2_output_pad")
import sim_extracted as X
S = X.S
src0 = S.SRC
def variant(cl, rl, cc):
    d = tempfile.mkdtemp(prefix="xing_")
    for f in os.listdir(src0):
        shutil.copy(os.path.join(src0, f), d)
    p = os.path.join(d, "gf180mcu_IOPadDiff2Single.spice")
    t = open(p).read()
    if cl is not None:
        t = t.replace("Xpad pad ana b b dabn b b b b a a a dabp a a a a",
                      "Xpad pad ana_p b_p b_p dabn_p b_p b_p b_p b_p a_p a_p a_p dabp_p a_p a_p a_p a_p")
        t = t.replace("XCMA a pa", "XCMA a_p pa").replace("XCMB pb b", "XCMB pb b_p")
        lines = []
        for n in ("a", "b", "dabp", "dabn", "ana"):
            lines += [f"RLN_{n} {n} {n}_p {rl}", f"CLA_{n} {n} DVSS {cl/2}", f"CLB_{n} {n}_p DVSS {cl/2}"]
        lines += [f"CCAB1 a_p dabp_p {cc}", f"CCAB2 b dabp {cc}", f"CCAB3 b_p dabn_p {cc}"]
        t = t.replace("\n.ends gf180mcu_IOPadDiff2Single", "\n" + "\n".join(lines) + "\n.ends gf180mcu_IOPadDiff2Single")
    open(p, "w").write(t)
    return d
for tag, cl, rl, cc in (("no lines", None, 0, 0), ("200 um lines: 40 fF, 50 Ohm, 5 fF coupling", 40e-15, 50, 5e-15),
                        ("800 um lines: 160 fF, 200 Ohm, 20 fF coupling", 160e-15, 200, 20e-15)):
    S.SRC = variant(cl, rl, cc)
    for v in (3.0, 5.5):
        r = S.dc(vdd=v); r.update(S.loop(vdd=v)); r.update(S.acl(vdd=v))
        if "error" in r:
            print(tag, v, "ERROR", str(r.get("error"))[:300]); continue
        print(f"{tag} | {v} V | gain {r['gain']:.4f} | iq {r['iq_p']*1e6:.0f} uA | T0 {r['T0_db']:.1f} dB | fc {r['fc']/1e6:.2f} MHz | PM {r['pm']:.1f} deg | bw {r['bw']/1e6:.2f} MHz", flush=True)
