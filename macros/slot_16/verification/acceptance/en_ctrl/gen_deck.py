#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Writes en_ctrl.yaml, the acceptance deck of the slot's enable control (g1-test-decks). Limits: docs/SPEC.md."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), *[".."] * 5, "scripts", "acceptance"))
from deckgen import ANY, spec, param, enum, typ, cond, write  # noqa: E402

MOS = enum("typical", "ff", "ss", "sf", "fs")
S = 5.0 / 3.3

HEADER = """# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
#--------------------------------------------------------------
# CACE acceptance deck: en_ctrl (slot enable for both pads, fail-safe, and the reference select)
# Written by gen_deck.py next to this file (g1-test-decks); edit the generator, not this file.
#--------------------------------------------------------------
# Ported from the IHP deck macros/en_ctrl_3v3/verification/cace/en_ctrl_3v3.yaml (branch claude/c4-replica-bias),
# re-stated for the GF180 slot: no 1.2 V domain; the rule is g2-slot INTERFACE.md section 2 ("The enable rule"):
# en_3v3 is high only when enable = 1 and the slot's vdd_3v3 and vdd_5v0 are both up; with a slot supply off it is
# low (driven or undriven). Reference select (INTERFACE.md section 4, dig_in[6] refsel): sel_bg high = bandgap.
# DUT NAME AND PINS ARE AN ASSUMPTION of g1-test-decks: en_ctrl vdd3 vdd5 vss enable refsel en_3v3 en_3v3_b sel_bg.
# The mode block of g2-slot may differ (key, swap, mon, feed, ext): adapt "pins" and the XDUT lines, keep the checks.
# Limits: IHP en_ctrl_3v3 (output error 0.1 V, static currents 240 nA on the 3.3 V domain, enable input 0.3 nA,
# delays 40 / 410 ns); the 5 V domain's static current is scaled by 5.0/3.3 (PROPOSED).
# The pads' weak pull-downs on en_3v3 are modelled as 1 GOhm (assumption), the gate load as 50 fF (IHP).
"""


def deck():
    d = {
        "name": "en_ctrl",
        "description": "Slot enable control (fail-safe en_3v3 for both pads, reference select), acceptance deck",
        "PDK": "gf180mcuD",
        "cace_format": 5.2,
        "authorship": {"designer": "Christoph Maier", "creation_date": "December 1, 2026", "license": "Apache-2.0"},
        "paths": {"root": ".", "schematic": "schematic", "netlist": "netlist", "templates": "templates",
                  "documentation": "_docs", "runs": "runs"},
        "pins": {
            "vdd3": {"description": "Slot vdd_3v3", "type": "power", "direction": "inout"},
            "vdd5": {"description": "Slot vdd_5v0 (= ring behind its switch)", "type": "power", "direction": "inout"},
            "vss": {"description": "Ground", "type": "ground", "direction": "inout"},
            "enable": {"description": "Harness enable, 3.3 V", "type": "digital", "direction": "input"},
            "refsel": {"description": "Reference select (dig_in[6]), 1 = bandgap", "type": "digital",
                       "direction": "input"},
            "en_3v3": {"description": "Enable to both pads", "type": "digital", "direction": "output"},
            "en_3v3_b": {"description": "Complement", "type": "digital", "direction": "output"},
            "sel_bg": {"description": "Bandgap selected, 5 V domain", "type": "digital", "direction": "output"},
        },
        "default_conditions": {
            "vdd": cond("Slot vdd_5v0", "VDD5", 5.0, "V"),
            "vdd3": cond("Slot vdd_3v3", "VDD3", 3.3, "V"),
            "corner_mos": cond("MOS corner", "Corner MOS", "typical"),
            "corner_r": cond("Resistor corner", "Corner R", "typical"),
            "corner_cap": cond("MOS capacitor corner", "Corner C", "typical"),
            "corner_dio": cond("Diode corner", "Corner D", "typical"),
            "temp": cond("Temperature", "Temperature", 27, "°C"),
            "mismatch": cond("Local mismatch on", "Mismatch", 0),
            "case": cond("Supply / input case (see templates/src/tb_dc.tb)", "Case", 0),
            "scenario": cond("Transient: 0 enable pulse, 1 vdd_5v0 switched off", "Scenario", 0),
            "cload": cond("Load per output", "Cload", 50, "fF"),
        },
        "parameters": {},
    }
    P = d["parameters"]
    v = ["Verr_en", "Verr_enb", "Verr_sel", "I_vdd3", "I_vdd5", "I_en"]
    sp = {"Verr_en": spec("en_3v3 error", "V", ANY, ANY, 0.1, "abs(en_3v3 - expected); expected 0 in every case "
                          "with a slot supply off"),
          "Verr_enb": spec("en_3v3_b error (cases 0-3)", "V", ANY, ANY, 0.1),
          "Verr_sel": spec("sel_bg error (cases 0-3)", "V", ANY, ANY, 0.1),
          "I_vdd3": spec("Static current, vdd_3v3", "nA", ANY, ANY, 240),
          "I_vdd5": spec("Static current, vdd_5v0 (PROPOSED 240 nA x 5.0/3.3)", "nA", ANY, ANY, round(240 * S)),
          "I_en": spec("Current into the enable input", "nA", ANY, ANY, 0.3)}
    P["truth_params"] = param("tb_dc.sch", v, sp, {"case": enum(0, 1, 2, 3, 4, 5, 6, 7), "vdd": enum(3.3, 5.0)})
    P["pvt_params"] = param("tb_dc.sch", v, sp, {"case": enum(0, 1, 2, 3, 4, 5, 6, 7), "vdd": enum(3.0, 5.5),
                                                  "vdd3": enum(3.0, 3.6), "corner_mos": MOS, "temp": enum(-40, 125)})
    tv = ["td_on", "td_off", "Ven_end"]
    P["tran_en_params"] = param(
        "tb_tran.sch", tv,
        {"td_on": spec("Delay, enable rise to en_3v3 rise (50 %)", "ns", ANY, ANY, 40),
         "td_off": spec("Delay, enable fall to en_3v3 fall (50 %)", "ns", ANY, ANY, 410)},
        {"scenario": typ(0), "vdd": enum(3.0, 5.5), "corner_mos": MOS, "temp": enum(-40, 125)})
    P["tran_vdd5_params"] = param(
        "tb_tran.sch", tv,
        {"Ven_end": spec("en_3v3 3 us after vdd_5v0 went off (enable held high)", "V", ANY, ANY, 0.1)},
        {"scenario": typ(1), "vdd": enum(3.0, 5.5), "corner_mos": MOS, "temp": enum(-40, 125)})
    return d


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    write(os.path.join(here, "en_ctrl.yaml"), HEADER, deck())
