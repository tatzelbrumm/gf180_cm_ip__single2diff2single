#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Ring-widened wide output pad (L2_integration_TASK "Finalizing the layouts"): l2-input-pad's
make_pad_lohi.build() applied to g1-pad-devices' gf180_cm_io__asig_out_w4_4 (the output pad has the same rail chain
and the same tap ring, checked). The VSS tap ring of 3LM_METAL_RAIL moves out to the cell edges, the 0/0 boxes of the
rail cells cover the full width, the Metal3..Metal5 bands are untouched.

Names: top cell gf180_cm_io__asig_out_wr<lo>_<hi>; the copied rail cells get the suffix _wro<lo>_<hi> ("o": output
pad), so that they cannot clash with the input pad's _wr<lo>_<hi> copies when the harness merges the GDS.

    python3 scripts/l2_output_pad/make_pad_wr.py [lo hi]
      -> macros/gf180mcu_IOPadDiff2Single/layout/klayout/gf180_cm_io__asig_out_wr<lo>_<hi>.gds.gz
"""
import os
import sys

R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, os.path.join(R, "macros", "gf180mcu_IOPadSingle2Diff", "scripts", "layout"))
import make_pad_lohi as M

M.SRC = os.path.join(R, "macros/gf180_cm_io/layout/gf180_cm_io__asig_out_w4_4.gds.gz")
M.SRC_TOP = "gf180_cm_io__asig_out_w4_4"


def build(lo, hi):
    ly, name = M.build(lo, hi)
    top = ly.cell(name)
    top.name = f"gf180_cm_io__asig_out_wr{lo}_{hi}"
    tag, otag = f"_wr{lo}_{hi}", f"_wro{lo}_{hi}"
    for c in ly.each_cell():
        if "RAIL" in c.name and c.name.endswith(tag):
            c.name = c.name[: -len(tag)] + otag
    return ly, top.name


def main():
    lo, hi = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (4, 4)
    ly, name = build(lo, hi)
    out = os.path.join(R, f"macros/gf180mcu_IOPadDiff2Single/layout/klayout/{name}.gds.gz")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    ly.write(out)
    print(f"wrote {out}: cell {name}; rail cells {sorted(c.name for c in ly.each_cell() if 'RAIL' in c.name)}; "
          f"top cells {[c.name for c in ly.top_cells()]}")


if __name__ == "__main__":
    main()
