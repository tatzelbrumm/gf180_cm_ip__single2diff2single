# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Run the checks of docs/migration/g1-klayout-flow/FLOW.md on one generated cell and say pass or fail.

    from gf180prim import checks
    r = checks.run_all("out/cell.gds", "cell", cdl="out/cell.cdl", spice="out/cell.spice", workdir="out/checks")
    print(r["summary"])      # one line per check; r[<check>]["pass"], r[<check>]["report"]

Command line:  python3 -m gf180prim.checks <gds> <cell> --cdl <cdl> [--spice <spice>] [--workdir <dir>]
               [--only drc,lvs,pex,magic_drc,magic_lvs]

KLayout: the PDK's decks called directly with `klayout -b` (the switches sak-drc.sh / sak-lvs.sh use for
gf180mcuD, plus combine=true for LVS, see FLOW.md). Extraction: kpex --2.5D. Magic + netgen: sak-drc.sh and
sak-lvs.sh as the template's Makefile calls them. Exit codes are not trusted: every result is read from the
report files.
"""
import argparse
import os
import re
import subprocess
import sys

PDKPATH = os.environ.get("PDKPATH", "/foss/pdks/gf180mcuD")
KTECH = os.path.join(PDKPATH, "libs.tech/klayout/tech")
DRC_DECK = os.path.join(KTECH, "drc/gf180mcu.drc")
LVS_DECK = os.path.join(KTECH, "lvs/gf180mcu.lvs")
# metal stack of gf180mcuD (as sak-lvs.sh sets it for variant D)
STACK = ["-rd", "metal_top=11K", "-rd", "mim_option=B", "-rd", "metal_level=5LM"]
# whole-die rules that cannot pass on a single cell; excluded from DRC (the density deck is not run at all)
DIE_RULES = {"PL.8", "M1.4", "M2.4", "M3.4", "M4.4", "M5.4", "MT.3", "DCF.1a", "DCF.1b", "CO.12"}


def _env():
    e = dict(os.environ)
    e.setdefault("USER", "root")       # the PDK's PCell library needs USER (common rules)
    return e


def _run(cmd, log):
    with open(log, "w") as f:
        p = subprocess.run(cmd, stdout=f, stderr=subprocess.STDOUT, env=_env())
    return p.returncode


def drc(gds, cell, workdir, decks="all,-density,-antenna", threads=None):
    """PDK KLayout DRC deck (macro level: all rule decks except density and antenna).

    Pass = the report has no violation outside DIE_RULES."""
    os.makedirs(workdir, exist_ok=True)
    rep = os.path.join(workdir, f"{cell}.drc.lyrdb")
    log = os.path.join(workdir, f"{cell}.drc.log")
    threads = threads or max(1, (os.cpu_count() or 2) - 1)
    cmd = ["klayout", "-b", "-r", DRC_DECK, "-rd", f"input={gds}", "-rd", f"report={rep}", "-rd", f"topcell={cell}",
           "-rd", "variant=gf180mcuD", "-rd", "run_mode=deep", "-rd", f"threads={threads}", "-rd", f"decks={decks}"]
    _run(cmd, log)
    counts = drc_counts(rep)
    txt = open(log).read()
    m = re.findall(r"DRC RESULT: (\w+) \((\d+)", txt)
    nrules = txt.count("Executing rule")
    bad = {k: v for k, v in counts.items() if k not in DIE_RULES}
    ok = os.path.exists(rep) and nrules > 100 and not bad
    return {"pass": ok, "report": rep, "log": log, "violations": counts, "rules_executed": nrules,
            "deck_result": m[-1] if m else None, "cmd": " ".join(cmd)}


def drc_counts(lyrdb):
    import klayout.rdb as rdb
    if not os.path.exists(lyrdb):
        return {"<no report>": 1}
    db = rdb.ReportDatabase("")
    db.load(lyrdb)
    return {c.name(): c.num_items() for c in db.each_category() if c.num_items()}


def lvs(gds, cell, cdl, workdir, combine=True, check_ports=True, extra=()):
    """PDK KLayout LVS deck. Pass = the log says 'Netlists match'."""
    os.makedirs(workdir, exist_ok=True)
    rep = os.path.join(workdir, f"{cell}.lvsdb")
    net = os.path.join(workdir, f"{cell}_extracted.cir")
    log = os.path.join(workdir, f"{cell}.lvs.log")
    cmd = ["klayout", "-b", "-r", LVS_DECK, "-rd", f"input={gds}", "-rd", f"topcell={cell}",
           "-rd", f"schematic={os.path.abspath(cdl)}", "-rd", f"report={rep}", "-rd", f"target_netlist={net}",
           "-rd", "run_mode=deep"] + STACK + [
           "-rd", "poly_res=1k", "-rd", "mim_cap=2", "-rd", "spice_net_names=true", "-rd", "spice_comments=false",
           "-rd", f"check_ports={'true' if check_ports else 'false'}",
           "-rd", f"combine={'true' if combine else 'false'}"] + list(extra)
    _run(cmd, log)
    txt = open(log).read()
    ok = "Congratulations! Netlists match" in txt
    return {"pass": ok, "report": rep, "extracted": net, "log": log, "cmd": " ".join(cmd),
            "result": "match" if ok else ("mismatch" if "Netlists don't match" in txt else "error, see log")}


def pex(gds, cell, cdl, workdir, mode="CC"):
    """KLayout-PEX, 2.5D engine (KLayout's own extraction). mode CC (coupling caps) or RC."""
    os.makedirs(workdir, exist_ok=True)
    out = os.path.join(workdir, f"{cell}_kpex25d_{mode}.spice")
    log = os.path.join(workdir, f"{cell}.kpex.log")
    cmd = ["kpex", "extract", "--pdk", "gf180mcuD", "--cell", cell, "--gds", gds, "--schematic", os.path.abspath(cdl),
           "--2.5D", "--mode", mode, "--out_dir", os.path.join(workdir, "kpex"), "--out_spice", out]
    _run(cmd, log)
    ok = os.path.exists(out) and ".SUBCKT" in open(out).read().upper()
    return {"pass": ok, "netlist": out, "log": log, "cmd": " ".join(cmd)}


def magic_drc(gds, cell, workdir):
    """Magic DRC through sak-drc.sh (as the template's magic-drc target). Pass = 'COUNT: 0' in the report."""
    os.makedirs(workdir, exist_ok=True)
    log = os.path.join(workdir, f"{cell}.magic_drc.out")
    cmd = ["sak-drc.sh", "-m", "-f", "*", "-w", workdir, gds]
    _run(cmd, log)
    rpt = os.path.join(workdir, f"{cell}.magic.drc", f"{cell}.magic.drc.rpt")
    txt = open(rpt).read() if os.path.exists(rpt) else ""
    m = re.search(r"COUNT: (\d+)", txt)
    return {"pass": bool(m and m.group(1) == "0"), "report": rpt, "log": log, "count": m.group(1) if m else None,
            "cmd": " ".join(cmd)}


def magic_lvs(gds, cell, spice, workdir):
    """Magic extraction + netgen through sak-lvs.sh (as the template's magic-lvs target)."""
    os.makedirs(workdir, exist_ok=True)
    log = os.path.join(workdir, f"{cell}.magic_lvs.out")
    cmd = ["sak-lvs.sh", "-w", workdir, "-s", os.path.abspath(spice), "-l", gds, "-c", cell]
    _run(cmd, log)
    txt = open(log).read()
    ok = "Magic+Netgen LVS is OK" in txt
    rpt = os.path.join(workdir, f"{cell}.magic.lvs")
    return {"pass": ok, "report_dir": rpt, "log": log, "cmd": " ".join(cmd)}


def run_all(gds, cell, cdl=None, spice=None, workdir=None, only=None):
    gds = os.path.abspath(gds)
    workdir = os.path.abspath(workdir or os.path.join(os.path.dirname(gds), "checks"))
    only = set(only or ["drc", "lvs", "pex", "magic_drc", "magic_lvs"])
    r = {}
    if "drc" in only:
        r["drc"] = drc(gds, cell, os.path.join(workdir, "drc"))
    if "lvs" in only and cdl:
        r["lvs"] = lvs(gds, cell, cdl, os.path.join(workdir, "lvs"))
    if "pex" in only and cdl:
        r["pex"] = pex(gds, cell, cdl, os.path.join(workdir, "pex"))
    if "magic_drc" in only:
        r["magic_drc"] = magic_drc(gds, cell, os.path.join(workdir, "magic"))
    if "magic_lvs" in only and spice:
        r["magic_lvs"] = magic_lvs(gds, cell, spice, os.path.join(workdir, "magic"))
    lines = []
    for k, v in r.items():
        detail = {"drc": lambda v: f"{v['rules_executed']} rules, violations {v['violations'] or 'none'}",
                  "lvs": lambda v: v["result"],
                  "pex": lambda v: v["netlist"],
                  "magic_drc": lambda v: f"COUNT {v['count']}",
                  "magic_lvs": lambda v: v["log"]}[k](v)
        lines.append(f"{k:10s} {'PASS' if v['pass'] else 'FAIL'}  {detail}")
    r["summary"] = "\n".join(lines)
    r["pass"] = all(v["pass"] for k, v in r.items() if isinstance(v, dict))
    return r


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("gds")
    ap.add_argument("cell")
    ap.add_argument("--cdl")
    ap.add_argument("--spice")
    ap.add_argument("--workdir")
    ap.add_argument("--only", help="comma list of drc,lvs,pex,magic_drc,magic_lvs")
    a = ap.parse_args(argv)
    r = run_all(a.gds, a.cell, a.cdl, a.spice, a.workdir, a.only.split(",") if a.only else None)
    print(r["summary"])
    return 0 if r["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
