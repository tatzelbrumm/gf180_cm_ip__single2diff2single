"""pad_ref_rb as a full macro (owner 13 Dec, via the coordinator): its testbench and its CACE deck, both the rb_v6 bench
(scripts/g2slot/rb_v6.py) drawn as a sheet: oa_core_pd + bg_core_pd -> bias_dist_pd -> pad_ref_rb (iref through the
ammeter Vam, ivcm = the bandgap leg), the dist's other two outputs into NMOS diodes, the slot-level bypass caps
(macros/bypass_cap) on vcm / vref, pad_ref_rb on its own supply source Vb (its current without the reference).
Reference select `ref`: 0 = OA (the bandgap always runs for vcm), 1 = bandgap (the OA core powered down), as slot_16.
vcm / vref / currents: DC operating point (a transient of this bench stalls at random corners, cap_nmos_06v0_b);
start-up: transient, supply and enable ramp 0 -> vdd in 1 us, 100 us, at the seven start-up cases of verification/v6;
values = averages over 80 .. 100 us; start-up
= first time vcm / vref reach 99 % of that value, counted from the end of the ramp.

Writes
  macros/pad_ref_rb/testbenches/xschem/pad_ref_rb_tb.sch       the testbench (typical, OA, 5.0 V; xschem netlists the
                                                               real hierarchy; run_pad_ref_rb_tb.py runs it)
  macros/pad_ref_rb/verification/cace/templates/pad_ref_rb_tb.sch  the same drawing as the CACE template
  macros/pad_ref_rb/verification/cace/templates/<neighbour>.sym    primitive copies (CACE netlists templates with the PDK
                                                               rc only; the neighbours' source netlists are included)
  macros/pad_ref_rb/verification/cace/pad_ref_rb.yaml          the deck (limits: verification/v6/README.md)
Usage: python3 scripts/g2slot/cace_rb.py [--check]
       python3 scripts/g2slot/cace_rb.py --table <CACE RUN dir> <out dir>   (cases.csv + cace_summary.md)"""
import os, re, shutil, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(__file__))
from cace_slot16 import Sheet, sym_pins, ROOT

M = f"{ROOT}/macros"
TB = f"{M}/pad_ref_rb/testbenches/xschem"
DECK = f"{M}/pad_ref_rb/verification/cace"
TPL = f"{DECK}/templates"
NEIGH = {"oa_core_pd": f"{M}/oa_core_pd/schematic/xschem/oa_core_pd.sym", "bg_core_pd": f"{M}/bg_core_pd/schematic/xschem/bg_core_pd.sym",
         "bias_dist_pd": f"{M}/bias_dist_pd/schematic/xschem/bias_dist_pd.sym", "bypass_cap": f"{M}/bypass_cap/schematic/xschem/bypass_cap.sym"}
PIN = {k: sym_pins(v) for k, v in NEIGH.items()}
PIN["pad_ref_rb"] = sym_pins(f"{M}/pad_ref_rb/schematic/xschem/pad_ref_rb.sym")
PIN["nfet"] = {"D": (20, -30), "G": (-20, 0), "S": (20, 30), "B": (20, 0)}
POS = {"XC": ("oa_core_pd", 600, -700), "XB": ("bg_core_pd", 640, -420), "XD": ("bias_dist_pd", 1000, -550),
       "XR": ("pad_ref_rb", 1560, -560), "XL1": ("nfet", 1160, -420), "XL2": ("nfet", 1280, -420),
       "XCBM": ("bypass_cap", 1800, -400), "XCBR": ("bypass_cap", 1980, -400)}


def dctrl(pin):
    """bias_dist_pd control pins in this bench: output switches on, receivers off and unfed, every channel on the
    reference set by ref (OA: sel_b = vdd * (1 - ref) high; bandgap: sel = vdd * ref high), IREF off"""
    if pin in ("en_rb_b", "bch_s2d_b", "bch_d2s_b") or pin.startswith("en_"):
        return "z"
    if pin.startswith("iin_"):
        return "0"
    g, src = pin.split("_")[0], pin.split("_")[1]; b = pin.endswith("_b")
    if g == "iref" or src in ("hb", "ext"):
        return "vdd" if b else "z"
    on = "selb" if src == "oa" else "sel"; off = "sel" if src == "oa" else "selb"
    return off if b else on
DCTRL = {k: dctrl(k) for k in PIN["bias_dist_pd"] if k not in ("vdd", "vss", "vpg_oa", "vpc_oa", "vpg_bg", "vpc_bg",
                                                              "irb", "ivcm", "s2d_iref", "d2s_iref", "iref")}


def p(inst, pin):
    sym, x, y = POS[inst]
    dx, dy = PIN[sym][pin]
    return (x + dx, y + dy)


def sheet(cace, analysis="tran"):
    s = Sheet()
    for n, (sym, x, y) in POS.items():
        if sym == "nfet":
            s.inst("symbols/nfet_06v0.sym", x, y, 0, 0, f"name={n[1:]}\nL=4u\nW=10u\nnf=1\nm=1\nmodel=nfet_06v0\nspiceprefix=X")
        elif sym == "bypass_cap":
            s.inst("bypass_cap.sym", x, y, 0, 0, f"name={n} area={576 if n == 'XCBM' else 1296}")
        else:
            s.inst(f"{sym}.sym", x, y, 0, 0, f"name={n}")
    lab = lambda pt, net, flip=0: s.inst("devices/lab_pin.sym", pt[0], pt[1], 0, flip, f"name=l_{net}_{pt[0]}_{-pt[1]} sig_type=std_logic lab={net}")
    gnd = lambda pt: s.inst("devices/gnd.sym", pt[0], pt[1], 0, 0, f"name=g_{pt[0]}_{-pt[1]} lab=0")

    def stub(pt, dx, dy, net, flip=0):
        q = (pt[0] + dx, pt[1] + dy); s.wire(pt, q, net); lab(q, net, flip)
    # bias lines core -> distribution (staircases, no crossings): channel x per net
    for (src, sp, dp, cx) in (("XC", "vpg", "vpg_oa", 820), ("XC", "vpc", "vpc_oa", 800), ("XB", "vpg", "vpg_bg", 760), ("XB", "vpc", "vpc_bg", 780)):
        a, b = p(src, sp), p("XD", dp)
        s.path([a, (cx, a[1]), (cx, b[1]), b], dp)
    # dist outputs: irb -> ammeter Vam -> iref; s2d_iref / d2s_iref -> NMOS diodes; ivcm -> pad_ref_rb; iref (bus 3) -> 0
    a = p("XD", "irb"); vam = (a[0] + 130, a[1])
    s.wire(a, (vam[0] - 30, a[1]), "ir")
    s.inst("devices/vsource.sym", vam[0], vam[1], 3, 0, "name=Vam value=0 savecurrent=false")
    s.path([(vam[0] + 30, a[1]), (1400, a[1]), (1400, p("XR", "iref")[1]), p("XR", "iref")], "irr")
    for o, l in (("s2d_iref", "XL1"), ("d2s_iref", "XL2")):
        a, d = p("XD", o), p(l, "D")
        s.path([a, (d[0], a[1]), d], o)
        g = p(l, "G"); s.path([g, (g[0], d[1]), d], o)
        s.wire(p(l, "B"), p(l, "S"), "0"); gnd(p(l, "S"))
    a, b = p("XD", "ivcm"), p("XR", "ivcm")
    s.path([a, (1360, a[1]), (1360, b[1]), b], "ivcm")
    # supplies and controls on labels; grounds
    for i_, net, dy in (("XC", "vdd", -20), ("XB", "vdd", -40), ("XD", "vdd", -20)):
        stub(p(i_, "vdd"), 0, dy, net, 1)
    stub(p("XR", "vdd"), 0, -20, "vb", 1)
    for i_ in ("XC", "XD", "XR"):
        gnd(p(i_, "vss"))
    q = p("XB", "vss"); s.wire(q, (q[0], q[1] + 30), "0"); gnd((q[0], q[1] + 30))
    for pin, net in (("en", "oaen"), ("en_b", "oaenb")):
        stub(p("XC", pin), -20, 0, net)
    for pin, net in (("en", "en"), ("en_b", "en_b")):
        stub(p("XB", pin), -20, 0, net); stub(p("XR", pin), -20, 0, net)
    for pin, net in DCTRL.items():
        stub(p("XD", pin), -20, 0, net)
    stub(p("XD", "iref"), 20, 0, "0", 1)
    stub(p("XR", "vcm"), 40, 0, "vcm", 1); stub(p("XR", "vref"), 40, 0, "vref", 1)
    for c, net in (("XCBM", "vcm"), ("XCBR", "vref")):
        stub(p(c, "c"), 0, -20, net, 1); gnd(p(c, "vss"))
    # source row
    Y, x0 = 600, 300   # below the bias_dist_pd symbol (it reaches y = 330)
    srcs = [("Vdd", "vdd", "dc \\{vdd\\} PWL(0 0 \\{tr\\} \\{vdd\\})"), ("Vb", "vb", "dc \\{vdd\\} PWL(0 0 \\{tr\\} \\{vdd\\})"),
            ("Ven", "en", "dc \\{vdd\\} PWL(0 0 \\{tr\\} \\{vdd\\})"), ("Venb", "en_b", "0"),
            ("Voaen", "oaen", "dc \\{vdd*(1-ref)\\} PWL(0 0 \\{tr\\} \\{vdd*(1-ref)\\})"), ("Voaenb", "oaenb", "dc \\{vdd*ref\\} PWL(0 0 \\{tr\\} \\{vdd*ref\\})"),
            ("Vsel", "sel", "dc \\{vdd*ref\\} PWL(0 0 \\{tr\\} \\{vdd*ref\\})"), ("Vselb", "selb", "dc \\{vdd*(1-ref)\\} PWL(0 0 \\{tr\\} \\{vdd*(1-ref)\\})"), ("Vz", "z", "0")]
    for k, (n, net, val) in enumerate(srcs):
        x = x0 + 160 * k
        s.inst("devices/vsource.sym", x, Y, 0, 0, f'name={n} value="{val}" savecurrent=false')
        stub((x, Y - 30), 0, -40, net, 1)
    s.wire((x0 - 60, Y + 30), (x0 + 160 * (len(srcs) - 1), Y + 30), "0")
    gnd((x0 - 60, Y + 30))
    # texts
    s.text("pad_ref_rb: replica bias with the slot's reference chain (the rb_v6 bench drawn)", 300, -1120, 0.7)
    s.text("Written by scripts/g2slot/cace_rb.py: edit the generator, not this sheet. DUT XR = pad_ref_rb on its own supply vb\n"
           "(Ib = its current without the reference). XC / XB / XD: oa_core_pd, bg_core_pd, bias_dist_pd as in slot_16; iref = dist\n"
           "output irb through the ammeter Vam; ivcm follows it (BRB); s2d_iref / d2s_iref into NMOS diodes; receivers and IREF off. XCBM / XCBR: the slot's\n"
           "bypass_cap macros on vcm (576 um2) / vref (1296 um2). ref = 0: OA reference; ref = 1: bandgap (OA core powered down).\n"
           "CACE: vcm / vref / currents at the DC operating point; start-up from the transient (ramp tr = 1 us, 99 % of the 80 .. 100 us value).",
           300, -1050, 0.35)
    if cace:
        model = ("* gf180mcuD: MOS and resistor corners independent; MOS-cap, BJT, diode typical\n"
                 ".include CACE\\{PDK_ROOT\\}/CACE\\{PDK\\}/libs.tech/ngspice/design.ngspice\n"
                 ".lib CACE\\{PDK_ROOT\\}/CACE\\{PDK\\}/libs.tech/ngspice/sm141064.ngspice CACE\\{corner_mos=typical\\}\n"
                 ".lib CACE\\{PDK_ROOT\\}/CACE\\{PDK\\}/libs.tech/ngspice/sm141064.ngspice res_CACE\\{corner_r=typical\\}\n"
                 ".lib CACE\\{PDK_ROOT\\}/CACE\\{PDK\\}/libs.tech/ngspice/sm141064.ngspice moscap_typical\n"
                 ".lib CACE\\{PDK_ROOT\\}/CACE\\{PDK\\}/libs.tech/ngspice/sm141064.ngspice bjt_typical\n"
                 ".lib CACE\\{PDK_ROOT\\}/CACE\\{PDK\\}/libs.tech/ngspice/sm141064.ngspice diode_typical\n"
                 "* the neighbours (source netlists; their symbols are primitives in templates/)\n"
                 + "".join(f".include CACE\\{{root\\}}/../{m}/netlist/source/{m}.spice\n" for m in NEIGH)
                 + ".param vdd=CACE\\{vdd=5.0\\} ref=CACE\\{ref=0\\} tr=1u")
        fmt, head = "", ".include CACE\\{DUT_path\\}\n.temp CACE\\{temp=27\\}\n"
        out = ("echo $&Vcm $&Vref $&Ib $&Iref $&Tcm $&Tref > CACE\\{filename\\}_CACE\\{N\\}.data" if analysis == "tran"
               else "echo $&Vcm $&Vref $&Ib $&Iref > CACE\\{filename\\}_CACE\\{N\\}.data")
    else:
        model = ("* gf180mcuD, typical (the CACE deck varies the corners)\n.include $::180MCU_MODELS/design.ngspice\n"
                 ".lib $::180MCU_MODELS/sm141064.ngspice typical\n.lib $::180MCU_MODELS/sm141064.ngspice res_typical\n"
                 ".lib $::180MCU_MODELS/sm141064.ngspice moscap_typical\n.lib $::180MCU_MODELS/sm141064.ngspice bjt_typical\n"
                 ".lib $::180MCU_MODELS/sm141064.ngspice diode_typical\n.param vdd=5.0 ref=0 tr=1u")
        fmt, head = '\nformat="tcleval( @value )"', ".temp 27\n"
        out = "echo MEAS Vcm $&Vcm\necho MEAS Vref $&Vref\necho MEAS Ib $&Ib\necho MEAS Iref $&Iref\necho MEAS Tcm $&Tcm\necho MEAS Tref $&Tref"
    if analysis == "op":
        ng = (head + "* DC operating point (the sources' dc values): vcm, vref, currents. A transient of this bench stalls at\n"
              "* random corners (cap_nmos_06v0_b, timestep too small or no progress); the op equals the transient at typical\n"
              "* 5.0 V within 0.05 mV. Start-up: the transient template pad_ref_rb_tb_startup.sch.\n"
              ".option savecurrents=0 rshunt=1e12\n.control\nop\n"
              "* SI units; CACE scales to the deck's units\nlet Vcm = v(vcm)\nlet Vref = v(vref)\nlet Ib = -i(Vb)\nlet Iref = i(Vam)\n"
              + out + "\n.endc")
    else:
        ng = (head + "* rshunt 1 TOhm: without it the transient stalls (timestep too small) with the sheets' ad/as/pd/ps\n"
              "* junction expressions; the slot benches use the same (vref differs by 0.15 mV at typical 5.0 V)\n"
              ".option savecurrents=0 rshunt=1e12\n.control\ntran 0.1u 100u 0 0.2u\n"
              "* a_*: a meas named like a node would shadow it\n"
              + "".join(f"meas tran a_{n} avg {e} from=80u to=100u\n" for n, e in (("vcm", "v(vcm)"), ("vref", "v(vref)"), ("ib", "i(Vb)"), ("iref", "i(Vam)")))
              + "let lcm = 0.99*a_vcm\nlet lref = 0.99*a_vref\nmeas tran a_tcm when v(vcm)=$&lcm cross=1\nmeas tran a_tref when v(vref)=$&lref cross=1\n"
              "* SI units; CACE scales to the deck's units\nlet Vcm = a_vcm\nlet Vref = a_vref\nlet Ib = -a_ib\nlet Iref = a_iref\n"
              "let Tcm = a_tcm - 1e-6\nlet Tref = a_tref - 1e-6\n" + out + "\n.endc")
    s.inst("devices/code_shown.sym", 300, 120, 0, 0, f'name=MODEL only_toplevel=true{fmt}\nvalue="\n{model}\n"')
    s.inst("devices/code_shown.sym", 1500, 120, 0, 0, f'name=NGSPICE simulator=ngspice only_toplevel=true\nvalue="\n{ng}\n"')
    return "v {xschem version=3.4.8RC file_version=1.3}\nG {}\nK {}\nV {}\nS {}\nF {}\nE {}\n" + "\n".join(s.L) + "\n"


# ---------------------------------------------------------------- deck
LIM = "macros/pad_ref_rb/verification/v6/README.md"


def res(name, disp, desc, unit, lo="any", hi="any"):
    q = lambda t: '"' + t.replace('"', "'") + '"'
    return (f"      {name}:\n        display: {q(disp)}\n        description: {q(desc)}\n        unit: {unit}\n"
            f"        minimum: {{value: {lo}}}\n        typical: {{value: any}}\n        maximum: {{value: {hi}}}")


def deck_yaml():
    tool = ("    tool:\n      ngspice:\n        template: pad_ref_rb_tb.sch\n        format: ascii\n        suffix: .data\n"
            "        variables: [Vcm, Vref, Ib, Iref]")
    tool_su = tool.replace("pad_ref_rb_tb.sch", "pad_ref_rb_tb_startup.sch").replace("[Vcm, Vref, Ib, Iref]", "[Vcm, Vref, Ib, Iref, Tcm, Tref]")
    corners = ("      corner_mos:\n        enumerate: [typical, ff, ss, sf, fs]\n      corner_r:\n        enumerate: [typical, ff, ss]\n"
               "      ref:\n        enumerate: [0, 1]")
    VSRC = ("g2-input-pad's window band at vcm 1.12 V (3510adf9 section 9); at 125 C widened to 0.85 V (owner 13 Dec; "
            "g2-input-pad 67dd4c07, docs/migration/g2-input-pad/vref125/README.md: vref 0.81 / 0.83 / 0.85 V inside the verified window)")
    vref = lambda t: res("Vref", "vref", f"vref band at {t} C; {VSRC}; {LIM}", "V", 0.47, 0.85 if t == 125 else 0.81)
    ib = lambda hi, src: res("Ib", "replica current", f"pad_ref_rb's supply current without the reference; limit {src}", "uA", "any", hi)
    iref = res("Iref", "iref", "reference current into pad_ref_rb (dist output 0); reported, no limit (common rules)", "uA")
    tcm = res("Tcm", "start-up vcm", "vcm within 1 % of its final value, after the end of the 1 us ramp; no limit (v6 README: none)", "us")
    tref = res("Tref", "start-up vref", "vref within 1 % of its final value, after the end of the 1 us ramp; no limit", "us")
    P = []
    for name, vdds, vlo, vhi, why in (("dc_3v0", "[3.0]", 1.03, 1.15, "3.0 V"), ("dc_hi", "[3.3, 5.0, 5.5]", 1.03, 1.25, "3.3 / 5.0 / 5.5 V")):
        for t in (-40, 27, 125):   # one parameter per temperature: the vref band depends on it
            tn = f"m{-t}" if t < 0 else str(t)
            P.append(f"  {name}_{tn}C_params:\n    description: \"vcm, vref and replica current (DC operating point) at vdd {why}, {t} C, MOS x R independent, "
                     f"OA (ref 0) and bandgap (ref 1)\"\n    spec:\n"
                     + "\n".join([res("Vcm", "vcm", f"SPEC pad_ref_rb vcm band at {why} (docs/SPEC.md; coordinator LIMIT_CHANGES.md)", "V", vlo, vhi),
                                  vref(t), ib(46, "SPEC <= 46 uA over all corners (owner, LIMIT_CHANGES 95f8bf7a)"), iref])
                     + f"\n{tool}\n    conditions:\n      vdd:\n        enumerate: {vdds}\n      temp:\n        typical: {t}\n{corners}")
    P.append("  ib_typ_params:\n    description: \"replica current at typical / typical R / 27 C, 3.0 .. 5.5 V, both references\"\n    spec:\n"
             + "\n".join([ib(35, "SPEC <= 35 uA typical 27 C 3.0 .. 5.5 V (owner, LIMIT_CHANGES 95f8bf7a)"), iref])
             + "\n" + tool.replace("[Vcm, Vref, Ib, Iref]", "[null, null, Ib, Iref]")
             + "\n    conditions:\n      vdd:\n        enumerate: [3.0, 3.3, 5.0, 5.5]\n      corner_mos:\n        typical: typical\n"
               "      corner_r:\n        typical: typical\n      temp:\n        typical: 27\n      ref:\n        enumerate: [0, 1]")
    # start-up: the seven cases of verification/v6 (rb_v6.py startup), one parameter each (CACE takes cartesian products)
    for mos, r, t, v in (("typical", "typical", 27, 3.3), ("typical", "typical", 27, 5.0), ("ss", "ss", -40, 3.0), ("ss", "ff", -40, 3.0),
                         ("ff", "ss", -40, 3.0), ("ff", "ff", 125, 5.5), ("ss", "ss", 125, 3.0)):
        tn = f"m{-t}" if t < 0 else str(t)
        P.append(f"  startup_{mos}_{r}_{tn}C_{str(v).replace('.', 'v')}_params:\n    description: \"start-up (transient: supply and enable "
                 f"ramp 0 -> vdd in 1 us), OA reference, {mos} / R {r}, {t} C, {v} V (the start-up set of {LIM})\"\n    spec:\n"
                 + "\n".join([tcm, tref, res("Vcm", "vcm", "settled vcm, 80 .. 100 us (reported here; limited in dc_*)", "V"),
                              res("Vref", "vref", "settled vref (reported here; limited in dc_*)", "V"), res("Ib", "replica current", "reported here", "uA"), iref])
                 + f"\n{tool_su}\n    conditions:\n      vdd:\n        typical: {v}\n      corner_mos:\n        typical: {mos}\n"
                   f"      corner_r:\n        typical: {r}\n      temp:\n        typical: {t}\n      ref:\n        typical: 0")
    head = f"""# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
#--------------------------------------------------------------
# CACE deck pad_ref_rb (g2-slot, 13 Dec 2026): the replica bias as a full macro (owner 13 Dec, via the coordinator).
# Written by scripts/g2slot/cace_rb.py with its template; edit the generator. Structure of the existing decks
# (macros/OgueyAebischerBias, macros/slot_16). Bench = scripts/g2slot/rb_v6.py drawn (templates/pad_ref_rb_tb.sch).
# Limits and their sources: {LIM} (vref band 0.47 .. 0.81 V, 0.47 .. 0.85 V at 125 C; vcm SPEC; replica current SPEC 35 uA typical /
# 46 uA max; start-up reported). Replica state: BNC 1u/15u (owner 13 Dec, option (b)), F = 4 x CX.
#--------------------------------------------------------------

name: pad_ref_rb
description: Replica bias of the custom pads (vcm, vref) with the slot's reference chain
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
  vdd:
    description: Slot vdd_5v0
    type: power
    direction: inout
  vss:
    description: Slot vss_5v0
    type: ground
    direction: inout
  iref:
    description: 5 uA sourced in (bias_dist_pd output 0)
    type: signal
    direction: input
  ivcm:
    description: Bandgap leg for vcm (sourced in)
    type: signal
    direction: input
  vcm:
    description: S2D vcm = D2S vref
    type: signal
    direction: output
  vref:
    description: S2D vref
    type: signal
    direction: output
  en:
    description: Enable, 5 V level
    type: digital
    direction: input
  en_b:
    description: Enable complement, 5 V level
    type: digital
    direction: input

default_conditions:
  vdd:
    description: Supply (vdd_5v0)
    display: vdd
    unit: V
    typical: 5.0
  ref:
    description: Reference select (0 OA, 1 bandgap)
    display: ref
    typical: 0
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
"""
    return head + "\n".join(P) + "\n"


def prim(path):
    s = open(path).read()
    assert "type=subcircuit" in s
    return s.replace("type=subcircuit", "type=primitive", 1)


def files():
    f = {f"{TB}/pad_ref_rb_tb.sch": sheet(False), f"{TPL}/pad_ref_rb_tb.sch": sheet(True, "op"),
         f"{TPL}/pad_ref_rb_tb_startup.sch": sheet(True, "tran"), f"{DECK}/pad_ref_rb.yaml": deck_yaml()}
    f.update({f"{TPL}/{n}.sym": prim(pth) for n, pth in NEIGH.items()})
    return f


def netcheck():
    """netlist the testbench (real hierarchy, the testbench rc) and check every connection of the drawn instances by pin"""
    d = tempfile.mkdtemp()
    r = subprocess.run(["xschem", "--rcfile", f"{TB}/xschemrc", "-n", "-s", "-q", "-x", "--no_x", "-o", d, f"{TB}/pad_ref_rb_tb.sch"],
                       cwd=TB, capture_output=True, text=True, env=dict(os.environ, PWD=TB, PDK="gf180mcuD"), timeout=300)
    shorts = [l for l in (r.stdout + r.stderr).split("\n") if "shorted" in l.lower()]
    t = open(f"{d}/pad_ref_rb_tb.spice").read().replace("\n+", " ")
    shutil.rmtree(d)
    if "IS MISSING" in t:
        return ["missing symbol"]
    if shorts:
        return shorts
    order = {"XC": ["vdd", "vss", "vpg", "vpc", "en", "en_b"], "XB": ["vdd", "vss", "vpg", "vpc", "en", "en_b"],
             "XD": list(PIN["bias_dist_pd"]), "XR": ["vdd", "vss", "iref", "ivcm", "vcm", "vref", "en", "en_b"],
             "XL1": ["D", "G", "S", "B"], "XL2": ["D", "G", "S", "B"], "XCBM": ["c", "vss"], "XCBR": ["c", "vss"], "Vam": ["p", "m"]}
    con, depth = {}, 0
    for l in t.split("\n"):
        k = l.split()
        if k and k[0].lower() == ".subckt":
            depth += 1
        elif k and k[0].lower() == ".ends":
            depth -= 1
        elif k and depth == 0 and k[0] in order:
            con[k[0]] = dict(zip(order[k[0]], k[1:]))
    exp = {("XC", "vdd"): "vdd", ("XC", "vss"): "0", ("XC", "en"): "oaen", ("XC", "en_b"): "oaenb",
           ("XB", "vdd"): "vdd", ("XB", "vss"): "0", ("XB", "en"): "en", ("XB", "en_b"): "en_b",
           ("XD", "vdd"): "vdd", ("XD", "vss"): "0", ("XD", "iref"): "0", **{("XD", k): v for k, v in DCTRL.items()},
           ("XR", "vdd"): "vb", ("XR", "vss"): "0", ("XR", "en"): "en", ("XR", "en_b"): "en_b", ("XR", "vcm"): "vcm", ("XR", "vref"): "vref",
           ("XCBM", "c"): "vcm", ("XCBM", "vss"): "0", ("XCBR", "c"): "vref", ("XCBR", "vss"): "0",
           ("XL1", "S"): "0", ("XL1", "B"): "0", ("XL2", "S"): "0", ("XL2", "B"): "0"}
    same = [(("XC", "vpg"), ("XD", "vpg_oa")), (("XC", "vpc"), ("XD", "vpc_oa")), (("XB", "vpg"), ("XD", "vpg_bg")),
            (("XB", "vpc"), ("XD", "vpc_bg")), (("XD", "irb"), ("Vam", "p")), (("Vam", "m"), ("XR", "iref")),
            (("XD", "s2d_iref"), ("XL1", "D")), (("XL1", "D"), ("XL1", "G")), (("XD", "d2s_iref"), ("XL2", "D")),
            (("XL2", "D"), ("XL2", "G")), (("XD", "ivcm"), ("XR", "ivcm"))]
    g = lambda k: con.get(k[0], {}).get(k[1])
    errs = [f"{a}.{b} = {g((a, b))}, expected {v}" for (a, b), v in exp.items() if g((a, b)) != v]
    errs += [f"{a} = {g(a)} and {b} = {g(b)} should be one net" for a, b in same if g(a) is None or g(a) != g(b)]
    nets = {g(a) for a, _ in same}
    if len(nets) != len(same) - 2:   # the two diode pairs share their nets with the iout pairs
        errs.append(f"bias / output nets not distinct: {sorted(map(str, nets))}")
    return errs


def table(run, out):
    """collect a CACE run of pad_ref_rb.yaml: cases.csv (every run, SI scaled to the deck's units, pass / fail by the
    deck's limits), README.md (pass counts per parameter, ranges); copies CACE's summary.md"""
    import csv, glob, yaml
    deck = yaml.safe_load(open(f"{DECK}/pad_ref_rb.yaml"))
    sc = {"V": 1, "uA": 1e6, "us": 1e6}
    rows, L = [], []
    for pn, par in deck["parameters"].items():
        var = par["tool"]["ngspice"]["variables"]
        nrun = nfail = 0
        for d in sorted(glob.glob(f"{run}/parameters/{pn}/run_*")):
            c = yaml.safe_load(open(f"{d}/conditions.yaml")); dat = glob.glob(f"{d}/*.data")
            v = open(dat[0]).read().split() if dat else []
            r = {"param": pn, **{k: c[k] for k in ("corner_mos", "corner_r", "temp", "vdd", "ref")}}
            fails = []
            for name, x in zip(var, v):
                if name in (None, "null") or name not in par["spec"]:
                    continue
                sp = par["spec"][name]; x = float(x) * sc[sp["unit"]]; r[name] = round(x, 6)
                lo, hi = sp["minimum"]["value"], sp["maximum"]["value"]
                if (lo != "any" and x < float(lo)) or (hi != "any" and x > float(hi)):
                    fails.append(f"{name} {x:.4g}")
            if not v:
                fails.append("NO RESULT")
            r["result"] = "FAIL: " + "; ".join(fails) if fails else "pass"
            rows.append(r); nrun += 1; nfail += bool(fails)
        L.append(f"| {pn} | {nrun} | {nrun - nfail} | {nfail} |")
    os.makedirs(out, exist_ok=True)
    keys = ["param", "corner_mos", "corner_r", "temp", "vdd", "ref", "Vcm", "Vref", "Ib", "Iref", "Tcm", "Tref", "result"]
    with open(f"{out}/cases.csv", "w", newline="") as f:
        w = csv.DictWriter(f, keys, extrasaction="ignore"); w.writeheader(); w.writerows(rows)
    shutil.copy(f"{run}/summary.md", f"{out}/cace_summary.md")
    return L, rows


def main(check):
    bad = 0
    for pth, t in files().items():
        if check:
            same = os.path.isfile(pth) and open(pth).read() == t
            print(f"{'same' if same else 'DIFFERS'}: {os.path.relpath(pth, ROOT)}"); bad += not same
        else:
            os.makedirs(os.path.dirname(pth), exist_ok=True); open(pth, "w").write(t); print(f"wrote {os.path.relpath(pth, ROOT)}")
    errs = netcheck()
    print(f"connection check of the testbench ({sum(len(v) for v in PIN.values())} symbol pins): {'PASS' if not errs else 'FAIL'}")
    for e in errs:
        print("    " + e)
    return 1 if bad or errs else 0


if __name__ == "__main__":
    if sys.argv[1:2] == ["--table"]:   # --table <CACE RUN dir> <out dir>
        L, rows = table(sys.argv[2], sys.argv[3]); print("\n".join(L))
    else:
        sys.exit(main("--check" in sys.argv[1:]))
