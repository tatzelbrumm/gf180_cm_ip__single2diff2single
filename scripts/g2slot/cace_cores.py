"""CACE decks of oa_core_pd and bg_core_pd (owner 13 Dec, via the coordinator: the cores as full macros). The templates are
the existing block testbenches (macros/<core>/testbenches/xschem/<core>_tb.sch, drawn by block_tb.py), the drawing
unchanged; only the model block (CACE corners) and the measurement block (one per case: on, off, startup) differ.
Limits (owner 13 Dec, Q1 option (b)): the proposed rows of the testbench results become limits (disabled supply current
<= 10 nA; OA disabled vdd - vpg <= 50 mV) plus start-up (<= 2 us to 90 % after the 1 us ramp); the regression bands are
reported only ("any"), the band in the description. Corners (Q2 option (b)): bg_core_pd MOS x R independent (5 x 3 x 3 T x
4 supplies = 180 per case); oa_core_pd has no resistor: MOS x T x supplies (60 per case). MOS-cap, BJT, diode typical.
Usage: python3 scripts/g2slot/cace_cores.py [--check]
       python3 scripts/g2slot/cace_cores.py --table <core> <CACE RUN dir> <out dir>"""
import csv, glob, json, os, re, shutil, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
CORES = ("oa_core_pd", "bg_core_pd")
SRC = {"oa_core_pd": "macros/oa_core_pd/testbenches/xschem/results/oa_core_pd_tb_all.md",
       "bg_core_pd": "macros/bg_core_pd/testbenches/xschem/results/bg_core_pd_tb_all.md"}
MEAS = {   # case: (ngspice let lines, output variables in order)
    "oa_core_pd": {"on": ({"Iunit": "i(Vrd)", "Idut": "-i(Vvdd5) - i(Vrd)", "Vpg": "v(vpg)", "Vpc": "v(vpc)"}),
                   "off": ({"Idut": "-i(Vvdd5) - i(Vrd)", "Vgap": "v(vdd5) - v(vpg)"}),
                   "startup": "i(Vrd)"},
    "bg_core_pd": {"on": ({"VIR": "v(rd)", "Idut": "-i(Vvdd5)", "Vcas": "v(vpg) - v(vpc)"}),
                   "off": ({"Idut": "-i(Vvdd5)"}),
                   "startup": "v(rd)"}}


def tpl(core, case):
    s = open(f"{ROOT}/macros/{core}/testbenches/xschem/{core}_tb.sch").read()
    model = ("* gf180mcuD: MOS corner and resistor corner (CACE conditions corner_mos, corner_r); MOS-cap, BJT, diode typical\n"
             ".include CACE\\{PDK_ROOT\\}/CACE\\{PDK\\}/libs.tech/ngspice/design.ngspice\n"
             ".lib CACE\\{PDK_ROOT\\}/CACE\\{PDK\\}/libs.tech/ngspice/sm141064.ngspice CACE\\{corner_mos=typical\\}\n"
             ".lib CACE\\{PDK_ROOT\\}/CACE\\{PDK\\}/libs.tech/ngspice/sm141064.ngspice res_CACE\\{corner_r=typical\\}\n"
             ".lib CACE\\{PDK_ROOT\\}/CACE\\{PDK\\}/libs.tech/ngspice/sm141064.ngspice moscap_typical\n"
             ".lib CACE\\{PDK_ROOT\\}/CACE\\{PDK\\}/libs.tech/ngspice/sm141064.ngspice bjt_typical\n"
             ".lib CACE\\{PDK_ROOT\\}/CACE\\{PDK\\}/libs.tech/ngspice/sm141064.ngspice diode_typical\n"
             ".temp CACE\\{temp=27\\}")
    s, k = re.subn(r'\{name=MODEL\nonly_toplevel=true\nformat="tcleval\( @value \)"\nvalue="\n.*?\n"\}',
                   lambda m: '{name=MODEL\nonly_toplevel=true\nvalue="\n' + model + '\n"}', s, flags=re.S)
    assert k == 1, (core, "MODEL")
    p = {"on": "en_v=\\{vdd\\} en0=\\{en_v\\} enb_v=0 vdd0=\\{vdd\\}", "off": "en_v=0 en0=0 enb_v=\\{vdd\\} vdd0=\\{vdd\\}",
         "startup": "en_v=\\{vdd\\} en0=0 enb_v=0 vdd0=0"}[case]
    head = f".include CACE\\{{DUT_path\\}}\n.param vdd=CACE\\{{vdd=3.3\\}} tr=1u {p}\n.option klu\n.control\n"
    out = "CACE\\{filename\\}_CACE\\{N\\}.data"
    if case == "startup":
        e = MEAS[core]["startup"]
        body = (f"* as block_tb.py: supply and enable ramp 0 -> vdd in tr = 1 us; 90 % of the value at 8 us, after the ramp\n"
                f"tran 10n 8u 0 20n\nmeas tran a_fin find {e} at=7.9u\nlet l90 = 0.9*a_fin\nmeas tran a_t90 when {e}=$&l90 cross=1\n"
                f"let T90 = a_t90 - 1e-6\nlet Fin = a_fin\necho $&T90 $&Fin > {out}\n")
    else:
        lets = MEAS[core][case]
        body = "op\n* SI units; CACE scales to the deck's units\n" + "".join(f"let {k} = {v}\n" for k, v in lets.items()) + \
               "echo " + " ".join(f"$&{k}" for k in lets) + f" > {out}\n"
    ng = head + body + ".endc"
    s, k = re.subn(r'\{name=NGSPICE\nonly_toplevel=true\nvalue=".*?\.endc"\}', lambda m: '{name=NGSPICE\nonly_toplevel=true\nvalue="' + ng + '"}', s, flags=re.S)
    assert k == 1, (core, "NGSPICE")
    s = s.replace("T {", f"T {{CACE template ({case}) written by scripts/g2slot/cace_cores.py from {core}_tb.sch (drawing unchanged).}} 160 -1700 0 0 0.4 0.4 {{}}\nT {{", 1)
    return s


def res(name, disp, desc, unit, lo="any", hi="any"):
    q = lambda t: '"' + t.replace('"', "'") + '"'
    return (f"      {name}:\n        display: {q(disp)}\n        description: {q(desc)}\n        unit: {unit}\n"
            f"        minimum: {{value: {lo}}}\n        typical: {{value: any}}\n        maximum: {{value: {hi}}}")


def deck(core):
    src = SRC[core]
    oa = core == "oa_core_pd"
    rcond = "      corner_r:\n        typical: typical" if oa else "      corner_r:\n        enumerate: [typical, ff, ss]"
    cond = (f"    conditions:\n      vdd:\n        enumerate: [3.0, 3.3, 5.0, 5.5]\n      corner_mos:\n        enumerate: [typical, ff, ss, sf, fs]\n"
            f"{rcond}\n      temp:\n        enumerate: [-40, 27, 125]")
    tool = lambda case, var: (f"    tool:\n      ngspice:\n        template: {core}_tb_{case}.sch\n        format: ascii\n        suffix: .data\n"
                              f"        variables: [{', '.join(var)}]")
    if oa:
        on = [res("Iunit", "unit current", f"copy of P0 / P0C into 2.0 V (a bias_dist_pd leg copies 20 x); regression band 0.195 .. 0.317 uA, "
                  f"typical 27 C 3.3 V 0.2440 uA +- 5 %, supply 3.0 -> 5.5 V within +- 2.5 % (reported only, owner 13 Dec; {src})", "uA"),
              res("Idut", "core supply current", "reported", "uA"), res("Vpg", "vpg", "reported", "V"), res("Vpc", "vpc", "reported", "V")]
        onv = ["Iunit", "Idut", "Vpg", "Vpc"]
        off = [res("Idut", "disabled supply current", f"proposed limit (OA-P1, {src}; owner 13 Dec)", "nA", "any", 10),
               res("Vgap", "disabled vdd - vpg", f"SVPG holds the mirror off; proposed limit (OA-P2, {src}; owner 13 Dec)", "mV", "any", 50)]
        offv = ["Idut", "Vgap"]
        what = "unit current"
    else:
        on = [res("VIR", "I x R_unit", f"BG leg (PB / PBC 1 : 1) into the pads' unit resistor (4 x ppolyf 1 x 36.3 um); regression band "
                  f"0.73 .. 0.83 V, temperature -2 .. +1.5 %, supply 3.0 -> 5.5 V within +- 5 % (reported only, owner 13 Dec; {src})", "V"),
              res("Idut", "core supply current", "reported", "uA"), res("Vcas", "vpg - vpc", "reported", "V")]
        onv = ["VIR", "Idut", "Vcas"]
        off = [res("Idut", "disabled supply current", f"proposed limit (BG-P1, {src}; owner 13 Dec)", "nA", "any", 10)]
        offv = ["Idut"]
        what = "I x R_unit"
    su = [res("T90", "start-up", f"90 % of the final {what} after the end of the 1 us ramp; limit (OA-R4 / BG-R4 band, owner 13 Dec; {src})", "us", "any", 2),
          res("Fin", f"final {what} (8 us)", "reported", "uA" if oa else "V")]
    n = 60 if oa else 180
    params = [f"  on_params:\n    description: \"enabled, DC operating point ({n} runs)\"\n    spec:\n" + "\n".join(on) + "\n" + tool("on", onv) + "\n" + cond,
              f"  off_params:\n    description: \"disabled (en 0), DC operating point ({n} runs)\"\n    spec:\n" + "\n".join(off) + "\n" + tool("off", offv) + "\n" + cond,
              f"  startup_params:\n    description: \"start-up transient: supply and enable ramp 0 -> vdd in 1 us ({n} runs)\"\n    spec:\n" + "\n".join(su) + "\n" + tool("startup", ["T90", "Fin"]) + "\n" + cond]
    title = "Oguey-Aebischer current reference core (5 uA units), 6 V devices" if oa else "Bandgap current reference core, 6 V devices, ppolyf_u_1k resistors"
    pins = (["vdd", "Supply (vdd_5v0)", "power", "inout"], ["vss", "Ground", "ground", "inout"], ["vpg", "PMOS mirror gate line", "signal", "output"],
            ["vpc", "PMOS cascode gate line", "signal", "output"], ["en", "Enable, 5 V level", "digital", "input"], ["en_b", "Enable complement", "digital", "input"])
    return (f"""# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
#--------------------------------------------------------------
# CACE deck {core} (g2-slot, 13 Dec 2026): the core as a full macro (owner 13 Dec, via the coordinator).
# Written by scripts/g2slot/cace_cores.py; templates = the block testbench {core}_tb.sch (drawing unchanged) with CACE
# model and measurement blocks. Limits (owner 13 Dec, Q1 (b)): disabled current <= 10 nA{', disabled vdd - vpg <= 50 mV' if oa else ''},
# start-up <= 2 us; regression bands reported only. Corners (Q2): {'MOS x T x V (no resistor in the core)' if oa else 'MOS x R independent x T x V'}.
# Sources: {src} (the testbench's all-corner run).
#--------------------------------------------------------------

name: {core}
description: {title}
PDK: gf180mcuD
cace_format: 5.2

authorship:
  designer: Christoph Maier
  creation_date: December 13, 2026
  license: Apache-2.0

paths:
  root: ../..
  schematic: schematic/xschem
  netlist: verification/cace/netlist
  templates: verification/cace/templates
  documentation: verification/cace/_docs
  runs: verification/cace/runs

pins:
""" + "".join(f"  {a}:\n    description: {b}\n    type: {c}\n    direction: {d}\n" for a, b, c, d in pins) + """
default_conditions:
  vdd:
    description: Supply (vdd_5v0)
    display: vdd
    unit: V
    typical: 3.3
  corner_mos:
    description: MOS corner
    display: Corner MOS
    typical: typical
  corner_r:
    description: Resistor corner, independent of the MOS corner
    display: Corner R
    typical: typical
  temp:
    description: Temperature
    display: Temperature
    unit: °C
    typical: 27

parameters:
""" + "\n".join(params) + "\n")


def files():
    f = {}
    for c in CORES:
        d = f"{ROOT}/macros/{c}/verification/cace"
        for case in ("on", "off", "startup"):
            f[f"{d}/templates/{c}_tb_{case}.sch"] = tpl(c, case)
        f[f"{d}/{c}.yaml"] = deck(c)
    return f


def table(core, run, out):
    """cases.csv with pass / fail by the deck's limits; derived regression figures (cross-run) into derived.json"""
    import yaml
    dk = yaml.safe_load(open(f"{ROOT}/macros/{core}/verification/cace/{core}.yaml"))
    sc = {"V": 1, "uA": 1e6, "nA": 1e9, "mV": 1e3, "us": 1e6}
    rows, summ = [], []
    for pn, par in dk["parameters"].items():
        var = par["tool"]["ngspice"]["variables"]; nr = nf = 0
        for d in sorted(glob.glob(f"{run}/parameters/{pn}/run_*")):
            c = yaml.safe_load(open(f"{d}/conditions.yaml")); dat = glob.glob(f"{d}/*.data")
            v = open(dat[0]).read().split() if dat else []
            r = {"param": pn, **{k: c[k] for k in ("corner_mos", "corner_r", "temp", "vdd")}}
            fails = [] if v else ["NO RESULT"]
            for name, x in zip(var, v):
                sp = par["spec"][name]; x = float(x) * sc[sp["unit"]]; r[name] = round(x, 6)
                lo, hi = sp["minimum"]["value"], sp["maximum"]["value"]
                if (lo != "any" and x < float(lo)) or (hi != "any" and x > float(hi)):
                    fails.append(f"{name} {x:.4g}")
            r["result"] = "FAIL: " + "; ".join(fails) if fails else "pass"
            rows.append(r); nr += 1; nf += bool(fails)
        summ.append((pn, nr, nr - nf, nf))
    os.makedirs(out, exist_ok=True)
    keys = ["param", "corner_mos", "corner_r", "temp", "vdd"] + sorted({k for r in rows for k in r} - {"param", "corner_mos", "corner_r", "temp", "vdd", "result"}) + ["result"]
    with open(f"{out}/cases.csv", "w", newline="") as f:
        w = csv.DictWriter(f, keys); w.writeheader(); w.writerows(rows)
    shutil.copy(f"{run}/summary.md", f"{out}/cace_summary.md")
    on = {(r["corner_mos"], r["corner_r"], float(r["temp"]), float(r["vdd"])): r for r in rows if r["param"] == "on_params"}
    key = "Iunit" if core == "oa_core_pd" else "VIR"
    der = {}
    sup = [100 * (on[(m, rr, t, 5.5)][key] / on[(m, rr, t, 3.0)][key] - 1) for (m, rr, t, v) in on if v == 3.0 and (m, rr, t, 5.5) in on]
    der["supply 3.0 -> 5.5 V (%)"] = [round(min(sup), 3), round(max(sup), 3)]
    if core == "bg_core_pd":
        tc = [100 * (on[(m, rr, t, v)][key] / on[(m, rr, 27.0, v)][key] - 1) for (m, rr, t, v) in on if t != 27 and (m, rr, 27.0, v) in on]
        der["temperature -40 / 125 C vs 27 C (%)"] = [round(min(tc), 3), round(max(tc), 3)]
    allv = [r[key] for r in on.values()]
    der[f"{key} range"] = [round(min(allv), 5), round(max(allv), 5)]
    json.dump(der, open(f"{out}/derived.json", "w"), indent=1)
    return summ, der


def main(check):
    bad = 0
    for p, t in files().items():
        if check:
            same = os.path.isfile(p) and open(p).read() == t
            print(f"{'same' if same else 'DIFFERS'}: {os.path.relpath(p, ROOT)}"); bad += not same
        else:
            os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "w").write(t); print(f"wrote {os.path.relpath(p, ROOT)}")
    return 1 if bad else 0


if __name__ == "__main__":
    if sys.argv[1:2] == ["--table"]:
        s, d = table(sys.argv[2], sys.argv[3], sys.argv[4])
        for x in s:
            print("| %s | %d | %d | %d |" % x)
        print(json.dumps(d))
    else:
        sys.exit(main("--check" in sys.argv[1:]))
