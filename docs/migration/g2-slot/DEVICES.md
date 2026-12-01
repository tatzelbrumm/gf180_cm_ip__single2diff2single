# Device table of the slot circuits (g2-slot)

Repository `tatzelbrumm/gf180_cm_ip__single2diff2single`, branch `claude/g2-slot`. Version 1, 2026-12-01 16:20 UTC.
Generated from the source netlists by `python3 scripts/g2slot/devices_table.py <netlists>`; the tables below are
its output, the text around them is written by hand. **The netlists are the authority**; this file is regenerated
on every size change.

Status per block:

| Block | Netlist | Sizes | Note |
| --- | --- | --- | --- |
| Oguey-Aebischer core | `macros/oa_core_pd/netlist/source/oa_core_pd.spice` | **plausible, simulated** over all joint corners | layout may start |
| distribution | `macros/bias_dist_pd/netlist/source/bias_dist_pd.spice` | **plausible, simulated** (OA legs); BG legs provisional | layout may start with the OA legs |
| replica bias | `macros/pad_ref_rb/netlist/source/pad_ref_rb.spice` | **provisional**: IHP sizes mapped 1:1 to 6 V devices until the pad sessions publish theirs; the replicas must copy the pads | layout of the tree and the averaging stack may start; follower / tail / fold replicas will change with the pads |
| bandgap | not yet | | after the above (task order) |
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
| `pad_ref_rb` | NI (reference in) | 5 uA |
| | NBP / BP, PBNC / BNC | 2 uA each |
| | SH1 + SH2 / TR / MR (top-edge detector) | 4 uA |
| | SY / CY (fold replica) | 5 uA minus the averaging stack's current |
| | BT / BA / BB / BD / BM (OTA) | 5 uA |
| | SF / F (vref follower) | 1.7 uA |
| total slot analog (OA core + 3 legs + replica internal) | | about 40 uA from `vdd_5v0`, of which 10 uA go to the pads |

## Matching groups (what the layout must match)

| Group | Devices | How |
| --- | --- | --- |
| OA PMOS mirror | `oa_core_pd` P0, P8, P2 and every `bias_dist_pd` PO<j> | one unit = W 4 um, L 4 um, 1 finger; P0 = 1, P2 = 2, P8 = 8, PO<j> = 20 units; common centroid or interdigitated, one orientation, dummies at the row ends |
| OA PMOS cascodes | P0C, P2C, P8C, POC<j> | unit = W 1 um, L 1 um; P0C = 1, P2C = 2 (as 1 finger of 2 um), P8C = 8 (2 fingers of 4 um), POC<j> = 20 (5 fingers of 4 um); same current density in all, so each mirror device has the same Vds |
| OA NMOS pair | M10 : M11 = 2 : 1 (18 : 9 fingers of 5 um, L 2 um) | interdigitated with a shared centroid (IHP layout: A B A A B A A B A rows), MC10 next to M10 |
| OA triode pair | MCS, MCL (W 2 um, L 17.5 um) | side by side, same orientation |
| output legs | PO1 / PO2 (the two pads) | inner pair of the leg row (IHP choice kept); PO0 (replica) next to them |
| BG legs | PB<j> / PBC<j> | match the bandgap core's output device (sizes follow the bandgap) |
| replica tree | NI, NBP, SH1, SH2, SY, SF (gate ni) | one NMOS row, L 6 um, dummies at the ends |
| replica tails | TR, BT (gate vbp) with BP, PBNC | one PMOS row, L 6 um |
| replica followers | MR, BA, BB (W 20 um, L 1 um, 2 fingers = the shared unit cell's input device) | own n-wells (bulk = source), one row |
| averaging diodes | SU, SL1, SL2 (W 1 um, L 4 um) | three identical devices, own wells (SU in gh, SL1 / SL2 in m) |
| fold replicas | CY, F (and BNC) | the pad's fold cascode unit (W 15 um, L 3 um per finger), one row |

## Area budget under the `papst_text` art (455.25 x 37.35 um, about 17000 um2)

Estimate: device area from the formula in `scripts/g2slot/devices_table.py` x 2.2 (wells, 6 V spacings, guard
rings, Metal1 / Metal2 routing). Not a layout.

| Block | Device area (um2) | Block estimate (um2) | Where |
| --- | --- | --- | --- |
| `oa_core_pd` | 1280 | 2817 | under the art |
| `bias_dist_pd` (3 outputs, OA + BG legs) | 2356 | 5183 | under the art |
| `pad_ref_rb` without bypass (`bias_tree_rb`, `vcm_rb`, `vref_s2d_rb`) | 1457 | 3205 | under the art |
| bandgap (estimate from the October GF180 bandgap with `ppolyf_u_1k` resistors in 6 V devices) | about 2000 | about 4400 | under the art |
| **subtotal under the art** | | **about 15600** | fits, with about 1400 um2 to spare |
| `bypass_rb` (vcm 576 um2 + vref 1296 um2 of `cap_nmos_06v0_b`) | 1994 | 4387 | **outside the box** (MOS capacitors; IHP gate areas kept), next to the pad-side edge where `vcm` / `vref` leave the slot |
| control: about 10 switches (`analog_switch_small`, about 47 x 14 um each) + level shifters + gates | | about 8000 | **outside the box** |

**Does not fit as a whole** (about 28000 um2 for 17000 um2). Proposal (sent to the coordinator): references,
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
| XSVPG | pfet_06v0 | 1 | 0.6 | 1 | 4.4 |
| XSKS | nfet_06v0 | 1 | 0.7 | 1 | 4.6 |

Device area 1280 um2; block estimate x2.2 = **2817 um2**.

#### `bias_dist_pd` (macros/bias_dist_pd/netlist/source/bias_dist_pd.spice)

| Device | Type | W (um) | L (um) | nf | est. area (um2) |
|---|---|---|---|---|---|
| XPO0 | pfet_06v0 | 80 | 4 | 20 | 561.6 |
| XPOC0 | pfet_06v0 | 20 | 1 | 5 | 62.4 |
| XPB0 | pfet_06v0 | 20 | 4 | 4 | 133.9 |
| XPBC0 | pfet_06v0 | 5 | 1 | 1 | 14.9 |
| XPS0 | pfet_06v0 | 4 | 1 | 1 | 12.5 |
| XPO1 | pfet_06v0 | 80 | 4 | 20 | 561.6 |
| XPOC1 | pfet_06v0 | 20 | 1 | 5 | 62.4 |
| XPB1 | pfet_06v0 | 20 | 4 | 4 | 133.9 |
| XPBC1 | pfet_06v0 | 5 | 1 | 1 | 14.9 |
| XPS1 | pfet_06v0 | 4 | 1 | 1 | 12.5 |
| XPO2 | pfet_06v0 | 80 | 4 | 20 | 561.6 |
| XPOC2 | pfet_06v0 | 20 | 1 | 5 | 62.4 |
| XPB2 | pfet_06v0 | 20 | 4 | 4 | 133.9 |
| XPBC2 | pfet_06v0 | 5 | 1 | 1 | 14.9 |
| XPS2 | pfet_06v0 | 4 | 1 | 1 | 12.5 |

Device area 2356 um2; block estimate x2.2 = **5183 um2**.

#### `bias_tree_rb` (macros/pad_ref_rb/netlist/source/pad_ref_rb.spice)

| Device | Type | W (um) | L (um) | nf | est. area (um2) |
|---|---|---|---|---|---|
| XTGN | nfet_06v0 | 1 | 0.7 | 1 | 4.6 |
| XTGP | pfet_06v0 | 1 | 0.6 | 1 | 4.4 |
| XTDN | nfet_06v0 | 1 | 0.7 | 1 | 4.6 |
| XNI | nfet_06v0 | 6 | 6 | 1 | 53.3 |
| XNBP | nfet_06v0 | 2.4 | 6 | 1 | 26.6 |
| XBP | pfet_06v0 | 2 | 6 | 1 | 23.7 |
| XPBNC | pfet_06v0 | 2 | 6 | 1 | 23.7 |
| XBNC | nfet_06v0 | 1 | 8 | 1 | 20.7 |
| XMDPBN | pfet_06v0 | 5 | 6 | 1 | 45.9 |
| XMDTN6 | nfet_06v0 | 2 | 6 | 1 | 23.7 |
| XMDTN7 | nfet_06v0 | 2.4 | 6 | 1 | 26.6 |

Device area 258 um2; block estimate x2.2 = **567 um2**.

#### `vcm_rb` (macros/pad_ref_rb/netlist/source/pad_ref_rb.spice)

| Device | Type | W (um) | L (um) | nf | est. area (um2) |
|---|---|---|---|---|---|
| XTR | pfet_06v0 | 5 | 6 | 1 | 45.9 |
| XMR | pfet_06v0 | 20 | 1 | 2 | 53.8 |
| XSH1 | nfet_06v0 | 2.4 | 6 | 1 | 26.6 |
| XSH2 | nfet_06v0 | 2.4 | 6 | 1 | 26.6 |
| XCY | nfet_06v0 | 15 | 3 | 1 | 71.3 |
| XSY | nfet_06v0 | 6 | 6 | 1 | 53.3 |
| XSU | pfet_06v0 | 1 | 4 | 1 | 11.9 |
| XSL1 | pfet_06v0 | 1 | 4 | 1 | 11.9 |
| XSL2 | pfet_06v0 | 1 | 4 | 1 | 11.9 |
| XBT | pfet_06v0 | 5 | 6 | 1 | 45.9 |
| XBA | pfet_06v0 | 20 | 1 | 2 | 53.8 |
| XBB | pfet_06v0 | 20 | 1 | 2 | 53.8 |
| XBD | nfet_06v0 | 6 | 6 | 1 | 53.3 |
| XBM | nfet_06v0 | 6 | 6 | 1 | 53.3 |
| XCB | cap_nmos_06v0_b | 12 | 12 | 1 | 169.0 |
| XSPD | nfet_06v0 | 1 | 0.7 | 1 | 4.6 |
| XMDT1 | pfet_06v0 | 5 | 6 | 1 | 45.9 |
| XMDT0 | pfet_06v0 | 5 | 6 | 1 | 45.9 |
| XMDM1 | nfet_06v0 | 2 | 6 | 1 | 23.7 |
| XMDM0 | nfet_06v0 | 2 | 6 | 1 | 23.7 |

Device area 886 um2; block estimate x2.2 = **1949 um2**.

#### `vref_s2d_rb` (macros/pad_ref_rb/netlist/source/pad_ref_rb.spice)

| Device | Type | W (um) | L (um) | nf | est. area (um2) |
|---|---|---|---|---|---|
| XF | nfet_06v0 | 60 | 3 | 4 | 285.1 |
| XSF | nfet_06v0 | 2 | 6 | 1 | 23.7 |
| XSPD | nfet_06v0 | 1 | 0.7 | 1 | 4.6 |

Device area 313 um2; block estimate x2.2 = **689 um2**.

#### `bypass_rb` (macros/pad_ref_rb/netlist/source/pad_ref_rb.spice)

| Device | Type | W (um) | L (um) | nf | est. area (um2) |
|---|---|---|---|---|---|
| XCBR | cap_nmos_06v0_b | 36 | 36 | 1 | 1369.0 |
| XCBM | cap_nmos_06v0_b | 24 | 24 | 1 | 625.0 |

Device area 1994 um2; block estimate x2.2 = **4387 um2**.

#### `pad_ref_rb` (macros/pad_ref_rb/netlist/source/pad_ref_rb.spice)

| Device | Type | W (um) | L (um) | nf | est. area (um2) |
|---|---|---|---|---|---|
| Xt | instance of `bias_tree_rb` | | | | 258 |
| Xc | instance of `vcm_rb` | | | | 886 |
| Xr | instance of `vref_s2d_rb` | | | | 313 |
| Xb | instance of `bypass_rb` | | | | 1994 |

Device area 3451 um2; block estimate x2.2 = **7593 um2**.
