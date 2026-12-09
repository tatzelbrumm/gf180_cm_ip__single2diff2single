# l1 state for the output strip after the owner's reviews of 9 Dec (planning data, no layout yet)

Owner, 9 Dec (relayed by l1-nmos-arrays): "update their data but not to start their layout quite yet."

- **What this file is:** planning data only.
- **The layout as accepted (0a6e1678, migration 5d34765f):** unchanged. Its builder still reads the cells it was built
  from.
- **When layout is released:** the new cells are taken from the l1 branches / `migration` and `build_strip.py` is
  adapted.

## NMOS (l1-nmos-arrays, `claude/l1-nmos-arrays` ce250b0a; released by the owner for the l2 data, not yet on `migration`)

Outlines and pin nets from `macros/nmos_primitives/layout/<cell>.json`:
- The buses are only as long as their landings.
- Pins are labels on the bus; they may be moved anywhere, inside the cell too (owner).
- In gate lines every finger is its own island: m = n on the sheet; junction areas come from the extraction.

| cell | used in the strip as | outline (um) | was | pin nets | devices that leave the cell (placed at this level) |
| --- | --- | --- | --- | --- | --- |
| `nmirror_tree_pad` | Xtree | 23.38 x 19.32 | 59.24 x 27.16 | ni, vabp, vbp, vbpc, vss | **BN** (vbn diode, one 6 / 6 transistor, as the sheet) |
| `nsink_d2s_pad` | Xsink | 46.04 x 19.58 (two lines, ring with two contact rows) | 58.46 x 24.91 | vbn, vss, x, y | - |
| `ncasc_d2s_pad` | Xncasc | 39.34 x 14.46 (no vss bus for the dummies) | 39.34 x 15.12 | b, l1, vbnc, vss, x, y | - |
| `nab_d2s_pad` | not in the strip (the strip uses `d2s_nab_slot`, NCL / FNL only) | 27.29 x 12.44 | - | - | - |
| `nmisc_d2s_pad` | the strip uses `d2s_nmisc4` (derived) | 53.87 x 5.24 (PDE1, PDE2 on one `en_3v3` line) | - | en_3v3, vss | **DC1, DC2, DC3 (2 / 2), IEN, TGN, TDN, SABN (L 0.7), BNC (1 / 12)** |

Consequences for the strip:
- **Devices placed at this level:** BN and the nmisc devices above become single transistors here. `d2s_nmisc4` is
  replaced by `nmisc_d2s_pad` (PDE1 / PDE2) plus those transistors; SABN is not in the slot part (pad part).
- **Back-annotation:** dummies of the tree, sink and cascodes; m = n for gate-line fingers. Per l1-nmos-arrays'
  `BACKANNOTATION.md` (first two sections).
- **Floorplan:** the tree (23.4 x 19.3) and the sink (46.0 x 19.6) are now small enough to sit in the north lane beside
  the units, so the sink and tree columns of T9 can go. To be re-planned with `plan_rejoin.py` when layout is released.

## PMOS (l1-pmos-arrays, owner reviewing; not released)

- The unit arrays split into input-pair and tail-source primitives.
- Loads and load cascodes rotated for gate abutment.
- No outlines yet: wait for the owner's release.

## Passives (l1-passives, `claude/l1-passives` 3843234e)

- **`deg_r4_ab`:** 26.80 x 42.45. All a and b pins on the top edge (Metal2 stubs at y 42.25: a0 2.9, a1 5.7, a2 8.5,
  a3 11.3, b3 14.1, b2 16.9, b1 19.7, b0 22.5). Tap strip at the bottom; this level routes the b nets.
- **`d2s_rsa` / `d2s_rsb`** (pad cell, my rpair calls): two Via1 per pin connection, outline unchanged.

## Owner's rule for l2 (9 Dec)

- Pin positions of l1 cells are suggestions.
- Full-width Metal2 buses are to be removed at the l2 level at the latest.
- Nets may be connected wherever their bus or strap is, inside a cell too.
