#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Area budget of the output pad gf180mcu_IOPadDiff2Single against the gutted pad's free device zone.

Reads the outlines of the l1 primitives on this branch (macros/{l1_pmos_primitives,nmos_primitives,passives}/layout)
and adds estimates for the devices no l1 session has drawn. Prints a Markdown table per placement option.
    python3 scripts/l2_output_pad/area_budget.py
"""
import json, os
R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

def meas(cell):
    for p in (f"macros/l1_pmos_primitives/layout/{cell}.json", f"macros/nmos_primitives/layout/{cell}.json",
              f"macros/passives/layout/gds/{cell}.json"):
        f = os.path.join(R, p)
        if os.path.exists(f):
            d = json.load(open(f))
            if "size" in d: w, h = d["size"]
            elif "width" in d: w, h = d["width"], d["height"]
            else: w, h = d["size_um"]
            return round(w, 2), round(h, 2), "measured " + p.split("/")[1]
    raise KeyError(cell)

# (block, cell or None, estimate um2 if None, side in option C: 'pad' or 'fe')
BLOCKS = [
    ("4 units: PMOS pairs + tails, deg. resistors in the channel", "pmos_unit_array4", None, "fe"),
    ("fold sinks SX / SY", "nsink_d2s_pad", None, "fe"),
    ("bias tree NMOS NI NBP NABP NBPC BN", "nmirror_tree_pad", None, "fe"),
    ("bias tree PMOS BP PBN PBNC", "pmos_d2s_bias_tails", None, "fe"),
    ("bias tree PMOS PABN 40/4, PCN2 8/4, BPC 1/4 (not drawn)", None, 500, "fe"),
    ("bias tree small NMOS TGN TDN BNC DC1-3 (part of nmisc_d2s_pad)", None, 700, "fe"),
    ("fold cascodes CX / CY", "ncasc_d2s_pad", None, "pad"),
    ("PMOS mirror PL / PR", "pmos_d2s_loads", None, "pad"),
    ("mirror cascodes PCL / PCR", "pmos_d2s_load_cascodes", None, "pad"),
    ("class-AB NMOS NCL FNL NCA ABN RN2", "nab_d2s_pad", None, "pad"),
    ("class-AB PMOS ABP FPL RP2, own n-wells (not drawn)", None, 300, "pad"),
    ("disable switches SA SB SABP SABN (not drawn as a set)", None, 150, "pad"),
    ("Miller capacitors CMA / CMB 20 x 20", "capm_pair", None, "pad"),
    ("2 kOhm stages: resistors", "rser_pair", None, "pad"),
    ("2 kOhm stages: 4 diodes 2 um2 (not drawn)", None, 80, "pad"),
    ("enable: level shift, inverter IEP/IEN, pull-down PDE1/2 0.5/50 (not drawn as a set)", None, 450, "pad"),
]
ZONE_DEFAULT = {"D0": (70, 54.75), "D1": (70, 35), "D2": (17.75, 47.25), "D3": (17.75, 47.25)}
ZONE_MOVED = {"D0'": (37.25, 137.0), "D1'": (32.75, 54.75), "D2'": (32.75, 35.0)}

def main():
    rows, tot = [], {"pad": 0.0, "fe": 0.0}
    print("| block | cell | W x H (um) | area (um2) | option C side |\n|---|---|---|---:|---|")
    for name, cell, est, side in BLOCKS:
        if cell:
            w, h, src = meas(cell); a = w * h; size = f"{w} x {h}"
        else:
            a, size, src = est, "-", "estimate"; cell = "-"
        tot[side] += a
        print(f"| {name} | `{cell}` | {size} | {a:.0f} | {'pad' if side=='pad' else 'front end (slot side)'} |")
    allin = tot["pad"] + tot["fe"]
    zd = sum(w * h for w, h in ZONE_DEFAULT.values()); zm = sum(w * h for w, h in ZONE_MOVED.values())
    print(f"\nall in the pad: {allin:.0f} um2 of primitives (before routing)")
    print(f"free device zone, default pad: {zd:.0f} um2 ({', '.join(f'{k} {w} x {h}' for k,(w,h) in ZONE_DEFAULT.items())})")
    print(f"free device zone, cdm_right variant: {zm:.0f} um2")
    print(f"ratio all-in / default zone: {allin/zd:.2f}")
    print(f"option C: in the pad {tot['pad']:.0f} um2 ({tot['pad']/zd*100:.0f} % of the default zone); front end {tot['fe']:.0f} um2")

if __name__ == "__main__":
    main()
