#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Task V deck of the input pad (session l2-input-pad; docs/launch/V_gaps_TASK.md rows 1 and 2), made from the
acceptance deck of g1-test-decks (../acceptance/gf180mcu_IOPadSingle2Diff.yaml: the current definitions, INL over
u = +-0.35 V, v_cm 1.12 V, input range, settling, enable time, ...). Limits, supplies of each parameter (docs/SPEC.md)
and testbenches are the acceptance deck's.

Default: the REPRESENTATIVE SUBSET (owner, 4 Dec: "Hold off on the full deck, choose representative subsets (a few
dozen, not 6000+)"). Every case of SUBSET below becomes one parameter block <group>__<case>, all of whose conditions
have exactly one value; the reason for each case is written next to it and into the yaml. The same yaml runs both
views, so the two compare case for case:
  schematic  run_deck.py gf180mcu_IOPadSingle2Diff.yaml --model design   (the migration schematic s2d_sys)
  rcx        run_deck.py gf180mcu_IOPadSingle2Diff.yaml --model rcx      (delivered pad part + delivered s2d_slot, R + C)
  rcxpadc    the AC cases only, with the C-only pad part (DVSS / VSS kept apart, ../delivered/README.md)
Worst corners are taken from the latest schematic run of the acceptance deck, ../acceptance/results/design/ (g1-test-decks,
eec84be4), by scripts/sim_l2/worst_case.py. That run has no settling or enable results; those cases are chosen as the
expected slowest / fastest corners and say so.

--full: the full joint-corner grid instead (corner_mos 5 x corner_r 3 x temp 3 for every non-Monte-Carlo group, 5665
cases per view), written to gf180mcu_IOPadSingle2Diff_fullgrid.yaml. Not run (owner, 4 Dec).

Also copies the acceptance deck's xschem testbench schematics (templates/*.sch, their sources templates/src/) and
design_top.txt here, byte for byte.

usage: gen_cace_deck.py [--full]
"""
import copy
import glob
import os
import shutil
import subprocess
import sys

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
ACC = os.path.normpath(os.path.join(HERE, "..", "acceptance"))
SRC = os.path.join(ACC, "gf180mcu_IOPadSingle2Diff.yaml")
FULL = {"corner_mos": ["typical", "ff", "ss", "sf", "fs"], "corner_r": ["typical", "ff", "ss"], "temp": [-40, 27, 125]}

# (case, group, conditions, reason). corner_mos / corner_r / temp given for every case; "design run_NN" = the run of
# ../acceptance/results/design/parameters/<group>.md that is worst for the figure named.
T = "typical"
SUBSET = [
    ("S01", "dc_3v3_params", dict(corner_mos=T, corner_r=T, temp=27, vdd=3.3), "nominal, 3.3 V group"),
    ("S02", "dc_3v3_params", dict(corner_mos="ss", corner_r="ss", temp=-40, vdd=3.0),
     "INL and gain worst on the schematic (INL 4.31 mV, Fail; design run_12); named by the owner"),
    ("S03", "dc_3v3_params", dict(corner_mos="fs", corner_r="ss", temp=125, vdd=3.0),
     "output CM error worst, 3.3 V group (-17.1 mV, design run_74); the fs case"),
    ("S04", "dc_3v3_params", dict(corner_mos="ss", corner_r="ff", temp=-40, vdd=3.0),
     "mixed MOS x R: ss MOS / ff R at the supply and temperature of the INL worst case"),
    ("S05", "dc_3v3_params", dict(corner_mos="ff", corner_r="ss", temp=125, vdd=3.3), "mixed MOS x R: ff MOS / ss R"),
    ("S06", "dc_5v0_params", dict(corner_mos=T, corner_r=T, temp=27, vdd=5.0), "nominal, 5 V group"),
    ("S07", "dc_5v0_params", dict(corner_mos="ss", corner_r="ss", temp=125, vdd=5.5),
     "INL worst, 5 V group (0.75 mV, design run_87)"),
    ("S08", "dc_5v0_params", dict(corner_mos="sf", corner_r="ss", temp=-40, vdd=5.5),
     "output CM error worst, 5 V group (15.5 mV, design run_28); the sf case of the DC rows"),
    ("S09", "dc_5v0_params", dict(corner_mos="ff", corner_r=T, temp=-40, vdd=5.5),
     "ring current highest (106.7 uA, design run_16)"),
    ("S10", "dc_iref_params", dict(corner_mos="ss", corner_r=T, temp=27, vdd=3.3, i_ref=7e-6),
     "output CM error and INL worst vs iref (design run_24)"),
    ("S11", "range_params", dict(corner_mos="ss", corner_r=T, temp=-40, vdd=3.0, v_ref=1.65, v_cm=1.0),
     "gain and CM error extremes of the vref / vcm report (design run_018)"),
    ("S12", "window_3v3_params", dict(corner_mos=T, corner_r=T, temp=27, vdd=3.3), "nominal, 3.3 V group"),
    ("S13", "window_3v3_params", dict(corner_mos="ss", corner_r=T, temp=125, vdd=3.0),
     "input range worst, 3.3 V group (0.122 / 0.922 V, design run_12)"),
    ("S14", "window_5v0_params", dict(corner_mos=T, corner_r=T, temp=27, vdd=5.0), "nominal, 5 V group"),
    ("S15", "window_5v0_params", dict(corner_mos="ss", corner_r=T, temp=125, vdd=5.5),
     "input range worst, 5 V group (0.383 / 1.156 V, design run_15)"),
    ("S16", "ac_params", dict(corner_mos=T, corner_r=T, temp=27, vdd=3.3), "nominal, 3.3 V"),
    ("S17", "ac_params", dict(corner_mos=T, corner_r=T, temp=27, vdd=5.0), "nominal, 5.0 V"),
    ("S18", "ac_params", dict(corner_mos="ss", corner_r="ss", temp=-40, vdd=3.3),
     "bandwidth lowest (1.91 MHz, design run_027)"),
    ("S19", "ac_params", dict(corner_mos="ss", corner_r="ff", temp=125, vdd=5.0),
     "differential phase margin lowest (88.3 deg, design run_157); mixed ss MOS / ff R"),
    ("S20", "ac_params", dict(corner_mos="sf", corner_r="ff", temp=125, vdd=3.0),
     "common-mode phase margin lowest (70.9 deg, design run_128); the sf case of the AC rows"),
    ("S21", "ac_params", dict(corner_mos="ss", corner_r="ss", temp=125, vdd=3.0),
     "PSRR DVDD / DVSS and CMRR at 1 kHz lowest (design run_132)"),
    ("S22", "ac_params", dict(corner_mos="ss", corner_r="ss", temp=-40, vdd=3.0),
     "output CM response to DVDD worst (-37.8 dB, design run_012)"),
    ("S23", "ac_params", dict(corner_mos="ff", corner_r="ss", temp=-40, vdd=5.5),
     "mixed ff MOS / ss R at the supply and temperature of the 100 kHz PSRR minimum (ff / ff, design run_051)"),
    ("S24", "noise_params", dict(corner_mos=T, corner_r=T, temp=27), "nominal"),
    ("S25", "noise_params", dict(corner_mos="ss", corner_r=T, temp=-40),
     "input noise at 1 kHz highest (630 nV/rtHz, design run_02)"),
    ("S26", "noise_params", dict(corner_mos="ff", corner_r=T, temp=125),
     "output noise 10 Hz - 10 MHz highest (474 uV, design run_11)"),
    ("S27", "tran_params", dict(corner_mos=T, corner_r=T, temp=27, vdd=3.0, cload=0.5),
     "settling, nominal (SPEC supplies 3.0 / 5.5 V only); no schematic settling result existed"),
    ("S28", "tran_params", dict(corner_mos="ss", corner_r="ss", temp=-40, vdd=3.0, cload=0.5),
     "settling, expected slowest (lowest bandwidth corner, largest load)"),
    ("S29", "tran_params", dict(corner_mos="ff", corner_r="ff", temp=125, vdd=5.5, cload=0.001),
     "settling, expected largest overshoot (fastest corner, smallest load)"),
    ("S30", "enable_params", dict(corner_mos=T, corner_r=T, temp=27, vdd=3.0),
     "enable time, nominal (SPEC supplies 3.0 / 5.5 V only); no schematic enable result existed"),
    ("S31", "enable_params", dict(corner_mos="ss", corner_r="ss", temp=-40, vdd=3.0), "enable time, expected slowest"),
    ("S32", "enable_params", dict(corner_mos="ff", corner_r="ff", temp=125, vdd=5.5),
     "enable, expected fastest / largest CM glitch"),
    ("S33", "pd_3v3_params", dict(corner_mos=T, corner_r=T, temp=27, vdd=3.3, pdstate=0, vpad_rel=0.5), "off, nominal"),
    ("S34", "pd_3v3_params", dict(corner_mos="ff", corner_r=T, temp=125, vdd=3.3, pdstate=0, vpad_rel=1),
     "off: pad leakage worst, 3.3 V group (7.7 nA, design run_89)"),
    ("S35", "pd_5v0_params", dict(corner_mos="ff", corner_r=T, temp=125, vdd=5.5, pdstate=0, vpad_rel=1),
     "off: pad leakage worst, 5 V group (10.2 nA, design run_89)"),
    ("S36", "pd_5v0_params", dict(corner_mos="ff", corner_r=T, temp=125, vdd=5.5, pdstate=2, vpad_rel=0),
     "off: output CM - vcm worst (design run_61)"),
    ("S37", "fault_params", dict(corner_mos="ff", corner_r=T, temp=125, vdd=5.5, fault=2),
     "fault: pad / ring current highest (4.9 mA, design run_44)"),
    ("S38", "fault_params", dict(corner_mos="ss", corner_r=T, temp=27, vdd=5.5, fault=0),
     "fault: output extremes (design run_12)"),
    ("S39", "track_ref_3v3_params", dict(corner_mos=T, corner_r=T, temp=27, vdd=3.3), "slot reference, nominal 3.3 V"),
    ("S40", "track_ref_5v0_params", dict(corner_mos=T, corner_r=T, temp=27, vdd=5.0), "slot reference, nominal 5.0 V"),
    ("S41", "track_ref_3v3_params", dict(corner_mos="ff", corner_r="ff", temp=125, vdd=3.3),
     "slot reference: ring and reference current highest (design run_81)"),
]
# Not in the subset, with the reason (written into the yaml header):
LEFT_OUT = [
    ("mm_params, ac_mm_params", "Monte Carlo at the typical corner (30 / 10 draws); results exist for the schematic "
     "netlist (../acceptance/results/sysbodytie_mc/, the same netlist as design) and the C-only split "
     "(../acceptance/results/pexsplit_mc/); the offset row is a known deviation (LIMIT_CHANGES aa4f2061)"),
    ("track_ideal_3v3_params, track_ideal_5v0_params", "the same quantities with the ideal 5 uA as dc_* / ac_params"),
]


def blob(path):
    r = subprocess.run(["git", "-C", HERE, "log", "-1", "--format=%h", "--", path], capture_output=True, text=True)
    b = subprocess.run(["git", "-C", HERE, "hash-object", path], capture_output=True, text=True)
    return (f"{os.path.relpath(path, os.path.join(HERE, '../../../..'))} (last commit {r.stdout.strip() or '-'}, "
            f"blob {b.stdout.strip()[:12]})")


def nvals(v):
    if "enumerate" in v:
        return len(v["enumerate"])
    if "minimum" in v and "maximum" in v:
        st = v.get("step") if isinstance(v.get("step"), (int, float)) else 1
        return int(round((v["maximum"] - v["minimum"]) / st)) + 1
    return 1


def ncases(conds):
    n = 1
    for v in conds.values():
        n *= nvals(v)
    return n


def subset(d):
    params = {}
    for case, group, cond, why in SUBSET:
        p = copy.deepcopy(d["parameters"][group])
        conds = p.setdefault("conditions", {})
        for k, v in cond.items():
            conds[k] = {"enumerate": [v]}
        multi = [k for k, v in conds.items() if nvals(v) > 1]
        assert not multi, (case, group, multi)
        p["description"] = f"{case}: {why}"
        for s in p["spec"].values():
            s["display"] = f"{case} {s.get('display', '')}".strip()
        params[f"{group}__{case}"] = p
    d["parameters"] = params
    head = ["# REPRESENTATIVE SUBSET, owner 4 Dec (\"Hold off on the full deck, choose representative subsets (a few",
            "# dozen, not 6000+)\"): one parameter block per case, every condition single-valued. Worst corners from the",
            "# latest schematic run of the acceptance deck (../acceptance/results/design/, eec84be4, worst_case.py).",
            f"# {len(SUBSET)} cases per view:"]
    head += [f"#   {c} {g:22s} {', '.join(f'{k} {v}' for k, v in cond.items())}: {why}" for c, g, cond, why in SUBSET]
    head += ["# Left out:"] + [f"#   {g}: {why}" for g, why in LEFT_OUT]
    head += ["# The full joint-corner grid (5665 cases per view): gen_cace_deck.py --full, not run."]
    return head


def full(d):
    rows = []
    for name, p in d["parameters"].items():
        conds = p.setdefault("conditions", {})
        before = ncases(conds)
        if "iterations" not in conds and "mismatch" not in conds:
            for c, vals in FULL.items():
                conds[c] = {"enumerate": list(vals)}
        rows.append((name, before, ncases(conds)))
    head = ["# FULL JOINT-CORNER GRID (not run; owner 4 Dec: representative subset instead, gf180mcu_IOPadSingle2Diff.yaml).",
            "# Every non-Monte-Carlo parameter at corner_mos typical ff ss sf fs x corner_r typical ff ss x temp -40 27 125.",
            "# Cases per view (acceptance deck -> this grid):"]
    head += [f"#   {n:24s} {a:5d} -> {b:5d}" for n, a, b in rows]
    head += [f"#   {'total':24s} {sum(r[1] for r in rows):5d} -> {sum(r[2] for r in rows):5d}"]
    return head


def main():
    grid = "--full" in sys.argv[1:]
    d = yaml.safe_load(open(SRC))
    d["description"] = ("Input pad: single-ended in, differential out (gain 2, output common mode vcm), task V deck: "
                        + ("full joint-corner grid" if grid else "representative subset (owner, 4 Dec)")
                        + ", views schematic and rcx")
    d["authorship"]["creation_date"] = "December 4, 2026"
    d["paths"] = {"root": "../..", "schematic": "schematic/xschem", "netlist": "verification/cace/netlist",
                  "templates": "verification/cace/templates", "documentation": "verification/cace/_docs",
                  "runs": "verification/cace/runs"}
    body = full(d) if grid else subset(d)
    out = os.path.join(HERE, "gf180mcu_IOPadSingle2Diff_fullgrid.yaml" if grid else "gf180mcu_IOPadSingle2Diff.yaml")
    head = [
        "# SPDX-FileCopyrightText: 2026 Christoph Maier",
        "# SPDX-License-Identifier: Apache-2.0",
        "#--------------------------------------------------------------",
        "# Task V deck: gf180mcu_IOPadSingle2Diff (input pad), written by gen_cace_deck.py next to this file",
        "# (session l2-input-pad); edit the generator, not this file.",
        "#--------------------------------------------------------------",
        "# Source: the acceptance deck of g1-test-decks, " + blob(SRC) + ".",
        "# Limits, supplies per parameter and testbenches unchanged (templates/: byte copies of ../acceptance/templates/).",
        "# Views: run_deck.py <this yaml> --model design (schematic s2d_sys) | --model rcx (delivered layouts, R + C).",
    ] + body + ["#--------------------------------------------------------------", ""]
    with open(out, "w") as f:
        f.write("\n".join(head))
        yaml.safe_dump(d, f, sort_keys=False, allow_unicode=True)
    tdir = os.path.join(HERE, "templates")
    os.makedirs(os.path.join(tdir, "src"), exist_ok=True)
    for s in glob.glob(os.path.join(ACC, "templates", "*.sch")) + glob.glob(os.path.join(ACC, "templates", "src", "*")):
        shutil.copy2(s, os.path.join(tdir, os.path.relpath(s, os.path.join(ACC, "templates"))))
    for s in ("design_top.txt", "design_top.conditions.yaml"):
        if os.path.exists(os.path.join(ACC, s)):
            shutil.copy2(os.path.join(ACC, s), os.path.join(HERE, s))
    print(f"wrote {os.path.relpath(out)}: {len(d['parameters'])} parameter blocks, "
          f"{sum(ncases(p.get('conditions', {})) for p in d['parameters'].values())} cases per view")


if __name__ == "__main__":
    main()
