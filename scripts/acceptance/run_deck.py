#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Run an acceptance deck (g1-test-decks) on the design or on one of its behavioural models.

    run_deck.py DECK.yaml [--model design|ideal|wrong] [-p PARAM ...] [-j JOBS] [--tag TAG]

design  the block's own schematic (CACE netlists paths.schematic/<name>.sch as usual)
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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("deck")
    ap.add_argument("--model", default="design", help="design (the schematic) or the suffix of a file models/<name>_<model>.spice")
    ap.add_argument("-p", "--parameter", nargs="+", default=None)
    ap.add_argument("-j", "--jobs", type=int, default=os.cpu_count() or 4)
    ap.add_argument("--tag", default=None, help="suffix for the results folder")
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
    if a.model != "design":
        model = os.path.join(deckdir, "models", f"{name}_{a.model}.spice")
        if not os.path.isfile(model):
            sys.exit(f"no model {model}")
        # DUT = the model: CACE takes <netlist>/schematic/<name>.spice; with no schematic it accepts the
        # "verilog" folder as the netlist source, so both point at the copied model.
        # CACE copies <schematic>/<name>.sym into every run even when the template does not use it: write one
        # from the deck's pin list (no .sch there, so CACE falls back to the netlist below)
        sdir = os.path.join(work, "no_schematic")
        os.makedirs(sdir)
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
        if os.path.isfile(mc):
            for c, v in (yaml.safe_load(open(mc)) or {}).items():
                ds["default_conditions"].setdefault(c, {})["typical"] = v
        # and per model: models/<name>_<model>.conditions.yaml (applied after the shared file)
        mc1 = os.path.join(deckdir, "models", f"{name}_{a.model}.conditions.yaml")
        if os.path.isfile(mc1):
            for c, v in (yaml.safe_load(open(mc1)) or {}).items():
                ds["default_conditions"].setdefault(c, {})["typical"] = v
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
                + (f" --tag {a.tag}" if a.tag else "")
                + (" -p " + " ".join(a.parameter) if a.parameter else "") + "\n")
        f.write(f"started {t0.isoformat(timespec='seconds')}, CACE exit code {p.returncode}\n")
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
