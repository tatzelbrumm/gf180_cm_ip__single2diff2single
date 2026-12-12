#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""LVS of the output pad split against the design netlists (g2-output-pad's sheets, macros/gf180mcu_IOPadDiff2Single/
netlist/source/), netgen, on the Magic extractions that lvs_magic.sh leaves next to its report:

  pad   gf180mcu_IOPadDiff2Single (pad part) extracted  vs  source gf180mcu_IOPadDiff2Single
  slot  d2s_slot extracted                              vs  source d2s_slot
  sys   both extractions joined as d2s_sys (the deck's wrapper: slot vdd = DVDD, vss = DVSS, vdd3 = VDD; the seven
        crossing nets by name)                          vs  source d2s_sys, flattened by netgen

Schematic side: every subcircuit of netlist/source/*.spice (first definition wins), the pad's device netlist and the
glue std_inv_2; parameter defaults substituted (netgen does not evaluate {expressions}); the primitives' dummies (MOS
with drain = source, resistors with both ends on one net; from the structural references of lvs_ref_split.py) appended
to the part they belong to. bias_tree_pd's internal node ni gets a port (a dummy gate of the tree's mirror sits on it),
as in lvs_equiv.py.

    python3 scripts/l2_output_pad/lvs_split.py <pad|slot|sys> <pad.ext.spc> <slot.ext.spc> <outdir>
"""
import glob
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lvs_equiv as LE  # noqa: E402

R = LE.R
SRC = os.path.join(R, "macros", "gf180mcu_IOPadDiff2Single", "netlist", "source")
STRUCT = os.path.join(R, "macros", "gf180mcu_IOPadDiff2Single", "netlist", "layout")
# LVS_STRUCT_SLOT: another folder for d2s_slot's structural reference only (the task R strip: netlist/layout/strip)
STRUCT_SLOT = os.environ.get("LVS_STRUCT_SLOT", STRUCT)
TOPS = {"pad": "gf180mcu_IOPadDiff2Single", "slot": "d2s_slot", "sys": "d2s_sys"}
NO_DUMMIES = {"d2s_edc"}


def dummies(top):
    t = open(os.path.join(STRUCT_SLOT if top == "d2s_slot" else STRUCT, f"{top}_struct.spice")).read()
    cells = LE.subckts(t)
    out = []
    for line in cells[top][1]:
        tok = line.split()
        name, cell, nets = tok[0], tok[-1], tok[1:-1]
        if cell not in cells or cell in NO_DUMMIES:
            continue
        ports, body = cells[cell]
        mp = dict(zip(ports, nets))
        for dev in body:
            dt = [x for x in dev.split() if "=" not in x]
            if len(dt) < 4:
                continue
            model = dt[-1]
            params = " ".join(x for x in dev.split() if "=" in x)
            if model.endswith(("fet_06v0", "fet_03v3")) and len(dt) >= 6 and dt[1] == dt[3]:
                out.append(f"{dt[0]}_{name} {' '.join(mp.get(n, f'{name}_{n}') for n in dt[1:5])} {model} {params}")
            elif model.startswith("ppolyf") and len(dt) >= 5 and dt[1] == dt[2]:
                out.append(f"{dt[0]}_{name} {' '.join(mp.get(n, f'{name}_{n}') for n in dt[1:4])} {model} {params}")
    return out


_SI = {"f": 1e-15, "p": 1e-12, "n": 1e-9, "u": 1e-6, "m": 1e-3, "k": 1e3, "meg": 1e6, "g": 1e9}


def _eval_braces(text):
    """{expr} with numbers (SI suffixes) and + - * / ( ), as left after the defaults are substituted (e.g. FNL's
    w={3*wab_n} -> {3*4u}): evaluated, since netgen does not; anything else is left as it is."""
    def num(m):
        v, s = m.group(1), (m.group(2) or "").lower()
        return repr(float(v) * _SI.get(s, 1.0))

    def ev(m):
        e = re.sub(r"(?<![\w.])(\d+\.?\d*(?:e[-+]?\d+)?)(meg|[fpnumkg])?(?![\w.])", num, m.group(1), flags=re.I)
        if not re.fullmatch(r"[\d.eE+\-*/() ]+", e):
            return m.group(0)
        try:
            return "%g" % eval(e, {"__builtins__": {}}, {})
        except Exception:
            return m.group(0)
    return re.sub(r"\{([^{}]*)\}", ev, text)


def source():
    """{subckt name: text} of the design netlists (+ pad device netlist, std_inv_2), defaults substituted"""
    files = sorted(glob.glob(os.path.join(SRC, "*.spice")))
    files += [os.path.join(R, "macros/gf180_cm_io/netlist/schematic/gf180_cm_io__asig_out.spice"),
              os.path.join(R, "macros/glue/std_inv_2/netlist/schematic/std_inv_2_magic.spice")]
    out = {}
    for f in files:
        t = open(f).read()
        if f.endswith("std_inv_2_magic.spice"):
            out.setdefault("__std_inv_2_file", t)
            continue
        for m in re.finditer(r"^\.subckt\s+(\S+)(.*?)^\.ends\b[^\n]*\n?", t, re.S | re.M | re.I):
            name, body = m.group(1), m.group(0)
            if name in out:
                continue
            # parameter defaults (+ lines of the header, and k=v on the .subckt line): substitute {k}, drop them
            head = re.match(r"(\.subckt[^\n]*(?:\n\+[^\n]*)*)", body).group(1)
            defaults = dict(kv.split("=", 1) for kv in re.findall(r"(\w+=[^\s]+)", head))
            for k, v in defaults.items():
                body = body.replace("{%s}" % k, v)
            # names inside expressions ({3*wab_n}): their defaults, in parentheses
            body = re.sub(r"\{([^{}]*)\}", lambda m: "{" + re.sub(
                r"(?<![\w.])[A-Za-z_]\w*", lambda n: "(%s)" % defaults[n.group(0)] if n.group(0) in defaults
                else n.group(0), m.group(1)) + "}", body)
            newhead = " ".join(x for x in head.replace("\n+", " ").split() if "=" not in x)
            body = body.replace(head, newhead, 1)
            out[name] = _eval_braces(body)
    # bias_tree_pd: ni as a port (dummy gate of the mirror on it); its instance in d2s_slot passes ni
    if "bias_tree_pd" in out:
        out["bias_tree_pd"] = re.sub(r"^(\.subckt bias_tree_pd .*?en_b)\b", r"\1 ni", out["bias_tree_pd"], count=1,
                                     flags=re.M)
    for n in list(out):
        out[n] = re.sub(r"^(Xt \S+ \S+ .*? en_b) bias_tree_pd", r"\1 ni bias_tree_pd", out[n], flags=re.M)
    return out


def with_dummies(body, top, dum):
    return re.sub(r"^\.ends\s+%s" % re.escape(top), "* dummies of the primitives (lvs_split.py)\n" + "\n".join(dum)
                  + f"\n.ends {top}", body, count=1, flags=re.M)


def ext_ports(path, top):
    t = open(path).read().replace("\n+", " ")
    m = re.search(r"^\.subckt\s+%s\s+(.*)$" % re.escape(top), t, re.M | re.I)
    return m.group(1).split()


def main():
    part = sys.argv[1]
    pad_ext, slot_ext, out = map(os.path.abspath, sys.argv[2:5])   # netgen runs in out
    os.makedirs(out, exist_ok=True)
    src = source()
    for p in (("pad", "slot") if part == "sys" else (part,)):
        src[TOPS[p]] = with_dummies(src[TOPS[p]], TOPS[p], dummies(TOPS[p]))
    sch = os.path.join(out, f"{TOPS[part]}_sch_lvs.spice")
    open(sch, "w").write(src.pop("__std_inv_2_file") + "\n" + "\n".join(src.values()))
    if part == "sys":
        pt = open(pad_ext).read()
        st = open(slot_ext).read()
        pp = ext_ports(pad_ext, TOPS["pad"])
        sp = ext_ports(slot_ext, TOPS["slot"])
        smap = {"vdd": "DVDD", "vss": "DVSS", "vdd3": "VDD"}
        lay = os.path.join(out, "d2s_sys_layout.spice")
        open(lay, "w").write(
            pt + "\n" + st + "\n.subckt d2s_sys DVDD DVSS VDD VSS pad vinp vinn vref iref en_3v3 en_3v3_b\n"
            + "Xpad " + " ".join("pad" if p.lower() == "pad" else p for p in pp) + f" {TOPS['pad']}\n"
            + "Xslot " + " ".join(smap.get(p.lower(), p) for p in sp) + f" {TOPS['slot']}\n.ends d2s_sys\n")
    else:
        lay = pad_ext if part == "pad" else slot_ext
    setup = os.path.join(R, "macros/gf180_cm_io/scripts/netgen_setup_pads.tcl")
    env = dict(os.environ, PDK_ROOT=os.environ.get("PDK_ROOT", "/foss/pdks"), PDK=os.environ.get("PDK", "gf180mcuD"))
    rep = os.path.join(out, f"{TOPS[part]}.lvs.out")
    r = subprocess.run(["netgen", "-batch", "lvs", f"{lay} {TOPS[part]}", f"{sch} {TOPS[part]}", setup, rep],
                       cwd=out, env=env, capture_output=True, text=True, timeout=1800)
    open(os.path.join(out, f"{TOPS[part]}.netgen.log"), "w").write(r.stdout + r.stderr)
    t = open(rep).read() if os.path.exists(rep) else ""
    res = re.findall(r"Final result: (.*)", t)
    ok = bool(res) and "match uniquely" in res[-1] and "property errors" not in t.lower()
    print(f"LVS {part}: {res[-1] if res else '(no result)'} {'MATCH' if ok else 'MISMATCH'} -> {rep}")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
