"""Testbench sheets of the project top (testbenches/xschem/), drawn with wires in the testbench style of the IHP sheets:
sources in one row at the bottom with their '-' on one GND bus, each '+' wired straight up to its rail or, as a
staircase, to the DUT pin it drives; supply rails across the top; load right of the output; code blocks bottom left,
title and notes top left. The DUT is the project top symbol (gf180_cm_ip__single2diff2single.sym), so every testbench
simulates the slot and both pads from the sheets' own hierarchy.

Each sheet is netlisted back with xschem and every instance's nets are compared with the table the sheet was drawn
from (TB[...]['nets']); then the netlist is simulated in testbenches/xschem/simulations with ngspice -b.
Usage: tb_sheets.py [tran|mode|powerup ...] [--draw-only]"""
import os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
import xs

TOP = "gf180_cm_ip__single2diff2single"
TBDIR = f"{xs.ROOT}/testbenches/xschem"
SIMDIR = f"{TBDIR}/simulations"
DX, DY = 3280, -900          # DUT origin
SRC_Y = -300                 # source row (centre); pins at -330 / -270
GND_Y = -220                 # GND bus
RAILS = {"vdd_5v0": -1400, "vdd_3v3": -1360, "vddd": -1320, "vdd5v0": -1280}
SUP_SRC = [("V5", "vdd_5v0", 0), ("V3", "vdd_3v3", 200), ("Vddd", "vddd", 400), ("Vring", "vdd5v0", 600)]
CTRL = ["enable"] + [f"dig_in{k}" for k in range(7)] + [f"analog_bus{k}" for k in range(4)] + ["s16_an_0"]
CTRL_X0, CTRL_PITCH = 720, 180
SRC_NAME = {"enable": "Ven", "s16_an_0": "Vin", **{f"dig_in{k}": f"Vd{k}" for k in range(7)},
            **{f"analog_bus{k}": f"Rb{k}" for k in range(4)}}   # Rb: 100 MOhm meters on the bus pins, as in the slot decks

MODEL = r"""
.include $::180MCU_MODELS/design.ngspice
.lib $::180MCU_MODELS/sm141064.ngspice typical
.lib $::180MCU_MODELS/sm141064.ngspice res_typical
.lib $::180MCU_MODELS/sm141064.ngspice bjt_typical
.lib $::180MCU_MODELS/sm141064.ngspice diode_typical
* standard cells of the slot glue (gf180mcu_as_sc_mcu7t3v3); std_inv_2 comes in through its symbol's spice_sym_def
.include $::env(PDK_ROOT)/$::env(PDK)/libs.ref/gf180mcu_as_sc_mcu7t3v3/spice/gf180mcu_as_sc_mcu7t3v3.spice
* MOS capacitors: linear stand-ins of 2.1 fF/um2 (the model's value near 1 V). The sm141064 moscap model is a
* voltage-dependent C expression that stops the transient at t = 0 (timestep too small); the slot decks do the same.
.subckt cap_nmos_06v0_b 1 2 c_length=1u c_width=1u
C1 1 2 \{2.1e-3*c_length*c_width\}
.ends
.subckt cap_nmos_06v0 1 2 c_length=1u c_width=1u
C1 1 2 \{2.1e-3*c_length*c_width\}
.ends
"""

MODE_WIN = [("default", 20, [("out_minus_vcm", "v(s16_an_1)-v(x1.s16_an_0_vcm)"),
             ("d2s_in", "v(x1.s16_an_1_vinp)-v(x1.s16_an_1_vinn)"), ("vbus0", "v(analog_bus0)"),
             ("vbus1", "v(analog_bus1)"), ("en3", "v(x1.s16_an_0_en_3v3)"), ("i5_ua", "-1e6*i(V5)")])]
MODE_WIN = [(n, t, MODE_WIN[0][2]) for n, t in (("default", 20), ("mon", 40), ("swap", 60), ("bg_select", 80),
                                                  ("disabled", 100))]
PUP_WIN = [(n, t, [("i5_ua", "-1e6*i(V5)"), ("i3_ua", "-1e6*i(V3)"), ("vout", "v(s16_an_1)"),
                   ("vcm_s", "v(x1.s16_an_0_vcm)"), ("en3", "v(x1.s16_an_0_en_3v3)")])
           for n, t in (("v5_on_v3_off", 30), ("all_on_enabled", 85), ("after_v3_drop", 125))]

def _windows(wins, span=9):
    """one vector per quantity (let), one 'meas avg' per quantity and window, one RESULT line per window"""
    out = [f"let {q} = {e}" for q, e in wins[0][2]]
    for i, (name, t0, qs) in enumerate(wins):
        for j, (q, _) in enumerate(qs):
            out.append(f"meas tran w{i}q{j} avg {q} from={t0}u to={t0 + span}u")
        out.append(f"echo RESULT {name} ({t0}-{t0 + span} us) " + " ".join(f"{q} $&w{i}q{j}" for j, (q, _) in enumerate(qs)))
    return "\n".join(out) + "\n"

TB = {
    "tran": dict(
        title="Round trip: sine into the S2D pad (s16_an[0]), out of the D2S pad (s16_an[1]); slot 16 in its default mode "
              "(enable = 1, dig_in = 0), pads biased by the slot's own references.",
        notes=["Supplies DC (ring vdd5v0 / vddd / vdd_3v3 / vdd_5v0 = 3.3 V, parameters in the NGSPICE block); enable "
               "DC high (the run starts from the enabled operating point; enable edges are in the _mode / _powerup "
               "testbenches); the sine (0.591 V = vref, 50 mV, 100 kHz) starts at 40 us.",
               "Load: 1 kOhm to a 1.1 V termination (the D2S pad's CACE load goes to vref, which is internal here) || 100 pF.",
               "Pass: s16_an_1 follows s16_an_0 - vref around the slot's vcm (1.10 V) with gain ~1."],
        src={"V5": "\\{v5\\}", "V3": "\\{v3\\}", "Vddd": "\\{vddd\\}", "Vring": "\\{vring\\}",
             "Ven": "\\{v3\\}", "Vin": "sin(\\{vin\\} 50m 100k 40u)",
             **{f"Vd{k}": "0" for k in range(7)}},
        ctrl=r"""
.param vring=3.3 vddd=3.3 v3=3.3 v5=3.3 vin=0.591 vterm=1.1
.temp 27
.option klu method=gear rshunt=1e12
.control
tran 0.1u 80u 0 0.2u
meas tran vi_max max v(s16_an_0) from=60u to=80u
meas tran vi_min min v(s16_an_0) from=60u to=80u
meas tran vo_max max v(s16_an_1) from=60u to=80u
meas tran vo_min min v(s16_an_1) from=60u to=80u
meas tran vo_avg avg v(s16_an_1) from=60u to=80u
meas tran vcm avg v(x1.s16_an_0_vcm) from=60u to=80u
meas tran i5 avg i(V5) from=60u to=80u
meas tran i3 avg i(V3) from=60u to=80u
let gain = (vo_max - vo_min) / (vi_max - vi_min)
let offs = vo_avg - vcm
let i5u = -i5 * 1e6
let i3u = -i3 * 1e6
echo RESULT gain $&gain offset_to_vcm $&offs V vcm $&vcm V I_vdd_5v0 $&i5u uA I_vdd_3v3 $&i3u uA
write gf180_cm_ip__single2diff2single_tb_tran.raw
.endc
"""),
    "mode": dict(
        title="Slot mode / enable: slot 16 stepped through its modes in one run, input DC at vref + 0.1 V.",
        notes=["Sequence (dig_in bits, key = dig_in3): 3-30 us default; 30-50 us mon (dig_in3 + dig_in1: outp / outn on "
               "analog_bus0 / 1); 50-70 us swap (dig_in3 + dig_in0: round trip inverted);",
               "70-90 us bg_select (dig_in3 + dig_in6: bandgap reference); 90-110 us disabled (enable = 0). feed / ext "
               "need bus drivers and stay in slot_modes.py.",
               "Pass: s16_an_1 - vcm = +0.1 V (default, mon, bg_select), -0.1 V (swap); buses ~ vcm +- 0.1 V in mon; "
               "everything off and I(vdd_5v0) ~ 0 when disabled."],
        src={"V5": "\\{v5\\}", "V3": "\\{v3\\}", "Vddd": "\\{vddd\\}", "Vring": "\\{vring\\}",
             "Ven": "pulse(0 \\{v3\\} 2u 1u 1u 87u)", "Vin": "\\{vin\\}",
             "Vd0": "pulse(0 \\{v3\\} 50u 1n 1n 20u)", "Vd1": "pulse(0 \\{v3\\} 30u 1n 1n 20u)",
             "Vd2": "0", "Vd3": "pulse(0 \\{v3\\} 30u 1n 1n 60u)", "Vd4": "0", "Vd5": "0",
             "Vd6": "pulse(0 \\{v3\\} 70u 1n 1n 20u)"},
        ctrl=(r"""
.param vring=3.3 vddd=3.3 v3=3.3 v5=3.3 vin=0.691 vterm=1.1
.temp 27
.option klu method=gear rshunt=1e12
.control
tran 0.1u 110u 0 0.2u
""" + _windows(MODE_WIN) + r"""write gf180_cm_ip__single2diff2single_tb_mode.raw
.endc
""")),
    "powerup": dict(
        title="Power-up: vdd_5v0 comes up while vdd_3v3 is off, then vdd_3v3, then enable; at 100 us vdd_3v3 is "
              "removed while the slot runs.",
        notes=["Ring (vdd5v0) and vddd stay on. 5-10 us vdd_5v0 ramps (vdd_3v3 off): power-up must mean 'off'. "
               "40-45 us vdd_3v3 ramps; 50 us enable; 100-102 us vdd_3v3 drops, enable stays high.",
               "OPEN OWNER DECISION (keeper): level_shift_5v holds its last state when vdd_3v3 goes away, so after the "
               "drop the references stay on (I(vdd_5v0) stays near its enabled value) until vdd_5v0 goes.",
               "A keeper (4 x 0.5/50 um, 0.2-2.3 uA per slot) would force 'off'; not added (owner decision pending)."],
        src={"V5": "pwl(0 0 5u 0 10u \\{v5\\})", "V3": "pulse(0 \\{v3\\} 40u 5u 2u 55u)", "Vddd": "\\{vddd\\}",
             "Vring": "\\{vring\\}", "Ven": "pwl(0 0 50u 0 51u \\{v3\\})", "Vin": "\\{vin\\}",
             **{f"Vd{k}": "0" for k in range(7)}},
        ctrl=(r"""
.param vring=3.3 vddd=3.3 v3=3.3 v5=3.3 vin=0.691 vterm=1.1
.temp 27
.option klu method=gear rshunt=1e12
.control
tran 0.1u 140u 0 0.2u
""" + _windows(PUP_WIN) + r"""meas tran i5pk min i(V5) from=5u to=40u
let i5pku = -i5pk * 1e6
echo RESULT peak I(vdd_5v0) while vdd_3v3 is off $&i5pku uA
write gf180_cm_ip__single2diff2single_tb_powerup.raw
.endc
""")),
}


class Sheet:
    def __init__(self):
        self.L, self.nets = [], {}
        self.n = 0

    def wire(self, x1, y1, x2, y2, lab=""):
        self.L.append(f"N {x1:g} {y1:g} {x2:g} {y2:g} {{lab={lab}}}")

    def inst(self, sym, name, x, y, rot=0, flip=0, props="", nets=None):
        self.L.append(f"C {{{sym}}} {x:g} {y:g} {rot} {flip} {{name={name}{(chr(10) + props) if props else ''}}}")
        if nets is not None:
            self.nets[name] = nets

    def lab(self, x, y, net, flip=0, rot=0):
        self.n += 1
        self.inst("devices/lab_pin.sym", f"l{self.n}", x, y, rot, flip, f"sig_type=std_logic lab={net}")

    def gnd(self, x, y):
        self.n += 1
        self.inst("devices/gnd.sym", f"l{self.n}", x, y, 0, 0, "lab=GND")

    def text(self, s, x, y, size=0.4):
        s = s.replace("{", "\\{").replace("}", "\\}")
        self.L.append(f"T {{{s}}} {x:g} {y:g} 0 0 {size} {size} {{}}")


def pin(name):
    for n, x, y in xs.sym_info(f"{TOP}.sym")["pins"]:
        if n == name:
            return DX + x, DY + y
    raise KeyError(name)


def build(kind):
    spec = TB[kind]
    s = Sheet()
    # ---- title, notes, launchers (top left / top right)
    s.text(f"{TOP}_tb_{kind}: " + spec["title"], -80, -1900, 0.5)
    for i, t in enumerate(spec["notes"]):
        s.text(t, -80, -1840 + 40 * i, 0.35)
    s.inst("devices/launcher.sym", "h1", 3600, -1860, props='descr="Simulate"\ntclcommand="xschem save; xschem netlist; '
           'xschem simulate"')
    s.inst("devices/launcher.sym", "h2", 3600, -1800, props='descr="Load waves"\ntclcommand="xschem raw_read '
           '$netlist_dir/[file rootname [file tail [xschem get current_name]]].raw tran"')
    # ---- DUT
    dut = {}
    s.inst(f"{TOP}.sym", "x1", DX, DY, nets=dut)
    for n, _, _ in xs.sym_info(f"{TOP}.sym")["pins"]:
        dut[n] = n
    for n in ("vss5v0", "vss3v3", "vss_3v3", "vss_5v0"):
        dut[n] = "GND"
    xmin = SUP_SRC[0][2] - 80
    xmax = max(pin(n)[0] for n in ("vss5v0", "vss3v3", "vss_3v3", "vss_5v0"))
    # ---- GND bus across the bottom, one gnd symbol at its left end
    s.wire(xmin, GND_Y, xmax, GND_Y, "GND")
    s.gnd(xmin, GND_Y)
    # ---- supply sources: '+' straight up to its rail; rail to the DUT pin
    for name, net, x in SUP_SRC:
        ry = RAILS[net]; px, py = pin(net)
        s.inst("devices/vsource.sym", name, x, SRC_Y, props=f'value="{spec["src"][name]}"', nets={"p": net, "m": "GND"})
        s.wire(x, SRC_Y - 30, x, ry, net)
        s.wire(x, ry, px, ry, net)
        s.wire(px, ry, px, py, net)
        s.wire(x, SRC_Y + 30, x, GND_Y, "GND")
        s.lab(x, ry, net, flip=0)
    # ---- DUT ground pins down to the GND bus
    for n in ("vss5v0", "vss3v3", "vss_3v3", "vss_5v0"):
        px, py = pin(n)
        s.wire(px, py, px, GND_Y, "GND")
    # ---- control / stimulus sources: staircase from '+' up to the pin row, then right to the pin
    for k, net in enumerate(CTRL):
        x = CTRL_X0 + CTRL_PITCH * k; px, py = pin(net); name = SRC_NAME[net]
        if name.startswith("Rb"):
            s.inst("devices/res.sym", name, x, SRC_Y, props="value=100Meg\nm=1", nets={"P": net, "M": "GND"})
        else:
            s.inst("devices/vsource.sym", name, x, SRC_Y, props=f'value="{spec["src"][name]}"', nets={"p": net, "m": "GND"})
        s.wire(x, SRC_Y - 30, x, py, net)
        s.wire(x, py, px, py, net)
        s.wire(x, SRC_Y + 30, x, GND_Y, "GND")
        s.lab(x, py, net, flip=0)
    # ---- dig_out: not connected
    for k in range(12):
        px, py = pin(f"dig_out{k}")
        s.n += 1
        s.inst("devices/noconn.sym", f"l{s.n}", px, py, 2, 0)
        dut[f"dig_out{k}"] = None
    # ---- load on s16_an_1: RL to the termination source, CL to ground
    px, py = pin("s16_an_1")
    xr, xc, xe = px + 200, px + 360, px + 480
    s.wire(px, py, xe, py, "s16_an_1")
    s.lab(xe, py, "s16_an_1", flip=1)
    s.inst("devices/res.sym", "RL", xr, py + 30, props="value=1k\nm=1", nets={"P": "s16_an_1", "M": "vterm"})
    s.wire(xr, py + 60, xr, py + 110, "vterm")
    s.inst("devices/vsource.sym", "Vterm", xr, py + 140, props='value="\\{vterm\\}"', nets={"p": "vterm", "m": "GND"})
    s.wire(xr, py + 170, xr, py + 200, "GND")
    s.gnd(xr, py + 200)
    s.lab(xr, py + 90, "vterm", flip=1)
    s.inst("devices/capa.sym", "CL", xc, py + 30, props="value=100p\nm=1", nets={"p": "s16_an_1", "m": "GND"})
    s.wire(xc, py + 60, xc, py + 200, "GND")
    s.gnd(xc, py + 200)
    # ---- code blocks (bottom left)
    s.inst("devices/code_shown.sym", "MODEL", -80, -60,
           props='only_toplevel=true\nformat="tcleval( @value )"\nvalue="' + MODEL + '"')
    s.inst("devices/code_shown.sym", "NGSPICE", 1700, -60, props='only_toplevel=true\nvalue="' + spec["ctrl"] + '"')
    s.inst("devices/title.sym", "l0", 160, 900, props='author="g2-slot (testbench style of the IHP sheets)"')
    path = f"{TBDIR}/{TOP}_tb_{kind}.sch"
    open(path, "w").write("v {xschem version=3.4.8RC file_version=1.3}\nG {}\nK {}\nV {}\nS {}\nF {}\nE {}\n"
                          + "\n".join(s.L) + "\n")
    return path, s.nets


def netlist(path):
    """xschem netlist of the testbench (top level, hierarchical) into testbenches/xschem/simulations"""
    os.makedirs(SIMDIR, exist_ok=True)
    out = f"{SIMDIR}/{os.path.basename(path)[:-4]}.spice"
    if os.path.exists(out):
        os.remove(out)
    env = dict(os.environ, PDK_ROOT=xs.PDK_ROOT, PDK="gf180mcuD", PWD=TBDIR)
    r = subprocess.run(["xschem", "-n", "-s", "-q", "-x", "--no_x", "--rcfile", f"{TBDIR}/xschemrc", "-o", SIMDIR, path],
                       cwd=TBDIR, env=env, capture_output=True, text=True, timeout=300)
    if not os.path.exists(out):
        raise RuntimeError(f"no netlist: {r.stderr[-800:]}")
    txt = open(out).read()
    if "IS MISSING" in txt:
        raise RuntimeError("missing symbol: " + "; ".join(l for l in txt.split("\n") if "MISSING" in l)[:600])
    return out


def check(net_path, want):
    """compare the top-level instance lines of xschem's netlist with the drawn-from table"""
    txt = open(net_path).read().replace("\n+", " ")
    top = txt.split("\n.subckt", 1)[0] if "\n.subckt" in txt else txt
    top = top.split("**** begin user architecture code")[0]
    got = {}
    for l in top.split("\n"):
        w = l.split()
        if w and w[0][0] in "VRCXvrcx" and not l.startswith("*"):
            got[w[0]] = w[1:]
    bad = []
    norm = lambda n: "0" if n.upper() in ("GND", "0") else n
    for name, nets in want.items():
        key = name if name in got else ("x" + name if "x" + name in got else None)
        key = key or next((k for k in got if k.lower() == name.lower()), None)
        if key is None:
            bad.append(f"{name}: not in netlist"); continue
        if name == "x1":
            ports = [p for p, _, _ in xs.sym_info(f"{TOP}.sym")["pins"]]
            for p, n in zip(ports, got[key]):
                w = nets[p]
                if w is None:
                    if not n.startswith("net"):
                        bad.append(f"x1.{p}: {n}, expected unconnected")
                elif norm(n) != norm(w):
                    bad.append(f"x1.{p}: {n}, expected {w}")
        else:
            order = list(nets)        # vsource p m / res P M / capa p m: the symbols' @pinlist order
            for p, n in zip(order, got[key]):
                if norm(n) != norm(nets[p]):
                    bad.append(f"{name}.{p}: {n}, expected {nets[p]}")
    extra = [k for k in got if k.lstrip("xX") not in {n.lstrip("xX") for n in want}]
    return bad, extra


def padfix(net_path):
    """SCRATCH WORKAROUND, for the report only: the pad symbol name clashes (unit_r2.sym in both pads,
    gf180_cm_io__asig_out.sym in macros/gf180_cm_io and in the D2S pad) break the D2S pad inside the top hierarchy.
    Writes <tb>_padfix.spice: the top-level netlist with the D2S pad and d2s_mpdda_pd replaced by the D2S pad netlisted
    with its own xschemrc (its own symbols), unit_r2 renamed d2s_unit_r2 there. Obsolete once the pads rename the cells."""
    d2s = "gf180mcu_IOPadDiff2Single"
    rc0 = xs.rc_for
    xs.rc_for = lambda sch: f"{xs.ROOT}/macros/{d2s}/schematic/xschem/xschemrc"
    try:
        alone = open(xs.xschem_netlist(f"{xs.ROOT}/macros/{d2s}/schematic/xschem/{d2s}.sch")).read()
    finally:
        xs.rc_for = rc0
    alone = re.sub(r"^\.end\s*$", "", re.sub(r"\bunit_r2\b", "d2s_unit_r2", alone), flags=re.M)
    txt = open(net_path).read()
    for c in (d2s, "d2s_mpdda_pd"):
        txt, n = re.subn(rf"^\.subckt {c} .*?^\.ends\n", "", txt, flags=re.S | re.M)
        assert n == 1, c
    txt = re.sub(r"^\.end\s*$", "* ---- D2S pad netlisted alone (pad-clash workaround)\n" + alone + "\n.end", txt, flags=re.M)
    out = net_path[:-6] + "_padfix.spice"
    open(out, "w").write(txt.replace(".raw\n", "_padfix.raw\n"))
    return out


def simulate(net_path):
    r = subprocess.run(["ngspice", "-b", os.path.basename(net_path)], cwd=SIMDIR, capture_output=True, text=True,
                       timeout=int(os.environ.get("G2_TIMEOUT", "1800")))
    out = r.stdout + r.stderr
    return [l for l in out.split("\n") if l.startswith("RESULT")], out


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    for kind in args or list(TB):
        path, want = build(kind)
        net = netlist(path)
        bad, extra = check(net, want)
        print(f"{os.path.relpath(path, xs.ROOT)}: {len(want)} instances checked, MISMATCHES {len(bad)}"
              + (f" {bad}" if bad else "") + (f" (unchecked extra: {extra})" if extra else ""), flush=True)
        if "--draw-only" in sys.argv:
            continue
        res, out = simulate(net)
        if not res:
            print("  SIM FAILED:", "\n".join(l for l in out.split("\n") if re.search(r"rror|too small|abort", l))[:800])
        for l in res:
            print("  " + l, flush=True)
        if "--padfix" in sys.argv:
            res, out = simulate(padfix(net))
            for l in res or ["SIM FAILED"]:
                print("  padfix " + l, flush=True)
