#!/usr/bin/env python3
"""Joint-corner deck of the slot's analog circuits (session l2-slot): s16_core + s16_bg, reference or extracted.

Per joint corner (MOS typical / ff / ss / fs / sf with the matching resistor and MOS-capacitor corners, -40 / 27 / 125 C,
vdd 3.0 / 3.3 / 5.0 / 5.5 V) and mode (oa: OA core selected; bg: bandgap selected) one .op of: s16_core and s16_bg
(netlists given), the bypass capacitors on vref_rb / vcm_rb, each pad's iref input as its NI diode (6/6 nf 5).
Measured: iout1, iout2, vcm_rb, vref_rb, I(vdd).

    python3 scripts/l2_slot/tb_corners.py <s16_core netlist> <s16_bg netlist> <out.json> [label]
"""
import json
import os
import re
import sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts", "g2slot"))
import simlib  # noqa: E402


def ports(netlist, name):
    txt = open(netlist).read()
    m = re.search(rf"^\.subckt\s+{name}\s+(.*?)$((?:\n\+.*$)*)", txt, re.M | re.I)
    return [p for p in (m.group(1) + " " + m.group(2).replace("\n+", " ")).split() if "=" not in p]


def deck(core, bg, corner, temp, vdd, mode):
    hi = f"{vdd}"
    ctl = dict(oa5=hi, oa5_b="0", bg5=hi, bg5_b="0", en5=hi, en5_b="0", selbg="0", selbg_b=hi)
    if mode == "bg":
        ctl.update(oa5="0", oa5_b=hi, selbg=hi, selbg_b="0")
    t = simlib.header(corner, temp=temp)
    t += f".include {core}\n.include {bg}\n"
    t += f"Vdd vdd 0 {vdd}\nVss vss 0 0\n"
    for k, v in ctl.items():
        t += f"V{k} {k} 0 {v}\n"
    t += "Xc " + " ".join(ports(core, "s16_core")) + " s16_core\n"
    t += "Xb " + " ".join(ports(bg, "s16_bg")) + " s16_bg\n"
    t += ("XCBR vref_rb vss cap_nmos_06v0_b c_width=36u c_length=36u\n"
          "XCBM vcm_rb vss cap_nmos_06v0_b c_width=24u c_length=24u\n")
    for j in (1, 2):
        t += f"Vi{j} iout{j} p{j} 0\nXn{j} p{j} p{j} vss vss nfet_06v0 W=6u L=6u nf=5\n"
    t += (".option rshunt=1e12\n.control\nop\n"
          "echo MEAS i1 $&i(vi1)\necho MEAS i2 $&i(vi2)\necho MEAS vcm $&v(vcm_rb)\n"
          "echo MEAS vref $&v(vref_rb)\necho MEAS idd $&i(vdd)\n.endc\n.end\n")
    return t


def one(args):
    core, bg, corner, temp, vdd, mode = args
    v, out = simlib.run_deck(deck(core, bg, corner, temp, vdd, mode))
    if "i1" not in v:
        return dict(corner=corner, temp=temp, vdd=vdd, mode=mode, error=out[-400:])
    return dict(corner=corner, temp=temp, vdd=vdd, mode=mode, i1=v["i1"] * 1e6, i2=v["i2"] * 1e6, vcm=v["vcm"],
                vref=v["vref"], idd=-v["idd"] * 1e6)


def main(core, bg, out, label):
    core, bg = os.path.abspath(core), os.path.abspath(bg)
    jobs = [(core, bg, c, t, v, m) for m in ("oa", "bg") for (c, t, v) in simlib.joint_corners()]
    with ThreadPoolExecutor(max_workers=4) as ex:
        res = list(ex.map(one, jobs))
    json.dump(dict(label=label, core=core, bg=bg, runs=res), open(out, "w"), indent=1)
    bad = [r for r in res if "error" in r]
    print(f"# {label}: {len(res)} runs, {len(bad)} without result")
    for m in ("oa", "bg"):
        rs = [r for r in res if r["mode"] == m and "error" not in r]
        for v in (3.0, 3.3, 5.0, 5.5):
            q = [r for r in rs if r["vdd"] == v]
            f = lambda k: (min(r[k] for r in q), max(r[k] for r in q))  # noqa: E731
            print("%-3s %3.1f V  iout1 %6.3f..%6.3f uA  iout2 %6.3f..%6.3f  vcm_rb %.4f..%.4f V  vref_rb %.4f..%.4f V"
                  "  I(vdd) %5.1f..%5.1f uA" % ((m, v) + f("i1") + f("i2") + f("vcm") + f("vref") + f("idd")))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else "")
