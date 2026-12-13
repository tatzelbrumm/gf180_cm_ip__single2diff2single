#!/usr/bin/env python3
"""Write macros/slot_16/netlist/lvs/s16_switch_matrix_sheet.spice from g2-slot's switch-matrix sheet at a commit
(session l2-slot, slot pass 13 Dec): xschem -n of macros/s16_ctrl/schematic/xschem/s16_switch_matrix.sch in a scratch
worktree, the top subcircuit uncommented. The slot router reads the matrix's port order from it, and the receivers
(s16_bias_rx) it holds, which the layout places beside the block.

    python3 scripts/l2_slot/sm_sheet.py <g2-slot commit> [<scratch dir>]
"""
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(ROOT, "macros", "slot_16", "netlist", "lvs", "s16_switch_matrix_sheet.spice")


def uncomment(lines):
    out, i = [], 0
    while i < len(lines):
        ln = lines[i]
        if ln.startswith("**.subckt s16_switch_matrix"):
            parts = [ln[2:]]
            i += 1
            while i < len(lines) and lines[i].startswith("*+"):
                parts.append(lines[i][2:])
                i += 1
            out.append(" ".join(parts).replace(",", " "))
            continue
        if ln.startswith("**.ends"):
            out.append(".ends")
        elif not ln.startswith(("** sch_path", "** sym_path")):
            out.append(ln)
        i += 1
    return out


def main(commit, scratch=None):
    scratch = scratch or tempfile.mkdtemp()
    wt = os.path.join(scratch, "sm_wt")
    subprocess.run(["git", "-C", ROOT, "worktree", "remove", "--force", wt], capture_output=True)
    subprocess.run(["git", "-C", ROOT, "worktree", "add", "-q", "--detach", wt, commit], check=True)
    try:
        d = os.path.join(wt, "macros", "s16_ctrl", "schematic", "xschem")
        env = dict(os.environ, PDK_ROOT=os.environ.get("PDK_ROOT", "/foss/pdks"), PDK=os.environ.get("PDK", "gf180mcuD"))
        nd = os.path.join(scratch, "sm_net")
        shutil.rmtree(nd, ignore_errors=True)
        r = subprocess.run(["xschem", "-q", "-x", "-n", "-s", "-o", nd, "s16_switch_matrix.sch"], cwd=d, env=env,
                           capture_output=True, text=True, timeout=300)     # exit status 10 even on success
        f = os.path.join(nd, "s16_switch_matrix.spice")
        assert os.path.exists(f), (r.returncode, r.stderr[-1500:])
        lines = open(f).read().splitlines()
    finally:
        subprocess.run(["git", "-C", ROOT, "worktree", "remove", "--force", wt], capture_output=True)
    hdr = (f"* s16_switch_matrix: xschem netlist of g2-slot's sheet macros/s16_ctrl/schematic/xschem/s16_switch_matrix.sch at\n"
           f"* {commit} (xschem -n, top subckt uncommented; written by scripts/l2_slot/sm_sheet.py for the slot router's port\n"
           f"* order and the s16_bias_rx it holds, which the layout places beside the block). Not an LVS reference.\n")
    open(OUT, "w").write(hdr + "\n".join(uncomment(lines)) + "\n")
    print(f"wrote {os.path.relpath(OUT, ROOT)} from {commit}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
