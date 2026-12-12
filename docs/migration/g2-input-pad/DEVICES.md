# Device table: input pad `gf180mcu_IOPadSingle2Diff` (session g2-input-pad)

Repository `tatzelbrumm/gf180_cm_ip__single2diff2single`, branch `claude/g2-input-pad`. Source netlists:
`macros/gf180mcu_IOPadSingle2Diff/netlist/source/` (`s2d_units.spice`, `s2d_mpdda.spice`, `s2d_pd.spice`,
`s2d_pad_in.spice`, `macros/gf180_cm_io/netlist/schematic/gf180_cm_io__asig_in.spice` (g1-pad-devices), `gf180mcu_IOPadSingle2Diff.spice`). This file follows them; when they change, it changes.

**Version 6, 2026-12-12** (v6: floor redesign at vcm fixed 1.12 V, owner 12 Dec "lower the floor": N cascodes CX / CY / CXC / CYC 30u / 3u nf 2 (were 10u / 2u), sinks and BN doubled in W (BN then 1.25 % wider for the CM trim: 12.15u), BNC 1u / 6u (was 1u / 15u), new BNK cascodes BN; the dummies MDS1 / MDS2 are still those of the v5 layout; `SUMMARY.md` section 9. v5: layout back-annotation of l2-input-pad `docs/migration/l2-input-pad/BACKANNOTATION.md`:
unit tails and loads 4 fingers, 19 dummy sink fingers on vbn, RN / RP body on VSS; v4.1: keeper KP as two 1u / 25u in series, layout back-annotation; v4, coordinator decisions: shared-cell tails L 4 um in both pads, load capacitors 10 x 10 um;
sinks stay L 6 um, see section 7. v3: fail-safe enable `s2d_en`, section 4b; v1 had tails L 4 um; v2 took the shared unit cell exactly as the output pad has it, and the pad subcircuit of g1-pad-devices). Sizes are plausible (working at typical / ss / ff / sf / fs, -40 / 27 / 125 C, 3.0 to 5.5 V
at schematic level; see `SUMMARY.md`), not final. Layout wins: tell this session (or write in your own notes) where a
layout choice departs from this table, and the schematic is back-annotated.

Operating point: ring `DVDD` = 3.3 V, typical, 27 C, `vcm` = 1.2 V, `vref` = 1.0 V, pad = `vref`, `iref` = 5 uA
(v6 currents: `LOG/floor/v8/devtable.txt`; BN at Vds 0.29 V, the sinks at 0.30 V, Vdsat 0.20 V; command: `python3 devtable.py` in the session's work folder, which is copied to
`macros/gf180mcu_IOPadSingle2Diff/scripts/`). Currents in uA. W is the total width over all fingers (`nf`), as the
PDK symbols use it; finger width = W / nf.

All transistors are 6 V devices (`pfet_06v0`, `nfet_06v0`, pad: `*_06v0_dss`). Resistors `ppolyf_u_1k_6p0`
(1 kOhm/sq, body terminal on `DVSS`). Capacitors `cap_nmos_06v0`. No MIM, no deep n-well.

## 1. Unit cell `unit_r2` (6 instances: A1, A2, F1, F2 signal; M1, M2 common-mode feedback)

Shared with the output pad and the replica bias (common rules); identical to `macros/gf180mcu_IOPadDiff2Single/netlist/source/units.spice` on `claude/g2-output-pad` (`7638485`). Pins `x y gp gn vdd vss vbp`.

| Device | Type | W | L | nf | Id | Nets (D G S B) | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Ta, Tb | pfet_06v0 | 20u | 4u | 4 | 5.1 | sa/sb, vbp, vdd, vdd | split tails; match each other, all 12 tails, BP and PBN |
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
| SX, SY | nfet_06v0 | 60u | 6u | 10 | 25.4 | x / y, vbn, vss, vss | S (unit finger 6u x 6u, = a BN finger) |
| SXC, SYC | nfet_06v0 | 36u | 6u | 6 | 15.2 | xc / yc, vbn, vss, vss | S |
| CX, CY | nfet_06v0 | 30u | 3u | 2 | 5.1 | voutp / voutn, vbnc, x / y, vss | CN |
| CXC | nfet_06v0 | 30u | 3u | 2 | 5.1 | vcmfb, vbnc, xc, vss | CN |
| CYC | nfet_06v0 | 30u | 3u | 2 | 5.1 | vdd, vbnc, yc, vss | CN |
| LP, LN | pfet_06v0 | 24u | 4u | 4 | 5.1 | lp / ln, vcmfb, vdd, vdd | L |
| D | pfet_06v0 | 24u | 4u | 4 | 5.1 | dd, vcmfb, vdd, vdd | L (CMFB diode, a replica of a load) |
| LPC, LNC | pfet_06v0 | 10u | 2u | 1 | 5.1 | voutp / voutn, vbpc, lp / ln, vdd | CP |
| DC | pfet_06v0 | 10u | 2u | 1 | 5.1 | vcmfb, vbpc, dd, vdd | CP |
| MDS1, MDS2 | nfet_06v0 | 60u, 54u | 6u | 10, 9 | 0 | vss, vbn, vss, vss | S: the 19 dummy fingers of nsink_s2d_el (v5 layout; to re-derive for the v6 sinks) |
| CLP, CLN | cap_nmos_06v0 | 10u | 10u | - | - | voutp / voutn (gate), vss | C: 0.22 pF each above 1 V |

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
| PBN | pfet_06v0 | 20u | 4u | 2 | 5.1 | vbn, vbp, vdd, vdd | T (= a tail) |
| PBNC | pfet_06v0 | 8u | 4u | 1 | 2.0 | vbnc, vbp, vdd, vdd | T (ratio 0.4) |
| BP | pfet_06v0 | 20u | 4u | 2 | 5.1 | vbp, vbp, vdd, vdd | T (diode = a tail) |
| BN | nfet_06v0 | 12.15u | 6u | 2 | 5.1 | bnx, vbn, vss, vss | S (diode, gate on BNK's drain vbn; 2 fingers of 6.075u: 1.25 % wider than a sink finger on purpose, CM trim) |
| BNK | nfet_06v0 | 30u | 3u | 2 | 5.1 | vbn, vbnc, bnx, vss | CN (= one CX: BN sees the sinks' drain voltage) |
| BNC | nfet_06v0 | 1u | 6u | 1 | 2.0 | vbnc, vbnc, vss, vss | none (cascode bias) |
| BPC | pfet_06v0 | 2u | 6u | 1 | 2.0 | vbpc, vbpc, vdd, vdd | none (cascode bias) |

## 4b. `s2d_en` (one instance; fail-safe enable, new in v3)

The pad is off whenever `en_3v3` is low (g2-slot `INTERFACE.md`). The complement `en_b` is made here; the port
`en_3v3_b` is no longer used inside. `en_b` replaces `en_3v3_b` at TDN, TPN, TNN.

| Device | Type | W | L | nf | Nets (D G S B) | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| IN | nfet_06v0 | 2u | 1u | 1 | en_b, en_3v3, vss, vss | ratioed inverter, pull-down |
| IP | pfet_06v0 | 1u | 50u | 1 | en_b, vss, vdd, vdd | always-on load: 1 to 4 uA while enabled, 0 while disabled |
| KP1, KP2 | nfet_06v0 | 1u | 25u | 1 each | en_3v3 - kpm - vss in series, gates en_b, bulk vss | keeper pull-down on en_3v3, on only while disabled (at most 23 uA against the slot's driver); as drawn by l1-nmos-arrays (`nen_s2d_pad`, `145751a`), one per row; was one 1u / 50u |

## 5. `s2d_pad_in` = `gf180_cm_io__asig_in` (g1-pad-devices, `claude/g1-pad-devices` `17af2bc`) + gate ties

| Device | Type | Size | Nets | Notes |
| --- | --- | --- | --- | --- |
| R1..R4 | ppolyf_u | 2.5u x 2.8u, in parallel | PAD to ana (body DVDD) | in the pad (comp018green_esd_cdm), about 110 Ohm |
| DN1, DN2 | diode_nd2ps_06v0 | 20u x 1u each | DVSS to ana | in the pad |
| DP1, DP2 | diode_pd2nw_06v0 | 20u x 1u each | ana to DVDD | in the pad |
| MN0..MN7 | nfet_06v0_dss | 8 fingers 38u, L 1.15u | PAD, ng0..ng7, DVSS | in the pad (paddrv_16T); all ng* joined to `ng` |
| MP0..MP11 | pfet_06v0_dss | 12 fingers 40u, L 0.7u | PAD, pg0..pg7, DVDD | in the pad; all pg* joined to `pg` |
| **RN** | ppolyf_u_1k_6p0 | 1u x 5u (5.3 kOhm) | ng (= ng0..ng7, joined on Metal2) to DVSS, body VSS | **new, ours**: clamp gate tie (IHP: rppd RN) |
| **RP** | ppolyf_u_1k_6p0 | 1u x 5u (5.3 kOhm) | pg (= pg0..pg7, joined) to DVDD, body VSS | **new, ours**: clamp gate tie (IHP: rppd RP) |

Only RN and RP are new devices in the pad block; all other rows are already drawn in the gutted pad.

## 6. Matching groups (for the primitives)

| Group | Members | What it sets |
| --- | --- | --- |
| U: units | A1, A2, F1, F2, M1, M2 as whole cells (layout identical, same orientation or common-centroid) | gain = 2 exactly (A vs F), output common mode (M vs F) |
| inside each unit | Ma with Mb; Ta with Tb; the 4 resistor segments | offset of that unit |
| T: tails | 12 tails Ta / Tb + BP + PBN (+ PBNC, 0.4 of one) | tail current = bias diode |
| S: sinks | SX, SY (10 fingers each), SXC, SYC (6 each): 32 identical fingers 6u x 6u; BN 2 fingers 6.075u x 6u (deliberate ratio) | offset (SX vs SY dominates the mismatch offset); common-centroid |
| N: tree | NI, NBP (1 finger each), NBPC (0.4) | bias currents |
| L: loads | LP, LN, D | output common mode, offset |
| CN, CP: cascodes | CX = CY = CXC = CYC = BNK; LPC = LNC = DC | symmetry; BNK sets BN's drain voltage like CX sets the sinks' |
| C | CLP, CLN | symmetry of the two outputs |

## 7. Area estimate (drawn gate and resistor body area, not layout area)

| Block | Area um2 |
| --- | --- |
| 6 units (tails 6 x 160, inputs 6 x 40, resistors 6 x 145) | 2070 |
| sinks SX, SY, SXC, SYC | 1152 (v5: 576) |
| loads LP, LN, D and P cascodes | 348 |
| N cascodes (CX, CY, CXC, CYC, BNK) | 450 (v5: 80) |
| load capacitors CLP, CLN | 200 |
| bias tree (BNK counted with the N cascodes) | 408 (v5: 381) |
| switches, gate ties RN / RP, enable cell | 118 |
| **total** | **about 4750** (v5: 3780; v6 adds about 970, all in `s2d_slot`) |

With a usual analog layout efficiency of 40 to 50 % (guard rings, 15 n-wells of which 12 are floating input tubs,
6 V well spacings) this is about 9000 to 11000 um2, against about 7500 um2 free in the pad including the resistor-and-diode block (g1-pad-devices,
`macros/gf180_cm_io/docs/free_zone_asig_in.md` on `claude/g1-pad-devices`: COMP / Poly2 free rectangles 70 x 54.75,
70 x 35, 2 x 17.75 x 47.25 um, 7960 um2 gross around the
resistor-and-diode block. **v4:** tails L 4 um and load capacitors 10 x 10 um applied (coordinator); together -730 um2 against v3.
**Sinks stay L 6 um:** with L 4 um (-204 um2) the mismatch offset sigma rose from 7.5 to 10.4 mV and the 100-seed range
to -30.4 .. +23.7 mV, beyond the IHP mismatch limit of +-20 mV (`scripts/sim/mc.py 100 3.3`); with L 6 um: sigma 7.5 mV,
200 seeds -23.5 .. +21.0 mV (also slightly beyond +-20, reported in SUMMARY.md). Load capacitors 10 x 10 um: CM phase
margin >= 71.3 deg with the 0.5 pF load of the spec, 50.5 deg with only 50 fF outside (5.5 V, ff, 125 C).
If it still does not fit: the next candidate is the bias tree (381 um2) moved to the slot, sending vbp vbn vbpc vbnc
instead of iref (costs the pad's own power-down of the tree and adds four lines), then the load capacitors removed
(-200 um2; needs >= 0.5 pF of slot load per output, CM margin 65 deg with 0.5 pF, 18 deg with 50 fF).
