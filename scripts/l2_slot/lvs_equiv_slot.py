#!/usr/bin/env python3
"""Equivalence of this session's LVS references with the design's netlists (session l2-slot, coordinator 2026-12-02 09:20;
method of l2-input-pad's lvs_equiv.py).

  slot:  macros/slot_16/netlist/lvs/slot_16.cdl (written by slot16_top.py, the reference the layout's LVS matches)
         against migration's macros/slot_16/netlist/source/slot_16.spice with g2-slot's block netlists
         (oa_core_pd, bg_core_pd, bias_dist_pd, pad_ref_rb, s16_ctrl) and the glue cells' CDL expanded
  ctrl:  macros/s16_ctrl/netlist/lvs/s16_ctrl.cdl (written by s16_ctrl.py) against migration's s16_ctrl.spice + glue CDL

Both sides are flattened to devices. The same mechanical reductions are applied to both, every one is listed:
  0. 0 V voltage sources (the netlists' same-net joins Vse* / Vsv* / Vsr* / Vbg5*) are shorts: their nets merge; a net
     that joins several ports keeps the alphabetically first port name; the substrate join vss_3v3 = vss_5v0 (one
     p-substrate under every NMOS, see SUMMARY) is applied to both sides; wrapper pin names "dig_in[0]" -> "dig_in0";
     ports without any device on a side are dropped (listed)
  1. dummies: a MOS with drain = source, a resistor or capacitor with both ends on one net; and off devices: a MOS
     whose gate, bulk and one diffusion are one net (V_GS = 0: no channel current; the drawn dummies of
     docs/migration/l2-slot/BACKANNOTATION.md 1, e.g. DOAP0, that g2-slot's netlist does not carry yet)
  2. series resistors of one type and width through a node only they touch and that is no port: merged (lengths add)
  3. parallel MOS of one type, L and nets: merged (W adds); finger counts (nf) are layout choices and not compared
netgen (PDK setup) compares the two reduced netlists: topology, W / L, resistor and capacitor sizes.

    python3 scripts/l2_slot/lvs_equiv_slot.py slot|ctrl [--rev origin/migration] [--ref <wrong.cdl> --out <dir>]
        slot only: [--lvsdb <layout LVS database>] [--joined a=b,c=d (another JOINED table, negative tests)]
  slot also compares the pins joined to one net: the source's 0 V joins, the reference's JOINED table and the
  layout's merged pins (a pin join carries no device, so the device comparison alone cannot see it)
writes macros/slot_16/verification/lvs_equiv/<case>/{ref_reduced,src_reduced}.spice, equiv.out, report.txt;
last line "EQUIV: MATCH" or "EQUIV: MISMATCH"
"""
import collections
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
GLUE = [f"macros/glue/{c}/netlist/schematic/{c}_klayout.cdl" for c in
        ("std_inv_2", "std_nand2_2", "std_nor2_2", "ls_up_fs", "level_shift_5v", "xgate", "hv_inv_1")]
CASES = {
    "slot": dict(top="slot_16", ref="macros/slot_16/netlist/lvs/slot_16.cdl",
                 src=["macros/slot_16/netlist/source/slot_16.spice"]
                 + [f"macros/{b}/netlist/source/{b}.spice" for b in ("oa_core_pd", "bg_core_pd", "bias_dist_pd",
                                                                      "pad_ref_rb", "s16_ctrl")] + GLUE),
    "ctrl": dict(top="s16_ctrl", ref="macros/s16_ctrl/netlist/lvs/s16_ctrl.cdl",
                 src=["macros/s16_ctrl/netlist/source/s16_ctrl.spice"] + GLUE),
}
JOIN = {"vss_3v3": "vss_5v0"}           # substrate join, both sides
MOS = ("nfet_06v0", "pfet_06v0", "nfet_03v3", "pfet_03v3", "nfet_05v0", "pfet_05v0")
RES = ("ppolyf_u_1k_6p0", "ppolyf_u_1k")
CAP = ("cap_nmos_06v0_b", "cap_nmos_06v0")
SUF = {"f": 1e-15, "p": 1e-12, "n": 1e-9, "u": 1e-6, "m": 1e-3, "k": 1e3, "meg": 1e6, "": 1.0}


PARAMS = {}                               # .param values in scope while flattening (subcircuit-local first)


def num(v):
    v = str(v).strip().strip("'")
    if v.startswith("{") and v.endswith("}"):       # expression with .param names, e.g. {8*wpu}
        e = re.sub(r"(?<![A-Za-z_])([0-9.]+(?:[eE][-+]?[0-9]+)?)(meg|[fpnumk])(?![A-Za-z_])",
                   lambda m: repr(float(m.group(1)) * SUF[m.group(2).lower()]), v[1:-1])
        return float(eval(e, {"__builtins__": {}}, dict(PARAMS)))
    m = re.match(r"^([-+0-9.eE]+)(meg|[fpnumk]?)", v.lower())
    if not m:
        return float(PARAMS[v])
    return float(m.group(1)) * SUF[m.group(2)]


def parse(text):
    lines = []
    for l in text.splitlines():
        if l.startswith("+") and lines:
            lines[-1] += " " + l[1:]
        elif l.strip() and not l.lstrip().startswith("*"):
            lines.append(l.strip())
    subs, cur = {}, None
    for l in lines:
        t = l.split()
        if t[0].lower() == ".subckt":
            cur = t[1]
            subs[cur] = ([p for p in t[2:] if "=" not in p], [])
        elif t[0].lower().startswith(".ends"):
            cur = None
        elif cur is not None:
            subs[cur][1].append(l)
    return subs


def flatten(subs, cell, conn, path, devs, shorts):
    ports, body = subs[cell]
    m = dict(zip(ports, conn))
    saved = dict(PARAMS)
    for l in body:                                   # .param lines of this subcircuit first
        if l.lower().startswith(".param"):
            for k, v in (x.split("=", 1) for x in l.split()[1:] if "=" in x):
                PARAMS[k] = num(v)
    for l in body:
        if l.startswith("."):
            continue
        t = l.split()
        name, pos = t[0], [x for x in t[1:] if "=" not in x]
        kv = {k.lower(): v for k, v in (x.split("=", 1) for x in t[1:] if "=" in x)}
        net = lambda n: m.get(n, f"{path}{n}")      # noqa: E731
        c = name[0].upper()
        if c == "X" and pos[-1] in subs:
            flatten(subs, pos[-1], [net(n) for n in pos[:-1]], f"{path}{name}/", devs, shorts)
            continue
        if c == "V":
            if num(pos[2] if len(pos) > 2 else "0") != 0.0:
                raise SystemExit(f"non-zero source: {l}")
            shorts.append((net(pos[0]), net(pos[1]), f"{path}{name}"))
            continue
        model = next((x for x in pos if x.lower() in MOS + RES + CAP or x.lower().startswith("pnp")), None)
        if model is None:
            raise SystemExit(f"unhandled element: {l}")
        nets = [net(n) for n in pos[:pos.index(model)]]
        model = model.lower()
        if model in MOS:
            mul = num(kv.get("m", "1"))
            p = dict(w=num(kv["w"]) * mul, l=num(kv["l"]))
        elif model in RES:
            p = dict(w=num(kv.get("r_width", kv.get("w"))), l=num(kv.get("r_length", kv.get("l"))))
            nets = nets[:2]                          # the body terminal is the substrate on both sides
        elif model in CAP:
            p = dict(w=num(kv.get("c_width", kv.get("w"))), l=num(kv.get("c_length", kv.get("l"))))
        else:
            p = dict(m=num(kv.get("m", "1")))
        devs.append([model, nets, p, f"{path}{name}"])
    PARAMS.clear()
    PARAMS.update(saved)


def norm_port(n):
    return re.sub(r"\[(\d+)\]$", r"\1", n)


def reduce(devs, shorts, ports, side, log, both=()):
    # 0. shorts and joins
    parent = {}

    def find(a):
        while parent.get(a, a) != a:
            a = parent[a]
        return a
    for a, b, nm in shorts:
        a, b = norm_port(a), norm_port(b)
        parent[find(a)] = find(b)
        log.append(f"{side}: 0 V join {nm}: {a} = {b}")
    for a, b in JOIN.items():
        parent[find(a)] = find(b)
    ports = [norm_port(p) for p in ports]
    for d in devs:
        d[1] = [norm_port(n) for n in d[1]]
    cls = collections.defaultdict(list)
    for n in set([x for d in devs for x in d[1]] + ports + list(JOIN) + list(JOIN.values())):
        cls[find(n)].append(n)
    name = {}
    for root, mem in cls.items():
        # the kept name: a port name both sides have, else the alphabetically first port name (cosmetic only)
        pm = sorted(p for p in mem if p in ports or p in JOIN.values())
        pm = [p for p in pm if p not in JOIN] or pm
        pm = [p for p in pm if p in both] or pm
        rep = pm[0] if pm else root
        for n in mem:
            name[n] = rep
    for d in devs:
        d[1] = [name.get(n, n) for n in d[1]]
    joins = [frozenset(p for p in mem if p in ports and p not in JOIN and p not in JOIN.values())
             for mem in cls.values()]
    joins = set(j for j in joins if len(j) > 1)            # port names one net joins (besides the substrate join)
    ports = list(dict.fromkeys(name.get(p, p) for p in ports))
    # 1. dummies
    keep = []
    for d in devs:
        t, nets, p, nm = d
        if (t in MOS and nets[0] == nets[2]) or (t in RES + CAP and nets[0] == nets[1]):
            log.append(f"{side}: dummy {t} {nm} ({' '.join(nets)})")
            continue
        if t in MOS and nets[1] == nets[3] and nets[1] in (nets[0], nets[2]):
            log.append(f"{side}: off device (gate = bulk = one diffusion, V_GS = 0) {t} {nm} ({' '.join(nets)})")
            continue
        keep.append(d)
    devs = keep
    # 2. series resistors through an internal node of degree 2
    portset = set(ports)
    changed = True
    while changed:
        changed = False
        deg = collections.Counter(n for d in devs for n in d[1])
        for i, a in enumerate(devs):
            if a[0] not in RES:
                continue
            for j in range(i + 1, len(devs)):
                b = devs[j]
                if b[0] != a[0] or abs(a[2]["w"] - b[2]["w"]) > 1e-9:
                    continue
                com = [c for c in set(a[1]) & set(b[1]) if deg[c] == 2 and c not in portset]
                if not com:
                    continue
                c = com[0]
                x = a[1][0] if a[1][1] == c else a[1][1]
                y = b[1][0] if b[1][1] == c else b[1][1]
                devs[i] = [a[0], [x, y], dict(w=a[2]["w"], l=a[2]["l"] + b[2]["l"]), a[3] + "+" + b[3]]
                del devs[j]
                changed = True
                break
            if changed:
                break
    # 3. parallel MOS
    groups = collections.OrderedDict()
    for d in devs:
        t, nets, p, nm = d
        if t in MOS:
            key = (t, frozenset([nets[0], nets[2]]), nets[1], nets[3], round(p["l"], 12))
        elif t in RES or t in CAP:
            key = (id(d),)
        else:                                        # bipolars: parallel devices of one type and nets add up (m)
            key = (t, tuple(nets))
        groups.setdefault(key, []).append(d)
    out = []
    for g in groups.values():
        d = list(g[0])
        if len(g) > 1 and d[0] in MOS:
            d[2] = dict(d[2], w=sum(x[2]["w"] for x in g))
            log.append(f"{side}: merged {len(g)} parallel {d[0]} ({' '.join(d[1])})")
        elif len(g) > 1:
            d[2] = dict(d[2], m=sum(x[2]["m"] for x in g))
            log.append(f"{side}: merged {len(g)} parallel {d[0]} ({' '.join(d[1])})")
        out.append(d)
    used = set(n for d in out for n in d[1])
    for p in [p for p in ports if p not in used]:
        log.append(f"{side}: port {p} has no device, dropped")
    return out, [p for p in ports if p in used], joins


def write(devs, ports, top, fn):
    with open(fn, "w") as f:
        f.write(f".subckt {top} {' '.join(ports)}\n")
        for k, (t, nets, p, nm) in enumerate(devs):
            nets = [re.sub(r"[/\[\]]", "_", n) for n in nets]
            if t in MOS:
                f.write(f"X{k} {' '.join(nets)} {t} w={p['w']:.6g} l={p['l']:.6g}\n")
            elif t in RES:
                f.write(f"X{k} {' '.join(nets)} {t} r_width={p['w']:.6g} r_length={p['l']:.6g}\n")
            elif t in CAP:
                f.write(f"X{k} {' '.join(nets)} {t} c_width={p['w']:.6g} c_length={p['l']:.6g}\n")
            else:
                f.write(f"X{k} {' '.join(nets)} {t} m={p['m']:.6g}\n")
        f.write(f".ends {top}\n")


def main():
    a = sys.argv[1:]
    case = CASES[a[0]]
    rev = a[a.index("--rev") + 1] if "--rev" in a else "origin/migration"
    ref = os.path.join(ROOT, a[a.index("--ref") + 1]) if "--ref" in a else os.path.join(ROOT, case["ref"])
    out = (os.path.join(ROOT, a[a.index("--out") + 1]) if "--out" in a else
           os.path.join(ROOT, "macros", "slot_16", "verification", "lvs_equiv", a[0]))
    os.makedirs(out, exist_ok=True)
    git = lambda f: subprocess.run(["git", "show", f"{rev}:{f}"], cwd=ROOT, capture_output=True, text=True,   # noqa
                                   check=True).stdout
    src = "\n".join(git(f) for f in case["src"])
    top = case["top"]
    log = [f"reference: {os.path.relpath(ref, ROOT)}", f"source: {', '.join(case['src'])} at {rev} "
           f"({subprocess.run(['git', 'rev-parse', '--short', rev], cwd=ROOT, capture_output=True, text=True).stdout.strip()})"]
    parsed = {side: parse(text) for side, text in (("ref", open(ref).read()), ("src", src))}
    joins = {}
    both = set(norm_port(p) for p in parsed["ref"][top][0]) & set(norm_port(p) for p in parsed["src"][top][0])
    for side, subs in parsed.items():
        devs, shorts = [], []
        flatten(subs, top, subs[top][0], "", devs, shorts)
        n0 = len(devs)
        devs, ports, joins[side] = reduce(devs, shorts, subs[top][0], side, log, both)
        log.append(f"{side}: {n0} devices flat, {len(devs)} after reduction, {len(ports)} ports; by type "
                   f"{dict(collections.Counter(d[0] for d in devs))}")
        write(devs, ports, top, os.path.join(out, f"{side}_reduced.spice"))
    setup = os.path.join(os.environ.get("PDK_ROOT", "/foss/pdks"), "gf180mcuD", "libs.tech", "netgen",
                         "gf180mcuD_setup.tcl")
    r = subprocess.run(["netgen", "-batch", "lvs", f"{out}/ref_reduced.spice {top}", f"{out}/src_reduced.spice {top}",
                        setup, f"{out}/equiv.out"], cwd=out, capture_output=True, text=True)
    open(os.path.join(out, "netgen.log"), "w").write(r.stdout + r.stderr)
    rep = open(os.path.join(out, "equiv.out")).read()
    ok = "Circuits match uniquely" in rep and "Property errors were found" not in rep and \
        "Netlists do not match" not in rep
    log.append("netgen: " + "; ".join(l.strip() for l in rep.splitlines()
                                      if "Final result" in l or "Circuits match" in l or "do not match" in l)[-300:])
    if a[0] == "slot":
        # pins joined to one net: the source's 0 V joins, the reference's JOINED table (slot16_top.py, which names one
        # pin per joined net), and the layout's merged pins (the LVS database) must be the same classes
        sys.path.insert(0, HERE)
        import slot16_top
        jt = dict(slot16_top.JOINED)
        if "--joined" in a:                       # negative test: another table
            jt = dict(x.split("=") for x in a[a.index("--joined") + 1].split(","))
        cl = collections.defaultdict(set)
        for k, v in jt.items():
            if k not in JOIN:
                cl[v] |= {k, v}
        tab = set(frozenset(norm_port(x) for x in c) for c in cl.values())
        lvsdb = os.path.join(ROOT, a[a.index("--lvsdb") + 1]) if "--lvsdb" in a else \
            os.path.join(ROOT, "macros/slot_16/verification/lvs_slot_16/slot_16.lvsdb")
        import klayout.db as kdb
        lv = kdb.LayoutVsSchematic()
        lv.read(lvsdb)
        lay = set()
        for c in lv.netlist().each_circuit_top_down():
            for pn in c.each_pin():
                nms = set(norm_port(x) for x in pn.name().split(",")) - set(JOIN) - set(JOIN.values())
                if len(nms) > 1:
                    lay.add(frozenset(nms))
            break
        fmt = lambda S: sorted(sorted(x) for x in S)    # noqa: E731
        log.append(f"joined pins, source (0 V joins): {fmt(joins['src'])}")
        log.append(f"joined pins, reference table JOINED: {fmt(tab)}")
        log.append(f"joined pins, layout ({os.path.relpath(lvsdb, ROOT)}): {fmt(lay)}")
        jok = joins["src"] == tab == lay
        log.append("joined pins: " + ("SAME" if jok else "DIFFERENT"))
        ok = ok and jok
    log.append("EQUIV: MATCH" if ok else "EQUIV: MISMATCH")
    open(os.path.join(out, "report.txt"), "w").write("\n".join(log) + "\n")
    print("\n".join(l for l in log if not l.startswith(("ref: dummy", "src: dummy", "ref: merged", "src: merged",
                                                         "ref: 0 V", "src: 0 V"))))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
