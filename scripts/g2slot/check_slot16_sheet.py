"""Netlists macros/slot_16/schematic/xschem/slot_16.sch with xschem and compares it, instance by instance and pin by
pin, with the subckt slot_16 of netlist/source/slot_16.spice (names, cells, nodes, W / L / nf of the NMOS). Prints
MISMATCHES <n>."""
import os, re, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(__file__))
from gen_slot16_sheet import ROOT, read_lines, instances
d = f"{ROOT}/macros/slot_16/schematic/xschem"; out = tempfile.mkdtemp()
env = dict(os.environ, PDK_ROOT=os.environ.get("PDK_ROOT", "/foss/pdks"))
subprocess.run(["xschem", "-n", "-s", "-q", "-x", "--rcfile", f"{d}/xschemrc", "-o", out, f"{d}/slot_16.sch"],
               cwd=d, env=env, capture_output=True, timeout=120)
sch = {}
for l in read_lines(f"{out}/slot_16.spice"):
    t = l.split()
    if t and t[0][0] in "XV" and not l.startswith("*"):
        name = ("X" + t[0][2:]) if t[0].startswith(("XM", "XR")) and len(t[0]) > 2 and t[0][:2] in ("XM", "XR") and not t[0].startswith("XR1") else t[0]
        sch[name] = t
src = {t[0]: t for t in instances(f"{ROOT}/macros/slot_16/netlist/source/slot_16.spice", "slot_16")}
bad = 0
for n, t in src.items():
    s = sch.get(n)
    if s is None:
        print("missing in sheet:", n); bad += 1; continue
    nodes_src = [x for x in t[1:] if "=" not in x]
    nodes_sch = [x for x in s[1:] if "=" not in x]
    if n.startswith("V"):
        nodes_sch = nodes_sch[:2]; nodes_src = nodes_src[:2]
    if nodes_src != nodes_sch:
        print("differs:", n, "\n  src", nodes_src, "\n  sch", nodes_sch); bad += 1
    for k in ("W", "L", "nf", "r_width", "r_length"):
        a = re.search(rf"\b{k}=(\S+)", " ".join(t)); b = re.search(rf"\b{k}=(\S+)", " ".join(s))
        if a and (not b or a.group(1) != b.group(1)):
            print("param differs:", n, k, a.group(1), b and b.group(1)); bad += 1
for n in sch:
    if n not in src:
        print("extra in sheet:", n); bad += 1
print("instances", len(src), "MISMATCHES", bad)
