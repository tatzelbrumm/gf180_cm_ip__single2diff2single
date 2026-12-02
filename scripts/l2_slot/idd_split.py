#!/usr/bin/env python3
"""Supply current of the slot's analog circuits split by block (session l2-slot), typical, 27 C.

Same deck as tb_s16_core.py (s16_core's reference netlist with the v4 bandgap group around it; at DC the extracted
netlist gives the same values, tb_extracted.txt), but every device's vdd terminal is moved to a per-block supply net,
each fed from vdd through its own 0 V source:
  oa    oa_core_pd (incl. start-up MS1A/B, SVPG and the mirror's dummies)
  dist  bias_dist_pd output legs: OA legs PO / POC / PS (in s16_core) and bandgap legs PB0..2 / PBC0..2 (s16_bg), with
        TSN / TSP / SPU; carries the three 5 uA outputs (iout0 into the replica tree, iout1 / iout2 into the pads)
  rb    pad_ref_rb: bias tree, OTA, vref follower (the 5 uA it gets from iout0 is counted in dist)
  vcml  the vcm leg PBV / PBCV of the bandgap mirror (its current flows into RVCM: the vcm generator)
  bg    bg_core_pd (incl. SPG)
    python3 scripts/l2_slot/idd_split.py  -> table on stdout
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import s16_core_ref as REF  # noqa: E402
import tb_s16_core as TB  # noqa: E402
import simlib  # noqa: E402  (scripts/g2slot, put on the path by tb_s16_core)

OA = {"P0", "P0C", "P8", "P8C", "P2", "P2C", "M11", "M10", "MC10", "MCS", "MCL", "MS1A", "MS1B", "MS2", "MS3", "SVPG",
      "SKS", "DOAE", "DOAP0", "DNPR", "DTRI"}
DIST = {"PO0", "POC0", "PS0", "PO1", "POC1", "PS1", "PO2", "POC2", "PS2", "TSN", "TSP", "SPU"}
BG = {"SPG"}
BLOCKS = ["oa", "dist", "rb", "vcml", "bg"]


def block(name):
    return "oa" if name in OA else "dist" if name in DIST else "bg" if name in BG else "rb"


def core_split(path):
    with open(path, "w") as f:
        f.write(f".subckt s16_core_split vdd_oa vdd_dist vdd_rb vdd_bg {' '.join(p for p in REF.PORTS if p != 'vdd')}\n")
        for n, d, g, s, b, m, w, l, nf in REF.DEV:
            v = "vdd_" + block(n)
            t = [v if x == "vdd" else x for x in (d, g, s, b)]
            f.write(f"X{n} {' '.join(t)} {m} W={w:g}u L={l:g}u nf={nf}\n")
        for n, a, b, m, w, l in REF.CAPS:
            f.write(f"X{n} {a} {b} {m} c_width={w:g}u c_length={l:g}u\n")
        f.write(".ends\n")


def rest_split():
    """tb_s16_core.rest() with the bandgap legs on vdd_dist and the vcm leg on vdd_vcml."""
    txt = TB.rest()
    out = []
    for line in txt.splitlines():
        if line.startswith(".subckt dist_bg"):
            line = ".subckt dist_bg vdd vss vpg_bg vpc_bg vpcl d0 d1 d2 ivcm vdd_vcml"
        m = re.match(r"X(PBV|PBCV)\s", line)
        if m:
            line = re.sub(r"\bvdd\b", "vdd_vcml", line)
        out.append(line)
    return "\n".join(out) + "\n"


def deck(mode, vdd, core):
    hi = f"{vdd}"
    ctl = dict(oa5=hi, oa5_b="0", bg5=hi, bg5_b="0", en5=hi, en5_b="0", selbg="0", selbg_b=hi)
    if mode == "bg":
        ctl.update(oa5="0", oa5_b=hi, selbg=hi, selbg_b="0")
    t = simlib.header("typical", temp=27)
    t += f".include {core}\n" + rest_split()
    t += f"Vdd vdd 0 {vdd}\nVss vss 0 0\n"
    for b in ("oa", "dist", "rb", "bg", "vcml", "bgc"):
        t += f"V_{b} vdd vdd_{b} 0\n"
    for k, v in ctl.items():
        t += f"V{k} {k} 0 {v}\n"
    t += "Xc vdd_oa vdd_dist vdd_rb vdd_bg " + " ".join(p for p in REF.PORTS if p != "vdd") + " s16_core_split\n"
    t += "Xb vdd_bgc vss vpg_bg vpc_bg bg5 bg5_b bg_core_pd\n"
    t += "Xl vdd_dist vss vpg_bg vpc_bg vpcl d0 d1 d2 ivcm vdd_vcml dist_bg\n"
    t += "Xr vss ivcm vcm_rb vref_rb rvcm_byp\n"
    for j in (1, 2):
        t += f"Vi{j} iout{j} p{j} 0\nXn{j} p{j} p{j} vss vss nfet_06v0 W=6u L=6u nf=5\n"
    t += ".option rshunt=1e12\n.control\nop\n"
    for b in ("oa", "dist", "rb", "bg", "vcml", "bgc"):
        t += f"echo MEAS {b} $&i(v_{b})\n"
    t += "echo MEAS idd $&i(vdd)\n.endc\n.end\n"
    return t


def main():
    core = os.path.join(os.environ.get("TMPDIR", "/tmp"), "s16_core_split.spice")
    core_split(core)
    print("typical, 27 C; uA drawn from vdd (vdd_5v0). dist includes the 5 uA legs into the replica tree and the 2 pads;")
    print("bg = bg_core_pd incl. SPG; vcml = the vcm leg into RVCM; total = I(vdd)")
    print("mode  vdd     oa_core  dist(3 legs)  pad_ref_rb  vcm_leg  bg_core   total   (pads take iout1+iout2)")
    for mode in ("oa", "bg"):
        for vdd in (3.0, 3.3, 5.0, 5.5):
            v, out = simlib.run_deck(deck(mode, vdd, core))
            if "idd" not in v:
                print(out[-1500:])
                raise SystemExit("no result")
            u = {k: v[k] * 1e6 for k in v}
            bgc = u["bg"] + u["bgc"]
            print("%-4s %4.1f  %9.2f %12.2f %11.2f %8.2f %8.2f %8.2f" % (
                mode, vdd, u["oa"], u["dist"], u["rb"], u["vcml"], bgc, -u["idd"]))


if __name__ == "__main__":
    main()
