# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Checks of a generated primitive: Magic DRC, Magic extraction + netgen LVS, KLayout DRC (when the binary exists).

Checks: Magic DRC (style drc(full)); Magic extraction + netgen LVS (PDK setup file); the PDK's KLayout DRC deck
(gf180mcu.drc, variant gf180mcuD, flat; the whole-die coverage rules in DIE_RULES are reported but not counted);
the PDK's KLayout LVS runner (run_lvs.py, variant D).

Usage (repository root, after `source .designinit`):
  PYTHONPATH=scripts/primitives python3 -m passives.checks <gds> <cell> <reference spice> <out dir>

Writes into <out dir>: magic_drc.log, magic_drc.txt (rule, count), <cell>.ext / <cell>_ext.spice, netgen_lvs.out,
klayout_drc.lyrdb (if KLayout is installed), summary.json. Prints the summary. Exit code 0 only if every check that
ran passed; read the files, not the exit code.
"""
import json
import os
import re
import shutil
import subprocess
import sys

PDK_ROOT = os.environ.get("PDK_ROOT", "/foss/pdks")
PDK = os.environ.get("PDK", "gf180mcuD")
MAGICRC = f"{PDK_ROOT}/{PDK}/libs.tech/magic/{PDK}.magicrc"
NETGEN_SETUP = f"{PDK_ROOT}/{PDK}/libs.tech/netgen/{PDK}_setup.tcl"
KLAYOUT_DRC = f"{PDK_ROOT}/{PDK}/libs.tech/klayout/tech/drc/gf180mcu.drc"
# whole-die rules that fire on any single cell (docs/PAD_STRUCTURES.md section 14.2)
DIE_RULES = {"PL.8", "M1.4", "M2.4", "M3.4", "M4.4", "M5.4", "MT.3", "DCF.1a", "DCF.1b", "DCF.1d", "CO.12"}


def run(cmd, cwd, log, timeout=1800, stdin=None):
    with open(log, "w") as f:
        p = subprocess.run(cmd, cwd=cwd, stdout=f, stderr=subprocess.STDOUT, timeout=timeout, input=stdin,
                           text=True)
    return p.returncode


def magic_drc(gds, cell, out):
    tcl = f"""
gds read {os.path.abspath(gds)}
load {cell}
select top cell
drc euclidean on
catch {{drc style drc(full)}}
puts "DRC_STYLE [drc listall style]"
drc check
drc catchup
set n [drc list count total]
puts "DRC_TOTAL $n"
set w [drc listall why]
foreach {{why boxes}} $w {{ puts "DRC_WHY [llength $boxes] :: $why" }}
quit -noprompt
"""
    with open(f"{out}/magic_drc.tcl", "w") as f:
        f.write(tcl)
    run(["magic", "-dnull", "-noconsole", "-rcfile", MAGICRC, f"{out}/magic_drc.tcl"], out, f"{out}/magic_drc.log")
    txt = open(f"{out}/magic_drc.log").read()
    whys = re.findall(r"DRC_WHY (\d+) :: (.*)", txt)
    tot = re.findall(r"DRC_TOTAL (\d+)", txt)
    with open(f"{out}/magic_drc.txt", "w") as f:
        for n, w in whys:
            f.write(f"{n}\t{w}\n")
    total = int(tot[-1]) if tot else None
    loaded = not any(e in txt for e in ("couldn't be read", "Nothing in \"cifinput\"", "is required by this techfile"))
    style = re.findall(r"DRC_STYLE (.*)", txt)
    return {"magic_drc_total": total, "magic_drc_rules": {w: int(n) for n, w in whys},
            "magic_drc_style": style[-1] if style else None, "magic_loaded": loaded,
            "magic_drc_pass": loaded and total == 0}


def magic_ext(gds, cell, out):
    tcl = f"""
gds read {os.path.abspath(gds)}
load {cell}
select top cell
extract do local
extract no capacitance
extract no coupling
extract no resistance
extract all
ext2spice lvs
ext2spice -o {cell}_ext.spice
quit -noprompt
"""
    with open(f"{out}/magic_ext.tcl", "w") as f:
        f.write(tcl)
    run(["magic", "-dnull", "-noconsole", "-rcfile", MAGICRC, f"{out}/magic_ext.tcl"], out, f"{out}/magic_ext.log")
    return f"{out}/{cell}_ext.spice"


def netgen_lvs(ext_spice, ref_spice, cell, out):
    ref = os.path.abspath(ref_spice)
    log = f"{out}/netgen_lvs.log"
    rep = f"{out}/netgen_lvs.out"
    run(["netgen", "-batch", "lvs", f"{os.path.abspath(ext_spice)} {cell}", f"{ref} {cell}", NETGEN_SETUP, rep],
        out, log)
    txt = open(rep).read() if os.path.exists(rep) else ""
    ok = ("Circuits match uniquely." in txt or "Netlists match uniquely" in txt) and "Netlists do not match" not in txt
    pins_ok = "Cells have no pins" not in txt and "pin mismatch" not in txt.lower()
    final = re.findall(r"Final result: (.*)", txt)
    prop_err = "Property errors were found" in txt
    ext_ok = os.path.exists(ext_spice) and os.path.getsize(ext_spice) > 0
    # only these two final lines are a pass; anything else ("Top level cell failed pin matching.", "Netlists do not
    # match.", ...) is a failure
    good = {"Circuits match uniquely.", "Circuits match correctly."}
    return {"lvs_final": final[-1].strip() if final else None, "lvs_property_errors": prop_err,
            "lvs_pass": ext_ok and ok and bool(final) and final[-1].strip() in good and not prop_err,
            "lvs_pins_ok": pins_ok}


def klayout_drc(gds, cell, out):
    kl = shutil.which("klayout")
    if not kl:
        return {"klayout_drc": "not run: no klayout binary in this container"}
    rep = f"{out}/klayout_drc.lyrdb"
    run([kl, "-b", "-r", KLAYOUT_DRC, "-rd", f"input={os.path.abspath(gds)}", "-rd", f"topcell={cell}",
         "-rd", f"report={rep}", "-rd", "variant=gf180mcuD", "-rd", "run_mode=flat", "-rd", "threads=4"],
        out, f"{out}/klayout_drc.log", timeout=3600)
    import xml.etree.ElementTree as ET
    counts = {}
    if os.path.exists(rep):
        for it in ET.parse(rep).getroot().iter("item"):
            cat = it.findtext("category").strip("'")
            counts[cat] = counts.get(cat, 0) + 1
    real = {k: v for k, v in counts.items() if k not in DIE_RULES}
    return {"klayout_drc_rules": counts, "klayout_drc_pass": os.path.exists(rep) and not real}


def klayout_lvs(gds, cell, ref, out, sub="vss"):
    """The PDK's KLayout LVS runner (run_lvs.py, variant D) on the reference netlist converted to KLayout's dialect."""
    if not shutil.which("klayout"):
        return {"klayout_lvs": "not run: no klayout binary in this container"}
    lvs = f"{PDK_ROOT}/{PDK}/libs.tech/klayout/tech/lvs"
    kref = f"{out}/{cell}_klayout_ref.spice"
    run([sys.executable, f"{lvs}/gf180_xschem_klayout_spice_convert.py", "-o", kref, os.path.abspath(ref)], out,
        f"{out}/klayout_lvs_convert.log")
    rd = f"{out}/klayout_lvs"
    shutil.rmtree(rd, ignore_errors=True)
    env_user = dict(os.environ, USER=os.environ.get("USER", "root"))
    with open(f"{out}/klayout_lvs.log", "w") as f:
        subprocess.run([sys.executable, f"{lvs}/run_lvs.py", f"--layout={os.path.abspath(gds)}", f"--netlist={kref}",
                        "--variant=D", f"--topcell={cell}", f"--run_dir={rd}", f"--lvs_sub={sub}"],
                       cwd=out, stdout=f, stderr=subprocess.STDOUT, timeout=3600, env=env_user)
    txt = open(f"{out}/klayout_lvs.log").read()
    ok = "Congratulations! Netlists match" in txt
    return {"klayout_lvs_pass": ok, "klayout_lvs_result": "Netlists match" if ok else
            (re.findall(r"(ERROR.*|Netlists don't match.*)", txt) or ["no result line"])[-1][:200]}


def shared_flow(gds, cell, ref, out):
    """The accepted flow of docs/migration/g1-klayout-flow/FLOW.md (scripts/primitives/gf180prim/checks.py): PDK
    KLayout DRC at macro level (decks all,-density,-antenna), PDK KLayout LVS with combine=true and check_ports=true,
    Magic DRC through sak-drc.sh, Magic + netgen through sak-lvs.sh. The KLayout-dialect netlist is the PDK
    converter's output (written by klayout_lvs above)."""
    try:
        from gf180prim import checks as G
    except ImportError as e:
        return {"flow": f"not run: {e}"}
    kref = f"{out}/{cell}_klayout_ref.spice"
    r = G.run_all(os.path.abspath(gds), cell, cdl=kref, spice=os.path.abspath(ref), workdir=f"{out}/flow",
                  only=["drc", "lvs", "magic_drc", "magic_lvs"])
    return {"flow_pass": r["pass"], "flow_summary": r["summary"],
            "flow": {k: {kk: vv for kk, vv in v.items() if kk not in ("cmd",)} for k, v in r.items()
                     if isinstance(v, dict)}}


def main(gds, cell, ref, out):
    out = os.path.abspath(out)
    os.makedirs(out, exist_ok=True)
    s = {"gds": gds, "cell": cell, "reference": ref}
    s.update(magic_drc(gds, cell, out))
    ext = magic_ext(gds, cell, out)
    s.update(netgen_lvs(ext, ref, cell, out))
    s.update(klayout_drc(gds, cell, out))
    s.update(klayout_lvs(gds, cell, ref, out))
    s.update(shared_flow(gds, cell, ref, out))
    with open(f"{out}/summary.json", "w") as f:
        json.dump(s, f, indent=1)
    print(json.dumps(s, indent=1))
    ok = s["magic_drc_pass"] and s["lvs_pass"] and s.get("klayout_drc_pass", True) and s.get("klayout_lvs_pass", True) and s.get("flow_pass", True)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:5]))
