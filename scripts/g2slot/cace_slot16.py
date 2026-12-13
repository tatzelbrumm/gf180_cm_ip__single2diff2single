"""Task V row 6 (owner, 4 Dec: "close the verification gaps. All of them. With CACE testbench schematics."): writes the
drawn CACE testbench of the slot deck macros/slot_16/verification/cace/slot_16.yaml and the two files it needs.

  templates/slot_16_tb_modes.sch   the testbench sheet: slot_16 (DUT), the input pad part XP0 and the output pad part XP1
                                   as loads at the slot's core-edge pins, supplies, enable / dig_in sources, bus loads
                                   and drives, code blocks (models, mode table, measurement)
  templates/gf180mcu_IOPadSingle2Diff.sym, templates/gf180mcu_IOPadDiff2Single.sym
                                   the pad parts' own symbols with type=primitive (CACE netlists the template with the
                                   PDK xschemrc and the templates folder only, as it does with the DUT symbol); pins and
                                   graphics unchanged, checked against the originals by --check
  templates/pad_parts.spice        the two pad parts with every subcircuit below them, from their source netlists, the
                                   subcircuits below the two tops renamed tbp_<name> so that they cannot collide with a
                                   cell of the same name in the DUT netlist (schematic or extracted view)

Layout of the sheet (testbench style of the xschem skill): sources in one row at the bottom on one GND bus, each + straight
up to its rail or to its row; supply rails across the top; the pad parts right of the slot, XP0 (flipped, core-edge pins
facing the slot) wired through vertical channels (pin order differs from the slot's), XP1 on straight wires (same order);
no crossing on the left side. Modes (condition `mode`, the dig_in bits of scripts/g2slot/slot_modes.py CASES):
  0 default (OA reference)  1 bandgap (key + dig_in6)  2 swap (key + dig_in0)  3 mon (key + dig_in1)
  4 feed (key + dig_in0..2, bus0 / bus1 driven to vcm +- 0.2 V through 1 kOhm)  5 ext (key + dig_in5, bus2 / bus3 driven
  to 1.25 / 0.55 V through 10 kOhm)  6 disabled (enable 0)
Usage: python3 scripts/g2slot/cace_slot16.py [--check]   (--check: regenerate in memory, compare with the files)"""
import itertools, json, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
DECK = f"{ROOT}/macros/slot_16/verification/cace"
TPL = f"{DECK}/templates"
S2D = f"{ROOT}/macros/gf180mcu_IOPadSingle2Diff"
D2S = f"{ROOT}/macros/gf180mcu_IOPadDiff2Single"
PAD_FILES = [f"{S2D}/netlist/source/gf180mcu_IOPadSingle2Diff.spice", f"{S2D}/netlist/source/s2d_units.spice",
             f"{S2D}/netlist/source/s2d_pad_in.spice", f"{ROOT}/macros/gf180_cm_io/netlist/schematic/gf180_cm_io__asig_in.spice",
             f"{D2S}/netlist/source/gf180mcu_IOPadDiff2Single.spice", f"{D2S}/netlist/source/units.spice",
             f"{ROOT}/macros/gf180_cm_io/netlist/schematic/gf180_cm_io__asig_out.spice"]
TOPS = ["gf180mcu_IOPadSingle2Diff", "gf180mcu_IOPadDiff2Single"]


# ---------------------------------------------------------------- pad parts netlist
def pad_parts():
    subs = {}
    for f in PAD_FILES:
        t = open(f).read()
        for m in re.finditer(r"^\.subckt\s+(\S+).*?^\.ends\b[^\n]*", t, re.M | re.S | re.I):
            subs.setdefault(m.group(1), (m.group(0), os.path.relpath(f, ROOT)))
    need, todo = [], list(TOPS)
    while todo:
        n = todo.pop(0)
        if n in need or n not in subs:
            continue
        need.append(n)
        body = re.sub(r"\n\+", " ", subs[n][0])
        for l in body.split("\n")[1:]:
            if l[:1] in "xX":
                toks = [x for x in l.split() if "=" not in x]
                if len(toks) > 1 and toks[-1] in subs:
                    todo.append(toks[-1])
    ren = {n: (n if n in TOPS else f"tbp_{n}") for n in need}
    out = ["* pad_parts.spice: WRITTEN BY scripts/g2slot/cace_slot16.py, do not edit.",
           "* The input and output pad parts (the cells the pad frame places) with every subcircuit below them, from:"]
    out += [f"*   {os.path.relpath(f, ROOT)}" for f in PAD_FILES]
    out += ["* Subcircuits below the two tops renamed tbp_<name> (no clash with a DUT cell of the same name)."]
    for n in need:
        body = subs[n][0]
        lines = []
        for l in re.sub(r"\n\+", " ", body).split("\n"):
            toks = l.split()
            if toks and (toks[0].lower() in (".subckt", ".ends")) and len(toks) > 1:
                toks[1] = ren.get(toks[1], toks[1]); l = " ".join(toks)
            elif l[:1] in "xX":
                # instance: the cell name is the last token without '='
                i = max(k for k, t in enumerate(toks) if "=" not in t)
                toks[i] = ren.get(toks[i], toks[i]); l = " ".join(toks)
            lines.append(l)
        out.append(f"* from {subs[n][1]}")
        out += lines
    return "\n".join(out) + "\n", need


# ---------------------------------------------------------------- primitive pad symbols
def pad_sym(name):
    src = {"gf180mcu_IOPadSingle2Diff": S2D, "gf180mcu_IOPadDiff2Single": D2S}[name]
    s = open(f"{src}/schematic/xschem/{name}.sym").read()
    assert "type=subcircuit" in s
    return s.replace("type=subcircuit", "type=primitive", 1)


# ---------------------------------------------------------------- the sheet
def sym_pins(path):
    """pin name -> (x, y) offset, the centres of the B 5 boxes of a .sym (xschem-analog-schematic skill)"""
    out = {}
    for m in re.finditer(r"^B 5 (\S+) (\S+) (\S+) (\S+) \{[^}]*?name=(\S+)", open(path).read(), re.M):
        x1, y1, x2, y2 = map(float, m.group(1, 2, 3, 4))
        out[m.group(5)] = (int(round((x1 + x2) / 2)), int(round((y1 + y2) / 2)))
    return out


SLOT = sym_pins(f"{ROOT}/macros/slot_16/schematic/xschem/slot_16.sym")
P0 = (700, -500)    # XP0, flipped: core-edge pins at x = 520, pad at x = 880
P0PIN = sym_pins(f"{S2D}/schematic/xschem/gf180mcu_IOPadSingle2Diff.sym")
P1 = (1200, -120)   # XP1, not flipped: core-edge pins at x = 1020, rows equal to the slot's
P1PIN = sym_pins(f"{D2S}/schematic/xschem/gf180mcu_IOPadDiff2Single.sym")
YSRC, YGND = 900, 930           # source row (vsource p at -30, m at +30) and the GND bus
RAIL = {"vdd_3v3": -760, "vdd_5v0": -800, "ring": -840, "vddd": -880}


def P(base, off):
    return (base[0] + off[0], base[1] + off[1])


class Sheet:
    def __init__(self):
        self.L = []

    def wire(self, a, b, lab=""):
        assert a[0] == b[0] or a[1] == b[1], (a, b)
        self.L.append(f"N {a[0]} {a[1]} {b[0]} {b[1]} {{lab={lab}}}")

    def path(self, pts, lab=""):
        for a, b in zip(pts, pts[1:]):
            if a != b:
                self.wire(a, b, lab)

    def inst(self, sym, x, y, rot, flip, props):
        self.L.append(f"C {{{sym}}} {x} {y} {rot} {flip} {{{props}}}")

    def text(self, s, x, y, size=0.4):
        self.L.append(f"T {{{s}}} {x} {y} 0 0 {size} {size} {{}}")


def sheet():
    s = Sheet()
    sp = lambda n: P((0, 0), SLOT[n])
    # ---- DUT, pad parts
    s.inst("slot_16.sym", 0, 0, 0, 0, "name=x1")
    s.inst("gf180mcu_IOPadSingle2Diff.sym", P0[0], P0[1], 0, 1, "name=XP0")
    s.inst("gf180mcu_IOPadDiff2Single.sym", P1[0], P1[1], 0, 0, "name=XP1")
    p0 = lambda n: (P0[0] - P0PIN[n][0], P0[1] + P0PIN[n][1])     # flipped
    p1 = lambda n: P(P1, P1PIN[n])
    # ---- input pad part: slot pins -> XP0 core-edge pins through vertical channels (crossings minimised)
    nets0 = ["outp", "outn", "vcm", "vref", "vbp", "x", "y"]
    chans = [220 + 40 * i for i in range(7)]
    segs = {n: (sp(f"s16_an_0_{n}")[1], p0(n)[1]) for n in nets0}

    def crossings(assign):
        c = 0
        for a, b in itertools.permutations(nets0, 2):
            ca, cb = assign[a], assign[b]
            if ca < cb:
                ysA, ypA = segs[a]; ysB, ypB = segs[b]
                lo, hi = sorted((ysA, ypA))
                c += lo < ysB < hi
                lo, hi = sorted((ysB, ypB))
                c += lo < ypA < hi
        return c
    best = min((dict(zip(nets0, perm)) for perm in itertools.permutations(chans)), key=lambda a: (crossings(a), [a[n] for n in nets0]))
    labs0 = {"vcm": "vcm", "vref": "vref"}
    for n in nets0:
        a, b, cx = sp(f"s16_an_0_{n}"), p0(n), best[n]
        s.path([a, (cx, a[1]), (cx, b[1]), b], labs0.get(n, f"s0_{n}"))
    for n, lab in labs0.items():   # name the two reference nets (the B sources read them)
        a = sp(f"s16_an_0_{n}")
        s.inst("devices/lab_wire.sym", a[0] + 30, a[1], 0, 0, f"name=lw_{n} sig_type=std_logic lab={lab}")
    # ---- xc / yc (the M1 / M2 drains, all six DDA units in the pad cell since l2-input-pad 5e599e47): slot bottom pins <->
    #      XP0 bottom pins, short stubs with labels (a wire would cross the output pad part)
    for n in ("xc", "yc"):
        for q, nm in ((sp(f"s16_an_0_{n}"), f"s_{n}"), (p0(n), f"p_{n}")):
            s.wire(q, (q[0], q[1] + 20), f"s0_{n}")
            s.inst("devices/lab_pin.sym", q[0], q[1] + 20, 1, 1, f"name=l{nm} sig_type=std_logic lab=s0_{n}")
    # ---- output pad part: straight wires (same row order)
    for n in ["en_hvd", "vfb", "vabp", "a", "vcn2", "b", "vabn"]:
        a, b = sp(f"s16_an_1_{n}"), p1(n)
        assert a[1] == b[1]
        s.wire(a, b, "en_hvd" if n == "en_hvd" else f"s1_{n}")
    a = sp("s16_an_1_en_hvd")
    s.inst("devices/lab_wire.sym", a[0] + 30, a[1], 0, 0, "name=lw_en_hvd sig_type=std_logic lab=en_hvd")
    # ---- dig_out: short stubs with labels
    for k in range(12):
        a = sp(f"dig_out{k}")
        s.wire(a, (a[0] + 40, a[1]), f"do{k}")
        s.inst("devices/lab_pin.sym", a[0] + 40, a[1], 0, 1, f"name=ldo{k} sig_type=std_logic lab=do{k}")
    # ---- pad stimulus (input pad: vref + 0.1 V) and load (output pad: 1 kOhm)
    a = p0("pad"); bx = a[0] + 160          # source resistance 50 Ohm as the pad decks (Rsrc, horizontal)
    s.wire(a, (a[0] + 40, a[1]), "padin")
    s.inst("devices/res.sym", a[0] + 70, a[1], 1, 0, "name=Rsrc value=50 m=1")
    s.wire((a[0] + 100, a[1]), (bx, a[1]), "padsrc")
    s.inst("devices/lab_wire.sym", bx - 20, a[1], 0, 1, "name=lw_padsrc sig_type=std_logic lab=padsrc")
    s.inst("devices/bsource.sym", bx, a[1] + 30, 0, 0, 'name=Bpad VAR=V FUNC="v(vref)+0.1" m=1')
    s.inst("devices/gnd.sym", bx, a[1] + 60, 0, 0, "name=lg_pad lab=0")
    s.inst("devices/lab_wire.sym", a[0] + 20, a[1], 0, 0, "name=lw_padin sig_type=std_logic lab=padin")
    a = p1("pad"); rx = a[0] + 80
    s.wire(a, (rx, a[1]), "padout")
    s.inst("devices/res.sym", rx, a[1] + 30, 0, 0, "name=Rload value=1k m=1")
    s.inst("devices/gnd.sym", rx, a[1] + 60, 0, 0, "name=lg_load lab=0")
    s.inst("devices/lab_wire.sym", a[0] + 40, a[1], 0, 0, "name=lw_padout sig_type=std_logic lab=padout")
    # ---- pad grounds (local), pad supplies up to the rails
    for nm, pf in (("p0", p0), ("p1", p1)):
        for pin in ("DVSS", "VSS"):
            q = pf(pin)
            s.inst("devices/gnd.sym", q[0], q[1], 0, 0, f"name=lg_{nm}_{pin.lower()} lab=0")
        s.path([pf("DVDD"), (pf("DVDD")[0], RAIL["ring"])], "ring")
        s.path([pf("VDD"), (pf("VDD")[0], RAIL["vddd"])], "vddd")
    # ---- source row (left to right) and the GND bus
    X0 = -6000
    sup = [("Vddd", "vddd", "\\{pv3\\}"), ("Vring", "ring", "\\{pv5\\}"),
           ("V5", "vdd_5v0", "PWL(0 0 5u \\{pv5\\})"), ("V3", "vdd_3v3", "PWL(0 0 5u \\{pv3\\})")]
    right_end = {"vddd": p1("VDD")[0], "ring": p1("DVDD")[0], "vdd_5v0": sp("vdd_5v0")[0], "vdd_3v3": sp("vdd_3v3")[0]}
    x = X0
    for name, net, val in sup:
        s.inst("devices/vsource.sym", x, YSRC, 0, 0, f'name={name} value="{val}" savecurrent=false')
        s.path([(x, YSRC - 30), (x, RAIL[net]), (right_end[net], RAIL[net])], net)
        s.inst("devices/lab_wire.sym", x + 60, RAIL[net], 0, 0, f"name=lw_{net}_l sig_type=std_logic lab={net}")
        s.inst("devices/lab_wire.sym", right_end[net] - 60, RAIL[net], 0, 1, f"name=lw_{net}_r sig_type=std_logic lab={net}")
        x += 140
    for net in ("vdd_3v3", "vdd_5v0"):
        q = sp(net)
        s.wire(q, (q[0], RAIL[net]), net)
    x += 20
    dig = [("Ven", "enable", "PWL(0 0 5u 0 10u \\{pv3*ben\\})")] + \
          [(f"Vd{k}", f"dig_in{k}", f"\\{{pv3*b{k}\\}}") for k in range(7)]
    def put_dig(items, x):
        for name, pin, val in items:
            net = "enable" if pin == "enable" else f"d{pin[6:]}"
            q = sp(pin)
            s.inst("devices/vsource.sym", x, YSRC, 0, 0, f'name={name} value="{val}" savecurrent=false')
            s.path([(x, YSRC - 30), (x, q[1]), q], net)
            s.inst("devices/lab_wire.sym", x + 60, q[1], 0, 0, f"name=lw_{net} sig_type=std_logic lab={net}")
            x += 140
        return x
    x = put_dig(dig, x)
    x += 20
    RXS = [-600, -480, -600, -480]   # series resistors of the bus drives (horizontal, rot 1: M left, P right), staggered
    bus = [("Bf0", "analog_bus0", "bsource", 'VAR=V FUNC="v(vcm)+0.2" m=1', "Rf0", "\\{rfeed\\}", "f0"),
           ("Bf1", "analog_bus1", "bsource", 'VAR=V FUNC="v(vcm)-0.2" m=1', "Rf1", "\\{rfeed\\}", "f1"),
           ("Ve2", "analog_bus2", "vsource", 'value=1.25 savecurrent=false', "Re2", "\\{rext\\}", "e2"),
           ("Ve3", "analog_bus3", "vsource", 'value=0.55 savecurrent=false', "Re3", "\\{rext\\}", "e3")]
    for (name, pin, sym, props, rname, rval, drv), RX in zip(bus, RXS):
        q = sp(pin)
        net = f"bus{pin[-1]}"
        s.inst(f"devices/{sym}.sym", x, YSRC, 0, 0, f"name={name} {props}")
        s.path([(x, YSRC - 30), (x, q[1]), (RX - 30, q[1])], drv)
        s.inst("devices/lab_wire.sym", x + 60, q[1], 0, 0, f"name=lw_{drv} sig_type=std_logic lab={drv}")
        s.inst("devices/res.sym", RX, q[1], 1, 0, f"name={rname} value={rval} m=1")
        s.wire((RX + 30, q[1]), q, net)
        s.inst("devices/lab_wire.sym", q[0] - 40, q[1], 0, 1, f"name=lw_{net} sig_type=std_logic lab={net}")
        x += 140
    x += 20
    # 13 Dec (switch matrix): dig_in7..23 (pins below the buses: their sources after the bus drives, nested), the
    # harness bias currents ibias0 / ibias1 (0 A: harness current off) and vbias (1.0 V)
    x = put_dig([(f"Vd{k}", f"dig_in{k}", f"\\{{pv3*b{k}\\}}") for k in range(7, 24)], x)
    for name, pin, kind, val, net in (("Ib0", "ibias0", "isource", "0", "ib0"), ("Ib1", "ibias1", "isource", "0", "ib1"),
                                      ("Vvb", "vbias", "vsource", "1.0", "vb")):
        q = sp(pin)
        s.inst(f"devices/{kind}.sym", x, YSRC, 0, 0, f'name={name} value={val}' + (" savecurrent=false" if kind == "vsource" else ""))
        s.path([(x, YSRC - 30), (x, q[1]), q], net)
        s.inst("devices/lab_wire.sym", x + 60, q[1], 0, 0, f"name=lw_{net} sig_type=std_logic lab={net}")
        x += 140
    assert x < -700, x
    for k, rx_ in ((0, -360), (1, -280)):   # meters on bus0 / bus1 (100 MOhm, as slot_modes)
        q = sp(f"analog_bus{k}")
        s.inst("devices/res.sym", rx_, YSRC, 0, 0, f"name=Rb{k} value=100Meg m=1")
        s.wire((rx_, YSRC - 30), (rx_, q[1]), f"bus{k}")
    s.wire((X0, YGND), (sp("vss_5v0")[0], YGND), "0")
    for net in ("vss_3v3", "vss_5v0"):
        q = sp(net)
        s.wire(q, (q[0], YGND), "0")
    s.inst("devices/gnd.sym", X0 - 60, YGND, 0, 0, "name=lg_bus lab=0")
    s.wire((X0 - 60, YGND), (X0, YGND), "0")
    # ---- texts
    s.text("slot_16: references and supply currents per mode (CACE template, task V row 6)", X0, -1300, 0.8)
    s.text("Written by scripts/g2slot/cace_slot16.py: edit the generator, not this sheet.\n"
           "DUT x1 = slot_16 (schematic view: netlist of slot_16.sch; rcx view: the extracted delivered slot_16).\n"
           "XP0 / XP1: the input / output pad parts (templates/pad_parts.spice), loads of the slot's core-edge pins.\n"
           "Power-up transient (owner 13 Dec): vdd_3v3 and vdd_5v0 ramp 0 -> V in 5 us, enable 5 -> 10 us, 120 us; values = averages\n"
           "over 96 .. 120 us. The DC op was ill-conditioned at some corners (several DC states). MOS caps linear 2.0 / 2.1 fF/um2\n"
           "(templates/caps_lin.spice, as slot_modes.py): the PDK form stalls transients; the end values do not depend on C(V).\n"
           "Mode (condition mode): 0 default (OA) 1 bandgap 2 swap 3 mon 4 feed (bus0/1 = vcm +- 0.2 V via 1 kOhm)\n"
           "5 ext (bus2/3 = 1.25 / 0.55 V via 10 kOhm) 6 disabled. Input pad: vref + 0.1 V through 50 Ohm; output pad: 1 kOhm.",
           X0, -1200, 0.4)
    # ---- code blocks
    model = ("* ---- MOS capacitors linear, BEFORE the PDK libraries (ngspice keeps the first .subckt of a name)\n"
             ".include CACE\\{templates\\}/caps_lin.spice\n"
             "* ---- gf180mcuD models: MOS corner and resistor corner varied independently (conditions corner_mos,\n"
             "*      corner_r); MOS-cap, BJT, diode corners typical\n"
             ".include CACE\\{PDK_ROOT\\}/CACE\\{PDK\\}/libs.tech/ngspice/design.ngspice\n"
             ".lib CACE\\{PDK_ROOT\\}/CACE\\{PDK\\}/libs.tech/ngspice/sm141064.ngspice CACE\\{corner_mos=typical\\}\n"
             ".lib CACE\\{PDK_ROOT\\}/CACE\\{PDK\\}/libs.tech/ngspice/sm141064.ngspice res_CACE\\{corner_r=typical\\}\n"
             ".lib CACE\\{PDK_ROOT\\}/CACE\\{PDK\\}/libs.tech/ngspice/sm141064.ngspice moscap_typical\n"
             ".lib CACE\\{PDK_ROOT\\}/CACE\\{PDK\\}/libs.tech/ngspice/sm141064.ngspice bjt_typical\n"
             ".lib CACE\\{PDK_ROOT\\}/CACE\\{PDK\\}/libs.tech/ngspice/sm141064.ngspice diode_typical\n"
             ".include CACE\\{PDK_ROOT\\}/CACE\\{PDK\\}/libs.ref/gf180mcu_as_sc_mcu7t3v3/spice/gf180mcu_as_sc_mcu7t3v3.spice\n"
             "* ---- the pad parts (loads of the slot's core-edge pins)\n"
             ".include CACE\\{templates\\}/pad_parts.spice")
    params = ("* ---- supplies and mode -> dig_in bits of the switch matrix (13 Dec; S16_SWITCH_MATRIX_MODES section 2):\n"
              "*      SIG 2:0, BIN 4:3, BOUT 6:5, BRB 8:7, IREF 10:9, VCM 14:13, VREF 16:15, MON 18:17, KEY 21:20 (20 = 1, 21 = 0)\n"
              "*      mode 0 OA, straight; 1 bandgap (BIN = BOUT = BRB = 01); 2 swap (SIG 001); 3 mon (SIG 100: straight,\n"
              "*      tapped to bus 0 / 1); 4 feed (SIG 011: bus to the output pad, input pad off); 5 ext (VCM 10: vcm from\n"
              "*      bus 2; vref stays on the replica, VCM wins); 6 disabled (enable 0)\n"
              "* supply parameters pv3 / pv5: a parameter named like a net (vdd3 / vdd5 in the switch matrix) replaces that net in ngspice\n"
              ".param pv3=CACE\\{vdd3=3.3\\} pv5=CACE\\{vdd5=5.0\\} mode=CACE\\{mode=0\\}\n"
              ".param ben = \\{mode==6 ? 0 : 1\\}\n"
              ".param b0 = \\{mode==2 || mode==4 ? 1 : 0\\}\n"
              ".param b1 = \\{mode==4 ? 1 : 0\\}\n"
              ".param b2 = \\{mode==3 ? 1 : 0\\}\n"
              ".param b3 = \\{mode==1 ? 1 : 0\\} b4 = 0 b5 = \\{mode==1 ? 1 : 0\\} b6 = 0 b7 = \\{mode==1 ? 1 : 0\\} b8 = 0\n"
              ".param b9 = 0 b10 = 0 b11 = 0 b12 = 0 b13 = 0 b14 = \\{mode==5 ? 1 : 0\\} b15 = 0 b16 = 0 b17 = 0 b18 = 0 b19 = 0\n"
              ".param b20 = 1 b21 = 0 b22 = 0 b23 = 0\n"
              ".param rfeed = \\{mode==4 ? 1e3 : 1e12\\}\n"
              ".param rext = \\{mode==5 ? 1e4 : 1e12\\}")
    ng = (".include CACE\\{DUT_path\\}\n.temp CACE\\{temp\\}\n"
          "* power-up transient; no KLU; rshunt as slot_modes.py\n"
          ".option savecurrents=0 rshunt=1e12\n.control\ntran 0.5u 120u 0 0.2u\n"
          "* a_*: a meas named like a node would shadow it\n"
          + "".join(f"meas tran a_{n} avg {e} from=96u to=120u\n" for n, e in (("vcm", "v(vcm)"), ("vref", "v(vref)"), ("enh", "v(en_hvd)"),
                    ("i5", "i(V5)"), ("i3", "i(V3)"), ("ir", "i(Vring)"), ("id", "i(Vddd)"), ("po", "v(padout)")))
          + "* SI units (A, V): CACE scales to the deck's display units (uA, nA)\n"
          "let Vcm = a_vcm\nlet Vref = a_vref\nlet Ven_hvd = a_enh\nlet Ivdd5 = -a_i5\nlet Ivdd3 = -a_i3\n"
          "let Iring = -a_ir\nlet Ivddd = -a_id\nlet Vpadout = a_po\n"
          "echo $&Vcm $&Vref $&Ven_hvd $&Ivdd5 $&Ivdd3 $&Iring $&Ivddd $&Vpadout > CACE\\{filename\\}_CACE\\{N\\}.data\n"
          ".endc")
    s.inst("devices/code_shown.sym", X0, 1060, 0, 0, f'name=MODEL only_toplevel=true\nvalue="\n{model}\n"')
    s.inst("devices/code_shown.sym", X0 + 1500, 1060, 0, 0, f'name=PARAMS only_toplevel=true\nvalue="\n{params}\n"')
    s.inst("devices/code_shown.sym", X0 + 2700, 1060, 0, 0, f'name=NGSPICE simulator=ngspice only_toplevel=true\nvalue="\n{ng}\n"')
    head = "v {xschem version=3.4.8RC file_version=1.3}\nG {}\nK {}\nV {}\nS {}\nF {}\nE {}\n"
    return head + "\n".join(s.L) + "\n", best


# ---------------------------------------------------------------- the deck
# Representative subset (owner, 4 Dec 2026 ~16:10 UTC, relayed by the coordinator: "Hold off on the full deck, choose
# representative subsets (a few dozen, not 6000+)"). 39 cases, the same on every view. Each entry:
# (group, reason, corner_mos, corner_r, temp, vdd3, vdd5, modes). One CACE parameter per entry (CACE takes the cartesian
# product of a parameter's conditions; one point per parameter keeps the subset exact and the limits per point).
SUBSET = [
    ("A", "nominal", "typical", "typical", 27, 3.3, 5.0, [0, 1]),
    ("A", "nominal, the other modes", "typical", "typical", 27, 3.3, 5.0, [2, 3, 4, 5]),
    ("A", "nominal, disabled", "typical", "typical", 27, 3.3, 5.0, [6]),
    ("A", "nominal at the 3.3 V ring", "typical", "typical", 27, 3.3, 3.3, [0, 1]),
] + [
    ("B", "mixed MOS x R (the resistor-tied corners never ran these)", m, r, t, 3.3, 3.0, [0, 1])
    for m, r in (("ss", "ff"), ("ff", "ss")) for t in (-40, 27, 125)
] + [
    ("B", "mixed MOS x R at the highest supply", m, r, t, 3.3, 5.5, [0, 1])
    for m, r in (("ss", "ff"), ("ff", "ss")) for t in (-40, 125)
] + [
    ("C", "slow extreme, lowest supplies (currents, vref)", "ss", "ss", 125, 3.0, 3.0, [0, 1]),
    ("C", "fast extreme, highest supplies, cold (currents)", "ff", "ff", -40, 3.6, 5.5, [0, 1]),
    ("C", "fast extreme, highest supplies, hot (currents)", "ff", "ff", 125, 3.6, 5.5, [0]),
    ("D", "skewed MOS corner sf once", "sf", "typical", 27, 3.3, 5.0, [0]),
    ("D", "skewed MOS corner fs once", "fs", "typical", 27, 3.3, 5.0, [0]),
    ("E", "en_ctrl static current, vdd_3v3 > vdd_5v0 (limit 2 uA)", "ff", "ff", 125, 3.6, 3.0, [6]),
    ("E", "en_ctrl static current, vdd_3v3 <= vdd_5v0 (limit 240 nA)", "ff", "ff", 125, 3.6, 5.5, [6]),
    ("E", "en_ctrl static current, vdd_3v3 > vdd_5v0 at the 3.3 V ring (limit 2 uA)", "ff", "ff", 125, 3.6, 3.3, [6]),
]
# SPEC (docs/SPEC.md): pad_ref_rb Vcm band by vdd_5v0 (3.0 V: 1.03..1.15; 3.3 / 5.0 / 5.5 V: 1.03..1.25) and Vref band by
# temperature (-40: 0.10..1.15; 27: 0.13..1.20; 125: 0.37..1.28), applied in modes 0 / 1 (the slot's own replica bias
# drives the pads; mode 5 forces them from outside, mode 6 is off). en_ctrl static current on vdd_3v3, slot disabled
# (owner 4 Dec ~15:58 UTC, SPEC pvt_params on migration f5581c61): 240 nA while vdd_3v3 <= vdd_5v0, 2 uA while
# vdd_3v3 > vdd_5v0; applied in mode 6 to the whole slot's vdd_3v3 (only the enable control and two inverters of
# d2s_slot are on vdd_3v3). Everything else is reported without a limit.
VCM = {3.0: (1.03, 1.15), 3.3: (1.03, 1.25), 5.0: (1.03, 1.25), 5.5: (1.03, 1.25)}
VREF = {-40: (0.10, 1.15), 27: (0.13, 1.20), 125: (0.37, 1.28)}
OUTS = ["Vcm", "Vref", "Ven_hvd", "Ivdd5", "Ivdd3", "Iring", "Ivddd", "Vpadout"]
MODE_NAMES = {0: "OA", 1: "bandgap", 2: "swap", 3: "mon", 4: "feed", 5: "ext", 6: "disabled"}


def case_name(g, m, r, t, v3, v5, modes):
    tt = f"m{-t}" if t < 0 else f"{t}"
    ms = "".join(map(str, modes))
    return f"{g}_{m}_{r}_{tt}C_{str(v3).replace('.', 'v')}_{str(v5).replace('.', 'v')}_mode{ms}"


def res(name, disp, desc, unit, lo="any", hi="any"):
    return (f"      {name}:\n        display: {json.dumps(disp)}\n        description: {json.dumps(desc)}\n        unit: {unit}\n"
            f"        minimum: {{value: {lo}}}\n        typical: {{value: any}}\n        maximum: {{value: {hi}}}\n")


def limits(t, v3, v5, modes):
    """the SPEC limits of one subset point: {output: (min, max, source)}"""
    out = {}
    if set(modes) <= {0, 1}:
        lo, hi = VCM[v5]; out["Vcm"] = (lo, hi, f"SPEC pad_ref_rb vcm band at vdd_5v0 {v5} V")
        lo, hi = VREF[t]; out["Vref"] = (lo, hi, f"SPEC pad_ref_rb vref band at {t} C")
    if modes == [6]:
        lim = 240 if v3 <= v5 else 2000
        out["Ivdd3"] = ("any", lim, f"SPEC en_ctrl static current, slot disabled, vdd_3v3 {'<=' if v3 <= v5 else '>'} "
                                    f"vdd_5v0: {lim} nA (owner 4 Dec)")
    return out


DESC = {
    "Vcm": ("Vcm", "s16_an_0_vcm", "V"), "Vref": ("Vref", "s16_an_0_vref", "V"),
    "Ven_hvd": ("Output pad enable", "s16_an_1_en_hvd; high = the output stage is on", "V"),
    "Ivdd5": ("Slot vdd_5v0 current", "whole slot, from vdd_5v0", "uA"),
    "Ivdd3": ("Slot vdd_3v3 current", "whole slot, from vdd_3v3", "nA"),
    "Iring": ("Pad ring current", "both pad parts' DVDD (the pads' current, not the slot's; includes 1 kOhm load)", "uA"),
    "Ivddd": ("Pad VDD current", "the pads' 3.3 V VDD", "uA"),
    "Vpadout": ("Output pad voltage", "pad_out into 1 kOhm", "V"),
}


def deck_yaml():
    y = ["# SPDX-FileCopyrightText: 2026 Christoph Maier", "# SPDX-License-Identifier: Apache-2.0",
         "#--------------------------------------------------------------",
         "# CACE deck slot_16 (task V row 6, g2-slot): the slot's references vcm / vref with the MOS and the resistor corner",
         "# varied independently, and the whole-slot supply currents per mode, at a REPRESENTATIVE SUBSET of 39 cases",
         "# (owner, 4 Dec: \"choose representative subsets (a few dozen, not 6000+)\"); the subset and the reason for each",
         "# case: README.md next to this file. Written by scripts/g2slot/cace_slot16.py with its template; edit the generator.",
         "# Analysis: power-up transient (owner 13 Dec; the DC op was ill-conditioned), see the template's notes. Limits: docs/SPEC.md only, per",
         "# case; outputs without a SPEC limit are reported ('any'). Views: -s schematic, -s rcx (netlist/rcx/slot_16.spice =",
         "# the extracted delivered slot_16 of claude/l2-slot). MOS-cap, BJT and diode corners are typical in every case.",
         "#--------------------------------------------------------------", "",
         "name: slot_16", "description: Slot 16 as delivered - references (vcm, vref) and supply currents per mode, representative subset",
         "PDK: gf180mcuD", "cace_format: 5.2", "",
         "authorship:", "  designer: Christoph Maier", "  creation_date: December 4, 2026", "  license: Apache-2.0", "",
         "paths:", "  root: ../..", "  schematic: schematic/xschem", "  netlist: verification/cace/netlist",
         "  templates: verification/cace/templates", "  documentation: verification/cace/_docs",
         "  runs: verification/cace/runs", "  layout: ../../handoff/gf180_cm_slot16/final/gds", "", "pins:"]
    for n, d, t, di in [("vdd_3v3", "Slot 3.3 V supply", "power", "inout"), ("vss_3v3", "Slot 3.3 V ground", "ground", "inout"),
                        ("vdd_5v0", "Slot 5 V supply (the ring behind its switch)", "power", "inout"),
                        ("vss_5v0", "Slot 5 V ground", "ground", "inout"), ("enable", "Harness enable, 3.3 V", "digital", "input")]:
        y += [f"  {n}:", f"    description: {d}", f"    type: {t}", f"    direction: {di}"]
    y += ["", "default_conditions:",
          "  vdd3:\n    description: Slot vdd_3v3 (and the pads' VDD)\n    display: vdd_3v3\n    unit: V\n    typical: 3.3",
          "  vdd5:\n    description: Slot vdd_5v0 (and the ring)\n    display: vdd_5v0\n    unit: V\n    typical: 5.0",
          "  mode:\n    description: 0 default (OA reference) 1 bandgap 2 swap 3 mon 4 feed 5 ext 6 disabled\n    display: Mode\n    typical: 0",
          "  corner_mos:\n    description: MOS corner (sm141064.ngspice)\n    display: Corner MOS\n    typical: typical",
          "  corner_r:\n    description: Resistor corner (sm141064.ngspice res_*), independent of the MOS corner\n    display: Corner R\n    typical: typical",
          "  temp:\n    description: Temperature\n    display: Temperature\n    unit: °C\n    typical: 27",
          "", "parameters:"]
    for g, why, m, r, t, v3, v5, modes in SUBSET:
        lim = limits(t, v3, v5, modes)
        y.append(f"  {case_name(g, m, r, t, v3, v5, modes)}:")
        y.append(f"    description: {json.dumps(f'[{g}] {why}: MOS {m}, R {r}, {t} C, vdd_3v3 {v3} V, vdd_5v0 {v5} V, modes ' + ', '.join(MODE_NAMES[k] for k in modes))}")
        y.append("    spec:")
        for o in OUTS:
            disp, desc, unit = DESC[o]
            if o in lim:
                lo, hi, src = lim[o]
                y.append(res(o, disp, f"{desc}; limit: {src}", unit, lo, hi).rstrip("\n"))
            else:
                y.append(res(o, disp, f"{desc}; no SPEC limit", unit).rstrip("\n"))
        y.append("    tool:\n      ngspice:\n        template: slot_16_tb_modes.sch\n        format: ascii\n        suffix: .data\n"
                 f"        variables: [{', '.join(OUTS)}]")
        y.append(f"    conditions:\n      mode:\n        enumerate: [{', '.join(map(str, modes))}]\n"
                 f"      vdd3:\n        typical: {v3}\n      vdd5:\n        typical: {v5}\n"
                 f"      corner_mos:\n        typical: {m}\n      corner_r:\n        typical: {r}\n      temp:\n        typical: {t}")
    return "\n".join(y) + "\n"


def readme():
    n = sum(len(c[-1]) for c in SUBSET)
    L = ["# CACE deck `slot_16`: references and supply currents (task V row 6, g2-slot)", "",
         "Written by `scripts/g2slot/cace_slot16.py` (with `slot_16.yaml`, `templates/slot_16_tb_modes.sch`, ",
         "`templates/pad_parts.spice` and the two primitive pad-part symbols); edit the generator.", "",
         "**Representative subset, owner 4 Dec** (\"Hold off on the full deck, choose representative subsets (a few dozen, not",
         f"6000+)\"): {n} cases, the same on the schematic and the rcx view so the two compare case for case. No full-grid",
         "run exists (the first full-grid design used a transient that stalls; it was never run beyond a 5-case smoke test).", "",
         "Rerun (from `macros/slot_16/verification/cace/`):", "",
         "```", "cace slot_16.yaml -s schematic -j 4 --no-plot", "touch netlist/rcx/slot_16.spice   # newer than the GDS: CACE uses it, does not re-extract", "cace slot_16.yaml -s rcx -j 4 --no-plot", "```", "",
         "| # | Group | Reason | MOS | R | T (C) | vdd_3v3 | vdd_5v0 | Modes |", "| ---: | --- | --- | --- | --- | ---: | ---: | ---: | --- |"]
    for i, (g, why, m, r, t, v3, v5, modes) in enumerate(SUBSET, 1):
        L.append(f"| {i} | {g} | {why} | {m} | {r} | {t} | {v3} | {v5} | {', '.join(f'{k} {MODE_NAMES[k]}' for k in modes)} |")
    L += ["", "Modes: 0 default (OA reference), 1 bandgap (key + dig_in6), 2 swap, 3 mon, 4 feed (bus0/1 = vcm +- 0.2 V",
          "through 1 kOhm), 5 ext (bus2/3 = 1.25 / 0.55 V through 10 kOhm), 6 disabled (enable 0).", "",
          "Analysis (owner 13 Dec): power-up transient, as the chip comes up: vdd_3v3 and vdd_5v0 ramp 0 -> V in 5 us, enable",
          "5 -> 10 us, 120 us; values are averages over 96 .. 120 us. Until 13 Dec the deck used the DC operating point, which",
          "turned out ill-conditioned at some corners (several DC states: latching shifters, keepers, two reference start-up",
          "loops; tight tolerances gave non-convergence, a negative supply current and a factor-2 spread). The transient stalled",
          "before on the PDK's expression form of cap_nmos_06v0_b, and l2-output-pad's charge form left some corners crawling",
          "for > 10 min; the template includes linear MOS caps first (`templates/caps_lin.spice`, 2.0 / 2.1 fF/um2, as",
          "`scripts/g2slot/slot_modes.py`). The averaged end values do not depend on C(V); the power-up sequence sets the state.", "",
          "Limits (docs/SPEC.md only): Vcm / Vref bands of pad_ref_rb in modes 0 / 1; the en_ctrl static current on",
          "vdd_3v3 with the slot disabled (mode 6): 240 nA while vdd_3v3 <= vdd_5v0, 2 uA while vdd_3v3 > vdd_5v0 (owner",
          "4 Dec). The reference currents themselves are slot-internal (no port, no ammeter) and are not in this deck.",
          "Everything else is reported without a limit."]
    return "\n".join(L) + "\n"


def caps_lin():
    """the MOS capacitors as linear capacitors for the transient (as scripts/g2slot/slot_modes.py): the PDK's expression form
    of cap_nmos_06v0_b stalls ngspice transients, and its charge form (l2-output-pad's cap_nmos_06v0_bq) left some corners
    crawling for > 10 min; the averaged end values do not depend on C(V), only the power-up sequence sets the state"""
    return ("* caps_lin.spice: WRITTEN BY scripts/g2slot/cace_slot16.py, do not edit.\n"
            "* cap_nmos_06v0_b / cap_nmos_06v0 as linear capacitors under the PDK names (included before the PDK libraries: ngspice\n"
            "* keeps the first .subckt of a name). 2.0 / 2.1 fF/um2 = the models' value between 0.5 and 1.5 V (slot_modes.py).\n"
            ".subckt cap_nmos_06v0_b 1 2 c_length=l c_width=w dtemp=0\nC1 1 2 {2.0e-3*c_length*c_width}\n.ends cap_nmos_06v0_b\n"
            ".subckt cap_nmos_06v0 1 2 c_length=l c_width=w dtemp=0\nC1 1 2 {2.1e-3*c_length*c_width}\n.ends cap_nmos_06v0\n")


def files():
    pp, need = pad_parts()
    sch, best = sheet()
    return {f"{TPL}/caps_lin.spice": caps_lin(), f"{TPL}/pad_parts.spice": pp, f"{TPL}/slot_16_tb_modes.sch": sch, f"{DECK}/slot_16.yaml": deck_yaml(), f"{DECK}/README.md": readme(),
            **{f"{TPL}/{n}.sym": pad_sym(n) for n in TOPS}}, need, best


def netcheck():
    """netlist the template as CACE does (PDK xschemrc, the templates folder, slot_16.sym as a primitive) and check every
    connection of x1 / XP0 / XP1 by pin name; returns a list of errors"""
    import shutil, subprocess, tempfile
    d = tempfile.mkdtemp()
    shutil.copy(f"{TPL}/slot_16_tb_modes.sch", d)
    open(f"{d}/slot_16.sym", "w").write(open(f"{ROOT}/macros/slot_16/schematic/xschem/slot_16.sym").read()
                                         .replace("type=subcircuit", "type=primitive"))
    tcl = f"append XSCHEM_LIBRARY_PATH :{d}/slot_16.sym ; append XSCHEM_LIBRARY_PATH :{TPL}"
    subprocess.run(["xschem", "-n", "-s", "-r", "-x", "-q", "--tcl", tcl, "--rcfile",
                    "/foss/pdks/gf180mcuD/libs.tech/xschem/xschemrc", "-o", d, "-N", "tb.spice", f"{d}/slot_16_tb_modes.sch"],
                   cwd=d, capture_output=True, text=True, env=dict(os.environ, PWD=d))
    t = open(f"{d}/tb.spice").read().replace("\n+", " ")
    if "IS MISSING" in t:
        return ["missing symbol"]
    pins = {"x1": list(SLOT), "XP0": list(P0PIN), "XP1": list(P1PIN)}
    con = {}
    for l in t.split("\n"):
        k = l.split()
        if k and k[0] in pins:
            con[k[0]] = dict(zip(pins[k[0]], k[1:]))
    exp = [("x1", "vdd_3v3", "=vdd_3v3"), ("x1", "vdd_5v0", "=vdd_5v0"), ("x1", "vss_3v3", "=0"), ("x1", "vss_5v0", "=0"),
           ("x1", "enable", "=enable"), ("x1", "s16_an_0_vcm", "=vcm"), ("x1", "s16_an_0_vref", "=vref"),
           ("x1", "s16_an_1_en_hvd", "=en_hvd"), ("XP0", "DVDD", "=ring"), ("XP0", "VDD", "=vddd"), ("XP0", "DVSS", "=0"),
           ("XP0", "VSS", "=0"), ("XP0", "pad", "=padin"), ("XP1", "DVDD", "=ring"), ("XP1", "VDD", "=vddd"),
           ("XP1", "DVSS", "=0"), ("XP1", "VSS", "=0"), ("XP1", "pad", "=padout")]
    exp += [("x1", f"dig_in{k}", f"=d{k}") for k in range(24)] + [("x1", "ibias0", "=ib0"), ("x1", "ibias1", "=ib1"), ("x1", "vbias", "=vb")] + [("x1", f"analog_bus{k}", f"=bus{k}") for k in range(4)]
    exp += [("x1", f"dig_out{k}", f"=do{k}") for k in range(12)]
    exp += [("x1", f"s16_an_0_{n}", f"XP0.{n}") for n in ["outp", "outn", "vcm", "vref", "vbp", "x", "y"]]
    exp += [("x1", f"s16_an_1_{n}", f"XP1.{n}") for n in ["en_hvd", "vfb", "vabp", "a", "vcn2", "b", "vabn"]]
    exp += [("x1", "s16_an_0_xc", "XP0.xc"), ("x1", "s16_an_0_yc", "XP0.yc"), ("x1", "s16_an_0_xc", "=s0_xc"), ("x1", "s16_an_0_yc", "=s0_yc")]
    errs = []
    for i, pin, want in exp:
        got = con.get(i, {}).get(pin)
        w = want[1:] if want.startswith("=") else con.get(want.split(".")[0], {}).get(want.split(".")[1])
        if got is None or got != w:
            errs.append(f"{i}.{pin} = {got}, expected {want} ({w})")
    small = {"Vddd": "vddd 0", "Vring": "ring 0", "V5": "vdd_5v0 0", "V3": "vdd_3v3 0", "Ven": "enable 0",
             **{f"Vd{k}": f"d{k} 0" for k in range(24)}, "Vvb": "vb 0", "Ib0": "ib0 0", "Ib1": "ib1 0", "Bf0": "f0 0", "Bf1": "f1 0", "Ve2": "e2 0", "Ve3": "e3 0",
             "Rf0": "bus0 f0", "Rf1": "bus1 f1", "Re2": "bus2 e2", "Re3": "bus3 e3", "Rb0": "bus0 0", "Rb1": "bus1 0",
             "Bpad": "padsrc 0", "Rsrc": "padin padsrc", "Rload": "padout 0"}
    seen = {}
    for l in t.split("\n"):
        k = l.split()
        if k and k[0] in small:
            seen[k[0]] = " ".join(k[1:3])
    for n, want in small.items():
        if sorted(seen.get(n, "").split()) != sorted(want.split()):
            errs.append(f"{n}: {seen.get(n)}, expected {want}")
    extra = [l.split()[0] for l in t.split("\n") if l and l[0] in "VBRvbrx" and l.split()[0] not in small and l.split()[0] != "x1"]
    if extra:
        errs.append(f"unexpected instances {extra}")
    nets = [n for i in con for n in con[i].values()]
    shared = {n for n in nets if nets.count(n) > 1}
    # every core-edge net joins exactly the slot and one pad part
    for n in ["outp", "outn", "vcm", "vref", "vbp", "x", "y"]:
        if nets.count(con["x1"][f"s16_an_0_{n}"]) != 2 + (n in ("vcm", "vref") and 0):
            errs.append(f"net of s16_an_0_{n} ({con['x1'][f's16_an_0_{n}']}) has {nets.count(con['x1'][f's16_an_0_{n}'])} instance pins")
    shutil.rmtree(d)
    return errs


def main(check):
    fs, need, best = files()
    bad = 0
    for p, t in fs.items():
        if check:
            same = os.path.isfile(p) and open(p).read() == t
            print(f"{'same' if same else 'DIFFERS'}: {os.path.relpath(p, ROOT)}")
            bad += not same
        else:
            os.makedirs(os.path.dirname(p), exist_ok=True)
            open(p, "w").write(t)
            print(f"wrote {os.path.relpath(p, ROOT)}")
    errs = netcheck()
    print(f"connection check of the template ({len(SLOT)} + {len(P0PIN)} + {len(P1PIN)} pins, 26 sources / resistors): {'PASS' if not errs else 'FAIL'}")
    for e in errs:
        print("    " + e)
    bad += len(errs)
    print(f"pad_parts: {len(need)} subcircuits ({', '.join(need)}); XP0 channels {best}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main("--check" in sys.argv[1:]))
