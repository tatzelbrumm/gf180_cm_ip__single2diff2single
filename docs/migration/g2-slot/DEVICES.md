# Device table of the slot circuits (g2-slot)

Repository `tatzelbrumm/gf180_cm_ip__single2diff2single`, branch `claude/g2-slot`. Version 4, 2026-12-01 20:50 UTC (v1: bf90c70, v2: 0c6abd5, v3: c3268af). **v4:** back-annotation from layout
(MCS / MCL nf 2; replica NI nf 5, NBP nf 2, SF nf 2, BD / BM nf 4; bandgap R1A / R1B / R0 / RC and RVCM as chains of
l1-passives' 1 x 7.90 um stripes: 32 / 29 / 3 / 9 and 26 stripes); new: 50 kOhm bus resistors RB0..RB3 in `slot_16`; bandgap MS1 as 2 x W 0.36 L 30 um in series (the drawn 0.36 / 60 has
no model bin above L 50 um);
area table from the drawn cells, with the bandgap proposed outside the box. v3: **v3: vcm redesigned** to the coordinator's constant
1.15 V (LIMIT_CHANGES.md): `vcm_rb` is now RVCM (`ppolyf_u_1k_6p0` 1u x 209u; v3.1: recentred to vcm 1.12 V) fed by a bandgap leg, buffered by the
unchanged OTA; the IHP detector / averaging devices (TR, MR, SH1, SH2, CY, SY, SU, SL1, SL2) are gone; the bandgap
resistors are retuned (R0 24u, R1A 259u, R1B 235u); `bias_dist_pd` gains the vcm leg PBV / PBCV and the BG-leg
select switches TSN / TSP / SPU. v2 notes: Changes in v2: replica rows copy the input pad's DEVICES.md v1;
bandgap added; distribution BG legs sized to the bandgap branch; all resistors `ppolyf_u_1k_6p0` (the pads' type).
v2.1 (18:10 UTC): every 6 V switch at L = 1 um instead of the minimum (they can see the full supply; SUMMARY.md, criterion 2).
Generated from the source netlists by `python3 scripts/g2slot/devices_table.py <netlists>`; the tables below are
its output, the text around them is written by hand. **The netlists are the authority**; this file is regenerated
on every size change.

Status per block:

| Block | Netlist | Sizes | Note |
| --- | --- | --- | --- |
| Oguey-Aebischer core | `macros/oa_core_pd/netlist/source/oa_core_pd.spice` | **plausible, simulated** over all joint corners | layout may start |
| distribution | `macros/bias_dist_pd/netlist/source/bias_dist_pd.spice` | **plausible, simulated** (OA and BG legs) | layout may start |
| replica bias | `macros/pad_ref_rb/netlist/source/pad_ref_rb.spice` | **plausible, simulated**: replicas copy `docs/migration/g2-input-pad/DEVICES.md` v1 (branch `claude/g2-input-pad`, `e5ac3e4`) | layout may start; re-synced whenever the pads change |
| bandgap | `macros/bg_core_pd/netlist/source/bg_core_pd.spice` | **plausible, simulated** over all joint corners | layout may start |
| control | stand-ins: harness `analog_switch_small`, `sw_lvl_shift`, `gf180mcu_as_sc_mcu7t3v3` cells | from `macros/glue/` | not under the art if it does not fit, see the budget |

All MOS are `nfet_06v0` / `pfet_06v0` (common rules). `W` is the total width of the instance, `nf` its fingers
(W per finger = W / nf); `m` is never used (the mismatch model ignores it). Bulk: NMOS on `vss`, PMOS on `vdd`
unless the table of the netlist says otherwise (exceptions: `vcm_rb` MR, SU, SL1, SL2, BA, BB sit in their own
n-wells with bulk = source; each needs its own well).

Supplies: `vdd` = slot `vdd_5v0`, `vss` = `vss_5v0` for every block here.

## Currents (typical, 27 C, 3.3 V; `results/` for all corners)

| Block | Branch | Current |
| --- | --- | --- |
| `oa_core_pd` | P0 (unit I0), P0C, M10, MC10, MCL | I0 = 0.25 uA |
| | P8, P8C, M11 | 8 I0 = 2.0 uA |
| | P2, P2C, MCS | 2 I0 = 0.5 uA |
| | MS1A/B (start-up pull-up, on while enabled) | about 0.1 uA at 3.3 V, about 0.5 uA at 5.5 V |
| `bias_dist_pd` | each output leg PO<j> + POC<j> + PS<j> (OA selected) | 20 I0 = 5 uA |
| | each BG leg PB<j> + PBC<j> | 0 while OA is selected; 5 uA when BG is selected |
| `bg_core_pd` (on whenever the slot is enabled: it makes vcm) | PB / PBC, PA / PAC, NA / NB, Q1 / Q2 branches | 5.1 uA each (typical 27 C; follows 1 / R_unit) |
| | MS1 (start-up pull-up) | < 0.1 uA |
| `pad_ref_rb` | NI (reference in) | 5 uA |
| | (sizes: `bias_tree_rb` BP / PBNC 8u/4u at 2 uA = the pad's BP density, BNC 1u/15u) | |
| | NBP / BP, PBNC / BNC | 2 uA each |
| | PBV / PBCV -> RVCM (vcm leg, bandgap) | 5.1 uA, whenever the slot is enabled |
| | BT / BA / BB / BD / BM (OTA) | 5 uA |
| | SF / F (vref follower) | 1.7 uA |
| total slot analog, `vdd_5v0` (simulated, slot_16, typical 27 C) | | OA selected: 37.6 uA (3.3 V ring), BG selected: 45.4 uA; of which 10 uA go to the pads (`results/slot_modes_3v3.txt`) |

## Matching groups (what the layout must match)

| Group | Devices | How |
| --- | --- | --- |
| OA PMOS mirror | `oa_core_pd` P0, P8, P2 and every `bias_dist_pd` PO<j> | one unit = W 4 um, L 4 um, 1 finger; P0 = 1, P2 = 2, P8 = 8, PO<j> = 20 units; common centroid or interdigitated, one orientation, dummies at the row ends |
| OA PMOS cascodes | P0C, P2C, P8C, POC<j> | unit = W 1 um, L 1 um; P0C = 1, P2C = 2 (as 1 finger of 2 um), P8C = 8 (2 fingers of 4 um), POC<j> = 20 (5 fingers of 4 um); same current density in all, so each mirror device has the same Vds |
| OA NMOS pair | M10 : M11 = 2 : 1 (18 : 9 fingers of 5 um, L 2 um) | interdigitated with a shared centroid (IHP layout: A B A A B A A B A rows), MC10 next to M10 |
| OA triode pair | MCS, MCL (W 2 um, L 17.5 um) | side by side, same orientation |
| output legs | PO1 / PO2 (the two pads) | inner pair of the leg row (IHP choice kept); PO0 (replica) next to them |
| BG mirror | `bg_core_pd` PA, PB and every `bias_dist_pd` PB<j> (W 24u L 4u nf 4); cascodes PAC, PBC, PBC<j> (W 12u L 1u nf 2) | one row, common centroid; 1 : 1 : 1 |
| BG NMOS pair | NA, NB (W 10u L 10u nf 2) | interdigitated, common centroid |
| BG PNPs | Q1 (1) in the centre of Q2 (8), `pnp_05p00x05p00` | 3 x 3 array |
| BG resistors | R1A, R1B, R0, RC: `ppolyf_u_1k_6p0` 1 um wide, unit segments of one length, interdigitated R1A / R1B | same width and orientation as the pads' unit resistors |
| replica tree | NI, NBP, SF (gate ni) | one NMOS row, L 6 um (the pad's sink finger 6u/6u), dummies at the ends |
| replica tails | BT (W 20u L 4u nf 2 = the pad's unit tail) with BP, PBNC (8u/4u) | one PMOS row, L 4 um |
| replica OTA pair | BA, BB (W 20 um, L 1 um, 2 fingers = the shared unit cell's input device) | own n-wells (bulk = source), one row |
| vcm resistor | RVCM (1u x 209u) against the BG resistors R1A / R1B / R0 | same width, orientation and segment length as the BG resistors (the ratio sets vcm); may sit outside the box with the bypass |
| BG mirror (v3) | add PBV (vcm leg, = PB) and PBCV (= PBC) to the BG mirror row | 1 : 1 with PB |
| fold replica | F (W 40u L 2u nf 4) | the pad's fold cascode CX (10u / 2u) |

## Area budget under the `papst_text` art (455.25 x 37.35 um = 17004 um2)

**v4: from the drawn cells** (bounding boxes in `docs/migration/l1-*/PRIMITIVES.md` on `migration`, 2026-12-01 ~20:00 UTC).

| Group | Cells (um2) | Sum (um2) |
| --- | --- | --- |
| Oguey-Aebischer core + OA legs | pmos_oa_mirror 3677, pmos_oa_cascodes 398, oa_npair_slot 1161, oa_triode_slot 856, oa_nsmall_slot 280, pmos_slot_switches 166 | 6538 |
| replica bias (tree, OTA, vref follower, switches) | pmos_rb_tails 685, pmos_rb_tubs ~330 (half obsolete since v3), nmirror_rb_slot 689, nmirror_bd_slot 570, nfold_rb_slot 644, nsw_rb_slot 114 | ~3030 |
| bandgap core + BG legs + vcm leg | pmos_bg_mirror 1689, pmos_bg_cascodes 304, bg_npair_slot 1018, bg_nsmall_slot 225, pnp8 890, bg_res 2025 | 6151 |
| **all three** | (start-up pull-ups MS1 not yet drawn) | **~15700** of 17004: 92 % fill before routing: **does not fit** |

**Proposal (sent to the coordinator 20:40 UTC; the rules shrink or move the bandgap first):** the whole bandgap group
(6151 um2 of cells) goes **outside the box**, next to RVCM (`rvcm` 690 um2) and the bypass capacitors (`capb_vref`
1773, `capb_vcm` 906, `capb_cb` 328), left of `aloisius_art` (x 0 .. 70 um), where vcm, vref and the irefs leave toward
the pad edge anyway. Under the art then: OA group + replica group, about 9600 um2 of cells (56 % fill).

Outside the box in any case: RVCM, the bypass capacitors, CB, the four bus resistors RB0..RB3 (50 um each), the
control with its switches (coordinator: accepted).

## Device tables


#### `oa_core_pd` (macros/oa_core_pd/netlist/source/oa_core_pd.spice)

| Device | Type | W (um) | L (um) | nf | est. area (um2) |
|---|---|---|---|---|---|
| XP0 | pfet_06v0 | 4 | 4 | 1 | 28.1 |
| XP0C | pfet_06v0 | 1 | 1 | 1 | 5.3 |
| XP8 | pfet_06v0 | 32 | 4 | 8 | 224.6 |
| XP8C | pfet_06v0 | 8 | 1 | 2 | 25.0 |
| XP2 | pfet_06v0 | 8 | 4 | 2 | 56.2 |
| XP2C | pfet_06v0 | 2 | 1 | 1 | 7.7 |
| XM11 | nfet_06v0 | 45 | 2 | 9 | 189.7 |
| XM10 | nfet_06v0 | 90 | 2 | 18 | 379.4 |
| XMC10 | nfet_06v0 | 10 | 1 | 1 | 26.9 |
| XMCS | nfet_06v0 | 2 | 17.5 | 2 | 83.2 |
| XMCL | nfet_06v0 | 2 | 17.5 | 2 | 83.2 |
| XMS1A | pfet_06v0 | 0.5 | 50 | 1 | 87.4 |
| XMS1B | pfet_06v0 | 0.5 | 50 | 1 | 87.4 |
| XMS2 | nfet_06v0 | 10 | 1 | 1 | 26.9 |
| XMS3 | nfet_06v0 | 0.5 | 2 | 1 | 5.8 |
| XSVPG | pfet_06v0 | 1 | 1 | 1 | 5.3 |
| XSKS | nfet_06v0 | 1 | 1 | 1 | 5.3 |

Device area 1327 um2; block estimate x2.2 = **2920 um2**.

#### `bg_core_pd` (macros/bg_core_pd/netlist/source/bg_core_pd.spice)

| Device | Type | W (um) | L (um) | nf | est. area (um2) |
|---|---|---|---|---|---|
| XPB | pfet_06v0 | 24 | 4 | 4 | 155.5 |
| XPBC | pfet_06v0 | 12 | 1 | 2 | 34.6 |
| XPA | pfet_06v0 | 24 | 4 | 4 | 155.5 |
| XPAC | pfet_06v0 | 12 | 1 | 2 | 34.6 |
| XRC_0 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XRC_1 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XRC_2 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XRC_3 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XRC_4 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XRC_5 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XRC_6 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XRC_7 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XRC_8 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XNA | nfet_06v0 | 10 | 10 | 2 | 141.4 |
| XNB | nfet_06v0 | 10 | 10 | 2 | 141.4 |
| XQ1 | pnp_05p00x05p00 |  |  | 1 | 64.0 |
| XR1A_0 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1A_1 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1A_2 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1A_3 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1A_4 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1A_5 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1A_6 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1A_7 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1A_8 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1A_9 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1A_10 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1A_11 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1A_12 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1A_13 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1A_14 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1A_15 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1A_16 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1A_17 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1A_18 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1A_19 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1A_20 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1A_21 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1A_22 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1A_23 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1A_24 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1A_25 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1A_26 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1A_27 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1A_28 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1A_29 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1A_30 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1A_31 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR0_0 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR0_1 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR0_2 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XQ2 | pnp_05p00x05p00 |  |  | 8 | 512.0 |
| XR1B_0 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1B_1 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1B_2 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1B_3 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1B_4 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1B_5 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1B_6 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1B_7 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1B_8 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1B_9 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1B_10 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1B_11 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1B_12 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1B_13 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1B_14 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1B_15 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1B_16 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1B_17 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1B_18 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1B_19 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1B_20 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1B_21 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1B_22 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1B_23 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1B_24 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1B_25 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1B_26 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1B_27 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XR1B_28 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XMS1A | pfet_06v0 | 0.36 | 30 | 1 | 49.0 |
| XMS1B | pfet_06v0 | 0.36 | 30 | 1 | 49.0 |
| XMS2 | nfet_06v0 | 10 | 1 | 1 | 26.9 |
| XMS3 | nfet_06v0 | 0.5 | 2 | 1 | 5.8 |
| XSPG | pfet_06v0 | 1 | 1 | 1 | 5.3 |
| XSKS | nfet_06v0 | 1 | 1 | 1 | 5.3 |

Device area 2826 um2; block estimate x2.2 = **6217 um2**.

#### `bias_dist_pd` (macros/bias_dist_pd/netlist/source/bias_dist_pd.spice)

| Device | Type | W (um) | L (um) | nf | est. area (um2) |
|---|---|---|---|---|---|
| XPO0 | pfet_06v0 | 80 | 4 | 20 | 561.6 |
| XPOC0 | pfet_06v0 | 20 | 1 | 5 | 62.4 |
| XPB0 | pfet_06v0 | 24 | 4 | 4 | 155.5 |
| XPBC0 | pfet_06v0 | 12 | 1 | 2 | 34.6 |
| XPS0 | pfet_06v0 | 4 | 1 | 1 | 12.5 |
| XPO1 | pfet_06v0 | 80 | 4 | 20 | 561.6 |
| XPOC1 | pfet_06v0 | 20 | 1 | 5 | 62.4 |
| XPB1 | pfet_06v0 | 24 | 4 | 4 | 155.5 |
| XPBC1 | pfet_06v0 | 12 | 1 | 2 | 34.6 |
| XPS1 | pfet_06v0 | 4 | 1 | 1 | 12.5 |
| XPO2 | pfet_06v0 | 80 | 4 | 20 | 561.6 |
| XPOC2 | pfet_06v0 | 20 | 1 | 5 | 62.4 |
| XPB2 | pfet_06v0 | 24 | 4 | 4 | 155.5 |
| XPBC2 | pfet_06v0 | 12 | 1 | 2 | 34.6 |
| XPS2 | pfet_06v0 | 4 | 1 | 1 | 12.5 |
| XTSN | nfet_06v0 | 1 | 1 | 1 | 5.3 |
| XTSP | pfet_06v0 | 1 | 1 | 1 | 5.3 |
| XSPU | pfet_06v0 | 1 | 1 | 1 | 5.3 |
| XPBV | pfet_06v0 | 24 | 4 | 4 | 155.5 |
| XPBCV | pfet_06v0 | 12 | 1 | 2 | 34.6 |

Device area 2686 um2; block estimate x2.2 = **5909 um2**.

#### `bias_tree_rb` (macros/pad_ref_rb/netlist/source/pad_ref_rb.spice)

| Device | Type | W (um) | L (um) | nf | est. area (um2) |
|---|---|---|---|---|---|
| XTGN | nfet_06v0 | 1 | 1 | 1 | 5.3 |
| XTGP | pfet_06v0 | 1 | 1 | 1 | 5.3 |
| XTDN | nfet_06v0 | 1 | 1 | 1 | 5.3 |
| XNI | nfet_06v0 | 6 | 6 | 5 | 88.8 |
| XNBP | nfet_06v0 | 2.4 | 6 | 2 | 35.5 |
| XBP | pfet_06v0 | 8 | 4 | 1 | 49.7 |
| XPBNC | pfet_06v0 | 8 | 4 | 1 | 49.7 |
| XBNC | nfet_06v0 | 1 | 15 | 1 | 36.1 |
| XMDPBN | pfet_06v0 | 8 | 4 | 1 | 49.7 |
| XMDTN6 | nfet_06v0 | 2 | 6 | 1 | 23.7 |
| XMDTN7 | nfet_06v0 | 2.4 | 6 | 1 | 26.6 |

Device area 376 um2; block estimate x2.2 = **827 um2**.

#### `vcm_rb` (macros/pad_ref_rb/netlist/source/pad_ref_rb.spice)

| Device | Type | W (um) | L (um) | nf | est. area (um2) |
|---|---|---|---|---|---|
| XRVCM_0 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XRVCM_1 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XRVCM_2 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XRVCM_3 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XRVCM_4 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XRVCM_5 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XRVCM_6 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XRVCM_7 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XRVCM_8 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XRVCM_9 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XRVCM_10 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XRVCM_11 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XRVCM_12 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XRVCM_13 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XRVCM_14 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XRVCM_15 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XRVCM_16 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XRVCM_17 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XRVCM_18 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XRVCM_19 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XRVCM_20 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XRVCM_21 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XRVCM_22 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XRVCM_23 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XRVCM_24 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XRVCM_25 | ppolyf_u_1k_6p0 | 1 | 7.9 | 1 | 19.8 |
| XBT | pfet_06v0 | 20 | 4 | 2 | 121.0 |
| XBA | pfet_06v0 | 20 | 1 | 2 | 53.8 |
| XBB | pfet_06v0 | 20 | 1 | 2 | 53.8 |
| XBD | nfet_06v0 | 6 | 6 | 4 | 79.9 |
| XBM | nfet_06v0 | 6 | 6 | 4 | 79.9 |
| XCB | cap_nmos_06v0_b | 12 | 12 | 1 | 169.0 |
| XSPD | nfet_06v0 | 1 | 1 | 1 | 5.3 |
| XMDT1 | pfet_06v0 | 10 | 4 | 1 | 60.5 |
| XMDT0 | pfet_06v0 | 10 | 4 | 1 | 60.5 |
| XMDM1 | nfet_06v0 | 2 | 6 | 1 | 23.7 |
| XMDM0 | nfet_06v0 | 2 | 6 | 1 | 23.7 |

Device area 1246 um2; block estimate x2.2 = **2741 um2**.

#### `vref_s2d_rb` (macros/pad_ref_rb/netlist/source/pad_ref_rb.spice)

| Device | Type | W (um) | L (um) | nf | est. area (um2) |
|---|---|---|---|---|---|
| XF | nfet_06v0 | 40 | 2 | 4 | 152.3 |
| XSF | nfet_06v0 | 2 | 6 | 2 | 32.6 |
| XSPD | nfet_06v0 | 1 | 1 | 1 | 5.3 |

Device area 190 um2; block estimate x2.2 = **418 um2**.

#### `bypass_rb` (macros/pad_ref_rb/netlist/source/pad_ref_rb.spice)

| Device | Type | W (um) | L (um) | nf | est. area (um2) |
|---|---|---|---|---|---|
| XCBR | cap_nmos_06v0_b | 36 | 36 | 1 | 1369.0 |
| XCBM | cap_nmos_06v0_b | 24 | 24 | 1 | 625.0 |

Device area 1994 um2; block estimate x2.2 = **4387 um2**.

#### `pad_ref_rb` (macros/pad_ref_rb/netlist/source/pad_ref_rb.spice)

| Device | Type | W (um) | L (um) | nf | est. area (um2) |
|---|---|---|---|---|---|
| Xt | instance of `bias_tree_rb` | | | | 376 |
| Xc | instance of `vcm_rb` | | | | 1246 |
| Xr | instance of `vref_s2d_rb` | | | | 190 |
| Xb | instance of `bypass_rb` | | | | 1994 |

Device area 3806 um2; block estimate x2.2 = **8373 um2**.
