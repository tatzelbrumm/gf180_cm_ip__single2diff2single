#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Writes macros/s16_ctrl/schematic/xschem/s16_sm_decoder.sch: the gate-level slot 16 switch-matrix decoder behind
the symbol s16_sm_decoder.sym (written by gen_s16_switch_matrix.py).

Source: docs/migration/coordinator/S16_SWITCH_MATRIX_MODES.md, revision 2 (sections 2 to 7), plus the read-back pages
(owner, 13 Dec, pattern 0xBAD). Cells: the glue library's 3.3 V Avalon wrappers std_inv_2, std_nand2_2, std_nor2_2,
std_mux4_2, std_tieh_4, std_tiel_4 (vdd_3v3), and one s16_ls5 (std_inv_2 -> level_shift_5v -> hv_inv_1, 3.3 V -> 5 V,
out = in, out_b = NOT in) per 5 V output: the level-shifter interface rows, laid out by l2-slot as arrays (owner,
12 Dec).

Conventions: 3.3 V decoded nets carry the suffix _3 where the 5 V port has the same name; active-low nets end in _n.
Connections are by labels (one label per pin, as in s16_mode.sch). The logic itself is the table LOGIC below; the
check is end-to-end on the xschem netlist (macros/s16_ctrl/verification/sm_decoder/verify_logic.py).

Usage: gen_s16_sm_decoder.py
"""
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
OUT = os.path.join(ROOT, "macros", "s16_ctrl", "schematic", "xschem")

G = "glue/{0}/schematic/xschem/{0}.sym"
# cell: symbol, input pins, output pins, VDD pin, VSS pin, vertical pitch
CELLS = {
    "inv":  (G.format("std_inv_2"), {"A": (-60, -10)}, {"Y": (60, -10)}, (0, -50), (0, 30), 100),
    "nand": (G.format("std_nand2_2"), {"A": (-60, -20), "B": (-60, 20)}, {"Y": (60, 0)}, (0, -50), (0, 50), 130),
    "nor":  (G.format("std_nor2_2"), {"A": (-60, -20), "B": (-60, 20)}, {"Y": (60, 0)}, (0, -50), (0, 50), 130),
    "mux":  (G.format("std_mux4_2"), {"A": (-60, -100), "B": (-60, -60), "C": (-60, -20), "D": (-60, 20),
                                      "S0": (-60, 80), "S1": (-60, 120)}, {"Y": (60, -40)}, (0, -140), (0, 160), 340),
    "tieh": (G.format("std_tieh_4"), {}, {"ONE": (60, -10)}, (0, -50), (0, 50), 130),
    "tiel": (G.format("std_tiel_4"), {}, {"ZERO": (60, -10)}, (0, -50), (0, 50), 130),
    "ls":   ("s16_ls5.sym", {"in": (-100, -20)}, {"out": (100, -20), "out_b": (100, 0)}, None, None, 200),
}
d = "dig_in[{}]".format


def field(p, hi, lo, outs):
    """2-bit field (dig_in[hi], dig_in[lo]): complements, active-low raw decodes p_00_n .. p_11_n, and validated outputs
    outs = (name for 00, 01, 10, 11) or None, each = valid AND (field == code)."""
    a1, a0 = d(hi), d(lo)
    cells = [(f"X{p}_I0", "inv", {"A": a0, "Y": f"{p}_a0_n"}), (f"X{p}_I1", "inv", {"A": a1, "Y": f"{p}_a1_n"})]
    srcs = {"00": (f"{p}_a1_n", f"{p}_a0_n"), "01": (f"{p}_a1_n", a0), "10": (a1, f"{p}_a0_n"), "11": (a1, a0)}
    for code, (x, y) in srcs.items():
        cells.append((f"X{p}_D{code}", "nand", {"A": x, "B": y, "Y": f"{p}_{code}_n"}))
    for code, o in zip(("00", "01", "10", "11"), outs):
        if o:
            cells.append((f"X{p}_V{code}", "nor", {"A": f"{p}_{code}_n", "B": "vb", "Y": o}))
    return cells


# ---- the logic: (block title, [(instance, cell, {pin: net})]) --------------------------------------------------------
LOGIC = [
    ("Guard: valid = enable AND d20 AND NOT d21 (KEY = 01)", [
        ("XG1", "nand", {"A": "enable", "B": d(20), "Y": "g_n"}),
        ("XG2", "nor", {"A": "g_n", "B": d(21), "Y": "valid"}),
        ("XG3", "inv", {"A": "valid", "Y": "vb"}),
    ]),
    ("SIG d2:0: ld A,E; lx B,F; sb C,E,F; bd D; en_s2d not D,111; en_d2s not C,111", [
        ("XS1", "inv", {"A": d(0), "Y": "s0_n"}), ("XS2", "inv", {"A": d(1), "Y": "s1_n"}),
        ("XS3", "inv", {"A": d(2), "Y": "s2_n"}),
        ("XS4", "nand", {"A": "s1_n", "B": "s0_n", "Y": "sig_x00_n"}),
        ("XS5", "nor", {"A": "sig_x00_n", "B": "vb", "Y": "ld_3"}),
        ("XS6", "nand", {"A": "s1_n", "B": d(0), "Y": "sig_x01_n"}),
        ("XS7", "nor", {"A": "sig_x01_n", "B": "vb", "Y": "lx_3"}),
        ("XS8", "nor", {"A": "s1_n", "B": "s0_n", "Y": "sig_x11"}),
        ("XS9", "nor", {"A": "sig_x11", "B": "vb", "Y": "en_s2d"}),
        ("XS10", "nand", {"A": "sig_x11", "B": "s2_n", "Y": "sig_011_n"}),
        ("XS11", "nor", {"A": "sig_011_n", "B": "vb", "Y": "bd_3"}),
        ("XS12", "nand", {"A": d(1), "B": "s0_n", "Y": "sig_x10_n"}),
        ("XS13", "nor", {"A": "sig_x10_n", "B": d(2), "Y": "sig_010"}),
        ("XS14", "nor", {"A": "s2_n", "B": d(1), "Y": "sig_10x"}),
        ("XS15", "nor", {"A": "sig_010", "B": "sig_10x", "Y": "sb_raw_n"}),
        ("XS16", "nor", {"A": "sb_raw_n", "B": "vb", "Y": "sb_3"}),
        ("XS17", "nand", {"A": "sig_x11", "B": d(2), "Y": "sig_111_n"}),
        ("XS18", "inv", {"A": "sig_111_n", "Y": "sig_111"}),
        ("XS19", "nor", {"A": "sig_010", "B": "sig_111", "Y": "d2s_raw"}),
        ("XS20", "inv", {"A": "d2s_raw", "Y": "d2s_raw_n"}),
        ("XS21", "nor", {"A": "d2s_raw_n", "B": "vb", "Y": "en_d2s"}),
    ]),
    ("BIN d4:3: input-pad bias source (00 OA, 01 BG, 10 harness, 11 external)",
     field("bin", 4, 3, ("s2d_oa_3", "s2d_bg_3", "s2d_hb_3", "s2d_ext_3"))),
    ("BOUT d6:5: output-pad bias source", field("bout", 6, 5, ("d2s_oa_3", "d2s_bg_3", "d2s_hb_3", "d2s_ext_3"))),
    ("BRB d8:7: replica-generator bias source", field("brb", 8, 7, ("irb_oa_3", "irb_bg_3", "irb_hb_3", "irb_ext_3"))),
    ("Receiver enables: external current (any channel 11), harness line 0 (BIN or BOUT 10)", [
        ("XE1", "nor", {"A": "s2d_ext_3", "B": "d2s_ext_3", "Y": "ext_sd_n"}),
        ("XE2", "inv", {"A": "irb_ext_3", "Y": "irb_ext_n"}),
        ("XE3", "nand", {"A": "ext_sd_n", "B": "irb_ext_n", "Y": "ext_any_3"}),
        ("XE4", "nor", {"A": "s2d_hb_3", "B": "d2s_hb_3", "Y": "rxh0_n"}),
        ("XE5", "inv", {"A": "rxh0_n", "Y": "rxh0_3"}),
    ]),
    ("IREF d10:9 to bus 3 (01 OA, 10 BG); an external current wins", [
        ("XI1", "inv", {"A": d(9), "Y": "iref_a0_n"}), ("XI2", "inv", {"A": d(10), "Y": "iref_a1_n"}),
        ("XI3", "nand", {"A": "iref_a1_n", "B": d(9), "Y": "iref_01_n"}),
        ("XI4", "nand", {"A": d(10), "B": "iref_a0_n", "Y": "iref_10_n"}),
        ("XI5", "nor", {"A": "vb", "B": "ext_any_3", "Y": "iref_ok"}),
        ("XI6", "inv", {"A": "iref_ok", "Y": "iref_ok_n"}),
        ("XI7", "nor", {"A": "iref_01_n", "B": "iref_ok_n", "Y": "iref_oa_3"}),
        ("XI8", "nor", {"A": "iref_10_n", "B": "iref_ok_n", "Y": "iref_bg_3"}),
        ("XI9", "nand", {"A": "iref_01_n", "B": "iref_10_n", "Y": "iref_req"}),
    ]),
    ("Core enables: OA if any channel 00 or IREF to bus 3 = OA; BG likewise with 01", [
        ("XC1", "nor", {"A": "s2d_oa_3", "B": "d2s_oa_3", "Y": "oa_a_n"}),
        ("XC2", "nor", {"A": "irb_oa_3", "B": "iref_oa_3", "Y": "oa_b_n"}),
        ("XC3", "nand", {"A": "oa_a_n", "B": "oa_b_n", "Y": "en_oa_3"}),
        ("XC4", "nor", {"A": "s2d_bg_3", "B": "d2s_bg_3", "Y": "bg_a_n"}),
        ("XC5", "nor", {"A": "irb_bg_3", "B": "iref_bg_3", "Y": "bg_b_n"}),
        ("XC6", "nand", {"A": "bg_a_n", "B": "bg_b_n", "Y": "en_bg_3"}),
    ]),
    ("VCM d14:13: 00 replica, 01 vbias, 10 bus 2, 11 off; off also while not valid",
     field("vcm", 14, 13, ("vcm_rep_3", "vcm_hb_3", "vcm_ext_3", None)) + [
        ("XVCM_OFF", "nand", {"A": "valid", "B": "vcm_11_n", "Y": "vcm_off_3"}),
    ]),
    ("VREF d16:15: as VCM; VCM = 10 wins bus 2 (VREF then acts as 00)", [
        ("Xvref_I0", "inv", {"A": d(15), "Y": "vref_a0_n"}), ("Xvref_I1", "inv", {"A": d(16), "Y": "vref_a1_n"}),
        ("Xvref_D00", "nor", {"A": d(16), "B": d(15), "Y": "vref_00"}),
        ("Xvref_D01", "nand", {"A": "vref_a1_n", "B": d(15), "Y": "vref_01_n"}),
        ("Xvref_D10", "nand", {"A": d(16), "B": "vref_a0_n", "Y": "vref_10_n"}),
        ("Xvref_D11", "nand", {"A": d(16), "B": d(15), "Y": "vref_11_n"}),
        ("Xvref_V01", "nor", {"A": "vref_01_n", "B": "vb", "Y": "vref_hb_3"}),
        ("XVREF_OFF", "nand", {"A": "valid", "B": "vref_11_n", "Y": "vref_off_3"}),
        ("XVR1", "nand", {"A": "valid", "B": "vcm_10_n", "Y": "vrx_n"}),
        ("XVR2", "nor", {"A": "vref_10_n", "B": "vrx_n", "Y": "vref_ext_3"}),
        ("XVR3", "nor", {"A": "vref_10_n", "B": "vcm_10_n", "Y": "vv_conf"}),
        ("XVR4", "nor", {"A": "vref_00", "B": "vv_conf", "Y": "vrep_raw_n"}),
        ("XVR5", "nor", {"A": "vrep_raw_n", "B": "vb", "Y": "vref_rep_3"}),
    ]),
    ("MON d18:17 on bus 2 (01 vcm_rb, 10 vref_rb); an external input wins", [
        ("Xmon_I0", "inv", {"A": d(17), "Y": "mon_a0_n"}), ("Xmon_I1", "inv", {"A": d(18), "Y": "mon_a1_n"}),
        ("Xmon_D01", "nand", {"A": "mon_a1_n", "B": d(17), "Y": "mon_01_n"}),
        ("Xmon_D10", "nand", {"A": d(18), "B": "mon_a0_n", "Y": "mon_10_n"}),
        ("XM1", "nand", {"A": "vcm_10_n", "B": "vref_10_n", "Y": "bus2_ext"}),
        ("XM2", "nor", {"A": "bus2_ext", "B": "vb", "Y": "bus2_free"}),
        ("XM3", "inv", {"A": "bus2_free", "Y": "bus2_free_n"}),
        ("XM4", "nor", {"A": "mon_01_n", "B": "bus2_free_n", "Y": "mon_vcm_3"}),
        ("XM5", "nor", {"A": "mon_10_n", "B": "bus2_free_n", "Y": "mon_vref_3"}),
        ("XM6", "nand", {"A": "mon_01_n", "B": "mon_10_n", "Y": "mon_req"}),
    ]),
    ("Read-back page 0, bits 8 to 11: bus-2 user, bus-3 output, priority applied", [
        ("XB1", "nor", {"A": "mon_vcm_3", "B": "mon_vref_3", "Y": "mon_any_n"}),
        ("XB2", "inv", {"A": "vcm_ext_3", "Y": "vcm_ext_n"}),
        ("XB3", "nand", {"A": "vcm_ext_n", "B": "mon_any_n", "Y": "rb8"}),
        ("XB4", "inv", {"A": "vref_ext_3", "Y": "vref_ext_n"}),
        ("XB5", "nand", {"A": "vref_ext_n", "B": "mon_any_n", "Y": "rb9"}),
        ("XB6", "nor", {"A": "iref_oa_3", "B": "iref_bg_3", "Y": "rb10_n"}),
        ("XB7", "inv", {"A": "rb10_n", "Y": "rb10"}),
        ("XB8", "inv", {"A": "vv_conf", "Y": "vv_conf_n"}),
        ("XB9", "nand", {"A": "bus2_ext", "B": "mon_req", "Y": "pr2_n"}),
        ("XB10", "nand", {"A": "ext_any_3", "B": "iref_req", "Y": "pr3_n"}),
        ("XB11", "nand", {"A": "vv_conf_n", "B": "pr2_n", "Y": "pr12"}),
        ("XB12", "inv", {"A": "pr12", "Y": "pr12_n"}),
        ("XB13", "nand", {"A": "pr12_n", "B": "pr3_n", "Y": "pr_any"}),
        ("XB14", "inv", {"A": "pr_any", "Y": "pr_any_n"}),
        ("XB15", "nor", {"A": "pr_any_n", "B": "vb", "Y": "rb11"}),
    ]),
]
PAGE0 = ["valid", "en_s2d", "en_d2s", "en_oa_3", "en_bg_3", "rxh0_3", "irb_hb_3", "ext_any_3", "rb8", "rb9", "rb10",
         "rb11"]
PATTERN = 0xBAD
MUX = [("XT1", "tieh", {"ONE": "tie_one"}), ("XT2", "tiel", {"ZERO": "tie_zero"})] + [
    (f"XRB{k}", "mux", {"A": PAGE0[k], "B": d(k), "C": d(k + 12),
                        "D": "tie_one" if PATTERN >> k & 1 else "tie_zero", "S0": d(22), "S1": d(23),
                        "Y": f"dig_out[{k}]"}) for k in range(12)]
LOGIC.append((f"Read-back mux, PG = d23:22: 00 page 0, 01 dig_in[11:0], 10 dig_in[23:12], 11 0x{PATTERN:03X}", MUX))

# ---- level-shifter interface rows: (instance, 3.3 V input, out port, out_b port, load) -------------------------------
X2 = "2 xgates: ena (nfet_05v0 2/0.6) / ena_b (pfet_05v0 2/0.5) gates"
X1 = "1 xgate: ena / ena_b gate"
CAS = "cascode-gate selector of one bias_dist_pd branch (size set by its redesign)"
LS = [
    ("XLS_ld", "ld_3", "ld", "ld_b", X2), ("XLS_lx", "lx_3", "lx", "lx_b", X2),
    ("XLS_sb", "sb_3", "sb", "sb_b", X2), ("XLS_bd", "bd_3", "bd", "bd_b", X2),
] + [(f"XLS_{p}_{s}", f"{p}_{s}_3", f"{p}_{s}", f"{p}_{s}_b", CAS)
     for p in ("s2d", "d2s", "irb") for s in ("oa", "bg", "hb", "ext")] + [
    ("XLS_vcm_rep", "vcm_rep_3", "vcm_rep", "vcm_rep_b", X1), ("XLS_vcm_hb", "vcm_hb_3", "vcm_hb", "vcm_hb_b", X1),
    ("XLS_vcm_ext", "vcm_ext_3", "vcm_ext", "vcm_ext_b", X1),
    ("XLS_vcm_off", "vcm_off_3", "vcm_off", None, "pull-down XPDV gate (nfet_06v0 1/1)"),
    ("XLS_vref_rep", "vref_rep_3", "vref_rep", "vref_rep_b", X1),
    ("XLS_vref_hb", "vref_hb_3", "vref_hb", "vref_hb_b", X1),
    ("XLS_vref_ext", "vref_ext_3", "vref_ext", "vref_ext_b", X1),
    ("XLS_vref_off", "vref_off_3", "vref_off", None, "pull-down XPDR gate (nfet_06v0 1/1)"),
    ("XLS_mon_vcm", "mon_vcm_3", "mon_vcm", "mon_vcm_b", X1),
    ("XLS_mon_vref", "mon_vref_3", "mon_vref", "mon_vref_b", X1),
    ("XLS_iref_oa", "iref_oa_3", "iref_oa", "iref_oa_b", "cascode-gate selector of the OA core's bus-3 output branch"),
    ("XLS_iref_bg", "iref_bg_3", "iref_bg", "iref_bg_b", "cascode-gate selector of the BG core's bus-3 output branch"),
    ("XLS_ext_in", "ext_any_3", "ext_in", "ext_in_b", "1 xgate (XEXT)"),
    ("XLS_en_rxe", "ext_any_3", "en_rxe", None, "receiver XRXE enable (placeholder s16_bias_rx)"),
    ("XLS_en_rxh0", "rxh0_3", "en_rxh0", None, "receiver XRX0 enable (placeholder s16_bias_rx)"),
    ("XLS_en_rxh1", "irb_hb_3", "en_rxh1", None, "receiver XRX1 enable (placeholder s16_bias_rx)"),
    ("XLS_en_oa", "en_oa_3", "en_oa", "en_oa_b", "oa_core_pd en / en_b"),
    ("XLS_en_bg", "en_bg_3", "en_bg", "en_bg_b", "bg_core_pd en / en_b"),
    ("XLS_en_rb", "valid", "en_rb", "en_rb_b", "pad_ref_rb en / en_b, bias_dist_pd replica channel en_b"),
    ("XLS_bch_s2d", "en_s2d", None, "bch_s2d_b", "bias_dist_pd input-pad channel en_b (high: channel off)"),
    ("XLS_bch_d2s", "en_d2s", None, "bch_d2s_b", "bias_dist_pd output-pad channel en_b (high: channel off)"),
]
OUT3 = ["en_s2d", "en_d2s"]          # 3.3 V outputs straight from the logic (the pads' en_3v3)

# ---- drawing --------------------------------------------------------------------------------------------------------
lines = ["v {xschem version=3.4.8RC file_version=1.3}", "G {}", "K {}", "V {}", "S {}", "F {}", "E {}"]
n = [0]


def comp(sym, x, y, rot, flip, props):
    lines.append(f"C {{{sym}}} {x} {y} {rot} {flip} {{{props}}}")


def wire(x1, y1, x2, y2, net):
    lines.append(f"N {x1} {y1} {x2} {y2} {{lab={net}}}")


def lab(x, y, net, flip=0, rot=0):
    n[0] += 1
    comp("devices/lab_pin.sym", x, y, rot, flip, f"name=l{n[0]}\nsig_type=std_logic\nlab={net}")


def text(s, x, y, size=0.3, layer=None):
    s = s.replace("{", "(").replace("}", ")")
    lines.append(f"T {{{s}}} {x} {y} 0 0 {size} {size} {{{'layer=' + str(layer) if layer else ''}}}")


def port(kind, x, y, net, flip=0):
    n[0] += 1
    comp(f"devices/{kind}.sym", x, y, 0, flip, f"name=p{n[0]}\nlab={net}")


def place(inst, cell, pins, x, y, outports=()):
    sym, ins, outs, vddp, vssp, _ = CELLS[cell]
    comp(sym, x, y, 0, 0, f"name={inst}")
    for p, (dx, dy) in ins.items():
        wire(x + dx, y + dy, x + dx - 40, y + dy, pins[p]); lab(x + dx - 40, y + dy, pins[p])
    for p, (dx, dy) in outs.items():
        net = pins[p]
        wire(x + dx, y + dy, x + dx + 40, y + dy, net)
        if net in outports:
            port("opin", x + dx + 40, y + dy, net)
        else:
            lab(x + dx + 40, y + dy, net, flip=1)
    if vddp:
        lab(x + vddp[0], y + vddp[1], "vdd3", rot=1)            # text upwards, away from the cell
        lab(x + vssp[0], y + vssp[1], "vss", rot=1, flip=1)     # text downwards


COLS = [  # blocks per column
    ["Guard", "SIG"], ["BIN", "BOUT", "BRB"], ["Receiver", "IREF", "Core"], ["VCM", "VREF"], ["MON", "Read-back page"],
    ["Read-back mux"],
]
X0, DX, Y0 = 520, 760, 260
blocks = {(title.split()[0].rstrip(":") if not title.startswith("Read-back") else
           ("Read-back mux" if "mux" in title else "Read-back page")): (title, cells) for title, cells in LOGIC}
ncell = {}
ymax = 0
for ci, col in enumerate(COLS):
    x, y = X0 + DX * ci, Y0
    for key in col:
        title, cells = blocks[key]
        text(title if len(title) < 60 else title[:58] + "\n" + title[58:], x - 200, y - 10, 0.25)
        y += 90
        for inst, cell, pins in cells:
            # place by the cell's real extent (supply pins included), so no two cells share a pin position
            _, ins, outs, vddp, vssp, _ = CELLS[cell]
            dys = [p[1] for p in list(ins.values()) + list(outs.values())] + [vddp[1], vssp[1]]
            top, bot = min(dys), max(dys)
            yy = y - top + 10
            place(inst, cell, pins, x, yy, OUT3)
            ncell[cell] = ncell.get(cell, 0) + 1
            y += bot - top + 90
        y += 110
    ymax = max(ymax, y)

# level-shifter rows: two columns
XL0 = X0 + DX * len(COLS) + 160
per = (len(LS) + 1) // 2
text("LEVEL-SHIFTER INTERFACE ROWS, 3.3 V -> 5 V (vdd_5v0): one s16_ls5 per 5 V output\n"
     "(std_inv_2 -> level_shift_5v -> hv_inv_1; out = in, out_b = NOT in).\n"
     "Layout: l2-slot, as arrays of the three cells (owner, 12 Dec). List with loads: S16_SM_DECODER.md.",
     XL0 - 160, Y0 - 120, 0.25, layer=4)
for k, (inst, a, o, ob, load) in enumerate(LS):
    x = XL0 + (k // per) * 760
    y = Y0 + 120 + (k % per) * CELLS["ls"][5]
    comp("s16_ls5.sym", x, y, 0, 0, f"name={inst}")
    wire(x - 100, y - 20, x - 140, y - 20, a); lab(x - 140, y - 20, a)
    for net, dy, tag in ((o, -20, "out"), (ob, 0, "out_b")):
        if net:
            wire(x + 100, y + dy, x + 140, y + dy, net); port("opin", x + 140, y + dy, net)
        else:
            nm = f"{inst[4:]}_{tag}_unused"           # deliberately open: named, and marked with noconn
            wire(x + 100, y + dy, x + 140, y + dy, nm); lab(x + 140, y + dy, nm, flip=1)
            n[0] += 1; comp("devices/noconn.sym", x + 120, y + dy, 0, 0, f"name=nc{n[0]}")
    lab(x - 20, y - 60, "vdd3", rot=1); lab(x + 20, y - 60, "vdd5", rot=1); lab(x, y + 60, "vss", rot=1, flip=1)
    ymax = max(ymax, y + 150)

# ports
port("ipin", 140, Y0 - 40, "enable"); wire(140, Y0 - 40, 200, Y0 - 40, "enable"); lab(200, Y0 - 40, "enable", flip=1)
port("ipin", 140, Y0, "dig_in[23:0]"); wire(140, Y0, 200, Y0, "dig_in[23:0]")
lab(200, Y0, "dig_in[23:0]", flip=1)
xr = X0 + DX * (len(COLS) - 1)
port("opin", xr + 200, Y0 - 40, "dig_out[11:0]"); wire(xr + 140, Y0 - 40, xr + 200, Y0 - 40, "dig_out[11:0]")
lab(xr + 140, Y0 - 40, "dig_out[11:0]")
for k, s in enumerate(("vdd3", "vdd5", "vss")):
    port("iopin", 140, Y0 + 80 + 40 * k, s, flip=1)
    wire(140, Y0 + 80 + 40 * k, 200, Y0 + 80 + 40 * k, s); lab(200, Y0 + 80 + 40 * k, s, flip=1)

nlog = sum(v for c, v in ncell.items() if c in ("inv", "nand", "nor"))
text(f"s16_sm_decoder (gf180mcuD): slot 16 switch-matrix decoder, gate level. Source: "
     f"docs/migration/coordinator/S16_SWITCH_MATRIX_MODES.md rev. 2; explained in "
     f"docs/migration/l1-logic-macros/S16_SM_DECODER.md.\n"
     f"3.3 V cells (vdd3): {nlog} logic gates ({ncell.get('inv', 0)} std_inv_2, {ncell.get('nand', 0)} std_nand2_2, "
     f"{ncell.get('nor', 0)} std_nor2_2), {ncell.get('mux', 0)} std_mux4_2, {ncell.get('tieh', 0)} std_tieh_4, "
     f"{ncell.get('tiel', 0)} std_tiel_4. Level shifters: {len(LS)} s16_ls5.\n"
     f"Generated by macros/glue/scripts/gen_s16_sm_decoder.py; checked by macros/s16_ctrl/verification/sm_decoder "
     f"(exhaustive logic check of the netlist, transistor-level spot check).",
     140, Y0 - 230, 0.3)
comp("devices/title.sym", 160, ymax + 120, 0, 0, 'name=l0\nauthor="l1-logic-macros"')
with open(os.path.join(OUT, "s16_sm_decoder.sch"), "w") as f:
    f.write("\n".join(lines) + "\n")
print(f"s16_sm_decoder.sch: {nlog} logic gates {ncell}, {len(LS)} level shifters")
