# Back-annotation from the slot layout (session l2-slot)

Repository `tatzelbrumm/gf180_cm_ip__single2diff2single`, branch `claude/l2-slot`. State 2026-12-02 04:15 UTC.
For the schematic session `g2-slot`: changes the layout forces on the building blocks, against g2-slot DEVICES.md v4
(branch `claude/g2-slot` @ `cd9e1fb`). Each item names the xschem sheet it belongs to
(`macros/<block>/schematic/xschem/<block>.sch`; not yet on any branch on 2026-12-02 04:15). The block layout
`macros/s16_core/layout/klayout/s16_core.gds` matches the netlist `macros/s16_core/netlist/source/s16_core.cdl`, which
already carries every item below (KLayout LVS "Netlists match", Magic + netgen "Circuits match uniquely";
`docs/migration/l2-slot/SUMMARY.md`). Source of each drawn value: the primitive's own reference netlist at the commit
pinned in `scripts/l2_slot/prims.py`.

## 1. Dummies: the drawn ones replace the schematic's

| Sheet | Schematic (v4) | Drawn (primitive) | Change |
| --- | --- | --- | --- |
| `oa_core_pd.sch` | none | `pmos_oa_mirror`: 6 row-end dummies `pfet_06v0` 4/4, D = G = S = B = `vdd` (W 24 total); 1 dummy beside P0, D = `vpg`, G = S = B = `vdd`, 4/4 | add both |
| `oa_core_pd.sch` | none | `oa_npair_slot`: 2 end fingers `nfet_06v0` 5/2, D = S = `vres`, G = `vnc` (W 10) | add |
| `oa_core_pd.sch` | none | `oa_triode_slot`: 2 end fingers `nfet_06v0` 1/17.5, D = G = S = `vbr` (W 2) | add |
| `pad_ref_rb.sch` (`bias_tree_rb`) | XMDTN6 2/6 + XMDTN7 2.4/6 (D = S = `vss`, G = `ni`), W 4.4 | `nmirror_rb_slot`: 2 end fingers 1.2/6, same nets, W 2.4 | W 4.4 -> 2.4 |
| `pad_ref_rb.sch` (`bias_tree_rb`, `vcm_rb`) | XMDPBN 8/4 (tree) + XMDT0, XMDT1 10/4 each (`vcm_rb`), all D = S = `vdd`, G = `vbp`, W 28 | `pmos_rb_tails` (one row for BP, PBNC and BT): 2 end dummies 4/4, same nets, W 8 | W 28 -> 8; draw them in `bias_tree_rb`, drop XMDT0 / XMDT1 from `vcm_rb` |
| `pad_ref_rb.sch` (`vcm_rb`) | XMDM0, XMDM1 2/6 each (D = S = `vss`, G = `bd`), W 4 | `nmirror_bd_slot`: 2 end fingers 1.5/6, same nets, W 3 | W 4 -> 3 |
| `pad_ref_rb.sch` (`vref_s2d_rb`) | none | `nfold_rb_slot`: 2 end fingers `nfet_06v0` 10/2, D = S = `vdd`, G = `vbnc`, B = `vss` (W 20) | add |

## 2. Finger splits

| Sheet | Device | Schematic (v4) | Drawn |
| --- | --- | --- | --- |
| `pad_ref_rb.sch` (`bias_tree_rb`) | XBP | W 8 L 4 nf 1 | nf 4 (4 x 2 um, the pad's tail fingers' orientation) |
| `pad_ref_rb.sch` (`bias_tree_rb`) | XPBNC | W 8 L 4 nf 1 | nf 4 |
| `pad_ref_rb.sch` (`vcm_rb`) | XBT | W 20 L 4 nf 2 | nf 4 (4 x 5 um, as the pad's unit tail) |

All other devices of the block are drawn with the schematic's W, L and nf (v4 already has MCS / MCL nf 2, NI nf 5,
NBP nf 2, SF nf 2, BD / BM nf 4).

## 3. Placement and wiring (no schematic change; for the record)

- Under the art beyond the coordinator's split (`docs/migration/coordinator/STATUS.md` 18:08): CB (`vcm_rb`,
  `capb_cb`) and the OA start-up MS1A / MS1B (`oa_core_pd`, cell `l2s_su_oa`). They fit; the owner's rule puts what
  fits under the art. CB thereby sits next to the OTA it compensates.
- Wiring between the primitives is Metal3 (the primitives occupy Metal1 / Metal2); accepted by the coordinator
  (2026-12-02 04:03). Parasitics enter through the extracted netlist (SUMMARY.md).
- `en0_b`, `en1_b`, `en2_b` of `bias_dist_pd` are one net `en5_b` inside `s16_core`, as `slot_16` ties them already.

## 4. Coming with `s16_bg` (outside the box)

Bandgap MS1 as two `pfet_06v0` 0.36 / 30 in series (v4) is drawn that way; the bandgap's own dummies and finger
splits will be listed here when that block is checked.
