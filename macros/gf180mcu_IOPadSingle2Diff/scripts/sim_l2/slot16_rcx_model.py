#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Deck model of the input pad with the WHOLE delivered slot extracted (session l2-input-pad, task V follow-up,
coordinator 16:53): the delivered pad part, R + C (verification/delivered/rcx_pad, as in models/..._rcx.spice), and
l2-slot's extracted delivered slot_16 (macros/slot_16/netlist/rcx/slot_16.spice, claude/l2-slot 1cb9d2af, R + C,
md5 05e0f3ab of slot_16.gds), which contains s2d_slot with its real vdd path, the enable switch and the routing
between the slot edge and s2d_slot. The 20 fF / 1 fF wiring estimate of models/..._rcx.spice is not used.

The deck's 12 pins (DVDD DVSS VDD VSS pad outp outn vcm vref iref en_3v3 en_3v3_b) map to:
  DVDD -> slot vdd_5v0 (the ring behind the slot's power gate), VDD -> slot vdd_3v3, DVSS -> vss_5v0, VSS -> vss_3v3;
  en_3v3 -> slot enable (master enable of the slot and both pads); dig_in0..6 = 0 V: no mode key, so the default mode
  (Oguey-Aebischer reference, replica bias on, loop direct; docs/migration/g2-slot/INTERFACE.md section 4);
  vcm, vref -> the pad-edge nets s16_an_0_vcm / vref, i.e. the deck still forces them (1.12 V / v_ref), as in every
  earlier run, so the output CM error has the same definition; the slot's replica outputs are overridden there;
  iref -> 1 kOhm to DVSS (the slot makes its own s2d iref; the deck's current is absorbed); en_3v3_b open (1 TOhm);
  the output pad's 7 nets, analog_bus0..3 and dig_out0..11 open (1 TOhm).
slot_16.spice also needs the bjt section of sm141064.ngspice (pnp_05p00x05p00 of the bandgap); it is loaded here at
typical (the decks do not vary the bjt corner).

usage: slot16_rcx_model.py   -> verification/cace/models/gf180mcu_IOPadSingle2Diff_rcx16.spice
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
MAC = os.path.abspath(os.path.join(HERE, "../.."))
REPO = os.path.abspath(os.path.join(MAC, "../.."))
MODELS = os.path.join(MAC, "verification/cace/models")
SLOT16 = "macros/slot_16/netlist/rcx/slot_16.spice"
PDK = os.path.join(os.environ.get("PDK_ROOT", "/foss/pdks"), os.environ.get("PDK", "gf180mcuD"), "libs.tech/ngspice")


def main():
    rcx = open(os.path.join(MODELS, "gf180mcu_IOPadSingle2Diff_rcx.spice")).read()
    a, b = rcx.index("* ---- pad part"), rcx.index("* ---- slot part")
    pad = rcx[a:b]
    assert ".subckt s2d_padpart " in pad
    nc = ["s16_an_1_en_hvd", "s16_an_1_vfb", "s16_an_1_vabp", "s16_an_1_a", "s16_an_1_vcn2", "s16_an_1_b", "s16_an_1_vabn",
          "analog_bus0", "analog_bus1", "analog_bus2", "analog_bus3"] + [f"dig_out{k}" for k in range(12)]
    out = os.path.join(MODELS, "gf180mcu_IOPadSingle2Diff_rcx16.spice")
    with open(out, "w") as f:
        f.write("* gf180mcu_IOPadSingle2Diff, DELIVERED: pad part R + C (rcx_magic.sh) + the whole delivered slot_16 R + C\n"
                f"* (l2-slot, {SLOT16}); scripts/sim_l2/slot16_rcx_model.py (pin mapping in its docstring)\n"
                f".lib {PDK}/sm141064.ngspice bjt_typical\n"
                ".subckt gf180mcu_IOPadSingle2Diff DVDD DVSS VDD VSS pad outp outn vcm vref iref en_3v3 en_3v3_b\n"
                "Xpad DVDD DVSS VDD VSS pad outn outp vref vbp vcm x y s2d_padpart\n"
                "Xslot VDD VSS DVDD DVSS en_3v3 dg dg dg dg dg dg dg nc_analog_bus0 nc_analog_bus1 nc_analog_bus2 nc_analog_bus3\n"
                "+ outp outn vcm vref vbp x y\n"
                "+ nc_s16_an_1_en_hvd nc_s16_an_1_vfb nc_s16_an_1_vabp nc_s16_an_1_a nc_s16_an_1_vcn2 nc_s16_an_1_b nc_s16_an_1_vabn\n"
                "+ " + " ".join(f"nc_dig_out{k}" for k in range(12)) + " slot_16\n"
                "Vdg dg VSS dc 0\n"
                "Riref iref DVSS 1k\n"
                "Renb en_3v3_b VSS 1e12\n"
                + "".join(f"Rnc_{n} nc_{n} VSS 1e12\n" for n in nc)
                + ".ends gf180mcu_IOPadSingle2Diff\n\n")
        f.write(pad)
        f.write(f"* ---- the whole delivered slot (l2-slot)\n*@include {SLOT16}\n")
    print("wrote", os.path.relpath(out, REPO))


if __name__ == "__main__":
    main()
