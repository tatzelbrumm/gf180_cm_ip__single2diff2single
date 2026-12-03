"""Netlists macros/slot_16/schematic/xschem/s16_ctrl.sch (hierarchically) with xschem and compares every instance of
s16_ctrl, s16_mode and s16_ls5 with macros/s16_ctrl/netlist/source/s16_ctrl.spice: names, cells, nodes in order.
Prints MISMATCHES <n>."""
import os, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(__file__))
from gen_slot16_sheet import ROOT, read_lines, instances
NET = f"{ROOT}/macros/s16_ctrl/netlist/source/s16_ctrl.spice"
d = f"{ROOT}/macros/s16_ctrl/schematic/xschem"; out = tempfile.mkdtemp()
env = dict(os.environ, PDK_ROOT=os.environ.get("PDK_ROOT", "/foss/pdks"), PDK="gf180mcuD")
r = subprocess.run(["xschem", "-n", "-s", "-q", "-x", "--rcfile", f"{ROOT}/macros/slot_16/schematic/xschem/xschemrc", "-o", out, f"{d}/s16_ctrl.sch"],
                   cwd=d, env=env, capture_output=True, text=True, timeout=120)
lines = read_lines(f"{out}/s16_ctrl.spice")
blocks, cur = {"s16_ctrl": {}}, "s16_ctrl"
for l in lines:
    t = l.split()
    if not t or t[0].startswith("*"):
        continue
    if t[0].lower() == ".subckt":
        cur = t[1]; blocks.setdefault(cur, {})
    elif t[0].lower() == ".ends":
        cur = "s16_ctrl"
    elif t[0][0] in "XV":
        blocks.setdefault(cur, {})[t[0]] = [x for x in t[1:] if "=" not in x]
bad = n = 0
for cell in ("s16_ctrl", "s16_mode", "s16_ls5"):
    sch = blocks.get(cell, {})
    for t in instances(NET, cell):
        n += 1; src = [x for x in t[1:] if "=" not in x]; s = sch.get(t[0])
        if t[0].startswith("V"):
            src, s = src[:2], (s or [])[:2]
        if s != src:
            print(cell, t[0], "\n  src", src, "\n  sch", s); bad += 1
    extra = set(sch) - {t[0] for t in instances(NET, cell)}
    for e in extra:
        print(cell, "extra in sheet:", e); bad += 1
print("instances", n, "MISMATCHES", bad)
if bad and r.stderr:
    print(r.stderr[-800:])
