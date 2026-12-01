# Device table of the slot circuits (g2-slot)

Repository `tatzelbrumm/gf180_cm_ip__single2diff2single`, branch `claude/g2-slot`. Version 3, 2026-12-01 19:00 UTC (v1: bf90c70, v2: 0c6abd5). **v3: vcm redesigned** to the coordinator's constant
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

## Area budget under the `papst_text` art (455.25 x 37.35 um, about 17000 um2)

Estimate: device area from the formula in `scripts/g2slot/devices_table.py` x 2.2 (wells, 6 V spacings, guard
rings, Metal1 / Metal2 routing). Not a layout.

| Block | Device area (um2) | Block estimate (um2) | Where |
| --- | --- | --- | --- |
| `oa_core_pd` | 1282 | 2820 | under the art |
| `bg_core_pd` (NMOS pair 10u/10u; resistors 593 um of 1 um strip) | 2561 | 5635 | under the art |
| `bias_dist_pd` (3 outputs with OA + BG legs, vcm leg, BG-leg select) | 2686 | 5909 | under the art |
| `pad_ref_rb` cores without bypass, RVCM and CB (`bias_tree_rb` 331, OTA 511, `vref_s2d_rb` 181) | 1023 | 2251 | under the art |
| **subtotal under the art** | 7552 | **about 16600** | fits, about 400 um2 to spare (estimate) |
| RVCM (434 um2) + CB (169 um2) | 603 | 1327 | outside the box, with the bypass (they hang on `ivcm` / `vcm` only) |
| `bypass_rb` (vcm 576 um2 + vref 1296 um2 of `cap_nmos_06v0_b`) | 1994 | 4387 | outside the box (coordinator: accepted), next to the pad-side edge where `vcm` / `vref` leave the slot |
| control: 10 switches (`analog_switch_small`, about 47 x 14 um each) + level shifters + gates | | about 8000 | outside the box (coordinator: accepted) |

**Does not fit as a whole** (about 30000 um2 for 17000 um2). Split (accepted by the coordinator, 2026-12-01): references,
distribution and the replica cores under the art; the bypass capacitors and the control with its switches outside
the box in the slot (between the pad-side edge at x = 0 and the box at x = 232 um, avoiding `aloisius_art` at x 70 to
207 um, y 103.2 to 310 um; that leaves x 0 .. 70 and 207 .. 232 um, and y < 103 / > 310 around it, plus the area
right of the box). If the bandgap does not fit next, it shrinks first (common rules): smaller PNP array and
resistors at the minimum width.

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
| XMCS | nfet_06v0 | 2 | 17.5 | 1 | 60.5 |
| XMCL | nfet_06v0 | 2 | 17.5 | 1 | 60.5 |
| XMS1A | pfet_06v0 | 0.5 | 50 | 1 | 87.4 |
| XMS1B | pfet_06v0 | 0.5 | 50 | 1 | 87.4 |
| XMS2 | nfet_06v0 | 10 | 1 | 1 | 26.9 |
| XMS3 | nfet_06v0 | 0.5 | 2 | 1 | 5.8 |
| XSVPG | pfet_06v0 | 1 | 1 | 1 | 5.3 |
| XSKS | nfet_06v0 | 1 | 1 | 1 | 5.3 |

Device area 1282 um2; block estimate x2.2 = **2820 um2**.

#### `bg_core_pd` (macros/bg_core_pd/netlist/source/bg_core_pd.spice)

| Device | Type | W (um) | L (um) | nf | est. area (um2) |
|---|---|---|---|---|---|
| XPB | pfet_06v0 | 24 | 4 | 4 | 155.5 |
| XPBC | pfet_06v0 | 12 | 1 | 2 | 34.6 |
| XPA | pfet_06v0 | 24 | 4 | 4 | 155.5 |
| XPAC | pfet_06v0 | 12 | 1 | 2 | 34.6 |
| XRC | ppolyf_u_1k_6p0 | 1 | 75 | 1 | 154.0 |
| XNA | nfet_06v0 | 10 | 10 | 2 | 141.4 |
| XNB | nfet_06v0 | 10 | 10 | 2 | 141.4 |
| XQ1 | pnp_05p00x05p00 |  |  | 1 | 64.0 |
| XR1A | ppolyf_u_1k_6p0 | 1 | 259 | 1 | 522.0 |
| XR0 | ppolyf_u_1k_6p0 | 1 | 24 | 1 | 52.0 |
| XQ2 | pnp_05p00x05p00 |  |  | 8 | 512.0 |
| XR1B | ppolyf_u_1k_6p0 | 1 | 235 | 1 | 474.0 |
| XMS1 | pfet_06v0 | 0.3 | 50 | 1 | 77.1 |
| XMS2 | nfet_06v0 | 10 | 1 | 1 | 26.9 |
| XMS3 | nfet_06v0 | 0.5 | 2 | 1 | 5.8 |
| XSPG | pfet_06v0 | 1 | 1 | 1 | 5.3 |
| XSKS | nfet_06v0 | 1 | 1 | 1 | 5.3 |

Device area 2561 um2; block estimate x2.2 = **5635 um2**.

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
| XNI | nfet_06v0 | 6 | 6 | 1 | 53.3 |
| XNBP | nfet_06v0 | 2.4 | 6 | 1 | 26.6 |
| XBP | pfet_06v0 | 8 | 4 | 1 | 49.7 |
| XPBNC | pfet_06v0 | 8 | 4 | 1 | 49.7 |
| XBNC | nfet_06v0 | 1 | 15 | 1 | 36.1 |
| XMDPBN | pfet_06v0 | 8 | 4 | 1 | 49.7 |
| XMDTN6 | nfet_06v0 | 2 | 6 | 1 | 23.7 |
| XMDTN7 | nfet_06v0 | 2.4 | 6 | 1 | 26.6 |

Device area 331 um2; block estimate x2.2 = **729 um2**.

#### `vcm_rb` (macros/pad_ref_rb/netlist/source/pad_ref_rb.spice)

| Device | Type | W (um) | L (um) | nf | est. area (um2) |
|---|---|---|---|---|---|
| XRVCM | ppolyf_u_1k_6p0 | 1 | 209 | 1 | 422.0 |
| XBT | pfet_06v0 | 20 | 4 | 2 | 121.0 |
| XBA | pfet_06v0 | 20 | 1 | 2 | 53.8 |
| XBB | pfet_06v0 | 20 | 1 | 2 | 53.8 |
| XBD | nfet_06v0 | 6 | 6 | 1 | 53.3 |
| XBM | nfet_06v0 | 6 | 6 | 1 | 53.3 |
| XCB | cap_nmos_06v0_b | 12 | 12 | 1 | 169.0 |
| XSPD | nfet_06v0 | 1 | 1 | 1 | 5.3 |
| XMDT1 | pfet_06v0 | 10 | 4 | 1 | 60.5 |
| XMDT0 | pfet_06v0 | 10 | 4 | 1 | 60.5 |
| XMDM1 | nfet_06v0 | 2 | 6 | 1 | 23.7 |
| XMDM0 | nfet_06v0 | 2 | 6 | 1 | 23.7 |

Device area 1100 um2; block estimate x2.2 = **2420 um2**.

#### `vref_s2d_rb` (macros/pad_ref_rb/netlist/source/pad_ref_rb.spice)

| Device | Type | W (um) | L (um) | nf | est. area (um2) |
|---|---|---|---|---|---|
| XF | nfet_06v0 | 40 | 2 | 4 | 152.3 |
| XSF | nfet_06v0 | 2 | 6 | 1 | 23.7 |
| XSPD | nfet_06v0 | 1 | 1 | 1 | 5.3 |

Device area 181 um2; block estimate x2.2 = **399 um2**.

#### `bypass_rb` (macros/pad_ref_rb/netlist/source/pad_ref_rb.spice)

| Device | Type | W (um) | L (um) | nf | est. area (um2) |
|---|---|---|---|---|---|
| XCBR | cap_nmos_06v0_b | 36 | 36 | 1 | 1369.0 |
| XCBM | cap_nmos_06v0_b | 24 | 24 | 1 | 625.0 |

Device area 1994 um2; block estimate x2.2 = **4387 um2**.

#### `pad_ref_rb` (macros/pad_ref_rb/netlist/source/pad_ref_rb.spice)

| Device | Type | W (um) | L (um) | nf | est. area (um2) |
|---|---|---|---|---|---|
| Xt | instance of `bias_tree_rb` | | | | 331 |
| Xc | instance of `vcm_rb` | | | | 1100 |
| Xr | instance of `vref_s2d_rb` | | | | 181 |
| Xb | instance of `bypass_rb` | | | | 1994 |

Device area 3606 um2; block estimate x2.2 = **7934 um2**.
