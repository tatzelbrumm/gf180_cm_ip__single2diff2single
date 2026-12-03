# Re-layout with gates connected by abutment (docs/launch/PRIMITIVE_RELAYOUT_TASK.md, owner 2026-12-03)

One row per cell, added as each cell is done. Checks: `python3 scripts/primitives/nmos/run_nmos.py <cell>`
(PDK KLayout DRC, PDK KLayout LVS combine/check_ports, Magic DRC, netgen, negative test = reference with the
first device's W x 0.75 must not match). Renders: `render/<cell>_legible.png` (whole cell),
`render/<cell>_abutment.png` (zoom on the first gate abutment); layers: Poly2 red, COMP green, Contact white,
Metal1 blue, Via1 yellow, Metal2 pink, PR_bndry white.

| Cell | Before (um) | After (um) | Gate lines | Dummies before -> after | Checks | Negative |
| --- | --- | --- | --- | --- | --- | --- |
| `bg_npair_slot` | 39.04 x 33.31 (vertical stack) | 36.28 x 17.32, single ring | 1 line `g`, L 10: * NA NB NB NA * | vss/vss/vss W 40 -> D = S = vss, G = g, W 10 | 4 / 4 PASS | PASS |
| `oa_triode_slot` | 113.62 x 7.53 | 12.28 x 23.24, single ring | 1 line `vbr`, L 17.5: * MCS MCL MCL MCS * | vbr/vbr/vbr W 2 -> D = S = vss, G = vbr, W 2 | 4 / 4 PASS | PASS |
| `oa_npair_slot` | 93.38 x 12.43 | 58.25 x 16.10 (compact), single ring | 3 lines `vnc`, L 2: * ABAABAABA * each (A M10, B M11), up/down/up, shared buses between facing lines | vres/vnc/vres W 10 -> D = S = vss, G = vnc, W 9.99 | 4 / 4 PASS | PASS |
| `nmirror_rb_slot` | 79.78 x 8.63 | 21.08 x 12.64, single ring | 1 line `ni`, L 6: * NI NI NBP NI NBP NI NI SF SF * | vss/ni/vss W 2.4 -> same, W 2.4 | 4 / 4 PASS | PASS |
| `nmirror_tree_rb` (new) | (`nmirror_rb_slot` 21.08 x 12.64 with SF) | 20.28 x 10.53 (compact), single ring | 1 line `ni`, L 6: MDTN7 MDTN6 NI NI NBP NI NBP NI NI MDTN6 MDTN7 | MDTN7 (2 x 1.2) and MDTN6 (2 x 1.0): D = S = vss, G = ni, as on the sheet | 4 / 4 PASS | PASS |
| `nmirror_bd_slot` | 71.02 x 8.03 | 22.88 x 11.74, single ring | 1 line `bd`, L 6: * BD BD BM BM BM BM BD BD * | vss/bd/vss W 3 -> same, W 3 | 4 / 4 PASS | PASS |
| `nfold_rb_slot` | 36.94 x 17.43 | 44.96 x 6.84 (compact), single ring | 1 line `vbnc`: F F F F (L 2, 10 um islands); BNC out of the cell (owner), l2-slot places it | DFLD vdd/vbnc/vdd W 20 (on no sheet) -> removed (owner) | 4 / 4 PASS | PASS |
| `ncasc_d2s_pad` | 42.92 x 16.73 | 44.84 x 15.12 (compact), single ring | 2 lines `vbnc`, L 3: * CX CY CY CX * each, up/down, ONE set of centre buses | vss/vss/vss W 15 -> D = S = vss, G = vbnc, W 15 | 4 / 4 PASS | PASS |
| `ncasc_s2d_pad` | 23.24 x 22.83 | 34.96 x 14.44 (compact), single ring | 2 lines `vbnc`, L 2: * CX CY * / * CXC CYC *, ONE set of centre buses | vss/vss/vss W 20 -> D = S = vss, G = vbnc, W 20 | 4 / 4 PASS | PASS |
| `nab_d2s_pad` | 25.46 x 23.18 | 32.54 x 12.44 (compact), single ring | 2 lines, L 1, both down: `vcn2` * NCL NCL NCA NCA NCA NCA NCL NCL * / `vabn` * FNL FNL FNL ABN RN2 *, `ndl` / `nda` shared in the centre | vss/vss/vss W 11.25 -> D = S = vss, G = vcn2 (W 4) and vabn (W 7.25) | 4 / 4 PASS | PASS |

Owner decisions (2026-12-03, relayed by the coordinator): dummies on a gate line take the line's gate net
(D = S as drawn), whichever is more compact, for all cells; DFLD is removed; the five cells that grew
(`oa_npair_slot`, `nfold_rb_slot`, `ncasc_d2s_pad`, `ncasc_s2d_pad`, `nab_d2s_pad`) take the compact form under
their original names (`COMPACT.md`). Rerun: `python3 scripts/primitives/nmos/run_nmos.py <the nine cells>`.
Owner, 2026-12-03 ~01:35 UTC (migration 67245e31):
- BNC leaves `nfold_rb_slot`; l2-slot places it as a single transistor.
- All nine cells have a single-contact-row guard ring (0.38 um); see `RING.md`, LU.3 checked.
- New cell `nmirror_tree_rb` (owner decision 3: SF separate from NI; coordinator 2026-12-03): the `bias_tree_rb` tree
  of g2-slot 11839d6e without SF; l2-slot places SF as a single transistor. `nmirror_rb_slot` is retired once
  `nmirror_tree_rb` is accepted. Accepted at 6a567e6a; `nmirror_rb_slot` retired (`../RETIRED.md`).
