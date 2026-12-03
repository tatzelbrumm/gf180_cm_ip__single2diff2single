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
