# Device table: input pad `gf180mcu_IOPadSingle2Diff` (session g2-input-pad)

Repository `tatzelbrumm/gf180_cm_ip__single2diff2single`, branch `claude/g2-input-pad`. Source netlists:
`macros/gf180mcu_IOPadSingle2Diff/netlist/source/` (`s2d_units.spice`, `s2d_mpdda.spice`, `s2d_pd.spice`,
`s2d_pad_in.spice`, `gf180_cm_io__asig_in.spice` (vendored from g1-pad-devices), `gf180mcu_IOPadSingle2Diff.spice`). This file follows them; when they change, it changes.

**Version 3, 2026-12-01** (v3: fail-safe enable `s2d_en`, section 4b; v1 had tails L 4 um; v2 took the shared unit cell exactly as the output pad has it, and the pad subcircuit of g1-pad-devices). Sizes are plausible (working at typical / ss / ff / sf / fs, -40 / 27 / 125 C, 3.0 to 5.5 V
at schematic level; see `SUMMARY.md`), not final. Layout wins: tell this session (or write in your own notes) where a
layout choice departs from this table, and the schematic is back-annotated.

Operating point: ring `DVDD` = 3.3 V, typical, 27 C, `vcm` = 1.2 V, `vref` = 1.0 V, pad = `vref`, `iref` = 5 uA
(command: `python3 devtable.py` in the session's work folder, which is copied to
`macros/gf180mcu_IOPadSingle2Diff/scripts/`). Currents in uA. W is the total width over all fingers (`nf`), as the
PDK symbols use it; finger width = W / nf.

All transistors are 6 V devices (`pfet_06v0`, `nfet_06v0`, pad: `*_06v0_dss`). Resistors `ppolyf_u_1k_6p0`
(1 kOhm/sq, body terminal on `DVSS`). Capacitors `cap_nmos_06v0`. No MIM, no deep n-well.

## 1. Unit cell `unit_r2` (6 instances: A1, A2, F1, F2 signal; M1, M2 common-mode feedback)

Shared with the output pad and the replica bias (common rules); identical to `macros/gf180mcu_IOPadDiff2Single/netlist/source/units.spice` on `claude/g2-output-pad` (`7638485`). Pins `x y gp gn vdd vss vbp`.

| Device | Type | W | L | nf | Id | Nets (D G S B) | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Ta, Tb | pfet_06v0 | 20u | 6u | 2 | 5.1 | sa/sb, vbp, vdd, vdd | split tails; match each other, all 12 tails, BP and PBN |
| Ma | pfet_06v0 | 20u | 1u | 2 | 5.1 | y, gp, sa, **sa** | input; **bulk = source: own n-well** |
| Mb | pfet_06v0 | 20u | 1u | 2 | 5.1 | x, gn, sb, **sb** | input; **bulk = source: own n-well** |
| R3..R0 | ppolyf_u_1k_6p0 | 1u | 36.3u | - | - | sa-n1-n2-n3-sb, body vss | 4 segments in series, 37.5 kOhm each, 150 kOhm total |

Each unit therefore needs **three n-wells**: one for Ta + Tb on `vdd`, one for Ma on `sa`, one for Mb on `sb` (as the
IHP layout: "tub" wells). Tying the input bulks to `vdd` instead raises |Vth| by about 0.2 to 0.3 V and costs the
3.0 V headroom; do not.

## 2. `s2d_mpdda` (amplifier core, one instance)

| Device | Type | W | L | nf | Id | Nets (D G S B) | Match group |
| --- | --- | --- | --- | --- | --- | --- | --- |
| A1, A2 | unit_r2 | | | | 10 | x y vin vref | U |
| F1 | unit_r2 | | | | 10 | x y vcm vfbp | U |
| F2 | unit_r2 | | | | 10 | x y vfbn vcm | U |
| M1 | unit_r2 | | | | 10 | xc yc vfbp vcm | U |
| M2 | unit_r2 | | | | 10 | xc yc vfbn vcm | U |
| SX, SY | nfet_06v0 | 30u | 6u | 5 | 25.4 | x / y, vbn, vss, vss | S (unit finger 6u x 6u, = BN) |
| SXC, SYC | nfet_06v0 | 18u | 6u | 3 | 15.2 | xc / yc, vbn, vss, vss | S |
| CX, CY | nfet_06v0 | 10u | 2u | 1 | 5.1 | voutp / voutn, vbnc, x / y, vss | CN |
| CXC | nfet_06v0 | 10u | 2u | 1 | 5.1 | vcmfb, vbnc, xc, vss | CN |
| CYC | nfet_06v0 | 10u | 2u | 1 | 5.1 | vdd, vbnc, yc, vss | CN |
| LP, LN | pfet_06v0 | 24u | 4u | 2 | 5.1 | lp / ln, vcmfb, vdd, vdd | L |
| D | pfet_06v0 | 24u | 4u | 2 | 5.1 | dd, vcmfb, vdd, vdd | L (CMFB diode, a replica of a load) |
| LPC, LNC | pfet_06v0 | 10u | 2u | 1 | 5.1 | voutp / voutn, vbpc, lp / ln, vdd | CP |
| DC | pfet_06v0 | 10u | 2u | 1 | 5.1 | vcmfb, vbpc, dd, vdd | CP |
| CLP, CLN | cap_nmos_06v0 | 15u | 15u | - | - | voutp / voutn (gate), vss | C: 0.49 pF each above 1 V |

## 3. `s2d_mpdda_pd` (core + output ties to `vcm` while disabled)

| Device | Type | W | L | nf | Nets (D G S B) | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| TPN, TNN | nfet_06v0 | 1u | 1u | 1 | voutp / voutn, en_3v3_b, vcm, vss | on while disabled |
| TPP, TNP | pfet_06v0 | 1u | 1u | 1 | voutp / voutn, en_3v3, vcm, vdd | on while disabled |

## 4. `s2d_bias_tree` (one instance; IHP `bias_tree_noab_pd` without the PMOS pass gate and pull-ups)

| Device | Type | W | L | nf | Id | Nets (D G S B) | Match group |
| --- | --- | --- | --- | --- | --- | --- | --- |
| TGN | nfet_06v0 | 2u | 1u | 1 | 5.0 | iref, en_3v3, ni, vss | switch (iref cut) |
| TDN | nfet_06v0 | 1u | 1u | 1 | 0 | ni, en_3v3_b, vss, vss | switch (ni to vss) |
| NI | nfet_06v0 | 6u | 6u | 1 | 5.0 | ni, ni, vss, vss | N (input diode) |
| NBP | nfet_06v0 | 6u | 6u | 1 | 5.1 | vbp, ni, vss, vss | N |
| NBPC | nfet_06v0 | 2.4u | 6u | 1 | 2.0 | vbpc, ni, vss, vss | N (ratio 0.4) |
| PBN | pfet_06v0 | 20u | 6u | 2 | 5.1 | vbn, vbp, vdd, vdd | T (= a tail) |
| PBNC | pfet_06v0 | 8u | 6u | 1 | 2.0 | vbnc, vbp, vdd, vdd | T (ratio 0.4) |
| BP | pfet_06v0 | 20u | 6u | 2 | 5.1 | vbp, vbp, vdd, vdd | T (diode = a tail) |
| BN | nfet_06v0 | 6u | 6u | 1 | 5.1 | vbn, vbn, vss, vss | S (diode = one sink finger) |
| BNC | nfet_06v0 | 1u | 15u | 1 | 2.0 | vbnc, vbnc, vss, vss | none (cascode bias) |
| BPC | pfet_06v0 | 2u | 6u | 1 | 2.0 | vbpc, vbpc, vdd, vdd | none (cascode bias) |

## 4b. `s2d_en` (one instance; fail-safe enable, new in v3)

The pad is off whenever `en_3v3` is low (g2-slot `INTERFACE.md`). The complement `en_b` is made here; the port
`en_3v3_b` is no longer used inside. `en_b` replaces `en_3v3_b` at TDN, TPN, TNN.

| Device | Type | W | L | nf | Nets (D G S B) | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| IN | nfet_06v0 | 2u | 1u | 1 | en_b, en_3v3, vss, vss | ratioed inverter, pull-down |
| IP | pfet_06v0 | 1u | 50u | 1 | en_b, vss, vdd, vdd | always-on load: 1 to 4 uA while enabled, 0 while disabled |
| KP | nfet_06v0 | 1u | 50u | 1 | en_3v3, en_b, vss, vss | keeper pull-down on en_3v3, on only while disabled (at most 23 uA against the slot's driver) |

## 5. `s2d_pad_in` = `gf180_cm_io__asig_in` (g1-pad-devices, `claude/g1-pad-devices` `17af2bc`) + gate ties

| Device | Type | Size | Nets | Notes |
| --- | --- | --- | --- | --- |
| R1..R4 | ppolyf_u | 2.5u x 2.8u, in parallel | PAD to ana (body DVDD) | in the pad (comp018green_esd_cdm), about 110 Ohm |
| DN1, DN2 | diode_nd2ps_06v0 | 20u x 1u each | DVSS to ana | in the pad |
| DP1, DP2 | diode_pd2nw_06v0 | 20u x 1u each | ana to DVDD | in the pad |
| MN0..MN7 | nfet_06v0_dss | 8 fingers 38u, L 1.15u | PAD, ng0..ng7, DVSS | in the pad (paddrv_16T); all ng* joined to `ng` |
| MP0..MP11 | pfet_06v0_dss | 12 fingers 40u, L 0.7u | PAD, pg0..pg7, DVDD | in the pad; all pg* joined to `pg` |
| **RN** | ppolyf_u_1k_6p0 | 1u x 5u (5.3 kOhm) | ng (= ng0..ng7, joined on Metal2) to DVSS | **new, ours**: clamp gate tie (IHP: rppd RN) |
| **RP** | ppolyf_u_1k_6p0 | 1u x 5u (5.3 kOhm) | pg (= pg0..pg7, joined) to DVDD | **new, ours**: clamp gate tie (IHP: rppd RP) |

Only RN and RP are new devices in the pad block; all other rows are already drawn in the gutted pad.

## 6. Matching groups (for the primitives)

| Group | Members | What it sets |
| --- | --- | --- |
| U: units | A1, A2, F1, F2, M1, M2 as whole cells (layout identical, same orientation or common-centroid) | gain = 2 exactly (A vs F), output common mode (M vs F) |
| inside each unit | Ma with Mb; Ta with Tb; the 4 resistor segments | offset of that unit |
| T: tails | 12 tails Ta / Tb + BP + PBN (+ PBNC, 0.4 of one) | tail current = bias diode |
| S: sinks | SX, SY (5 fingers each), SXC, SYC (3 each), BN (1): 17 identical fingers 6u x 6u | offset (SX vs SY dominates the mismatch offset); common-centroid |
| N: tree | NI, NBP (1 finger each), NBPC (0.4) | bias currents |
| L: loads | LP, LN, D | output common mode, offset |
| CN, CP: cascodes | CX = CY = CXC = CYC; LPC = LNC = DC | symmetry |
| C | CLP, CLN | symmetry of the two outputs |

## 7. Area estimate (drawn gate and resistor body area, not layout area)

| Block | Area um2 |
| --- | --- |
| 6 units (tails 6 x 240, inputs 6 x 40, resistors 6 x 145) | 2550 |
| sinks SX, SY, SXC, SYC | 576 |
| loads LP, LN, D and P cascodes | 348 |
| N cascodes | 80 |
| load capacitors CLP, CLN | 450 |
| bias tree | 421 |
| switches, gate ties RN / RP, enable cell | 118 |
| **total** | **about 4550** |

With a usual analog layout efficiency of 40 to 50 % (guard rings, 15 n-wells of which 12 are floating input tubs,
6 V well spacings) this is about 9000 to 11000 um2, against about 7500 um2 free in the pad including the resistor-and-diode block (g1-pad-devices,
`macros/gf180_cm_io/docs/free_zone_asig_in.md` on `claude/g1-pad-devices`: COMP / Poly2 free rectangles 70 x 54.75,
70 x 35, 2 x 17.75 x 47.25 um, 7960 um2 gross around the
resistor-and-diode block. **Over budget by a factor of about 1.2 to 1.5.** The shared unit cell's L 6 um tails
cost 480 um2 here against L 4 um (v1), for 0.03 V more window at 3.0 V and 0.5 mV less offset sigma; if the
layout needs the room, L 4 um is the first proposal for the shared cell (agree with g2-output-pad). Candidates to cut, in order of least
harm: load capacitors to 10 x 10 um each (-225 um2; CM phase margin without external load drops below 63 degrees,
with the 0.5 pF load it stays above 55); sinks L 6 -> 4 um (-190 um2, more offset); tails W 20 -> 16 um (-100 um2,
offset sigma rises by a few tenths of a mV). The layout sessions decide; tell this session.
