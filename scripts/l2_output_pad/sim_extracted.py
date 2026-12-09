#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""The output pad's test deck (macros/gf180mcu_IOPadDiff2Single/scripts/d2s_sim.py: bench, models, closed-loop
response) on the extracted layout netlist, next to the source netlist, at typical / 27 C.

    python3 scripts/l2_output_pad/sim_extracted.py [--pex <extracted .spice>] [--vdd 3.0,3.3,5.0,5.5]

Measured per supply: DC transfer pad - vref against vd = vinp - vinn (gain, offset at vd = 0, INL over +-1 V),
quiescent supply current I(DVDD) at vd = 0, closed-loop -3 dB bandwidth and peaking (1 kOhm // 100 pF to vref).
The extracted netlist has no internal hierarchy, so the loop-gain test of d2s_sim (which breaks the loop at vfb
inside the cell) is not run on it.
"""
import argparse
import os
import re
import sys

import numpy as np

R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
MAC = os.path.join(R, "macros", "gf180mcu_IOPadDiff2Single")
sys.path.insert(0, os.path.join(MAC, "scripts"))
import d2s_sim as S

PORTS = "DVDD DVSS VDD VSS pad vinp vinn vref iref en_3v3 en_3v3_b"


def wrap_pex(pex):
    t = open(pex).read()
    m = re.search(r"^\.subckt\s+(\S+)(.*?)\n(?!\+)", t, re.M | re.S)
    name = m.group(1)
    ports = m.group(2).replace("\n+", " ").split()
    t = re.sub(r"(^\.subckt\s+)%s\b" % name, r"\1pex_top", t, flags=re.M)
    t = re.sub(r"(^\.ends\s+)%s\b" % name, r"\1pex_top", t, flags=re.M)
    alias = {"PAD": "pad"}
    conn = " ".join(alias.get(p, p) for p in ports)
    # nodes Magic marks **FLOATING (metal islands without a device or port: the pad cell's 36/10 pin boxes at the core
    # edge) have no DC path; each gets 1 TOhm to ground, so the operating point is not singular (no electrical effect)
    floating = sorted(set(re.findall(r"^C\S*\s+(\S+)\s+\S+\s+\S+\s*;\s*\*\*FLOATING", t, re.M)
                          + re.findall(r"^C\S*\s+\S+\s+(\S+)\s+\S+\s*;\s*\*\*FLOATING", t, re.M)) - set(ports))
    if floating:
        ties = "\n".join(f"Rfloat{k} {n} 0 1e12" for k, n in enumerate(floating))
        t = re.sub(r"(^\.ends\b)", lambda m: ties + "\n" + m.group(1), t, count=1, flags=re.M)   # the first .ends: pex_top
    out = os.path.join(os.path.dirname(pex), "pex_wrapped.spice")
    with open(out, "w") as f:
        f.write(t + f"\n.subckt gf180mcu_IOPadDiff2Single {PORTS}\nXe {conn} pex_top\n.ends gf180mcu_IOPadDiff2Single\n")
    return out


def dc_simple(vdd):
    deck = S.head("typical", "typical", 27) + S.bench(vdd) + """
RL pad vref 1k
.control
op
let idd = -i(VDVDD)
print idd > op.txt
dc VD -1 1 0.02
let vo = v(pad)-v(vref)
wrdata dc.txt vo
.endc
.end
"""
    d, out = S.run(deck, "dcx")
    r = {}
    try:
        for line in open(os.path.join(d, "op.txt")):
            mm = re.match(r"\s*(\S+)\s*=\s*(\S+)", line)
            if mm:
                r[mm.group(1)] = float(mm.group(2))
        a = S.wr(d, "dc.txt")
        vd, vo = a[:, 0], a[:, 1]
        k, c = np.polyfit(vd, vo, 1)
        r.update(gain=k, inl=float(np.max(np.abs(vo - (k * vd + c)))), off=float(vo[np.argmin(np.abs(vd))]))
    except Exception as e:
        r["error"] = str(e); r["log"] = out[-1500:]
    return r


def run_set(files, tag, vdds):
    S.DUT_FILES = files
    rows = []
    for v in vdds:
        r = dc_simple(v); r.update(S.acl(vdd=v))
        if "error" in r:
            print(tag, v, "ERROR", r["error"], r.get("log", "")[-800:]); continue
        line = (f"| {tag} | {v} | {r['gain']:.4f} | {r['off']*1e3:.2f} | {r['inl']*1e3:.2f} | {r['idd']*1e6:.0f} | "
                f"{r['bw']/1e6:.2f} | {r['peak_db']:.2f} |")
        print(line, flush=True); rows.append(line)
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pex", default=os.path.join(MAC, "verification", "pex", "gf180mcu_IOPadDiff2Single.pex.spice"))
    ap.add_argument("--vdd", default="3.0,3.3,5.0,5.5")
    a = ap.parse_args()
    vdds = [float(x) for x in a.vdd.split(",")]
    print("| netlist | DVDD (V) | gain | offset (mV) | INL (mV) | I(DVDD) (uA) | BW (MHz) | peaking (dB) |")
    print("|---|---|---|---|---|---|---|---|")
    run_set(list(S.DUT_FILES), "source", vdds)
    run_set([wrap_pex(os.path.abspath(a.pex))], "extracted", vdds)


if __name__ == "__main__":
    main()
