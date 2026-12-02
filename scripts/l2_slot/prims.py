#!/usr/bin/env python3
"""Primitives used by the slot integration (session l2-slot), pinned to the commits they come from.

The L1 sessions' newest slot cells are on their own branches (not all merged into `migration` yet), so this
integration reads each primitive with `git show <commit>:<path>` into a cache (scripts/l2_slot/.cache/, git-ignored).
Change a commit here and rerun to pick up a regenerated primitive.

    python3 scripts/l2_slot/prims.py fetch      # fill the cache
    python3 scripts/l2_slot/prims.py pins       # outline and labelled pins of every primitive, from the GDS
"""
import json
import os
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
CACHE = os.path.join(ROOT, "scripts", "l2_slot", ".cache")

PMOS = ("ff6264e", "claude/l1-pmos-arrays", "macros/l1_pmos_primitives/layout/{c}.gds",
        "macros/l1_pmos_primitives/netlist/schematic/{c}.cdl")
NMOS = ("2686c53", "claude/l1-nmos-arrays", "macros/nmos_primitives/layout/gds/{c}.gds",
        "macros/nmos_primitives/netlist/schematic/{c}_klayout.cdl")
PASS = ("a242703", "claude/l1-passives", "macros/passives/layout/gds/{c}.gds",
        "macros/passives/netlist/source/{c}.spice")
# bandgap group with abutted gates (owner, 2 Dec 17:59 UTC, handed down to the L1 sessions): newer commits per cell
NMOS_BG = ("69808bb", "claude/l1-nmos-arrays", NMOS[2], NMOS[3])
# glue cells (l1-logic-macros, unchanged harness / PDK cells + ls_up_fs) for the control blocks; migration @ 2475ada6
# (macros/glue identical to be8e28c, used before)
GLUE = ("2475ada6", "migration", "macros/glue/{c}/layout/{c}.gds",
        "macros/glue/{c}/netlist/schematic/{c}_klayout.cdl")

LOCK = {
    # Oguey-Aebischer core + OA legs of the distribution
    "pmos_oa_mirror": PMOS, "pmos_oa_cascodes": PMOS,
    "oa_npair_slot": NMOS, "oa_triode_slot": NMOS, "oa_nsmall_slot": NMOS,
    # bandgap core + BG legs + vcm leg
    "pmos_bg_mirror": PMOS, "pmos_bg_cascodes": PMOS, "pmos_bg_leg_cascodes": PMOS,
    "bg_npair_slot": NMOS_BG, "bg_nsmall_slot": NMOS, "pnp8": PASS, "bg_res": PASS,
    # switches and start-up of cores and distribution
    "pmos_slot_switches": PMOS, "pmos_slot_misc": PMOS,
    # replica bias
    "nmirror_rb_slot": NMOS, "nmirror_bd_slot": NMOS, "nfold_rb_slot": NMOS, "nsw_rb_slot": NMOS,
    "pmos_rb_tails": PMOS, "pmos_rb_tubs": PMOS,
    "capb_cb": PASS, "rvcm": PASS, "capb_vcm": PASS, "capb_vref": PASS,
    # control: mode decoder gates, fail-safe shifters, 5 V inverters for en_3v3, switch matrix
    "std_inv_2": GLUE, "std_nand2_2": GLUE, "std_nor2_2": GLUE, "ls_up_fs": GLUE, "hv_inv_1": GLUE,
    "analog_switch_small": GLUE, "xgate": GLUE, "level_shift_5v": GLUE,
}


def path(cell, kind="gds"):
    return os.path.join(CACHE, f"{cell}.{ 'gds' if kind == 'gds' else 'net' }")


def fetch():
    os.makedirs(CACHE, exist_ok=True)
    prov = {}
    for cell, (commit, branch, gpath, npath) in LOCK.items():
        for kind, p in (("gds", gpath), ("net", npath)):
            src = p.format(c=cell)
            data = subprocess.run(["git", "-C", ROOT, "show", f"{commit}:{src}"], capture_output=True, check=True).stdout
            with open(path(cell, kind), "wb") as f:
                f.write(data)
        prov[cell] = {"commit": commit, "branch": branch, "gds": gpath.format(c=cell), "netlist": npath.format(c=cell)}
    # generator sources at the same commits (extra_prims.py builds the extra cells with them)
    import shutil
    import tarfile
    import io
    for d, (commit, _, _, _), sub in (("src_pmos", PMOS, "scripts/primitives"), ("src_nmos", NMOS, "scripts/primitives"),
                                      ("src_pass", PASS, "scripts/primitives/passives")):
        tgt = os.path.join(CACHE, d)
        shutil.rmtree(tgt, ignore_errors=True)
        os.makedirs(tgt)
        tar = subprocess.run(["git", "-C", ROOT, "archive", commit, sub], capture_output=True, check=True).stdout
        tarfile.open(fileobj=io.BytesIO(tar)).extractall(tgt, filter="data")
        prov[d] = {"commit": commit, "path": sub}
    with open(os.path.join(CACHE, "provenance.json"), "w") as f:
        json.dump(prov, f, indent=1)
    print(f"fetched {len(LOCK)} primitives and the generator sources into {CACHE}")


LABEL_LAYERS = {(34, 10): (34, 0), (36, 10): (36, 0), (42, 10): (42, 0)}


def pins(cell):
    """Outline (PR_bndry) and labelled pins: list of (net, drawing layer, label x, y, shape bbox)."""
    import klayout.db as db
    ly = db.Layout()
    ly.read(path(cell))
    top = ly.top_cell()
    bnd = db.Region(top.begin_shapes_rec(ly.layer(0, 0))).bbox().to_dtype(ly.dbu)
    out = []
    for (ll, ld), (dl, dd) in LABEL_LAYERS.items():
        li = ly.find_layer(ll, ld)
        if li is None:
            continue
        draw = db.Region(top.begin_shapes_rec(ly.layer(dl, dd))).merged()
        for it in top.begin_shapes_rec(li):
            sh = it.shape()
            if not sh.is_text():
                continue
            t = sh.text.transformed(it.trans())
            p = db.Point(t.x, t.y)
            hit = [poly for poly in draw.each() if poly.inside(p) or poly.bbox().contains(p)]
            bb = hit[0].bbox().to_dtype(ly.dbu) if hit else None
            out.append((t.string, (dl, dd), t.x * ly.dbu, t.y * ly.dbu, bb))
    return bnd, out


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "pins"
    if cmd == "fetch":
        fetch()
    elif cmd == "pins":
        for cell in (sys.argv[2:] or LOCK):
            bnd, ps = pins(cell)
            print(f"## {cell}: {bnd.width():.2f} x {bnd.height():.2f} (bndry {bnd})")
            for n, lay, x, y, bb in sorted(ps, key=lambda q: (q[0], q[2])):
                print(f"   {n:10s} {lay[0]}/{lay[1]} ({x:7.2f},{y:6.2f}) shape {bb}")
