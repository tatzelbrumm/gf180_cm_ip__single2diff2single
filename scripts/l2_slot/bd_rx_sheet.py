#!/usr/bin/env python3
"""Interim sheet of bias_dist_pd with the three receivers absorbed (owner 13 Dec 06:15: "Make the abomination of
s16_bias_rx COMPLETELY go away by absorbing the circuit into properly stretto laid out bias_dist_pd"; coordinator's
interface): g2-slot's bias_dist_pd (169c15ca) with its ports vpg_h0 vpc_h0 vpg_h1 vpc_h1 vpg_e vpc_e replaced, in that
position, by iin_h0 en_h0 iin_h1 en_h1 iin_e en_e, and s16_bias_rx (169c15ca: MN1 MN2 MSN MPR MPRC MSP) flattened in
three times (suffix _h0, _h1, _e; inner node n2 -> n2_<x>). Used as the LVS reference until g2-slot's sheet lands.

    python3 scripts/l2_slot/bd_rx_sheet.py   -> scripts/l2_slot/sheets/bias_dist_pd_rx.spice
"""
import os
import re
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
SRC = "169c15ca"
OUT = os.path.join(HERE, "sheets", "bias_dist_pd_rx.spice")
SWAP = {"vpg_h0": "iin_h0", "vpc_h0": "en_h0", "vpg_h1": "iin_h1", "vpc_h1": "en_h1", "vpg_e": "iin_e", "vpc_e": "en_e"}


def show(p):
    return subprocess.run(["git", "-C", ROOT, "show", f"{SRC}:{p}"], capture_output=True, check=True, text=True).stdout


def main():
    bd = show("macros/bias_dist_pd/netlist/source/bias_dist_pd.spice").replace("\n+", " ")
    rx = show("macros/s16_ctrl/netlist/source/s16_bias_rx.spice").replace("\n+", " ")
    rxl = [ln.split() for ln in rx.splitlines() if ln[:1] in "Xx"]
    rports = re.search(r"^\.subckt\s+s16_bias_rx\s+(.*)$", rx, re.M).group(1).split()
    out = [f"* bias_dist_pd with the receivers absorbed: interim sheet written by scripts/l2_slot/bd_rx_sheet.py from g2-slot "
           f"{SRC}\n* (bias_dist_pd.spice, s16_bias_rx.spice); LVS reference of l2-slot until g2-slot's sheet lands"]
    for ln in bd.splitlines():
        t = ln.split()
        if t and t[0].lower() == ".subckt" and t[1] == "bias_dist_pd":
            out.append(" ".join([".subckt", "bias_dist_pd"] + [SWAP.get(p, p) for p in t[2:]]))
        elif t and t[0].lower().startswith(".ends"):
            for x, (vpg, vpc, iin, en) in (("h0", ("vpg_h0", "vpc_h0", "iin_h0", "en_h0")),
                                           ("h1", ("vpg_h1", "vpc_h1", "iin_h1", "en_h1")),
                                           ("e", ("vpg_e", "vpc_e", "iin_e", "en_e"))):
                m = dict(zip(rports, [en, iin, vpg, vpc, "vdd", "vss"]))
                out.append(f"* receiver {x} (s16_bias_rx {SRC}, flattened)")
                for t2 in rxl:
                    nodes, rest = t2[1:5], t2[5:]
                    nodes = [m.get(n, f"{n}_{x}") for n in nodes]
                    out.append(" ".join([f"{t2[0]}_{x}"] + nodes + rest))
            out.append(ln)
        elif t and not t[0].startswith("*"):
            out.append(ln)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, "w").write("\n".join(out) + "\n")
    print("wrote", os.path.relpath(OUT, ROOT))


if __name__ == "__main__":
    main()
