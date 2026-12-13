"""Criterion 2 of the common rules: the voltage every device sees (|V_GS|, |V_GD|, |V_DS|, |V_BS|; resistor and capacitor
terminals) in slot_16 at the end of a slot_modes transient. The deck writes the last time point to an ascii raw file;
the netlists are flattened here to ngspice's hierarchical node names (xs.xr.xc.gh, ...).
Usage: devv.py <ring> <corner> <temp> <case,...> [--raws=<case>=<raw>,...]   (each run's raw path goes to stderr)"""
import sys, os, re, json, tempfile, subprocess
sys.path.insert(0, os.path.dirname(__file__))
import slot_modes
ROOT = slot_modes.ROOT
FILES = [f"{ROOT}/macros/{m}/netlist/source/{m}.spice" for m in
         ["oa_core_pd", "bg_core_pd", "bias_dist_pd", "pad_ref_rb", "bypass_cap", "s16_ctrl", "slot_16"]]
FILES.append(f"{ROOT}/macros/slot_16/netlist/standins/glue_cells.spice")
# the PDK standard cells of the control logic (gf180mcu_as_sc_mcu7t3v3, on vdd_3v3; 2026-12-03: were not opened before)
FILES.append(slot_modes.AS)
# slot_16's s2d_slot (input pad split, 2026-12-03)
FILES += [f"{ROOT}/macros/gf180mcu_IOPadSingle2Diff/netlist/source/{f}.spice" for f in ("s2d_units", "s2d_pd", "s2d_slot")]
# slot_16's d2s_slot (output pad split, 2026-12-03)
FILES += [f"{ROOT}/macros/gf180mcu_IOPadDiff2Single/netlist/source/{f}.spice" for f in ("units", "bias_tree_pd", "d2s_slot")]
FILES.append(f"{ROOT}/macros/gf180mcu_IOPadDiff2Single/netlist/source/gf180mcu_IOPadDiff2Single.spice")   # en_delay

def parse():
    subs = {}
    cur = None
    for f in FILES:
        lines = []
        for l in open(f):
            l = l.rstrip("\n")
            if l.startswith("+") and lines:
                lines[-1] += " " + l[1:]
            else:
                lines.append(l)
        for l in lines:
            # quoted parameter expressions (ad='int((nf+1)/2) * W/nf * 0.18u') contain blanks; before 2026-12-03 their
            # pieces were read as nodes, so the glue cells' transistors (level_shift_5v, hv_inv_1, xgate) were skipped
            t = re.sub(r"'[^']*'", "''", l).split()
            if not t or t[0].startswith("*"):
                continue
            if t[0].lower() == ".subckt":
                cur = t[1]; subs[cur] = {"ports": [x for x in t[2:] if "=" not in x], "inst": []}
            elif t[0].lower() == ".ends":
                cur = None
            elif cur and t[0][0] in "XxVvRrCcBbSs":
                nodes = [x for x in t[1:] if "=" not in x and not x.startswith("{")]
                subs[cur]["inst"].append((t[0], nodes))
    return subs

DEV = ("nfet_", "pfet_", "ppolyf", "cap_", "pnp_")

def flatten(subs, name, prefix, portmap, out):
    for inst, nodes in subs[name]["inst"]:
        if inst[0] in "Xx":
            cell = nodes[-1]; conns = nodes[:-1]
            m = lambda n: portmap.get(n, f"{prefix}{n}")
            if cell.startswith(DEV):
                out.append((f"{prefix}{inst}".lower(), cell, [m(n).lower() for n in conns]))
            elif cell in subs:
                sub = subs[cell]
                pm = {p: m(c) for p, c in zip(sub["ports"], conns)}
                flatten(subs, cell, f"{prefix}{inst}.".lower(), pm, out)

def run(case, ring, corner, temp):
    d = slot_modes.deck(case, ring, corner, temp)
    tmp = tempfile.mkdtemp()
    raw = os.path.join(tmp, "o.raw")
    # the raw is written right after the transient: the deck's meas results are named like nodes (outp, outn, bus0, bus1,
    # vinp, vinn, ...) and replace those node vectors once measured (2026-12-03: they were missing from the raw before)
    d = d.replace(".control\n", f".control\nset filetype=ascii\n", 1)
    # rshunt 1e9 here (not 1e12 as in slot_modes): s2d_en's keeper midpoint kpm sits between two off 25 um NMOS without
    # junction areas (no ad / as / pd / ps), so it is held by gmin only; without KLU it drifted to 139 V (2026-12-03).
    # 1 nA per volt pins such nodes and changes no driven node measurably.
    d = d.replace(".option rshunt=1e12", ".option rshunt=1e9")
    d = re.sub(r"^(tran [^\n]*\n)", lambda m: m.group(1) + f"linearize\nwrite {raw}\n", d, count=1, flags=re.M)
    p = os.path.join(tmp, "d.spice"); open(p, "w").write(d)
    subprocess.run(["ngspice", "-b", p], capture_output=True, text=True, cwd=tmp, timeout=int(os.environ.get("G2_TIMEOUT", "3000")))
    print(f"# {case}: raw {raw}", file=sys.stderr)
    return read_raw(raw)

def read_raw(raw):
    txt = open(raw).read()
    names = re.findall(r"^\s*\d+\s+(\S+)\s+\S+$", txt.split("Values:")[0], re.M)
    vals = txt.split("Values:")[-1].split()
    n = len(names)
    # blocks: index then n values; take the last block
    last = vals[-n:]
    v = {}
    for nm, x in zip(names, last):
        m = re.fullmatch(r"v\((.*)\)", nm)
        key = (m.group(1) if m else nm).lower()
        try: v[key] = float(x.split(",")[0])
        except ValueError: pass
    return v

TOP = {"vdd_3v3": "v3", "vss_3v3": "0", "vdd_5v0": "v5", "vss_5v0": "0", "enable": "enable"}

if __name__ == "__main__":
    ring, corner, temp = float(sys.argv[1]), sys.argv[2], int(sys.argv[3])
    cases = sys.argv[4].split(",")
    # --raws=case=path,...: evaluate raws of an earlier run of this script (same deck) instead of simulating again
    raws = dict(x.split("=", 1) for x in sys.argv[5][len("--raws="):].split(",")) if len(sys.argv) > 5 else {}
    subs = parse()
    ports = subs["slot_16"]["ports"]
    conns = ("v3 0 v5 0 enable d0 d1 d2 d3 d4 d5 d6 bus0 bus1 vcm_n vref_n outp outn vcm_s vref_s vbp0 x0 y0 en_hvd1 "
             "vfb1 vabp1 a1 vcn21 b1 vabn1 " + " ".join(f"do{k}" for k in range(12))).split()
    devs = []
    flatten(subs, "slot_16", "xs.", dict(zip(ports, conns)), devs)
    report = []
    for case in cases:
        v = read_raw(raws[case]) if case in raws else run(case, ring, corner, temp)
        g = lambda n: 0.0 if n == "0" else v.get(n, float("nan"))
        worst = []
        for inst, cell, nd in devs:
            if cell.startswith(("nfet", "pfet")):
                d_, g_, s_, b_ = (g(x) for x in nd[:4])
                q = dict(vgs=abs(g_ - s_), vgd=abs(g_ - d_), vds=abs(d_ - s_), vbs=abs(b_ - s_), vbd=abs(b_ - d_))
            else:
                q = dict(v12=abs(g(nd[0]) - g(nd[1])))
            # a device with any terminal voltage missing counts as without node data (max() would skip a NaN silently)
            worst.append((float("nan") if any(x != x for x in q.values()) else max(q.values()), inst, cell, q))
        worst.sort(key=lambda w: -w[0] if w[0] == w[0] else 0)
        nanc = sum(1 for w in worst if w[0] != w[0])
        report.append(f"## {case}, ring {ring} V, {corner}, {temp} C: {len(devs)} devices ({nanc} without node data"
                      + (": " + " ".join(w[1] for w in worst if w[0] != w[0]) if nanc else "") + ")")
        for w in worst[:12]:
            report.append(f"  {w[0]:.3f} V  {w[1]}  {w[2]}  " + " ".join(f"{k}={x:.2f}" for k, x in w[3].items()))
    print("\n".join(report))
