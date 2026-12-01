#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Writes docs/SPEC.md from the limits of the acceptance decks (so the two cannot drift apart).
    python3 scripts/acceptance/spec_table.py"""
import os
import yaml

REPO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
DECKS = [
    ("Input pad", "macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/gf180mcu_IOPadSingle2Diff.yaml",
     "sg13cmos5l_IOPadSingle2Diff.yaml"),
    ("Output pad", "macros/gf180mcu_IOPadDiff2Single/verification/acceptance/gf180mcu_IOPadDiff2Single.yaml",
     "sg13cmos5l_IOPadDiff2Single.yaml"),
    ("Replica bias", "macros/slot_16/verification/acceptance/pad_ref_rb/pad_ref_rb.yaml", "pad_ref_rb.yaml"),
    ("Enable control", "macros/slot_16/verification/acceptance/en_ctrl/en_ctrl.yaml", "en_ctrl_3v3.yaml"),
    ("Round trip", "macros/slot_16/verification/acceptance/roundtrip/roundtrip_s2d_d2s.yaml",
     "docs/slot7_hookup/tier1 (results, no limits)"),
]

HEAD = """# Specification of the gf180mcuD port (acceptance limits)

Written by `python3 scripts/acceptance/spec_table.py` from the acceptance decks of the session `g1-test-decks`
(branch `claude/g1-test-decks` of `tatzelbrumm/gf180_cm_ip__single2diff2single`); the decks are the authority, this
file is their table. Change a limit in the deck generator (`gen_deck.py` next to each deck), rerun this script.

Origin of the limits (task `docs/launch/G1_test_decks_TASK.md`, item 1):

- **IHP**: the limit of the IHP deck named in each table (repository `tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single`,
  branch `claude/c4-replica-bias`), unchanged. Gain, bandwidth, linearity, noise, settling, phase margin, loads and
  leakage keep these limits at every supply.
- **3.3 V group** (supply 3.0 / 3.3 V): voltage ranges and supply currents are the IHP numbers.
- **5.0 V group** (supply 5.0 / 5.5 V): voltage ranges and supply currents scaled by 5.0 / 3.3 = 1.515, marked
  **PROPOSED** in the description. Exception (assumption of g1-test-decks): the replica bias outputs `vcm` / `vref`
  are device-referred bias voltages, not supply-referred ranges; they keep the IHP bands at every supply.
- **derived**: limits the IHP decks did not have, derived from the pad limits (round trip) or from the IHP tier-1
  results (round-trip error 6.5 mV = worst case 6.49 mV of `docs/slot7_hookup/tier1/results.txt`).
- Phase margin `PM_eq`: the IHP pad decks judged stability by peaking and overshoot; the task files ask for 60 deg
  differential / 55 deg common mode (input pad) and 60 deg at 100 pF (output pad). The decks measure the margin of
  the single loop that reproduces the closed-loop response (`H = A L / (1 + L)`).
- "any": reported, not limited. Every reference current is reported, never limited (common rules).

Conditions: corners `corner_mos` typical ff ss sf fs, `corner_r` typical ff ss, temperature -40 / 27 / 125 C, as
listed per parameter in the decks. Blocks without a GF180 netlist yet have assumed names and pins (decks' headers).
"""


def lim(s, k):
    v = s.get(k, {}).get("value", "any")
    return "" if v == "any" else str(v)


def main():
    out = [HEAD]
    for title, path, ihp in DECKS:
        d = yaml.safe_load(open(os.path.join(REPO, path)))
        out += [f"## {title}: `{d['name']}`", "", f"Deck `{path}`; IHP source: `{ihp}`.", "",
                "| Parameter group | Quantity | Unit | Min | Typ | Max | Conditions (beyond the defaults) |",
                "| --- | --- | --- | ---: | ---: | ---: | --- |"]
        for pname, p in d["parameters"].items():
            if pname.startswith("track_"):
                continue
            cond = "; ".join(f"{c} " + (",".join(str(x) for x in v["enumerate"]) if "enumerate" in v else
                                        str(v.get("typical", f"{v.get('minimum')}..{v.get('maximum')}")))
                             for c, v in p.get("conditions", {}).items())
            for q, s in p["spec"].items():
                if not (lim(s, "minimum") or lim(s, "maximum")):
                    continue
                disp = s.get("display", q).replace("|", "/")
                out.append(f"| {pname} | {disp} | {s.get('unit', '')} | {lim(s, 'minimum')} | {lim(s, 'typical')} | "
                           f"{lim(s, 'maximum')} | {cond} |")
        out += ["", "Reported without limits (tracking comparison, parameters `track_*`): gain, bandwidth, usable "
                "swing, phase margin, quiescent current and the reference current itself, with the ideal 5 uA and "
                "with the slot reference, over the joint corners." if title != "Enable control" else "", ""]
    open(os.path.join(REPO, "docs", "SPEC.md"), "w").write("\n".join(out))
    print("wrote docs/SPEC.md")


if __name__ == "__main__":
    main()
