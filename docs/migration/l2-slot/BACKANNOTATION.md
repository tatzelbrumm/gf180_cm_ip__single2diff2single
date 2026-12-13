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

## 5. Task R step 3 (8 Dec): dummies changed by the confirmed l1 cells

The l1 changes the owner confirmed on 8 Dec (migration 163a80d9) change the size of some dummies. Layout decides
(stretto rule 7). Each block's KLayout LVS against today's sheet shows only these devices as "MatchWithWarning"
(parameter W). Their nets and all other devices match, and netgen matches every block.

| Sheet (netlist) | Device | Sheet today | Drawn | Cause |
| --- | --- | --- | --- | --- |
| `bg_core_pd` (`bg_core_pd.spice:115`) | XDNP | W = {wn} (10 um total), L {lnp} = 10, nf 2 | W 2 (two 1 um end dummies) | l1-nmos-arrays: narrow end dummies in `bg_npair_slot` |
| `oa_core_pd` (`oa_core_pd.spice:37`) | XDN | W 9.99 um, L 2, nf 6 | W 6 | l1-nmos-arrays: narrow end dummies in `oa_npair_slot` |
| `oa_core_pd` (`oa_core_pd.spice:34`) | XDMPL | W = {wpu} (8 um total), L 4, nf 4 | W 4 | l1-pmos-arrays P1: the end dummies at the joint with `pmos_dist_oa_mirror` go |
| `bias_dist_pd` (`bias_dist_pd.spice:41`) | XDPOL | W = {wpu} (8 um total), L 4, nf 4 | W 4 | P1, the same joint, other side |
| `pad_ref_rb` / `vcm_rb` (`pad_ref_rb.spice:80`) | XMDM | W 3 um, L 6, nf 2 | W 2 | l1-nmos-arrays: narrow end dummies in `nmirror_bd_slot` |
| `pad_ref_rb` / `vref_s2d_rb` | XF (fold) | nf 4 | nf 1 (one 40 um island) | l1-nmos-arrays: `nfold_rb_slot` F as one island. KLayout combines the fingers and matches; for the sheet's record |
| `pad_ref_rb` / `vcm_rb` | XBA, XBB | sources BA_s, BB_s | one node bt (one n-well) | l1-pmos-arrays P7: `pmos_rb_tubs` ports BA_g BA_d BB_d bt. The same net on the sheet, so no change |

**Done (8 Dec, coordinator: "edit the five dummy W values (and the vref_s2d_rb XF nf 4 -> 1) yourself, in both the
netlists and the .sch, in one commit"):**
- XDNP W 2u; XDN W 6u; XMDM W 2u; XF nf 1.
- XDMPR removed from `oa_core_pd` and XDPOL from `bias_dist_pd`: the joint-side dummy of each mirror, which P1 removed.
  The sheets drew two dummies per mirror, W 4 each, which LVS combined to 8.
- The comment texts on the sheets are updated.
- `scripts/g2slot/check_sheets.py` (xschem netlists every sheet and compares it with its source netlist, device by
  device, sizes included): TOTAL MISMATCHES 0 before and after. `oa_core_pd` has 21 devices (was 22),
  `bias_dist_pd` 23 (was 24).

LU.7 in the blocks alone: `vcm_rb` n-well 3 (`pmos_vcm_tail`, its west ring side open for the P2 joint) is at 2.78 %.
In `pad_ref_rb`, where the joint closes it with `pmos_tree_mirror`, no well is below 3 %. The P1 pair
(`oa_core_pd` | `bias_dist_pd`) is joined in `slot_16`; the slot's per-well check covers it.

## 6. `oa_core_pd` stretto (owner 12 Dec, via the coordinator): layout-forced changes, for the sheets later

Not yet in the schematics (owner: "backannotate in due time"; coordinator: do not edit them now). No device is added
or removed; W, L and the nets are as in `macros/oa_core_pd/netlist/source/oa_core_pd.spice`. The gate-line form
draws every finger as its own COMP island (l1-nmos-arrays' rework rule: a device of n fingers becomes `m = n`, junction
areas from the extraction).

| Device | Sheet | Drawn | Sheet action |
| --- | --- | --- | --- |
| XP8C | W 8 u, L 1 u, nf 2 | two separate 4 um islands on the `vpc` gate line (`oas_pvpc`, no ring) | nf 2 -> m 2 |
| XMCS, XMCL | W 2 u, L 17.5 u, nf 2 each | two 1 um islands each (l1's `oa_triode_slot`, unchanged) | nf 2 -> m 2 |
| XM10, XM11 | nf 18 / nf 9 | 18 / 9 islands (l1's `oa_npair_slot`, unchanged) | nf -> m (l1-nmos-arrays BACKANNOTATION, "Rework") |
| XP2C, XP0C, XMC10, XMS2, XSVPG, XSKS, XMS3 | nf 1 | one island each on a gate line of their own gate net, no guard ring (owner 12 Dec: the small transistors do not belong into a guard ring) | none |
| XDN, XDT, XDMPL, XDP0 | dummies | as the l1 cells draw them (6 x 1 um on `vnc`, 2 x 1 um on `vbr`, the mirror's) | none |

## 7. `bg_core_pd` stretto (owner 12 Dec, via the coordinator): layout-forced changes, for the sheets later

Not yet in the schematics (coordinator: do not edit them now). W, L and the nets are as in
`macros/bg_core_pd/netlist/source/bg_core_pd.spice`. Two dummy resistors are not drawn; no active device is added or
removed. Note: `docs/migration/l2-slot/STRETTO_BG.md`.

| Device | Sheet | Drawn | Sheet action |
| --- | --- | --- | --- |
| XDR2, XDR3 | dummy resistors (vss vss vss), `bg_core_pd.spice:118-119` | not drawn: l1-passives' `bg_res` (ecd95c71) has one dummy stripe per end, 75 stripes = 73 + 2. Left out of both LVS references (`p3block` `drop`); XDR0 / XDR1 match the two drawn ones | remove XDR2, XDR3 |
| XNA, XNB | W 10 u, L 10 u, nf 2 each | two separate 5 um islands each (l1's `bg_npair_slot_line()`, unchanged) | nf 2 -> m 2 (l1-nmos-arrays' rework rule) |
| XMS2, XMS3, XSKS | nf 1 | one island each on a gate line of its own gate net (`bgs_n3`), no guard ring | none |
| XSPG | nf 1 | one island on its own gate line in the cascodes' n-well (`bgs_spg`), no guard ring | none |
| XPA, XPB, XPAC, XPBC, XDPL, XDPR | as on the sheet | l1-pmos-arrays' `pmos_bg_mirror` / `pmos_bg_cascodes` (2fb8efe9), unchanged | none from this block (see l1-pmos-arrays' notes) |
| XDNP | W 2 u, nf 2 (section 5) | two 1 um end dummies of the pair | none |
| XMS1A, XMS1B, XQ1, XQ2, resistor chains | as on the sheet | `l2s_su_bg`, `pnp8`, `bg_res`, unchanged | none |

## 8. `pad_ref_rb` stretto (owner 12 / 13 Dec): layout-forced changes, for the sheets later

Not yet in the schematics. Sheets: claude/g2-slot 6bfd2a92 (bypass_rb removed, XF 30 / 3 um nf 2 m 4, replica XBNC
1 / 15 um, RVCM's dummies XDRV0..3 removed for l1-passives' thin floating poly dummies). W, L and the nets are as in
`macros/pad_ref_rb/netlist/source/pad_ref_rb.spice`. One dummy is not drawn; no active device is added or removed. The layout is one flat block; the sheets keep their sub-sheets (no change needed, LVS flattens
them). Note: `docs/migration/l2-slot/STRETTO_RB.md`.

| Device | Sheet | Drawn | Sheet action |
| --- | --- | --- | --- |
| `bias_tree_rb` XMDTN6 | W 2 u, L 6 u, nf 2, D = S = vss, G = ni | not drawn: l1-nmos-arrays' `nmirror_tree_rb` after the owner's second review of 9 Dec (one end dummy per side, the one with the matching width). Left out of both references (`p3block` `drop`) | remove XMDTN6 |
| `bias_tree_rb` XMDTN7 | W 2.4 u, nf 2 | one 1.2 um island at each end of the ni line | nf 2 -> m 2 |
| `bias_tree_rb` XNI, XNBP | nf 5, nf 2 | 5 / 2 islands of 1.2 um on the ni line | nf -> m (l1-nmos-arrays' rework rule) |
| `vref_s2d_rb` XF | W 30 u, L 3 u, nf 2, m 4 | 8 islands of 15 um on 4 gate lines vbnc, 2 per line | nf 2 m 4 -> m 8 (15 u each) |
| `vcm_rb` XBD, XBM, XMDM | nf 4, nf 4, nf 2 | 4 / 4 islands of 1.5 um, 2 end dummies of 1 um (`nmirror_bd_slot`) | nf -> m |
| `vref_s2d_rb` XSF | W 2 u, L 6 u, nf 2 | two 1 um islands on its own ni line, no guard ring | nf 2 -> m 2 |
| `bias_tree_rb` XTGN, XTDN, XBNC (1 / 15 um), XTGP; `vcm_rb` XSPD; `vref_s2d_rb` XSPD | nf 1 | one island each on a gate line of its own gate net, no guard ring (TDN and both SPD on one en_b line) | none |
| XBP, XPBNC, XMDPBN, XBT, XMDT0, XMDT1, XBA, XBB | as on the sheet | l1-pmos-arrays' `pmos_tree_mirror` / `pmos_vcm_tail` / `pmos_rb_tubs` (2fb8efe9), unchanged | none |
| XCB; XRVCM_0..25 | as on the sheet | `capb_cb` (b8244125 = ecd95c71); RVCM 26 stripes from l1-passives' generator at b8244125 with thin floating poly dummies (not devices), turned | none |
| slot_16 XCBR, XCBM (`bypass_cap`, area 1296 / 576) | one square cap_nmos_06v0_b each | the layout cell the slot pass chooses (`BYPASS_CAPS.md`); placeholders `bypass_cap_1296` / `_576`: 2 x 36 x 18 um / 2 x 24 x 12 um | W / L / m of the chosen shape (slot pass) |

## 9. `s2d_slot` stretto (owner 13 Dec, via the coordinator): layout-forced changes, for the sheets of record

Sheets of record: claude/l2-input-pad 5e599e47 (`s2d_slot.spice` without XM1 / XM2; ports vref, xc, yc) with
`s2d_units.spice` and `s2d_pd.spice`. The reference matches them device by device; the layout is unchanged from
733e1d4e (XOR 0). W, L and the nets of every active device are as on the sheets. Changes are dummies (the sheets'
MDS1 / MDS2 model the v5 sink array and "must be re-derived", DEVICES.md v6) and finger islands. Note:
`docs/migration/l2-slot/STRETTO_S2D.md`. The sheets are not edited.

| Device | Sheet | Drawn | Sheet action |
| --- | --- | --- | --- |
| xc, yc | ports (5e599e47) | west pins at strip y 37.555 / 40.355 | none |
| vref | port, no device (5e599e47) | a feed-through from the pad cell's pin (west, y 48.055) to the east edge | none |
| vcm | port (M1 / M2 gates) | a feed-through from the pad cell's pin (west, y 33.355) to the east edge, no device | none |
| XMDS1, XMDS2 | 60 u / 6 u nf 10, 54 u / 6 u nf 9 (the v5 sink's 19 dummy fingers) | the 4 x 9 sink's dummies: 2 full fingers of 6.075 um (BN's column) and 8 end dummies of 1.115 um, D = S = vss, G = vbn, L 6; total W 21.07 um (reference: one card XMDS) | replace by W 21.07 u, L 6 u (e.g. 2 x 6.075 u + 8 x 1.115 u) |
| (new) cascode dummies | - | 6 end dummies of 1 um (D = S = vss, G = vbnc, L 3), two per cascode line | add XMDC W 6 u L 3 u |
| (new) tree dummies (`s2d_bias_tree`) | - | 2 end dummies of 1.2 um (D = S = vss, G = ni, L 6) of `nmirror_tree_s2d_pad` | add W 2.4 u L 6 u |
| (new) PMOS dummies | - | the l1 cells' narrow end dummies, D = S = vdd: load cascodes (G vbpc) W 2 u L 2 u; loads (G vcmfb) W 4 u L 4 u; bias tails (G vbp) W 8 u L 4 u | add |
| XSX, XSY; XSXC, XSYC; XBN | nf 10; nf 6; nf 2 (12.15 u) | 10 / 6 / 2 separate 6 um islands (BN's 6.075 um) on the vbn lines | nf -> m |
| XCX, XCY, XCXC, XCYC, XBNK | 30 u / 3 u nf 2 | two 15 um islands each on the vbnc lines | nf 2 -> m 2 |
| XNI, XNBP; XNBPC | 6 u nf 1; 2.4 u nf 1 | 4 islands of 1.5 um; 2 of 1.2 um (`nmirror_tree_s2d_pad`, as v5) | as v5's back-annotation |
| all other devices | | as on the sheets (single devices ringless, l1 cells unchanged); a substrate tap strip (no device) | none |

## 10. Input pad cell with all six DDA units (owner 13 Dec, via the coordinator): changes, for the sheets of record

Sheets of record: claude/l2-input-pad 5e599e47:
- `gf180mcu_IOPadSingle2Diff.spice`, the pad part: s2d_pad_in, A1 A2 F1 F2 M1 M2; xc / yc are ports; no dummy
  resistors;
- `s2d_pad_in.spice`, `s2d_units.spice`;
- the pad netlist `macros/gf180_cm_io/netlist/schematic/gf180_cm_io__asig_in.spice`.

W, L and the nets of every active device are as on the sheets; the reference matches them device by device. Note:
`docs/migration/l2-slot/STRETTO_PAD.md`. The sheets are not edited.

| Device | Sheet | Drawn | Sheet action |
| --- | --- | --- | --- |
| XA1, XA2, XF1, XF2, XM1, XM2 | six units | units u0 (A1), u1 (A2), u3 (F1), u2 (F2), u4 (M1), u5 (M2) of `pmos_dda_pairs6_narrow` / `pmos_dda_tails6_narrow` (l1-pmos-arrays 52fd4122) and `deg_r6_slim` (l1-passives b8244125) | none (unit assignment) |
| unit_r2 tails, pairs, resistors | MTa / MTb, MMa / MMb, RR0..RR3 | as those cells draw them | none |
| (new) tail dummies | - | `pmos_dda_tails6_narrow`: 16 end dummies of 1 um, L 4, G vbp, D = S = B = DVDD | add W 16 u L 4 u |
| resistor dummies | - | `deg_r6_slim` and `rtie_pair` (b8244125): their dummy stripes are floating thin poly lines, not devices | none |
| Rsub | DVSS - VSS (`lvs_ignore`, the substrate) | not drawn. DVSS and VSS are separate nets in the layout (ISOSUB over `deg_r6_slim`, the pad's own DVSS devices in ISOSUB) | none (simulation only) |
| the pad's CDM diodes DN1 / DN2 / DP1 / DP2 | in the pad netlist | drawn (pad, unchanged) | none (the reference writes them as cards, the sheet reader skips D cards) |
| RN / RP (clamp gate ties) | `s2d_pad_in` | `rtie_pair` (b8244125) right of the PAD riser, body VSS | none |

## 11. Slot floorplan v2 and `bias_dist_pd` from l1 arrays (owner 13 Dec 07:00, via the coordinator): for g2-slot

Owner, 13 Dec: "you can move around pins and outlines if that gives a more compact layout and can be reasonably
backannotated into schematics ... which should become human readable, with actual, labeled wires between instances and
pins." Every pin, edge or outline change the slot layout makes goes into this section.

### 11.1 Floorplan v2 placement (`claude/l2-slot` f4b13563): no netlist change

| Sheet | Item | Layout | Sheet action |
| --- | --- | --- | --- |
| `slot_16.sch` | XOA `oa_core_pd` | between the two pad strips, turned R270 (its port edge faces north, toward `bias_dist_pd`) | none; for a readable sheet, draw XOA below `bias_dist_pd` with its ports up |
| `slot_16.sch` | XBG `bg_core_pd` | beside XOA, ports north | as XOA |
| `slot_16.sch` | XCBR / XCBM (`bypass_cap` area 1296 / 576) | moved from beside `pad_ref_rb` to east of the cores, still on `vref_rb` / `vcm_rb` | none |
| `slot_16.sch` | XD `bias_dist_pd` | east of the input strip, all ports on its bottom edge | none |
| `slot_16.sch` | XSM `s16_switch_matrix` | east of `bias_dist_pd`; its pin edges are being agreed with l1-logic-macros (analog west, digital east, select lines top) | none yet; pin-side changes come with its clean-up |
| `slot_16.sch` | XIS / XID `std_inv_2` | east of the output strip | none |
| — | `papst_text` | northeast next to `aloisius_art`, nothing under it; vss_5v0 Metal4 plate with no-fill markers | not on any sheet (artwork) |

### 11.2 `bias_dist_pd` rebuilt from l1 matched arrays (owner: "bias_dist_pd is INSUFFICIENT. The s16_bias_rx must get absorbed into matched transistor arrays on l1 level"): coming

Requested 13 Dec ~07:05 UTC. Specs sent to the two l1 sessions (sheet: g2-slot `bias_dist_pd` 1c3f2489):

| l1 cell (requested) | From | Devices | Sheet action expected |
| --- | --- | --- | --- |
| `bd_rxh0_pmos` | l1-pmos-arrays | MPR_h0 + PM_s2d_iref_hb + PM_d2s_iref_hb (24/4 nf 4, 4 units each, common centroid); MPRC_h0 + PC_s2d_iref_hb + PC_d2s_iref_hb (12/1 nf 2) | the end dummies (W / L / nf from l1) |
| `bd_rxh1_pmos` | l1-pmos-arrays | MPR_h1 + PM_irb_hb + PM_ivcm_hb; MPRC_h1 + PC_irb_hb + PC_ivcm_hb | end dummies |
| `bd_rxe_pmos` | l1-pmos-arrays | MPR_e + PM_{irb,ivcm,s2d_iref,d2s_iref}_ext; MPRC_e + PC_{irb,ivcm,s2d_iref,d2s_iref}_ext | end dummies |
| `bd_rx_nmos_sw` (delivered: claude/l1-nmos-arrays 9556729f, `macros/nmos_primitives/`), one receiver per cell, placed three times (h0, h1, e) | l1-nmos-arrays | MN1 / MN2 6/6 as a common-centroid gate line (dummy MN1 MN2 MN2 MN1 dummy, 3 um islands): **MN1 and MN2 nf 2 each** (sheet: W 6u L 6u nf 2, or m 2 of 3/6); MSN 1/1 on its own en line at the east end, n2 internal. Ports iin vpc en vss | MN1_x / MN2_x nf 1 -> nf 2; add 2 dummies per receiver: `nfet_06v0` W 1u L 6u nf 1, D = S = B = `vss`, G = `iin_x` |

Cell chosen: `bd_rx_nmos_sw` (MSN inside; 19.68 x 14.04 um) over `bd_rx_nmos` (19.68 x 10.60, MSN outside): the
3.44 um it adds is less area than MSN as a separate ringed transistor plus its n2 route. The PMOS cells: l1-pmos-arrays
ETA about 3 h (from 07:04 UTC); their dummy list follows.

The layout's reference today adds these dummies that are on no sheet yet (`scripts/l2_slot/p3block.py` `_BD3_DUM`):
the mirror end dummies `XDUM_<vpg_*>_{l,r}` (`pfet_06v0` 4/4 nf 4, D = S = B = `vdd`, G = the line's gate, for vpg_oa,
vpg_bg, vpg_e, vpg_h1, vpg_h0) and `XDUM_MN_<x>_{l,r}` (`nfet_06v0` 1/6, D = S = B = `vss`, G = `iin_<x>`). They change
with the l1 cells; the final list goes here when the cells are in.

`bias_dist_pd`'s bottom pin order will follow the switch matrix's top select-line order (stretto: pins may move).
