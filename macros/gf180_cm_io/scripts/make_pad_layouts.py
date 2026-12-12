# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Delivered layouts of the gutted pads, from the gutted GDS of scripts/pad_gut.

  1. (output pad only) the output block comp018green_out_paddrv_24T in the base cell is replaced, at the same
     placement, by a static copy of the PCell esd_outdrv (scripts/pcells, library gf180_cm_esd) with replica legs;
  2. the 17 stub labels (Metal2 text 36/10: ng0..ng7, pg0..pg7, ana) move from the base cell to the pad's top cell,
     same positions, renamed where a stub carries a replica terminal (ng2, ng3 -> nrep; pg3 -> prep), so that they
     are top-level pins for extraction and for the harness;
  3. the cells that gutting left unreferenced (extra top cells, and the replaced PDK block's tree) are deleted;
     orphaned pin boxes (added 2026-12-03, coordinator, from l2-output-pad's floating-Metal2 finding): the top cell
     keeps the 36/10 boxes of the digital pins of the stock pad (in_c: PU PD Y; bi_24t: CS PU PD IE SL A OE Y) at the
     core edge, while gutting removed the Metal2 36/0 stubs under them and their texts; Magic reads each as a floating
     Metal2 island. Every top-cell 36/10 box or polygon with no 36/0 under it (flat, all cells) is deleted; texts and
     every other shape stay;
  4. rail straps (added 2026-12-01 after the harness's pad-frame LVS): gutting removed what joined the supply bands
     of one net inside the pad, so DVDD fell into 4 groups, DVSS 3 and VDD 2 (scripts/rail_groups.py). Three vertical
     Metal2 straps in the pad's top cell, each with Via2 under every Metal3 band of its net only, join them again:
     VDD at the left edge, DVDD and DVSS at the right edge, outside the free zone (STRAPS below);
  5. (--wide n, wide pads, docs/launch/COMMON_RULES.md "Wide pads", owner 2026-12-01 22:25) the pad grows
     SYMMETRICALLY by n whole fill10 stripes on each side: rails-only copies of the PDK stripe gf180mcu_ocd_io__fill10
     (Metal3, Via3, Metal4, Via4, Metal5 kept: the ring's rails continue; cell gf180_cm_io__fill10_rails) at pad-local
     x -10(k+1) and 75+10k, k = 0..n-1. The pad itself is unchanged in its own coordinates (bond pad, stubs, replica
     legs, resistor-and-diode block, rail straps, core-side pins); PR boundary (-10n, 0, 75+10n, 350); the top cell
     is renamed <top>_w<n>_<n>, as custom_pads/tools/make_wide_pad.py of the harness patch (branch
     claude/padframe-fillers, fork_patches/0001) names and builds it. --wide lo,hi takes different counts per side
     (cell <top>_w<lo>_<hi>). --wide-onesided n10[,n5] is the one-sided build of commit d1c6569 (n10 fill10 + n5 fill5
     stripes at x 75.. only, cell <top>_w), kept available on the owner's request; the pads in use are the symmetric
     ones (--wide 4).

usage: python3 -I make_pad_layouts.py <gutted.gds.gz> <top> <out.gds[.gz]> [<n_replica> <p_replica> [open]] [--no-straps]
                                      [--wide <n> | --wide <lo>,<hi> | --wide-onesided <n10>[,<n5>]]
  e.g. ... gf180_cm_io__asig_out.gds.gz gf180_cm_io__asig_out out.gds.gz 1 2
"""
import os
import sys

import klayout.db as kdb

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../../../scripts/pcells"))
STUBS = [f"ng{i}" for i in range(8)] + [f"pg{i}" for i in range(8)] + ["ana"]
TXT = (36, 10)
# rail straps, pad coordinates (um): net: (x0, x1, y0, y1, Metal3 bands of that net the strap taps)
STRAPS = {
    "VDD": (0.75, 1.95, 254.0, 317.0, [(254.0, 261.0), (310.0, 317.0)]),
    "DVDD": (72.1, 72.9, 210.1, 341.0, [(206.0, 229.0), (262.0, 285.0), (294.0, 301.0), (334.0, 341.0)]),
    "DVSS": (73.3, 74.1, 230.0, 348.39, [(230.0, 245.0), (286.0, 293.0), (302.0, 309.0), (326.0, 333.0),
                                         (342.0, 348.39)]),
}
V2, V2PITCH, V2INSET = 0.26, 0.71, 0.3      # Via2 size and pitch as the pad library's arrays; inset from band edges


def add_rail_straps(ly, top):
    m2, v2 = ly.layer(36, 0), ly.layer(38, 0)
    # the bands are not solid everywhere (notches); a Via2 goes only where Metal3 covers it by 0.06 um all round
    m3 = kdb.Region(top.begin_shapes_rec(ly.layer(42, 0))).merged()
    enc = int(round(0.06 / ly.dbu))
    for net, (x0, x1, y0, y1, bands) in STRAPS.items():
        top.shapes(m2).insert(kdb.DBox(x0, y0, x1, y1))
        ncol = max(1, int((x1 - x0 - 2 * 0.06 + V2PITCH - V2) // V2PITCH))
        xs = [(x0 + x1) / 2 + (k - (ncol - 1) / 2) * V2PITCH for k in range(ncol)]
        nv = 0
        for b0, b1 in bands:
            lo, hi = max(b0, y0) + V2INSET, min(b1, y1) - V2INSET
            y = lo
            while y + V2 <= hi + 1e-9:
                for xc in xs:
                    vb = kdb.DBox(xc - V2 / 2, y, xc + V2 / 2, y + V2)
                    if (kdb.Region(vb.to_itype(ly.dbu).enlarged(enc, enc)) - m3).is_empty():
                        top.shapes(v2).insert(vb)
                        nv += 1
                y += V2PITCH
        print(f"rail strap {net}: Metal2 x {x0}-{x1}, y {y0}-{y1}, {nv} Via2 under {len(bands)} bands")


def drop_orphan_pin_boxes(ly, top):
    """delete the top cell's 36/10 boxes/polygons that have no Metal2 36/0 under them (step 3); returns their boxes"""
    li = ly.layer(*TXT)
    m2 = kdb.Region(top.begin_shapes_rec(ly.layer(36, 0))).merged()
    dropped = []
    for sh in list(top.shapes(li).each()):
        if sh.is_text() or not (sh.is_box() or sh.is_polygon() or sh.is_path()):
            continue
        if (m2 & kdb.Region(sh.polygon)).is_empty():
            dropped.append(sh.dbox)
            top.shapes(li).erase(sh)
    return dropped


def replica_names(nrep, prep):
    m = {}
    for leg in nrep:
        m[f"ng{2 * leg}"] = m[f"ng{2 * leg + 1}"] = "nrep"
    # PMOS leg k -> stubs (from the gate map, macros/gf180_cm_io/README.md): P0 pg0, P1 pg1+pg2, P2 pg3, P3 pg4,
    # P4 pg5+pg6, P5 pg7
    pmap = {0: ["pg0"], 1: ["pg1", "pg2"], 2: ["pg3"], 3: ["pg4"], 4: ["pg5", "pg6"], 5: ["pg7"]}
    for leg in prep:
        for s in pmap[leg]:
            m[s] = "prep"
    return m


RAIL_LAYERS = [(42, 0), (40, 0), (46, 0), (41, 0), (81, 0)]
PDK_IO_GDS = os.path.join(os.environ.get("PDK_ROOT", "/foss/pdks"), os.environ.get("PDK", "gf180mcuD"),
                          "libs.ref", "gf180mcu_ocd_io", "gds", "gf180mcu_ocd_io.gds")


def rails_only_cell(ly, src, name, new_name):
    """Flat copy of a PDK filler with only the rail layers (Metal3, Via3, Metal4, Via4, Metal5)."""
    sc = src.cell(name)
    c = ly.create_cell(new_name)
    for l, d in RAIL_LAYERS:
        it = sc.begin_shapes_rec(src.layer(l, d))
        tl = ly.layer(l, d)
        while not it.at_end():
            sh = it.shape()
            if sh.is_box():
                c.shapes(tl).insert(sh.box.transformed(it.trans()))
            elif not sh.is_text():
                c.shapes(tl).insert(sh.polygon.transformed(it.trans()))
            it.next()
    return c


def widen(ly, top, lo, hi=None):
    hi = lo if hi is None else hi
    src = kdb.Layout(); src.read(PDK_IO_GDS)
    c10 = rails_only_cell(ly, src, "gf180mcu_ocd_io__fill10", "gf180_cm_io__fill10_rails")
    u = 1.0 / ly.dbu
    xs = [-10.0 * (k + 1) for k in range(lo)] + [75.0 + 10.0 * k for k in range(hi)]
    for x in xs:
        top.insert(kdb.CellInstArray(c10.cell_index(), kdb.Trans(int(round(x * u)), 0)))
    top.shapes(ly.layer(0, 0)).clear()                                  # the 75 um boundary of the pad ...
    top.shapes(ly.layer(0, 0)).insert(kdb.DBox(-10.0 * lo, 0, 75.0 + 10.0 * hi, 350.0))   # ... becomes the wide one
    top.name = f"{top.name}_w{lo}_{hi}"
    print(f"widened: {lo} + {hi} fill10_rails stripes (x {-10 * lo}-0 and 75-{75 + 10 * hi}), cell {top.name}, "
          f"abutment {-10 * lo} 0 {75 + 10 * hi} 350")


def widen_onesided(ly, top, n10, n5):
    """One-sided widening of commit d1c6569 (kept on the owner's request): n10 x fill10 + n5 x fill5 rails-only stripes
    at x 75.. only, cell <top>_w. Superseded as the default by the symmetric --wide."""
    src = kdb.Layout(); src.read(PDK_IO_GDS)
    c10 = rails_only_cell(ly, src, "gf180mcu_ocd_io__fill10", "gf180_cm_io__fill10_rails") if n10 else None
    c5 = rails_only_cell(ly, src, "gf180mcu_ocd_io__fill5", "gf180_cm_io__fill5_rails") if n5 else None
    u = 1.0 / ly.dbu
    x = 75.0
    for _ in range(n10):
        top.insert(kdb.CellInstArray(c10.cell_index(), kdb.Trans(int(round(x * u)), 0))); x += 10.0
    for _ in range(n5):
        top.insert(kdb.CellInstArray(c5.cell_index(), kdb.Trans(int(round(x * u)), 0))); x += 5.0
    top.shapes(ly.layer(0, 0)).clear()                                  # the 75 um boundary of the pad ...
    top.shapes(ly.layer(0, 0)).insert(kdb.DBox(0, 0, x, 350.0))      # ... replaced by that of the wide cell
    top.name = top.name + "_w"
    print(f"widened: {n10} x fill10_rails + {n5} x fill5_rails at x 75-{x:g}, cell {top.name}, width {x:g} um")


def main():
    straps = "--no-straps" not in sys.argv
    sys.argv = [a for a in sys.argv if a != "--no-straps"]
    wide = onesided = None
    if "--wide" in sys.argv:
        k = sys.argv.index("--wide")
        wide = [int(v) for v in sys.argv[k + 1].split(",")]
        del sys.argv[k:k + 2]
    if "--wide-onesided" in sys.argv:
        k = sys.argv.index("--wide-onesided")
        w = [int(v) for v in sys.argv[k + 1].split(",")]
        onesided = (w[0], w[1] if len(w) > 1 else 0)
        del sys.argv[k:k + 2]
    src, top_name, out = sys.argv[1:4]
    nrep = [int(v) for v in sys.argv[4].split(",") if v] if len(sys.argv) > 4 else []
    prep = [int(v) for v in sys.argv[5].split(",") if v] if len(sys.argv) > 5 else []
    diode = not (len(sys.argv) > 6 and sys.argv[6] == "open")
    ly = kdb.Layout(); ly.read(src)
    top = ly.cell(top_name)
    base = ly.cell(top_name + "_base")
    binst = [i for i in top.each_inst() if i.cell_index == base.cell_index()][0]
    rename = {}
    if nrep or prep:
        import esd_pcells
        esd_pcells.load()
        old = [i for i in base.each_inst() if i.cell.name.startswith("comp018green_out_paddrv_")][0]
        tmpl = old.cell.name.rsplit("_", 1)[1]
        pc = ly.create_cell("esd_outdrv", esd_pcells.LIBRARY, {"template": tmpl, "n_replica": ",".join(map(str, nrep)),
                                                                "p_replica": ",".join(map(str, prep)), "diode": diode})
        status = pc.pcell_parameters_by_name().get("status", "ok")
        if status != "ok":
            raise SystemExit(f"esd_outdrv refused: {status}")
        sc = ly.cell(ly.convert_cell_to_static(pc.cell_index()))
        sc.name = f"{top_name}_outdrv_{tmpl}_n{'_'.join(map(str, nrep))}_p{'_'.join(map(str, prep))}_" + \
                  ("diode" if diode else "open")
        base.insert(kdb.CellInstArray(sc.cell_index(), old.trans))
        print(f"replaced {old.cell.name} at {old.trans} by {sc.name}")
        old.delete()
        rename = replica_names(nrep, prep)
    li = ly.layer(*TXT)
    moved = []
    for sh in list(base.shapes(li).each()):
        if sh.is_text() and sh.text_string in STUBS:
            t = sh.text.transformed(binst.trans)
            name = rename.get(sh.text_string, sh.text_string)
            nt = kdb.Text(name, t.trans, t.size, t.font)
            nt.halign, nt.valign = t.halign, t.valign
            top.shapes(li).insert(nt)
            moved.append((sh.text_string, name, round(t.trans.disp.x * ly.dbu, 3), round(t.trans.disp.y * ly.dbu, 3)))
            base.shapes(li).erase(sh)
    for m in sorted(moved):
        print("label", *m)
    for b in sorted(drop_orphan_pin_boxes(ly, top), key=lambda b: (b.left, b.bottom)):
        print(f"orphan pin box 36/10 deleted: x {b.left:.3f}-{b.right:.3f} y {b.bottom:.3f}-{b.top:.3f}")
    if straps:
        add_rail_straps(ly, top)
    if wide:
        widen(ly, top, *wide)
    elif onesided:
        widen_onesided(ly, top, *onesided)
    for c in [c for c in ly.top_cells() if c.cell_index() != top.cell_index()]:
        print("pruned unreferenced cell tree", c.name)
        c.prune_cell()
    ly.write(out)
    print("wrote", out, "top cells:", [c.name for c in ly.top_cells()])


if __name__ == "__main__":
    main()
