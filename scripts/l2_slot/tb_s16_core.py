#!/usr/bin/env python3
"""Typical-corner deck of s16_core (session l2-slot): reference netlist against the extracted one.

Around the block, at schematic level (g2-slot v4, claude/g2-slot @ cd9e1fb): the bandgap core `bg_core_pd` (without
SPG, which is in the block), the distribution's bandgap legs (PB0..2 / PBC0..2, PBV / PBCV), RVCM and the bypass
capacitors. Loads: each pad's iref input as its NI diode (nfet_06v0 6/6 nf 5). Controls per mode:
  oa: OA core on, bandgap on (it makes vcm), legs from the OA core (selbg = 0)
  bg: OA core off, legs from the bandgap (selbg = 1)
Measured (.op, typical MOS / res / moscap, 27 C, vdd 3.0 / 3.3 / 5.0 / 5.5 V): iout1, iout2 (into the pads), vcm_rb,
vref_rb, I(vdd).

    python3 scripts/l2_slot/tb_s16_core.py <s16_core netlist> [<label>]  -> table on stdout
"""
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts", "g2slot"))
import simlib  # noqa: E402

V4 = "cd9e1fb"


def show(path):
    return subprocess.run(["git", "-C", ROOT, "show", f"{V4}:{path}"], capture_output=True, text=True,
                          check=True).stdout


def subckt(text, name):
    m = re.search(rf"^\.subckt {name}\b.*?^\.ends.*?$", text, re.M | re.S | re.I)
    return m.group(0)


def rest():
    bg = subckt(show("macros/bg_core_pd/netlist/source/bg_core_pd.spice"), "bg_core_pd")
    bg = "\n".join(l for l in bg.splitlines() if not l.startswith("XSPG"))
    dist = show("macros/bias_dist_pd/netlist/source/bias_dist_pd.spice")
    legs = [l for l in subckt(dist, "bias_dist_pd").splitlines()
            if re.match(r"X(PB\d|PBC\d|PBV|PBCV)\s", l)]
    par = [l for l in subckt(dist, "bias_dist_pd").splitlines() if l.startswith(".param")]
    rb = show("macros/pad_ref_rb/netlist/source/pad_ref_rb.spice")
    rv = [l for l in subckt(rb, "vcm_rb").splitlines() if l.startswith("XRVCM")]
    byp = [l for l in subckt(rb, "bypass_rb").splitlines() if l.startswith("XCB")]
    s = [bg,
         ".subckt dist_bg vdd vss vpg_bg vpc_bg vpcl d0 d1 d2 ivcm"] + par + legs + [".ends dist_bg",
         ".subckt rvcm_byp vss ivcm vcm vref"] + rv + byp + [".ends rvcm_byp"]
    return "\n".join(s) + "\n"


def ports(netlist):
    txt = open(netlist).read()
    m = re.search(r"^\.subckt\s+s16_core\s+(.*?)$((?:\n\+.*$)*)", txt, re.M | re.I)
    line = (m.group(1) + " " + m.group(2).replace("\n+", " ")).split()
    return [p for p in line if "=" not in p]


def deck(netlist, mode, vdd, tran=False):
    hi = f"{vdd}"
    ctl = dict(oa5=hi, oa5_b="0", bg5=hi, bg5_b="0", en5=hi, en5_b="0", selbg="0", selbg_b=hi)
    if mode == "bg":
        ctl.update(oa5="0", oa5_b=hi, selbg=hi, selbg_b="0")
    p = ports(netlist)
    t = simlib.header("typical", temp=27)
    t += f".include {netlist}\n" + rest()
    if tran:            # supply and the high controls ramp together, 0 -> vdd in 1 us
        t += f"Vdd vdd 0 PWL(0 0 1u {vdd})\nVss vss 0 0\n"
        for k, v in ctl.items():
            t += f"V{k} {k} 0 " + (f"PWL(0 0 1u {v})" if v != "0" else "0") + "\n"
    else:
        t += f"Vdd vdd 0 {vdd}\nVss vss 0 0\n"
        for k, v in ctl.items():
            t += f"V{k} {k} 0 {v}\n"
    t += "Xc " + " ".join(p) + " s16_core\n"
    t += "Xb vdd vss vpg_bg vpc_bg bg5 bg5_b bg_core_pd\n"
    t += "Xl vdd vss vpg_bg vpc_bg vpcl d0 d1 d2 ivcm dist_bg\n"
    t += "Xr vss ivcm vcm_rb vref_rb rvcm_byp\n"
    for j in (1, 2):
        t += f"Vi{j} iout{j} p{j} 0\nXn{j} p{j} p{j} vss vss nfet_06v0 W=6u L=6u nf=5\n"
    if tran:
        return t + (".option rshunt=1e12\n.control\ntran 5n 20u\n"
                    "let i1 = i(vi1)\nlet fin = i1[length(i1)-1]\nlet thr = 0.9*fin\n"
                    "meas tran t90 when i1=thr cross=last\n"
                    "let vc = v(vcm_rb)\nlet vthr = 0.9*vc[length(vc)-1]\n"
                    "meas tran tvcm when vc=vthr cross=last\n"
                    "echo MEAS t90 $&t90\necho MEAS tvcm $&tvcm\necho MEAS ifin $&fin\n.endc\n.end\n")
    t += (".option rshunt=1e12\n.control\nop\n"
          "echo MEAS i1 $&i(vi1)\necho MEAS i2 $&i(vi2)\necho MEAS vcm $&v(vcm_rb)\n"
          "echo MEAS vref $&v(vref_rb)\necho MEAS idd $&i(vdd)\n.endc\n.end\n")
    return t


def main(netlist, label):
    rows = []
    for mode in ("oa", "bg"):
        for vdd in (3.0, 3.3, 5.0, 5.5):
            v, out = simlib.run_deck(deck(os.path.abspath(netlist), mode, vdd))
            if "i1" not in v:
                print(out[-2000:])
                raise SystemExit(f"no result for {mode} {vdd}")
            rows.append((mode, vdd, v["i1"] * 1e6, v["i2"] * 1e6, v["vcm"], v["vref"], -v["idd"] * 1e6))
    tr = []
    for mode in ("oa", "bg"):
        for vdd in (3.0, 5.5):
            v, out = simlib.run_deck(deck(os.path.abspath(netlist), mode, vdd, tran=True))
            tr.append((mode, vdd, v.get("t90", float("nan")) * 1e6, v.get("tvcm", float("nan")) * 1e6,
                       v.get("ifin", float("nan")) * 1e6))
    print(f"# {label}: {netlist}")
    print("mode  vdd   iout1/uA iout2/uA vcm_rb/V vref_rb/V I(vdd)/uA")
    for r in rows:
        print("%-4s %4.1f  %8.3f %8.3f %8.4f %8.4f %9.2f" % r)
    print("start-up, supply and controls ramp 0 -> vdd in 1 us: time to 90 % of the final value")
    print("mode  vdd   iout1 t90/us  vcm_rb t90/us  iout1 at 20 us/uA")
    for r in tr:
        print("%-4s %4.1f  %12.3f  %13.3f  %17.3f" % r)
    return rows


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else os.path.basename(sys.argv[1]))
