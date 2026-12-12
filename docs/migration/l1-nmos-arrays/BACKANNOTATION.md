# Back-annotation from l1-nmos-arrays (layout-forced changes)

Rule 7 of `docs/launch/L2_REJOIN_STRETTO_TASK.md`: a finger split, a series device, a merged dummy or a size forced
by the layout is listed here, and goes into the block's xschem sheet. Total W and L of every device are those of the
sheets unless a row says otherwise.

## Task R step 1 (owner decisions 8 Dec; claude/l1-nmos-arrays e171c992, 0e6bbdd3, e551c772, 9b06492a)

| Cell | Device / sheet | Change | Sheet action |
| --- | --- | --- | --- |
| `nfold_rb_slot` | F (`vref_s2d_rb`), 40 / 2 um | one 40 um island instead of four of 10 um: **nf 4 -> 1** | nf = 1 |
| `bg_npair_slot` | end dummies, G = `g`, D = S = `vss` | 1 um islands: **W 2 um** in total (was 10) | only if the sheet carries them |
| `oa_npair_slot` | end dummies, G = `vnc`, D = S = `vss` | **W 6 um** in total, three lines (was 9.99) | the same |
| `nmirror_bd_slot` | end dummies, G = `bd`, D = S = `vss` | **W 2 um** (was 3) | the same |
| `ncasc_d2s_pad` | end dummies, G = `vbnc`, D = S = `vss` | **W 4 um**, two lines (was 15) | the same |
| `ncasc_s2d_pad` | end dummies, G = `vbnc`, D = S = `vss` | **W 4 um**, two lines (was 20) | the same |
| `nab_d2s_pad` | end dummies, G = `vcn2` / `vabn`, D = S = `vss` | **W 2 + 2 um** (was 4 / 7.25) | the same |
| `nsw_s2d_pad`, `nen_s2d_pad` | none | no guard ring; the block supplies the substrate tap. Devices unchanged | none (the block's LVS ties the bulk) |
| `nmirror_tree_s2d_pad` | none | no west ring side; abuts `nsink_s2d_pad`'s east ring. Devices unchanged | none |

## Earlier layout decisions (also in `PRIMITIVES.md`, "Sizes and where they come from")

| Cell | Device | Layout | Sheet |
| --- | --- | --- | --- |
| `oa_triode_slot` | MCS, MCL 2 / 17.5 um | nf 2 (2 x 1 um) | nf 1 |
| `ncasc_d2s_pad` | CX, CY 30 / 3 um | nf 4 (4 x 7.5 um) | nf 2 |
| `nsink_d2s_pad` | XSX, XSY 36 / 6 um | nf 8 | nf 6 (taken over by g2-output-pad) |
| `nen_s2d_pad` | KP 1 / 50 um | two series devices of 1 / 25 um, node `kpm` | one device L 50 |
| `nmirror_tree_rb` | MDTN6 2 / 6, MDTN7 2.4 / 6 | nf 2 each (end islands); LVS merges them (same terminals) into W 4.4 um | nf 1 each |
| `nmirror_tree_*` | NBPC 2.4 / 6 | 2 x 1.2 um, own strip | nf 1 |
