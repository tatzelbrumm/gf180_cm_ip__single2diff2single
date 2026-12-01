# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Delivered layouts of the gutted pads, from the gutted GDS of scripts/pad_gut.

  1. (output pad only) the output block comp018green_out_paddrv_24T in the base cell is replaced, at the same
     placement, by a static copy of the PCell esd_outdrv (scripts/pcells, library gf180_cm_esd) with replica legs;
  2. the 17 stub labels (Metal2 text 36/10: ng0..ng7, pg0..pg7, ana) move from the base cell to the pad's top cell,
     same positions, renamed where a stub carries a replica terminal (ng2, ng3 -> nrep; pg3 -> prep), so that they
     are top-level pins for extraction and for the harness;
  3. the cells that gutting left unreferenced (extra top cells, and the replaced PDK block's tree) are deleted.

usage: python3 -I make_pad_layouts.py <gutted.gds.gz> <top> <out.gds[.gz]> [<n_replica> <p_replica> [open]]
  e.g. ... gf180_cm_io__asig_out.gds.gz gf180_cm_io__asig_out out.gds.gz 1 2
"""
import os
import sys

import klayout.db as kdb

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../../../scripts/pcells"))
STUBS = [f"ng{i}" for i in range(8)] + [f"pg{i}" for i in range(8)] + ["ana"]
TXT = (36, 10)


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


def main():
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
    for c in [c for c in ly.top_cells() if c.cell_index() != top.cell_index()]:
        print("pruned unreferenced cell tree", c.name)
        c.prune_cell()
    ly.write(out)
    print("wrote", out, "top cells:", [c.name for c in ly.top_cells()])


if __name__ == "__main__":
    main()
