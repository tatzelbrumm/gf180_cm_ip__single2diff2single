#!/usr/bin/env python3
"""Small cells the slot integration needs that no L1 session drew, made with the L1 generators at their pinned
commits (scripts/l2_slot/prims.py: `fetch` first, it also unpacks the generator sources into the cache).

  l2s_su_oa   OA core start-up MS1A, MS1B (pfet_06v0 W 0.5 L 50, vdd - ms1 - ks, gate en_b)   [pmos switch_row]
  l2s_su_bg   BG core start-up MS1 as 2 x W 0.36 L 30 in series (g2-slot v4, cd9e1fb)          [pmos switch_row]
  l2s_rbus    bus resistors RB0..RB3, 1 x 50 um each (g2-slot v4), the same generator
  l2s_rvcm    RVCM, 26 stripes of 1 x 7.90 um (g2-slot v4), l1-passives' bg_res generator at a242703
  l2s_tgp     replica bias tree TGP (pfet_06v0 W 1 L 1, iref - ni, gate en_b)                   [pmos switch_row]
  l2s_tsn     distribution TSN (nfet_06v0 W 1 L 1, vpc_bg - vpcl, gate selbg)                 [nmos strips]

`pmos_slot_misc` of l1-pmos-arrays holds the same three start-up devices in one 172 um row together with the replica's
TGP; the integration splits it so that each start-up sits near its core and TGP goes with the replica bias.

    python3 scripts/l2_slot/extra_prims.py        # writes macros/s16_core/layout/klayout/prims/*.gds|.json|.cdl, runs DRC + LVS
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
CACHE = os.path.join(HERE, ".cache")
OUT = os.path.join(ROOT, "macros", "s16_core", "layout", "klayout", "prims")
VER = os.path.join(ROOT, "macros", "s16_core", "verification", "prims")


def build_pmos():
    sys.path.insert(0, os.path.join(CACHE, "src_pmos", "scripts", "primitives"))
    import pmos_slot  # noqa
    import pmos_build  # noqa
    import pmos_arrays  # noqa
    specs = {
        "l2s_su_oa": [("MS1A", 0.5, 50.0, "vdd", "ms1", "en_b"), ("MS1B", 0.5, 50.0, "ks", "ms1", "en_b")],
        # g2-slot v4: MS1 as two 0.36 / 30 um in series (vdd - ms1m - ks; L 60 has no model bin)
        "l2s_su_bg": [("MS1A", 0.36, 30.0, "vdd", "ms1m", "en_b"), ("MS1B", 0.36, 30.0, "ks", "ms1m", "en_b")],
        "l2s_tgp": [("TGP", 1.0, 1.0, "iref", "ni", "en_b")],
    }
    out = {}
    for cell, devs in specs.items():
        ly, top, info, ports = pmos_slot.switch_row(devs, cell_name=cell)
        pmos_build.finalize(ly, top, info)
        gds = os.path.join(OUT, cell + ".gds")
        ly.write(gds)
        pmos_arrays.write_netlists(info, ports, os.path.join(OUT, cell))
        with open(os.path.join(OUT, cell + ".json"), "w") as f:
            json.dump(info, f, indent=1)
        out[cell] = (gds, os.path.join(OUT, cell + ".cdl"))
    sys.path.pop(0)
    return out


def build_nmos():
    sys.path.insert(0, os.path.join(CACHE, "src_nmos", "scripts", "primitives", "nmos"))
    import nmos_arrays as na  # noqa
    segs = [na.Segment(["vpc_bg", "vpcl"], ["selbg"], w=1.0, l=1.0)]
    spec = na.ArraySpec(name="l2s_tsn", rows=[segs], w=1.0, l=1.0, polarity="n", ring_net="vss")
    spec.meta = dict(kind="strips", pattern=["TSN"], legend={})
    arr, gds = na.build(spec, OUT)
    # KLayout LVS reference (M cards) is <cell>.spice from nmos_arrays.build; keep the .cdl name used here
    cdl = os.path.join(OUT, "l2s_tsn.cdl")
    os.replace(os.path.join(OUT, "l2s_tsn.spice"), cdl)
    sys.path.pop(0)
    return {"l2s_tsn": (gds, cdl)}


def build_slot_n():
    """g2-slot slot_16 top-level nfets (cd9e1fb, unchanged on migration): XPDV / XPDR, 1 / 1 um, pull vcm / vref to ground
    while en5_b is high (cell l2s_pd, gate en_b); XDO0..11, 1 / 0.7 um, hold dig_out0..11 low, gate vdd_3v3, source
    vss_3v3 (cell l2s_do, gate g). Same generator as l2s_tsn (l1-nmos-arrays 2686c53)."""
    sys.path.insert(0, os.path.join(CACHE, "src_nmos", "scripts", "primitives", "nmos"))
    import nmos_arrays as na  # noqa
    out = {}
    specs = {
        "l2s_pd": [[na.Segment(["vcm", "vss", "vref"], ["en_b", "en_b"], w=1.0, l=1.0)]],
        "l2s_do": [[na.Segment([f"do{2 * k}", "vss", f"do{2 * k + 1}"], ["g", "g"], w=1.0, l=0.7) for k in range(3)],
                   [na.Segment([f"do{2 * k}", "vss", f"do{2 * k + 1}"], ["g", "g"], w=1.0, l=0.7) for k in range(3, 6)]],
    }
    for name, rows in specs.items():
        spec = na.ArraySpec(name=name, rows=rows, w=1.0, l=rows[0][0].l, polarity="n", ring_net="vss")
        spec.meta = dict(kind="strips", pattern=[name], legend={})
        arr, gds = na.build(spec, OUT)
        cdl = os.path.join(OUT, f"{name}.cdl")
        os.replace(os.path.join(OUT, f"{name}.spice"), cdl)
        out[name] = (gds, cdl)
    sys.path.pop(0)
    return out


def build_rbus():
    """Bus resistors RB0..RB3 (g2-slot v4: 50 kOhm, ppolyf_u_1k_6p0 1 x 50 um each, analog_bus<k> - slot side), one
    stripe each, with l1-passives' bg_res generator (a242703): analog_bus<k> on the top edge, slot side on the bottom."""
    import re
    import shutil
    import tempfile
    src = os.path.join(CACHE, "src_pass", "scripts", "primitives")
    spec = "RB0:analog_bus0:bus0_i:1,RB1:analog_bus1:bus1_i:1,RB2:analog_bus2:vcm:1,RB3:analog_bus3:vref:1"
    with tempfile.TemporaryDirectory() as d:
        subprocess.run([sys.executable, "-m", "passives.bg_res", "--out", d, "--name", "l2s_rbus", "--unit-l", "50",
                        "--res", spec], cwd=src, check=True, stdout=subprocess.DEVNULL)
        for f in ("layout/gds/l2s_rbus.gds", "layout/gds/l2s_rbus.json", "netlist/source/l2s_rbus.spice"):
            shutil.copy(os.path.join(d, f), OUT)
    with open(os.path.join(OUT, "l2s_rbus.spice")) as f, open(os.path.join(OUT, "l2s_rbus.cdl"), "w") as g:
        for line in f:
            m = re.match(r"X(\S+)\s+(\S+)\s+(\S+)\s+(\S+)\s+(ppolyf\S+)\s+r_width=(\S+)\s+r_length=(\S+)", line)
            g.write(f"R{m.group(1)} {m.group(2)} {m.group(3)} {m.group(4)} {m.group(5)} W={m.group(6)} L={m.group(7)}\n"
                    if m else line)
    return {"l2s_rbus": (os.path.join(OUT, "l2s_rbus.gds"), os.path.join(OUT, "l2s_rbus.cdl"))}


def build_rvcm():
    """l1-passives' generator (scripts/primitives/passives, a242703) with RVCM = 26 stripes (v4; the cell there has 27)."""
    import shutil
    import tempfile
    src = os.path.join(CACHE, "src_pass", "scripts", "primitives")
    with tempfile.TemporaryDirectory() as d:
        subprocess.run([sys.executable, "-m", "passives.bg_res", "--out", d, "--name", "l2s_rvcm", "--unit-l", "7.90",
                        "--res", "RVCM:ivcm:vssv:26"], cwd=src, check=True, stdout=subprocess.DEVNULL)
        shutil.copy(os.path.join(d, "layout", "gds", "l2s_rvcm.gds"), OUT)
        shutil.copy(os.path.join(d, "layout", "gds", "l2s_rvcm.json"), OUT)
        net = os.path.join(d, "netlist", "source", "l2s_rvcm.spice")
        shutil.copy(net, os.path.join(OUT, "l2s_rvcm.spice"))
    # KLayout reference: the generator's netlist (dummy stripes included) as R cards with W / L
    import re
    with open(os.path.join(OUT, "l2s_rvcm.spice")) as f, open(os.path.join(OUT, "l2s_rvcm.cdl"), "w") as g:
        for line in f:
            m = re.match(r"X(\S+)\s+(\S+)\s+(\S+)\s+(\S+)\s+(ppolyf\S+)\s+r_width=(\S+)\s+r_length=(\S+)", line)
            g.write(f"R{m.group(1)} {m.group(2)} {m.group(3)} {m.group(4)} {m.group(5)} W={m.group(6)} L={m.group(7)}\n"
                    if m else line)
    return {"l2s_rvcm": (os.path.join(OUT, "l2s_rvcm.gds"), os.path.join(OUT, "l2s_rvcm.cdl"))}


def check(cells):
    sys.path.insert(0, os.path.join(CACHE, "src_pmos", "scripts", "primitives"))
    import l1_checks  # noqa
    lines = []
    for cell, (gds, cdl) in cells.items():
        n, per, rep = l1_checks.drc(gds, cell, os.path.join(VER, "drc"))
        ok, log = l1_checks.lvs(gds, cell, cdl, os.path.join(VER, "lvs", cell))
        line = f"{cell}: KLayout DRC {n} {per or ''}; KLayout LVS {'match' if ok else 'MISMATCH'} ({os.path.relpath(log, ROOT)})"
        print(line, flush=True)
        lines.append(line)
    with open(os.path.join(VER, "RESULTS.txt"), "w") as f:
        f.write("\n".join(lines) + "\n")


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    os.makedirs(VER, exist_ok=True)
    cells = {}
    cells.update(build_pmos())
    cells.update(build_nmos())
    cells.update(build_rvcm())
    cells.update(build_rbus())
    cells.update(build_slot_n())
    if "--nocheck" not in sys.argv:
        check(cells)
