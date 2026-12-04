#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Collect the ESD deck results (task V row 8) from CACE's run folders into results/<pad>_esd/.

Formatting only: every number comes from a CACE run (its <template>_<N>.data line, written by ngspice, and its
per-device table <template>_<N>_devices.csv, written by ngspice from scripts/esd/esd_probes.py).
For each case it copies conditions.yaml, the .data line and the device table into results/<pad>_esd/cases/<case>/,
and writes results/<pad>_esd/summary.md: one row per case, the worst device of each class, and the completion
check (the transient must reach its stop time; a shorter tend marks an invalid case).

usage: esd_collect.py <macros/<pad>/verification/cace>   (reads _runs_esd/, writes results/<pad>_esd/)
"""
import csv
import glob
import os
import shutil
import sys

VARS = ["tend", "vpk", "ipk", "vrail", "vox_core", "vox_esd", "vox_cap", "vds_esd", "jd_esd", "jd_dio"]
TSTOP = {"hbm": 300e-9, "cdm": 3e-9}


def conds(path):
    d = {}
    for ln in open(path):
        if ":" in ln:
            k, v = ln.split(":", 1)
            d[k.strip()] = v.strip().strip("'")
    return d


def read_devices(path):
    """the per-device table: a header line from esd_probes.py, then one line per device written by ngspice's echo,
    which turns the commas into blanks and drops empty fields. Tokens with '=' are the device size; the numbers after
    them are, by class: MOSFET (core, esd) vox vds id jd; MOS capacitor (cap) vox; diode (dio) vr id jd."""
    rows = []
    for ln in list(open(path))[1:]:
        t = ln.replace(",", " ").split()
        if len(t) < 4:
            continue
        cols = {"core": ["vox_V", "vds_or_vr_V", "id_A", "jd_mA_per_um"], "esd": ["vox_V", "vds_or_vr_V", "id_A", "jd_mA_per_um"],
                "cap": ["vox_V"], "dio": ["vds_or_vr_V", "id_A", "jd_mA_per_um"]}.get(t[1])
        if cols is None:
            continue
        # the values are the last len(cols) tokens; the size before them may contain blanks ('area=20u * 1u')
        n = len(cols)
        nums, size = t[-n:], " ".join(t[4:-n]).rstrip(" ,")
        try:
            [float(x) for x in nums]
        except ValueError:
            continue
        r = {"idx": t[0], "class": t[1], "device": t[2], "model": t[3], "size": size}
        r.update(dict(zip(cols, nums)))
        rows.append(r)
    return rows


def worst(rows, cls, col):
    best = None
    for r in rows:
        if r["class"] != cls:
            continue
        try:
            v = float(r[col])
        except (ValueError, KeyError):
            continue
        if best is None or v > best[0]:
            best = (v, r["device"], r["model"])
    return best


def main():
    cace = os.path.abspath(sys.argv[1])
    pad = os.path.basename(os.path.dirname(os.path.dirname(cace)))
    out = os.path.join(cace, "results", f"{pad}_esd")
    if os.path.isdir(os.path.join(out, "cases")):
        shutil.rmtree(os.path.join(out, "cases"))
    os.makedirs(os.path.join(out, "cases"), exist_ok=True)
    cases = []
    # one CACE run per parameter: the latest RUN_* folder that holds it (RUN_<date>_<time> sorts by time)
    latest = {}
    for pdir in sorted(glob.glob(os.path.join(cace, "_runs_esd", "RUN_*", "parameters", "*"))):
        latest[os.path.basename(pdir)] = pdir
    order = ["hbm_dvss", "hbm_dvss_wc", "hbm_dvdd", "hbm_dvdd_wc", "hbm_vss", "hbm_vss_wc", "cdm", "cdm_wc"]
    for param in sorted(latest, key=lambda k: (order.index(k) if k in order else len(order), k)):
        pdir = latest[param]
        for rdir in sorted(glob.glob(os.path.join(pdir, "run_*"))):
            c = conds(os.path.join(rdir, "conditions.yaml"))
            kind = "cdm" if param.startswith("cdm") else "hbm"
            pol = c.get("vcdm") if kind == "cdm" else c.get("vstress")
            data = glob.glob(os.path.join(rdir, "*.data"))
            vals = open(data[0]).read().split() if data else []
            devs = glob.glob(os.path.join(rdir, "*_devices.csv"))
            rows = read_devices(devs[0]) if devs else []
            name = f"{param}_{c.get('view', '?')}_{pol}"
            dst = os.path.join(out, "cases", name)
            os.makedirs(dst, exist_ok=True)
            for f in [os.path.join(rdir, "conditions.yaml")] + data + devs:
                shutil.copy(f, dst)
            v = dict(zip(VARS, (float(x) for x in vals))) if len(vals) == len(VARS) else {}
            cases.append({"param": param, "kind": kind, "pol": pol, "view": c.get("view"),
                          "corner": f"{c.get('corner_mos')}/{c.get('corner_res')}/{c.get('temp')} C", "v": v,
                          "complete": bool(v) and v["tend"] >= 0.997 * TSTOP[kind],
                          "w_core": worst(rows, "core", "vox_V"), "w_esd": worst(rows, "esd", "vox_V"),
                          "w_cap": worst(rows, "cap", "vox_V"), "w_jesd": worst(rows, "esd", "jd_mA_per_um"),
                          "w_jdio": worst(rows, "dio", "jd_mA_per_um"), "ndev": len(rows), "case": name})
    L = [f"# ESD results, {pad} (task V row 8) - representative subset, owner 4 Dec", "",
         "Collected by `scripts/esd/esd_collect.py` from the CACE runs of "
         f"`{pad}_esd.yaml` (`-s schematic`; the view is the deck condition `view`). Per case: `cases/<case>/` "
         "holds conditions.yaml, the CACE data line and the per-device table.", "",
         "Columns: tend = simulated time reached (complete = the transient reached its stop time, HBM 300 ns, CDM 3 ns); "
         "Vpad = peak |V(pad) - V(DVSS)|; Ipk = peak stress current; Vrail = peak |V(DVDD) - V(DVSS)|; "
         "Vox core / ESD / cap = peak oxide voltage of the circuit MOSFETs, the salicide-blocked (_dss) MOSFETs and the "
         "MOS capacitors (rating 6 V DC, DRM 14.1.4.2); Vds ESD = peak |Vds| of the _dss MOSFETs (ggNMOS Vt1 ~10.7 V, "
         "ggPMOS ~9.7 V, DRM 14.5.5/14.5.6); J ESD = peak terminal current per um of the _dss MOSFETs (It2 ~7 / ~5.3 "
         "mA/um); J dio = peak diode current per um (It2 ~30 / ~31 mA/um, DRM 14.5.7/14.5.8). No limits: docs/SPEC.md "
         "has none.", "",
         "| case | stress | pol. | view | corner | tend (ns) | complete | Vpad (V) | Ipk (A) | Vrail (V) | Vox core (V) | "
         "Vox ESD (V) | Vox cap (V) | Vds ESD (V) | J ESD (mA/um) | J dio (mA/um) |",
         "| --- | --- | ---: | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"]
    for c in cases:
        v = c["v"]
        f = lambda k, s=1.0, n=2: (f"{v[k] * s:.{n}f}" if k in v else "-")  # noqa: E731
        L.append(f"| {c['case']} | {c['param']} | {c['pol']} | {c['view']} | {c['corner']} | {f('tend', 1e9, 3)} | "
                 f"{'yes' if c['complete'] else '**no**'} | {f('vpk')} | {f('ipk')} | {f('vrail')} | {f('vox_core')} | "
                 f"{f('vox_esd')} | {f('vox_cap')} | {f('vds_esd')} | {f('jd_esd')} | {f('jd_dio')} |")
    L += ["", "Worst device per class (device path in the DUT netlist of that view):", "",
          "| case | Vox core: device | Vox ESD: device | J ESD: device | J dio: device |", "| --- | --- | --- | --- | --- |"]
    for c in cases:
        g = lambda w: f"{w[0]:.2f} {w[1]}" if w else "-"  # noqa: E731
        L.append(f"| {c['case']} | {g(c['w_core'])} | {g(c['w_esd'])} | {g(c['w_jesd'])} | {g(c['w_jdio'])} |")
    n_ok = sum(c["complete"] for c in cases)
    L += ["", f"Cases: {len(cases)}, complete: {n_ok}, stopped early: {len(cases) - n_ok}."]
    open(os.path.join(out, "summary.md"), "w").write("\n".join(L) + "\n")
    print(f"{out}/summary.md: {len(cases)} cases, {n_ok} complete")


if __name__ == "__main__":
    main()
