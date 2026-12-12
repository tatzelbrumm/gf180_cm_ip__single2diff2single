# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Draw the proposed slot 16 switch matrix as an xschem sheet, functional level (owner's request via the coordinator,
12 Dec 2026). Source: docs/migration/coordinator/S16_SWITCH_MATRIX_MODES.md (migration c6b9f34f), a draft; the open
points of its section 10 are marked on the sheet. Style: the owner's hand edits of s16_ctrl / s16_mode (12 Dec) and
sudelbuecher/skills/xschem-analog-schematic/SKILL.md, "Digital control and switch sheets":
- decoder | switches | analog trunks, left to right; one switch column (xgate, vdd_5v0) with the vdd5 / vss trunks
  running straight through the off-centre supply pins (the "pin inside a wire" hits of sch_lint -v are intended);
- every decoder output pair sits at the height of its switch, so each control is one straight wire; a pair that drives
  two switches taps the second one by two short verticals;
- analog nets as vertical trunks right of the column, one dot per switch pin, one horizontal to the port;
- every net named once: ports, or a lab_wire at the driver / on the trunk.

Writes, in macros/s16_ctrl/schematic/xschem/: s16_switch_matrix.sch, s16_sm_decoder.sym (placeholder block: 3.3 V
decode plus level shifters, not drawn), s16_bias_rx.sym (placeholder block: bias current receiver). Also writes the
expected pin -> net map (s16_switch_matrix.expect, JSON, in the output folder given) for the netlist check.

    python3 macros/glue/scripts/gen_s16_switch_matrix.py [expect_dir]
"""
import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
OUT = os.path.join(ROOT, "macros", "s16_ctrl", "schematic", "xschem")
XG = "glue/xgate/schematic/xschem/xgate.sym"
NF = "symbols/nfet_06v0.sym"
RES = "symbols/ppolyf_u_1k_6p0.sym"

# ---- geometry -----------------------------------------------------------------------------------------------------
X_PL = 60                 # left port column
X_DEC = 500               # decoder centre; pins at X_DEC -/+ 120
DEC_HW = 120
X_SW = 1300               # switch column centre
X_TR0 = X_SW + 160        # first analog trunk
TR_PITCH = 40
X_RES = X_TR0 + 11 * TR_PITCH + 60   # bus resistors (rot 3: P left at -30, M right at +30, B below at +20)
X_VSSR = X_RES + 70                  # vss line for the resistor bulks
X_PR = X_VSSR + 50                   # right port column
X_TXT = X_PR + 260                   # truth tables
Y_VDD5, Y_VDD3 = 0, 40
Y_DEC_TOP = 120
P = 120                   # switch pitch inside a group
GAP = 40                  # extra space between groups
BAND_GAP = 240            # extra space between bands (band title)

TRUNK = {  # x slot of each analog trunk (bands are stacked; a slot is reused by another band)
    "outp": 0, "outn": 1, "vinp": 2, "vinn": 3, "bus0": 4, "bus1": 5,
    "vcm_rb": 0, "vref_rb": 1, "vbias": 2, "vcm": 3, "vref": 4,
    "i_oa": 0, "i_bg": 1, "i_hb0": 2, "i_hb1": 3, "i_ext": 4, "s2d_iref": 5, "d2s_iref": 6, "irb": 7,
    "rx_ext_in": 8, "bus2": 9, "bus3": 10,
}
INTERNAL = {"bus0", "bus1", "bus2", "bus3", "i_hb0", "i_hb1", "i_ext", "rx_ext_in"}   # trunks without a port

# ---- the column, top to bottom ------------------------------------------------------------------------------------
# (band, kind, inst, ctrl, in_net, out_net, tap): kind xg = xgate, pd = nfet pull-down, rx = receiver block;
# tap = True: shares the control pair of the element above (no own decoder pin)
COL = [
    (1, "xg", "XLD1", "ld", "outp", "vinp", False), (1, "xg", "XLD2", "ld", "outn", "vinn", True),
    (1, "xg", "XLX1", "lx", "outp", "vinn", False), (1, "xg", "XLX2", "lx", "outn", "vinp", True),
    (1, "xg", "XSB1", "sb", "outp", "bus0", False), (1, "xg", "XSB2", "sb", "outn", "bus1", True),
    (1, "xg", "XBD1", "bd", "bus0", "vinp", False), (1, "xg", "XBD2", "bd", "bus1", "vinn", True),
    (2, "xg", "XVC1", "vcm_rep", "vcm_rb", "vcm", False), (2, "xg", "XVC2", "vcm_hb", "vbias", "vcm", False),
    (2, "xg", "XVC3", "vcm_ext", "bus2", "vcm", False), (2, "pd", "PDV", "vcm_off", None, "vcm", False),
    (2, "xg", "XVR1", "vref_rep", "vref_rb", "vref", False), (2, "xg", "XVR2", "vref_hb", "vbias", "vref", False),
    (2, "xg", "XVR3", "vref_ext", "bus3", "vref", False), (2, "pd", "PDR", "vref_off", None, "vref", False),
    (2, "xg", "XMCM", "mcm", "vcm_rb", "bus2", False), (2, "xg", "XMRF", "mref", "vref_rb", "bus3", False),
]
for cons, short, hb in (("s2d_iref", "s2d", "i_hb0"), ("d2s_iref", "d2s", "i_hb0"), ("irb", "rb", "i_hb1")):
    for src, tag in (("i_oa", "oa"), ("i_bg", "bg"), (hb, "hb"), ("i_ext", "ext")):
        COL.append((3, "xg", f"X{short.upper()}_{tag.upper()}", f"{short}_{tag}", src, cons, False))
COL += [
    (3, "xg", "XOA2", "oa_bus2", "i_oa", "bus2", False), (3, "xg", "XOA3", "oa_bus3", "i_oa", "bus3", False),
    (3, "xg", "XBG2", "bg_bus2", "i_bg", "bus2", False), (3, "xg", "XBG3", "bg_bus3", "i_bg", "bus3", False),
    (3, "xg", "XEX2", "ext_bus2", "bus2", "rx_ext_in", False), (3, "xg", "XEX3", "ext_bus3", "bus3", "rx_ext_in", False),
    (3, "rx", "XRXE", "en_rxe", "rx_ext_in", "i_ext", False),
    (3, "rx", "XRX0", "en_rxh0", "ibias0", "i_hb0", False),
    (3, "rx", "XRX1", "en_rxh1", "ibias1", "i_hb1", False),
]
SINGLE_OUT = ["en_s2d", "en_d2s", "en_oa", "en_bg"]     # decoder outputs that leave the sheet (to ports)
RES_ON = {"bus0": "RB0", "bus1": "RB1", "bus2": "RB2", "bus3": "RB3"}

# ---- place the column ---------------------------------------------------------------------------------------------
y = Y_DEC_TOP + 260
band_top = {}
placed = []               # (band, kind, inst, ctrl, in, out, tap, y)
prev = None
for e in COL:
    band, kind, inst, ctrl, a, b, tap = e
    if prev is not None:
        if band != prev[0]:
            y += P + BAND_GAP
        elif tap:
            y += P
        else:
            y += P + GAP
    band_top.setdefault(band, y)
    placed.append(e + (y,))
    prev = e
Y_LAST = y
Y_SINGLE0 = Y_LAST + 140
Y_DEC_BOT = Y_SINGLE0 + 20 * (2 * len(SINGLE_OUT) - 1) + 60
Y_VSS = Y_DEC_BOT + 140

lines = ["v {xschem version=3.4.8RC file_version=1.3}", "G {}", "K {}", "V {}", "S {}", "F {}", "E {}"]
expect = {}               # inst -> {pin: net}
nlab = [0]
wires = []


def wire(x1, y1, x2, y2, net):
    wires.append((x1, y1, x2, y2, net))
    lines.append(f"N {x1} {y1} {x2} {y2} {{lab={net}}}")


def comp(sym, x, yy, rot, flip, props):
    lines.append(f"C {{{sym}}} {x} {yy} {rot} {flip} {{{props}}}")


def lab_wire(x, yy, net):
    nlab[0] += 1
    comp("devices/lab_wire.sym", x, yy, 0, 0, f"name=lw{nlab[0]}\nsig_type=std_logic\nlab={net}")


def text(s, x, yy, size=0.3, mono=False):
    s = s.replace("{", "(").replace("}", ")")
    lines.append(f"T {{{s}}} {x} {yy} 0 0 {size} {size} {{{'font=monospace' if mono else ''}}}")


# ---- decoder block ------------------------------------------------------------------------------------------------
dec_pins = []             # (name, dx, y, dir)
Y_EN, Y_DIG = Y_DEC_TOP + 40, Y_DEC_TOP + 80
dec_pins += [("dig_in[23:0]", -DEC_HW, Y_DIG, "in"), ("enable", -DEC_HW, Y_EN, "in")]
for band, kind, inst, ctrl, a, b, tap, yy in placed:
    if tap:
        continue
    if kind == "xg":
        dec_pins += [(ctrl, DEC_HW, yy - 20, "out"), (ctrl + "_b", DEC_HW, yy + 20, "out")]
    elif kind == "pd":
        dec_pins += [(ctrl, DEC_HW, yy, "out")]
    else:
        dec_pins += [(ctrl, DEC_HW, yy - 20, "out")]
for k, s in enumerate(SINGLE_OUT):
    dec_pins.append((s, DEC_HW, Y_SINGLE0 + 40 * k, "out"))
dec_pins += [("vdd3", -60, Y_DEC_TOP, "inout"), ("vdd5", -20, Y_DEC_TOP, "inout"), ("vss", 20, Y_DEC_BOT, "inout")]

sym = ["v {xschem version=3.4.8RC file_version=1.3}", "G {}",
       'K {type=subcircuit\nformat="@name @pinlist @symname"\ntemplate="name=XDEC"\n}', "V {}", "S {}", "E {}"]
sym.append(f"P 4 5 {-DEC_HW} {Y_DEC_TOP} {DEC_HW} {Y_DEC_TOP} {DEC_HW} {Y_DEC_BOT} {-DEC_HW} {Y_DEC_BOT} "
           f"{-DEC_HW} {Y_DEC_TOP} {{}}")
for name, dx, yy, d in dec_pins:
    sym.append(f"B 5 {dx - 2.5} {yy - 2.5} {dx + 2.5} {yy + 2.5} {{name={name} dir={d}}}")
    if name in ("vdd3", "vdd5", "vss"):
        continue
    if dx > 0:
        sym.append(f"T {{{name}}} {dx - 6} {yy - 6} 0 1 0.15 0.15 {{}}")
    elif dx < 0:
        sym.append(f"T {{{name}}} {dx + 6} {yy - 6} 0 0 0.15 0.15 {{}}")
    else:
        pass
sym.append(f"T {{vdd3}} -56 {Y_DEC_TOP + 6} 0 0 0.15 0.15 {{}}")
sym.append(f"T {{vdd5}} -16 {Y_DEC_TOP + 20} 0 0 0.15 0.15 {{}}")
sym.append(f"T {{vss}} 24 {Y_DEC_BOT - 20} 0 0 0.15 0.15 {{}}")
sym.append(f"T {{@symname}} -100 {Y_DEC_TOP + 130} 0 0 0.3 0.3 {{}}")
sym.append(f"T {{@name}} -100 {Y_DEC_TOP - 30} 0 0 0.25 0.25 {{}}")
sym.append(f"T {{placeholder block:\n3.3 V decode (gates)\n+ level shifters\nto vdd_5v0\n(not drawn yet)}} -100 "
           f"{Y_DEC_TOP + 170} 0 0 0.2 0.2 {{}}")
with open(os.path.join(OUT, "s16_sm_decoder.sym"), "w") as f:
    f.write("\n".join(sym) + "\n")

rx = ["v {xschem version=3.4.8RC file_version=1.3}", "G {}",
      'K {type=subcircuit\nformat="@name @pinlist @symname"\ntemplate="name=XRX"\n}', "V {}", "S {}", "E {}",
      "P 4 5 -40 -40 40 -40 40 40 -40 40 -40 -40 {}",
      "B 5 -42.5 -22.5 -37.5 -17.5 {name=en dir=in}",
      "B 5 37.5 -22.5 42.5 -17.5 {name=iin dir=inout}",
      "B 5 37.5 17.5 42.5 22.5 {name=iout dir=inout}",
      "B 5 -22.5 -42.5 -17.5 -37.5 {name=vdd dir=inout}",
      "B 5 17.5 37.5 22.5 42.5 {name=vss dir=inout}",
      "T {en} -35 -26 0 0 0.15 0.15 {}", "T {iin} 35 -26 0 1 0.15 0.15 {}", "T {iout} 35 14 0 1 0.15 0.15 {}",
      "T {rx} -16 -10 0 0 0.3 0.3 {}", "T {@name} -40 48 0 0 0.2 0.2 {}",
      "T {placeholder: NMOS diode,\nturned to PMOS gates} 46 30 0 0 0.12 0.12 {}"]
with open(os.path.join(OUT, "s16_bias_rx.sym"), "w") as f:
    f.write("\n".join(rx) + "\n")

# ---- texts at the top ---------------------------------------------------------------------------------------------
text("s16_switch_matrix (gf180mcuD): PROPOSED slot 16 switch matrix, functional level. Draft for the owner's review, "
     "not the final circuit.", X_PL, -330)
text("Source: docs/migration/coordinator/S16_SWITCH_MATRIX_MODES.md (migration c6b9f34f, 12 Dec 2026), sections 2 to "
     "7; its section 10 decisions are open and marked OPEN on the sheet.", X_PL, -300, 0.25)
text("Decoder: one block (3.3 V decode + level shifters to vdd_5v0, about 33 level_shift_5v chains, section 8), not "
     "drawn. Switches: xgate (vdd_5v0); controls x / x_b at 5 V.", X_PL, -275, 0.25)
text("Generated by macros/glue/scripts/gen_s16_switch_matrix.py (l1-logic-macros); style of s16_ctrl / s16_mode "
     "after the owner's 12 Dec edits.", X_PL, -250, 0.25)

# ---- rails and left ports -----------------------------------------------------------------------------------------
comp("devices/iopin.sym", X_PL, Y_VDD5, 0, 1, "name=p_vdd5\nlab=vdd5")
comp("devices/iopin.sym", X_PL, Y_VDD3, 0, 1, "name=p_vdd3\nlab=vdd3")
comp("devices/iopin.sym", X_PL, Y_VSS, 0, 1, "name=p_vss\nlab=vss")
comp("devices/ipin.sym", X_PL, Y_EN, 0, 0, "name=p_enable\nlab=enable")
comp("devices/ipin.sym", X_PL, Y_DIG, 0, 0, "name=p_dig_in\nlab=dig_in[23:0]")
wire(X_PL, Y_VDD5, X_SW - 20, Y_VDD5, "vdd5")
wire(X_PL, Y_VDD3, X_DEC - 60, Y_VDD3, "vdd3")
wire(X_DEC - 60, Y_VDD3, X_DEC - 60, Y_DEC_TOP, "vdd3")
wire(X_DEC - 20, Y_VDD5, X_DEC - 20, Y_DEC_TOP, "vdd5")
wire(X_PL, Y_EN, X_DEC - DEC_HW, Y_EN, "enable")
wire(X_PL, Y_DIG, X_DEC - DEC_HW, Y_DIG, "dig_in[23:0]")
wire(X_DEC + 20, Y_DEC_BOT, X_DEC + 20, Y_VSS, "vss")
wire(X_PL, Y_VSS, X_VSSR, Y_VSS, "vss")
comp("s16_sm_decoder.sym", X_DEC, 0, 0, 0, "name=XDEC")
expect["XDEC"] = {n: (n if n not in ("vdd3", "vdd5", "vss") else n) for n, *_ in dec_pins}

# column supply trunks: vdd5 from the top rail to the last vdd pin, vss from the first vss pin to the bottom rail
wire(X_SW - 20, Y_VDD5, X_SW - 20, Y_LAST - 40, "vdd5")
wire(X_SW + 20, placed[0][7] + 40, X_SW + 20, Y_VSS, "vss")

# ---- the column ---------------------------------------------------------------------------------------------------
taps = {}                 # net -> list of y (rows where a horizontal reaches its trunk)
port_row = {}
row_owner = {}


def tap(net, x_pin, yy):
    if net in TRUNK:
        xt = X_TR0 + TR_PITCH * TRUNK[net]
        wire(x_pin, yy, xt, yy, net)
        taps.setdefault(net, []).append(yy)
        port_row.setdefault(net, yy)
    else:                 # no trunk: straight to its port on the right edge
        wire(x_pin, yy, X_PR, yy, net)
        comp("devices/iopin.sym", X_PR, yy, 0, 0, f"name=p_{net}\nlab={net}")
    row_owner.setdefault(yy, set()).add(net)


band_y0 = {}
prev_ctrl_rows = None
for band, kind, inst, ctrl, a, b, tp, yy in placed:
    band_y0.setdefault(band, yy)
    if kind == "xg":
        comp(XG, X_SW, yy, 0, 0, f"name={inst}")
        expect[inst] = {"ena": ctrl, "ena_b": ctrl + "_b", "in": a, "out": b, "vdd": "vdd5", "vss": "vss"}
        if not tp:
            wire(X_DEC + DEC_HW, yy - 20, X_SW - 40, yy - 20, ctrl)
            wire(X_DEC + DEC_HW, yy + 20, X_SW - 40, yy + 20, ctrl + "_b")
            lab_wire(X_DEC + DEC_HW + 60, yy - 20, ctrl)
            lab_wire(X_DEC + DEC_HW + 220, yy + 20, ctrl + "_b")
            prev_ctrl_rows = (yy - 20, yy + 20)
        else:             # second switch of a pair: two short verticals from the pair's control wires
            r1, r2 = prev_ctrl_rows
            wire(X_SW - 60, r1, X_SW - 60, yy - 20, ctrl)
            wire(X_SW - 60, yy - 20, X_SW - 40, yy - 20, ctrl)
            wire(X_SW - 80, r2, X_SW - 80, yy + 20, ctrl + "_b")
            wire(X_SW - 80, yy + 20, X_SW - 40, yy + 20, ctrl + "_b")
        tap(a, X_SW + 40, yy - 20)
        tap(b, X_SW + 40, yy + 20)
    elif kind == "pd":    # nfet_06v0 pull-down right of the supply trunks: G at X_SW+40, D/S/B at X_SW+80
        xn = X_SW + 60
        comp(NF, xn, yy, 0, 0, f"name={inst}\nL=1u\nW=1u\nnf=1\nm=1\n"
             "ad=\"'int((nf+1)/2) * W/nf * 0.18u'\"\npd=\"'2*int((nf+1)/2) * (W/nf + 0.18u)'\"\n"
             "as=\"'int((nf+2)/2) * W/nf * 0.18u'\"\nps=\"'2*int((nf+2)/2) * (W/nf + 0.18u)'\"\n"
             "nrd=\"'0.18u / W'\"\nnrs=\"'0.18u / W'\"\nsa=0\nsb=0\nsd=0\nmodel=nfet_06v0\nspiceprefix=X")
        expect["X" + inst] = {"D": b, "G": ctrl, "S": "vss", "B": "vss"}
        wire(X_DEC + DEC_HW, yy, xn - 20, yy, ctrl)
        lab_wire(X_DEC + DEC_HW + 60, yy, ctrl)
        wire(xn + 20, yy, xn + 20, yy + 30, "vss")              # bulk to source
        wire(xn + 20, yy + 30, X_SW + 20, yy + 30, "vss")       # source to the vss trunk
        tap(b, xn + 20, yy - 30)                                 # drain to its trunk
    else:                 # receiver block, placed like an xgate
        comp("s16_bias_rx.sym", X_SW, yy, 0, 0, f"name={inst}")
        expect[inst] = {"en": ctrl, "iin": a, "iout": b, "vdd": "vdd5", "vss": "vss"}
        wire(X_DEC + DEC_HW, yy - 20, X_SW - 40, yy - 20, ctrl)
        lab_wire(X_DEC + DEC_HW + 60, yy - 20, ctrl)
        tap(a, X_SW + 40, yy - 20)
        tap(b, X_SW + 40, yy + 20)

# decoder outputs that leave the sheet
for k, s in enumerate(SINGLE_OUT):
    yy = Y_SINGLE0 + 40 * k
    wire(X_DEC + DEC_HW, yy, X_PR, yy, s)
    comp("devices/opin.sym", X_PR, yy, 0, 0, f"name=p_{s}\nlab={s}")

# ---- trunks, ports, bus resistors ---------------------------------------------------------------------------------
res_rows = []
for net, rows in taps.items():
    xt = X_TR0 + TR_PITCH * TRUNK[net]
    y0, y1 = min(rows), max(rows)
    if y1 > y0:
        wire(xt, y0, xt, y1, net)
    if net in RES_ON:     # bus trunk -> resistor -> analog_bus<k> port, on the trunk's first row
        r = max(rows) if net == "bus1" else port_row[net]
        rn = RES_ON[net]
        k = net[-1]
        wire(xt, r, X_RES - 30, r, net)
        comp(RES, X_RES, r, 3, 0, f"name={rn}\nW=1e-6\nL=50e-6\nmodel=ppolyf_u_1k_6p0\nspiceprefix=X\nm=1")
        expect["X" + rn] = {"P": net, "M": f"analog_bus{k}", "B": "vss"}
        wire(X_RES + 30, r, X_PR, r, f"analog_bus{k}")
        comp("devices/iopin.sym", X_PR, r, 0, 0, f"name=p_analog_bus{k}\nlab=analog_bus{k}")
        wire(X_RES, r + 20, X_RES, r + 40, "vss")
        wire(X_RES, r + 40, X_VSSR, r + 40, "vss")
        res_rows.append(r + 40)
    elif net not in INTERNAL:
        r = port_row[net]
        wire(xt, r, X_PR, r, net)
        comp("devices/iopin.sym", X_PR, r, 0, 0, f"name=p_{net}\nlab={net}")
# internal trunks: one label at the top of the trunk (on its first tap row, just right of the trunk)
for net in sorted(INTERNAL):
    if net in taps:
        xt = X_TR0 + TR_PITCH * TRUNK[net]
        lab_wire(xt, min(taps[net]), net)
# vss line of the resistor bulks, down to the vss rail
wire(X_VSSR, min(res_rows), X_VSSR, Y_VSS, "vss")

# ---- band titles and truth tables ---------------------------------------------------------------------------------
B1, B2, B3 = band_y0[1], band_y0[2], band_y0[3]
text("1  Signal crossbar, SIG (section 3): ld, lx, sb, bd", X_DEC + DEC_HW + 20, B1 - 150, 0.35)
text("2  Pad bias voltages VCM / VREF and monitors MCM / MREF (section 6)", X_DEC + DEC_HW + 20, B2 - 150, 0.35)
text("3  Bias currents BIN / BOUT / BRB (section 4), reference current to the bus OAB / BGB (section 5), XBL",
     X_DEC + DEC_HW + 20, B3 - 150, 0.35)
text("Drawn as a crossbar of xgates. The real selection is by cascode gate (today's selbg scheme, extended to 1 of 4 "
     "per channel): each channel gets four cascoded PMOS branches, one per source.", X_DEC + DEC_HW + 20, B3 - 115,
     0.22)
text("ivcm follows irb (BRB): today ivcm always comes from the bandgap (XPBV / XPBCV).", X_DEC + DEC_HW + 20,
     B3 - 90, 0.22)

text("""Bit assignment (section 2), proposal:
 2:0 SIG   4:3 BIN   6:5 BOUT   8:7 BRB
10:9 OAB (9 bus 2, 10 bus 3)   12:11 BGB (11 bus 2, 12 bus 3)
14:13 VCM  16:15 VREF  17 MCM  18 MREF  19 XBL
21:20 KEY (20 = 1, 21 = 0)   23:22 spare
valid = enable AND d20 AND NOT d21
not valid: every switch open, both pads off, every core off.
Normal operation: only KEY set -> mode A, all bias from OA,
pad voltages from the replica, monitors and bus outputs off.
OPEN 1: bit assignment, KEY guard, the two isolation codes.
OPEN 5: read-back of the decoded state on dig_out (12 bits free).
Outputs: x / x_b drive xgate ena / ena_b; en_* are single.""", X_TXT, Y_DEC_TOP - 40, 0.4, True)

text("""SIG  mode                  ld  lx  sb  bd  en_s2d en_d2s analog_ena
000  A straight             on  -   -   -   1      1      -
001  B crossed              -   on  -   -   1      1      -
010  C input pad to bus     -   -   on  -   1      0      0,1
011  D bus to output pad    -   -   -   on  0      1      0,1
100  E = A, tapped to bus   on  -   on  -   1      1      0,1
101  F = B, tapped to bus   -   on  on  -   1      1      0,1
110  isolate, pads on       -   -   -   -   1      1      -
111  isolate, pads off      -   -   -   -   0      0      -
ld: A, E   lx: B, F   sb: C, E, F   bd: D   (each AND valid)
en_s2d = valid AND NOT (D or 111); en_d2s = valid AND NOT (C or 111)
Pad enables split: slot_16 needs en_3v3_s2d and en_3v3_d2s.
A disabled pad also loses its bias (its channel en<k>_b high).
OPEN 2: E / F put the input-pad polarity on the bus (sb, drawn);
        alternative: the output-pad side (bd).""", X_TXT, B1 + 360, 0.4, True)

text("""code VCM: vcm to both pads     VREF: vref to the input pad   harness
00   1 replica vcm_rb          1 replica vref_rb             -
01   2 harness vbias           2 harness vbias               vbias_ena
10   3 external, bus 2 (RB2)   3 external, bus 3 (RB3)       analog_ena[2]/[3]
11   off: open, pulled down    off: open, pulled down        -
     by PDV (vcm_off)          by PDR (vref_off)
MCM = 1: vcm_rb to bus 2 (analog_ena[2]); MREF = 1: vref_rb to bus 3 ([3]).
With VCM = 00 the monitor sees what the pads get; else the unloaded replica.
slot_16: remove the permanent links XRB2 (bus2-vcm), XRB3 (bus3-vref);
their 50 k resistors stay, now in front of the switches. New port: vbias.
OPEN 4: bus 2 / bus 3 users conflict (section 7): at most one function per
        line. Test script rejects conflicting words (proposed) or decoder
        priority in hardware.
OPEN 6: vcm_rb / vref_rb come from pad_ref_rb; the ReplicaBias macro
        (name, who builds it) is open.""", X_TXT, B2 - 20, 0.4, True)

text("""code BIN / BOUT / BRB source          receiver / block         harness
00   i  Oguey-Aebischer (i_oa)   oa_core_pd               -
01   ii Banba bandgap (i_bg)     bg_core_pd               -
10   iii harness current         XRX0 (ibias0 -> pads)    ibias_ena[0]
                                 XRX1 (ibias1 -> replica) ibias_ena[1]
11   iv external, analog bus     XRXE, input bus 2 or 3   analog_ena[2]/[3]
                                 by XBL (ext_bus2/ext_bus3)
consumers: s2d_iref (BIN), d2s_iref (BOUT), irb + ivcm (BRB);
one-hot per channel: 12 select lines.
OAB / BGB (bit bus 3, bit bus 2): 00 none, 01 bus 2, 10 bus 3,
11 both (ties the lines); one extra PMOS output branch per core.
en_oa = valid AND (any channel 00 OR OAB != 00)
en_bg = valid AND (any channel 01 OR BGB != 00); receivers likewise.
Harness lines ibias0 / ibias1 source current into the slot;
slot_16 needs ports ibias0, ibias1 (the wrapper has them).
OPEN 3: ibias0 to the pads and ibias1 to the replica (drawn),
        or one line for all.
OPEN 4: bus 2 / bus 3 conflicts, see band 2.""", X_TXT, B3 - 20, 0.4, True)

def mark(s, x, yy, size=0.3):
    s = s.replace("{", "(").replace("}", ")")
    lines.append(f"T {{{s}}} {x} {yy} 0 0 {size} {size} {{layer=5}}")


yof = {e[2]: e[7] for e in placed}
mark("OPEN 1, 5:\nbit assignment, KEY guard,\nisolation codes; read-back\non dig_out (text, right)", X_PL, Y_DIG + 60, 0.25)
mark("OPEN 2: E / F tap the bus on the input-pad side (sb, drawn)\nor on the output-pad side (bd)", X_DEC + DEC_HW + 60, yof["XSB1"] - 95)
mark("OPEN 4: bus 2 / bus 3 have several users (VCM / VREF ext, MCM / MREF,\nOAB / BGB, external bias): test script or decoder priority", X_DEC + DEC_HW + 60, yof["XMCM"] - 95)
mark("OPEN 6: vcm_rb / vref_rb come from pad_ref_rb;\nReplicaBias macro: name, and who builds it", X_DEC + DEC_HW + 60, B2 - 110)
mark("OPEN 3: ibias0 to the pads and ibias1 to the replica (drawn),\nor one harness line for all", X_DEC + DEC_HW + 60, yof["XRX0"] - 95)


comp("devices/title.sym", 160, Y_VSS + 80, 0, 0,
     'name=l0\nauthor="l1-logic-macros"')

with open(os.path.join(OUT, "s16_switch_matrix.sch"), "w") as f:
    f.write("\n".join(lines) + "\n")
exp_dir = sys.argv[1] if len(sys.argv) > 1 else None
if exp_dir:
    os.makedirs(exp_dir, exist_ok=True)
    with open(os.path.join(exp_dir, "s16_switch_matrix.expect"), "w") as f:
        json.dump(expect, f, indent=1)
print(f"s16_switch_matrix.sch: {len(placed)} column elements, {len(wires)} wires, {nlab[0]} wire labels; "
      f"decoder pins {len(dec_pins)}; sheet {X_PL}..{X_TXT + 1400} x {-330}..{Y_VSS + 200}")
