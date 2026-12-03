# Layout cells against their sheet frames (phase 3 pre-check, session l2-slot, 2026-12-03)

Before the blocks are built, each layout cell of the frame list is compared with the devices of its frame on the
sheets the block LVS will use: claude/g2-slot 11839d6e, accepted with the dummies. The cells are taken at their
accepted commits: l1-pmos-arrays f1a75251, l1-nmos-arrays 89ed17e7, passives a242703, l2-slot b7ad4fa8.
`scripts/l2_slot/cell_vs_sheet.py` compares the device sizes. LVS merges parallel fingers, units and dummies of
equal nets, so a MOS group counts as matching when its total W per (model, L) is the same. Nets are not compared by
the script; the dummies' nets were compared by hand (section 2).

    python3 scripts/l2_slot/cell_vs_sheet.py <checkout of claude/g2-slot 11839d6e>

## 1. Sizes

| sheet | cell | sheet devices (model, W or width, L or length: count) | cell devices at the accepted commit | match |
| --- | --- | --- | --- | --- |
| oa_core_pd | `pmos_oa_core_mirror` | pfet_06v0 4.0 4.0: 4; pfet_06v0 8.0 4.0: 1; pfet_06v0 32.0 4.0: 1 | pfet_06v0 4.0 4.0: 4; pfet_06v0 8.0 4.0: 5 | same total W per (model, L) |
| oa_core_pd | `l2s_p_w8l1nf2` | pfet_06v0 8.0 1.0: 1 | pfet_06v0 8.0 1.0: 1 | yes (one per instance) |
| oa_core_pd | `l2s_p_w1l1` | pfet_06v0 1.0 1.0: 2 | pfet_06v0 1.0 1.0: 1 | yes (one per instance) |
| oa_core_pd | `l2s_p_w2l1` | pfet_06v0 2.0 1.0: 1 | pfet_06v0 2.0 1.0: 1 | yes (one per instance) |
| oa_core_pd | `l2s_su_oa` | pfet_06v0 0.5 50.0: 2 | pfet_06v0 0.5 50.0: 2 | yes |
| oa_core_pd | `oa_npair_slot` | nfet_06v0 5.0 2.0: 2; nfet_06v0 45.0 2.0: 1; nfet_06v0 90.0 2.0: 1 | nfet_06v0 9.99 2.0: 1; nfet_06v0 45.0 2.0: 1; nfet_06v0 90.0 2.0: 1 | **no** |
| oa_core_pd | `oa_triode_slot` | nfet_06v0 1.0 17.5: 2; nfet_06v0 2.0 17.5: 2 | nfet_06v0 2.0 17.5: 3 | same total W per (model, L) |
| oa_core_pd | `l2s_n_w10l1` | nfet_06v0 10.0 1.0: 2 | nfet_06v0 10.0 1.0: 1 | yes (one per instance) |
| oa_core_pd | `l2s_n_w1l1` | nfet_06v0 1.0 1.0: 1 | nfet_06v0 1.0 1.0: 1 | yes (one per instance) |
| oa_core_pd | `l2s_n_w0p5l2` | nfet_06v0 0.5 2.0: 1 | nfet_06v0 0.5 2.0: 1 | yes (one per instance) |
| bias_dist_pd | `pmos_dist_oa_mirror` | pfet_06v0 4.0 4.0: 2; pfet_06v0 80.0 4.0: 3 | pfet_06v0 4.0 4.0: 2; pfet_06v0 8.0 4.0: 30 | same total W per (model, L) |
| bias_dist_pd | `pmos_oa_cascodes` | pfet_06v0 20.0 1.0: 3 | pfet_06v0 20.0 1.0: 3 | yes |
| bias_dist_pd | `pmos_dist_bg_mirror` | pfet_06v0 4.0 4.0: 2; pfet_06v0 24.0 4.0: 4 | pfet_06v0 4.0 4.0: 2; pfet_06v0 12.0 4.0: 8 | same total W per (model, L) |
| bias_dist_pd | `pmos_dist_bg_cascodes` | pfet_06v0 12.0 1.0: 3 | pfet_06v0 12.0 1.0: 3 | yes |
| bias_dist_pd | `l2s_p_w12l1nf2` | pfet_06v0 12.0 1.0: 1 | pfet_06v0 12.0 1.0: 1 | yes (one per instance) |
| bias_dist_pd | `l2s_p_w4l1` | pfet_06v0 4.0 1.0: 3 | pfet_06v0 4.0 1.0: 1 | yes (one per instance) |
| bias_dist_pd | `l2s_p_w1l1` | pfet_06v0 1.0 1.0: 2 | pfet_06v0 1.0 1.0: 1 | yes (one per instance) |
| bias_dist_pd | `l2s_tsn` | nfet_06v0 1.0 1.0: 1 | nfet_06v0 1.0 1.0: 1 | yes |
| bg_core_pd | `pmos_bg_mirror` | pfet_06v0 4.0 4.0: 2; pfet_06v0 24.0 4.0: 2 | pfet_06v0 4.0 4.0: 2; pfet_06v0 12.0 4.0: 4 | same total W per (model, L) |
| bg_core_pd | `pmos_bg_cascodes` | pfet_06v0 12.0 1.0: 2 | pfet_06v0 12.0 1.0: 2 | yes |
| bg_core_pd | `bg_npair_slot` | nfet_06v0 5.0 10.0: 2; nfet_06v0 10.0 10.0: 2 | nfet_06v0 10.0 10.0: 3 | same total W per (model, L) |
| bg_core_pd | `l2s_n_w10l1` | nfet_06v0 10.0 1.0: 1 | nfet_06v0 10.0 1.0: 1 | yes (one per instance) |
| bg_core_pd | `l2s_n_w1l1` | nfet_06v0 1.0 1.0: 1 | nfet_06v0 1.0 1.0: 1 | yes (one per instance) |
| bg_core_pd | `l2s_n_w0p5l2` | nfet_06v0 0.5 2.0: 1 | nfet_06v0 0.5 2.0: 1 | yes (one per instance) |
| bg_core_pd | `l2s_su_bg` | pfet_06v0 0.36 30.0: 2 | pfet_06v0 0.36 30.0: 2 | yes |
| bg_core_pd | `l2s_p_w1l1` | pfet_06v0 1.0 1.0: 1 | pfet_06v0 1.0 1.0: 1 | yes (one per instance) |
| bg_core_pd | `pnp8` | pnp_05p00x05p00: 9 | pnp_05p00x05p00: 9 | yes |
| bg_core_pd | `bg_res` | ppolyf_u_1k_6p0 1.0 7.9: 77 | ppolyf_u_1k_6p0 1.0 7.9: 77 | yes |
| bias_tree_rb | `nmirror_tree_rb` | nfet_06v0 2.0 6.0: 1; nfet_06v0 2.4 6.0: 2; nfet_06v0 6.0 6.0: 1 | - | **no cell** (89ed17e7:macros/nmos_primitives/netlist/schematic/nmirror_tree_rb_klayout.cdl not found) |
| bias_tree_rb | `pmos_tree_mirror` | pfet_06v0 8.0 4.0: 3 | pfet_06v0 4.0 4.0: 2; pfet_06v0 8.0 4.0: 2 | same total W per (model, L) |
| bias_tree_rb | `nsw_tree_rb` | nfet_06v0 1.0 1.0: 2 | - | **no cell** (89ed17e7:macros/nmos_primitives/netlist/schematic/nsw_tree_rb_klayout.cdl not found) |
| bias_tree_rb | `l2s_n_w1l15` | nfet_06v0 1.0 15.0: 1 | nfet_06v0 1.0 15.0: 1 | yes (one per instance) |
| bias_tree_rb | `l2s_tgp` | pfet_06v0 1.0 1.0: 1 | pfet_06v0 1.0 1.0: 1 | yes |
| vcm_rb | `pmos_vcm_tail` | pfet_06v0 10.0 4.0: 2; pfet_06v0 20.0 4.0: 1 | pfet_06v0 10.0 4.0: 2; pfet_06v0 20.0 4.0: 1 | yes |
| vcm_rb | `pmos_rb_tubs` | pfet_06v0 20.0 1.0: 2 | pfet_06v0 20.0 1.0: 2 | yes |
| vcm_rb | `nmirror_bd_slot` | nfet_06v0 2.0 6.0: 2; nfet_06v0 6.0 6.0: 2 | nfet_06v0 3.0 6.0: 1; nfet_06v0 6.0 6.0: 2 | **no** |
| vcm_rb | `nsw_vcm_rb` | nfet_06v0 1.0 1.0: 1 | - | **no cell** (89ed17e7:macros/nmos_primitives/netlist/schematic/nsw_vcm_rb_klayout.cdl not found) |
| vcm_rb | `capb_cb` | cap_nmos_06v0_b 12.0 12.0: 1 | cap_nmos_06v0_b 12.0 12.0: 1 | yes |
| vcm_rb | `l2s_rvcm` | ppolyf_u_1k_6p0 1.0 7.9: 30 | ppolyf_u_1k_6p0 1.0 7.9: 30 | yes |
| vref_s2d_rb | `nfold_vref_rb` | nfet_06v0 1.0 1.0: 1; nfet_06v0 2.0 6.0: 1; nfet_06v0 40.0 2.0: 1 | - | **no cell** (89ed17e7:macros/nmos_primitives/netlist/schematic/nfold_vref_rb_klayout.cdl not found) |
| bypass_rb | `capb_vcm` | cap_nmos_06v0_b 24.0 24.0: 1 | cap_nmos_06v0_b 24.0 24.0: 1 | yes |
| bypass_rb | `capb_vref` | cap_nmos_06v0_b 36.0 36.0: 1 | cap_nmos_06v0_b 36.0 36.0: 1 | yes |

6 cell(s) differ from their frames.

## 2. Dummies: nets (cell netlist against sheet netlist) [V]

| cell | dummy in the cell | dummies on the sheet | result |
| --- | --- | --- | --- |
| `oa_npair_slot` | M2 D = S = `vss`, G = `vnc`, W 9.99 L 2 (one device) | DN0, DN1: D = S = `vres`, G = `vnc`, W 5 L 2 each | **differs**: D / S net (`vss` / `vres`) and W (9.99 / 10) |
| `oa_triode_slot` | M2 D = S = `vss`, G = `vbr`, W 2 L 17.5 | DT0, DT1: D = G = S = `vbr`, W 1 L 17.5 each | **differs**: D / S net (`vss` / `vbr`) |
| `nmirror_bd_slot` | M2 D = S = `vss`, G = `bd`, W 3 L 6 | MDM0, MDM1: D = S = `vss`, G = `bd`, W 2 L 6 each | **differs**: W (3 / 4) |
| `nmirror_rb_slot` | M3 (= MDTN7) W 2.4; no MDTN6; also SF (`vref_s2d_rb`) | MDTN6 W 2, MDTN7 W 2.4 (gate `ni`, D = S = `vss`); SF on its own sheet | **differs**: MDTN6 missing; SF belongs to another sheet (decision 3) |
| `bg_npair_slot` | M2 D = S = `vss`, G = `g`, W 10 L 10 | DNP0, DNP1: `vss` / `g` / `vss`, W 5 each | same |
| PMOS mirrors (`pmos_oa_core_mirror`, `pmos_dist_oa_mirror`, `pmos_dist_bg_mirror`, `pmos_bg_mirror`) | MDEL / MDER W 4 nf 4, gate on the gate net, D = S = `vdd`; MDP0_c1 on `vpg` | DMPL / DMPR, DP0, DPOL / DPOR, DPBL / DPBR, DPL / DPR alike | same |
| `pmos_tree_mirror`, `pmos_vcm_tail` | MDPBN as 2 x W 4; MDT0 / MDT1 W 10 | MDPBN W 8; MDT0 / MDT1 W 10 | same (MDPBN units in parallel) |

## 3. Cells that were planned and not built

The phase 1 inventory (`S16_CORE_PARTITION.md` 7.4) planned four new l1-nmos-arrays cells. None of them exists at
89ed17e7; the accepted set kept `nmirror_rb_slot`, `nmirror_bd_slot` and `nfold_rb_slot` (F only, no BNC, no DFLD):

- `nsw_tree_rb` (TGN, TDN), `nsw_vcm_rb` (SPD), and the SPD of `nfold_vref_rb`: the switches. Rule 0 gives
  `nsw_rb_slot` at block level to l2-slot, so proposal: single transistors `l2s_n_w1l1` (accepted), as for the
  other broken-up cells.
- `nfold_vref_rb` (F, SF, SPD): F is `nfold_rb_slot` as accepted. Proposal for SF (W 2 L 6 nf 2): a single
  transistor (`l2s_n_w2l6nf2`, l2-slot) unless l1-nmos-arrays draws it.
- `nmirror_tree_rb` (NI, NBP, MDTN6, MDTN7): nothing matches it. `nmirror_rb_slot` needs MDTN6 added and SF taken
  out (decision 3), by l1-nmos-arrays.

## 4. Consequence for the block order

`bias_dist_pd` and `bg_core_pd` (`s16_bg`) have no differences: every cell matches its frame. `vcm_rb` waits only for
`nmirror_bd_slot` (MDM); `oa_core_pd` for `oa_npair_slot` and `oa_triode_slot` (dummy nets); `bias_tree_rb` and
`vref_s2d_rb` for the NI / NBP / MDTN6 / MDTN7 cell and SF.
