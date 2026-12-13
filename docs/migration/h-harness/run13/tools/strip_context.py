#!/usr/bin/env python3
"""strip_context.py <chip.gds.gz>: (run 13, h-harness, scratch only) the effect of Tim's bf693ae
`gds stripglob *CONTEXT_INFO*`, which needs Magic 8.3.711 (this container: 8.3.706): keep only the cell tree of the
chip's top cell gf180mcu_ocd_chipalooza; KLayout's $$$CONTEXT_INFO$$$ cells (from slots 1 and 12) and any cell only
they use are dropped. The input is kept as <chip>.gds.gz.with_context."""
import os, shutil, sys
import klayout.db as kdb
p = sys.argv[1]
ly = kdb.Layout(); ly.read(p)
top = ly.cell("gf180mcu_ocd_chipalooza")
keep = {top.cell_index()} | set(top.called_cells())
drop = [c for c in ly.each_cell() if c.cell_index() not in keep]
print("top cells before:", [c.name for c in ly.top_cells()])
print("dropping", len(drop), "cells:", [c.name for c in drop][:20])
for c in drop:
    ly.delete_cell(c.cell_index())
print("top cells after:", [c.name for c in ly.top_cells()])
shutil.copyfile(p, p + ".with_context")
opt = kdb.SaveLayoutOptions(); opt.format = "GDS2"; opt.gds2_write_timestamps = False
ly.write(p, opt)
