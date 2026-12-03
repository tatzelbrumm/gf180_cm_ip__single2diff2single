"""(copy of the run script; run from the repository root: python3 docs/migration/g2-slot/results/split/ring_check.py <tree> <outdir>)
Ring / slot current before vs after the split, from the project-top tb_tran sheet of a given tree.
usage: ring_check.py <repo root> <outdir>"""
import os, re, subprocess, sys
root, out = map(os.path.abspath, sys.argv[1:3]); os.makedirs(out, exist_ok=True)
tb = f"{root}/testbenches/xschem"; sch = f"{tb}/gf180_cm_ip__single2diff2single_tb_tran.sch"
env = dict(os.environ, PDK="gf180mcuD", PWD=tb)
for f in os.listdir(out):
    os.remove(os.path.join(out, f))
r = subprocess.run(["xschem", "-n", "-s", "-q", "-x", "--no_x", "--rcfile", f"{tb}/xschemrc", "-o", out, sch], cwd=tb, env=env, capture_output=True, text=True)
net = open(f"{out}/gf180_cm_ip__single2diff2single_tb_tran.spice").read()
assert "IS MISSING" not in net
head, ctl = net.split(".control", 1); ctl, tail = ctl.split(".endc", 1)
meas = """
meas tran i5 avg i(V5) from=60u to=80u
meas tran ir avg i(Vring) from=60u to=80u
meas tran id avg i(Vddd) from=60u to=80u
meas tran i3 avg i(V3) from=60u to=80u
let tot = -(i5+ir)*1e6
echo RESULT_ON I_vdd_5v0 $&i5 I_ring $&ir I_vddd $&id I_vdd_3v3 $&i3 slot5V+ring_uA $&tot
"""
on = head + ".control\ntran 0.1u 80u 0 0.2u\n" + meas + ".endc" + tail
def run(name, deck):
    p = f"{out}/{name}.spice"; open(p, "w").write(deck)
    o = subprocess.run(["ngspice", "-b", p], cwd=out, env=env, capture_output=True, text=True, timeout=3000).stdout
    print("\n".join(l for l in o.split("\n") if l.startswith("RESULT") or "rror" in l)[:3000])
run("on", on)
# slot supplies off (vdd_5v0, vdd_3v3 = 0 V, enable = 0), ring 5.5 V, vddd 3.3 V, input at 0.591 V DC
for mode, v5line in (("shorted", "V5 vdd_5v0 GND 0"), ("floating", "V5 vdd_5v0 GND 0\nRflt5 vdd_5v0 GND 1e6")):
    d = re.sub(r"^V5 vdd_5v0 GND \{v5\}", v5line, head, flags=re.M)
    if mode == "floating":
        d = d.replace("V5 vdd_5v0 GND 0\nRflt5", "V5 vdd_5v0 v5m 0\nRflt5").replace("Rflt5 vdd_5v0 GND 1e6", "Rflt5 v5m GND 1e6")
    d = re.sub(r"^V3 vdd_3v3 GND \{v3\}", "V3 vdd_3v3 GND 0", d, flags=re.M)
    d = re.sub(r"^Ven enable GND \{v3\}", "Ven enable GND 0", d, flags=re.M)
    d = re.sub(r"\.param vring=3\.3", ".param vring=5.5", d)
    d = re.sub(r"^(Vin .*)$", r"\1", d, flags=re.M)
    nodes = [n for n in ("x1.s16_an_0_vbp", "x1.s16_an_0_x", "x1.s16_an_0_y", "x1.xp0.vbp", "x1.xp0.x", "x1.xp0.y", "x1.s16_an_0_outp", "vdd_5v0")
             if re.search(r"\b" + re.escape(n.split(".")[-1]) + r"\b", net)]
    pr = "\n".join(f"print v({n})" for n in nodes)
    c = f".control\nop\nlet ir=-i(Vring)*1e6\nlet i5=-i(V5)*1e6\necho RESULT_OFF_{mode} I_ring_uA $&ir I_vdd_5v0_uA $&i5\n{pr}\n.endc"
    p = f"{out}/off_{mode}.spice"; open(p, "w").write(d + c + tail)
    o = subprocess.run(["ngspice", "-b", p], cwd=out, env=env, capture_output=True, text=True, timeout=3000).stdout
    print("\n".join(l for l in o.split("\n") if l.startswith("RESULT") or " = " in l or "rror" in l)[:3000])
