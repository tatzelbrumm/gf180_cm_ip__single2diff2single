#!/usr/bin/env python3
"""Re-layout of the primitives assigned to l2-slot (owner's remarks, migration docs/launch/PRIMITIVE_RELAYOUT_TASK.md
@ 46ba5808, 2026-12-03). Outputs in macros/l2_slot_primitives/: layout/<cell>.gds|.json, netlist/<cell>.cdl|.spice,
verification/<cell>/ (KLayout DRC, KLayout LVS, negative LVS test, Magic DRC + netgen), render/<cell>.png and
<cell>_zoom.png. The PMOS drawing code is l1-pmos-arrays' at 3225e7f6 (scripts/primitives: gate_stack, finalize,
fingers, tap_ring), unpacked by `fetch` into scripts/l2_slot/.cache/src_pmos_abut; the checks are its l1_checks.py.

    python3 scripts/l2_slot/relayout_prims.py fetch
    python3 scripts/l2_slot/relayout_prims.py l2s_su_oa [...]
"""
import json
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
CACHE = os.path.join(HERE, ".cache")
SRC = os.path.join(CACHE, "src_pmos_abut", "scripts", "primitives")
PMOS_ABUT = "3225e7f6"
OUT = os.path.join(ROOT, "macros", "l2_slot_primitives")
LAYERS = ["21/0", "22/0", "30/0", "31/0", "32/0", "33/0", "34/0", "35/0", "36/0", "34/10", "36/10", "0/0"]


def fetch():
    import io
    import tarfile
    tgt = os.path.join(CACHE, "src_pmos_abut")
    shutil.rmtree(tgt, ignore_errors=True)
    os.makedirs(tgt)
    tar = subprocess.run(["git", "-C", ROOT, "archive", PMOS_ABUT, "scripts/primitives"], capture_output=True,
                         check=True).stdout
    tarfile.open(fileobj=io.BytesIO(tar)).extractall(tgt, filter="data")


def libs():
    if SRC not in sys.path:
        sys.path.insert(0, SRC)
    import pmos_slot
    import pmos_build
    import pmos_arrays
    import l1_checks
    import render
    return pmos_slot, pmos_build, pmos_arrays, l1_checks, render


# render palette (owner: layers legible): (layer, colour, dither pattern index, frame only)
PALETTE = [((21, 0), "#4060ff", 1, True), ((0, 0), "#808080", 1, True), ((22, 0), "#00a000", 5, False),
           ((30, 0), "#ff6060", 0, False), ((34, 0), "#2050ff", 9, False), ((36, 0), "#c000c0", 13, False),
           ((35, 0), "#202020", 0, False), ((33, 0), "#000000", 0, False), ((34, 10), "#0000a0", 0, False),
           ((36, 10), "#800080", 0, False)]


def draw(gds, png, box=None, width=1800):
    """PNG of a cell with PALETTE (no implants, no Dualgate), text labels on; box = zoom window in um"""
    import klayout.db as kdb
    import klayout.lay as klay
    v = klay.LayoutView()
    v.set_config("background-color", "#ffffff")
    v.set_config("grid-visible", "false")
    v.set_config("text-visible", "true")
    v.set_config("default-text-size", "0.5")
    v.load_layout(gds, True)
    v.max_hier()
    v.clear_layers()
    for (ln, dt), col, dith, frame in PALETTE:
        lp = klay.LayerProperties()
        lp.source = f"{ln}/{dt}@1"
        c = int(col[1:], 16)
        lp.fill_color, lp.frame_color = c, c
        lp.dither_pattern = 1 if frame else dith
        lp.width = 2 if frame else 1
        lp.transparent = True
        v.insert_layer(v.end_layers(), lp)
    if box:
        v.zoom_box(kdb.DBox(*box))
    else:
        v.zoom_fit()
    bb = v.box()
    v.save_image(png, width, max(200, int(width * bb.height() / max(bb.width(), 1e-9))))


def check_and_render(cell, neg_pair, zoom=None):
    _, _, _, l1_checks, render = libs()
    gds = os.path.join(OUT, "layout", cell + ".gds")
    cdl = os.path.join(OUT, "netlist", cell + ".cdl")
    sp = os.path.join(OUT, "netlist", cell + ".spice")
    vd = os.path.join(OUT, "verification", cell)
    shutil.rmtree(vd, ignore_errors=True)
    n, per, rep = l1_checks.drc(gds, cell, os.path.join(vd, "drc"))
    ok, log = l1_checks.lvs(gds, cell, cdl, os.path.join(vd, "lvs"))
    neg_ok, nlog = l1_checks.lvs_negative(gds, cell, cdl, os.path.join(vd, "lvs_negative"), *neg_pair)
    wrong = os.path.join(vd, "lvs_negative", cell + ".gds")
    if os.path.exists(wrong):
        os.remove(wrong)
    mn, mok, mrpt, mout = l1_checks.magic_netgen(gds, cell, sp, os.path.join(vd, "magic"))
    img = os.path.join(OUT, "render")
    os.makedirs(img, exist_ok=True)
    draw(gds, os.path.join(img, cell + ".png"))
    if zoom:
        draw(gds, os.path.join(img, cell + "_zoom.png"), zoom)
    rel = lambda p: os.path.relpath(p, ROOT)  # noqa: E731
    res = dict(cell=cell, drc=n, drc_per=per, drc_report=rel(rep), lvs=ok, lvs_log=rel(log), neg=neg_ok,
               neg_pair=list(neg_pair), neg_log=rel(nlog), magic_drc=mn, netgen=mok, magic_report=rel(mrpt),
               netgen_report=rel(mout))
    with open(os.path.join(vd, "RESULTS.json"), "w") as f:
        json.dump(res, f, indent=1)
    print(f"{cell}: KLayout DRC {n} {per or ''}; LVS {'match' if ok else 'MISMATCH'}; negative "
          f"{'fails as expected' if neg_ok else 'DID NOT FAIL'}; Magic DRC {mn}; netgen {'match' if mok else 'MISMATCH'}",
          flush=True)
    return res


def write_cell(ly, top, info, ports):
    _, pmos_build, pmos_arrays, _, _ = libs()
    pmos_build.finalize(ly, top, info)
    cell = info["cell"]
    for d in ("layout", "netlist"):
        os.makedirs(os.path.join(OUT, d), exist_ok=True)
    ly.write(os.path.join(OUT, "layout", cell + ".gds"))
    pmos_arrays.write_netlists(info, ports, os.path.join(OUT, "netlist", cell))
    with open(os.path.join(OUT, "layout", cell + ".json"), "w") as f:
        json.dump(info, f, indent=1)
    return info


def l2s_su_oa():
    """OA core start-up MS1A, MS1B (pfet_06v0 W 0.5 L 50, vdd - ms1 - ks, gate en_b): side by side along their width
    under one 50 um poly gate (gates connected by abutment), MS1B with source and drain swapped so both ms1 ends are
    on one side (joined outside the ring). Was l2s_su_oa = switch_row, two 50 um gates end to end."""
    pmos_slot = libs()[0]
    ly, top, info, ports = pmos_slot.gate_stack([("MS1A", 0.5, "vdd", "ms1"), ("MS1B", 0.5, "ks", "ms1")], nf=1,
                                                l=50.0, gate="en_b", cell_name="l2s_su_oa")
    info = write_cell(ly, top, info, ports)
    w, h = info["size"]
    return check_and_render("l2s_su_oa", ("ks", "ms1"), zoom=[0.0, 0.0, 9.0, h])


CELLS = {"l2s_su_oa": l2s_su_oa}

if __name__ == "__main__":
    args = sys.argv[1:]
    if args and args[0] == "fetch":
        fetch()
        sys.exit(0)
    for name in args or list(CELLS):
        r = CELLS[name]()
