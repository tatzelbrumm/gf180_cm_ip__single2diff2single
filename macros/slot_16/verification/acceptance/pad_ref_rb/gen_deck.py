#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Writes pad_ref_rb.yaml, the acceptance deck of the replica bias (g1-test-decks). Limits: docs/SPEC.md, "Replica bias"."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), *[".."] * 5, "scripts", "acceptance"))
from deckgen import ANY, spec, param, enum, typ, iterations, cond, write  # noqa: E402

MOS = enum("typical", "ff", "ss", "sf", "fs")
MOS3 = enum("ss", "typical", "ff")
RES = enum("typical", "ff", "ss")
TEMP = enum(-40, 27, 125)
VALL = enum(3.0, 3.3, 5.0, 5.5)
S = 5.0 / 3.3

HEADER = """# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
#--------------------------------------------------------------
# CACE acceptance deck: pad_ref_rb (replica bias: vcm of both pads = the output pad's vref, and the input pad's vref)
# Written by gen_deck.py next to this file (g1-test-decks); edit the generator, not this file.
#--------------------------------------------------------------
# Ported from the IHP deck macros/pad_ref_rb/verification/cace/pad_ref_rb.yaml (tatzelbrumm/
# sg13cmos5l_cm_ip__single2diff2single, branch claude/c4-replica-bias). Limits: docs/SPEC.md, "Replica bias".
# DUT NAME AND PINS ARE AN ASSUMPTION of g1-test-decks (IHP name and pin order): pad_ref_rb vdd vss iref vcm vref
# en_3v3 en_3v3_b, on the slot's vdd_5v0 (= the ring behind its switch, g2-slot INTERFACE.md). When g2-slot names
# its block, change "name", "pins", paths.schematic and the XDUT line of templates/src/tb_dc.tb.
# vcm limits (2026-12-02): the interface window set by the coordinator, docs/migration/coordinator/LIMIT_CHANGES.md
# row 2026-12-01 17:25 (revised 18:01): 1.03 to 1.15 V at 3.0 V, 1.03 to 1.25 V at 3.3 to 5.5 V, including 3 sigma
# mismatch (so the mismatch group uses the 3.3 V window); "coordinator interface value, owner may override".
# The IHP bands (1.031 to 1.53 / 1.262 V, mismatch 1.2 to 1.32 V) are replaced.
# vref limits (2026-12-02 10:15, LIMIT_CHANGES): coordinator interface value from g2-input-pad's scan (INL <= 2 mV over
# u = +-0.35 V at vcm 1.12 V, all supplies): -40 C 0.10-1.15 V, 27 C 0.13-1.20 V, 125 C 0.37-1.28 V; the mismatch row
# uses the 27 C band (IHP had 0.35-0.50 / 0.47-0.51 / 0.55-0.70 V, mismatch 0.47-0.52 V).
# Ib (2026-12-03, owner, docs/migration/coordinator/LIMIT_CHANGES.md, migration 95f8bf7a): <= 35 uA typical (27 C, typical
# MOS / R, 3.0 to 5.5 V; group ib_typ_params) and <= 46 uA over all joint corners (the vcm groups). Replaces the IHP
# 25 uA at 3.0 / 3.3 V and the proposed 25 uA x 5.0/3.3 = 38 uA at 5.0 / 5.5 V. It is the deck's measurement: the
# replica bias with the bandgap core and the vcm leg (g2slot model).
# vcm and vref are device-referred bias voltages (replicas of pad devices), not supply-referred ranges: their IHP
# bands hold at every supply; only the supply current is scaled by 5.0/3.3 at 5.0 / 5.5 V (PROPOSED).
# The IHP bands were set for IHP devices; the real criterion is the round trip (../roundtrip) and the pads' decks
# run with the vcm / vref this block makes.
"""


def deck():
    d = {
        "name": "pad_ref_rb",
        "description": "Replica bias of the pads (vcm, vref), acceptance deck",
        "PDK": "gf180mcuD",
        "cace_format": 5.2,
        "authorship": {"designer": "Christoph Maier", "creation_date": "December 1, 2026", "license": "Apache-2.0"},
        "paths": {"root": ".", "schematic": "schematic", "netlist": "netlist", "templates": "templates",
                  "documentation": "_docs", "runs": "runs"},
        "pins": {
            "vdd": {"description": "Slot vdd_5v0 (3.0 ... 5.5 V)", "type": "power", "direction": "inout"},
            "vss": {"description": "Ground", "type": "ground", "direction": "inout"},
            "iref": {"description": "Reference current, 5 uA sourced in", "type": "signal", "direction": "input"},
            "vcm": {"description": "Common mode of both pads (input pad vcm, output pad vref)", "type": "signal",
                    "direction": "output"},
            "vref": {"description": "Input pad's vref", "type": "signal", "direction": "output"},
            "en_3v3": {"description": "Enable, 3.3 V logic", "type": "digital", "direction": "input"},
            "en_3v3_b": {"description": "Complement", "type": "digital", "direction": "input"},
        },
        "default_conditions": {
            "vdd": cond("Slot vdd_5v0", "VDD", 3.3, "V"),
            "corner_mos": cond("MOS corner", "Corner MOS", "typical"),
            "corner_r": cond("Resistor corner", "Corner R", "typical"),
            "corner_cap": cond("MOS capacitor corner", "Corner C", "typical"),
            "corner_dio": cond("Diode corner", "Corner D", "typical"),
            "temp": cond("Temperature", "Temperature", 27, "°C"),
            "iref_sel": cond("Reference current: 0 ideal, 1 slot reference (placeholder)", "Iref select", 0),
            "i_ref": cond("Ideal reference current", "Iref", 5e-06, "A"),
            "iref_on": cond("iref leg on", "Iref on", 1),
            "mismatch": cond("Local mismatch on", "Mismatch", 0),
            "ven": cond("en_3v3 level", "en", 3.3, "V"),
            "venb": cond("en_3v3_b level", "enb", 0, "V"),
        },
        "parameters": {},
    }
    P = d["parameters"]
    v = ["Vcm", "Vref", "Ib", "Iref"]

    IB_ALL = " (owner: <= 46 uA over all joint corners, LIMIT_CHANGES 95f8bf7a)"

    def sp(vcm=(ANY, ANY), vref=(ANY, ANY), ib=46, tag="", itag=IB_ALL):
        return {"Vcm": spec("Vcm" + tag, "V", vcm[0], ANY, vcm[1]),
                "Vref": spec("Vref" + tag, "V", vref[0], ANY, vref[1]),
                "Ib": spec("Supply current, without the reference" + itag, "uA", ANY, ANY, ib),
                "Iref": spec("Reference current (reported, never limited)", "uA")}
    full = {"corner_mos": MOS, "corner_r": RES, "temp": TEMP}
    P["vcm_3v3_params"] = param("tb_dc.sch", v, sp(vcm=(1.03, 1.25), tag=", 3.3 V (coordinator interface value, owner may override)"), dict(full, vdd=typ(3.3)))
    P["vcm_3v0_params"] = param("tb_dc.sch", v, sp(vcm=(1.03, 1.15), tag=", 3.0 V (coordinator interface value, owner may override)"), dict(full, vdd=typ(3.0)))
    P["vcm_5v0_params"] = param("tb_dc.sch", v,
                                sp(vcm=(1.03, 1.25), tag=", 5.0 / 5.5 V (coordinator interface value, owner may override)"),
                                dict(full, vdd=enum(5.0, 5.5)))
    P["ib_typ_params"] = param(
        "tb_dc.sch", v, {"Ib": spec("Supply current, typical 27 C, 3.0 .. 5.5 V (owner: <= 35 uA, LIMIT_CHANGES 95f8bf7a)", "uA",
                                    ANY, ANY, 35),
                         "Vcm": spec("Vcm, typical (reported)", "V"), "Vref": spec("Vref, typical (reported)", "V"),
                         "Iref": spec("Reference current (reported, never limited)", "uA")},
        {"vdd": VALL, "corner_mos": typ("typical"), "corner_r": typ("typical"), "temp": typ(27)})
    for name, t, lo, hi in (("room", 27, 0.13, 1.20), ("hot", 125, 0.37, 1.28), ("cold", -40, 0.10, 1.15)):
        P[f"vref_{name}_params"] = param(
            "tb_dc.sch", v, sp(vref=(lo, hi), ib=ANY, itag="", tag=f" at {t} C (coordinator interface value, owner may override)"),
            {"vdd": VALL, "corner_mos": MOS, "corner_r": RES, "temp": typ(t)})
    P["pd_params"] = param(
        "tb_dc.sch", v, {"Vcm": spec("Vcm, disabled", "V", ANY, ANY, 0.001),
                         "Vref": spec("Vref, disabled", "V", ANY, ANY, 0.001),
                         "Ib": spec("Supply current, disabled", "uA", ANY, ANY, 0.1)},
        {"ven": typ(0), "venb": typ(3.3), "iref_on": typ(0), "vdd": enum(3.6, 5.5), "corner_mos": enum("typical", "ff"),
         "temp": enum(27, 125)})
    P["mm_params"] = param(
        "tb_dc.sch", v, {"Vcm": spec("Vcm, mismatch, 3.3 V (coordinator interface value, owner may override)", "V", 1.03, ANY, 1.25),
                         "Vref": spec("Vref, mismatch, 27 C band (coordinator interface value, owner may override)", "V", 0.13, ANY, 1.20)},
        {"iterations": iterations(30), "mismatch": typ(1), "vdd": typ(3.3)}, collate="iterations")
    for sup, vv in (("3v3", enum(3.0, 3.3)), ("5v0", enum(5.0, 5.5))):
        grp = "3.0 / 3.3 V" if sup == "3v3" else "5.0 / 5.5 V"
        for sel, what in ((0, "ideal 5 uA"), (1, "slot reference")):
            P[f"track_{'ideal' if sel == 0 else 'ref'}_{sup}_params"] = param(
                "tb_dc.sch", v,
                {"Vcm": spec("Vcm, " + what + ", " + grp, "V"), "Vref": spec("Vref, " + what + ", " + grp, "V"),
                 "Ib": spec("Supply current, " + what + ", " + grp, "uA"),
                 "Iref": spec("Reference current, " + what + ", " + grp + " (reported, never limited)", "uA")},
                {"iref_sel": typ(sel), "vdd": vv, "corner_mos": MOS, "corner_r": RES, "temp": TEMP})
    return d


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    write(os.path.join(here, "pad_ref_rb.yaml"), HEADER, deck())
