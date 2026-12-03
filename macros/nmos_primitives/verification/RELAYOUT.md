# Re-layout with gates connected by abutment (docs/launch/PRIMITIVE_RELAYOUT_TASK.md, owner 2026-12-03)

One row per cell, added as each cell is done. Checks: `python3 scripts/primitives/nmos/run_nmos.py <cell>`
(PDK KLayout DRC, PDK KLayout LVS combine/check_ports, Magic DRC, netgen, negative test = reference with the
first device's W x 0.75 must not match). Renders: `render/<cell>_legible.png` (whole cell),
`render/<cell>_abutment.png` (zoom on the first gate abutment); layers: Poly2 red, COMP green, Contact white,
Metal1 blue, Via1 yellow, Metal2 pink, PR_bndry white.

| Cell | Before (um) | After (um) | Gate lines | Dummies before -> after | Checks | Negative |
| --- | --- | --- | --- | --- | --- | --- |
| `bg_npair_slot` | 39.04 x 33.31 (vertical stack) | 37.20 x 18.24 | 1 line `g`, L 10: * NA NB NB NA * | vss/vss/vss W 40 -> D = S = vss, G = g, W 10 | 4 / 4 PASS | PASS |
| `oa_triode_slot` | 113.62 x 7.53 | 13.20 x 24.16 | 1 line `vbr`, L 17.5: * MCS MCL MCL MCS * | vbr/vbr/vbr W 2 -> D = S = vss, G = vbr, W 2 | 4 / 4 PASS | PASS |
| `oa_npair_slot` | 93.38 x 12.43 | 66.74 x 25.46 | 3 lines `vnc`, L 2: * ABAABAABA * each (A M10, B M11), up/down/up | vres/vnc/vres W 10 -> D = S = vss, G = vnc, W 30 | 4 / 4 PASS | PASS |
| `nmirror_rb_slot` | 79.78 x 8.63 | 22.00 x 13.56 | 1 line `ni`, L 6: * NI NI NBP NI NBP NI NI SF SF * | vss/ni/vss W 2.4 -> same, W 2.4 | 4 / 4 PASS | PASS |
| `nmirror_bd_slot` | 71.02 x 8.03 | 23.80 x 12.66 | 1 line `bd`, L 6: * BD BD BM BM BM BM BD BD * | vss/bd/vss W 3 -> same, W 3 | 4 / 4 PASS | PASS |
| `nfold_rb_slot` | 36.94 x 17.43 | 47.38 x 27.02 | 2 lines `vbnc`: F F F F (L 2, 10 um islands) / BNC (L 15) | DFLD vdd/vbnc/vdd W 20 (on no sheet) -> none | 4 / 4 PASS | PASS |
| `ncasc_d2s_pad` | 42.92 x 16.73 | 56.30 x 23.00 | 2 lines `vbnc`, L 3: * CX CY CY CX * each, up/down | vss/vss/vss W 15 -> D = S = vss, G = vbnc, W 30 | 4 / 4 PASS | PASS |
| `ncasc_s2d_pad` | 23.24 x 22.83 | 47.38 x 21.00 | 2 lines `vbnc`, L 2: * CX CY * / * CXC CYC * | vss/vss/vss W 20 -> D = S = vss, G = vbnc, W 40 | 4 / 4 PASS | PASS |
| `nab_d2s_pad` | 25.46 x 23.18 | 35.86 x 19.90 | 2 lines, L 1: `vcn2` * NCL NCL NCA NCA NCA NCA NCL NCL * / `vabn` * FNL FNL FNL ABN RN2 * | vss/vss/vss W 11.25 -> D = S = vss, G = vcn2 (W 4) and vabn (W 7.25) | 4 / 4 PASS | PASS |
