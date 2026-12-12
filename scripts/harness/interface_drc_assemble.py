#!/usr/bin/env python3
"""interface_drc_assemble.py: slot 16 and its two custom pads, placed as in harness run 11, without the rest of the chip
(session h-harness). For a DRC of the slot / pad interfaces in minutes instead of a full-chip run.

usage: python3 -I scripts/harness/interface_drc_assemble.py <slot_16.gds> <package pads dir> <out.gds>
  <package pads dir> = handoff/gf180_cm_slot16/pads (gf180mcu_IOPadSingle2Diff/*.gds.gz, gf180mcu_IOPadDiff2Single/*.gds.gz)

Placements (chip coordinates, um), read from run 11's final chip GDS (Tim's main fd1c3ba, chipalooza_artifacts_run11
782e564): slot_16 r0 at (375.76, 1755.65); pad frame r0 at (26, 26) with gf180mcu_IOPadSingle2Diff (s16_an[0]) r270 at
(0, 2062) and gf180mcu_IOPadDiff2Single (s16_an[1]) r270 at (0, 1892), i.e. r270 at (26, 2088) and (26, 1918) in the
chip. The assembly's top cell is slot16_interface; its coordinates are chip coordinates. Pad subcells whose names clash
with the slot's get the prefix the harness uses (U3_ for the input pad, U4_ for the output pad).
"""
import os, sys, glob
import klayout.db as kdb

PLACE = {"slot_16": kdb.DCplxTrans(1, 0, False, 375.76, 1755.65),
         "gf180mcu_IOPadSingle2Diff": kdb.DCplxTrans(1, 270, False, 26, 2088),
         "gf180mcu_IOPadDiff2Single": kdb.DCplxTrans(1, 270, False, 26, 1918)}
PREFIX = {"gf180mcu_IOPadSingle2Diff": "U3_", "gf180mcu_IOPadDiff2Single": "U4_"}


def main():
    slot, pads, out = sys.argv[1:4]
    ly = kdb.Layout(); ly.dbu = 0.001                       # the GDS database unit of slot_16 and the pads
    top = ly.create_cell("slot16_interface")
    srcs = [("slot_16", slot)] + [(c, glob.glob(os.path.join(pads, c, c + ".gds*"))[0]) for c in PREFIX]
    for name, path in srcs:
        src = kdb.Layout(); src.read(path)
        sc = src.cell(name)
        if sc is None:
            sys.exit(f"{path}: no cell {name}")
        if abs(src.dbu - ly.dbu) > 1e-9:
            sys.exit(f"{path}: dbu {src.dbu} != {ly.dbu}")
        tree = {sc.cell_index()} | set(sc.called_cells())
        for ci in tree:                                     # rename clashes before copying
            c = src.cell(ci)
            if ci != sc.cell_index() and ly.has_cell(c.name) and name in PREFIX:
                c.name = PREFIX[name] + c.name
        tgt = ly.create_cell(name)
        tgt.copy_tree(sc)
        top.insert(kdb.DCellInstArray(tgt.cell_index(), PLACE[name]))
        print(f"{name}: {path} placed {PLACE[name]}; box in chip {PLACE[name] * sc.dbbox()}")
    names = [c.name for c in ly.each_cell()]
    dup = {n for n in names if names.count(n) > 1}
    if dup:
        sys.exit(f"duplicate cell names after copy: {sorted(dup)[:10]}")
    ly.write(out)
    print("wrote", out, "top cell slot16_interface, box", top.dbbox())


if __name__ == "__main__":
    main()
