#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Writes gf180mcu_IOPadDiff2Single.yaml, the acceptance deck of the output pad (g1-test-decks).
Limits: docs/SPEC.md, table "Output pad"; every number below names its IHP origin there."""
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
S = 5.0 / 3.3  # supply scaling of voltage ranges and supply currents at 5.0 V (proposed)

HEADER = f"""# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
#--------------------------------------------------------------
# CACE acceptance deck: gf180mcu_IOPadDiff2Single (output pad, differential in, single-ended out, gain 1/2)
# Written by gen_deck.py next to this file (g1-test-decks); edit the generator, not this file.
#--------------------------------------------------------------
# Ported from the IHP deck sg13cmos5l_IOPadDiff2Single.yaml (tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single,
# branch claude/c4-replica-bias). Limits and their origin: docs/SPEC.md, table "Output pad".
# DUT pins (docs/launch/G2_output_pad_TASK.md): DVDD DVSS VDD VSS pad vinp vinn vref iref en_3v3 en_3v3_b.
# The templates instantiate the DUT by name; CACE takes its netlist from schematic/xschem/gf180mcu_IOPadDiff2Single.sch,
# or scripts/acceptance/run_deck.py substitutes a model of models/ (ideal: must pass; wrong: gain 0.4875, must fail).
#
# OUTPUT-STAGE PROBES: IqP, IqN, Imin need the drain currents of the output devices. The conditions probe_ip and
# probe_in hold the ngspice vectors; their defaults name the ideal model's sources. The design session sets them to
# its own devices (for example @m.xdut.xout.m0[id]; the PDK's fets are subcircuits, so the name has the form
# @m.xdut.<path>.<instance>.m0[id]) in default_conditions below or in gen_deck.py.
# Here: one finger each (@m.xdut.xpad.xmp0.m0[id], @m.xdut.xpad.xmn0.m0[id]) times probe_kp = 10, probe_kn = 6 (the
# templates multiply; default 1). The ideal / wrong models need probe_ip / probe_in back on their sources and k = 1.
#
# Supplies: vdd = the ring DVDD (3.0 / 3.3 V group with the IHP limits; 5.0 / 5.5 V group with voltage ranges and
# supply currents scaled by 5.0/3.3 = {S:.3f}, marked PROPOSED); vddio = the pad's VDD (3.3 V, always on).
# Default load 1 kOhm to vterm = vref = 1.12 V (g2-output-pad, 2026-12-01: the slot's vcm 1.12 V; was 1.65 V of IHP), parallel 100 pF; at 5.0 V the drive test uses vref = vterm =
# 2.5 V and vd = +-4.55 V (scaled, PROPOSED). The slot's vref for this pad is its vcm (1.2 ... 1.6 V, g2-slot
# INTERFACE.md); range_params reports the pad over vref.
# Corners (common rules): corner_mos typical ff ss sf fs; corner_r typical ff ss; temp -40 27 125 C, joint with the
# reference current (iref_sel = 1: the slot reference or the unit-resistor placeholder of
# scripts/acceptance/iref_source.spice). Conditions v_ref, i_ref: not vref, iref (CACE pin-name trap).
# Phase margin: PM_eq is the margin of the single loop L that reproduces H = 0.5 L/(1 + L); IHP judged stability by
# peaking and overshoot, which stay as well.
"""


def deck():
    d = {
        "name": "gf180mcu_IOPadDiff2Single",
        "description": "Output pad: differential in, single-ended out (gain 1/2), class-AB stage, acceptance deck",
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
            "VSS": {"description": "Pad 3.3 V ground (same net as DVSS)", "type": "ground", "direction": "inout"},
            "pad": {"description": "Pad (output): pad - vref = (vinp - vinn)/2", "type": "signal",
                    "direction": "inout"},
            "vinp": {"description": "Differential input, positive", "type": "signal", "direction": "input"},
            "vinn": {"description": "Differential input, negative", "type": "signal", "direction": "input"},
            "vref": {"description": "Output reference, gate only (the slot's vcm)", "type": "signal",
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
            "v_ref": cond("Output reference", "Vref", 1.12, "V"),
            "vicm": cond("Input common mode", "Vicm", 1.12, "V"),
            "vterm": cond("Load termination voltage", "Vterm", 1.12, "V"),
            "rload": cond("Load resistance", "Rload", 1000, "Ω"),
            "cload": cond("Load capacitance", "Cload", 1e-10, "F"),
            "corner_mos": cond("MOS corner", "Corner MOS", "typical"),
            "corner_r": cond("Resistor corner", "Corner R", "typical"),
            "corner_cap": cond("MOS capacitor corner", "Corner C", "typical"),
            "corner_dio": cond("Diode corner", "Corner D", "typical"),
            "temp": cond("Temperature", "Temperature", 27, "°C"),
            "iref_sel": cond("Reference current: 0 ideal, 1 slot reference (placeholder)", "Iref select", 0),
            "i_ref": cond("Ideal reference current", "Iref", 5e-06, "A"),
            "iref_on": cond("Slot iref leg on", "Iref on", 1),
            "mismatch": cond("Local mismatch on (sw_stat_mismatch)", "Mismatch", 0),
            "vd0": cond("DC differential input", "vd0", 0, "V"),
            "vdstep": cond("Differential input step (tran)", "vdstep", 0, "V"),
            "vdamp": cond("Differential sine amplitude (thd)", "vdamp", 0, "V"),
            "vdmax": cond("Half width of the DC sweep", "vdmax", 1, "V"),
            "vdbig": cond("Overdrive for the drive test", "vdbig", 3, "V"),
            "ven": cond("en_3v3 level", "en", 3.3, "V"),
            "ven0": cond("en_3v3 before 1 us", "en0", 3.3, "V"),
            "venb": cond("en_3v3_b level", "enb", 0, "V"),
            "venb0": cond("en_3v3_b before 1 us", "enb0", 0, "V"),
            "probe_ip": cond("ngspice vector: drain current of the PMOS output device", "probe P", "@m.xdut.xpad.xmp0.m0[id]"),
            "probe_in": cond("ngspice vector: drain current of the NMOS output device", "probe N", "@m.xdut.xpad.xmn0.m0[id]"),
            # one finger per probe (a probe must be ONE saved vector); the multipliers give the totals: the pad has
            # 10 equal PMOS output fingers (on gate a) and 6 equal NMOS output fingers (on gate b), DEVICES.md
            "probe_kp": cond("multiplier of probe_ip (number of equal PMOS output fingers)", "k P", 10),
            "probe_kn": cond("multiplier of probe_in (number of equal NMOS output fingers)", "k N", 6),
        },
        "parameters": {},
    }
    P = d["parameters"]
    dc_vars = ["Gain", "Vos_out", "INL", "Iio", "Icore", "IqP", "IqN", "Imin"]

    def dc_specs(inl, iio, tag):
        return {
            "Gain": spec("Gain", None, 0.49, 0.5, 0.51, "d(pad)/d(vinp - vinn) from vd = +-0.2 V"),
            "Vos_out": spec("Output offset (systematic)", "mV", -5, ANY, 5, "pad - vref at vinp = vinn"),
            "INL": spec("Integral nonlinearity" + tag, "mV", ANY, ANY, inl,
                        "Max deviation from the small-signal line over vd = +-vdmax"),
            "Iio": spec("Ring current" + tag, "uA", ANY, ANY, iio, "From DVDD at vd = 0"),
            "Icore": spec("Pad 3.3 V supply current", "nA", ANY, ANY, 100, "From VDD at vd = 0"),
            "IqP": spec("Quiescent current, PMOS output device", "uA", 150, ANY, 300),
            "IqN": spec("Quiescent current, NMOS output device", "uA", 150, ANY, 300),
            "Imin": spec("Class-AB floor", "uA", 30, ANY, ANY,
                         "The smaller output-device current at vd = +-vdmax"),
        }

    P["dc_3v3_params"] = param("tb_dc.sch", dc_vars, dc_specs(10, 400, ""),
                               {"vdd": typ(3.3), "corner_mos": MOS, "corner_r": RES, "temp": TEMP})
    s = dc_specs(ANY, 400, " (report at 3.0 V, as IHP)")
    P["dc_3v0_params"] = param("tb_dc.sch", dc_vars, s,
                               {"vdd": typ(3.0), "corner_mos": MOS, "corner_r": RES, "temp": TEMP})
    P["dc_5v0_params"] = param("tb_dc.sch", dc_vars,
                               dc_specs(10, round(400 * S), " (PROPOSED: 400 uA x 5.0/3.3; INL over the IHP +-1 V)"),
                               {"vdd": V50, "corner_mos": MOS, "corner_r": RES, "temp": TEMP})
    P["dc_iref_params"] = param(
        "tb_dc.sch", dc_vars,
        {"Gain": spec("Gain vs iref", None, 0.49, 0.5, 0.51), "IqP": spec("IqP vs iref", "uA", 120, ANY, 350),
         "IqN": spec("IqN vs iref", "uA", 120, ANY, 350), "Iio": spec("Ring current vs iref", "uA")},
        {"i_ref": enum(3.75e-06, 5e-06, 6.25e-06), "vdd": enum(3.3, 5.0), "corner_mos": MOS3})
    P["range_params"] = param(
        "tb_dc.sch", dc_vars,
        {"Gain": spec("Gain vs vref (report)", None, ANY, 0.5, ANY), "Vos_out": spec("Offset vs vref", "mV"),
         "INL": spec("INL vs vref (report)", "mV"), "IqP": spec("IqP vs vref", "uA")},
        {"v_ref": enum(1.2, 1.4, 1.65), "vicm": enum(1.2, 1.4, 1.65), "vdd": enum(3.0, 3.3, 5.0),
         "corner_mos": MOS3, "temp": enum(-40, 125)})
    ac_vars = ["Acl_dB", "f3dB", "Peak_dB", "PM_eq", "PSRR_1k", "PSRR_100k", "CMRR_1k", "Zout_1k", "Zout_1M"]
    P["ac_params"] = param(
        "tb_ac.sch", ac_vars,
        {"Acl_dB": spec("Closed-loop gain at 1 kHz", "dB", -6.2, -6.02, -5.85),
         "f3dB": spec("Closed-loop -3 dB bandwidth", "MHz", 1, ANY, ANY),
         "Peak_dB": spec("Closed-loop peaking above the 1 kHz value", "dB", ANY, ANY, 1),
         "PM_eq": spec("Phase margin (equivalent), 1 kOhm and 100 pF", "°", 60, ANY, ANY),
         "PSRR_1k": spec("PSRR DVDD at 1 kHz (-20 log |pad / DVDD|)", "dB", 60, ANY, ANY),
         "PSRR_100k": spec("PSRR DVDD at 100 kHz", "dB", 25, ANY, ANY),
         "CMRR_1k": spec("CMRR at 1 kHz (Acl - Acm)", "dB", 70, ANY, ANY),
         "Zout_1k": spec("Output impedance at 1 kHz, closed loop, load included", "Ω", ANY, ANY, 10),
         "Zout_1M": spec("Output impedance at 1 MHz", "Ω", ANY, ANY, 300)},
        {"vdd": enum(3.0, 3.3, 5.0, 5.5), "corner_mos": MOS, "corner_r": RES, "temp": TEMP})
    P["ac_load_params"] = param(
        "tb_ac.sch", ac_vars,
        {"f3dB": spec("Bandwidth, 10 ... 300 pF", "MHz", 1, ANY, ANY),
         "Peak_dB": spec("Peaking, 10 ... 300 pF", "dB", ANY, ANY, 4),
         "PM_eq": spec("Phase margin (equivalent), 10 ... 300 pF (stated)", "°")},
        {"cload": enum(1e-11, 1e-10, 3e-10), "rload": enum(1000, 1e9), "vdd": enum(3.0, 5.5), "corner_mos": MOS3,
         "temp": enum(-40, 125)})
    P["ac_1nF_params"] = param(
        "tb_ac.sch", ac_vars,
        {"f3dB": spec("Bandwidth, 1 nF (report)", "MHz"), "Peak_dB": spec("Peaking, 1 nF (report)", "dB"),
         "PM_eq": spec("Phase margin (equivalent), 1 nF (stated)", "°")},
        {"cload": typ(1e-09), "rload": enum(1000, 1e9), "vdd": enum(3.0, 5.5), "corner_mos": MOS3})
    P["tran_params"] = param(
        "tb_tran.sch", ["SR_rise", "SR_fall", "Overshoot", "ts_rise", "ts_fall"],
        {"SR_rise": spec("Slew rate rising, 10-90 %", "V/us", 1, ANY, ANY),
         "SR_fall": spec("Slew rate falling, 90-10 %", "V/us", 1, ANY, ANY),
         "Overshoot": spec("Overshoot", "%", ANY, ANY, 15),
         "ts_rise": spec("Settling to 1 %, rising", "us", ANY, ANY, 1),
         "ts_fall": spec("Settling to 1 %, falling", "us", ANY, ANY, 1)},
        {"vd0": typ(0), "vdstep": typ(1.0), "cload": enum(1e-11, 1e-10, 3e-10), "vdd": enum(3.0, 5.5),
         "corner_mos": MOS3, "temp": TEMP})
    P["thd_params"] = param(
        "tb_thd.sch", ["THD", "Vout_amp"],
        {"THD": spec("THD, harmonics 2..7, 10 kHz, 1 kOhm and 100 pF", "dB", ANY, ANY, -35),
         "Vout_amp": spec("Fundamental at the pad", "V")},
        {"vdamp": enum(0.5, 1, 1.5), "vdd": enum(3.3, 5.0)})
    P["noise_params"] = param(
        "tb_noise.sch", ["En_1k", "En_100k", "Vn_int"],
        {"En_1k": spec("Output noise density at 1 kHz", "nV/rtHz", ANY, ANY, 1000),
         "En_100k": spec("Output noise density at 100 kHz", "nV/rtHz", ANY, ANY, 200),
         "Vn_int": spec("Output noise, 10 Hz - 10 MHz", "uV", ANY, ANY, 300)},
        {"corner_mos": MOS, "temp": TEMP})
    dr = lambda vmax, vmin, tag: {  # noqa: E731
        "Vout_max": spec("Output high, vd = +vdbig, 1 kOhm to vterm" + tag, "V", vmax, ANY, ANY),
        "Vout_min": spec("Output low, vd = -vdbig, 1 kOhm to vterm" + tag, "V", ANY, ANY, vmin),
        "Isc_src": spec("Short-circuit current, sourcing", "mA", 20, ANY, ANY),
        "Isc_snk": spec("Short-circuit current, sinking", "mA", 20, ANY, ANY)}
    P["drive_3v3_params"] = param("tb_drive.sch", ["Vout_max", "Vout_min", "Isc_src", "Isc_snk"],
                                  dr(3.0, 0.9, ""),
                                  {"vdd": typ(3.3), "corner_mos": MOS, "temp": enum(-40, 125)})
    P["drive_5v0_params"] = param("tb_drive.sch", ["Vout_max", "Vout_min", "Isc_src", "Isc_snk"],
                                  dr(round(3.0 * S, 3), round(0.9 * S, 3), " (PROPOSED, x 5.0/3.3)"),
                                  {"vdd": typ(5.0), "v_ref": typ(2.5), "vicm": typ(2.5), "vterm": typ(2.5),
                                   "vdbig": typ(round(3 * S, 2)), "corner_mos": MOS, "temp": enum(-40, 125)})
    pd_specs = lambda iio, tag: {  # noqa: E731
        "Iio_pd": spec("Ring current, off" + tag, "nA", ANY, ANY, iio),
        "Icore_pd": spec("VDD current, off", "nA", ANY, ANY, 100),
        "Ipad_pd": spec("Pad leakage, off", "nA", -100, ANY, 100, "Into the pad from the source holding it")}
    pd_cond = {"pdstate": {"description": "0 en low, 1 slot 3.3 V off, 2 slot 5 V off, 3 both off",
                           "display": "PD state", "enumerate": [0, 1, 2, 3]},
               "vpad_rel": {"description": "Pad held at vpad_rel x vdd", "display": "Vpad / vdd",
                            "enumerate": [0, 0.5, 1]},
               "corner_mos": enum("typical", "ff"), "temp": enum(27, 125)}
    P["pd_3v3_params"] = param("tb_pd.sch", ["Iio_pd", "Icore_pd", "Ipad_pd"], pd_specs(1000, ""),
                               dict(pd_cond, vdd=V33))
    P["pd_5v0_params"] = param("tb_pd.sch", ["Iio_pd", "Icore_pd", "Ipad_pd"],
                               pd_specs(round(1000 * S), " (PROPOSED 1 uA x 5.0/3.3)"), dict(pd_cond, vdd=V50))
    en_specs = lambda iio, tag: {  # noqa: E731
        "t_on": spec("Enable time", "us", ANY, ANY, 5, "en_3v3 edge to pad within 1 mV of its final value"),
        "Glitch_max": spec("Max of pad - vref after enable", "mV", ANY, ANY, 400),
        "Glitch_min": spec("Min of pad - vref after enable", "mV", -400, ANY, ANY),
        "Iio_end": spec("Ring current at the end" + tag, "uA", 200, ANY, iio)}
    en_cond = {"ven0": typ(0), "ven": typ(3.3), "venb0": typ(3.3), "venb": typ(0), "corner_mos": MOS3,
               "temp": TEMP}
    P["enable_3v3_params"] = param("tb_enable.sch", ["t_on", "Glitch_max", "Glitch_min", "Iio_end"],
                                   en_specs(400, ""), dict(en_cond, vdd=V33))
    P["enable_5v0_params"] = param("tb_enable.sch", ["t_on", "Glitch_max", "Glitch_min", "Iio_end"],
                                   en_specs(round(400 * S), " (PROPOSED max 400 uA x 5.0/3.3)"),
                                   dict(en_cond, vdd=V50))
    P["mm_params"] = param(
        "tb_dc.sch", dc_vars,
        {"Vos_out": spec("Output offset, mismatch", "mV", -20, ANY, 20),
         "Gain": spec("Gain, mismatch", None, 0.49, ANY, 0.51),
         "IqP": spec("IqP, mismatch", "uA", 100, ANY, 400)},
        {"iterations": iterations(30), "mismatch": typ(1), "vdd": typ(3.3)}, collate="iterations")
    P["fault_params"] = param(
        "tb_fault.sch", ["Ipad_f", "Iring_f", "Vdvdd_f", "Ivdd_f"],
        {"Ipad_f": spec("Pad current under fault (report: first criterion 3)", "mA"),
         "Iring_f": spec("Ring current under fault", "mA", desc="From the DVDD source; negative = pad feeds the ring"),
         "Vdvdd_f": spec("DVDD under fault", "V", desc="Fault 3: how far the pad back-powers a floating ring"),
         "Ivdd_f": spec("VDD current under fault", "mA")},
        {"fault": {"description": "0 pad -0.5 V, 1 pad vdd + 0.5 V, 2 ring off, 3 ring floating",
                   "display": "Fault", "enumerate": [0, 1, 2, 3]},
         "vdd": enum(3.3, 5.5), "corner_mos": MOS3, "temp": enum(27, 125)})
    trk_vars = ["Gain", "f3dB", "Swing", "PM_eq", "Iio", "IqP", "Iref"]
    trk = lambda what: {  # noqa: E731
        "Gain": spec("Gain, " + what, None), "f3dB": spec("Bandwidth, " + what, "MHz"),
        "Swing": spec("Usable output swing (within 10 mV of the line), " + what, "V"),
        "PM_eq": spec("Phase margin (equivalent), " + what, "°"),
        "Iio": spec("Ring current, " + what, "uA"), "IqP": spec("Output-stage quiescent current, " + what, "uA"),
        "Iref": spec("Reference current itself, " + what + " (reported, never limited)", "uA")}
    for sup, vv in (("3v3", V33), ("5v0", V50)):
        for sel, what in ((0, "ideal 5 uA"), (1, "slot reference")):
            P[f"track_{'ideal' if sel == 0 else 'ref'}_{sup}_params"] = param(
                "tb_track.sch", trk_vars, trk(what + ", " + ("3.0 / 3.3 V" if sup == "3v3" else "5.0 / 5.5 V")),
                {"iref_sel": typ(sel), "vdd": vv, "corner_mos": MOS, "corner_r": RES, "temp": TEMP})
    return d


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    write(os.path.join(here, "gf180mcu_IOPadDiff2Single.yaml"), HEADER, deck())
