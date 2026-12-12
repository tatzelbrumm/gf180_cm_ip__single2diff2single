#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Writes gf180mcu_IOPadSingle2Diff.yaml, the acceptance deck of the input pad (g1-test-decks).
Limits: docs/SPEC.md, table "Input pad"; every number below names its IHP origin there."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "scripts",
                                "acceptance"))
from deckgen import ANY, spec, param, xy, enum, typ, iterations, cond, write  # noqa: E402

MOS = enum("typical", "ff", "ss", "sf", "fs")
MOS3 = enum("ss", "typical", "ff")
RES = enum("typical", "ff", "ss")
TEMP = enum(-40, 27, 125)
V33 = enum(3.0, 3.3)
V50 = enum(5.0, 5.5)
S = 5.0 / 3.3  # supply scaling of supply currents at 5.0 V (proposed)
# Input range (owner 2026-12-03 ~12:15 UTC, "keep today's design"; docs/migration/coordinator/LIMIT_CHANGES.md on
# migration): INL <= 2 mV over u = +-0.35 V at every supply. Replaces the IHP 3.3 V window (pad 0.1 .. 1.0 V at
# vref 0.5 V, u = -0.4 .. +0.5 V) and the scaled 5.0 V window (u = +-0.758 V).
U_RANGE = 0.35
# Operating point of the dc and window rows (coordinator 2026-12-03 12:22): v_cm = 1.12 V at every supply, the
# interface value (LIMIT_CHANGES 2026-12-01 17:25) at which the owner's known input range is stated.
VCM_OP = 1.12

HEADER = f"""# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
#--------------------------------------------------------------
# CACE acceptance deck: gf180mcu_IOPadSingle2Diff (input pad, single-ended in, differential out, gain 2)
# Written by gen_deck.py next to this file (g1-test-decks); edit the generator, not this file.
#--------------------------------------------------------------
# Ported from the IHP deck sg13cmos5l_IOPadSingle2Diff.yaml (tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single,
# branch claude/c4-replica-bias). Limits and their origin: docs/SPEC.md, table "Input pad".
# DUT pins (docs/launch/G2_input_pad_TASK.md): DVDD DVSS VDD VSS pad outp outn vcm vref iref en_3v3 en_3v3_b.
# The templates instantiate the DUT by name (no symbol needed); CACE takes its netlist from the schematic
# schematic/xschem/gf180mcu_IOPadSingle2Diff.sch, or scripts/acceptance/run_deck.py substitutes a model of
# models/ (ideal: must pass; wrong: gain 1.96, must fail).
#
# Supplies: vdd = the ring DVDD (3.0 / 3.3 V group with the IHP limits; 5.0 / 5.5 V group with voltage ranges and
# supply currents scaled by 5.0/3.3 = {S:.3f}, marked PROPOSED); vddio = the pad's VDD (3.3 V, always on).
# Corners (common rules): corner_mos typical ff ss sf fs; corner_r (ppolyf resistors) typical ff ss; temp -40 27
# 125 C. Corners are joint: the reference current (iref_sel = 1) and the pad see the same corner.
# iref_sel: 0 = constant ideal 5 uA; 1 = the slot reference; until g2-slot delivers it, the placeholder current
# vu / R(unit resistor, same corner) of scripts/acceptance/iref_source.spice.
# Conditions are named v_ref, v_cm, i_ref (not vref, vcm, iref): a CACE condition named like a pin takes a value
# of its own (HANDOVER_gf180_migration.md section 8).
# Phase margin: PM_eq / PMcm_eq are the margins of the single loop L that reproduces the closed-loop response,
# H = A L/(1 + L) with A = 2 (differential) or 1 (common mode); exact for a one-loop amplifier with an ideal
# feedback network, a black-box estimate otherwise. The design session states its loop-gain margins as well.
"""


def deck():
    d = {
        "name": "gf180mcu_IOPadSingle2Diff",
        "description": "Input pad: single-ended in, differential out (gain 2, output common mode vcm), acceptance deck",
        "PDK": "gf180mcuD",
        "cace_format": 5.2,
        "authorship": {"designer": "Christoph Maier", "creation_date": "December 1, 2026", "license": "Apache-2.0"},
        "paths": {"root": "../..", "schematic": "schematic/xschem", "netlist": "verification/acceptance/netlist",
                  "templates": "verification/acceptance/templates",
                  "documentation": "verification/acceptance/_docs", "runs": "verification/acceptance/runs"},
        "pins": {
            "DVDD": {"description": "Pad ring supply (3.0 ... 5.5 V)", "type": "power", "direction": "inout"},
            "DVSS": {"description": "Pad ring ground", "type": "ground", "direction": "inout"},
            "VDD": {"description": "Pad 3.3 V supply (always on)", "type": "power", "direction": "inout"},
            "VSS": {"description": "Pad 3.3 V ground (same net as DVSS in this harness)", "type": "ground",
                    "direction": "inout"},
            "pad": {"description": "Pad (input)", "type": "signal", "direction": "inout"},
            "outp": {"description": "Differential output, positive: outp - outn = 2 (pad - vref)", "type": "signal",
                     "direction": "output"},
            "outn": {"description": "Differential output, negative", "type": "signal", "direction": "output"},
            "vcm": {"description": "Output common mode, gate only, from the slot", "type": "signal",
                    "direction": "input"},
            "vref": {"description": "Pad reference, gate only, from the slot", "type": "signal",
                     "direction": "input"},
            "iref": {"description": "Reference current, 5 uA sourced into the pad", "type": "signal",
                     "direction": "input"},
            "en_3v3": {"description": "Enable, 3.3 V logic, active high", "type": "digital", "direction": "input"},
            "en_3v3_b": {"description": "Complement of en_3v3 (may be unused by the pad)", "type": "digital",
                         "direction": "input"},
        },
        "default_conditions": {
            "vdd": cond("Ring supply DVDD", "DVDD", 3.3, "V"),
            "vddio": cond("Pad 3.3 V supply VDD", "VDD", 3.3, "V"),
            "v_ref": cond("Pad reference", "Vref", 1.2, "V"),
            "v_cm": cond("Output common mode", "Vcm", 1.2, "V"),
            "corner_mos": cond("MOS corner", "Corner MOS", "typical"),
            "corner_r": cond("Resistor corner", "Corner R", "typical"),
            "corner_cap": cond("MOS capacitor corner", "Corner C", "typical"),
            "corner_dio": cond("Diode corner", "Corner D", "typical"),
            "temp": cond("Temperature", "Temperature", 27, "°C"),
            "iref_sel": cond("Reference current: 0 ideal, 1 slot reference (placeholder)", "Iref select", 0),
            "i_ref": cond("Ideal reference current", "Iref", 5e-06, "A"),
            "iref_on": cond("Slot iref leg on", "Iref on", 1),
            "rsrc": cond("Source resistance into the pad", "Rsrc", 50, "Ω"),
            "cload": cond("Load per output to ground", "Cload", 0.5, "pF"),
            "mismatch": cond("Local mismatch on (sw_stat_mismatch)", "Mismatch", 0),
            "u0": cond("DC input u = pad - vref", "u0", 0, "V"),
            "vstep": cond("Input step (tran)", "Vstep", 0, "V"),
            "umax": cond("Half width of the DC sweep (INL window)", "umax", U_RANGE, "V"),
            "ven": cond("en_3v3 level", "en", 3.3, "V"),
            "ven0": cond("en_3v3 before 1 us", "en0", 3.3, "V"),
            "venb": cond("en_3v3_b level", "enb", 0, "V"),
            "venb0": cond("en_3v3_b before 1 us", "enb0", 0, "V"),
        },
        "parameters": {},
    }
    P = d["parameters"]
    dc_vars = ["Gain", "Vos_in", "INL", "Vcm_err", "Iio", "Icore"]

    def dc_specs(iio_max, tag):
        return {
            "Gain": spec("Gain", None, 1.99, 2, 2.01, "d(outp - outn)/d(pad - vref) from u = +-0.1 V (ideal 2)"),
            "Vos_in": spec("Input offset (systematic)", "mV", -1, 0, 1, "vd(u = 0) / Gain"),
            "INL": spec("Integral nonlinearity over u = +-0.35 V", "mV", ANY, ANY, 2,
                        "Max deviation from the small-signal line over u = +-umax, input-referred (known limit, owner 2026-12-03, docs/migration/coordinator/LIMIT_CHANGES.md)"),
            "Vcm_err": spec("Output common-mode error", "mV", -30, ANY, 30, "(outp + outn)/2 - vcm at u = 0"),
            "Iio": spec("Ring current" + tag, "uA", ANY, ANY, iio_max, "From DVDD at u = 0"),
            "Icore": spec("Pad 3.3 V supply current", "uA", ANY, ANY, ANY, "From VDD at u = 0 (report)"),
        }

    P["dc_3v3_params"] = param("tb_dc.sch", dc_vars, dc_specs(135, ""),
                               {"vdd": V33, "v_cm": typ(VCM_OP), "corner_mos": MOS, "corner_r": RES, "temp": TEMP},
                               plot={"INL_vs_temp": xy("temp", "INL"), "Iio_vs_corner_mos": xy("corner_mos", "Iio")})
    P["dc_5v0_params"] = param("tb_dc.sch", dc_vars, dc_specs(round(135 * S), " (PROPOSED 135 uA x 5.0/3.3)"),
                               {"vdd": V50, "v_cm": typ(VCM_OP), "corner_mos": MOS, "corner_r": RES,
                                "temp": TEMP})
    P["dc_iref_params"] = param(
        "tb_dc.sch", dc_vars,
        {"Gain": spec("Gain vs iref", None, 1.99, 2, 2.01), "Vos_in": spec("Input offset vs iref", "mV", -1, 0, 1),
         "INL": spec("INL vs iref", "mV"), "Vcm_err": spec("Output CM error vs iref", "mV", -30, ANY, 30),
         "Iio": spec("Ring current vs iref", "uA"), "Icore": spec("VDD current vs iref", "uA")},
        {"i_ref": enum(3e-06, 4e-06, 5e-06, 6e-06, 7e-06), "vdd": enum(3.3, 5.0), "v_cm": typ(VCM_OP),
         "corner_mos": MOS3},
        plot={"Iio_vs_i_ref": xy("i_ref", "Iio")})
    P["range_params"] = param(
        "tb_dc.sch", ["Gain", None, "INL", "Vcm_err", None, None],
        {"Gain": spec("Gain vs vref and vcm", None, ANY, 2, ANY),
         "INL": spec("INL vs vref and vcm (report)", "mV"),
         "Vcm_err": spec("Output CM error vs vref and vcm (report)", "mV")},
        {"vdd": enum(3.0, 5.0), "v_ref": enum(0.5, 0.8, 1.2, 1.65), "v_cm": enum(1.0, 1.2, 1.4, 1.65),
         "corner_mos": MOS3, "temp": enum(-40, 125)},
        plot={"INL_vs_v_cm": xy("v_cm", "INL"), "Gain_vs_v_ref": xy("v_ref", "Gain")})
    P["window_3v3_params"] = param(
        "tb_range.sch", ["Vin_min", "Vin_max"],
        {"Vin_min": spec("Input range, low end (vref - 0.35 V)", "V", ANY, ANY, round(0.5 - U_RANGE, 3),
                         "Low end of the range around pad = vref linear to 1 mV input-referred (0 = sweep start); "
                         "known limit, owner 2026-12-03, docs/migration/coordinator/LIMIT_CHANGES.md"),
         "Vin_max": spec("Input range, high end (vref + 0.35 V)", "V", round(0.5 + U_RANGE, 3), ANY, ANY,
                         "High end of that range; known limit, owner 2026-12-03, docs/migration/coordinator/LIMIT_CHANGES.md")},
        {"v_ref": typ(0.5), "v_cm": typ(VCM_OP), "vdd": V33, "corner_mos": MOS3, "temp": TEMP},
        plot={"Vin_min_vs_temp": xy("temp", "Vin_min")})
    P["window_5v0_params"] = param(
        "tb_range.sch", ["Vin_min", "Vin_max"],
        {"Vin_min": spec("Input range, low end (vref - 0.35 V)", "V", ANY, ANY, round(0.5 * S - U_RANGE, 3),
                         "known limit, owner 2026-12-03, docs/migration/coordinator/LIMIT_CHANGES.md"),
         "Vin_max": spec("Input range, high end (vref + 0.35 V)", "V", round(0.5 * S + U_RANGE, 3), ANY, ANY,
                         "known limit, owner 2026-12-03, docs/migration/coordinator/LIMIT_CHANGES.md")},
        {"v_ref": typ(round(0.5 * S, 3)), "v_cm": typ(VCM_OP), "vdd": V50, "corner_mos": MOS3, "temp": TEMP})
    ac_vars = ["Acl_dB", "f3dB", "PM_eq", "PMcm_eq", "PSRRp_1k", "PSRRp_100k", "PSRRn_1k", "PSRRn_100k", "CMRR_1k",
               "CMvdd_1k"]
    P["ac_params"] = param(
        "tb_ac.sch", ac_vars,
        {"Acl_dB": spec("Closed-loop gain at 1 kHz", "dB", ANY, 6.02, ANY, "20 log |(outp - outn)/u|"),
         "f3dB": spec("Closed-loop -3 dB bandwidth", "MHz", 1, ANY, ANY, "with cload per output"),
         "PM_eq": spec("Phase margin, differential (equivalent)", "°", 60, ANY, ANY),
         "PMcm_eq": spec("Phase margin, common mode (equivalent)", "°", 55, ANY, ANY),
         "PSRRp_1k": spec("PSRR DVDD at 1 kHz, input-referred", "dB", 60, ANY, ANY),
         "PSRRp_100k": spec("PSRR DVDD at 100 kHz, input-referred", "dB"),
         "PSRRn_1k": spec("PSRR DVSS at 1 kHz, input-referred", "dB", 60, ANY, ANY),
         "PSRRn_100k": spec("PSRR DVSS at 100 kHz, input-referred", "dB"),
         "CMRR_1k": spec("CMRR at 1 kHz (pad and vref together)", "dB", 70, ANY, ANY),
         "CMvdd_1k": spec("Output CM response to DVDD at 1 kHz", "dB", ANY, ANY, -30)},
        {"vdd": enum(3.0, 3.3, 5.0, 5.5), "corner_mos": MOS, "corner_r": RES, "temp": TEMP},
        plot={"f3dB_vs_temp": xy("temp", "f3dB"), "PM_eq_vs_corner_mos": xy("corner_mos", "PM_eq")})
    P["ac_mm_params"] = param(
        "tb_ac.sch", ac_vars,
        {"PSRRp_1k": spec("PSRR DVDD at 1 kHz, mismatch", "dB", 60, ANY, ANY),
         "PSRRn_1k": spec("PSRR DVSS at 1 kHz, mismatch", "dB", 60, ANY, ANY),
         "CMRR_1k": spec("CMRR at 1 kHz, mismatch", "dB", 70, ANY, ANY)},
        {"iterations": iterations(10), "mismatch": typ(1), "vdd": typ(3.3)}, collate="iterations")
    P["tran_params"] = param(
        "tb_tran.sch", ["t_rise", "t_settle", "Overshoot", "Vcm_dev"],
        {"t_rise": spec("Rise time 10-90 %", "ns"),
         "t_settle": spec("Settling time to 1 %", "ns", ANY, ANY, 1000),
         "Overshoot": spec("Overshoot", "%", ANY, ANY, 5),
         "Vcm_dev": spec("Largest output CM deviation during the step", "mV", ANY, ANY, 50)},
        {"vstep": typ(0.5), "cload": enum(0.001, 0.5), "vdd": enum(3.0, 5.5), "corner_mos": MOS3, "temp": TEMP},
        plot={"t_settle_vs_cload": xy("cload", "t_settle")})
    P["noise_params"] = param(
        "tb_noise.sch", ["En_1k", "En_100k", "Vn_out"],
        {"En_1k": spec("Input noise density at 1 kHz", "nV/rtHz", ANY, ANY, 1000),
         "En_100k": spec("Input noise density at 100 kHz", "nV/rtHz", ANY, ANY, 250),
         "Vn_out": spec("Differential output noise, 10 Hz - 10 MHz", "uV", ANY, ANY, 1000)},
        {"corner_mos": MOS, "temp": TEMP})
    pd_specs = lambda iio, tag: {  # noqa: E731
        "Iio_pd": spec("Ring current, off" + tag, "nA", ANY, ANY, iio),
        "Icore_pd": spec("VDD current, off", "nA", ANY, ANY, 100),
        "Ipad_pd": spec("Pad leakage, off", "nA", -100, ANY, 100, "Into the pad from the source holding it"),
        "Vod_pd": spec("Differential output, off", "mV", -1, ANY, 1),
        "Voc_pd": spec("Output common mode - vcm, off", "mV", -1, ANY, 1)}
    pd_cond = {"pdstate": {"description": "0 en low, 1 slot 3.3 V off, 2 slot 5 V off, 3 both off",
                           "display": "PD state", "enumerate": [0, 1, 2, 3]},
               "vpad_rel": {"description": "Pad held at vpad_rel x vdd", "display": "Vpad / vdd",
                            "enumerate": [0, 0.5, 1]},
               "corner_mos": enum("typical", "ff"), "temp": enum(27, 125)}
    P["pd_3v3_params"] = param("tb_pd.sch", ["Iio_pd", "Icore_pd", "Ipad_pd", "Vod_pd", "Voc_pd"],
                               pd_specs(1000, ""), dict(pd_cond, vdd=V33))
    P["pd_5v0_params"] = param("tb_pd.sch", ["Iio_pd", "Icore_pd", "Ipad_pd", "Vod_pd", "Voc_pd"],
                               pd_specs(round(1000 * S), " (PROPOSED 1 uA x 5.0/3.3)"), dict(pd_cond, vdd=V50))
    P["enable_params"] = param(
        "tb_enable.sch", ["t_on", "Vc_max", "Vc_min", "Vd_end", "Iio_on"],
        {"t_on": spec("Enable time", "us", ANY, ANY, 3, "en_3v3 edge to vd within 1 mV of its end value"),
         "Vc_max": spec("Output CM glitch, high", "V"), "Vc_min": spec("Output CM glitch, low", "V"),
         "Vd_end": spec("Differential output at the end (ideal 0.5 V)", "V", ANY, 0.5, ANY),
         "Iio_on": spec("Ring current, enabled", "uA")},
        {"u0": typ(0.25), "ven0": typ(0), "ven": typ(3.3), "venb0": typ(3.3), "venb": typ(0),
         "vdd": enum(3.0, 5.5), "corner_mos": MOS3, "temp": TEMP},
        plot={"t_on_vs_temp": xy("temp", "t_on")})
    P["mm_params"] = param(
        "tb_dc.sch", dc_vars,
        {"Vos_in": spec("Input offset, mismatch", "mV", -20, ANY, 20),
         "Gain": spec("Gain, mismatch", None, 1.93, ANY, 2.07),
         "Vcm_err": spec("Output CM error, mismatch", "mV", -60, ANY, 60)},
        {"iterations": iterations(30), "mismatch": typ(1), "vdd": typ(3.3)}, collate="iterations")
    P["fault_params"] = param(
        "tb_fault.sch", ["Ipad_f", "Iring_f", "Vdvdd_f", "Vout_max", "Vout_min"],
        {"Ipad_f": spec("Pad current under fault (report: first criterion 3)", "mA"),
         "Iring_f": spec("Ring current under fault", "mA", desc="From the DVDD source; negative = pad feeds the ring"),
         "Vdvdd_f": spec("DVDD under fault", "V", desc="Fault 3: how far the pad back-powers a floating ring"),
         "Vout_max": spec("Higher output under fault", "V"), "Vout_min": spec("Lower output under fault", "V")},
        {"fault": {"description": "0 pad -0.5 V, 1 pad vdd + 0.5 V, 2 ring off, 3 ring floating",
                   "display": "Fault", "enumerate": [0, 1, 2, 3]},
         "vdd": enum(3.3, 5.5), "corner_mos": MOS3, "temp": enum(27, 125)})
    trk_vars = ["Gain", "f3dB", "Swing", "PM_eq", "Iq", "Iref"]
    trk = lambda what: {  # noqa: E731
        "Gain": spec("Gain, " + what, None), "f3dB": spec("Bandwidth, " + what, "MHz"),
        "Swing": spec("Usable input swing (linear to 1 mV), " + what, "V"),
        "PM_eq": spec("Phase margin (equivalent), " + what, "°"),
        "Iq": spec("Ring current, " + what, "uA"),
        "Iref": spec("Reference current itself, " + what + " (reported, never limited)", "uA")}
    for sup, vv in (("3v3", V33), ("5v0", V50)):
        for sel, what in ((0, "ideal 5 uA"), (1, "slot reference")):
            P[f"track_{'ideal' if sel == 0 else 'ref'}_{sup}_params"] = param(
                "tb_track.sch", trk_vars, trk(what + ", " + ("3.0 / 3.3 V" if sup == "3v3" else "5.0 / 5.5 V")),
                {"iref_sel": typ(sel), "vdd": vv, "corner_mos": MOS, "corner_r": RES, "temp": TEMP})
    return d


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    write(os.path.join(here, "gf180mcu_IOPadSingle2Diff.yaml"), HEADER, deck())
