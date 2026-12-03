# s16_core: partition against the drawn schematics (phase 1, no layout)

Session `l2-slot`, 2026-12-03. Task: `docs/launch/l2_s16_core_REPARTITION_TASK.md` on `migration` @ `847e50f6`
(owner: "the `s16_core` layout is a mess; partition it and correlate it to the drawn schematic macros, then lay it
out"; schematic is master). This file is phase 1 only; nothing in the layout changed.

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

## 3. Proposed hierarchy (phase 2)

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

**Dummies the layout needs that no sheet has** (proposed connections; the owner decides whether they go on the
sheets; until then each cell's LVS reference is "sheet + this list"):

| sheet | dummies | connection | why |
| --- | --- | --- | --- |
| `oa_core_pd` | mirror array row ends, 2 per row (4 / 4 um) | D = G = S = B = `vdd` | edge fingers of the P0 / P2 / P8 array |
| `oa_core_pd` | partner finger of P0 (one unit in a pair slot) | D = `vpg`, G = S = B = `vdd` (off) | P0 has an odd unit count |
| `oa_core_pd` | M10 / M11 row ends (W 5, L 2) | D = S = `vres`, G = `vnc` | as now (DNPR) |
| `oa_core_pd` | MCS / MCL row ends (W 1, L 17.5) | D = G = S = `vbr` | as now (DTRI) |
| `bias_dist_pd` | PO and PB array row ends (4 / 4 um) | D = G = S = B = `vdd` | edge fingers |
| `vref_s2d_rb` | F row ends (W 10, L 2) | D = S = `vdd`, G = `vbnc` | as now (DFLD) |

**Sheet dummies drawn differently today** (phase 2 draws the sheet's): MDTN6 (W 2 L 6, gate `ni`) and MDT[0:1]
(2 x W 10 L 4, gate `vbp`) are missing; MDTN7 = DNRB (same); MDPBN (W 8 L 4) is drawn as 2 x W 4; MDM[0:1]
(2 x W 2 L 6) is drawn as one W 3.

**Named but unused on the sheets:** `vcm_rb`'s RVCM string carries the labels `rvcm_9` and `gh` at two taps; no
device connects there [V]. `bias_dist_pd`'s cascode nodes are unnamed (`net1` .. `net7`); names like `co0` / `cb0`
would make the layout's net names follow the sheet (optional).

## 5. Phase 2 outline (after acceptance)

1. One generator per cell (the L1 generators at their pinned commits, the same KLayout flow), reference netlist =
   xschem netlist of the sheet (+ section 4); per cell: KLayout DRC 0, KLayout LVS match, Magic DRC 0, netgen match,
   one negative test (a changed device must fail).
2. `s16_core` assembled from the cells (placement of 3.2, Metal3 wiring, Metal4 shield as now); `slot_16` rebuilt;
   slot-level LVS against the `slot_16` sheet's netlist; box check; `lvs_equiv_all.sh` updated.
3. The old flat cell stays in git history and on the branch until the new block is accepted. If decision 1 is (a),
   `s16_bg` changes too (outside this task's scope while it is on hold).

## 6. Primitive-to-schematic map (task item 5)

`docs/migration/l2-slot/PRIM_SHEET_MAP.md`: per primitive cell the sheet instances it draws (sheet file, instance,
xschem x / y, finger / row / slot index inside the primitive), and one annotated image per sheet under `slot_16.sch`
(`render/<sheet>_prims.svg` / `.png`, xschem export, every MOSFET boxed and labelled with its primitive), with the
primitive dummies that have no sheet instance listed under each image. Sheets netlisted again on `migration` @
`eec51b5e`: 13 sheets, 0 mismatches [V].
