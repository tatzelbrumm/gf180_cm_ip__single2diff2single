#!/usr/bin/env python3
"""Power-down cases of slot 16 with the pads (one deck, three cases; no design change).

Question (owner, via the coordinator): can slot 16 be powered down although it connects to the pads?
The harness switches the slot's vdd_5v0 and vdd_3v3 (power_stage / power_stage3v3, register 0x51 bits 1, 2);
the pad ring DVDD and the pads' VDD stay on.

One deck template (DECK below), one transient per case point:
  DUT     x1 slot_16 from the CACE schematic netlist (macros/slot_16/verification/cace/netlist/schematic/slot_16.spice),
          pads XP0 / XP1 and linear MOS caps from the slot_16 CACE templates (as the slot_16 CACE deck).
  Supply  each slot rail is fed through a switch S5 / S3 (model `harness_sw`, ron 1 Ohm) from a source V5s / V3s.
          "0V"    : switch closed, source at 0 V          -> current into the dead rail = I(V5s) / I(V3s)
          "float" : switch open, roff 100 MOhm to a 0 V source -> the rail voltage shows any back-powering
          (100 MOhm stands for the harness power switch when off; its real off leakage is not modelled.)
  Digital enable and dig_in come from the harness, which stays powered: driven at 3.3 V (Vddd) as listed per case.
  Pads    input pad (s16_an[0]) driven through Rpi 1 kOhm from Vpi; output pad (s16_an[1]) through Rpo 1 kOhm from Vpo.
  Buses   analog_bus0..3 each 100 MOhm to ground (a high-impedance observer).
  vbias   the harness vbias line: 1.0 V through 1 Ohm (as the slot_16 CACE deck), or open (case 1 only, 1 TOhm).

case 1  both slot rails off ("0V" and "float"); ring 3.0 / 5.0 / 5.5 V; both pads driven at 0 V, 1 V, ring;
        dig_in = OA code (enable 1, d20 1); tt 27 C, ff 125 C.
case 2  vdd_3v3 off (both models), vdd_5v0 on (5.5 V, ramp 5 us), ring 5.5 V; enable 0 / 1 (enable 1 with the OA code);
        input pad 1 V through 1 kOhm, output pad 1 kOhm to 0 V; tt 27, ff -40, ff 125, ss 125, sf -40.
case 3  vdd_5v0 ramped (1 us, 100 us) with vdd_3v3 open ("float"), then vdd_3v3 switched on (ramp 5 us, 20 us after
        vdd_5v0 is up); enable 0 / 1 as case 2; same corners as case 2.

Usage:  pd_cases.py [--jobs N] [--only case1|case2|case3]
Writes  macros/slot_16/verification/power_down/{runs/,cases.csv,README.md}
"""
import argparse, csv, hashlib, itertools, os, re, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.dirname(__file__))
from simlib import PDK, RES_FOR, CAP_FOR  # noqa: E402

CACE = f"{ROOT}/macros/slot_16/verification/cace"
DUT = f"{CACE}/netlist/schematic/slot_16.spice"
OUT = f"{ROOT}/macros/slot_16/verification/power_down"
STD = os.environ.get("PDK_ROOT", "/foss/pdks") + \
    "/gf180mcuD/libs.ref/gf180mcu_as_sc_mcu7t3v3/spice/gf180mcu_as_sc_mcu7t3v3.spice"
CORNER = {"tt": "typical", "ff": "ff", "ss": "ss", "sf": "sf"}

DECK = """* slot_16 power-down case {name}
x1 vdd_3v3 0 vdd_5v0 0 enable d0 d1 d2 d3 d4 d5 d6 bus0 bus1 bus2 bus3 outp outn vcm vref vbp_in sx sy en_hvd
+ vfb vabp na vcn2 nb vabn do0 do1 do2 do3 do4 do5 do6 do7 do8 do9 do10 do11 sxc syc d7 d8 d9 d10 d11 d12 d13 d14
+ d15 d16 d17 d18 d19 d20 d21 d22 d23 ib0 ib1 vb slot_16
XP0 ring 0 vddd 0 padin outn outp vref vbp_in vcm sx sy sxc syc gf180mcu_IOPadSingle2Diff
XP1 ring 0 vddd 0 padout en_hvd vfb vabp na vcn2 nb vabn gf180mcu_IOPadDiff2Single
Vring ring 0 {ring}
Vddd vddd 0 3.3
Vpi pis 0 {vpi}
Rpi pis padin 1k
Vpo pos 0 {vpo}
Rpo pos padout 1k
* slot rails behind the harness power switches
V5s s5 0 {v5src}
S5 s5 vdd_5v0 c5 0 harness_sw
Vc5 c5 0 {c5}
V3s s3 0 {v3src}
S3 s3 vdd_3v3 c3 0 harness_sw
Vc3 c3 0 {c3}
.model harness_sw sw vt=0.5 vh=0.1 ron=1 roff=100Meg
* harness-driven digital inputs (harness powered)
Ven enable 0 {ven}
{dig}
Ib0 ib0 0 0
Ib1 ib1 0 0
Vvb vbs 0 1.0
Rvb vbs vb {rvb}
Rb0 bus0 0 100Meg
Rb1 bus1 0 100Meg
Rb2 bus2 0 100Meg
Rb3 bus3 0 100Meg
.include {cace}/templates/caps_lin.spice
.include {pdk}/design.ngspice
.lib {pdk}/sm141064.ngspice {mos}
.lib {pdk}/sm141064.ngspice {res}
.lib {pdk}/sm141064.ngspice {cap}
.lib {pdk}/sm141064.ngspice bjt_typical
.lib {pdk}/sm141064.ngspice diode_typical
.include {std}
.include {cace}/templates/pad_parts.spice
.include {dut}
.temp {temp}
.option savecurrents=0 rshunt=1e12
.control
tran {tstep} {tend} 0 {tmax}
{meas}
.endc
.end
"""

# quantity -> ngspice expression (sign: current INTO the DUT / pad is positive)
AVG = {
    "i5": "-i(V5s)", "i3": "-i(V3s)", "iring": "-i(Vring)", "iddd": "-i(Vddd)",
    "ipad_in": "-i(Vpi)", "ipad_out": "-i(Vpo)", "ivbias": "-i(Vvb)",
    "v5": "v(vdd_5v0)", "v3": "v(vdd_3v3)", "en_hvd": "v(en_hvd)", "ring_m_vbp": "v(ring)-v(vbp_in)",
    "en_s2d": "v(x1.en_s2d)", "en_d2s": "v(x1.en_d2s)",
    "bus0": "v(bus0)", "bus1": "v(bus1)", "bus2": "v(bus2)", "bus3": "v(bus3)",
}
MAXW = {"pk_i5": "-i(V5s)", "pk_en_hvd": "v(en_hvd)", "pk_ring_m_vbp": "v(ring)-v(vbp_in)",
        "pk_en_s2d": "v(x1.en_s2d)", "pk_en_d2s": "v(x1.en_d2s)", "pk_i3": "-i(V3s)"}
PRE = {"pre_i5": "-i(V5s)"}
MAX2 = {"up_ring_m_vbp": "v(ring)-v(vbp_in)", "up_en_hvd": "v(en_hvd)"}  # case 3: from vdd_5v0 up + 5 us to vdd_3v3 on


def dig_lines(ben, code_on):
    """OA code: only d20 (key) set; enable 0 keeps the code word but disables."""
    bits = [0] * 24
    if code_on:
        bits[20] = 1
    return "\n".join(f"Vd{i} d{i} 0 {3.3 * b:g}" for i, b in enumerate(bits))


def meas_block(name, w_avg, w_max=None, w_pre=None, w_up=None):
    """let-vectors for every expression (meas takes vectors only), then one MEAS line per value on stdout."""
    m, keys, lets = [], [], {}
    for grp, win, kind in ((AVG, w_avg, "avg"), (MAXW if w_max else {}, w_max, "max"), (PRE if w_pre else {}, w_pre, "avg"),
                            (MAX2 if w_up else {}, w_up, "max")):
        for k, e in grp.items():
            q = lets.setdefault(e, f"q{len(lets)}")
            m.append(f"meas tran {k} {kind} {q} from={win[0]:g} to={win[1]:g}")
            keys.append(k)
    head = [f"let {q} = {e}" for e, q in lets.items()]
    return "\n".join(head + m + [f"echo MEAS {k} $&{k}" for k in keys]), keys


def points():
    P = []
    # case 1
    for model, (cn, temp), ring, drv, vb in itertools.product(
            ["0V", "float"], [("tt", 27), ("ff", 125)], [3.0, 5.0, 5.5], ["0", "1", "ring"], ["1V", "open"]):
        v = {"0": 0.0, "1": 1.0, "ring": ring}[drv]
        P.append(dict(case=1, model=model, vb=vb, rvb="1" if vb == "1V" else "1e12", corner=cn, temp=temp, ring=ring, drive=drv, ven=3.3, code=1,
                      vpi=v, vpo=v, v5src="0", v3src="0", c5="1" if model == "0V" else "0",
                      c3="1" if model == "0V" else "0", tend=20e-6, w_avg=(15e-6, 20e-6)))
    C23 = [("tt", 27), ("ff", -40), ("ff", 125), ("ss", 125), ("sf", -40)]
    # case 2
    for model, (cn, temp), en in itertools.product(["0V", "float"], C23, [0, 1]):
        P.append(dict(case=2, model=model, corner=cn, temp=temp, ring=5.5, drive="in 1V / out 0V",
                      ven=3.3 * en, code=1, vpi=1.0, vpo=0.0, v5src="PWL(0 0 5u 5.5)", v3src="0",
                      c5="1", c3="1" if model == "0V" else "0", tend=60e-6, w_avg=(50e-6, 60e-6)))
    # case 3
    for tr, (cn, temp), en in itertools.product([1e-6, 100e-6], C23, [0, 1]):
        t0 = 10e-6
        t3 = t0 + tr + 20e-6
        tend = t3 + 60e-6
        P.append(dict(case=3, model="float", corner=cn, temp=temp, ring=5.5, drive="in 1V / out 0V",
                      ven=3.3 * en, code=1, vpi=1.0, vpo=0.0, tr=tr, t3=t3,
                      v5src=f"PWL(0 0 {t0:g} 0 {t0 + tr:g} 5.5)", v3src=f"PWL(0 0 {t3:g} 0 {t3 + 5e-6:g} 3.3)",
                      c5="1", c3=f"PWL(0 0 {t3:g} 0 {t3 + 1e-9:g} 1)", tend=tend, w_avg=(tend - 10e-6, tend),
                      w_max=(0, t3), w_pre=(t3 - 10e-6, t3), w_up=(t0 + tr + 5e-6, t3)))
    for p in P:
        en = "en1" if p["ven"] else "en0"
        p.setdefault("vb", "1V")
        p.setdefault("rvb", "1")
        tag = {1: f"{p['model']}_r{p['ring']:g}_d{p['drive']}_vb{p['vb']}", 2: f"{p['model']}_{en}",
               3: f"tr{p.get('tr', 0) * 1e6:g}u_{en}"}[p["case"]]
        p["name"] = f"c{p['case']}_{tag}_{p['corner']}_{p['temp']}".replace("-", "m").replace(" ", "")
    return P


def write_deck(p, rdir):
    mos = CORNER[p["corner"]]
    meas, keys = meas_block(p["name"], p["w_avg"], p.get("w_max"), p.get("w_pre"), p.get("w_up"))
    tmax = 0.2e-6
    deck = DECK.format(name=p["name"], ring=p["ring"], vpi=p["vpi"], vpo=p["vpo"], v5src=p["v5src"],
                       v3src=p["v3src"], c5=p["c5"], c3=p["c3"], ven=p["ven"], dig=dig_lines(p["ven"], p["code"]),
                       cace=CACE, pdk=PDK, mos=mos, res=RES_FOR[mos], cap=CAP_FOR[mos], std=STD, dut=DUT,
                       rvb=p["rvb"], temp=p["temp"], tstep=0.5e-6, tend=p["tend"], tmax=tmax, meas=meas)
    path = f"{rdir}/{p['name']}.spice"
    open(path, "w").write(deck)
    return path, keys


def run(p, rdir):
    path, keys = write_deck(p, rdir)
    t = time.time()
    r = subprocess.run(["ngspice", "-b", os.path.basename(path)], cwd=rdir, capture_output=True, text=True,
                       timeout=3600)
    open(f"{rdir}/{p['name']}.log", "w").write(r.stdout + r.stderr)
    vals = {}
    for m in re.finditer(r"^MEAS (\w+) (\S+)$", r.stdout, re.M):
        try:
            vals[m.group(1)] = float(m.group(2))
        except ValueError:
            pass
    miss = [k for k in keys if k not in vals]
    if miss:
        vals["error"] = "missing " + " ".join(miss)
    vals["sec"] = round(time.time() - t, 1)
    return p, vals


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--only", default="")
    ap.add_argument("--first", type=int, default=0)
    a = ap.parse_args()
    rdir = f"{OUT}/runs"
    os.makedirs(rdir, exist_ok=True)
    P = [p for p in points() if not a.only or f"case{p['case']}" == a.only]
    if a.first:
        P = P[:a.first]
    res = []
    with ThreadPoolExecutor(a.jobs) as ex:
        for p, v in ex.map(lambda q: run(q, rdir), P):
            print(p["name"], v.get("sec"), "ERR" if "error" in v else "", flush=True)
            res.append((p, v))
    cols = ["name", "case", "model", "corner", "temp", "ring", "drive", "vb", "ven"] + list(AVG) + list(MAXW) + \
        list(PRE) + list(MAX2) + ["sec", "error"]
    fn = f"{OUT}/cases{'_' + a.only if a.only else ''}.csv"
    with open(fn, "w", newline="") as f:
        w = csv.DictWriter(f, cols, extrasaction="ignore")
        w.writeheader()
        for p, v in res:
            w.writerow({**{k: p.get(k) for k in cols[:9]}, **v})
    print("wrote", fn, "dut md5", hashlib.md5(open(DUT, "rb").read()).hexdigest())


if __name__ == "__main__":
    main()
