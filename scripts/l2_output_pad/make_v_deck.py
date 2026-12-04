#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""CACE deck of task V, row 3 (docs/launch/V_gaps_TASK.md): the output pad as delivered, split (pad part + d2s_slot),
with its real Miller capacitors, on the schematic and on the extracted (rcx) view, at the full joint corners.

Writes macros/gf180mcu_IOPadDiff2Single/verification/cace/:
  gf180mcu_IOPadDiff2Single.yaml   the acceptance deck of g1-test-decks (../acceptance/, gen_deck.py) with
                                   - every parameter group at corner_mos typical ff ss sf fs x corner_r typical ff ss x
                                     temperature -40 / 27 / 125 C (the V rule; the acceptance deck runs some groups on
                                     fewer corners), except mm_params (Monte Carlo at typical, as the deck);
                                   - supplies as in docs/SPEC.md for each group (the deck's own sets); noise, which has
                                     none there, at DVDD 3.0 / 5.0 / 5.5 V (the V rule's vdd_5v0 set);
                                   - limits unchanged (SPEC.md is the table of these limits);
                                   - paths into this folder.
  templates/                       the acceptance deck's templates, copied unchanged
  design_top.txt, design_top.conditions.yaml
                                   --model design: the migration schematic d2s_sys as the DUT (PDK Miller caps)
  models/gf180mcu_IOPadDiff2Single_<m>.spice (+ .conditions.yaml, the output-device probes)
     rcx    the delivered extraction (netlist/rcx/, full RC), PDK Miller caps (cap_nmos_06v0_b)
     rcxq   the same, Miller caps as cap_nmos_06v0_bq (below)
     schq   the migration schematic d2s_sys (netlisted like run_deck.py --design-top), Miller caps as cap_nmos_06v0_bq

cap_nmos_06v0_bq: the PDK's cap_nmos_06v0_b (sm141064.ngspice: c = corner L W (cvar1 + cvar2 tanh(cvar3 V + cvar4)))
written as its charge, Q = corner L W (cvar1 V + cvar2 / cvar3 ln cosh(cvar3 V + cvar4)), on a C element (ngspice
"C ... Q='...'"). dQ/dV is the PDK's C(V) term for term, with the same constants and the same corner factor
cap_nmos_06v0_b_corner (moscap_typical / _ss / _ff). Reason: ngspice 47 stalls on the PDK's capacitance-expression form
in transients (acceptance/results/README.md, "Known simulator limit"); the transient groups (tran, thd, enable) of
this deck therefore run on rcxq / schq. A later .subckt cap_nmos_06v0_b does not override the PDK's (ngspice keeps the
first definition), hence the rename. Equivalence: results/qcap_check/.

    python3 scripts/l2_output_pad/make_v_deck.py            (after rcx_delivered.py)
"""
import copy
import os
import re
import shutil
import sys

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.abspath(os.path.join(HERE, "..", ".."))
MAC = os.path.join(R, "macros", "gf180mcu_IOPadDiff2Single")
ACC = os.path.join(MAC, "verification", "acceptance")
OUT = os.path.join(MAC, "verification", "cace")
RCX = os.path.join(MAC, "netlist", "rcx")
NAME = "gf180mcu_IOPadDiff2Single"
sys.path.insert(0, os.path.join(R, "scripts", "acceptance"))
import run_deck  # noqa: E402  (design_netlist: the schematic DUT exactly as run_deck.py --design-top makes it)

CORNERS = {"corner_mos": ["typical", "ff", "ss", "sf", "fs"], "corner_r": ["typical", "ff", "ss"],
           "temp": [-40, 27, 125]}
NO_CORNERS = {"mm_params"}                 # Monte Carlo at typical (the deck's definition)
NOISE_VDD = [3.0, 5.0, 5.5]                # V rule: no SPEC supply for noise -> the vdd_5v0 set
EXTRA_CLOAD = 5e-11                        # ac_load also at 50 pF (coordinator, 4 Dec: a design-review question on
                                           # 10 / 50 pF and 1 nF; SPEC lists 10 / 100 / 300 pF, limits unchanged)
QCAP = """
* cap_nmos_06v0_b as its charge (make_v_deck.py): same C(V), constants and corner factor as sm141064.ngspice
.subckt cap_nmos_06v0_bq 1 2 c_length=l c_width=w dtemp=0
.param cvar1=0.001293
.param cvar2=0.000863
.param cvar3=1.052632
.param cvar4=0.736842
C_moscap 1 2 Q='cap_nmos_06v0_b_corner*c_length*c_width*(cvar1*v(1,2)+cvar2/cvar3*ln(cosh(cvar3*v(1,2)+cvar4)))'
.ends cap_nmos_06v0_bq
"""
QCAP_FILE = ("* SPDX-FileCopyrightText: 2026 Christoph Maier\n* SPDX-License-Identifier: Apache-2.0\n"
             "* cap_nmos_06v0_bq: the GF180MCU PDK's cap_nmos_06v0_b (sm141064.ngspice) written as its charge, for\n"
             "* ngspice transients, which stall on the PDK's capacitance-expression form (ngspice 47).\n"
             "* Same C(V), constants and corner factor: d/dV of the Q below is the PDK's\n"
             "*   c = cap_nmos_06v0_b_corner * L * W * (cvar1 + cvar2 * tanh(cvar3 * V + cvar4)).\n"
             "* Use: include this file after the PDK libraries (the moscap_typical / _ss / _ff section defines\n"
             "* cap_nmos_06v0_b_corner) and call cap_nmos_06v0_bq where the netlist calls cap_nmos_06v0_b (same pins\n"
             "* and parameters). ngspice keeps the first .subckt of a name, so the PDK model cannot be overridden\n"
             "* under its own name. Evidence: verification/cace/results/qcap_check/ (small-signal C identical at\n"
             "* -3..6 V for moscap typical / ss / ff; a driven 0 -> 5 V ramp within 0.083 %).\n"
             "* Written by scripts/l2_output_pad/make_v_deck.py (QCAP)." + QCAP)
PROBES_RCX = {"probe_ip": "@m.xdut.xpad.x2.m0[id]", "probe_kp": 10, "probe_in": "@m.xdut.xpad.x20.m0[id]",
              "probe_kn": 6}


def deck():
    ds = yaml.safe_load(open(os.path.join(ACC, NAME + ".yaml")))
    ds["description"] = ("Output pad as delivered (task V row 3): acceptance deck of g1-test-decks at the full joint "
                         "corners; DUT per run_deck.py --model (design = schematic d2s_sys, rcx / rcxq / schq = "
                         "models/). Generated by scripts/l2_output_pad/make_v_deck.py")
    ds["paths"] = {"root": "../..", "schematic": "schematic/xschem", "netlist": "verification/cace/netlist",
                   "templates": "verification/cace/templates", "documentation": "verification/cace/_docs",
                   "runs": "verification/cace/runs"}
    for pname, p in ds["parameters"].items():
        if pname in NO_CORNERS:
            continue
        conds = p.setdefault("conditions", {})
        for c, vals in CORNERS.items():
            old = conds.get(c, {})
            conds[c] = {k: v for k, v in old.items() if k not in ("enumerate", "typical", "minimum", "maximum",
                                                                    "step", "stepsize")} | {"enumerate": list(vals)}
        if pname == "noise_params" and "vdd" not in conds:
            conds["vdd"] = {"enumerate": list(NOISE_VDD)}
        if pname == "ac_load_params" and "cload" in conds and EXTRA_CLOAD not in conds["cload"]["enumerate"]:
            conds["cload"]["enumerate"] = sorted(conds["cload"]["enumerate"] + [EXTRA_CLOAD])
    return ds


def cases(ds):
    out = {}
    for pname, p in ds["parameters"].items():
        n = 1
        for c in p.get("conditions", {}).values():
            if "enumerate" in c:
                n *= len(c["enumerate"])
            elif "minimum" in c and "maximum" in c and "stepsize" in c:
                n *= int((c["maximum"] - c["minimum"]) / c["stepsize"]) + 1
        out[pname] = n
    return out


def rename_part(txt):
    """The pad part's subckt is called like the deck (gf180mcu_IOPadDiff2Single): rename it, as run_deck.py does."""
    return re.sub(rf"\b{NAME}\b", NAME + "__part", txt)


def rcx_model(q):
    pad = rename_part(open(os.path.join(RCX, NAME + ".pex.spice")).read())
    slot = open(os.path.join(RCX, "d2s_slot.pex.spice")).read()
    sysd = open(os.path.join(RCX, "d2s_sys_rcx.spice")).read()
    sysd = "".join(l for l in sysd.splitlines(keepends=True) if not l.startswith(".include"))
    sysd = rename_part(sysd).replace(".subckt d2s_sys ", f".subckt {NAME} ").replace(".ends d2s_sys", f".ends {NAME}")
    body = pad + "\n" + slot + "\n" + sysd
    head = (f"* DUT {NAME} = d2s_sys of the DELIVERED pad part and d2s_slot, full-RC extraction "
            f"(netlist/rcx/, rcx_delivered.py); generated by make_v_deck.py\n")
    if q:
        body = re.sub(r"\bcap_nmos_06v0_b\b(?=\s)", "cap_nmos_06v0_bq", body) + QCAP
        head += "* Miller capacitors as cap_nmos_06v0_bq (charge form of the PDK model, see make_v_deck.py)\n"
    return head + body


def sch_model(ds):
    work = os.path.join(OUT, "_work", "make_v_deck")
    if os.path.isdir(work):
        shutil.rmtree(work)
    os.makedirs(work)
    f = run_deck.design_netlist(ds, OUT, work, "d2s_sys", NAME)
    txt = open(f).read()
    shutil.rmtree(os.path.join(OUT, "_work", "make_v_deck"))
    # portable: an absolute .include of a repository file becomes run_deck's '*@include <repo-relative path>' (expanded
    # into the run); other absolute paths (xschem's sch_path comments) become repository-relative
    txt = re.sub(r"^\.include\s+['\"]?" + re.escape(R) + r"/([^'\"\s]+)['\"]?\s*$", r"*@include \1", txt, flags=re.M)
    txt = txt.replace(R + "/", "")
    n0 = len(re.findall(r"\bcap_nmos_06v0_b\b", txt))
    txt = re.sub(r"\bcap_nmos_06v0_b\b(?=\s)", "cap_nmos_06v0_bq", txt) + QCAP
    return (f"* DUT {NAME} = schematic d2s_sys.sch of migration (netlisted as run_deck.py --design-top), "
            f"{n0} Miller capacitors as cap_nmos_06v0_bq; generated by make_v_deck.py\n" + txt)


# Representative subset (owner, 4 Dec ~16:10: "Hold off on the full deck, choose representative subsets (a few dozen,
# not 6000+)"). Corner sets (corner_mos, corner_r, temp); the worst corners are the ones the existing schematic results
# (acceptance results design_d2ssys, linc_p2l, linc_dly) show for each figure:
CS = {
    "T": ("typical", "typical", 27),     # nominal
    "W": ("ss", "typical", 125),         # ac_load peaking / f3dB, tran ts_rise / overshoot, enable t_on (3.3), Imin
    "WM": ("ss", "ff", 125),             # mixed MOS x R: ac_params PM_eq worst (ss / ff R / 125 / 3.0)
    "FM": ("ff", "ss", 125),             # mixed MOS x R: Gain, Vos, INL, Zout_1k, PSRR_1k, Acl worst (ff / ss R / 125)
    "C": ("ss", "typical", -40),         # tran SR / ts_fall, enable glitch_min / Iio_end, drive Vout_min (3.3 V)
    "F": ("ff", "typical", 125),         # drive_5v0 Vout_min (1.35 vs 1.364 V), pd leakage, enable_5v0 t_on / glitch_max
    "SF": ("sf", "typical", -40),        # dc_5v0 IqP / IqN highest (sf / -40 / 5.5)
    "FS": ("fs", "ss", -40),             # ac_params f3dB lowest (fs / ss R / -40 / 3.3)
}
LOADS = [1e-11, 5e-11, 1e-10, 3e-10]
# (group, corner set, {condition: values}, reason); values are lists (a small product inside one entry)
SUBSET = [
    ("ac_load_params", "T", {"vdd": [3.3], "cload": LOADS, "rload": [1000, 1e9]}, "load stability, nominal"),
    ("ac_load_params", "W", {"vdd": [3.0], "cload": LOADS, "rload": [1000, 1e9]}, "load stability, worst (peaking 3.04 dB)"),
    ("ac_load_params", "WM", {"vdd": [3.0], "cload": LOADS, "rload": [1000, 1e9]}, "load stability, mixed R"),
    ("ac_1nF_params", "T", {"vdd": [3.3], "rload": [1000, 1e9]}, "1 nF, nominal"),
    ("ac_1nF_params", "W", {"vdd": [3.0], "rload": [1000, 1e9]}, "1 nF, worst"),
    ("ac_1nF_params", "WM", {"vdd": [3.0], "rload": [1000, 1e9]}, "1 nF, mixed R"),
    ("ac_params", "T", {"vdd": [3.3]}, "nominal"),
    ("ac_params", "WM", {"vdd": [3.0]}, "PM_eq worst"),
    ("ac_params", "FM", {"vdd": [5.5]}, "Zout_1k / PSRR_1k / Acl worst, mixed R"),
    ("ac_params", "FS", {"vdd": [3.3]}, "f3dB worst; fs once"),
    ("tran_params", "T", {"vdd": [3.3], "cload": [1e-10]}, "nominal"),
    ("tran_params", "W", {"vdd": [3.0], "cload": [3e-10]}, "ts_rise / overshoot worst"),
    ("tran_params", "C", {"vdd": [3.0], "cload": [1e-11]}, "SR / ts_fall worst"),
    ("tran_params", "WM", {"vdd": [3.0], "cload": [3e-10]}, "mixed R at the worst settling corner"),
    ("tran_params", "FM", {"vdd": [5.5], "cload": [1e-11]}, "fast, light load, mixed R"),
    ("thd_params", "T", {"vdd": [3.3], "vdamp": [1.5]}, "nominal, largest swing"),
    ("thd_params", "W", {"vdd": [3.3], "vdamp": [1.5]}, "slow / hot (the schematic ran THD at typical only)"),
    ("thd_params", "FM", {"vdd": [5.0], "vdamp": [1.5]}, "mixed R, 5 V"),
    ("enable_3v3_params", "T", {"vdd": [3.3]}, "nominal"),
    ("enable_3v3_params", "C", {"vdd": [3.0]}, "glitch_min / Iio_end worst; the case that stalled with the PDK caps"),
    ("enable_5v0_params", "F", {"vdd": [5.5]}, "t_on / glitch_max worst (5 V)"),
    ("dc_3v3_params", "T", {}, "nominal"),
    ("dc_3v3_params", "FM", {}, "Gain / Vos / INL worst, mixed R"),
    ("dc_3v0_params", "C", {}, "IqP / IqN lowest (3.0 V)"),
    ("dc_5v0_params", "SF", {"vdd": [5.5]}, "IqP / IqN highest; sf once"),
    ("dc_iref_params", "W", {"vdd": [3.3], "i_ref": [3.75e-06]}, "IqP worst (low iref, slow)"),
    ("noise_params", "T", {"vdd": [3.3]}, "nominal"),
    ("noise_params", "C", {"vdd": [3.0]}, "En_1k worst (ss / -40)"),
    ("drive_3v3_params", "W", {}, "Isc / Vout_max worst"),
    ("drive_3v3_params", "C", {}, "Vout_min worst"),
    ("drive_5v0_params", "F", {}, "Vout_min worst (1.35 vs 1.364 V)"),
    ("drive_5v0_params", "W", {}, "Isc / Vout_max worst"),
    ("pd_5v0_params", "F", {"vdd": [5.5], "pdstate": [0, 2], "vpad_rel": [0, 1]}, "leakage worst (pad / ring)"),
    ("pd_3v3_params", "F", {"vdd": [3.3], "pdstate": [0], "vpad_rel": [1]}, "pad leakage worst (3.3 V)"),
    ("range_params", "W", {"vdd": [3.0], "v_ref": [1.2], "vicm": [1.2]}, "lowest reference, slow / hot, 3.0 V"),
]
NOT_IN_SUBSET = {"mm_params": "Monte Carlo (statistical, typical); schematic results exist (acceptance design_p1b)",
                 "fault_params": "report only; schematic results exist (acceptance design_d2ssys)",
                 "track_ideal_3v3_params": "comparison, report only; schematic results exist (design_d2ssys)",
                 "track_ref_3v3_params": "comparison, report only; schematic results exist (design_d2ssys)",
                 "track_ideal_5v0_params": "comparison, report only; schematic results exist (design_d2ssys)",
                 "track_ref_5v0_params": "comparison, report only; schematic results exist (design_d2ssys)"}


def subset_deck(ds):
    """The deck with one parameter entry per SUBSET line: <group>__<corner set>, conditions narrowed to it."""
    sub = copy.deepcopy(ds)
    sub["description"] = ("Output pad as delivered (task V row 3): REPRESENTATIVE SUBSET (owner, 4 Dec) of the full-grid "
                          "deck gf180mcu_IOPadDiff2Single.yaml; one entry per <group>__<corner set>, see make_v_deck.py "
                          "SUBSET. Generated by scripts/l2_output_pad/make_v_deck.py")
    params = {}
    for g, cs, conds, why in SUBSET:
        p = copy.deepcopy(ds["parameters"][g])
        mos, r, t = CS[cs]
        c = p.setdefault("conditions", {})
        for k, v in (("corner_mos", [mos]), ("corner_r", [r]), ("temp", [t])) + tuple(conds.items()):
            old = c.get(k, {})
            c[k] = {kk: vv for kk, vv in old.items() if kk not in ("enumerate", "typical", "minimum", "maximum",
                                                                    "step", "stepsize")} | {"enumerate": list(v)}
        p["description"] = f"{p.get('description', g)} [subset {cs}: {mos} / R {r} / {t} C; {why}]"
        params[f"{g}__{cs}"] = p
    sub["parameters"] = params
    return sub


def main():
    ds = deck()
    os.makedirs(os.path.join(OUT, "models"), exist_ok=True)
    tdir = os.path.join(OUT, "templates")
    for src in [os.path.join(ACC, "templates", f) for f in os.listdir(os.path.join(ACC, "templates"))]:
        dst = os.path.join(tdir, os.path.basename(src))
        if os.path.isdir(src):
            shutil.copytree(src, dst, dirs_exist_ok=True)
        else:
            shutil.copy(src, dst)
    for f in ("design_top.txt", "design_top.conditions.yaml"):
        shutil.copy(os.path.join(ACC, f), os.path.join(OUT, f))
    with open(os.path.join(OUT, NAME + ".yaml"), "w") as f:
        f.write("# SPDX-FileCopyrightText: 2026 Christoph Maier\n# SPDX-License-Identifier: Apache-2.0\n"
                "# GENERATED by scripts/l2_output_pad/make_v_deck.py from ../acceptance/" + NAME + ".yaml "
                "(task V row 3, full joint corners). Edit the generator, not this file.\n")
        yaml.safe_dump(ds, f, sort_keys=False, allow_unicode=True, width=120)
    m = os.path.join(OUT, "models", NAME)
    open(os.path.join(OUT, "models", "cap_nmos_06v0_bq.spice"), "w").write(QCAP_FILE)
    open(m + "_rcx.spice", "w").write(rcx_model(False))
    open(m + "_rcxq.spice", "w").write(rcx_model(True))
    open(m + "_schq.spice", "w").write(sch_model(ds))
    dtc = yaml.safe_load(open(os.path.join(ACC, "design_top.conditions.yaml")))
    for mod, pr in (("rcx", PROBES_RCX), ("rcxq", PROBES_RCX), ("schq", dtc)):
        with open(f"{m}_{mod}.conditions.yaml", "w") as f:
            f.write(f"# output-device probes of the model {mod} (make_v_deck.py)"
                    + ("; rcx: one finger x the finger count (finger currents within 0.1 % of each other)\n"
                       if mod != "schq" else "\n"))
            yaml.safe_dump(pr, f, sort_keys=False)
    n = cases(ds)
    print("full grid, cases per view:", sum(n.values()))
    sub = subset_deck(ds)
    with open(os.path.join(OUT, NAME + "_subset.yaml"), "w") as f:
        f.write("# SPDX-FileCopyrightText: 2026 Christoph Maier\n# SPDX-License-Identifier: Apache-2.0\n"
                "# GENERATED by scripts/l2_output_pad/make_v_deck.py: REPRESENTATIVE SUBSET (owner, 4 Dec) of "
                + NAME + ".yaml. Edit the generator (SUBSET), not this file.\n")
        yaml.safe_dump(sub, f, sort_keys=False, allow_unicode=True, width=120)
    ns = cases(sub)
    rows = ["| entry | MOS | R | T (C) | conditions | cases | reason |", "| --- | --- | --- | ---: | --- | ---: | --- |"]
    for (g, cs, conds, why), (k, v) in zip(SUBSET, ns.items()):
        mos, r, tt = CS[cs]
        cc = ", ".join(f"{a} {'/'.join(f'{x:g}' if isinstance(x, float) else str(x) for x in b)}" for a, b in conds.items())
        rows.append(f"| `{k}` | {mos} | {r} | {tt} | {cc} | {v} | {why} |")
    rows += ["", f"**{sum(ns.values())} cases per view** (the same on schematic and rcx). Not in the subset:"]
    rows += [f"- `{g}`: {why}" for g, why in NOT_IN_SUBSET.items()]
    open(os.path.join(OUT, "SUBSET.md"), "w").write(
        "# Representative subset of the output pad deck (owner, 4 Dec)\n\nGenerated by "
        "`scripts/l2_output_pad/make_v_deck.py` (SUBSET, CS); deck `" + NAME + "_subset.yaml`.\n\n"
        + "\n".join(rows) + "\n")
    print("subset, cases per view:", sum(ns.values()))


if __name__ == "__main__":
    main()
