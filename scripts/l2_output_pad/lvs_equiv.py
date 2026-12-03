#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Second half of the LVS argument for the output pad (session l2-output-pad): the structural reference of the
layout (lvs_ref.py, the primitives' own netlists wired as placed) against the design schematic (source netlists of
g2-output-pad with the back-annotation of docs/migration/l2-output-pad/BACKANNOTATION.md: real level shifter, 2 kOhm
bodies on DVSS), compared by netgen. The primitives' dummies (MOS with drain = source, resistors with both ends on
one net) are not in the schematic; they are collected from the structural netlist and appended to the schematic side,
listed in the output.

    python3 scripts/l2_output_pad/lvs_equiv.py   ->  macros/gf180mcu_IOPadDiff2Single/verification/lvs/equiv/
"""
import os
import re
import subprocess
import sys

R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
MAC = os.path.join(R, "macros", "gf180mcu_IOPadDiff2Single")
SRC = os.path.join(MAC, "netlist", "source")
STRUCT = os.path.join(MAC, "netlist", "layout", "gf180mcu_IOPadDiff2Single_struct.spice")
OUT = os.path.join(MAC, "verification", "lvs", "equiv")
NO_DUMMIES = {"d2s_edc"}   # its drain = source device is en_delay's gate capacitor XDC, a schematic device
PORTS = "PAD vinp vinn vref iref en_3v3 en_3v3_b DVDD DVSS VDD VSS"


def subckts(text):
    d = {}
    for m in re.finditer(r"^\.subckt\s+(\S+)(.*?)^\.ends", text, re.S | re.M | re.I):
        lines = [l for l in m.group(2).split("\n")]
        head, body, i = lines[0], [], 1
        while i < len(lines) and lines[i].startswith("+"):
            head += " " + lines[i][1:]; i += 1
        ports = [t for t in head.split() if "=" not in t]
        cur = ""
        for l in lines[i:]:
            if l.startswith("+"):
                cur += " " + l[1:]
            else:
                if cur.strip() and not cur.strip().startswith("*"):
                    body.append(cur.strip())
                cur = l
        if cur.strip() and not cur.strip().startswith("*"):
            body.append(cur.strip())
        d[m.group(1)] = (ports, body)
    return d


def dummies():
    t = open(STRUCT).read()
    cells = subckts(t)
    top_ports, top = cells["gf180mcu_IOPadDiff2Single"]
    out = []
    for line in top:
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
            if model.endswith(("fet_06v0", "fet_03v3")) and len(dt) >= 6:
                d, g, s, b = dt[1:5]
                if d == s:
                    tr = [mp.get(n, f"{name}_{n}") for n in (d, g, s, b)]
                    params = " ".join(x for x in dev.split() if "=" in x)
                    out.append(f"{dt[0]}_{name} {' '.join(tr)} {model} {params}")
            elif model.startswith("ppolyf") and len(dt) >= 5:
                a, b2, sub = dt[1:4]
                if a == b2:
                    tr = [mp.get(n, f"{name}_{n}") for n in (a, b2, sub)]
                    params = " ".join(x for x in dev.split() if "=" in x)
                    out.append(f"{dt[0]}_{name} {' '.join(tr)} {model} {params}")
    return out


def schematic(dum):
    top = open(os.path.join(SRC, "gf180mcu_IOPadDiff2Single.spice")).read()
    # back-annotation overlay (BACKANNOTATION items 1, 2): applied only where the source does not have them yet
    n_overlay = top.count("XR0 pad core vdd ppolyf_u_1k_6p0") + len(re.findall(r"^XLS ", top, re.M))
    print(f"back-annotation overlay: {n_overlay} substitution(s) applied to the source "
          f"({'none: the source carries items 1 and 2 itself' if n_overlay == 0 else 'items 1 / 2 not yet in the source'})")
    top = top.replace("XR0 pad core vdd ppolyf_u_1k_6p0", "XR0 pad core vss ppolyf_u_1k_6p0")
    ls = ("XI1 VDD DVSS en_3v3 ls_inn std_inv_2\nXI2 VDD DVSS ls_inn ls_inp std_inv_2\n"
          "XM8 ls_net1 ls_inp DVSS DVSS nfet_06v0 W=8u L=0.7u nf=2\nXM1 ls_s1n ls_inn DVSS DVSS nfet_06v0 W=8u L=0.7u nf=2\n"
          "XM10 ls_net1 ls_s1n DVDD DVDD pfet_06v0 W=2u L=0.55u nf=2\nXM9 ls_s1n ls_net1 DVDD DVDD pfet_06v0 W=2u L=0.55u nf=2\n"
          "XM4 ls_s2n ls_s1n DVDD DVDD pfet_06v0 W=4u L=0.55u nf=2\nXM3 ls_s2n ls_s1n DVSS DVSS nfet_06v0 W=2u L=0.7u nf=2\n"
          "XM2 en_hv ls_s2n DVDD DVDD pfet_06v0 W=8u L=0.55u nf=4\nXM5 en_hv ls_s2n DVSS DVSS nfet_06v0 W=4u L=0.7u nf=4\n")
    top = re.sub(r"^XLS .*$", ls.rstrip("\n"), top, flags=re.M)
    top = re.sub(r"^\.subckt ls_ideal.*?^\.ends ls_ideal\n", "", top, flags=re.S | re.M)
    # same port order as the layout's top cell
    top = re.sub(r"^\.subckt gf180mcu_IOPadDiff2Single .*$", f".subckt gf180mcu_IOPadDiff2Single {PORTS}", top,
                 flags=re.M)
    top = top.replace("\n.ends gf180mcu_IOPadDiff2Single", "\n* dummies of the primitives (lvs_equiv.py)\n"
                      + "\n".join(dum) + "\n.ends gf180mcu_IOPadDiff2Single")
    # parameters of the top cell: netgen does not evaluate them; substitute their defaults, drop the + line of defaults
    m = re.search(r"^\+ (wab_p=.*)$", top, flags=re.M)
    for k, v in (kv.split("=") for kv in m.group(1).split()):
        top = top.replace("{%s}" % k, v)
    top = re.sub(r"^\+ wab_p=.*$", "", top, flags=re.M)
    parts = [open(os.path.join(SRC, f)).read() for f in ("units.spice", "bias_tree_pd.spice", "d2s_mpdda_pd.spice")]
    # the bias tree's internal node ni carries a dummy gate of the layout's mirror (appended at the top level): make it
    # a port of bias_tree_pd in this LVS copy (no change of the circuit)
    parts[1] = re.sub(r"^(\.subckt bias_tree_pd .*?en_b)( lbnc=)", r"\1 ni\2", parts[1], flags=re.M)
    top = re.sub(r"^(Xt DVDD DVSS .*? en_b) bias_tree_pd", r"\1 ni bias_tree_pd", top, flags=re.M)
    parts.append(open(os.path.join(R, "macros/gf180_cm_io/netlist/schematic/gf180_cm_io__asig_out.spice")).read())
    parts.append(open(os.path.join(R, "macros/glue/std_inv_2/netlist/schematic/std_inv_2_magic.spice")).read())
    return "\n".join(parts) + "\n" + top


def main():
    os.makedirs(OUT, exist_ok=True)
    dum = dummies()
    sch = os.path.join(OUT, "gf180mcu_IOPadDiff2Single_sch_lvs.spice")
    open(sch, "w").write(schematic(dum))
    print(f"{len(dum)} dummies appended to {sch}")
    setup = os.path.join(R, "macros/gf180_cm_io/scripts/netgen_setup_pads.tcl")
    env = dict(os.environ, PDK_ROOT=os.environ.get("PDK_ROOT", "/foss/pdks"), PDK=os.environ.get("PDK", "gf180mcuD"))
    rep = os.path.join(OUT, "equiv.lvs.out")
    r = subprocess.run(["netgen", "-batch", "lvs", f"{STRUCT} gf180mcu_IOPadDiff2Single",
                        f"{sch} gf180mcu_IOPadDiff2Single", setup, rep], cwd=OUT, env=env, capture_output=True,
                       text=True, timeout=600)
    open(os.path.join(OUT, "equiv.netgen.log"), "w").write(r.stdout + r.stderr)
    t = open(rep).read() if os.path.exists(rep) else ""
    print("Final result:", re.findall(r"Final result: (.*)", t)[-1:] or "(none)", "->", rep)


if __name__ == "__main__":
    main()
