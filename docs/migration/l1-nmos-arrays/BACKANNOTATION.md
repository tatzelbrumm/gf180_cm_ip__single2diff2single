# Back-annotation from l1-nmos-arrays (layout-forced changes)

Rule 7 of `docs/launch/L2_REJOIN_STRETTO_TASK.md`: a finger split, a series device, a merged dummy or a size forced
by the layout is listed here, and goes into the block's xschem sheet. Total W and L of every device are those of the
sheets unless a row says otherwise.

## Receiver NMOS of bias_dist_pd (13 Dec; now `bd_nmos`, all three receivers in one array; the rows below hold for it)

| Cell | Device / sheet (`bias_dist_pd`, g2-slot 1c3f2489) | Change | Sheet action |
| --- | --- | --- | --- |
| both | MN1_x, MN2_x 6 / 6 nf 1 | two islands of 3 / 6 um each (common centroid MN1 MN2 MN2 MN1): **nf 2** (separate islands: m = 2) | nf 2 (or m 2) |
| both | (new) end dummies | 2 x 1 / 6 um, D = S = `vss`, G = `iin_x`, per receiver | add, or leave to LVS (they merge to one device W 2 / L 6 per receiver) |
| `bd_rx_nmos` | MSN_x 1 / 1 | not in the cell: l2-slot places it | none |
| `bd_rx_nmos_sw` | MSN_x 1 / 1 | in the cell, on its own line | none |

## Second review of 9 Dec (dummies, placement, break-ups)

| Cell | Device / sheet | Change | Sheet action |
| --- | --- | --- | --- |
| `nmirror_tree_pad` | BN (`vbn` diode, 6 / 6, `bias_tree_pd`) | **out of the cell** (another gate, another bias line): the l2 stage places it as one 6 / 6 transistor, as the sheet has it | instance moves to the block sheet / layout |
| `nmirror_tree_pad` | NI, NBP, NABP (legs of 2 x 1.5 / 6), NBPC 2 x 1.2 | 2 x 4 leg pattern on two lines, NBPC at the array ends inside the dummies; dummies 1.2 + 1.5 per line (were 6 x 1.0 + 2 x 1.5) | m = finger count (unchanged) |
| `nmirror_tree_slot` | BN (was 2 legs = 4 x 1.5 / 6 on its own line) | **out of the cell**, one 6 / 6 transistor as the sheet (nf 1; narrow fingers had raised I_Q, l2-output-pad BACKANNOTATION item 10) | as above |
| `nmirror_tree_slot`, `nmirror_tree_s2d_pad` | NBPC 2 x 1.2 / 6 | at both ends of the matched array, inside the dummies (was after the east dummy); dummies 2 x 1.2 | none |
| `nmirror_tree_rb` | MDTN6 (2 / 6, D = S = `vss`) | **not drawn** (one dummy per side, MDTN7, the one with the matching width) | delete MDTN6 from `pad_ref_rb.spice` |
| `nmirror_rb_slot` | SF (`vref`, 2 x 1.0 / 6) | at both ends of the array inside the dummies; dummies 2 x 1.0 (SF width) | none (cell back in the build; see RETIRED.md) |
| `nsink_d2s_pad` | SX, SY (8 x 4.5 / 6 each) | two lines SX SY SY SX / SY SX SX SY in legs; no dummy leg in the middle; dummies 4 x 1.0 (were 6 x 1.0 + 2 x 4.5); ring with two contact rows (LU.7) | dummy W only |
| `nsink_s2d_pad`, `_narrow`, `_el` | BN 6 / 6 and the one full-size dummy | together in the middle of the array (were at a row edge) | none |
| `oa_nsmall_slot` | SKS (1 / 1, `en_b`), MS3 (0.5 / 2, `ks`) | **out of the cell** (l2 places them); MC10 and MS2 (10 / 1, `vbr`) on one gate line | instances move to the block sheet / layout |
| `bg_nsmall_slot` | MS2 (10 / 1), SKS (1 / 1), MS3 (0.5 / 2) | cell **retired**: three single transistors of different size, the l2 stage places them | the same |
| `nsw_rb_slot` | TDN, SPD (2), TGN | unchanged; a staging cell, the l2 stage breaks it up (owner) | when l2 places them |
| all gate-line cells | S / D connections | via strips over the full contact line; same-net neighbours share one contact line; gate connections 2-3 vias where there is room; buses only as long as their landings | none (PEX) |

## Rework, owner corrections of 9 Dec (gate lines, multi-via stubs, devices out of the arrays)

Finger W and L of every matched device are unchanged. In a gate line every finger is its own COMP island with its own
source and drain contact row (no diffusion shared between neighbouring fingers): on the sheet a device of n fingers
becomes **m = n** (separate islands) instead of nf = n, and its junction areas (AS / AD, PS / PD) come from the
extraction, not from the nf formula. Dummies: end dummies 1 um wide (D = S = `vss`, G = the line's gate), pattern
dummies keep the device width.

| Cell | Device / sheet | Change | Sheet action |
| --- | --- | --- | --- |
| `nmirror_tree_pad` | NI 4 x 1.5, NBP 4 x 1.5, NABP 8 x 1.5, NBPC 2 x 1.2 (L 6), BN 1 x 6 / 6 | gate lines `ni` (3) and `vbn` (1); dummies 6 x 1.0 + 2 x 1.5 (were 8 x 1.5) | m = finger count |
| `nmirror_tree_slot` | NI 4, NBP 4, NABP 8, BN 4 islands of 1.5 / 6; NBPC 2 x 1.2 | gate lines `ni` and `vbn` (BN no longer in the `ni` row); dummies 4 x 1.0 (were 2 x 1.5) | m = finger count |
| `nmirror_tree_s2d_pad` | NI 4 x 1.5, NBP 4 x 1.5, NBPC 2 x 1.2 (L 6) | ONE gate line (was four rows + one); dummies 2 x 1.0 (were 8 x 1.5) | m = finger count |
| `nsink_d2s_pad` | SX, SY 8 x 4.5 / 6 each | three gate lines `vbn`; dummies 6 x 1.0 + 2 x 4.5 (were 8 x 4.5) | m = 8 |
| `nsink_s2d_pad` | SX 5, SY 5, SXC 3, SYC 3, BN 1 islands of 6 / 6 | three gate lines; dummies 6 x 1.0 + 1 x 6 (were 7 x 6) | m = finger count |
| `nsink_s2d_narrow` | as above | six gate lines; dummies 12 x 1.0 + 1 x 6 (were 13 x 6) | the same |
| `nsink_s2d_el` | as above | nine gate lines; dummies 18 x 1.0 + 1 x 6 (were 19 x 6) | the same |
| `nsw_rb_slot` | TDN, SPD (2), TGN, 1 / 1 | gate lines `en_b` (TDN, SPD, SPD) and `en` (TGN) | none |
| `nsw_s2d_pad` | TGN (2 / 1, gate `en_3v3`), BNC (`vbnc` diode, 1 / 15) | **out of the cell**: the l2 stage places them as single transistors | instances move to the block sheet / layout |
| `nen_s2d_pad` | IN (2 / 1) | **out of the cell** (l2 places it) | the same |
| `nen_s2d_pad` | KP2 (`kpm` - `vss`) | S / D swapped on the line (symmetric device), `kpm` bridged to KP1 | none |
| `nmisc_d2s_pad` | DC1, DC2, DC3 (2 / 2), IEN, TGN, TDN, SABN (L 0.7), BNC (1 / 12) | **out of the cell** (l2 places them) | instances move to the block sheet / layout |
| `nmisc_d2s_pad` | PDE2 (`pde` - `vss`) | S / D swapped, `pde` bridged to PDE1 | none |
| `oa_nsmall_slot`, `bg_nsmall_slot` | all | gate heads per device (shorter field poly over the small devices); devices unchanged | none |
| all gate-line cells | S / D stubs | 2 to 4 Via1 per terminal (was 1) | none (PEX) |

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
