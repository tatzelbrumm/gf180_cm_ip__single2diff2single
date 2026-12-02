#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Writes roundtrip_s2d_d2s.yaml, the slot-level round trip (input pad into output pad) (g1-test-decks).
Limits: docs/SPEC.md, "Round trip"."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), *[".."] * 5, "scripts", "acceptance"))
from deckgen import ANY, spec, param, enum, typ, cond, write  # noqa: E402

MOS = enum("typical", "ff", "ss", "sf", "fs")
MOS3 = enum("ss", "typical", "ff")
RES = enum("typical", "ff", "ss")
TEMP = enum(-40, 27, 125)
V33 = enum(3.0, 3.3)
V50 = enum(5.0, 5.5)
S = 5.0 / 3.3

HEADER = f"""# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
#--------------------------------------------------------------
# CACE acceptance deck: roundtrip_s2d_d2s (input pad into output pad, the slot's default loop)
# Written by gen_deck.py next to this file (g1-test-decks); edit the generator, not this file.
#--------------------------------------------------------------
# Ported from the IHP slot-level round trip docs/slot7_hookup/tier1 (run_tier1.py, results.txt; tatzelbrumm/
# sg13cmos5l_cm_ip__single2diff2single, branch claude/c4-replica-bias): pad_out = vcm + (pad_in - vref), error
# max over pad_in 0 ... 1 V with the output unloaded. Limits: docs/SPEC.md, "Round trip".
# The DUT is a wrapper (models/roundtrip_s2d_d2s_*.spice): outp -> vinp, outn -> vinn, the output pad's vref = vcm.
# Models: ideal (both pads ideal: must pass), wrong (input pad gain 1.96: must fail), netlists (the pads' design
# netlists, as written by their own acceptance decks run with --model design).
# The slot bias (vcm, vref) is ideal here (v_cm 1.25 V, v_ref 0.5 V as the IHP replica); the iref legs follow
# iref_sel like the pad decks. When g2-slot publishes macros/slot_16, this deck can take the slot instead of the
# wrapper (switch matrix, replica bias, reference): see docs/migration/g1-test-decks/SUMMARY.md, open problems.
# 3.3 V group: pad_in 0 ... 1 V around vref 0.5 V (IHP); 5.0 / 5.5 V group: 0 ... 1.515 V around 0.758 V
# (x 5.0/3.3, PROPOSED). Supply currents scaled likewise (PROPOSED).
"""


def deck():
    d = {
        "name": "roundtrip_s2d_d2s",
        "description": "Round trip: input pad (gain 2) into output pad (gain 1/2), acceptance deck",
        "PDK": "gf180mcuD",
        "cace_format": 5.2,
        "authorship": {"designer": "Christoph Maier", "creation_date": "December 1, 2026", "license": "Apache-2.0"},
        "paths": {"root": ".", "schematic": "schematic", "netlist": "netlist", "templates": "templates",
                  "documentation": "_docs", "runs": "runs"},
        "pins": {
            "DVDD": {"description": "Pad ring supply", "type": "power", "direction": "inout"},
            "DVSS": {"description": "Pad ring ground", "type": "ground", "direction": "inout"},
            "VDD": {"description": "Pads' 3.3 V supply", "type": "power", "direction": "inout"},
            "VSS": {"description": "Pads' 3.3 V ground", "type": "ground", "direction": "inout"},
            "pad_in": {"description": "Input pad", "type": "signal", "direction": "input"},
            "pad_out": {"description": "Output pad", "type": "signal", "direction": "output"},
            "vcm": {"description": "Common mode of both pads", "type": "signal", "direction": "input"},
            "vref": {"description": "Input pad's vref", "type": "signal", "direction": "input"},
            "iref_in": {"description": "Input pad's iref", "type": "signal", "direction": "input"},
            "iref_out": {"description": "Output pad's iref", "type": "signal", "direction": "input"},
            "en_3v3": {"description": "Enable", "type": "digital", "direction": "input"},
            "en_3v3_b": {"description": "Complement", "type": "digital", "direction": "input"},
        },
        "default_conditions": {
            "vdd": cond("Ring supply DVDD", "DVDD", 3.3, "V"),
            "vddio": cond("Pads' 3.3 V supply", "VDD", 3.3, "V"),
            "v_cm": cond("vcm", "Vcm", 1.25, "V"),
            "v_ref": cond("Input pad's vref", "Vref", 0.5, "V"),
            "win_hi": cond("Top of the pad_in sweep", "Win hi", 1.0, "V"),
            "vin0": cond("pad_in DC", "Vin", 0.5, "V"),
            "vstep": cond("pad_in step", "Vstep", 0, "V"),
            "rsrc": cond("Source resistance", "Rsrc", 50, "Ω"),
            "rload": cond("Load at pad_out to vcm", "Rload", 1e9, "Ω"),
            "cload": cond("Load capacitance at pad_out", "Cload", 1e-12, "F"),
            "vout_pd": cond("pad_out held at (pd)", "Vout pd", 1.25, "V"),
            "corner_mos": cond("MOS corner", "Corner MOS", "typical"),
            "corner_r": cond("Resistor corner", "Corner R", "typical"),
            "corner_cap": cond("MOS capacitor corner", "Corner C", "typical"),
            "corner_dio": cond("Diode corner", "Corner D", "typical"),
            "temp": cond("Temperature", "Temperature", 27, "°C"),
            "iref_sel": cond("Reference current: 0 ideal, 1 slot reference (placeholder)", "Iref select", 0),
            "i_ref": cond("Ideal reference current", "Iref", 5e-06, "A"),
            "iref_on": cond("iref legs on", "Iref on", 1),
            "mismatch": cond("Local mismatch on", "Mismatch", 0),
            "slot_bias": cond("1: the DUT makes vcm, vref, iref (design model with the slot); 0: ideal sources", "Slot bias", 0),
            "ven": cond("en_3v3 level", "en", 3.3, "V"),
            "venb": cond("en_3v3_b level", "enb", 0, "V"),
        },
        "parameters": {},
    }
    P = d["parameters"]
    full = {"corner_mos": MOS, "corner_r": RES, "temp": TEMP}
    dcv = ["Gain_rt", "Offset", "Err_max", "Iring"]

    def dcs(iring, tag):
        return {"Gain_rt": spec("Round-trip gain", None, 0.975, 1, 1.025,
                                "d(pad_out)/d(pad_in) at vref +-0.1 V; limits = products of the pad limits"),
                "Offset": spec("Round-trip offset at pad_in = vref", "mV", -6, ANY, 6,
                               "derived: input 1 mV x 1 + output 5 mV"),
                "Err_max": spec("Round-trip error max over the window" + tag, "mV", ANY, ANY, 6.5,
                                "|pad_out - (vcm + pad_in - vref)|; IHP tier 1 worst case 6.49 mV"),
                "Iring": spec("Ring current, both pads" + (" (PROPOSED x 5.0/3.3)" if tag else ""), "uA", ANY, ANY,
                              iring, "sum of the pad limits 135 + 400 uA")}
    P["dc_3v3_params"] = param("tb_dc.sch", dcv, dcs(535, ""), dict(full, vdd=V33))
    P["dc_5v0_params"] = param("tb_dc.sch", dcv, dcs(round(535 * S), " (window PROPOSED x 5.0/3.3)"),
                               dict(full, vdd=V50, v_ref=typ(round(0.5 * S, 3)), win_hi=typ(round(1.0 * S, 3))))
    P["ac_params"] = param(
        "tb_ac.sch", ["Acl_dB", "f3dB", "Peak_dB"],
        {"Acl_dB": spec("Round-trip gain at 1 kHz", "dB", ANY, 0, ANY),
         "f3dB": spec("Round-trip bandwidth", "MHz", 0.64, ANY, ANY, "derived: two first-order 1 MHz stages"),
         "Peak_dB": spec("Round-trip peaking", "dB", ANY, ANY, 1, "output pad limit")},
        dict(full, vdd=enum(3.0, 3.3, 5.0, 5.5), rload=typ(1000), cload=typ(1e-10)))
    P["tran_params"] = param(
        "tb_tran.sch", ["t_settle", "Overshoot"],
        {"t_settle": spec("Round-trip settling to 1 %, 0.5 V step", "us", ANY, ANY, 2,
                          "derived: sum of the pad limits 1 + 1 us"),
         "Overshoot": spec("Round-trip overshoot", "%", ANY, ANY, 15, "output pad limit")},
        {"vstep": typ(0.5), "rload": typ(1000), "cload": typ(1e-10), "vdd": enum(3.0, 5.5), "corner_mos": MOS3,
         "temp": TEMP})
    pds = lambda i, tag: {  # noqa: E731
        "Iring_pd": spec("Ring current, both pads off" + tag, "nA", ANY, ANY, i, "sum of the pad limits"),
        "Ipad_in": spec("Input pad leakage, off", "nA", -100, ANY, 100),
        "Ipad_out": spec("Output pad leakage, off", "nA", -100, ANY, 100)}
    pdc = {"ven": typ(0), "venb": typ(3.3), "iref_on": typ(0), "corner_mos": enum("typical", "ff"),
           "temp": enum(27, 125)}
    P["pd_3v3_params"] = param("tb_pd.sch", ["Iring_pd", "Ipad_in", "Ipad_out"], pds(2000, ""),
                               dict(pdc, vdd=V33))
    P["pd_5v0_params"] = param("tb_pd.sch", ["Iring_pd", "Ipad_in", "Ipad_out"],
                               pds(round(2000 * S), " (PROPOSED x 5.0/3.3)"), dict(pdc, vdd=V50))
    tv = ["Gain_rt", "f3dB", "Swing", "Iring", "Iref"]
    trk = lambda what: {  # noqa: E731
        "Gain_rt": spec("Round-trip gain, " + what), "f3dB": spec("Round-trip bandwidth, " + what, "MHz"),
        "Swing": spec("Usable input swing (within 2 mV of the line), " + what, "V"),
        "Iring": spec("Ring current, both pads, " + what, "uA"),
        "Iref": spec("Reference current itself, " + what + " (reported, never limited)", "uA")}
    for sup, vv, extra in (("3v3", V33, {}), ("5v0", V50, {"v_ref": typ(round(0.5 * S, 3))})):
        for sel, what in ((0, "ideal 5 uA"), (1, "slot reference")):
            P[f"track_{'ideal' if sel == 0 else 'ref'}_{sup}_params"] = param(
                "tb_track.sch", tv, trk(what + ", " + ("3.0 / 3.3 V" if sup == "3v3" else "5.0 / 5.5 V")),
                dict(full, iref_sel=typ(sel), vdd=vv, rload=typ(1000), cload=typ(1e-10), **extra))
    return d


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    write(os.path.join(here, "roundtrip_s2d_d2s.yaml"), HEADER, deck())
