#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Equivalence check: the layout's LVS reference (netlist/lvs/gf180mcu_IOPadSingle2Diff_lvs.spice, written by
write_lvs_netlist.py from the primitives' netlists) against the design's source netlist (g2-input-pad's back-annotated
netlist/source/*.spice + the pad netlist). Session l2-input-pad, 2026-12-02 (coordinator's check).

Both netlists are flattened to devices on top-level nets. The same mechanical reductions are applied to both sides,
and every removed device is listed:
  1. dummies: a MOS whose drain and source are one net (no channel current), or a resistor whose two ends are one net;
  2. series resistors of one type and width through a node that only they touch: merged (lengths add);
  3. parallel devices of one type, L and nets: merged (W and nf add).
Known difference, reported and not reduced: the source's `Rsub DVSS VSS 1`, a simulation element; DVSS and VSS are
separate nets in the layout. It is dropped from the source for the comparison and listed.
netgen (PDK pad setup) then compares the two reduced flat netlists (topology and W / L / nf).

usage: lvs_equiv.py                             (source netlists of the working tree)
       lvs_equiv.py --rev origin/migration       (source netlists as on that git revision)
       lvs_equiv.py --rev <r> --ref <wrong.spice> --out <dir>   (negative test with a deliberately wrong reference)
       lvs_equiv.py --top s2d_slot --rev <r> --ref netlist/lvs/s2d_slot_lvs.spice --out <dir>   (slot part of the split)
writes verification/gf180mcu_IOPadSingle2Diff/lvs_equiv/{ref_reduced,src_reduced}.spice, equiv.out, report.txt;
last line: "EQUIV: MATCH" or "EQUIV: MISMATCH"
"""
import collections
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
MAC = "macros/gf180mcu_IOPadSingle2Diff"
REF = os.path.join(ROOT, MAC, "netlist/lvs/gf180mcu_IOPadSingle2Diff_lvs.spice")
SRC_FILES = [f"{MAC}/netlist/source/{f}.spice" for f in
             ("gf180mcu_IOPadSingle2Diff", "s2d_units", "s2d_mpdda", "s2d_pd", "s2d_pad_in")] + \
            ["macros/gf180_cm_io/netlist/schematic/gf180_cm_io__asig_in.spice"]
SLOT_FILES = [f"{MAC}/netlist/source/{f}.spice" for f in ("s2d_slot", "s2d_units", "s2d_pd")]
OUT = os.path.join(ROOT, MAC, "verification/gf180mcu_IOPadSingle2Diff/lvs_equiv")
SETUP = os.path.join(ROOT, "macros/gf180_cm_io/scripts/netgen_setup_pads.tcl")
TOP = "gf180mcu_IOPadSingle2Diff"
PAD = "gf180_cm_io__asig_in"          # kept as a black box on both sides (same netlist file)
MOS = ("nfet_06v0", "pfet_06v0")
RES = ("ppolyf_u_1k_6p0", "ppolyf_u_1k")
SUFFIX = {"f": 1e-15, "p": 1e-12, "n": 1e-9, "u": 1e-6, "m": 1e-3, "k": 1e3, "meg": 1e6, "": 1.0}


def num(v):
    m = re.match(r"^([-+0-9.eE]+)(meg|[fpnumk]?)", v.strip().strip("'").lower())
    return float(m.group(1)) * SUFFIX[m.group(2)] if m else None


def parse(text):
    """{subckt: (ports, [lines])}; continuation lines joined, comments dropped."""
    lines = []
    for l in text.splitlines():
        if l.startswith("+") and lines:
            lines[-1] += " " + l[1:]
        elif l.strip() and not l.startswith("*"):
            lines.append(l.strip())
    subs, cur = {}, None
    for l in lines:
        t = l.split()
        if t[0].lower() == ".subckt":
            cur = t[1]
            subs[cur] = ([p for p in t[2:] if "=" not in p], [])
        elif t[0].lower() == ".ends":
            cur = None
        elif cur is not None:
            subs[cur][1].append(l)
    return subs


def flatten(subs, cell, conn, path, out):
    ports, body = subs[cell]
    m = dict(zip(ports, conn))
    for l in body:
        t = l.split()
        name = t[0]
        pos = [x for x in t[1:] if "=" not in x]
        kv = dict(x.split("=", 1) for x in t[1:] if "=" in x)
        net = lambda n: m.get(n, f"{path}{n}")
        if name[0] in "Xx":
            sub = pos[-1]
            nets = [net(n) for n in pos[:-1]]
            if sub in subs and sub != PAD:
                flatten(subs, sub, nets, f"{path}{name}/", out)
            else:
                out.append((sub, nets, {k.lower(): v for k, v in kv.items()}, f"{path}{name}"))
        elif name[0] in "Rr":
            nets = [net(n) for n in pos[:2]]
            out.append(("r", nets, {"value": pos[2] if len(pos) > 2 else "0"}, f"{path}{name}"))
        else:
            raise SystemExit(f"unhandled element: {l}")


def reduce(devs, side, log):
    # 1. dummies
    keep = []
    for d in devs:
        typ, nets, kv, name = d
        if typ in MOS and nets[0] == nets[2]:
            log.append(f"{side}: dummy MOS {name} ({typ} D=S={nets[0]} G={nets[1]} W={kv.get('w')} L={kv.get('l')})")
            continue
        if typ in RES + ("r",) and nets[0] == nets[1]:
            log.append(f"{side}: dummy resistor {name} ({typ} both ends {nets[0]})")
            continue
        keep.append(d)
    devs = keep
    # 2. series resistors
    changed = True
    while changed:
        changed = False
        deg = collections.Counter(n for t, nets, kv, nm in devs for n in (nets if t in RES else nets[:4]))
        for i, (t, nets, kv, nm) in enumerate(devs):
            if t not in RES:
                continue
            for j in range(i + 1, len(devs)):
                t2, n2, kv2, nm2 = devs[j]
                if t2 != t or kv.get("r_width") != kv2.get("r_width"):
                    continue
                common = set(nets[:2]) & set(n2[:2])
                common = [c for c in common if deg[c] == 2 and "/" in c]
                if not common:
                    continue
                c = common[0]
                a = nets[0] if nets[1] == c else nets[1]
                b = n2[0] if n2[1] == c else n2[1]
                L = num(kv["r_length"]) + num(kv2["r_length"])
                kvn = dict(kv)
                kvn["r_length"] = f"{L:.6g}"
                devs[i] = (t, [a, b] + nets[2:], kvn, nm + "+" + nm2)
                del devs[j]
                changed = True
                break
            if changed:
                break
    # 3. parallel devices
    groups = collections.OrderedDict()
    for t, nets, kv, nm in devs:
        if t in MOS:
            key = (t, frozenset([nets[0], nets[2]]), nets[1], nets[3], kv.get("l"))
        elif t in RES:
            key = (t, frozenset(nets[:2]), tuple(nets[2:]), kv.get("r_width"), kv.get("r_length"))
        else:
            key = (t, tuple(nets), nm)
        groups.setdefault(key, []).append((t, nets, kv, nm))
    out = []
    for key, g in groups.items():
        t, nets, kv, nm = g[0]
        if len(g) > 1 and t in MOS:
            w = sum(num(x[2]["w"]) for x in g)          # W is the total width of a device (nf fingers)
            nf = sum(int(x[2].get("nf", "1").strip("'")) for x in g)
            kv = dict(kv)
            kv["w"], kv["nf"] = f"{w:.6g}", str(nf)
            log.append(f"{side}: merged {len(g)} parallel {t} ({nets[0]} {nets[1]} {nets[2]}) -> W={kv['w']} nf={nf}")
        elif len(g) > 1 and t in RES:
            log.append(f"{side}: {len(g)} parallel {t} ({nets[0]} {nets[1]}) kept as m={len(g)}")
            kv = dict(kv)
            kv["m"] = str(len(g))
        out.append((t, nets, kv, nm))
    return out


def write(devs, ports, fn, extra_subckts):
    with open(fn, "w") as f:
        f.write(extra_subckts)
        f.write(f".subckt {TOP} {' '.join(ports)}\n")
        for k, (t, nets, kv, nm) in enumerate(devs):
            nets = [n.replace("/", "_") for n in nets]
            if t in MOS:
                p = " ".join(f"{a}={kv[a]}" for a in ("w", "l", "nf") if a in kv)
                f.write(f"X{k} {' '.join(nets[:4])} {t} {p}\n")
            elif t in RES:
                p = " ".join(f"{a}={kv[a]}" for a in ("r_width", "r_length", "m") if a in kv)
                f.write(f"X{k} {' '.join(nets)} {t} {p}\n")
            elif t == "r":
                f.write(f"R{k} {' '.join(nets)} {kv['value']}\n")
            else:
                p = " ".join(f"{a}={v}" for a, v in kv.items())
                f.write(f"X{k} {' '.join(nets)} {t} {p}\n")
        f.write(f".ends {TOP}\n")


def main():
    args = sys.argv[1:]
    global REF, OUT, TOP, SRC_FILES
    if "--top" in args:
        TOP = args[args.index("--top") + 1]
        if TOP == "s2d_slot":
            SRC_FILES = SLOT_FILES
    if "--ref" in args:                      # negative tests: a deliberately wrong reference, output elsewhere
        REF = os.path.abspath(args[args.index("--ref") + 1])
        OUT = os.path.abspath(args[args.index("--out") + 1])
    rev = None
    if "--rev" in args:
        rev = args[args.index("--rev") + 1]
    if rev:
        src_text = "\n".join(subprocess.run(["git", "show", f"{rev}:{f}"], cwd=ROOT, capture_output=True, text=True,
                                            check=True).stdout for f in SRC_FILES)
    else:
        src_text = "\n".join(open(os.path.join(ROOT, f)).read() for f in SRC_FILES)
    os.makedirs(OUT, exist_ok=True)
    log = [f"reference: {os.path.relpath(REF, ROOT)}",
           f"source: {', '.join(SRC_FILES)}" + (f" at {rev}" if rev else " (working tree)")]
    sides = {}
    for side, text in (("ref", open(REF).read()), ("src", src_text)):
        subs = parse(text)
        ports = subs[TOP][0]
        devs = []
        flatten(subs, TOP, ports, "", devs)
        if side == "src":
            rs = [d for d in devs if d[0] == "r"]
            for d in rs:
                log.append(f"src: known difference, dropped: {d[3]} {d[1]} {d[2]['value']} ohm (simulation element)")
            devs = [d for d in devs if d[0] != "r"]
        n0 = len(devs)
        devs = reduce(devs, side, log)
        log.append(f"{side}: {n0} devices flat, {len(devs)} after reduction; by type "
                   f"{dict(collections.Counter(d[0] for d in devs))}")
        sides[side] = (devs, ports, subs)
    pad_txt = ""
    m = re.search(rf"^\.subckt\s+{PAD}\b.*?^\.ends.*?$", open(REF).read(), re.S | re.M | re.I)
    pad_txt = m.group(0) + "\n\n" if m else ""
    for side, (devs, ports, subs) in sides.items():
        write(devs, ports, os.path.join(OUT, f"{side}_reduced.spice"), pad_txt)
    r = subprocess.run(["netgen", "-batch", "lvs", f"{OUT}/ref_reduced.spice {TOP}", f"{OUT}/src_reduced.spice {TOP}",
                        SETUP, f"{OUT}/equiv.out"], cwd=OUT, capture_output=True, text=True)
    open(os.path.join(OUT, "netgen.log"), "w").write(r.stdout + r.stderr)
    rep = open(os.path.join(OUT, "equiv.out")).read()
    ok = "Circuits match uniquely" in rep and "Property errors were found" not in rep
    log.append("netgen: " + ("; ".join(l.strip() for l in rep.splitlines() if "Final result" in l or
                                        "Circuits match" in l or "Netlists do not match" in l)[-300:]))
    log.append("EQUIV: MATCH" if ok else "EQUIV: MISMATCH")
    open(os.path.join(OUT, "report.txt"), "w").write("\n".join(log) + "\n")
    print("\n".join(log))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
