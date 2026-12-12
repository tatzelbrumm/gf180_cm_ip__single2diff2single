#!/usr/bin/env python3
"""Phase 3 pre-check (session l2-slot): does each layout cell of the frame list hold exactly the devices of its frame
on the sheet? For every frame (`frame_list.FRAMES`) the sheet's devices (model, total W, L; resistors and capacitors
by model, width, length; PNPs by model) are compared as a multiset with the devices of the cell's netlist at the commit
the coordinator accepted (ACCEPTANCE.md). A cell that is split over several frames on one sheet is compared once,
against the union of its frames. Nets are not compared here: the block LVS does that.

    python3 scripts/l2_slot/cell_vs_sheet.py <sheets checkout (claude/g2-slot 11839d6e)> > cell_vs_sheet.md
"""
import os
import re
import subprocess
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import frame_list as FL  # noqa: E402

ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
# cell sources: (commit, path pattern); accepted commits per the coordinator (2026-12-03 01:51 / 02:04)
PMOS = ("f1a75251", "macros/l1_pmos_primitives/netlist/schematic/{c}.cdl")
NMOS = ("89ed17e7", "macros/nmos_primitives/netlist/schematic/{c}_klayout.cdl")
PASS = ("a242703", "macros/passives/netlist/source/{c}.spice")
MINE = ("b7ad4fa8", "macros/l2_slot_primitives/netlist/{c}.cdl")
OLDMINE = ("b7ad4fa8", "macros/s16_core/layout/klayout/prims/{c}.cdl")
SRC = {"capb_cb": PASS, "capb_vcm": PASS, "capb_vref": PASS, "pnp8": PASS, "bg_res": PASS,
       "l2s_su_bg": OLDMINE, "l2s_rvcm": OLDMINE, "l2s_pd": OLDMINE, "l2s_do": OLDMINE, "l2s_rbus": OLDMINE}
SHEET_NET = {"oa_core_pd": ("macros/oa_core_pd/netlist/source/oa_core_pd.spice", "oa_core_pd"),
             "bias_dist_pd": ("macros/bias_dist_pd/netlist/source/bias_dist_pd.spice", "bias_dist_pd"),
             "bg_core_pd": ("macros/bg_core_pd/netlist/source/bg_core_pd.spice", "bg_core_pd"),
             "bias_tree_rb": ("macros/pad_ref_rb/netlist/source/pad_ref_rb.spice", "bias_tree_rb"),
             "vcm_rb": ("macros/pad_ref_rb/netlist/source/pad_ref_rb.spice", "vcm_rb"),
             "vref_s2d_rb": ("macros/pad_ref_rb/netlist/source/pad_ref_rb.spice", "vref_s2d_rb"),
             "bypass_rb": ("macros/pad_ref_rb/netlist/source/pad_ref_rb.spice", "bypass_rb")}
SI = {"f": 1e-15, "p": 1e-12, "n": 1e-9, "u": 1e-6, "m": 1e-3, "k": 1e3, "meg": 1e6, "g": 1e9}


def num(v):
    m = re.match(r"^([-+]?\d*\.?\d+(?:e[-+]?\d+)?)(meg|[fpnumkg])?", str(v).strip().lower())
    return float(m.group(1)) * (SI[m.group(2)] if m.group(2) else 1)


def key(model, prm):
    """(model, a, b) in um: MOS -> total W, L; resistor -> width, length; capacitor -> width, length; other -> ()"""
    g = lambda *ks: next((num(prm[k]) * 1e6 for k in ks if k in prm), 0.0)  # noqa: E731
    if "fet" in model:
        return (model, round(g("w"), 3), round(g("l"), 3))
    if "ppolyf" in model or model.startswith("r"):
        return (model, round(g("r_width", "w"), 3), round(g("r_length", "l"), 3))
    if "cap" in model:
        return (model, round(g("c_width", "w"), 3), round(g("c_length", "l"), 3))
    return (model,)


def cell_devices(cell):
    if cell in SRC:
        commit, pat = SRC[cell]
    elif cell.startswith("l2s_"):
        commit, pat = MINE
    elif cell.startswith("pmos_"):
        commit, pat = PMOS
    else:
        commit, pat = NMOS
    path = pat.format(c=cell)
    r = subprocess.run(["git", "-C", ROOT, "show", f"{commit}:{path}"], capture_output=True, text=True)
    if r.returncode:
        return None, f"{commit}:{path} not found"
    lines, devs, inside = [], Counter(), False
    for raw in r.stdout.splitlines():
        if raw.startswith("+") and lines:
            lines[-1] += " " + raw[1:]
        else:
            lines.append(raw)
    for line in lines:
        t = line.split()
        if not t or t[0].startswith("*"):
            continue
        if t[0].lower() == ".subckt":
            inside = t[1] == cell
            continue
        if t[0].lower() == ".ends" or not inside:
            continue
        pos = [x for x in t[1:] if "=" not in x]
        prm = {k.lower(): v for k, v in (x.split("=", 1) for x in t[1:] if "=" in x)}
        mult = int(num(prm.get("m", 1)))
        devs[key(pos[-1], prm)] += mult
    return devs, f"{commit}:{path}"


def _tot(c):
    out = Counter()
    for k, n in c.items():
        if "fet" in k[0]:
            out[(k[0], "L", k[2])] += round(k[1] * n, 2)
        else:
            out[k] += n
    return Counter({k: round(v, 2) for k, v in out.items()})


def sheet_devices(subs, sub, names):
    insts = subs[sub]["insts"]
    out, found = Counter(), set()
    for iname, d in insts.items():
        base = iname[1:] if iname[0] in "XxMm" else iname
        for n in names:
            if base == n or re.fullmatch(re.escape(n) + (r"_\d+" if n[-1].isdigit() else r"_?\d+"), base):
                prm = {k: v for k, v in d["params"].items()}
                out[key(d["cell"], prm)] += int(num(prm.get("m", 1)))
                found.add(n)
    return out, [n for n in names if n not in found]


def main():
    root = sys.argv[1]
    sys.path.insert(0, os.path.join(root, "scripts", "g2slot"))
    import xs
    print("| sheet | cell | sheet devices (model, W or width, L or length: count) | cell devices at the accepted commit | "
          "match |")
    print("| --- | --- | --- | --- | --- |")
    bad = 0
    for sheet, frames in FL.FRAMES.items():
        if sheet not in SHEET_NET:
            continue
        path, sub = SHEET_NET[sheet]
        subs = xs.read_spice(os.path.join(root, path))
        merged = {}
        for cell, insts, _, _ in frames:
            merged.setdefault(cell, []).extend(insts)
        for cell, insts in merged.items():
            sd, missing = sheet_devices(subs, sub, insts)
            cd, src = cell_devices(cell)
            fmt = lambda c: "; ".join(f"{' '.join(str(x) for x in k)}: {n}" for k, n in sorted(c.items()))  # noqa: E731
            # LVS combines parallel fingers / units / dummies of equal nets, so a MOS group is compared by its total W
            # per (model, L); resistors and capacitors by count per size
            tot = lambda c: Counter({(k[0], k[2]): round(k[1] * n, 2) for k, n in c.items() if "fet" in k[0]} if False else  # noqa: E731
                                    _tot(c))
            if cd is None:
                ok = f"**no cell** ({src})"
            elif cell.startswith("l2s_") and cell[4] in "np" and cell[5] == "_":   # generic single transistor
                per = Counter({k: 1 for k in cd})
                ok = "yes (one per instance)" if all(k in per for k in sd) and len(cd) == 1 else "**no**"
            else:
                ok = "yes" if sd == cd else ("same total W per (model, L)" if tot(sd) == tot(cd) else "**no**")
            if missing:
                ok += f" (not on the sheet: {', '.join(missing)})"
            bad += "**" in ok
            print(f"| {sheet} | `{cell}` | {fmt(sd)} | {fmt(cd) if cd is not None else '-'} | {ok} |")
    print(f"\n{bad} cell(s) differ from their frames.")


if __name__ == "__main__":
    main()
