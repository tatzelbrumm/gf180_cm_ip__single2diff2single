#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Run an acceptance deck (g1-test-decks) on the design or on one of its behavioural models.

    run_deck.py DECK.yaml [--model design|ideal|wrong] [-p PARAM ...] [-j JOBS] [--tag TAG]

design  the block's own schematic (CACE netlists paths.schematic/<name>.sch as usual). If the deck folder holds a
        file design_top.txt naming another cell (or --design-top CELL is given), that cell's schematic is the DUT
        instead: it is netlisted here exactly as CACE would (xschem -n -s -r -x -q, top_is_subckt 1, the
        project xschemrc), its subckt is renamed to <name> (a subckt already called <name> inside it becomes
        <name>__part) and it must have the deck's pins in the deck's order. design_top.conditions.yaml next to the deck
        ({condition: typical}) overrides deck defaults for that run only (e.g. output-stage probe vectors whose device
        path changes with the wrapper). Every condition whose value is an ngspice device vector '@<t>.xdut.<path>[..]'
        is checked against the netlist before CACE starts (a wrong path would otherwise fail only after the run).
<m>     models/<name>_<m>.spice next to the deck, used as the DUT netlist (no schematic needed); lines
        '*@include <repo-relative path>' in it are replaced by that file. Every deck has 'ideal' (must pass) and
        'wrong' (must fail; see the header of that file for what is wrong).

The summary CACE writes is copied to <deck dir>/results/<model>[_<tag>]/summary.md, together with the
command line and the CACE log. Exit codes are not evidence: read the summary.

CACE 2.11 imports matplotlib's Tk backend even in batch mode; in a container without Tk the stub in
scripts/acceptance/tkstub is put on PYTHONPATH (it is never used for drawing).
"""
import argparse
import datetime
import glob
import os
import re
import shutil
import subprocess
import sys

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))


REPO = os.path.normpath(os.path.join(HERE, "..", ".."))


def expand(path):
    """Model text with every line '*@include <repo-relative path>' replaced by that file (recursively), so that
    composite models (the round trip) carry their parts into the run directory."""
    out = []
    for line in open(path):
        if line.startswith("*@include "):
            inc = os.path.join(REPO, line.split()[1])
            out.append(f"* ---- begin {line.split()[1]}\n")
            out.append(expand(inc))
            out.append(f"* ---- end {line.split()[1]}\n")
        else:
            out.append(line)
    return "".join(out)


def design_netlist(ds, deckdir, work, top, name, rcfile=None):
    """Netlist <schematic>/<top>.sch as CACE does and rename its subckt to the deck name. Returns the file.
    rcfile: an xschemrc to use instead of <schematic>/xschemrc (design_top.txt token rcfile=<path next to the deck>)."""
    root = os.path.normpath(os.path.join(deckdir, ds["paths"].get("root", ".")))
    sdir = os.path.join(root, ds["paths"]["schematic"])
    out = os.path.join(work, "design_top")
    os.makedirs(out)
    cmd = ["xschem", "-n", "-s", "-r", "-x", "-q", "--tcl", "set top_is_subckt 1", "-o", out, "-N", top + ".spice",
           top + ".sch"]
    if rcfile:
        cmd[1:1] = ["--rcfile", rcfile]
    elif not os.path.isfile(os.path.join(sdir, "xschemrc")):
        sys.exit(f"no xschemrc in {sdir}")
    p = subprocess.run(cmd, cwd=sdir, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    src = os.path.join(out, top + ".spice")
    # like CACE: xschem's exit code is ignored (pin-direction mismatches make it non-zero); a missing netlist is fatal
    open(os.path.join(work, "xschem_design_top.log"), "w").write(p.stdout)
    if not os.path.isfile(src):
        sys.exit(p.stdout[-3000:] + f"\nxschem wrote no netlist for {top}.sch")
    txt = open(src).read()
    if "IS MISSING" in txt:
        sys.exit(f"{top}.sch: a symbol IS MISSING in the netlist {src}")
    # rename on netlist lines only (the '** sch_path:' comments hold the macro folder of the same name)
    if top != name:
      txt = "".join(l if l.startswith("*") else re.sub(rf"\b{re.escape(name)}\b", name + "__part", l)
                    for l in txt.splitlines(keepends=True))
      txt = re.sub(rf"^\.subckt {re.escape(top)} ", f".subckt {name} ", txt, flags=re.M)
    m = re.search(rf"^\.subckt {re.escape(name)} (.*(?:\n\+.*)*)", txt, flags=re.M)
    pins = m.group(1).replace("\n+", " ").split() if m else None
    if pins != list(ds["pins"]):
        sys.exit(f"{top}: pins {pins} differ from the deck's {list(ds['pins'])}")
    dst = os.path.join(out, name + ".spice")
    open(dst, "w").write(f"* DUT = schematic {top}.sch, subckt renamed to {name} by run_deck.py\n" + txt)
    return dst


def subckts(path, subs=None, seen=None):
    """{subckt: [(instance, cell)]} of a SPICE file and the files it .includes (continuation lines joined; X instances
    only)."""
    subs = {} if subs is None else subs
    seen = set() if seen is None else seen
    path = os.path.abspath(path)
    if path in seen or not os.path.isfile(path):
        return subs
    seen.add(path)
    cur, lines = None, []
    for l in open(path):
        l = l.rstrip("\n")
        if l.startswith("+") and lines:
            lines[-1] += " " + l[1:]
        else:
            lines.append(l)
    for l in lines:
        t = l.split()
        if not t or t[0].startswith("*"):
            continue
        if t[0].lower() == ".include" and len(t) > 1:
            subckts(os.path.join(os.path.dirname(path), t[1].strip("'\"")), subs, seen)
        elif t[0].lower() == ".subckt":
            cur = t[1].lower()
            subs[cur] = []
        elif t[0].lower() == ".ends":
            cur = None
        elif cur and t[0][0] in "xX":
            nodes = [x for x in t[1:] if "=" not in x]
            subs[cur].append((t[0].lower(), nodes[-1].lower()))
    return subs


def check_probes(conds, netlist, name):
    """Each condition value '@<type>.xdut.<i1>.<i2>...[..]' must follow X instances of the netlist from subckt <name> down
    to a cell that the netlist does not define (a PDK device subcircuit, whose inner device name is not checked).
    Returns a list of error strings."""
    import re as _re
    subs = subckts(netlist)
    devices = ("nfet_", "pfet_", "cap_", "ppolyf", "npolyf", "pplus_", "nplus_", "diode_", "pnp_", "npn_", "rm", "sc_")
    errs = []
    for c, v in conds.items():
        m = _re.match(r"^@\w+\.xdut\.([^\[]+)\[", str(v))
        if not m:
            continue
        cell, parts = name.lower(), m.group(1).lower().split(".")
        for k, inst in enumerate(parts):
            if cell not in subs:
                if not cell.startswith(devices):
                    errs.append(f"{c} = {v}: subckt {cell} is neither in the netlist nor a PDK device")
                break  # reached a device subcircuit: the rest is the device inside it
            hit = [cc for i, cc in subs[cell] if i == inst]
            if not hit:
                errs.append(f"{c} = {v}: no instance '{inst}' in subckt {cell}")
                break
            cell = hit[0]
        else:
            if cell in subs:
                errs.append(f"{c} = {v}: path ends at subckt {cell}, not at a device")
    return errs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("deck")
    ap.add_argument("--model", default="design", help="design (the schematic) or the suffix of a file models/<name>_<model>.spice")
    ap.add_argument("-p", "--parameter", nargs="+", default=None)
    ap.add_argument("-j", "--jobs", type=int, default=os.cpu_count() or 4)
    ap.add_argument("--tag", default=None, help="suffix for the results folder")
    ap.add_argument("--design-top", default=None, help="with --model design: netlist this cell's schematic as the DUT "
                    "(default: the name in design_top.txt next to the deck, else the deck name)")
    ap.add_argument("--sim-timeout", type=int, default=None, help="seconds: every ngspice run CACE starts is killed "
                    "after this (a wrapper put first on PATH); a killed run writes no data and counts as not run. "
                    "Default: none, or the number in sim_timeout.txt next to the deck")
    ap.add_argument("--cases", default=None, help="YAML list of single cases [{id, group, why, conditions: {..}}] "
                    "(path relative to the deck folder): each becomes its own parameter <group>__<id> with those "
                    "conditions fixed (a representative subset instead of the full grid)")
    ap.add_argument("--plot", action="store_true", help="let CACE plot (its plotting crashes in CACE 2.11 on some decks)")
    a = ap.parse_args()

    deck = os.path.abspath(a.deck)
    deckdir = os.path.dirname(deck)
    ds = yaml.safe_load(open(deck))
    name = ds["name"]
    tag = a.model + (f"_{a.tag}" if a.tag else "")
    work = os.path.join(deckdir, "_work", tag)
    if os.path.isdir(work):
        shutil.rmtree(work)
    os.makedirs(work)

    run_yaml = deck
    top = None
    rcfile = None
    if a.model == "design":
        top = a.design_top
        dt = os.path.join(deckdir, "design_top.txt")
        if top is None and os.path.isfile(dt):
            # design_top.txt: <cell> [rcfile=<xschemrc, relative to the deck folder>]
            tok = open(dt).read().split()
            top = tok[0]
            for t in tok[1:]:
                if t.startswith("rcfile="):
                    rcfile = os.path.join(deckdir, t.split("=", 1)[1])
        if top == name and not rcfile:
            top = None
    if a.model != "design" or top:
        if top:
            model = design_netlist(ds, deckdir, work, top, name, rcfile)
        else:
            model = os.path.join(deckdir, "models", f"{name}_{a.model}.spice")
        if not os.path.isfile(model):
            sys.exit(f"no model {model}")
        # DUT = the model: CACE takes <netlist>/schematic/<name>.spice; with no schematic it accepts the
        # "verilog" folder as the netlist source, so both point at the copied model.
        # CACE copies <schematic>/<name>.sym into every run even when the template does not use it: write one
        # from the deck's pin list (no .sch there, so CACE falls back to the netlist below)
        sdir = os.path.join(work, "no_schematic")
        os.makedirs(sdir)
        root = os.path.normpath(os.path.join(deckdir, ds["paths"].get("root", ".")))
        realsym = os.path.join(root, ds["paths"]["schematic"], name + ".sym")
        tdir = os.path.join(root, ds["paths"]["templates"])
        drawn = any(f"C {{{name}.sym}}" in open(f).read() for f in glob.glob(os.path.join(tdir, "*.sch")))
        if (top == name or drawn) and os.path.isfile(realsym):
            # the DUT is the deck's own cell: its real symbol, so that sheets drawn with it keep their connections
            shutil.copy(realsym, sdir)
        else:
          with open(os.path.join(sdir, name + ".sym"), "w") as f:
            f.write("v {xschem version=3.4.5 file_version=1.2}\n")
            f.write('K {type=subcircuit format="@name @pinlist @symname" template="name=x1"}\n')
            f.write("L 4 -40 -20 40 -20 {}\nL 4 40 -20 40 20 {}\nL 4 40 20 -40 20 {}\nL 4 -40 20 -40 -20 {}\n")
            for i, pin in enumerate(ds["pins"]):
                d = ds["pins"][pin].get("direction", "inout")
                d = {"input": "in", "output": "out"}.get(d, "inout")
                f.write(f"B 5 -42.5 {-2.5 + 10 * i} -37.5 {2.5 + 10 * i} {{name={pin} dir={d}}}\n")
        nl = os.path.join(work, "netlist", "schematic")
        os.makedirs(nl)
        with open(os.path.join(nl, name + ".spice"), "w") as f:
            f.write(expand(model))
        root = os.path.normpath(os.path.join(deckdir, ds["paths"].get("root", ".")))
        ds["paths"]["schematic"] = os.path.relpath(os.path.join(work, "no_schematic"), root)
        ds["paths"]["netlist"] = os.path.relpath(os.path.join(work, "netlist"), root)
        ds["paths"]["verilog"] = os.path.relpath(nl, root)
        # condition defaults that belong to the models, not to the design (e.g. probe vectors of the output
        # stage): models/model_conditions.yaml, {condition: typical value}
        mc = os.path.join(deckdir, "models", "model_conditions.yaml")
        dtc = os.path.join(deckdir, "design_top.conditions.yaml")
        if top and os.path.isfile(dtc):
            for c, v in (yaml.safe_load(open(dtc)) or {}).items():
                ds["default_conditions"].setdefault(c, {})["typical"] = v
        if top:
            errs = check_probes({c: d.get("typical") for c, d in ds["default_conditions"].items()},
                                os.path.join(nl, name + ".spice"), name)
            if errs:
                sys.exit("probe vectors do not resolve in the design-top netlist:\n  " + "\n  ".join(errs))
        if not top and os.path.isfile(mc):
            for c, v in (yaml.safe_load(open(mc)) or {}).items():
                ds["default_conditions"].setdefault(c, {})["typical"] = v
        # and per model: models/<name>_<model>.conditions.yaml (applied after the shared file)
        mc1 = os.path.join(deckdir, "models", f"{name}_{a.model}.conditions.yaml")
        if os.path.isfile(mc1):
            for c, v in (yaml.safe_load(open(mc1)) or {}).items():
                ds["default_conditions"].setdefault(c, {})["typical"] = v
    if a.cases:
        import copy
        cases = yaml.safe_load(open(os.path.join(deckdir, a.cases)))
        params = {}
        for c in cases:
            pp = copy.deepcopy(ds["parameters"][c["group"]])
            conds = pp.get("conditions", {})
            for k, v in c["conditions"].items():
                conds[k] = {"enumerate": [v]}
            pp["conditions"] = conds
            params[f"{c['group']}__{c['id']}"] = pp
        ds["parameters"] = params
    if a.model != "design" or top or a.cases:
        # the temporary deck sits next to the original, so root and templates stay valid as written
        run_yaml = os.path.join(deckdir, f"_run_{tag}.yaml")
        with open(run_yaml, "w") as f:
            yaml.safe_dump(ds, f, sort_keys=False)

    runs = os.path.join(work, "runs")
    cmd = ["cace", run_yaml, "-s", "schematic", "-j", str(a.jobs), "--run-path", runs,
           "--no-progress-bar", "--nofail"]
    if a.parameter:
        cmd += ["-p"] + a.parameter
    if not a.plot:
        cmd += ["--no-plot"]
    # Parallel xschem runs corrupt ~/.xschem/recent_files (Tcl_AppInit error "c_toolbar"), and every later
    # netlist fails: point it at /dev/null (xschem only keeps its recent-files menu there)
    rf = os.path.expanduser("~/.xschem/recent_files")
    os.makedirs(os.path.dirname(rf), exist_ok=True)
    if not os.path.islink(rf):
        if os.path.exists(rf):
            os.remove(rf)
        os.symlink("/dev/null", rf)
    env = dict(os.environ)
    st = a.sim_timeout
    stf = os.path.join(deckdir, "sim_timeout.txt")
    if st is None and os.path.isfile(stf):
        st = int(open(stf).read().split()[0])
    if st:
        real = shutil.which("ngspice")
        wb = os.path.join(work, "bin")
        os.makedirs(wb, exist_ok=True)
        with open(os.path.join(wb, "ngspice"), "w") as f:
            # CACE 2.11 marks a whole parameter "Error" when any ngspice run exits non-zero, even if that run wrote its
            # data line; ngspice exits 1 after any failed command (one failed meas). A deck that writes a placeholder
            # for every failed measure therefore runs with the exit code of a finished ngspice set to 0; a killed run
            # keeps 124 and writes no data.
            f.write(f"#!/bin/sh\n# run_deck.py --sim-timeout: a run that has not finished after {st} s is killed\n"
                    f"timeout {st} {real} \"$@\"\nrc=$?\n[ $rc -eq 124 ] && exit 124\nexit 0\n")
        os.chmod(os.path.join(wb, "ngspice"), 0o755)
        env["PATH"] = wb + os.pathsep + env["PATH"]
    env["PYTHONPATH"] = os.path.join(HERE, "tkstub") + os.pathsep + env.get("PYTHONPATH", "")
    env.setdefault("USER", "root")
    print("+", " ".join(cmd), flush=True)
    t0 = datetime.datetime.now(datetime.timezone.utc)
    p = subprocess.run(cmd, cwd=deckdir, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    log = p.stdout
    if run_yaml != deck:
        os.remove(run_yaml)
    summaries = sorted(glob.glob(os.path.join(runs, "RUN_*", "summary.md")), key=os.path.getmtime)
    out = os.path.join(deckdir, "results", tag)
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "cace.log"), "w") as f:
        f.write(log)
    rel_deck = os.path.relpath(deck, os.path.join(HERE, "..", ".."))
    with open(os.path.join(out, "COMMAND.txt"), "w") as f:
        f.write(f"python3 scripts/acceptance/run_deck.py {rel_deck} --model {a.model}"
                + (f" --design-top {a.design_top}" if a.design_top else "")
                + (f" --tag {a.tag}" if a.tag else "")
                + (f" --sim-timeout {a.sim_timeout}" if a.sim_timeout else "")
                + (f" --cases {a.cases}" if a.cases else "")
                + (" -p " + " ".join(a.parameter) if a.parameter else "") + "\n")
        f.write(f"started {t0.isoformat(timespec='seconds')}, CACE exit code {p.returncode}\n")
        if st:
            f.write(f"every ngspice run limited to {st} s (killed runs write no data: not run); the exit code of a "
                    "finished ngspice run is passed to CACE as 0 (each run is judged by its data line)\n")
        if top:
            f.write(f"DUT: schematic {top}.sch (netlist renamed to {name}), see run_deck.py --design-top\n")
    if not summaries:
        print(log[-4000:])
        sys.exit("no summary.md written")
    shutil.copy(summaries[-1], os.path.join(out, "summary.md"))
    # per-parameter tables (every run with its conditions and results)
    for ss in glob.glob(os.path.join(os.path.dirname(summaries[-1]), "parameters", "*", "simulation_summary.md")):
        pdir = os.path.join(out, "parameters")
        os.makedirs(pdir, exist_ok=True)
        shutil.copy(ss, os.path.join(pdir, os.path.basename(os.path.dirname(ss)) + ".md"))
    # keep the plots, if any
    for png in glob.glob(os.path.join(os.path.dirname(summaries[-1]), "**", "*.png"), recursive=True):
        shutil.copy(png, out)
    print(open(os.path.join(out, "summary.md")).read())
    print(f"summary: {os.path.relpath(os.path.join(out, 'summary.md'))}")


if __name__ == "__main__":
    main()
