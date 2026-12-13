#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""s2d_pad_in: the gutted input pad with its clamp gate ties (session l2-input-pad).

Schematic: macros/gf180mcu_IOPadSingle2Diff/netlist/source/s2d_pad_in.spice (g2-input-pad): the eight NMOS gate
stubs ng0..ng7 joined to `ng`, through RN to DVSS; the eight PMOS gate stubs pg0..pg7 joined to `pg`, through RP to
DVDD; RN, RP = `rtie_pair` of l1-passives (ppolyf_u_1k_6p0 1 x 5 um, 5.3 kOhm, with one dummy stripe at each end).

What this script draws, in pad coordinates (75 x 350 um, core edge y = 350; room map
macros/gf180_cm_io/docs/ROOM_AND_LAYERS.md):
  - pad: macros/gf180_cm_io/layout/gf180_cm_io__asig_in.gds.gz (g1-pad-devices), stub labels ng*/pg* removed (the
    stubs are joined here, they are no longer ports); every other label kept;
  - ng: Metal2 bars over the tops of the two NMOS stub groups (x 4.9-8.1 and 66.9-70.1), joined by a Metal1 bar at
    y 211.6-212.8 that runs over the PMOS stub tops;
  - pg: a Metal1 bar at y 209.2-210.6 over the tops of the eight PMOS stubs' Metal1 straps (x 11.54-63.49); it
    crosses the PAD strap (Metal2, x 36.5-38.5) on Metal1 only;
  - rtie_pair at (11.0, 214.0); its dvdd end taps the DVDD rail (Metal3, y 206-229) by Via2, its dvss end the DVSS
    rail (y 230-245);
  - ana: a Metal2 riser from the ana node of the resistor-and-diode block (label at 37.475, 309.605) to the core edge,
    x 36.975-37.975, label `ana` at the core edge (new core-side pin; FLOORPLAN.md proposal 1).
Nothing on Metal3 and above except the Via2 taps under the existing rails.

usage: build_pad_in.py [out.gds] [defect]   (default macros/gf180mcu_IOPadSingle2Diff/layout/klayout/s2d_pad_in.gds.gz;
       defect open_pg | short: deliberately wrong layouts for the negative LVS test)
"""
import json
import os
import sys

import klayout.db as kdb

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import l2lib as L  # noqa: E402
from l2lib import Box  # noqa: E402

PAD_GDS = os.path.join(L.ROOT, "macros/gf180_cm_io/layout/gf180_cm_io__asig_in.gds.gz")
RTIE_GDS = os.path.join(L.ROOT, "macros/passives/layout/gds/rtie_pair.gds")
STUB_LABELS = {f"ng{i}" for i in range(8)} | {f"pg{i}" for i in range(8)}

RTIE_AT = (11.0, 214.0)


def build(b, defect=None, pad_gds=PAD_GDS, pad_cell="gf180_cm_io__asig_in", ana_riser=True, drop=(), rtie_at=RTIE_AT,
          rtie_gds=RTIE_GDS):
    """Draw s2d_pad_in into Builder b (its cell is the top). Returns a dict of key coordinates.
    pad_gds / pad_cell: the gutted pad (also the wide pad `..._w4_4`, whose 75 um part has the same coordinates);
    ana_riser: the Metal2 riser of `ana` to the core edge (only for the stand-alone s2d_pad_in); drop: further
    labels of the pad's top cell not to lift into this top cell (internal nets of the wide pad); rtie_at: lower-left
    corner of rtie_pair (the pg bar is lengthened to reach its pg pin where needed).
    defect (negative tests only): "open_pg" leaves out the Via1 that joins RP to the pg bar; "short" joins the ng and
    pg bars with a Metal1 strip."""
    pad = L.load_cell(b, pad_gds, pad_cell, strip_labels=False)
    # Move the labels of the pad's top cell into this top cell (pad placed at the origin), so that Magic reads them
    # as top-level ports: the rail bands of one supply (DVDD, DVSS, VDD, VSS) are joined only by their common name
    # ("extract unique notopports" in lvs_magic.sh); as labels of a subcell Magic would give them hierarchical
    # names and leave them apart. The stub labels ng*/pg* are dropped (the stubs are joined below).
    for li in b.layout.layer_indexes():
        sh = pad.shapes(li)
        for s in list(sh.each(kdb.Shapes.STexts)):
            if s.text_string not in STUB_LABELS and s.text_string not in drop:
                b.cell.shapes(li).insert(s.text)
            sh.erase(s)
    L.place(b, pad, 0.0, 0.0)
    rt = L.load_cell(b, rtie_gds, "rtie_pair")
    rj = json.load(open(os.path.splitext(rtie_gds)[0] + ".json"))      # pin table next to the GDS
    rp, rh = rj["pins"], rj["size_um"][1]
    ox, oy = rtie_at
    L.place(b, rt, ox, oy)

    # --- ng: two Metal2 combs over the stub tops, Via1, one Metal1 bar
    ng_bar_y = (211.6, 212.8)
    for x1, x2 in ((4.875, 8.115), (66.895, 70.135)):
        L.m_box(b, "m2", x1, 209.4, x2, ng_bar_y[1])
        L.via(b, Box(x1, ng_bar_y[0], x2, ng_bar_y[1]), "m1", "m2")
    L.m_box(b, "m1", 4.875, ng_bar_y[0], 70.135, ng_bar_y[1])

    # --- pg: one Metal1 bar over the tops of the PMOS stub straps (Metal1 to y 209.405)
    pg_bar_y = (209.2, 210.6)
    L.m_box(b, "m1", min(11.54, ox + rp["pg"][1] - 0.19), pg_bar_y[0], max(63.485, ox + rp["pg"][1] + 0.19),
            pg_bar_y[1])

    # --- rtie_pair pins (cell coordinates from macros/passives/layout/gds/rtie_pair.json), Metal2 0.38 wide
    hw = 0.19
    ng_x, pg_x = ox + rp["ng"][1], ox + rp["pg"][1]
    dvss_x, dvdd_x = ox + rp["dvss"][1], ox + rp["dvdd"][1]
    top = oy + rh
    # ng: down to the ng Metal1 bar
    L.m_box(b, "m2", ng_x - hw, ng_bar_y[0], ng_x + hw, oy + 0.2)
    L.via(b, Box(ng_x - hw, ng_bar_y[0], ng_x + hw, ng_bar_y[1]), "m1", "m2")
    # pg: down across the ng bar (Metal2 over Metal1) to the pg Metal1 bar
    L.m_box(b, "m2", pg_x - hw, pg_bar_y[0] + 0.2, pg_x + hw, oy + 0.2)
    if defect != "open_pg":
        L.via(b, Box(pg_x - hw, pg_bar_y[0] + 0.2, pg_x + hw, pg_bar_y[1]), "m1", "m2")
    if defect == "short":
        L.m_box(b, "m1", 40.0, pg_bar_y[0], 40.5, ng_bar_y[1])
    # dvdd: Via2 pad straight above the pin, under the DVDD rail (Metal3 y 206-229)
    L.m_box(b, "m2", dvdd_x - hw, top - 0.2, dvdd_x + hw, top + 0.6)
    L.via(b, Box(dvdd_x - hw, top + 0.6, dvdd_x + 1.6, 228.4), "m2", "m3")
    # dvss: Metal2 up to the DVSS rail (Metal3 y 230-245), Via2 pad there
    L.m_box(b, "m2", dvss_x - hw, top - 0.2, dvss_x + hw, 233.0)
    L.via(b, Box(dvss_x - 1.0, 233.0, dvss_x + hw, 238.0), "m2", "m3")

    # --- ana riser to the core edge
    if ana_riser:
        L.m_box(b, "m2", 36.975, 309.0, 37.975, 350.0)
        L.label(b, "m2", 37.475, 349.6, "ana")
    return {"rtie": rtie_at, "pad": pad}


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        L.ROOT, "macros/gf180mcu_IOPadSingle2Diff/layout/klayout/s2d_pad_in.gds.gz")
    b = L.Builder("s2d_pad_in")
    build(b, sys.argv[2] if len(sys.argv) > 2 else None)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    b.write(out)
    print("wrote", out, b.cell.dbbox())


if __name__ == "__main__":
    main()
