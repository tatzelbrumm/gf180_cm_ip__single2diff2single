#!/usr/bin/env python3
"""Run the block testbench vref_s2d_rb_tb.sch (g2-slot). Options: --corners typ|all (default typ), --dut <netlist.spice>
(replace the block by another netlist, e.g. the extracted layout: same subckt name `vref_s2d_rb` and port order), --jobs N.
Results: results/vref_s2d_rb_tb_<corners>.md / .json next to this script."""
import os, sys
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, "../../../../scripts/g2slot"))
import block_tb
a = sys.argv[1:]
opt = lambda k, d: a[a.index(k) + 1] if k in a else d
rows = block_tb.run("vref_s2d_rb", opt("--corners", "typ"), opt("--dut", None), int(opt("--jobs", "4")))
for r in rows:
    print(("pass" if r["passed"] else "FAIL").ljust(5), r["chk"]["kind"], r["chk"]["id"], r["chk"]["what"])
sys.exit(0 if all(r["passed"] or r["chk"].get("known") or r["chk"]["kind"] == "R" for r in rows) else 1)
