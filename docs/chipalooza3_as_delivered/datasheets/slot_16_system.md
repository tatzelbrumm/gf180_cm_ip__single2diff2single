<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# slot_16: the whole slot

> **Scope.** `slot_16` as delivered (md5 `05e0f3ab`, 1274.27 × 412.71 µm): Oguey-Aebischer reference, bandgap core,
> bias distribution, replica bias, the amplifier blocks `s2d_slot` and `d2s_slot`, switch matrix, control.
> Results are slot benches on the **schematic** unless marked. The delivered layout was checked (DRC, LVS,
> latch-up rules) and extracted; a representative subset of 39 DC cases ran on the schematic and the extraction
> (section "Delivered slot, representative subset"). No silicon.

## References

"Slot corners" (all corner rows of this sheet unless stated): 60 runs, 5 MOS corners with the resistor and
MOS-capacitor corner tied to them (ff / ss to resistor ff / ss; typical, sf, fs to resistor typical) × −40 / 27 /
125 °C × 3.0 / 3.3 / 5.0 / 5.5 V (`scripts/g2slot/simlib.py`). This is fewer than the decks' joint corners, which
combine every resistor corner with every MOS corner.

| Quantity | Conditions | Oguey-Aebischer | Bandgap | Source |
|---|---|---|---|---|
| Current, typical | tt, 27 °C, 3.3 V | 4.879 µA | 5.120 µA | `docs/migration/g2-slot/results/dist_corners_oa.txt`, `dist_corners_bg.txt` |
| Current, range | slot corners (below) | 4.099 to 6.035 µA | 3.893 to 7.167 µA | same |
| Change 3.0 → 5.5 V | per corner | +0.30 to +1.09 % | +3.59 to +3.78 % | same |
| Current, extracted (earlier `s16_core` layout) | 5 MOS × 3 temperatures, 3.0 / 5.5 V | 4.099 to 6.037 µA | 3.893 to 7.167 µA | `macros/slot_16/verification/sim/corners_extracted.txt` |
| Mismatch, 60 runs | tt, 27 °C, 3.3 V | mean 5.003 µA, σ 9.87 % | mean 5.113 µA, σ 1.67 % | `results/mc_oa.txt`, `mc_bg.txt` |
| Mismatch, 200 seeds, extracted (earlier layout) | same | σ 9.48 % | σ 1.77 % | `macros/slot_16/verification/sim/mc_extracted.txt` |
| Supply sensitivity at 1 kHz / 100 kHz / 1 MHz | tt, 27 °C, 3.3 V | 0.270 / 9.105 / 10.133 %/V | 1.545 / 1.893 / 9.061 %/V | `results/startup_psrr.txt` |
| Start-up, t90 after a 1 µs supply ramp | 5 MOS × 3 temperatures × 3.0 / 5.5 V | −0.41 to +0.35 µs | −0.58 to +0.44 µs | same |

**Tracking (the design principle).** I × R_unit against its nominal 0.75 V over the slot corners: bandgap
0.7538 to 0.8021 V (+0.5 to +6.9 %), Oguey-Aebischer 0.6434 to 0.8400 V (−14.2 to +12.0 %), ideal 5 µA 0.5596 to
0.9681 V (−25.4 to +29.1 %) (`results/tracking.txt`). Both references follow the resistor better than a constant
current; the pads' bias currents set by I × R therefore vary less. The pads' deck rows `track_*` compare the two
directly (see the pad data sheets).

## Delivered slot, representative subset (owner 4 Dec)

Deck `macros/slot_16/verification/cace/slot_16.yaml`, 39 cases at mixed MOS × resistor corners, −40 / 27 / 125 °C, all
modes, DC operating point, on the schematic and on the extracted delivered `slot_16.gds` (rcx). 39 of 39 pass on both
views; the largest schematic / rcx differences are 3.4 mV (vcm), 2.5 mV (vref), 3.8 µA (`vdd_5v0`). Values and
conditions: `macros/slot_16/verification/cace/results/README.md`, per case `results/{schematic,rcx}/cases.md`. The full
corner grid was not run; start-up and the enable-control transients are not covered (DC only); the reference currents
are internal and not observed.

| Quantity | Schematic | rcx | SPEC |
|---|---|---|---|
| vcm | 1.0882 to 1.1495 V | 1.087 to 1.151 V | 1.03 to 1.25 V (1.15 V at 3.0 V) |
| vref at −40 / 27 / 125 °C | 0.4198–0.5972 / 0.5214–0.7084 / 0.6593–0.9577 V | 0.4207–0.5985 / 0.5224–0.7094 / 0.6602–0.9588 V | 0.10–1.15 / 0.13–1.20 / 0.37–1.28 V |
| `vdd_5v0` current, enabled / disabled | 146.9 to 273.4 µA / ≤ 0.091 µA | 145.2 to 269.7 µA / ≤ 0.105 µA | reported |
| `vdd_3v3` current, enabled | 572.6 to 2647 nA | 571.2 to 2638 nA | reported (no limit) |
| `vdd_3v3` current, disabled, ff / ff 125 °C, 3.6 V | 65.8 nA | 66.5 nA | 240 nA |

## Replica bias outputs with the slot's reference

| Supply | vcm (V) | vref (V) | Source |
|---|---|---|---|
| 3.0 V | 1.0882 to 1.1071 | 0.4689 to 0.7760 | `results/rb_corners_oa.txt` |
| 3.3 V | 1.0936 to 1.1125 | 0.4719 to 0.7796 | same |
| 5.0 V | 1.1202 to 1.1399 | 0.4863 to 0.7974 | same |
| 5.5 V | 1.1288 to 1.1494 | 0.4917 to 0.8056 | same |

Slot corners. Mismatch, 60 runs, tt 27 °C 3.3 V: vcm σ 19.37 mV, vref σ
29.41 mV; with an ideal 5 µA feed σ 4.7 / 5.2 mV: the reference's own mismatch dominates (`results/mc_rb.txt`,
`mc_rb_idealfed.txt`).

## Supply current

| State | `vdd_5v0` | `vdd_3v3` | Conditions | Source |
|---|---|---|---|---|
| enabled, default / mon / ext | 184.09 / 184.11 / 184.11 µA | 1.26 µA | tt, 27 °C, 3.3 V, delivered circuit | `results/split_d2s/slot_modes_3v3_d2s.txt` |
| enabled, bandgap selected | 189.15 µA | 1.26 µA | same | same |
| disabled | 0.01 µA | 0.00 µA | same | same |
| enabled, without the amplifier blocks | 38.33 (ss, 3.0 V) to 53.43 µA (ff, 5.5 V) | 0.66 µA | earlier circuit, before both splits | `results/slot_modes_3v0_ss.txt`, `slot_modes_5v5_ff.txt` |

Split of the slot's own blocks before the amplifier blocks moved in (tt, 27 °C, Oguey-Aebischer selected, at 3.0 /
5.5 V; `macros/s16_core/verification/sim/idd_split.txt`): OA core 2.85 / 3.43 µA, distribution 14.63 / 14.69 µA,
`pad_ref_rb` 10.50 / 11.14 µA, vcm leg 5.10 / 5.28 µA, bandgap core 10.40 / 11.50 µA; total 43.48 / 46.04 µA. The
amplifier blocks added 54.4 µA (`s2d_slot`) and 85.9 µA (`d2s_slot`) at 3.3 V (`docs/migration/g2-slot/SUMMARY.md`
§12, §14).

## Modes

See the data sheet (Part 0), section "Modes"; bench `results/split_d2s/slot_modes_3v3_d2s.txt`, 14 of 14 cases
correct, and the top bench `results/split_d2s/tb_sheets.txt` (round-trip gain 0.997001, offset −0.353 mV).

## Physical verification of slot_16 (md5 05e0f3ab)

| Check | Tool | Result | Report |
|---|---|---|---|
| DRC, PDK deck (743 rules) | KLayout 0.30.12 | 0 items | `macros/slot_16/verification/layout/drc/slot_16.klayout.drc/slot_16.lyrdb` |
| LVS | KLayout | match, 41 ports; only joined pins `vss_3v3`, `vss_5v0`; negative test fails as it should | `macros/slot_16/verification/layout/lvs/slot_16.lvsdb`, `lvs_negative/` |
| DRC | Magic 8.3.706 | count 0 | `macros/slot_16/verification/layout/magic/slot_16.magic.drc/slot_16.magic.drc.rpt` |
| LVS | netgen 1.5.332 | circuits match uniquely | `macros/slot_16/verification/layout/magic/slot_16.magic.lvs/slot_16.lvs.out` |
| Latch-up rules and guidelines (script, per n-well) | `lu_check.py --per-well` | 106 n-wells: LU.3 / LU.4 met (≤ 9.80 µm, limit 15); **LU.7\* guideline (Design Manual 14.3.1): n-wells 50 and 58 in `d2s_slot` at 2.94 % against > 3 %**, owner-accepted for now (4 Dec). The earlier summaries' "LU ok" was wrong for LU.7: they counted only the rule marks | `macros/slot_16/verification/lu7/README.md`, `lu_check_delivered.md` |
| Slot Metal1 against the pads' core-edge rails | script | no Metal1 within 0.23 µm; negative test fails as it should | `docs/migration/l2-slot/SLOT_16.md` |
| Interface DRC: slot and both pads as placed in harness run 11 | KLayout, PDK deck | 0 design-rule items, 30 fill / density items | `docs/migration/h-harness/interface_drc/README.md` |
| Reproduction of the GDS in a clean worktree | — | md5 `05e0f3ab` reproduced, XOR 0 | `docs/migration/coordinator/ACCEPTANCE.md`, "l2-slot b9d36ede" |

Summary of the results file: `macros/slot_16/verification/layout/RESULTS.json`. The LVS log it names (`lvs.log`) is
not committed.
