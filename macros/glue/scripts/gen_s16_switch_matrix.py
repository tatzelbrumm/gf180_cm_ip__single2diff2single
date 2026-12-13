# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Draw the proposed slot 16 switch matrix as an xschem sheet, functional level.

Revision 2 (owner's decisions of 13 Dec 2026, docs/migration/coordinator/S16_SWITCH_MATRIX_MODES.md rev. 2):
- two switch columns with the decoder between them:
  - west: signals and their bus lines 0 / 1 (xgates mirrored, so the controls still come from the decoder side);
  - east: pad bias voltages (voltage line = bus 2) and bias currents (current line = bus 3);
- bus 2 carries only voltages (external vcm / vref in, one monitor out), bus 3 only currents (external current in,
  one reference current out); XBL is gone;
- bus resistors 5 k (bus 0 / 1) and 2 k (bus 2 / 3) instead of 50 k;
- read-back of the decoded state on dig_out[11:0].
Style: the owner's hand edits of s16_ctrl / s16_mode (12 Dec) and sudelbuecher/skills/xschem-analog-schematic/SKILL.md,
"Digital control and switch sheets": every decoder output pair sits at its switch's height (straight wires); analog nets
as trunks on the far side of each column; the supply trunks run straight through the off-centre supply pins (the
"pin inside a wire" hits of sch_lint -v are intended); every net named once.

Writes, in macros/s16_ctrl/schematic/xschem/: s16_switch_matrix.sch, s16_sm_decoder.sym, s16_bias_rx.sym, and
<expect_dir>/s16_switch_matrix.expect (pin -> net map for check_s16_switch_matrix.py).

    python3 macros/glue/scripts/gen_s16_switch_matrix.py <expect_dir>
"""
import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
OUT = os.path.join(ROOT, "macros", "s16_ctrl", "schematic", "xschem")
XG = "glue/xgate/schematic/xschem/xgate.sym"
NF = "symbols/nfet_06v0.sym"
RES = "symbols/ppolyf_u_1k_6p0.sym"
R_SIG, R_BIAS = "5e-6", "2e-6"      # resistor length (W 1 um, ppolyf_u_1k: about 1 k per square): 5 k and 2 k

# ---- geometry -----------------------------------------------------------------------------------------------------
X_PL = 60                       # left port column
X_DEC, DEC_HW = 1500, 120       # decoder centre and half width
X_A = X_DEC - DEC_HW - 640      # west column (mirrored xgates: controls at X_A + 40, analog at X_A - 40)
X_B = X_DEC + DEC_HW + 680      # east column (controls at X_B - 40, analog at X_B + 40)
TP = 40                         # trunk pitch
XTA = lambda i: X_A - 160 - TP * i          # noqa: E731  west trunks, leftwards
XTB = lambda i: X_B + 160 + TP * i          # noqa: E731  east trunks, rightwards
X_RA = XTA(5) - 100             # west bus resistors (rot 1 flip 1: M left, P right, B below)
X_RB = XTB(9) + 100             # east bus resistors (rot 3: P left, M right, B below)
X_VB = X_RB + 70                # east vss line of the resistor bulks
X_PR = X_VB + 50                # right port column
X_TXT = X_PR + 300              # right text column
Y_VDD5, Y_VDD3 = 0, 40
Y_DEC_TOP = 120
Y_EN, Y_DIG = Y_DEC_TOP + 40, Y_DEC_TOP + 80
Y_FIRST = 400                   # first switch row (multiple of 40: taps on rows 20 mod 40)
P, GAP, BAND_GAP = 120, 40, 240

# ---- columns, top to bottom: (group, kind, inst, ctrl, in, out, tap) ------------------------------------------------
WEST = [
    ("A", "xg", "XLD1", "ld", "outp", "vinp", False), ("A", "xg", "XLD2", "ld", "outn", "vinn", True),
    ("A", "xg", "XLX1", "lx", "outp", "vinn", False), ("A", "xg", "XLX2", "lx", "outn", "vinp", True),
    ("A", "xg", "XSB1", "sb", "outp", "bus0", False), ("A", "xg", "XSB2", "sb", "outn", "bus1", True),
    ("A", "xg", "XBD1", "bd", "bus0", "vinp", False), ("A", "xg", "XBD2", "bd", "bus1", "vinn", True),
]
EAST = [
    ("V", "xg", "XVC1", "vcm_rep", "vcm_rb", "vcm", False), ("V", "xg", "XVC2", "vcm_hb", "vbias", "vcm", False),
    ("V", "xg", "XVC3", "vcm_ext", "bus2", "vcm", False), ("V", "pd", "PDV", "vcm_off", None, "vcm", False),
    ("V", "xg", "XVR1", "vref_rep", "vref_rb", "vref", False), ("V", "xg", "XVR2", "vref_hb", "vbias", "vref", False),
    ("V", "xg", "XVR3", "vref_ext", "bus2", "vref", False), ("V", "pd", "PDR", "vref_off", None, "vref", False),
    ("V", "xg", "XMVC", "mon_vcm", "vcm_rb", "bus2", False), ("V", "xg", "XMVR", "mon_vref", "vref_rb", "bus2", False),
]
for cons, short, hb in (("s2d_iref", "S2D", "i_hb0"), ("d2s_iref", "D2S", "i_hb0"), ("irb", "IRB", "i_hb1")):
    for src, tag in (("i_oa", "oa"), ("i_bg", "bg"), (hb, "hb"), ("i_ext", "ext")):
        EAST.append(("I", "xg", f"X{short}_{tag.upper()}", f"{short.lower()}_{tag}", src, cons, False))
EAST += [
    ("I", "xg", "XIOA", "iref_oa", "i_oa", "bus3", False), ("I", "xg", "XIBG", "iref_bg", "i_bg", "bus3", False),
    ("I", "xg", "XEXT", "ext_in", "bus3", "rx_ext_in", False),
    ("I", "rx", "XRXE", "en_rxe", "rx_ext_in", "i_ext", False),
    ("I", "rx", "XRX0", "en_rxh0", "ibias0", "i_hb0", False),
    ("I", "rx", "XRX1", "en_rxh1", "ibias1", "i_hb1", False),
]
TRUNK_W = {"outp": 0, "outn": 1, "vinp": 2, "vinn": 3, "bus0": 4, "bus1": 5}
TRUNK_E = {"vcm_rb": 0, "vref_rb": 1, "vbias": 2, "vcm": 3, "vref": 4, "bus2": 5,
           "i_oa": 0, "i_bg": 1, "i_hb0": 2, "i_hb1": 3, "i_ext": 4, "s2d_iref": 5, "d2s_iref": 6, "irb": 7,
           "rx_ext_in": 8, "bus3": 9}
INTERNAL = {"bus0", "bus1", "bus2", "bus3", "i_hb0", "i_hb1", "i_ext", "rx_ext_in"}
RES_ON = {"bus0": ("RB0", R_SIG), "bus1": ("RB1", R_SIG), "bus2": ("RB2", R_BIAS), "bus3": ("RB3", R_BIAS)}
OUT_W = ["en_s2d", "en_d2s"]                      # decoder outputs to the left ports (pad enables)
OUT_E = ["en_oa", "en_oa_b", "en_bg", "en_bg_b", "en_rb", "en_rb_b", "bch_s2d_b", "bch_d2s_b",
         "dig_out[11:0]"]                            # decoder outputs to the right ports (cores, replica, bias channels)


def place(col):
    y, prev, out = Y_FIRST, None, []
    for e in col:
        if prev is not None:
            y += (P + BAND_GAP) if e[0] != prev[0] else (P if e[6] else P + GAP)
        out.append(e + (y,))
        prev = e
    return out


west, east = place(WEST), place(EAST)
Y_LAST = max(west[-1][7], east[-1][7])
Y_OUT0 = Y_LAST + 140
Y_DEC_BOT = Y_OUT0 + 40 * (max(len(OUT_W), len(OUT_E)) - 1) + 60
Y_VSS = Y_DEC_BOT + 140

lines = ["v {xschem version=3.4.8RC file_version=1.3}", "G {}", "K {}", "V {}", "S {}", "F {}", "E {}"]
expect, nlab = {}, [0]


def wire(x1, y1, x2, y2, net):
    lines.append(f"N {x1} {y1} {x2} {y2} {{lab={net}}}")


def comp(sym, x, yy, rot, flip, props):
    lines.append(f"C {{{sym}}} {x} {yy} {rot} {flip} {{{props}}}")


def lab_wire(x, yy, net, flip=0):
    nlab[0] += 1
    comp("devices/lab_wire.sym", x, yy, 0, flip, f"name=lw{nlab[0]}\nsig_type=std_logic\nlab={net}")


def text(s, x, yy, size=0.3, mono=False, layer=None):
    s = s.replace("{", "(").replace("}", ")")
    props = " ".join(p for p in ("font=monospace" if mono else "", f"layer={layer}" if layer else "") if p)
    lines.append(f"T {{{s}}} {x} {yy} 0 0 {size} {size} {{{props}}}")


# ---- decoder symbol -------------------------------------------------------------------------------------------------
dec_pins = [("enable", DEC_HW, Y_EN, "in"), ("dig_in[23:0]", DEC_HW, Y_DIG, "in")]
for side, col in (("W", west), ("E", east)):
    dx = -DEC_HW if side == "W" else DEC_HW
    for g, kind, inst, ctrl, a, b, tap, yy in col:
        if tap:
            continue
        if kind == "xg":
            dec_pins += [(ctrl, dx, yy - 20, "out"), (ctrl + "_b", dx, yy + 20, "out")]
        elif kind == "pd":
            dec_pins.append((ctrl, dx, yy, "out"))
        else:
            dec_pins.append((ctrl, dx, yy - 20, "out"))
for k, s in enumerate(OUT_W):
    dec_pins.append((s, -DEC_HW, Y_OUT0 + 40 * k, "out"))
for k, s in enumerate(OUT_E):
    dec_pins.append((s, DEC_HW, Y_OUT0 + 40 * k, "out"))
dec_pins += [("vdd3", -60, Y_DEC_TOP, "inout"), ("vdd5", -20, Y_DEC_TOP, "inout"), ("vss", 20, Y_DEC_BOT, "inout")]

sym = ["v {xschem version=3.4.8RC file_version=1.3}", "G {}",
       'K {type=subcircuit\nformat="@name @pinlist @symname"\ntemplate="name=XDEC"\n}', "V {}", "S {}", "E {}",
       f"P 4 5 {-DEC_HW} {Y_DEC_TOP} {DEC_HW} {Y_DEC_TOP} {DEC_HW} {Y_DEC_BOT} {-DEC_HW} {Y_DEC_BOT} {-DEC_HW} "
       f"{Y_DEC_TOP} {{}}"]
for name, dx, yy, d in dec_pins:
    sym.append(f"B 5 {dx - 2.5} {yy - 2.5} {dx + 2.5} {yy + 2.5} {{name={name} dir={d}}}")
    if name in ("vdd3", "vdd5", "vss"):
        continue
    sym.append(f"T {{{name}}} {dx - 6} {yy - 6} 0 1 0.15 0.15 {{}}" if dx > 0 else
               f"T {{{name}}} {dx + 6} {yy - 6} 0 0 0.15 0.15 {{}}")
sym += [f"T {{vdd3}} -56 {Y_DEC_TOP + 6} 0 0 0.15 0.15 {{}}", f"T {{vdd5}} -16 {Y_DEC_TOP + 20} 0 0 0.15 0.15 {{}}",
        f"T {{vss}} 24 {Y_DEC_BOT - 20} 0 0 0.15 0.15 {{}}",
        f"T {{@symname}} -100 {Y_FIRST + 380} 0 0 0.3 0.3 {{}}", f"T {{@name}} -100 {Y_DEC_TOP - 30} 0 0 0.25 0.25 {{}}",
        f"T {{gate level:\ns16_sm_decoder.sch\n3.3 V decode, priority,\nread-back pages;\n37 level shifters\nto vdd_5v0}} "
        f"-100 {Y_FIRST + 420} 0 0 0.2 0.2 {{}}"]
with open(os.path.join(OUT, "s16_sm_decoder.sym"), "w") as f:
    f.write("\n".join(sym) + "\n")

with open(os.path.join(OUT, "s16_bias_rx.sym"), "w") as f:
    f.write("\n".join([
        "v {xschem version=3.4.8RC file_version=1.3}", "G {}",
        'K {type=subcircuit\nformat="@name @pinlist @symname"\ntemplate="name=XRX"\n}', "V {}", "S {}", "E {}",
        "P 4 5 -40 -40 40 -40 40 40 -40 40 -40 -40 {}",
        "B 5 -42.5 -22.5 -37.5 -17.5 {name=en dir=in}", "B 5 37.5 -22.5 42.5 -17.5 {name=iin dir=inout}",
        "B 5 37.5 17.5 42.5 22.5 {name=iout dir=inout}", "B 5 -22.5 -42.5 -17.5 -37.5 {name=vdd dir=inout}",
        "B 5 17.5 37.5 22.5 42.5 {name=vss dir=inout}",
        "T {en} -35 -26 0 0 0.15 0.15 {}", "T {iin} 35 -26 0 1 0.15 0.15 {}", "T {iout} 35 14 0 1 0.15 0.15 {}",
        "T {rx} -16 -10 0 0 0.3 0.3 {}", "T {@name} -40 48 0 0 0.2 0.2 {}",
        "T {placeholder: NMOS diode,\nturned to PMOS gates} 46 30 0 0 0.12 0.12 {}"]) + "\n")

# ---- header texts ---------------------------------------------------------------------------------------------------
text("s16_switch_matrix (gf180mcuD): PROPOSED slot 16 switch matrix, revision 2, functional level. For the owner's "
     "review; not the final circuit, not simulated.", X_PL, -360)
text("Source: docs/migration/coordinator/S16_SWITCH_MATRIX_MODES.md, revision 2 (owner's decisions of 13 Dec 2026). "
     "Explanation: docs/migration/l1-logic-macros/S16_SWITCH_MATRIX_SHEET.md.", X_PL, -330, 0.25)
text("West column: signals and bus 0 / 1 (xgates mirrored: controls face the decoder). East column: pad bias voltages "
     "on the voltage line bus 2, bias currents on the current line bus 3.", X_PL, -305, 0.25)
text("Decoder: one block (3.3 V decode, priority, read-back, level shifters to vdd_5v0), not drawn. Controls x / x_b "
     "at 5 V drive xgate ena / ena_b. Generated by macros/glue/scripts/gen_s16_switch_matrix.py.", X_PL, -280, 0.25)

# ---- rails, supply and digital ports ----------------------------------------------------------------------------
comp("devices/iopin.sym", X_PL, Y_VDD5, 0, 1, "name=p_vdd5\nlab=vdd5")
comp("devices/iopin.sym", X_PL, Y_VDD3, 0, 1, "name=p_vdd3\nlab=vdd3")
comp("devices/iopin.sym", X_PL, Y_VSS, 0, 1, "name=p_vss\nlab=vss")
wire(X_PL, Y_VDD5, X_B - 20, Y_VDD5, "vdd5")
wire(X_PL, Y_VDD3, X_DEC - 60, Y_VDD3, "vdd3")
wire(X_DEC - 60, Y_VDD3, X_DEC - 60, Y_DEC_TOP, "vdd3")
wire(X_DEC - 20, Y_VDD5, X_DEC - 20, Y_DEC_TOP, "vdd5")
wire(X_DEC + 20, Y_DEC_BOT, X_DEC + 20, Y_VSS, "vss")
wire(X_PL, Y_VSS, X_VB, Y_VSS, "vss")
for net, yy in (("enable", Y_EN), ("dig_in[23:0]", Y_DIG)):
    wire(X_DEC + DEC_HW, yy, X_PR, yy, net)
    comp("devices/ipin.sym", X_PR, yy, 0, 1, f"name=p_{net.split('[')[0]}\nlab={net}")
comp("s16_sm_decoder.sym", X_DEC, 0, 0, 0, "name=XDEC")
expect["XDEC"] = {n: n for n, *_ in dec_pins}
# column supply trunks: vdd from the top rail to the last vdd pin; vss from the first vss pin to the bottom rail
wire(X_A + 20, Y_VDD5, X_A + 20, west[-1][7] - 40, "vdd5")
wire(X_A - 20, west[0][7] + 40, X_A - 20, Y_VSS, "vss")
wire(X_B - 20, Y_VDD5, X_B - 20, east[-1][7] - 40, "vdd5")
wire(X_B + 20, east[0][7] + 40, X_B + 20, Y_VSS, "vss")

# ---- columns --------------------------------------------------------------------------------------------------------
taps = {"W": {}, "E": {}}
first_row = {"W": {}, "E": {}}


def tap(side, net, x_pin, yy):
    trunks = TRUNK_W if side == "W" else TRUNK_E
    if net in trunks:
        xt = (XTA if side == "W" else XTB)(trunks[net])
        wire(x_pin, yy, xt, yy, net)
        taps[side].setdefault(net, []).append(yy)
        first_row[side].setdefault(net, yy)
    else:                        # no trunk (ibias0 / ibias1): straight to its port
        wire(x_pin, yy, X_PR, yy, net)
        comp("devices/iopin.sym", X_PR, yy, 0, 0, f"name=p_{net}\nlab={net}")


for side, col, xc in (("W", west, X_A), ("E", east, X_B)):
    s = -1 if side == "W" else 1          # direction from the column towards its analog trunks
    flip = 1 if side == "W" else 0
    xdec = X_DEC - DEC_HW if side == "W" else X_DEC + DEC_HW
    xctl = xc - 40 * s                    # control pins (decoder side)
    xana = xc + 40 * s                    # analog pins (trunk side)
    prev_rows = None
    for g, kind, inst, ctrl, a, b, tp, yy in col:
        if kind == "xg":
            comp(XG, xc, yy, 0, flip, f"name={inst}")
            expect[inst] = {"ena": ctrl, "ena_b": ctrl + "_b", "in": a, "out": b, "vdd": "vdd5", "vss": "vss"}
            if not tp:
                wire(xdec, yy - 20, xctl, yy - 20, ctrl)
                wire(xdec, yy + 20, xctl, yy + 20, ctrl + "_b")
                if side == "E":
                    lab_wire(xdec + 60, yy - 20, ctrl)
                    lab_wire(xdec + 220, yy + 20, ctrl + "_b")
                else:
                    lab_wire(xdec - 60, yy - 20, ctrl, 1)
                    lab_wire(xdec - 220, yy + 20, ctrl + "_b", 1)
                prev_rows = (yy - 20, yy + 20)
            else:                          # second switch of a pair: two short verticals from the pair's controls
                r1, r2 = prev_rows
                x1, x2 = xc - 60 * s, xc - 80 * s
                wire(x1, r1, x1, yy - 20, ctrl)
                wire(x1, yy - 20, xctl, yy - 20, ctrl)
                wire(x2, r2, x2, yy + 20, ctrl + "_b")
                wire(x2, yy + 20, xctl, yy + 20, ctrl + "_b")
            tap(side, a, xana, yy - 20)
            tap(side, b, xana, yy + 20)
        elif kind == "pd":                 # nfet pull-down right of the supply trunks (east column only)
            xn = xc + 60
            comp(NF, xn, yy, 0, 0, f"name={inst}\nL=1u\nW=1u\nnf=1\nm=1\n"
                 "ad=\"'int((nf+1)/2) * W/nf * 0.18u'\"\npd=\"'2*int((nf+1)/2) * (W/nf + 0.18u)'\"\n"
                 "as=\"'int((nf+2)/2) * W/nf * 0.18u'\"\nps=\"'2*int((nf+2)/2) * (W/nf + 0.18u)'\"\n"
                 "nrd=\"'0.18u / W'\"\nnrs=\"'0.18u / W'\"\nsa=0\nsb=0\nsd=0\nmodel=nfet_06v0\nspiceprefix=X")
            expect["X" + inst] = {"D": b, "G": ctrl, "S": "vss", "B": "vss"}
            wire(xdec, yy, xn - 20, yy, ctrl)
            lab_wire(xdec + 60, yy, ctrl)
            wire(xn + 20, yy, xn + 20, yy + 30, "vss")
            wire(xn + 20, yy + 30, xc + 20, yy + 30, "vss")
            tap(side, b, xn + 20, yy - 30)
        else:                              # receiver block (east column only), placed like an xgate
            comp("s16_bias_rx.sym", xc, yy, 0, 0, f"name={inst}")
            expect[inst] = {"en": ctrl, "iin": a, "iout": b, "vdd": "vdd5", "vss": "vss"}
            wire(xdec, yy - 20, xctl, yy - 20, ctrl)
            lab_wire(xdec + 60, yy - 20, ctrl)
            tap(side, a, xana, yy - 20)
            tap(side, b, xana, yy + 20)

# decoder outputs that leave the sheet
for k, s in enumerate(OUT_W):
    yy = Y_OUT0 + 40 * k
    wire(X_DEC - DEC_HW, yy, X_PL, yy, s)
    comp("devices/opin.sym", X_PL, yy, 0, 1, f"name=p_{s}\nlab={s}")
for k, s in enumerate(OUT_E):
    yy = Y_OUT0 + 40 * k
    wire(X_DEC + DEC_HW, yy, X_PR, yy, s)
    comp("devices/opin.sym", X_PR, yy, 0, 0, f"name=p_{s.split('[')[0]}\nlab={s}")

# ---- trunks, ports, bus resistors -----------------------------------------------------------------------------------
res_rows_e = []
for side in ("W", "E"):
    trunks = TRUNK_W if side == "W" else TRUNK_E
    xt_of = XTA if side == "W" else XTB
    for net, rows in taps[side].items():
        xt = xt_of(trunks[net])
        if max(rows) > min(rows):
            wire(xt, min(rows), xt, max(rows), net)
        r = max(rows) if net == "bus1" else first_row[side][net]
        if net in RES_ON:
            rn, length = RES_ON[net]
            k = net[-1]
            props = f"name={rn}\nW=1e-6\nL={length}\nmodel=ppolyf_u_1k_6p0\nspiceprefix=X\nm=1"
            if side == "W":               # M at X_RA - 30 (port side), P at X_RA + 30; bus0: B below, bus1: B above
                up = net == "bus1"            # (bus1 sits on XBD2's row: its bulk wire runs above, clear of XBD2)
                wire(xt, r, X_RA + 30, r, net)
                comp(RES, X_RA, r, 1, 0 if up else 1, props)
                wire(X_RA - 30, r, X_PL, r, f"analog_bus{k}")
                comp("devices/iopin.sym", X_PL, r, 0, 1, f"name=p_analog_bus{k}\nlab=analog_bus{k}")
                yb = r - 30 if up else r + 30
                wire(X_RA, r - 20 if up else r + 20, X_RA, yb, "vss")   # bulk to the west vss trunk
                wire(X_RA, yb, X_A - 20, yb, "vss")
            else:                         # rot 3: P at X_RB - 30, M at X_RB + 30 (port side), B below
                wire(xt, r, X_RB - 30, r, net)
                comp(RES, X_RB, r, 3, 0, props)
                wire(X_RB + 30, r, X_PR, r, f"analog_bus{k}")
                comp("devices/iopin.sym", X_PR, r, 0, 0, f"name=p_analog_bus{k}\nlab=analog_bus{k}")
                wire(X_RB, r + 20, X_RB, r + 40, "vss")
                wire(X_RB, r + 40, X_VB, r + 40, "vss")
                res_rows_e.append(r + 40)
            expect["X" + rn] = {"P": net, "M": f"analog_bus{k}", "B": "vss"}
        elif net not in INTERNAL:
            if side == "W":
                wire(xt, r, X_PL, r, net)
                comp("devices/iopin.sym", X_PL, r, 0, 1, f"name=p_{net}\nlab={net}")
            else:
                wire(xt, r, X_PR, r, net)
                comp("devices/iopin.sym", X_PR, r, 0, 0, f"name=p_{net}\nlab={net}")
        if net in INTERNAL:
            lab_wire(xt, min(rows), net, 1 if side == "W" else 0)
wire(X_VB, min(res_rows_e), X_VB, Y_VSS, "vss")

# ---- titles, truth tables, items to confirm -------------------------------------------------------------------------
yof = {e[2]: e[7] for e in west + east}
X_CW = X_A + 100                          # west control area (between column A and the decoder)
X_CE = X_DEC + DEC_HW + 20                # east control area
text("A  Signals: crossbar and bus 0 / 1 (SIG)", X_CW, Y_FIRST - 150, 0.35)
text("B1  Pad bias voltages and monitor: voltage line bus 2 (VCM, VREF, MON)", X_CE, yof["XVC1"] - 150, 0.35)
text("B2  Bias currents and reference current: current line bus 3 (BIN, BOUT, BRB, IREF)", X_CE,
     yof["XS2D_OA"] - 150, 0.35)
text("Drawn as a crossbar of xgates; the real selection is by cascode gate (today's selbg scheme, 1 of 4 per channel).",
     X_CE, yof["XS2D_OA"] - 115, 0.22)
text("ivcm follows irb (BRB). i_oa / i_bg stand for the mirror gates of oa_core_pd / bg_core_pd.", X_CE,
     yof["XS2D_OA"] - 90, 0.22)

text("""SIG  mode                   ld  lx  sb  bd  en_s2d en_d2s
000  A straight              on  -   -   -   1      1
001  B crossed               -   on  -   -   1      1
010  C input pad to bus      -   -   on  -   1      0
011  D bus to output pad     -   -   -   on  0      1
100  E = A, tapped to bus    on  -   on  -   1      1
101  F = B, tapped to bus    -   on  on  -   1      1
110  isolate, pads on        -   -   -   -   1      1
111  isolate, pads off       -   -   -   -   0      0
(each AND valid)  ld: A, E   lx: B, F   sb: C, E, F   bd: D
en_s2d = valid AND NOT (D or 111)
en_d2s = valid AND NOT (C or 111)
Harness: analog_ena[0], [1] for C to F.
E / F tap the bus on the input-pad side with the
existing sb switches (owner, 13 Dec, decision 2).
Pad enables split: slot_16 gets en_3v3_s2d, en_3v3_d2s.
Bus 0 / 1 resistors RB0 / RB1: 5 k (were 50 k).
E / F simulated: stable at every corner, slower
with the bus load (accepted by the owner, 13 Dec).""", X_PL, west[-1][7] + 260, 0.33, True)

text("""Bit assignment (owner, 13 Dec: approved; fields kept in place)
 2:0  SIG    4:3 BIN    6:5 BOUT    8:7 BRB
10:9  IREF  14:13 VCM  16:15 VREF  18:17 MON
21:20 KEY (20 = 1, 21 = 0)   23:22 PG   spare: 12, 11, 19
valid = enable AND d20 AND NOT d21
not valid: every switch open, both pads off, every core off
Normal operation: only KEY set -> mode A, all bias from OA,
pad voltages from the replica, monitor and bus 3 off.
Read-back dig_out[11:0], page PG = d23:22, any KEY (owner, 13 Dec):
 PG 00 decoded state  01 dig_in[11:0]  10 dig_in[23:12]  11 0xBAD
Page 0: 0 valid   1 en_s2d   2 en_d2s   3 en_oa   4 en_bg
 5 en_rxh0   6 en_rxh1   7 en_rxe (bus 3 = input)
 9:8 bus 2 user: 00 none, 01 vcm ext, 10 vref ext, 11 monitor
10 bus 3 output (reference current)   11 priority applied""", X_TXT, Y_DEC_TOP - 110, 0.36, True)

text("""code VCM: vcm to both pads     VREF: vref to the input pad   harness
00   1 replica vcm_rb          1 replica vref_rb             -
01   2 harness vbias           2 harness vbias               vbias_ena
10   3 external, voltage line  3 external, voltage line      analog_ena[2]
       bus 2 (RB2)               bus 2 (RB2)
11   off: open, pulled down    off: open, pulled down        -
     by PDV (vcm_off)          by PDR (vref_off)
MON: 00 none, 01 vcm_rb to bus 2, 10 vref_rb to bus 2, 11 none.
Priority on bus 2 (decision 4; order confirmed 13 Dec):
 VCM = 10 and VREF = 10: VCM wins, VREF acts as 00 (replica);
 an external input (VCM or VREF = 10) wins over MON.
vcm_off = VCM = 11 OR NOT valid (today's pull-down while the
slot is off; confirmed 13 Dec); vref_off likewise.
Bus 2 / 3 resistors RB2 / RB3: 2 k (were 50 k; TO CONFIRM 3).""", X_TXT, yof["XVC1"] - 20, 0.36, True)

text("""code BIN / BOUT / BRB source           receiver / block         harness
00   i  Oguey-Aebischer (i_oa)    oa_core_pd               -
01   ii Banba bandgap (i_bg)      bg_core_pd               -
10   iii harness current          XRX0: ibias0 -> pads     ibias_ena[0]
                                  XRX1: ibias1 -> replica  ibias_ena[1]
                                  (decision 3)
11   iv external current          XRXE via XEXT from the   analog_ena[3]
                                  current line bus 3 (RB3)
IREF (reference current to bus 3): 00 none, 01 OA, 10 BG, 11 none.
Priority on bus 3 (decision 4; confirmed 13 Dec): an external current
 input (any channel = 11) wins over IREF.
ext_in = en_rxe = valid AND (BIN or BOUT or BRB = 11)
en_oa = valid AND (any channel = 00 OR IREF = 01 effective)
en_bg = valid AND (any channel = 01 OR IREF = 10 effective)
en_rxh0 = valid AND (BIN or BOUT = 10); en_rxh1 = valid AND BRB = 10
Bias cores become full macros: pad_ref_rb (the replica bias
generator), oa_core_pd, bg_core_pd (owner, 13 Dec): layouts
by l2-slot, full macros (testbench, CACE) by g2-slot.""",
     X_TXT, yof["XS2D_OA"] - 20, 0.36, True)


def mark(s, x, yy, size=0.3):
    text(s, x, yy, size, layer=5)


# TO CONFIRM 1 (priority order) and 2 (pull-down while not valid): confirmed by the owner, 13 Dec; markers removed.
# TO CONFIRM 3 for RB0 / RB1: closed 13 Dec (E / F stable, macros/s16_ctrl/verification/bus_resistors); RB2 / RB3 stay open.
mark("TO CONFIRM 3: RB2 / RB3 2 k (were 50 k):\nmonitor load on the replica output; g2-slot\nchecks it with the pad_ref_rb deck", X_CE, yof["XMVC"] - 95, 0.28)
# TO CONFIRM 4 (read-back pages) and 5 (macro builders): decided by the owner, 13 Dec; markers removed.

comp("devices/title.sym", 160, Y_VSS + 80, 0, 0, 'name=l0\nauthor="l1-logic-macros"')
with open(os.path.join(OUT, "s16_switch_matrix.sch"), "w") as f:
    f.write("\n".join(lines) + "\n")
if len(sys.argv) > 1:
    os.makedirs(sys.argv[1], exist_ok=True)
    with open(os.path.join(sys.argv[1], "s16_switch_matrix.expect"), "w") as f:
        json.dump(expect, f, indent=1)
print(f"s16_switch_matrix.sch rev. 2: west {len(west)}, east {len(east)} column elements; decoder pins {len(dec_pins)}; "
      f"{len(expect)} instances; y {Y_FIRST}..{Y_VSS}")
