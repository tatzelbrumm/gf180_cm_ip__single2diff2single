#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Writes matched_slot.yaml, the matched-variation exploration (g1-test-decks, task item 5)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), *[".."] * 5, "scripts", "acceptance"))
from deckgen import ANY, spec, param, enum, typ, iterations, cond, write  # noqa: E402

MOS = enum("typical", "ff", "ss", "sf", "fs")
RES = enum("typical", "ff", "ss")
TEMP = enum(-40, 27, 125)
VALL = enum(3.0, 3.3, 5.0, 5.5)

HEADER = """# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
#--------------------------------------------------------------
# CACE deck: matched-variation exploration (docs/launch/G1_test_decks_TASK.md item 5). NOT an acceptance gate.
# Written by gen_deck.py next to this file (g1-test-decks); edit the generator, not this file.
#--------------------------------------------------------------
# Records each macro's own quantities WITHOUT limits (reference current, I x R_unit at the pads' corner, replica
# vcm / vref, input pad gain / bandwidth / usable swing / phase margin / ring current, output pad gain / phase margin /
# output-stage quiescent current / ring current) and checks only the overall behaviour against docs/SPEC.md (pad
# gains, bandwidth, phase margins, quiescent current of the output stage, round-trip gain and error).
# Corner sets: matched (reference = unit-resistor current at the pads' corner), constant 5 uA, mismatch, and the
# matching broken on purpose (reference resistor at ss with the pads at ff and the reverse, temperatures differing,
# the replica's supply differing). 3.0 V gets its own set (headroom).
# DUT models/matched_slot_behav.spice: behavioural pads with three ASSUMED dependencies on k = I x R_unit / 0.7603 V
# (bandwidth ~ k, linear input range ~ k, output headroom ~ sqrt(iref)): see models/s2d_matched.inc. They show the
# mechanism, not the design's numbers. With the real netlists: write models/matched_slot_netlists.spice (the pads'
# and the slot's netlists) and run --model netlists; set probe_ip to the output device.
# ref_sel: 0 constant 5 uA, 1 matched (unit resistor in the netlist, same corner), 3 detached (ref_rc 1 / 1.2 / 0.8 =
# resistor typical / ss / ff, ref_temp its temperature; scripts/acceptance/iref_source.spice).
"""


def deck():
    d = {
        "name": "matched_slot",
        "description": "Matched-variation exploration: macro quantities over joint and broken corners, overall checks",
        "PDK": "gf180mcuD",
        "cace_format": 5.2,
        "authorship": {"designer": "Christoph Maier", "creation_date": "December 1, 2026", "license": "Apache-2.0"},
        "paths": {"root": ".", "schematic": "schematic", "netlist": "netlist", "templates": "templates",
                  "documentation": "_docs", "runs": "runs"},
        "pins": {p: {"description": p, "type": "signal", "direction": "inout"} for p in
                 ["DVDD_IN", "DVDD_OUT", "DVSS", "VDD", "VSS", "VDD_RB", "pad_in", "pad_out", "outp", "outn", "vcm",
                  "vref", "iref_in", "iref_out", "iref_rb", "en_3v3", "en_3v3_b"]},
        "default_conditions": {
            "vdd": cond("Ring supply (pads)", "DVDD", 3.3, "V"),
            "vdd_rb": cond("Supply of the reference and replica; 0 = the ring", "VDD ref", 0, "V"),
            "vddio": cond("Pads' 3.3 V supply", "VDD", 3.3, "V"),
            "corner_mos": cond("MOS corner (all)", "Corner MOS", "typical"),
            "corner_r": cond("Resistor corner of the netlist (pads; the reference too when ref_sel = 1)", "Corner R",
                             "typical"),
            "corner_cap": cond("MOS capacitor corner", "Corner C", "typical"),
            "corner_dio": cond("Diode corner", "Corner D", "typical"),
            "temp": cond("Temperature of the netlist", "Temperature", 27, "°C"),
            "ref_sel": cond("Reference: 0 constant 5 uA, 1 matched, 3 detached", "Ref", 1),
            "ref_rc": cond("Detached reference resistor factor (1 typ, 1.2 ss, 0.8 ff)", "Ref R corner", 1),
            "ref_temp": cond("Detached reference temperature", "Ref temp", 27, "°C"),
            "mismatch": cond("Local mismatch on", "Mismatch", 0),
            "probe_ip": cond("ngspice vector: PMOS output device current", "probe P", "@b.xdut.xd2s.bsrc[i]"),
        },
        "parameters": {},
    }
    P = d["parameters"]
    v = ["Iref", "IR", "Vcm", "Vref", "Gain_s2d", "f3dB_s2d", "Swing_s2d", "PM_s2d", "Iq_s2d", "Gain_d2s", "PM_d2s",
         "IqP", "Iq_d2s", "Gain_rt", "f3dB_rt", "Err_rt", "Hdrm_s2d"]

    def sp(tag):
        return {
            "Iref": spec("Reference current" + tag, "uA"),
            "IR": spec("I x R_unit at the pads' corner" + tag, "V"),
            "Vcm": spec("Replica vcm" + tag, "V"), "Vref": spec("Replica vref" + tag, "V"),
            "Gain_s2d": spec("Input pad gain (SPEC)" + tag, None, 1.99, 2, 2.01),
            "f3dB_s2d": spec("Input pad bandwidth (SPEC)" + tag, "MHz", 1, ANY, ANY),
            "Swing_s2d": spec("Input pad usable swing in the 0-1 V window" + tag, "V"),
            "PM_s2d": spec("Input pad phase margin, equivalent (SPEC)" + tag, "°", 60, ANY, ANY),
            "Iq_s2d": spec("Input pad ring current" + tag, "uA"),
            "Gain_d2s": spec("Output pad gain (SPEC)" + tag, None, 0.49, 0.5, 0.51),
            "PM_d2s": spec("Output pad phase margin, equivalent (SPEC)" + tag, "°", 60, ANY, ANY),
            "IqP": spec("Output-stage quiescent current (SPEC)" + tag, "uA", 150, ANY, 300),
            "Iq_d2s": spec("Output pad ring current" + tag, "uA"),
            "Gain_rt": spec("Round-trip gain (SPEC)" + tag, None, 0.975, 1, 1.025),
            "f3dB_rt": spec("Round-trip bandwidth (SPEC)" + tag, "MHz", 0.64, ANY, ANY),
            "Err_rt": spec("Round-trip error max, pad_in 0-1 V (SPEC)" + tag, "mV", ANY, ANY, 6.5),
            "Hdrm_s2d": spec("Input pad: supply minus its highest output in the window" + tag, "V")}
    full = {"corner_mos": MOS, "corner_r": RES, "temp": TEMP}
    P["matched_params"] = param("tb_matched.sch", v, sp(" [matched]"), dict(full, ref_sel=typ(1), vdd=VALL))
    P["const5u_params"] = param("tb_matched.sch", v, sp(" [constant 5 uA]"), dict(full, ref_sel=typ(0), vdd=VALL))
    P["matched_3v0_params"] = param("tb_matched.sch", v, sp(" [matched, 3.0 V]"),
                                    dict(full, ref_sel=typ(1), vdd=typ(3.0)))
    P["mm_params"] = param("tb_matched.sch", v, sp(" [matched, mismatch]"),
                           {"iterations": iterations(20), "mismatch": typ(1), "ref_sel": typ(1)}, collate="iterations")
    for name, rrc, cr in (("refss_padff", 1.2, "ff"), ("refff_padss", 0.8, "ss")):
        P[f"broken_{name}_params"] = param(
            "tb_matched.sch", v, sp(f" [broken: ref {name[3:5]}, pads {cr}]"),
            {"ref_sel": typ(3), "ref_rc": typ(rrc), "corner_r": typ(cr), "corner_mos": typ(cr),
             "temp": TEMP, "ref_temp": TEMP, "vdd": enum(3.0, 5.5)})
    P["broken_temp_params"] = param(
        "tb_matched.sch", v, sp(" [broken: ref temp != pad temp, typical]"),
        {"ref_sel": typ(3), "ref_rc": typ(1), "temp": enum(-40, 125), "ref_temp": enum(-40, 125),
         "vdd": enum(3.0, 5.5)})
    P["broken_supply_params"] = param(
        "tb_matched.sch", v, sp(" [broken: replica supply != ring]"),
        {"ref_sel": typ(1), "vdd": enum(3.0, 5.5), "vdd_rb": enum(3.0, 5.5)})
    return d


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    write(os.path.join(here, "matched_slot.yaml"), HEADER, deck())
