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

## 4. `s16_bg` (bandgap group outside the box, `macros/s16_bg/layout/klayout/s16_bg.gds`)

Matches `macros/s16_bg/netlist/source/s16_bg.cdl` (KLayout LVS "Netlists match", netgen "Circuits match uniquely"),
which carries these items:

| Sheet | Schematic (v4) | Drawn | Change |
| --- | --- | --- | --- |
| `bg_core_pd.sch` / `bias_dist_pd.sch` | none | `pmos_bg_mirror` (PA, PB, PBV, PB0..2 in one array): 4 row-end dummies `pfet_06v0` 6/4, D = G = S = B = `vdd` (W 24) | add (in `bg_core_pd`, the array's home) |
| `bg_core_pd.sch` | none | `bg_npair_slot`: 2 end fingers `nfet_06v0` 5/10, D = G = S = B = `vss` (W 10) | add |
| `bg_core_pd.sch` | none | `bg_res`: 4 dummy stripes `ppolyf_u_1k_6p0` 1 x 7.90, all terminals on `vss` | add |
| `pad_ref_rb.sch` (`vcm_rb`) | none | `l2s_rvcm`: 4 dummy stripes 1 x 7.90 on `vss` | add |
| `bg_core_pd.sch` | XMS1 2 x 0.36 / 30 in series (v4) | `l2s_su_bg`, the same | none |
| `pad_ref_rb.sch` (`vcm_rb`) | RVCM 26 stripes (v4) | `l2s_rvcm`, 26 stripes (l1-passives' `rvcm` at `a242703` has 27; regenerated here with their generator) | none |
