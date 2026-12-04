#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""What-if models for the output common-mode error of the rcx views (session l2-input-pad, task V, coordinator 16:57):
the extracted wiring resistors of a supply net set to 1 mOhm, an upper bound for what a wider route can buy.

  whatif_s2dvdd   = models/..._rcx.spice with s2d_slot's vdd resistors shorted (the fix inside s2d_slot alone)
  whatif_16vdd    = models/..._rcx16.spice with all vdd_5v0 resistors of slot_16 shorted (s2d_slot and the slot level)
  whatif_16vddvss = the same with vss_5v0 too
Writes them to verification/cace/models/ (git-ignored: generated, large); run them with run_deck.py --model <name>.

usage: whatif_vdd.py
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MAC = os.path.abspath(os.path.join(HERE, "../.."))
REPO = os.path.abspath(os.path.join(MAC, "../.."))
MODELS = os.path.join(MAC, "verification/cace/models")
sys.path.insert(0, os.path.join(REPO, "scripts/acceptance"))
import run_deck  # noqa: E402


def short(text, sub, nets):
    flat = text.replace("\n+", " ")
    m = re.search(rf"^\.subckt\s+{sub}\s.*$", flat, re.M)
    start, end = m.end(), flat.index(".ends", m.end())
    n, out = 0, []
    for l in flat[start:end].split("\n"):
        if l.startswith("R"):
            p = l.split()
            if p[1].split(".")[0] in nets or p[2].split(".")[0] in nets:
                p[3] = "1m"
                l = " ".join(p)
                n += 1
        out.append(l)
    return flat[:start] + "\n".join(out) + flat[end:], n


def main():
    rcx = run_deck.expand(os.path.join(MODELS, "gf180mcu_IOPadSingle2Diff_rcx.spice"))
    r16 = run_deck.expand(os.path.join(MODELS, "gf180mcu_IOPadSingle2Diff_rcx16.spice"))
    for name, text, sub, nets in (("whatif_s2dvdd", rcx, "s2d_slotpart_rcx", {"vdd"}),
                                  ("whatif_16vdd", r16, "slot_16_rcx", {"vdd_5v0"}),
                                  ("whatif_16vddvss", r16, "slot_16_rcx", {"vdd_5v0", "vss_5v0"})):
        t, n = short(text, sub, nets)
        p = os.path.join(MODELS, f"gf180mcu_IOPadSingle2Diff_{name}.spice")
        open(p, "w").write(f"* WHAT-IF (whatif_vdd.py): {n} resistors of {sorted(nets)} in {sub} set to 1 mOhm\n" + t)
        print(f"wrote {os.path.relpath(p, REPO)}: {n} resistors shorted")


if __name__ == "__main__":
    main()
