# s16_core: partition against the drawn schematics (phase 1, no layout)

Session `l2-slot`, 2026-12-03. Task: `docs/launch/l2_s16_core_REPARTITION_TASK.md` on `migration` @ `847e50f6`
(owner: "the `s16_core` layout is a mess; partition it and correlate it to the drawn schematic macros, then lay it
out"; schematic is master). This file is phase 1 only; nothing in the layout changed. Items of the amended task (`eec51b5e`): 1 and 2 = sections 1
and 2, 3 = section 3, 4 (MOSFET primitive inventory) = section 7, 5 (primitive-to-schematic map) = section 6 and
`PRIM_SHEET_MAP.md`; the owner's decisions are in section 4.

Sources. Sheets: `migration` @ `847e50f6`, netlisted with xschem by g2-slot's own helper (`scripts/g2slot/xs.py`,
the sheets' rc `macros/slot_16/schematic/xschem/xschemrc`): `oa_core_pd`, `bias_dist_pd`, `bg_core_pd`,
`pad_ref_rb` with its sub-sheets `bias_tree_rb`, `vcm_rb`, `vref_s2d_rb`, `bypass_rb`, and `slot_16` for how the
blocks are tied. Layout: `macros/s16_core/layout/klayout/s16_core.gds` and its LVS reference
`macros/s16_core/netlist/source/s16_core.cdl` (`scripts/l2_slot/s16_core_ref.py`; the layout matches it, SUMMARY
rows 1 and 7), the primitives' own netlists (`scripts/l2_slot/prims.py`, pinned commits). Tables of section 2 are
generated: `python3 scripts/l2_slot/s16_core_partition.py <migration checkout>`. [V] = checked here, [I] = inferred.

## 1. Findings

1. **Every device of the three sheets that is in `s16_core` has the sheet's model, W, L, nf and connections** (48
   devices: `oa_core_pd` 17 of 17, `bias_dist_pd` 12 of 20, `pad_ref_rb`'s sub-sheets 18 of 53 (`bias_tree_rb` 8 of
   11, `vcm_rb` 7 of 37 with the 26 resistor stripes counted one by one, `vref_s2d_rb` 3 of 3, `bypass_rb` 0 of 2),
   plus `bg_core_pd`'s SPG) [V]. Port nets map through the `slot_16` sheet; the only
   internal-net renames are `ks` -> `ks_oa` (`oa_core_pd`) and `net1` / `net3` / `net5` -> `co0` / `co1` / `co2`
   (`bias_dist_pd`, unnamed on the sheet) [V]. Two `SPD` instances (`vcm_rb`, `vref_s2d_rb`) are called `SPDC` /
   `SPDR` in the flat `s16_core` [V].
2. **The mess is the grouping, not the circuit.** The 16 layout primitives were cut by device kind and matching
   group across the sheets, so 7 of them hold devices of two or three sheets (section 2.9) [V]:
   `pmos_oa_mirror` (P0 / P2 / P8 of `oa_core_pd` with PO0..2 of `bias_dist_pd` in one common-centroid array),
   `pmos_oa_cascodes` (P0C / P2C / P8C with POC0..2), `pmos_slot_switches` (three sheets), `nsw_rb_slot` (three
   sub-sheets), `nmirror_rb_slot`, `nfold_rb_slot`, `pmos_rb_tails` (two sub-sheets each).
3. **Sheet devices that are not in `s16_core`** [V]:
   - `bias_dist_pd`'s bandgap legs PB0..2, PBV, PBC0..2, PBCV (8 devices) are in `s16_bg`: PB0..2 / PBV in the
     common-centroid `pmos_bg_mirror` with `bg_core_pd`'s PA / PB, the cascodes in `pmos_bg_leg_cascodes` /
     `pmos_bg_cascodes` (the coordinator's split of 2026-12-01 18:08, for area).
   - `vcm_rb`'s RVCM (26 stripes) is in `s16_bg` (`l2s_rvcm`); `bypass_rb`'s CBM / CBR are slot-level cells outside
     the box (`capb_vcm`, `capb_vref`).
   - Sheet dummies: MDTN6 (`bias_tree_rb`) and MDT[0:1] (`vcm_rb`) are not drawn; MDTN7, MDPBN, MDM[0:1] are drawn
     as the primitives' own dummies with other sizes (DNRB W 2.4 = MDTN7; DTL 2 x 4 / 4 for MDPBN's 8 / 4; DNBD one
     W 3 for MDM's 2 x W 2).
4. **`s16_core` devices in no sheet** (section 2.8): 8 dummy groups drawn by the primitives (DOAE, DOAP0, DNPR,
   DTRI, DFLD, and the three above) and `bg_core_pd`'s SPG [V]. The owner's list is section 4.
5. **Ports.** `bias_dist_pd` has `en0_b`, `en1_b`, `en2_b`; the `slot_16` sheet ties all three to `en5_b`, and
   `s16_core` has the one net (correct as drawn; inside a `bias_dist_pd` cell they stay three pins, tied at the
   block level) [V]. Because of the split above, `s16_core` has ports that are internal nets of a sheet: `d0`,
   `d1`, `d2`, `vpcl` (inside `bias_dist_pd`), `ivcm` (a `bias_dist_pd` / `pad_ref_rb` net), `bg5` (SPG's gate,
   `bg_core_pd`); and `iout0` is internal to `s16_core` while it is the sheets' `irb` (`slot_16`), `iout0`
   (`bias_dist_pd`) and `iref` (`pad_ref_rb`) [V]. Section 3.3 lists the ports after the repartition.

## 2. Device by device

Columns: the sheet instance; its model and W / L / nf (um); its nodes d g s b with the sheet's ports written as the
`s16_core` nets they become; the `s16_core` device and the same for it; the layout primitive (instance letter in
`scripts/l2_slot/s16_core.py`, cell, device name in the primitive's netlist); status. nf is that of the netlists; the
layout's finger split is the primitive's (LVS compares total W).

### 2.1 oa_core_pd (`macros/oa_core_pd/schematic/xschem/oa_core_pd.sch`, 17 instances)

Ports (sheet = s16_core net): `vdd`, `vss`, `vpg` = `vpg_oa`, `vpc` = `vpc_oa`, `en` = `oa5`, `en_b` = `oa5_b`.

| sheet instance | model | W / L / nf (sheet) | d g s b (sheet, ports as s16_core nets) | s16_core device | W / L / nf (s16_core) | d g s b (s16_core) | layout: instance, primitive | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| XMS2 | nfet_06v0 | 10 / 1 | ks vbr vss vss | MS2 | 10 / 1 | ks_oa vbr vss vss | D: `oa_nsmall_slot` (M2) | same |
| XMS3 | nfet_06v0 | 0.5 / 2 | vpc_oa ks vss vss | MS3 | 0.5 / 2 | vpc_oa ks_oa vss vss | D: `oa_nsmall_slot` (M3) | same |
| XP0 | pfet_06v0 | 4 / 4 | vpg_oa vpg_oa vdd vdd | P0 | 4 / 4 | vpg_oa vpg_oa vdd vdd | A: `pmos_oa_mirror` (MP0_*) | same |
| XP0C | pfet_06v0 | 1 / 1 | vpc_oa vpc_oa vpg_oa vdd | P0C | 1 / 1 | vpc_oa vpc_oa vpg_oa vdd | E: `pmos_oa_cascodes` (MP0C) | same |
| XMC10 | nfet_06v0 | 10 / 1 | vpc_oa vbr d10 vss | MC10 | 10 / 1 | vpc_oa vbr d10 vss | D: `oa_nsmall_slot` (M0) | same |
| XM10 | nfet_06v0 | 90 / 2 / 18 | d10 vnc vres vss | M10 | 90 / 2 / 18 | d10 vnc vres vss | C: `oa_npair_slot` (M0) | same |
| XMCL | nfet_06v0 | 2 / 17.5 / 2 | vres vbr vss vss | MCL | 2 / 17.5 / 2 | vres vbr vss vss | B: `oa_triode_slot` (M2) | same |
| XP8 | pfet_06v0 | 32 / 4 / 8 | c8 vpg_oa vdd vdd | P8 | 32 / 4 / 8 | c8 vpg_oa vdd vdd | A: `pmos_oa_mirror` (MP8_*) | same |
| XP8C | pfet_06v0 | 8 / 1 / 2 | vnc vpc_oa c8 vdd | P8C | 8 / 1 / 2 | vnc vpc_oa c8 vdd | E: `pmos_oa_cascodes` (MP8C) | same |
| XM11 | nfet_06v0 | 45 / 2 / 9 | vnc vnc vss vss | M11 | 45 / 2 / 9 | vnc vnc vss vss | C: `oa_npair_slot` (M1) | same |
| XP2 | pfet_06v0 | 8 / 4 / 2 | c2 vpg_oa vdd vdd | P2 | 8 / 4 / 2 | c2 vpg_oa vdd vdd | A: `pmos_oa_mirror` (MP2_*) | same |
| XP2C | pfet_06v0 | 2 / 1 | vbr vpc_oa c2 vdd | P2C | 2 / 1 | vbr vpc_oa c2 vdd | E: `pmos_oa_cascodes` (MP2C) | same |
| XMCS | nfet_06v0 | 2 / 17.5 / 2 | vbr vbr vss vss | MCS | 2 / 17.5 / 2 | vbr vbr vss vss | B: `oa_triode_slot` (M1) | same |
| XSKS | nfet_06v0 | 1 / 1 | ks oa5_b vss vss | SKS | 1 / 1 | ks_oa oa5_b vss vss | D: `oa_nsmall_slot` (M1) | same |
| XSVPG | pfet_06v0 | 1 / 1 | vpg_oa oa5 vdd vdd | SVPG | 1 / 1 | vpg_oa oa5 vdd vdd | F: `pmos_slot_switches` (MSVPG) | same |
| XMS1A | pfet_06v0 | 0.5 / 50 | ms1 oa5_b vdd vdd | MS1A | 0.5 / 50 | ms1 oa5_b vdd vdd | M: `l2s_su_oa` (MMS1A) | same |
| XMS1B | pfet_06v0 | 0.5 / 50 | ks oa5_b ms1 vdd | MS1B | 0.5 / 50 | ks_oa oa5_b ms1 vdd | M: `l2s_su_oa` (MMS1B) | same |

Internal nets, sheet -> s16_core: `ks` -> `ks_oa`.

### 2.2 bias_dist_pd (`macros/bias_dist_pd/schematic/xschem/bias_dist_pd.sch`, 20 instances)

Ports (sheet = s16_core net): `vdd`, `vss`, `vpg_oa`, `vpc_oa`, `vpg_bg`, `vpc_bg`, `iout0`, `iout1`, `iout2`, `ivcm`, `en0_b` = `en5_b`, `en1_b` = `en5_b`, `en2_b` = `en5_b`, `selbg`, `selbg_b`.

| sheet instance | model | W / L / nf (sheet) | d g s b (sheet, ports as s16_core nets) | s16_core device | W / L / nf (s16_core) | d g s b (s16_core) | layout: instance, primitive | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| XPO0 | pfet_06v0 | 80 / 4 / 20 | net1 vpg_oa vdd vdd | PO0 | 80 / 4 / 20 | co0 vpg_oa vdd vdd | A: `pmos_oa_mirror` (MPO0_*) | same |
| XPOC0 | pfet_06v0 | 20 / 1 / 5 | d0 vpc_oa net1 vdd | POC0 | 20 / 1 / 5 | d0 vpc_oa co0 vdd | E: `pmos_oa_cascodes` (MPOC0) | same |
| XPB0 | pfet_06v0 | 24 / 4 / 4 | net2 vpg_bg vdd vdd | - |  |  | s16_bg `pmos_bg_mirror` (J), common centroid with bg_core_pd PA / PB | not in s16_core |
| XPBC0 | pfet_06v0 | 12 / 1 / 2 | d0 vpcl net2 vdd | - |  |  | s16_bg `pmos_bg_leg_cascodes` (H) | not in s16_core |
| XPS0 | pfet_06v0 | 4 / 1 | iout0 en5_b d0 vdd | PS0 | 4 / 1 | iout0 en5_b d0 vdd | F: `pmos_slot_switches` (MPS0) | same |
| XPO1 | pfet_06v0 | 80 / 4 / 20 | net3 vpg_oa vdd vdd | PO1 | 80 / 4 / 20 | co1 vpg_oa vdd vdd | A: `pmos_oa_mirror` (MPO1_*) | same |
| XPOC1 | pfet_06v0 | 20 / 1 / 5 | d1 vpc_oa net3 vdd | POC1 | 20 / 1 / 5 | d1 vpc_oa co1 vdd | E: `pmos_oa_cascodes` (MPOC1) | same |
| XPB1 | pfet_06v0 | 24 / 4 / 4 | net4 vpg_bg vdd vdd | - |  |  | s16_bg `pmos_bg_mirror` (J) | not in s16_core |
| XPBC1 | pfet_06v0 | 12 / 1 / 2 | d1 vpcl net4 vdd | - |  |  | s16_bg `pmos_bg_leg_cascodes` (H) | not in s16_core |
| XPS1 | pfet_06v0 | 4 / 1 | iout1 en5_b d1 vdd | PS1 | 4 / 1 | iout1 en5_b d1 vdd | F: `pmos_slot_switches` (MPS1) | same |
| XPO2 | pfet_06v0 | 80 / 4 / 20 | net5 vpg_oa vdd vdd | PO2 | 80 / 4 / 20 | co2 vpg_oa vdd vdd | A: `pmos_oa_mirror` (MPO2_*) | same |
| XPOC2 | pfet_06v0 | 20 / 1 / 5 | d2 vpc_oa net5 vdd | POC2 | 20 / 1 / 5 | d2 vpc_oa co2 vdd | E: `pmos_oa_cascodes` (MPOC2) | same |
| XPB2 | pfet_06v0 | 24 / 4 / 4 | net6 vpg_bg vdd vdd | - |  |  | s16_bg `pmos_bg_mirror` (J) | not in s16_core |
| XPBC2 | pfet_06v0 | 12 / 1 / 2 | d2 vpcl net6 vdd | - |  |  | s16_bg `pmos_bg_leg_cascodes` (H) | not in s16_core |
| XPS2 | pfet_06v0 | 4 / 1 | iout2 en5_b d2 vdd | PS2 | 4 / 1 | iout2 en5_b d2 vdd | F: `pmos_slot_switches` (MPS2) | same |
| XPBV | pfet_06v0 | 24 / 4 / 4 | net7 vpg_bg vdd vdd | - |  |  | s16_bg `pmos_bg_mirror` (J) | not in s16_core |
| XPBCV | pfet_06v0 | 12 / 1 / 2 | ivcm vpc_bg net7 vdd | - |  |  | s16_bg `pmos_bg_cascodes` (I), with bg_core_pd PBC / PAC | not in s16_core |
| XTSN | nfet_06v0 | 1 / 1 | vpc_bg selbg vpcl vss | TSN | 1 / 1 | vpc_bg selbg vpcl vss | G: `l2s_tsn` (M*) | same |
| XTSP | pfet_06v0 | 1 / 1 | vpc_bg selbg_b vpcl vdd | TSP | 1 / 1 | vpc_bg selbg_b vpcl vdd | F: `pmos_slot_switches` (MTSP) | same |
| XSPU | pfet_06v0 | 1 / 1 | vpcl selbg vdd vdd | SPU | 1 / 1 | vpcl selbg vdd vdd | F: `pmos_slot_switches` (MSPU) | same |

Internal nets, sheet -> s16_core: `net1` -> `co0`, `net3` -> `co1`, `net5` -> `co2`.

### 2.3 bias_tree_rb (`macros/pad_ref_rb/schematic/xschem/bias_tree_rb.sch`, 11 instances)

Ports (sheet = s16_core net): `vdd`, `vss`, `iref` = `iout0`, `ni`, `vbp`, `vbnc`, `en` = `en5`, `en_b` = `en5_b`.

| sheet instance | model | W / L / nf (sheet) | d g s b (sheet, ports as s16_core nets) | s16_core device | W / L / nf (s16_core) | d g s b (s16_core) | layout: instance, primitive | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| XMDTN6 | nfet_06v0 | 2 / 6 | vss ni vss vss | - |  |  | not drawn (the layout's DNRB stands for MDTN7 only) | not in s16_core |
| XMDTN7 | nfet_06v0 | 2.4 / 6 | vss ni vss vss | - |  |  | drawn as DNRB (`nmirror_rb_slot` M3: W 2.4 L 6, gate ni) | not in s16_core |
| XTGN | nfet_06v0 | 1 / 1 | iout0 en5 ni vss | TGN | 1 / 1 | iout0 en5 ni vss | R4: `nsw_rb_slot` (M0) | same |
| XTGP | pfet_06v0 | 1 / 1 | ni en5_b iout0 vdd | TGP | 1 / 1 | ni en5_b iout0 vdd | R8: `l2s_tgp` (MTGP) | same |
| XTDN | nfet_06v0 | 1 / 1 | ni en5_b vss vss | TDN | 1 / 1 | ni en5_b vss vss | R4: `nsw_rb_slot` (M1) | same |
| XNI | nfet_06v0 | 6 / 6 / 5 | ni ni vss vss | NI | 6 / 6 / 5 | ni ni vss vss | R1: `nmirror_rb_slot` (M0) | same |
| XNBP | nfet_06v0 | 2.4 / 6 / 2 | vbp ni vss vss | NBP | 2.4 / 6 / 2 | vbp ni vss vss | R1: `nmirror_rb_slot` (M1) | same |
| XBP | pfet_06v0 | 8 / 4 | vbp vbp vdd vdd | BP | 8 / 4 | vbp vbp vdd vdd | R5: `pmos_rb_tails` (MBP_0) | same |
| XPBNC | pfet_06v0 | 8 / 4 | vbnc vbp vdd vdd | PBNC | 8 / 4 | vbnc vbp vdd vdd | R5: `pmos_rb_tails` (MPBNC_2) | same |
| XBNC | nfet_06v0 | 1 / 15 | vbnc vbnc vss vss | BNC | 1 / 15 | vbnc vbnc vss vss | R3: `nfold_rb_slot` (M0) | same |
| XMDPBN | pfet_06v0 | 8 / 4 | vdd vbp vdd vdd | - |  |  | drawn as DTL (`pmos_rb_tails` MTD0 + MTD1: 2 x W 4 L 4, gate vbp) | not in s16_core |

### 2.4 vcm_rb (`macros/pad_ref_rb/schematic/xschem/vcm_rb.sch`, 37 instances)

Ports (sheet = s16_core net): `vdd`, `vss`, `vbp`, `ivcm`, `vcm` = `vcm_rb`, `en_b` = `en5_b`.

| sheet instance | model | W / L / nf (sheet) | d g s b (sheet, ports as s16_core nets) | s16_core device | W / L / nf (s16_core) | d g s b (s16_core) | layout: instance, primitive | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| XBT | pfet_06v0 | 20 / 4 / 2 | bt vbp vdd vdd | BT | 20 / 4 / 2 | bt vbp vdd vdd | R5: `pmos_rb_tails` (MBT_1) | same |
| XBA | pfet_06v0 | 20 / 1 / 2 | bd ivcm bt bt | BA | 20 / 1 / 2 | bd ivcm bt bt | R6: `pmos_rb_tubs` (MBA) | same |
| XBB | pfet_06v0 | 20 / 1 / 2 | vcm_rb vcm_rb bt bt | BB | 20 / 1 / 2 | vcm_rb vcm_rb bt bt | R6: `pmos_rb_tubs` (MBB) | same |
| XBD | nfet_06v0 | 6 / 6 / 4 | bd bd vss vss | BD | 6 / 6 / 4 | bd bd vss vss | R2: `nmirror_bd_slot` (M0) | same |
| XBM | nfet_06v0 | 6 / 6 / 4 | vcm_rb bd vss vss | BM | 6 / 6 / 4 | vcm_rb bd vss vss | R2: `nmirror_bd_slot` (M1) | same |
| XSPD | nfet_06v0 | 1 / 1 | vcm_rb en5_b vss vss | SPDC | 1 / 1 | vcm_rb en5_b vss vss | R4: `nsw_rb_slot` (M2) | renamed SPD -> SPDC |
| XMDT[1] | pfet_06v0 | 10 / 4 | vdd vbp vdd vdd | - |  |  | not drawn | not in s16_core |
| XMDT[0] | pfet_06v0 | 10 / 4 | vdd vbp vdd vdd | - |  |  | not drawn | not in s16_core |
| XMDM[1] | nfet_06v0 | 2 / 6 | vss bd vss vss | - |  |  | drawn as DNBD (`nmirror_bd_slot` M2: one W 3 L 6, gate bd), not 2 x W 2 | not in s16_core |
| XMDM[0] | nfet_06v0 | 2 / 6 | vss bd vss vss | - |  |  | drawn as DNBD (`nmirror_bd_slot` M2: one W 3 L 6, gate bd), not 2 x W 2 | not in s16_core |
| XCB | cap_nmos_06v0_b | 12 / 12 | vcm_rb vss | CB | 12 / 12 | vcm_rb vss | R7: `capb_cb` (XC0) | same |
| XRVCM_0..25 | ppolyf_u_1k_6p0 | 1 / 7.9 each, 26 in series | ivcm ... vss (taps `rvcm_9`, `gh` named on the sheet) | - |  |  | s16_bg `l2s_rvcm` (RV), 26 stripes + 4 dummy stripes | not in s16_core |

### 2.5 vref_s2d_rb (`macros/pad_ref_rb/schematic/xschem/vref_s2d_rb.sch`, 3 instances)

Ports (sheet = s16_core net): `vdd`, `vss`, `ni`, `vbnc`, `vref` = `vref_rb`, `en_b` = `en5_b`.

| sheet instance | model | W / L / nf (sheet) | d g s b (sheet, ports as s16_core nets) | s16_core device | W / L / nf (s16_core) | d g s b (s16_core) | layout: instance, primitive | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| XF | nfet_06v0 | 40 / 2 / 4 | vdd vbnc vref_rb vss | F | 40 / 2 / 4 | vdd vbnc vref_rb vss | R3: `nfold_rb_slot` (M2) | same |
| XSF | nfet_06v0 | 2 / 6 / 2 | vref_rb ni vss vss | SF | 2 / 6 / 2 | vref_rb ni vss vss | R1: `nmirror_rb_slot` (M2) | same |
| XSPD | nfet_06v0 | 1 / 1 | vref_rb en5_b vss vss | SPDR | 1 / 1 | vref_rb en5_b vss vss | R4: `nsw_rb_slot` (M3) | renamed SPD -> SPDR |

### 2.6 bypass_rb (`macros/pad_ref_rb/schematic/xschem/bypass_rb.sch`, 2 instances)

Ports (sheet = s16_core net): `vss`, `vcm` = `vcm_rb`, `vref` = `vref_rb`.

| sheet instance | model | W / L / nf (sheet) | d g s b (sheet, ports as s16_core nets) | s16_core device | W / L / nf (s16_core) | d g s b (s16_core) | layout: instance, primitive | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| XCBM | cap_nmos_06v0_b | 24 / 24 | vcm_rb vss | - |  |  | slot_16 `capb_vcm` at (315.13, 148.23), outside the art box | not in s16_core |
| XCBR | cap_nmos_06v0_b | 36 / 36 | vref_rb vss | - |  |  | slot_16 `capb_vref` at (269.93, 136.23), outside the art box | not in s16_core |

### 2.7 bg_core_pd (`macros/bg_core_pd/schematic/xschem/bg_core_pd.sch`, 87 instances; only SPG is in s16_core, the rest is `s16_bg`)

Ports (sheet = s16_core net): `vdd`, `vss`, `vpg` = `vpg_bg`, `vpc` = `vpc_bg`, `en` = `bg5`, `en_b` = `bg5_b`.

| sheet instance | model | W / L / nf (sheet) | d g s b (sheet, ports as s16_core nets) | s16_core device | W / L / nf (s16_core) | d g s b (s16_core) | layout: instance, primitive | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| XSPG | pfet_06v0 | 1 / 1 | vpg_bg bg5 vdd vdd | SPG | 1 / 1 | vpg_bg bg5 vdd vdd | F: `pmos_slot_switches` (MSPG) | same |

### 2.8 s16_core devices in no sheet

| s16_core device | model | W / L / nf | d g s b | layout: instance, primitive | what it is |
| --- | --- | --- | --- | --- | --- |
| DOAE | pfet_06v0 | 24 / 4 / 6 | vdd vdd vdd vdd | A: `pmos_oa_mirror` (MDE*) | row-end dummies of the OA mirror array (6 x 4 / 4, all vdd) |
| DOAP0 | pfet_06v0 | 4 / 4 | vpg_oa vdd vdd vdd | A: `pmos_oa_mirror` (MDP0_*) | second finger of P0's pair slot (P0 has one unit): off device vpg_oa - vdd, gate vdd |
| DNPR | nfet_06v0 | 10 / 2 / 2 | vres vnc vres vss | C: `oa_npair_slot` (M2) | end dummies of the M10 / M11 row, on vres (gate vnc) |
| DTRI | nfet_06v0 | 2 / 17.5 / 2 | vbr vbr vbr vss | B: `oa_triode_slot` (M0) | end dummies of the MCS / MCL triode row, all on vbr |
| DNRB | nfet_06v0 | 2.4 / 6 / 2 | vss ni vss vss | R1: `nmirror_rb_slot` (M3) | end dummies of the NI / NBP / SF row, gate ni (stands for the sheet's MDTN7) |
| DNBD | nfet_06v0 | 3 / 6 / 2 | vss bd vss vss | R2: `nmirror_bd_slot` (M2) | end dummies of the BD / BM row, gate bd (stands for the sheet's MDM[0:1]) |
| DFLD | nfet_06v0 | 20 / 2 / 2 | vdd vbnc vdd vss | R3: `nfold_rb_slot` (M1) | end dummies of the F / BNC row, on vdd, gate vbnc |
| DTL | pfet_06v0 | 8 / 4 / 8 | vdd vbp vdd vdd | R5: `pmos_rb_tails` (MTD0, MTD1) | end dummies of the BP / BT / PBNC row, gate vbp (stands for the sheet's MDPBN) |

### 2.9 Layout primitives of s16_core and the sheets their devices come from

| instance | primitive | devices (sheet) | sheets mixed |
| --- | --- | --- | --- |
| R1 | `nmirror_rb_slot` | NI (bias_tree_rb), NBP (bias_tree_rb), SF (vref_s2d_rb), DNRB (dummy) | 2: bias_tree_rb, vref_s2d_rb |
| R2 | `nmirror_bd_slot` | BD (vcm_rb), BM (vcm_rb), DNBD (dummy) | 1: vcm_rb |
| R5 | `pmos_rb_tails` | BP (bias_tree_rb), BT (vcm_rb), PBNC (bias_tree_rb), DTL (dummy) | 2: bias_tree_rb, vcm_rb |
| R6 | `pmos_rb_tubs` | BA (vcm_rb), BB (vcm_rb) | 1: vcm_rb |
| R3 | `nfold_rb_slot` | BNC (bias_tree_rb), DFLD (dummy), F (vref_s2d_rb) | 2: bias_tree_rb, vref_s2d_rb |
| R7 | `capb_cb` | CB (vcm_rb) | 1: vcm_rb |
| R4 | `nsw_rb_slot` | TGN (bias_tree_rb), TDN (bias_tree_rb), SPDC (vcm_rb), SPDR (vref_s2d_rb) | 3: bias_tree_rb, vcm_rb, vref_s2d_rb |
| R8 | `l2s_tgp` | TGP (bias_tree_rb) | 1: bias_tree_rb |
| A | `pmos_oa_mirror` | P0 (oa_core_pd), P2 (oa_core_pd), P8 (oa_core_pd), PO0 (bias_dist_pd), PO1 (bias_dist_pd), PO2 (bias_dist_pd), DOAE (dummy), DOAP0 (dummy) | 2: bias_dist_pd, oa_core_pd |
| M | `l2s_su_oa` | MS1A (oa_core_pd), MS1B (oa_core_pd) | 1: oa_core_pd |
| B | `oa_triode_slot` | DTRI (dummy), MCS (oa_core_pd), MCL (oa_core_pd) | 1: oa_core_pd |
| G | `l2s_tsn` | TSN (bias_dist_pd) | 1: bias_dist_pd |
| C | `oa_npair_slot` | M10 (oa_core_pd), M11 (oa_core_pd), DNPR (dummy) | 1: oa_core_pd |
| D | `oa_nsmall_slot` | MC10 (oa_core_pd), SKS (oa_core_pd), MS2 (oa_core_pd), MS3 (oa_core_pd) | 1: oa_core_pd |
| E | `pmos_oa_cascodes` | POC0 (bias_dist_pd), POC1 (bias_dist_pd), POC2 (bias_dist_pd), P8C (oa_core_pd), P0C (oa_core_pd), P2C (oa_core_pd) | 2: bias_dist_pd, oa_core_pd |
| F | `pmos_slot_switches` | PS0 (bias_dist_pd), PS1 (bias_dist_pd), PS2 (bias_dist_pd), SVPG (oa_core_pd), SPG (bg_core_pd), TSP (bias_dist_pd), SPU (bias_dist_pd) | 3: bg_core_pd, bias_dist_pd, oa_core_pd |

## 3. Proposed hierarchy (the phase 3 blocks)

### 3.1 Cells

One layout cell per drawn sheet, each LVS-clean on its own against the netlist xschem writes from its sheet (plus
the dummies of section 4 once the owner settles them), assembled in `s16_core` with the same frame (the art box,
455.25 x 37.35 um), the same Metal4 shield and Metal3 block wiring as now:

| cell | contents (sheet instances) | where | area, rough [I] |
| --- | --- | --- | --- |
| `oa_core_pd` | all 17; its own mirror array (P0, P2, P8: 11 units of 4 / 4 um) and cascode row | box | ~3 700 um2 |
| `bias_dist_pd` | all 20: PO0..2 array (60 units), PB0..2 / PBV array (24 units), the 7 cascodes in one row, PS0..2, TSN, TSP, SPU | box | ~5 100 um2 (3 650 now + 1 430 from `s16_bg`) |
| `bias_tree_rb` | 11 (with MDTN6, MDTN7, MDPBN as drawn on the sheet) | box | ~1 100 um2 |
| `vcm_rb` | 37 (with MDT[0:1], MDM[0:1], CB and the 26 RVCM stripes) | box | ~2 100 um2 (1 365 + RVCM 614 from `s16_bg`) |
| `vref_s2d_rb` | 3 | box | ~700 um2 |
| `bypass_rb` | CBM, CBR | slot level, outside the box (where `capb_vcm` / `capb_vref` are now) | ~2 300 um2 |
| `bg_core_pd` | SPG moves to `s16_bg` (with the rest of the sheet) | `s16_bg` | - |

`pad_ref_rb` itself has no layout cell: its four sub-sheet cells are placed directly (three in the box, `bypass_rb`
outside), and the `slot_16` LVS checks the wiring against the `slot_16` sheet, which instantiates `pad_ref_rb`
(flattened on both sides). Under the box: ~12 700 um2 of 17 004 (75 %) by the current primitives' density, against
10 473 (62 %) now; separate cells with their own rings add some of that again [I]. Without the bandgap legs and RVCM
(decision 1 below, option b): ~10 700 um2 (63 %).

### 3.2 Placement in the box (west = pad side)

| x in the box (um) | cell | reason |
| --- | --- | --- |
| 0 .. ~115 | `bias_tree_rb`, `vref_s2d_rb`, `vcm_rb` (two rows) | as now: `vcm_rb` / `vref_rb` leave toward the pads and the control row |
| ~120 .. ~235 | `oa_core_pd` | as now (its mirror, start-up, triode and pair stay together) |
| ~240 .. 455 | `bias_dist_pd` | east end, above `s16_bg` (slot x 449..687 = box x 217..455): `vpg_bg` / `vpc_bg` come up from the bandgap, `iout1` / `iout2` leave at the bottom edge as now |

### 3.3 `s16_core` ports after the repartition

`vdd`, `vss` (shield), `vref_rb`, `vcm_rb`, `en5`, `en5_b`, `iout1`, `iout2`, `vpg_bg`, `vpc_bg`, `selbg`,
`selbg_b`, `oa5`, `oa5_b` (14, from 20). Gone: `d0`, `d1`, `d2`, `vpcl`, `ivcm` (inside `bias_dist_pd` /
between it and `vcm_rb` once the legs and RVCM are in the box), `bg5` (SPG goes to `s16_bg`, which needs `bg5`
from the control row: one more net there).

## 4. For the owner: decisions and dummies (sheets not edited)

**The owner's answers (2026-12-03, in the l2-slot session):**

| question | answer | consequence |
| --- | --- | --- |
| 1, bandgap legs | "(a) move the legs" | PB0..2 / PBV go in the `bias_dist_pd` cell (own array, end dummies); `s16_bg`'s `pmos_bg_mirror` holds PA / PB only, `pmos_bg_cascodes` PBC / PAC only; `pmos_bg_leg_cascodes` goes away; five nets between `s16_core` and `s16_bg` disappear |
| 2, OA mirror | "split with the two arrays abutted" | `pmos_oa_core_mirror` (P0, P2, P8) and `pmos_dist_oa_mirror` (PO0..2) as two arrays, abutted; the cascodes split as well: P8C a single transistor `l2s_p_w8l1nf2` (l2-slot), `pmos_oa_cascodes` POC0..2 only (coordinator 717ddc1a) |
| 3, cross-sheet copies | "separate cells side by side" | BT (`vcm_rb`) next to BP (`bias_tree_rb`), SF (`vref_s2d_rb`) next to NI (`bias_tree_rb`), separate cells |
| 4, dummies | "go on the sheets" | the dummies listed below are added to the sheets (g2-slot's sheets), with the connections in the table, gate-line end dummies on the gate net (owner, 01:26), except the F row ends (DFLD, removed by the owner); then each cell's LVS reference is the sheet alone |
| 5, supply pins on Metal5 | "the blocks should not go above metal 3, but supply routing can, just as long as there's space for WIR SIND PAPST with metal 4 shield underneath somewhere" | blocks: Metal1 to Metal3; slot-level supply routing may use Via3 to Metal5; `papst_text` keeps a place in the slot with a Metal4 shield under it (`aloisius_art` may still go) |

The recommended options are those the frame list (section 8) already assumed, so the frames stay as they are,
except P8C.

**Decision 1, bandgap legs.** `bias_dist_pd`'s PB0..2 / PBV share a common-centroid array with `bg_core_pd`'s PA /
PB in `s16_bg`. One cell per sheet means either (a) the legs move into the `bias_dist_pd` cell under the art
(placed at the box's east end, about 20 to 40 um above `s16_bg`'s mirror), losing the shared centroid with PA / PB;
or (b) they stay in `s16_bg`'s array and `bias_dist_pd` is drawn as two cells (OA part in the box, BG part in
`s16_bg`), LVS-checked as one at the block level. Recommendation: (a). The leg currents' error from two separate
arrays a few tens of um apart is a gradient effect, small next to the random mismatch of 24 / 4 um devices [I];
and it removes five nets between `s16_core` and `s16_bg`. It also changes what l1-pmos-arrays is redrawing for
`s16_bg` now (on hold): `pmos_bg_mirror` would hold only PA / PB (+ dummies), `pmos_bg_leg_cascodes` would go
away, `pmos_bg_cascodes` would hold PBC / PAC only. That needs to be settled before either session draws.

**Decision 2, OA mirror.** The same holds inside the box: P0 / P2 / P8 (`oa_core_pd`) and PO0..2
(`bias_dist_pd`) share one 77-unit common-centroid array today, P0C / P2C / P8C and POC0..2 one cascode row.
Per-sheet cells give two arrays and two rows; placed abutting (the `oa_core_pd` array next to the PO array) the
distance is a few um [I]. Recommendation: split, abutted.

**Decision 3, cross-sheet copies in the replica bias.** BT (`vcm_rb`) is a copy of BP (`bias_tree_rb`) and SF
(`vref_s2d_rb`) a copy of NI (`bias_tree_rb`); today each pair shares one array. Per-sheet cells separate them
(section 7.4). Recommendation: separate, placed next to each other.

**Dummies the layout needs that no sheet has** (proposed connections; the owner decides whether they go on the
sheets; until then each cell's LVS reference is "sheet + this list"):

| sheet | dummies | connection | why |
| --- | --- | --- | --- |
| `oa_core_pd` | mirror array row ends, 2 per row (4 / 4 um) | D = G = S = B = `vdd` | edge fingers of the P0 / P2 / P8 array |
| `oa_core_pd` | partner finger of P0 (one unit in a pair slot) | D = `vpg`, G = S = B = `vdd` (off) | P0 has an odd unit count |
| `oa_core_pd` | M10 / M11 row ends (W 5, L 2) | D = S = `vres`, G = `vnc` | as now (DNPR) |
| `oa_core_pd` | MCS / MCL row ends (W 1, L 17.5) | D = G = S = `vbr` | as now (DTRI) |
| `bias_dist_pd` | PO and PB array row ends (4 / 4 um) | D = G = S = B = `vdd` | edge fingers |
| ~~`vref_s2d_rb`~~ | ~~F row ends (W 10, L 2)~~ | ~~D = S = `vdd`, G = `vbnc`~~ | removed: the owner dropped DFLD from `nfold_rb_slot` (coordinator ACCEPTANCE, migration acd6d4d5); not added to the sheet |

**Sheet dummies drawn differently today** (phase 2 draws the sheet's): MDTN6 (W 2 L 6, gate `ni`) and MDT[0:1]
(2 x W 10 L 4, gate `vbp`) are missing; MDTN7 = DNRB (same); MDPBN (W 8 L 4) is drawn as 2 x W 4; MDM[0:1]
(2 x W 2 L 6) is drawn as one W 3.

**Named but unused on the sheets:** `vcm_rb`'s RVCM string carries the labels `rvcm_9` and `gh` at two taps; no
device connects there [V]. `bias_dist_pd`'s cascode nodes are unnamed (`net1` .. `net7`); names like `co0` / `cb0`
would make the layout's net names follow the sheet (optional).

## 5. Phase 2 and 3 outline (after acceptance)

1. Phase 2 (L1 sessions): the new primitive cells of section 7.4, each KLayout DRC 0, LVS against its own netlist,
   Magic DRC 0. Phase 3 (here): one block per sheet built only from those primitives plus routing (no flat
   generator), reference netlist = xschem netlist of the sheet (+ section 4); per block: KLayout DRC 0, KLayout LVS
   match, Magic DRC 0, netgen match, one negative test (a changed device must fail).
2. `s16_core` assembled from the cells (placement of 3.2, Metal3 wiring, Metal4 shield as now); `slot_16` rebuilt;
   slot-level LVS against the `slot_16` sheet's netlist; box check; `lvs_equiv_all.sh` updated.
3. The old flat cell stays in git history and on the branch until the new block is accepted. If decision 1 is (a),
   `s16_bg` changes too (outside this task's scope while it is on hold).

### 5.1 Owner, 2026-12-03 ~01:45 UTC: the rebuild ignores the art (migration f381e89e)

"For the rebuild, do not take the art into account. Do not go above metal 3, but Aloisius can be removed entirely if
necessary and so can WIR SIND PAPST. They completely got in the way for the first premature layout."
(`docs/launch/l2_s16_core_REPARTITION_TASK.md`, last section) [V].

- The floorplan is made for the circuit. The art box (455.25 x 37.35 um) and its frame no longer bound `s16_core`,
  so sections 3.2 (placement in the box) and 8's "under the box" area figures no longer constrain anything.
- The circuit uses Metal1 to Metal3 only: no Metal4 shield, no Via3 or above. The art (`aloisius_art`,
  `papst_text`) is removed if it is in the way; otherwise it goes where the circuit leaves room, without a DRC
  conflict.
- The box check becomes: no circuit shape on Via3, Metal4, Via4 or Metal5; slot boundary and pins as before.

**What uses Via3 and above today** (the current, pre-rebuild layout, shapes counted through the hierarchy) [V]:

| cell | Via3 | Metal4 | Via4 | Metal5 | what |
| --- | --- | --- | --- | --- | --- |
| all `macros/l2_slot_primitives` cells (18) | - | - | - | - | Metal1 / Metal2 only |
| `s16_bg`, `s16_ctrl` | - | - | - | - | Metal1 to Metal3 |
| `s16_core` | 47 | 2 | - | - | the Metal4 shield and its Via3 stacks to the substrate rings |
| `s16_analog` | 2 | 2 | 1 | - | channel wiring between the blocks |
| `slot_16` (top) | 17 | 13 | 17 | 11 | supply straps from the wrapper's Metal5 pins, the control row's Metal4 `vss` strip |
| `aloisius_art`, `papst_text` | - | 10 | - | 106 | the art |

**Conflict, answered by the owner (section 4, question 5: supply routing may go above Metal3; space for `papst_text` with a Metal4 shield under it):** the wrapper's four supply pins `vdd_3v3`, `vss_3v3`, `vdd_5v0`
and `vss_5v0` are on **Metal5** at the east edge (labels 81/10 at x 1273.095). All the other slot pins are on
Metal3 (42/10). The harness wrapper defines these pins; they were checked against it in SUMMARY row 17. With
nothing of the circuit on Via3 to Metal5, the circuit cannot reach its supplies. Proposal: one via stack (Metal3 -
Via3 - Metal4 - Via4 - Metal5) under each of the four supply pins, inside the pin area at the east edge and nowhere
else, exempt from the rule. The box check would then allow Via3 to Metal5 only inside those four pin rectangles.

## 6. Primitive-to-schematic map (task item 5)

`docs/migration/l2-slot/PRIM_SHEET_MAP.md`: per primitive cell the sheet instances it draws (sheet file, instance,
xschem x / y, finger / row / slot index inside the primitive), and one annotated image per sheet under `slot_16.sch`
(`render/<sheet>_prims.svg` / `.png`, xschem export, every MOSFET boxed and labelled with its primitive), with the
primitive dummies that have no sheet instance listed under each image. Sheets netlisted again on `migration` @
`eec51b5e`: 13 sheets, 0 mismatches [V].

## 7. MOSFET primitive inventory (task item 4)

The owner's amendment (2026-12-03): the blocks are re-laid out from MOSFET primitives, one block per sheet, built
only from primitives plus routing. So no primitive should hold devices of two sheets any more (section 2.9 lists
the seven that do now). Sizes are the sheets' (W / L in um, nf; m = 1 everywhere, the vector instances MDT[1:0]
and MDM[1:0] are two devices each) [V, section 2]. "Fits" means the existing cell holds exactly that group of this
sheet and nothing else. Existing cells: `macros/nmos_primitives` (l1-nmos-arrays, `2686c53`; `69808bb` adds the
stacked `bg_npair_slot`), `macros/l1_pmos_primitives` (l1-pmos-arrays, `ff6264e`; `3225e7f6` is unfinished work on
hold), `macros/passives` (`a242703`), and my `l2s_*` cells made with those generators. The owner's request for
`s16_bg` (2026-12-02, "transistors side by side, with abutted gates") is noted per group where devices share a gate
(column "shared gate"): those can be one stack on common poly fingers (l1-nmos-arrays' `stack_array.py`, the
unfinished PMOS counterpart in `3225e7f6`).

### 7.1 oa_core_pd (17 devices)

| group | devices (W / L / nf) | nets | matching, abutment | shared gate | existing cell | verdict |
| --- | --- | --- | --- | --- | --- | --- |
| PMOS mirror | P0 4/4/1 (diode), P2 8/4/2, P8 32/4/8: 11 units of 4/4 | G `vpg`, S `vdd`, D `vpg` / `c2` / `c8` | ratio 1 : 2 : 8, common centroid, end dummies | yes (`vpg`) | `pmos_oa_mirror` holds them with PO0..2 of `bias_dist_pd` | **new cell**: `mirror_array` with P0, P2, P8 only (2 rows of 6 pair slots; P0's partner finger an off dummy as now) |
| PMOS cascodes | P0C 1/1/1 (diode), P2C 2/1/1, P8C 8/1/2 | G `vpc`, S `vpg` / `c2` / `c8`, D `vpc` / `vbr` / `vnc` | same orientation, row | yes (`vpc`) | `pmos_oa_cascodes` holds them with POC0..2 | ~~new cell `device_row` P0C, P8C, P2C~~ (update 01:25): P0C, P2C single transistors (`l2s_p_w1l1`, `l2s_p_w2l1`, l2-slot, stretto stage); P8C in l1-pmos-arrays' `pmos_oa_cascodes` (5f96ffe0, with POC0..2: two sheets, section 8) |
| NMOS pair | M10 90/2/18, M11 45/2/9 (diode) | G `vnc`; S `vres` / `vss`; D `d10` / `vnc` | ratio 2 : 1 interdigitated (ABA), end dummies | yes (`vnc`) | `oa_npair_slot` (+ DNPR) | **fits** |
| NMOS triode pair | MCS 2/17.5/2 (diode), MCL 2/17.5/2 | G `vbr`; D `vbr` / `vres`; S `vss` | matched, common centroid (SLLS), end dummies | yes (`vbr`) | `oa_triode_slot` (+ DTRI) | **fits** |
| small NMOS | MC10 10/1, MS2 10/1, MS3 0.5/2, SKS 1/1 | MC10 `vpc` `vbr` `d10`; MS2 `ks` `vbr` `vss`; MS3 `vpc` `ks` `vss`; SKS `ks` `en_b` `vss` | none; MS2 / SKS share both diffusions (`ks`, `vss`) | MC10 / MS2 (`vbr`) | `oa_nsmall_slot` | ~~fits~~ (update 01:25): broken up, four single transistors (`l2s_n_w10l1` x 2, `l2s_n_w1l1`, `l2s_n_w0p5l2`), l2-slot, stretto stage |
| PMOS start-up and enable | MS1A 0.5/50, MS1B 0.5/50 (series, gate `en_b`), SVPG 1/1 (gate `en`) | `vdd` - `ms1` - `ks`; SVPG `vpg` - `vdd` | none; one n-well on `vdd` | MS1A / MS1B (`en_b`) | `l2s_su_oa` (MS1A / MS1B), SVPG in `pmos_slot_switches` (three sheets) | ~~new cell `switch_row` MS1A, MS1B, SVPG~~ (update 01:25): MS1A / MS1B stay `l2s_su_oa` (relaid, gates abutted); SVPG a single transistor (`l2s_p_w1l1`), l2-slot |
| dummies (not on the sheet) | mirror row ends, P0 partner, pair and triode row ends | section 4 | | | in the cells above | owner's list, section 4 |

### 7.2 bias_dist_pd (20 devices)

| group | devices (W / L / nf) | nets | matching, abutment | shared gate | existing cell | verdict |
| --- | --- | --- | --- | --- | --- | --- |
| OA leg mirror | PO0, PO1, PO2: 80/4/20 each (60 units of 4/4) | G `vpg_oa`, S `vdd`, D `net1` / `net3` / `net5` | equal legs, common centroid; must copy P0 of `oa_core_pd` (decision 2) | yes (`vpg_oa`) | `pmos_oa_mirror` (with P0 / P2 / P8) | **new cell**: `mirror_array` PO0..2 (3 rows x 10 pair slots, end dummies) |
| OA leg cascodes | POC0..2: 20/1/5 each | G `vpc_oa`, S `net1/3/5`, D `d0` / `d1` / `d2` | equal, row | yes (`vpc_oa`) | `pmos_oa_cascodes` (with P0C / P2C / P8C) | **new cell**: `device_row` POC0..2 |
| BG leg mirror | PB0, PB1, PB2, PBV: 24/4/4 each | G `vpg_bg`, S `vdd`, D `net2/4/6/7` | equal, common centroid; copy PB of `bg_core_pd` (decision 1) | yes (`vpg_bg`) | `pmos_bg_mirror` (with PA / PB, `s16_bg`) | **new cell** (decision 1 a): `mirror_array` PB0..2, PBV (2 rows x 4 pair slots, 6 um fingers) |
| BG leg cascodes | PBC0..2: 12/1/2 (gate `vpcl`); PBCV 12/1/2 (gate `vpc_bg`) | S `net2/4/6/7`, D `d0..2` / `ivcm` | equal, row | PBC0..2 (`vpcl`); PBCV shares `vpc_bg` with `bg_core_pd`'s PBC / PAC, not with these | `pmos_bg_leg_cascodes` (PBC0..2, fits); PBCV in `pmos_bg_cascodes` (with PBC / PAC) | **fits** for PBC0..2 (or its stacked version); PBCV: a single transistor `l2s_p_w12l1nf2`, l2-slot, stretto stage (coordinator 01:48; no `pmos_dist_bgv_cascode`) |
| output switches | PS0, PS1, PS2: 4/1/1 | G `en0_b` / `en1_b` / `en2_b`, S `d0..2`, D `iout0..2` | none | no (three gate pins, one net at the block level) | `pmos_slot_switches` (three sheets) | ~~new cell `switch_row` PS0..2, TSP, SPU~~ (update 01:25): three single transistors (`l2s_p_w4l1`), l2-slot, stretto stage |
| select | TSN (NMOS) 1/1; TSP, SPU (PMOS) 1/1 | TSN / TSP `vpc_bg` - `vpcl`, gates `selbg` / `selbg_b`; SPU `vpcl` - `vdd`, gate `selbg` | none | TSN / SPU (`selbg`, different types) | TSN: `l2s_tsn` (fits); TSP, SPU: in `pmos_slot_switches` | TSN **fits** (`l2s_tsn`, relaid); TSP, SPU single transistors (`l2s_p_w1l1`), l2-slot, stretto stage |
| dummies (not on the sheet) | mirror row ends | `vdd` | | | | owner's list, section 4 |

### 7.3 pad_ref_rb sub-sheets

| sheet | group | devices (W / L / nf) | nets | matching, abutment | shared gate | existing cell | verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bias_tree_rb | NMOS mirror | NI 6/6/5 (diode), NBP 2.4/6/2; dummies MDTN6 2/6, MDTN7 2.4/6 | G `ni`, S `vss`, D `ni` / `vbp`; dummies D = S = `vss` | ratio 5 : 2, interdigitated, the sheet's two dummies | yes (`ni`) | `nmirror_rb_slot` (with SF of `vref_s2d_rb`; dummy W 2.4 only) | **new cell**: finger row NI, NBP + MDTN6, MDTN7 as on the sheet |
| bias_tree_rb | PMOS mirror | BP 8/4 (diode), PBNC 8/4; dummy MDPBN 8/4 | G `vbp`, S `vdd`, D `vbp` / `vbnc`; MDPBN D = S = `vdd` | equal, common centroid; BT of `vcm_rb` copies BP (cross-sheet) | yes (`vbp`) | `pmos_rb_tails` (with BT of `vcm_rb`) | **new cell**: `tail_row` BP, PBNC, MDPBN |
| bias_tree_rb | NMOS diode | BNC 1/15 | `vbnc` diode to `vss` | none | - | in `nfold_rb_slot` (with F of `vref_s2d_rb`) | ~~new cell, one strip with TGN / TDN~~ (owner, migration 67245e31): single transistor `l2s_n_w1l15`, l2-slot, stretto stage |
| bias_tree_rb | switches | TGN (N) 1/1 gate `en`, TDN (N) 1/1 gate `en_b`; TGP (P) 1/1 gate `en_b` | TGN / TGP `iref` - `ni`, TDN `ni` - `vss` | none | TDN / TGP (`en_b`, different types) | TGN / TDN in `nsw_rb_slot` (three sheets); TGP `l2s_tgp` (fits) | **new cell**: NMOS strips TGN, TDN, BNC; TGP **fits** |
| vcm_rb | PMOS tail | BT 20/4/2; dummies MDT[1:0] 10/4 each | G `vbp`, S `vdd`, D `bt`; MDT D = S = `vdd` | BT copies BP (cross-sheet); dummies at its ends | yes (`vbp`) | in `pmos_rb_tails` (with BP / PBNC) | **new cell**: `tail_row` MDT0, BT, MDT1 |
| vcm_rb | PMOS pair | BA, BB: 20/1/2 each (BB diode), bulk = `bt` | G `ivcm` / `vcm`, S `bt`, D `bd` / `vcm` | matched pair in their own well (`bt`) | no | `pmos_rb_tubs` | **fits** |
| vcm_rb | NMOS mirror | BD 6/6/4 (diode), BM 6/6/4; dummies MDM[1:0] 2/6 each | G `bd`, S `vss`, D `bd` / `vcm` | equal, ABBA, the sheet's two dummies | yes (`bd`) | `nmirror_bd_slot` (dummies one W 3 in all) | **fits except the dummies**: regenerate with MDM as 2 x W 2 |
| vcm_rb | switch | SPD (N) 1/1 gate `en_b` | `vcm` - `vss` | none | - | in `nsw_rb_slot` (three sheets) | **new cell** (one strip), or a strip at the end of the BD / BM row |
| vcm_rb | MOS capacitor | CB 12 x 12 `cap_nmos_06v0_b` | `vcm` - `vss` | - | - | `capb_cb` (passives) | **fits** |
| vref_s2d_rb | NMOS follower | F 40/2/4 | G `vbnc`, D `vdd`, S `vref` | end dummies (DFLD, owner's list) | - | in `nfold_rb_slot` (with BNC) | **new cell**: finger row F |
| vref_s2d_rb | NMOS sink | SF 2/6/2 | G `ni`, S `vss`, D `vref` | copies NI of `bias_tree_rb` (cross-sheet) | `ni` (with NI / NBP, other sheet) | in `nmirror_rb_slot` | **new cell**: strip, with F and SPD in one `vref_s2d_rb` cell |
| vref_s2d_rb | switch | SPD (N) 1/1 gate `en_b` | `vref` - `vss` | none | - | in `nsw_rb_slot` | in the new `vref_s2d_rb` cell |
| bypass_rb | MOS capacitors | CBM 24 x 24, CBR 36 x 36 | `vcm` / `vref` - `vss` | - | - | `capb_vcm`, `capb_vref` (passives) | **fit** |

### 7.4 New cells needed (phase 2), by session

| session | new cell (name proposed) | sheet | contents | generator |
| --- | --- | --- | --- | --- |
| l1-pmos-arrays | `pmos_oa_core_mirror` | oa_core_pd | P0, P2, P8 (11 units 4/4) + end dummies + P0 partner | `mirror_array` |
| l1-pmos-arrays | ~~`pmos_oa_core_cascodes`~~ | oa_core_pd | ~~P0C, P8C, P2C~~: P8C went into `pmos_oa_cascodes` (5f96ffe0) with POC0..2; P0C, P2C single transistors (l2-slot) | `rot_row` |
| l1-pmos-arrays | ~~`pmos_oa_core_misc`~~ (dropped) | oa_core_pd | MS1A / MS1B stay `l2s_su_oa`; SVPG single transistor (l2-slot) | - |
| l1-pmos-arrays | `pmos_dist_oa_mirror` | bias_dist_pd | PO0..2 (60 units 4/4) + end dummies | `mirror_array` |
| l1-pmos-arrays | `pmos_dist_oa_cascodes`, drawn as `pmos_oa_cascodes` (5f96ffe0, with P8C) | bias_dist_pd | POC0..2 | `rot_row` |
| l1-pmos-arrays | `pmos_dist_bg_mirror` | bias_dist_pd | PB0..2, PBV (decision 1 a) + end dummies | `mirror_array` |
| l1-pmos-arrays | `pmos_dist_bg_cascodes` | bias_dist_pd | PBC0..2; PBCV a single transistor (l2-slot, `l2s_p_w12l1nf2`) | `device_row` |
| l1-pmos-arrays | ~~`pmos_dist_switches`~~ (dropped) | bias_dist_pd | PS0..2, TSP, SPU: single transistors (l2-slot, stretto stage) | - |
| l1-pmos-arrays | `pmos_tree_mirror` | bias_tree_rb | BP, PBNC, MDPBN | `tail_row` |
| l1-pmos-arrays | `pmos_vcm_tail` | vcm_rb | MDT0, BT, MDT1 | `tail_row` |
| l1-nmos-arrays | `nmirror_tree_rb` | bias_tree_rb | NI, NBP, MDTN6, MDTN7 | finger row |
| l1-nmos-arrays | `nsw_tree_rb` | bias_tree_rb | TGN, TDN (strips); BNC single transistor (l2-slot, `l2s_n_w1l15`) | strips |
| l1-nmos-arrays | `nmirror_bd_slot` (regenerated) | vcm_rb | BD, BM, MDM[1:0] as 2 x W 2 | `nmirror` |
| l1-nmos-arrays | `nsw_vcm_rb` | vcm_rb | SPD (one strip; or appended to the BD / BM row) | strips |
| l1-nmos-arrays | `nfold_vref_rb` | vref_s2d_rb | F (finger row, end dummies), SF, SPD (strips) | finger row + strips |

Single transistors placed by l2-slot at the stretto stage (update 2026-12-03 01:25, coordinator; owner): the devices of
`pmos_slot_switches`, `oa_nsmall_slot`, `bg_nsmall_slot` (`s16_bg`), P0C / P2C / P8C, PBCV and BNC, from the generic cells
`l2s_n_w10l1`, `l2s_n_w1l1`, `l2s_n_w0p5l2`, `l2s_n_w1l15`, `l2s_p_w4l1`, `l2s_p_w12l1nf2`, `l2s_p_w8l1nf2`, `l2s_p_w2l1`,
`l2s_p_w1l1`. The l1-pmos-arrays rows
`pmos_oa_core_misc`, `pmos_dist_switches` (above) and `pmos_bg_startup` (`s16_bg`) are dropped. So 12 new cells remain
(7 PMOS, 5 NMOS), against 15.

Unchanged and reused as they are: `oa_npair_slot`, `oa_triode_slot`, `l2s_su_oa`, `l2s_su_bg`, `l2s_tsn`, `l2s_tgp`, `pmos_rb_tubs`,
`capb_cb`, `capb_vcm`, `capb_vref`, `l2s_rvcm` (resistor), and `pmos_bg_leg_cascodes` if PBCV gets its own cell.
Retired once the blocks are rebuilt: `pmos_oa_mirror`, `pmos_oa_cascodes`, `pmos_slot_switches`, `pmos_rb_tails`,
`nmirror_rb_slot`, `nfold_rb_slot`, `nsw_rb_slot` (all mix sheets), and `oa_nsmall_slot`, `bg_nsmall_slot` (broken up). Two cross-sheet copies lose their
shared array this way: BT (`vcm_rb`) copies BP (`bias_tree_rb`), and SF (`vref_s2d_rb`) copies NI
(`bias_tree_rb`). Both are bias currents of the replica, where a gradient between neighbouring cells counts little
next to the devices' random mismatch [I]. They are added to the owner's decisions (decision 3: keep these two
pairs per sheet, as proposed, or in one shared cell).

## 8. Primitive frames on the sheets (draft; drawn after decisions 1 and 2)

Owner, 2026-12-03 (coordinator 00:18 / 00:22): the primitives are annotated on the transistor-level sheets as
dashed frames in the IHP style, one frame around all instances of one primitive, labelled with its cell name. This
replaces the boxed images of section 6 (they stay as the map of the cells as built now). Graphics only: each sheet is
netlisted before and after drawing, and the two netlists must be identical. Frames show the phase 2 primitives
(section 7.4, recommended options: decision 1 a, decisions 2 and 3 split), so no primitive spans two sheets. Nothing
is drawn on the sheets yet; this section is the frame list and a preview.

**IHP style** (tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single, `claude/c4-replica-bias`, e.g.
`macros/oa_core_pd/schematic/xschem/oa_core_pd.sch`) [V]: a closed polygon on layer 10 with `dash=6`
(`P 10 5 x1 y1 x2 y1 x2 y2 x1 y2 x1 y1 {dash=6}`), its label above the top-left corner (`T {[X] text} x1+5 y1-20 0 0
0.3 0.3 {layer=10}`, details in a second line at 0.2). The IHP frames mark function groups (`[S] start-up`, `[C]
core`, `[E] enable`, `[R] output`, `[D] / [DM] layout dummies`) and, on `bias_dist_pd`, layout cells: `[S] input
slices (bdp_slice)`. The gf180 sheets already carry the function frames, ported. Proposal: primitive frames in the
same style with the tag `[P]` and the cell name (`[P] pmos_oa_core_mirror`). They can sit inside the function frames.
Layout dummies without a sheet instance go in the label's second line.

**Previews** (`render/<sheet>_frames.svg` / `.png` next to this file): each is an xschem export of a temporary copy
of the sheet with the frames below drawn in that style. These are not the sheets. Rectangle = the instances' symbol
extents plus 14 units.

| sheet | frame (primitive cell) | instances | sheet dummies among them | rectangle x1 y1 x2 y2 | adjacent? | cell |
| --- | --- | --- | --- | --- | --- | --- |
| slot_16 | `l2s_pd` | PDV, PDR |  | 1997.5 -582.5 2082.5 -357.5 | yes | existing, l2-slot; blocks pin b7ad4fa8 |
| slot_16 | `l2s_do` | DO0, DO1, DO2, DO3, DO4, DO5, DO6, DO7, DO8, DO9, DO10, DO11 |  | 3677.5 -772.5 3762.5 652.5 | yes | existing, l2-slot; blocks pin b7ad4fa8 |
| slot_16 | `l2s_rbus` | RR0, RR1, RB0, RB1, RB2, RB3, RR6, RR7 | RR0, RR1, RR6, RR7 | 3117.5 -202.5 3187.5 742.5 | yes | existing, l2-slot (resistors; dummies on the sheet since g2-slot 6d458b1e); blocks pin b7ad4fa8 |
| oa_core_pd | `pmos_oa_core_mirror (1/2)` | P0, P8, P2 |  | 437.5 -972.5 802.5 -867.5 | split, frame 1 of 2 | accepted, l1-pmos-arrays (second contact row); blocks pin fddad169 |
| oa_core_pd | `pmos_oa_core_mirror (2/2)` | DMPL, DMPR, DP0 | DMPL, DMPR, DP0 | 1017.5 -382.5 1662.5 -277.5 | split, frame 2 of 2 | accepted, l1-pmos-arrays (second contact row); blocks pin fddad169 |
| oa_core_pd | `l2s_p_w8l1nf2` | P8C |  | 557.5 -852.5 642.5 -747.5 | yes | single transistor, l2-slot (stretto stage; decision 2, coordinator 717ddc1a); blocks pin b7ad4fa8 |
| oa_core_pd | `l2s_p_w1l1` | P0C |  | 437.5 -852.5 522.5 -747.5 | yes | single transistor, l2-slot (stretto stage); blocks pin b7ad4fa8 |
| oa_core_pd | `l2s_p_w2l1` | P2C |  | 717.5 -852.5 802.5 -747.5 | yes | single transistor, l2-slot (stretto stage); blocks pin b7ad4fa8 |
| oa_core_pd | `l2s_su_oa` | MS1A, MS1B |  | 1097.5 -1012.5 1182.5 -827.5 | yes | existing, l2-slot (relaid: side by side, gates abutted); blocks pin b7ad4fa8 |
| oa_core_pd | `l2s_p_w1l1` | SVPG |  | 257.5 -972.5 342.5 -867.5 | yes | single transistor, l2-slot (stretto stage); blocks pin b7ad4fa8 |
| oa_core_pd | `oa_npair_slot (1/2)` | M10, M11 |  | 437.5 -372.5 642.5 -267.5 | split, frame 1 of 2 | accepted, l1-nmos-arrays; blocks pin 89ed17e7 |
| oa_core_pd | `oa_npair_slot (2/2)` | DN | DN | 1037.5 -222.5 1122.5 -117.5 | split, frame 2 of 2 | accepted, l1-nmos-arrays; blocks pin 89ed17e7 |
| oa_core_pd | `oa_triode_slot (1/2)` | MCS, MCL |  | 437.5 -252.5 802.5 -147.5 | split, frame 1 of 2 | accepted, l1-nmos-arrays; blocks pin 89ed17e7 |
| oa_core_pd | `oa_triode_slot (2/2)` | DT | DT | 1237.5 -222.5 1322.5 -117.5 | split, frame 2 of 2 | accepted, l1-nmos-arrays; blocks pin 89ed17e7 |
| oa_core_pd | `l2s_n_w10l1` | MC10 |  | 437.5 -612.5 522.5 -507.5 | yes | single transistor, l2-slot (stretto stage); blocks pin b7ad4fa8 |
| oa_core_pd | `l2s_n_w10l1` | MS2 |  | 197.5 -252.5 282.5 -147.5 | yes | single transistor, l2-slot (stretto stage); blocks pin b7ad4fa8 |
| oa_core_pd | `l2s_n_w1l1` | SKS |  | 117.5 -452.5 202.5 -347.5 | yes | single transistor, l2-slot (stretto stage); blocks pin b7ad4fa8 |
| oa_core_pd | `l2s_n_w0p5l2` | MS3 |  | 237.5 -612.5 322.5 -507.5 | yes | single transistor, l2-slot (stretto stage); blocks pin b7ad4fa8 |
| bg_core_pd | `pmos_bg_mirror (1/3)` | PB |  | 437.5 -972.5 522.5 -867.5 | split, frame 1 of 3 | accepted, l1-pmos-arrays (PA / PB, decision 1 a); blocks pin f1a75251 |
| bg_core_pd | `pmos_bg_mirror (2/3)` | PA |  | 947.5 -972.5 1032.5 -867.5 | split, frame 2 of 3 | accepted, l1-pmos-arrays (PA / PB, decision 1 a); blocks pin f1a75251 |
| bg_core_pd | `pmos_bg_mirror (3/3)` | DPL, DPR | DPL, DPR | 2007.5 -862.5 2212.5 -757.5 | split, frame 3 of 3 | accepted, l1-pmos-arrays (PA / PB, decision 1 a); blocks pin f1a75251 |
| bg_core_pd | `pmos_bg_cascodes` | PBC, PAC |  | 437.5 -852.5 1032.5 -747.5 | yes | accepted, l1-pmos-arrays (PBC / PAC, decision 1 a); blocks pin f1a75251 |
| bg_core_pd | `bg_npair_slot (1/2)` | NA, NB |  | 437.5 -492.5 1032.5 -387.5 | split, frame 1 of 2 | accepted, l1-nmos-arrays; blocks pin 89ed17e7 |
| bg_core_pd | `bg_npair_slot (2/2)` | DNP | DNP | 2007.5 -662.5 2092.5 -557.5 | split, frame 2 of 2 | accepted, l1-nmos-arrays; blocks pin 89ed17e7 |
| bg_core_pd | `l2s_n_w10l1` | MS2 |  | 237.5 -492.5 322.5 -387.5 | yes | single transistor, l2-slot (stretto stage); blocks pin b7ad4fa8 |
| bg_core_pd | `l2s_n_w1l1` | SKS |  | 157.5 -252.5 242.5 -147.5 | yes | single transistor, l2-slot (stretto stage); blocks pin b7ad4fa8 |
| bg_core_pd | `l2s_n_w0p5l2` | MS3 |  | 277.5 -612.5 362.5 -507.5 | yes | single transistor, l2-slot (stretto stage); blocks pin b7ad4fa8 |
| bg_core_pd | `l2s_su_bg` | MS1A, MS1B |  | 1617.5 -1012.5 1702.5 -827.5 | yes | existing, l2-slot (s16_bg); blocks pin b7ad4fa8 |
| bg_core_pd | `l2s_p_w1l1` | SPG |  | 767.5 -972.5 852.5 -867.5 | yes | single transistor, l2-slot (stretto stage); blocks pin b7ad4fa8 |
| bg_core_pd | `pnp8` | Q1, Q2 |  | 727.5 -252.5 992.5 -147.5 | yes | existing, passives (PNP, not a MOSFET); blocks pin a242703 |
| bg_core_pd | `bg_res (1/3)` | R1A[0:31], R1B[0:28], R0[0:2] |  | 552.5 -372.5 1212.5 -267.5 | split, frame 1 of 3 | existing, passives (resistors); blocks pin a242703 |
| bg_core_pd | `bg_res (2/3)` | RC[0:8] |  | 1362.5 -912.5 1432.5 -807.5 | split, frame 2 of 3 | existing, passives (resistors); blocks pin a242703 |
| bg_core_pd | `bg_res (3/3)` | DR0, DR1, DR2, DR3 | DR0, DR1, DR2, DR3 | 2007.5 -462.5 2437.5 -357.5 | split, frame 3 of 3 | existing, passives (resistors); blocks pin a242703 |
| bias_dist_pd | `pmos_dist_oa_mirror (1/4)` | PO0 |  | 357.5 -932.5 442.5 -827.5 | split, frame 1 of 4 | accepted, l1-pmos-arrays (second contact row); blocks pin fddad169 |
| bias_dist_pd | `pmos_dist_oa_mirror (2/4)` | PO1 |  | 837.5 -932.5 922.5 -827.5 | split, frame 2 of 4 | accepted, l1-pmos-arrays (second contact row); blocks pin fddad169 |
| bias_dist_pd | `pmos_dist_oa_mirror (3/4)` | PO2 |  | 1317.5 -932.5 1402.5 -827.5 | split, frame 3 of 4 | accepted, l1-pmos-arrays (second contact row); blocks pin fddad169 |
| bias_dist_pd | `pmos_dist_oa_mirror (4/4)` | DPOL, DPOR | DPOL, DPOR | 2337.5 -832.5 2542.5 -727.5 | split, frame 4 of 4 | accepted, l1-pmos-arrays (second contact row); blocks pin fddad169 |
| bias_dist_pd | `pmos_oa_cascodes (1/3)` | POC0 |  | 357.5 -812.5 442.5 -707.5 | split, frame 1 of 3 | accepted, l1-pmos-arrays (POC0..2; P8C out, decision 2); blocks pin f1a75251 |
| bias_dist_pd | `pmos_oa_cascodes (2/3)` | POC1 |  | 837.5 -812.5 922.5 -707.5 | split, frame 2 of 3 | accepted, l1-pmos-arrays (POC0..2; P8C out, decision 2); blocks pin f1a75251 |
| bias_dist_pd | `pmos_oa_cascodes (3/3)` | POC2 |  | 1317.5 -812.5 1402.5 -707.5 | split, frame 3 of 3 | accepted, l1-pmos-arrays (POC0..2; P8C out, decision 2); blocks pin f1a75251 |
| bias_dist_pd | `pmos_dist_bg_mirror (1/4)` | PB0 |  | 557.5 -932.5 642.5 -827.5 | split, frame 1 of 4 | accepted, l1-pmos-arrays (second contact row) (decision 1 a); blocks pin fddad169 |
| bias_dist_pd | `pmos_dist_bg_mirror (2/4)` | PB1 |  | 1037.5 -932.5 1122.5 -827.5 | split, frame 2 of 4 | accepted, l1-pmos-arrays (second contact row) (decision 1 a); blocks pin fddad169 |
| bias_dist_pd | `pmos_dist_bg_mirror (3/4)` | PB2, PBV |  | 1517.5 -932.5 1882.5 -827.5 | split, frame 3 of 4 | accepted, l1-pmos-arrays (second contact row) (decision 1 a); blocks pin fddad169 |
| bias_dist_pd | `pmos_dist_bg_mirror (4/4)` | DPBL, DPBR | DPBL, DPBR | 2337.5 -632.5 2542.5 -527.5 | split, frame 4 of 4 | accepted, l1-pmos-arrays (second contact row) (decision 1 a); blocks pin fddad169 |
| bias_dist_pd | `pmos_dist_bg_cascodes (1/3)` | PBC0 |  | 557.5 -812.5 642.5 -707.5 | split, frame 1 of 3 | accepted, l1-pmos-arrays (PBC0..2, gate vpcl); blocks pin f1a75251 |
| bias_dist_pd | `pmos_dist_bg_cascodes (2/3)` | PBC1 |  | 1037.5 -812.5 1122.5 -707.5 | split, frame 2 of 3 | accepted, l1-pmos-arrays (PBC0..2, gate vpcl); blocks pin f1a75251 |
| bias_dist_pd | `pmos_dist_bg_cascodes (3/3)` | PBC2 |  | 1517.5 -812.5 1602.5 -707.5 | split, frame 3 of 3 | accepted, l1-pmos-arrays (PBC0..2, gate vpcl); blocks pin f1a75251 |
| bias_dist_pd | `l2s_p_w12l1nf2` | PBCV |  | 1797.5 -812.5 1882.5 -707.5 | yes | single transistor, l2-slot (stretto stage; coordinator 01:48); blocks pin 797633ce |
| bias_dist_pd | `l2s_p_w4l1` | PS0 |  | 357.5 -692.5 442.5 -587.5 | yes | single transistor, l2-slot (stretto stage); blocks pin b7ad4fa8 |
| bias_dist_pd | `l2s_p_w4l1` | PS1 |  | 837.5 -692.5 922.5 -587.5 | yes | single transistor, l2-slot (stretto stage); blocks pin b7ad4fa8 |
| bias_dist_pd | `l2s_p_w4l1` | PS2 |  | 1317.5 -692.5 1402.5 -587.5 | yes | single transistor, l2-slot (stretto stage); blocks pin b7ad4fa8 |
| bias_dist_pd | `l2s_p_w1l1` | TSP |  | 157.5 -232.5 242.5 -127.5 | yes | single transistor, l2-slot (stretto stage); blocks pin b7ad4fa8 |
| bias_dist_pd | `l2s_p_w1l1` | SPU |  | 317.5 -232.5 402.5 -127.5 | yes | single transistor, l2-slot (stretto stage); blocks pin b7ad4fa8 |
| bias_dist_pd | `l2s_tsn` | TSN |  | 157.5 -352.5 242.5 -247.5 | yes | existing, l2-slot (relaid as a simple transistor); blocks pin b7ad4fa8 |
| bias_tree_rb | `nmirror_tree_rb (1/2)` | NI, NBP |  | 397.5 -272.5 602.5 -167.5 | split, frame 1 of 2 | accepted, l1-nmos-arrays; nmirror_rb_slot retired; blocks pin 6a567e6a |
| bias_tree_rb | `nmirror_tree_rb (2/2)` | MDTN6, MDTN7 | MDTN6, MDTN7 | 1057.5 -452.5 1282.5 -347.5 | split, frame 2 of 2 | accepted, l1-nmos-arrays; nmirror_rb_slot retired; blocks pin 6a567e6a |
| bias_tree_rb | `pmos_tree_mirror` | BP, PBNC, MDPBN | MDPBN | 397.5 -952.5 802.5 -847.5 | yes | accepted, l1-pmos-arrays (decision 3); blocks pin f1a75251 |
| bias_tree_rb | `l2s_n_w1l1` | TGN |  | 157.5 -572.5 242.5 -467.5 | yes | single transistor, l2-slot (stretto stage); nsw_tree_rb not built (coordinator 02:09); blocks pin b7ad4fa8 |
| bias_tree_rb | `l2s_n_w1l1` | TDN |  | 157.5 -272.5 242.5 -167.5 | yes | single transistor, l2-slot (stretto stage); nsw_tree_rb not built (coordinator 02:09); blocks pin b7ad4fa8 |
| bias_tree_rb | `l2s_n_w1l15` | BNC |  | 757.5 -272.5 842.5 -167.5 | yes | single transistor, l2-slot (stretto stage); blocks pin b7ad4fa8 |
| bias_tree_rb | `l2s_tgp` | TGP |  | 277.5 -692.5 362.5 -587.5 | yes | existing, l2-slot; blocks pin b7ad4fa8 |
| vcm_rb | `pmos_vcm_tail` | MDT[1:0], BT | MDT[1:0] | 1167.5 -1192.5 1842.5 -1007.5 | yes | accepted, l1-pmos-arrays (decision 3); blocks pin f1a75251 |
| vcm_rb | `pmos_rb_tubs` | BA, BB |  | 1067.5 -742.5 1392.5 -637.5 | yes | accepted, l1-pmos-arrays; blocks pin f1a75251 |
| vcm_rb | `nmirror_bd_slot (1/2)` | BD, BM |  | 1107.5 -252.5 1352.5 -147.5 | split, frame 1 of 2 | accepted, l1-nmos-arrays (MDM one device W 3 nf 2, as the sheet since fd5d2c48); blocks pin 89ed17e7 |
| vcm_rb | `nmirror_bd_slot (2/2)` | MDM | MDM | 1757.5 -532.5 1842.5 -427.5 | split, frame 2 of 2 | accepted, l1-nmos-arrays (MDM one device W 3 nf 2, as the sheet since fd5d2c48); blocks pin 89ed17e7 |
| vcm_rb | `l2s_n_w1l1` | SPD |  | 877.5 -252.5 962.5 -147.5 | yes | single transistor, l2-slot (stretto stage); nsw_vcm_rb not built (coordinator 02:09); blocks pin b7ad4fa8 |
| vcm_rb | `capb_cb` | CB |  | 1435 -222.5 1505 -117.5 | yes | existing, passives (MOS capacitor); blocks pin a242703 |
| vcm_rb | `l2s_rvcm (1/2)` | RVCM_0, RVCM_1, RVCM_2, RVCM_3, RVCM_4, RVCM_5, RVCM_6, RVCM_7, RVCM_8, RVCM_9, RVCM_10, RVCM_11, RVCM_12, RVCM_13, RVCM_14, RVCM_15, RVCM_16, RVCM_17, RVCM_18, RVCM_19, RVCM_20, RVCM_21, RVCM_22, RVCM_23, RVCM_24, RVCM_25 |  | 272.5 -912.5 662.5 -167.5 | split, frame 1 of 2 | existing, l2-slot (resistor); blocks pin b7ad4fa8 |
| vcm_rb | `l2s_rvcm (2/2)` | DRV0, DRV1, DRV2, DRV3 | DRV0, DRV1, DRV2, DRV3 | 2237.5 -1032.5 2667.5 -927.5 | split, frame 2 of 2 | existing, l2-slot (resistor); blocks pin b7ad4fa8 |
| vref_s2d_rb | `nfold_rb_slot` | F |  | 337.5 -572.5 422.5 -467.5 | yes | accepted, l1-nmos-arrays (F only; no DFLD, no BNC); blocks pin 89ed17e7 |
| vref_s2d_rb | `l2s_n_w2l6nf2` | SF |  | 457.5 -272.5 542.5 -167.5 | yes | single transistor, l2-slot, next to NI (decision 3; coordinator 02:09); blocks pin 75230c7b |
| vref_s2d_rb | `l2s_n_w1l1` | SPD |  | 337.5 -272.5 422.5 -167.5 | yes | single transistor, l2-slot (stretto stage); nfold_vref_rb not built (coordinator 02:09); blocks pin b7ad4fa8 |
| bypass_rb | `capb_vcm` | CBM |  | 265 -272.5 335 -167.5 | yes | existing, passives (MOS capacitor); blocks pin a242703 |
| bypass_rb | `capb_vref` | CBR |  | 465 -272.5 535 -167.5 | yes | existing, passives (MOS capacitor); blocks pin a242703 |

**Scattered cells: several small frames with the same label (the owner, 2026-12-03, question 6).** Where one
rectangle around all of a cell's instances would also enclose other instances, the frame is split: `frame_list.py`
merges the instances into the fewest groups whose rectangles hold no other instance, and labels them `[P] cell (k/n)`.
The 50 frames become 62 rectangles, and none of them encloses another cell's instance. Eight cells are split:
`pmos_dist_oa_mirror`, `pmos_oa_cascodes`, `pmos_dist_bg_mirror` and `pmos_dist_bg_cascodes` into three each
(`bias_dist_pd` is drawn leg by leg); `pmos_bg_mirror` (SPG between PA and PB), `bg_res` (RC apart from the R1 / R0
strings), `nmirror_tree_rb` (MDTN6 / MDTN7 apart from NI / NBP) and `nmirror_bd_slot` (MDM apart from BD / BM) into
two each. The sheets are not redrawn.

**Drawing them on the sheets (coordinator 01:52, 02:01):** g2-slot draws them; the sheets are its files. The table
above is `frame_list.py` run against the accepted sheets at `claude/g2-slot` fd5d2c48 (it supersedes the list at
11839d6e, sent as 56ed83e6). Rerun on g2-slot 6d458b1e (2026-12-03): the seven block sheets are unchanged; on
slot_16 (redrawn for s2d_slot) l2s_do moves with its instances and l2s_rbus also holds its dummy stripes RR0 / RR1 /
RR6 / RR7, which g2-slot added to the sheet. Since fd5d2c48 each NMOS cell has the dummies its accepted layout draws: one DN in
`oa_npair_slot`, one DT in `oa_triode_slot`, one DNP in `bg_npair_slot`, MDM as one device (W 3, nf 2) in
`nmirror_bd_slot`. The other dummies are unchanged: DMPL / DMPR / DP0 in `pmos_oa_core_mirror`, DPOL / DPOR in
`pmos_dist_oa_mirror`, DPBL / DPBR in `pmos_dist_bg_mirror`, DPL / DPR in `pmos_bg_mirror`, DR0..DR3 in `bg_res`,
DRV0..DRV3 in `l2s_rvcm`, MDTN6 / MDTN7 in `nmirror_tree_rb`, MDPBN in `pmos_tree_mirror`, MDT[1:0] in
`pmos_vcm_tail`. The column "sheet dummies among them" lists the dummies inside each rectangle. The cell column
names the commit the phase 3 blocks pin each cell to (`p3prims.py`, `BLOCKS.md`).

There are 74 rectangles, and none encloses another cell's instance. g2-slot keeps the dummies in a `[D]` area of each
sheet, so a cell with dummies gets one more frame there, as with any scattered cell. Thirteen cells are split:
`pmos_dist_oa_mirror` and `pmos_dist_bg_mirror` into four frames each, `pmos_oa_cascodes`, `pmos_dist_bg_cascodes`,
`pmos_bg_mirror` and `bg_res` into three, and `pmos_oa_core_mirror`, `oa_npair_slot`, `oa_triode_slot`,
`bg_npair_slot`, `nmirror_tree_rb`, `nmirror_bd_slot` and `l2s_rvcm` into two.

The rectangle list for g2-slot is `docs/migration/l2-slot/frames/<sheet>.frames`: the xschem `P` (polygon, layer 10,
`dash=6`) and `T` (label `[P] cell (k/n)`) lines, ready to append to the sheet. All of them are also in
`frames/frames.json`, with the sheets' commit. g2-slot appends them and netlists each sheet before and after; the
two netlists must be identical.

**Update 2026-12-03 01:25 (coordinator, owner: "need to be rearranged by the stretto stage", rule 0):** l2-slot
places the devices of `pmos_slot_switches`, `oa_nsmall_slot` and `bg_nsmall_slot`, and P0C / P2C, as single transistors
at the stretto stage. Each is framed alone, labelled with its generic cell (`l2s_n_w10l1`, `l2s_n_w1l1`,
`l2s_n_w0p5l2`, `l2s_p_w4l1`, `l2s_p_w2l1`, `l2s_p_w1l1`; `macros/l2_slot_primitives`, docs `PRIMITIVE_RELAYOUT.md`).
The planned l1-pmos-arrays cells `pmos_dist_switches`, `pmos_oa_core_misc` and `pmos_bg_startup` are dropped:
MS1A / MS1B stay in `l2s_su_oa` (`oa_core_pd`) and `l2s_su_bg` (`bg_core_pd`), and SVPG / SPG are single transistors.
This removes four of the old non-adjacent cases (`pmos_dist_switches`, `pmos_oa_core_misc`, `oa_nsmall_slot`,
`pmos_bg_startup`).

**`pmos_oa_cascodes`, resolved.** The owner chose decision 2 (split). The coordinator (migration 717ddc1a) accepted
l2-slot's proposal: P8C (W 8 L 1 nf 2) becomes a single transistor `l2s_p_w8l1nf2` placed by l2-slot at the stretto
stage, and `pmos_oa_cascodes` keeps POC0..2 (l1-pmos-arrays).

**Owner (via the coordinator, 01:26): end dummies on gate lines take the gate net (compactness first).** The dummy
entries above that say "on vdd" / "on vss" for a gate line (mirror rows, `oa_npair_slot`, `oa_triode_slot`, F) follow
this rule when the cells are drawn: the gate poly runs on through the dummy, with drain and source on the rail.

One frame per cell (adjacent as drawn) at fd5d2c48: 40 of the 74 rectangles, among them all of `vref_s2d_rb`,
`bypass_rb` and `slot_16`, `pmos_vcm_tail`, `pmos_rb_tubs`, `pmos_tree_mirror` and every single transistor.
`s16_ctrl`, `s16_mode`, `s16_ls5` get no frames: each glue symbol is one layout cell.
