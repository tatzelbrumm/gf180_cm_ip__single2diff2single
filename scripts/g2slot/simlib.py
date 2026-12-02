"""Small ngspice driver for the g2-slot schematic checks (gf180mcuD, sm141064.ngspice).

run_deck(body, corner, rescorner, temp, measures) writes a deck with the PDK libraries for the joint corner,
runs ngspice -b, and returns the values printed by `echo MEAS name value` lines of the control block.
Corners are applied jointly (MOS corner + resistor corner + moscap corner) to every block in the deck.
"""
import os, re, subprocess, tempfile, itertools

PDK = os.environ.get("PDK_ROOT", "/foss/pdks") + "/gf180mcuD/libs.tech/ngspice"
MOS_CORNERS = ["typical", "ff", "ss", "fs", "sf"]
RES_FOR = {"typical": "res_typical", "ff": "res_ff", "ss": "res_ss", "fs": "res_typical", "sf": "res_typical"}
CAP_FOR = {"typical": "moscap_typical", "ff": "moscap_ff", "ss": "moscap_ss", "fs": "moscap_typical",
           "sf": "moscap_typical"}
TEMPS = [-40, 27, 125]
VDDS = [3.0, 3.3, 5.0, 5.5]


def header(corner="typical", res=None, cap=None, temp=27, mc=False):
    res = res or RES_FOR[corner]
    cap = cap or CAP_FOR[corner]
    s = ["* g2-slot deck (title line)", f".include {PDK}/design.ngspice"]
    if mc:
        s.append(".param sw_stat_mismatch=1")
    s += [f".lib {PDK}/sm141064.ngspice {corner}",
          f".lib {PDK}/sm141064.ngspice {res}",
          f".lib {PDK}/sm141064.ngspice {cap}",
          f".lib {PDK}/sm141064.ngspice bjt_typical",
          f".lib {PDK}/sm141064.ngspice diode_typical",
          f".temp {temp}",
          ".option savecurrents=0 klu"]
    return "\n".join(s) + "\n"


def run_deck(text, timeout=int(os.environ.get("G2_TIMEOUT", "600")), keep=None):
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, "deck.spice")
        open(p, "w").write(text)
        r = subprocess.run(["ngspice", "-b", p], capture_output=True, text=True, timeout=timeout, cwd=d)
        out = r.stdout + r.stderr
        if keep:
            open(keep, "w").write(text + "\n\n*** OUTPUT ***\n" + out)
    vals = {}
    for m in re.finditer(r"^MEAS\s+(\S+)\s+(\S+)", out, re.M):
        try:
            vals[m.group(1)] = float(m.group(2))
        except ValueError:
            vals[m.group(1)] = float("nan")
    for m in re.finditer(r"^(\w+)\s+=\s+([-+0-9.eE]+)", out, re.M):
        vals.setdefault(m.group(1).lower(), float(m.group(2)))
    return vals, out


def joint_corners(mos=MOS_CORNERS, temps=TEMPS, vdds=VDDS):
    return list(itertools.product(mos, temps, vdds))
