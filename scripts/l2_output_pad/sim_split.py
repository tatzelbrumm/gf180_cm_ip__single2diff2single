#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Runs the output pad's first-milestone checks (macros/gf180mcu_IOPadDiff2Single/scripts/m1.py: dc, loop gain,
closed loop) on the split netlist (pad part d2s_pad_c + slot part d2s_frontend), at typical / 27 C, 3.0 3.3 5.0 5.5 V,
and prints them next to the unsplit source netlist.

    python3 scripts/l2_output_pad/sim_split.py [--pad <netlist of d2s_pad_c, e.g. the extracted layout>] [--tag name]

--pad replaces netlist/split/d2s_pad_c.spice (the subcircuit must be called d2s_pad_c, same port order).
"""
import argparse, os, sys, json
R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
MAC = os.path.join(R, "macros", "gf180mcu_IOPadDiff2Single")
sys.path.insert(0, os.path.join(MAC, "scripts"))
import d2s_sim as S

ap = argparse.ArgumentParser()
ap.add_argument("--pad", default=os.path.join(MAC, "netlist", "split", "d2s_pad_c.spice"))
ap.add_argument("--tag", default="split")
ap.add_argument("--vdd", default="3.0,3.3,5.0,5.5")
ap.add_argument("--ref", action="store_true", help="also run the unsplit source netlist")
a = ap.parse_args()

PADDEV = os.path.join(R, "macros", "gf180_cm_io", "netlist", "schematic", "gf180_cm_io__asig_out.spice")
SPLIT = [os.path.join(S.SRC, "units.spice"), os.path.join(S.SRC, "bias_tree_pd.spice"), PADDEV,
         os.path.abspath(a.pad), os.path.join(MAC, "netlist", "split", "d2s_frontend.spice"),
         os.path.join(MAC, "netlist", "split", "gf180mcu_IOPadDiff2Single_split.spice")]
ORIG = list(S.DUT_FILES)

_orig_fixture = S.fixture_loop
def split_fixture():
    """Loop break for the split: the front end's vfb input is a pin, the pad's ana stays internal (probe x1.ana)."""
    return (".subckt d2s_loopfix DVDD DVSS VDD VSS pad vfb vinp vinn vref iref en_3v3 en_3v3_b\n"
            "Xf DVDD DVSS VDD vinp vinn vref vfb iref en_3v3 x y vabp vabn vbnc vbpc vcn2 en_hv d2s_frontend\n"
            "Xp DVDD DVSS VDD VSS pad x y ana vabp vabn vbnc vbpc vcn2 en_hv d2s_pad_c\n"
            ".ends d2s_loopfix\n")

_orig_run = S.run
def _run_split(deck, name):
    deck = deck.replace("@m.x1.xpad.", "@m.x1.xp.xpad.").replace("v(x1.a) v(x1.b)", "v(x1.xp.a) v(x1.xp.b)")
    return _orig_run(deck, name)

def run_set(files, prefix):
    S.run = _run_split if prefix != "x1" else _orig_run
    S.DUT_FILES = files
    S.fixture_loop = split_fixture if prefix != "x1" else _orig_fixture
    out = {}
    for v in [float(x) for x in a.vdd.split(",")]:
        r = S.dc(vdd=v); r.update(S.loop(vdd=v)); r.update(S.acl(vdd=v))
        out[v] = r
        if "error" in r:
            print(v, "ERROR", r.get("error"), r.get("log", "")[-1500:]); continue
        print(f"{v} gain {r['gain']:.4f} off {r['offset_vd0']*1e3:.2f}mV inl {r['inl']*1e3:.2f}mV iq {r['iq_p']*1e6:.0f}uA "
              f"idd {r['idd']*1e6:.0f}uA T0 {r['T0_db']:.1f}dB fc {r['fc']/1e6:.2f}MHz PM {r['pm']:.1f} bw {r['bw']/1e6:.2f}MHz",
              flush=True)
    return out

print(f"== {a.tag}: pad part {a.pad}")
res = {"split": run_set(SPLIT, "x1.xp")}
if a.ref:
    print("== unsplit source netlist")
    res["ref"] = run_set(ORIG, "x1")
