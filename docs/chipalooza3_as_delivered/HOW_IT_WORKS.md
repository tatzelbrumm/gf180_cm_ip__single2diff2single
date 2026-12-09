<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# How it works

Sources: `docs/migration/g2-slot/INTERFACE.md`, `docs/migration/g2-slot/SUMMARY.md` §0,
`docs/migration/l2-output-pad/PARTITION_75UM.md`, `docs/migration/l2-input-pad/PAD_PART.md`,
`macros/slot_16/netlist/source/slot_16.spice`.

## 1. Signal path

The input pad compares the pad voltage with vref and produces outp − outn = 2 (pad − vref) around vcm. It is a
matched-pair differential difference amplifier: identical PMOS input-pair units on (pad, vref) and on the two
feedback paths, a folded cascode and a common-mode loop to vcm. The input-pair units sit in the pad part, next to the
bond pad; the folding sinks, loads and common-mode loop are `s2d_slot` in the slot. The two parts meet at the pad's
core edge through the folding nodes `x`, `y`, the outputs, the tail bias `vbp` and vcm / vref.

The output pad turns vinp − vinn back into pad = vcm + (vinp − vinn) / 2. Its front end and folded cascode are
`d2s_slot` in the slot; the pad part holds the output transistors of the pad cell (PMOS 600 µm, NMOS 222 µm), the
Miller capacitors (MOS capacitors, 20 × 20 µm), a class-AB stage with replica halves, and clamps. The dominant-pole
node `a` reaches the PMOS output gates through the pass switch XPS; when disabled, the clamps tie the output gates
off and XPS opens. This is the fail-safe of option (c): with the slot unpowered and the ring up, the pad neither sinks
nor sources current (`macros/gf180mcu_IOPadDiff2Single/verification/sim/results/split_gabs.md`).

In the default mode the switch matrix connects outp / outn of the input pad to vinp / vinn of the output pad: the
output pad then repeats the input pad, shifted by vcm − vref (round-trip gain 0.998 at 3.3 V typical, 0.996 to 0.999 over the corners, schematic of the delivered circuit).

## 2. Bias

| Block | Function |
|---|---|
| Oguey-Aebischer core | primary reference, about 5 µA; current set by a `ppolyf_u_1k_6p0` resistor and MOS devices |
| bandgap core | fallback reference, about 5 µA; tuned so that its current follows the unit resistor including its temperature coefficient; runs whenever the slot is enabled because it sets vcm |
| bias distribution `bias_dist_pd` | cascoded legs of the selected core's PMOS mirror: one 5 µA leg each for `s2d_slot`, `d2s_slot` and the replica bias |
| replica bias `pad_ref_rb` | vref: replica of the input pad's folding node; vcm: bandgap current × `ppolyf_u_1k_6p0` resistor (1 µm × 209 µm), buffered by a unit-device amplifier; bypass MOS capacitors |

The references are not trimmed. Pads and references use the same devices and the same resistor, so their variations
track (data sheet "slot_16", section "References").

## 3. Supplies

| Supply | Source | Used by |
|---|---|---|
| pad ring `DVDD` / `DVSS` (chip `vdd5v0` / `vss5v0`), 3.0 to 5.5 V | not switched | both pad parts |
| slot `vdd_5v0` | the same ring behind the slot's power gate (< 1 Ω), register 0x51 bit 1 | all analog of the slot, including `s2d_slot`, `d2s_slot` |
| slot `vdd_3v3` | chip `vdd3v3` behind the slot's power gate, register 0x51 bit 2 | mode logic, level-shifter inputs, `dig_out` pull-down gates |
| pad `VDD` / `VSS` | chip `vddd` (always on) / `vss3v3` | the pads' 3.3 V side |

Grounds are one net in this harness.

## 4. Control

`enable` and `dig_in[0..6]` are 3.3 V inputs. The decoder `s16_mode` gates every mode bit with the key
(`dig_in[3]` = 1 and `dig_in[4]` = 0) and drives, through 5 V level shifters (`s16_ls5`: `std_inv_2`, the harness's
`level_shift_5v`, `hv_inv_1`), ten transmission gates and the enables. Modes and their bench results: data sheet,
section "Modes". The level shifters have no keepers; their latches are defined only while `vdd_3v3` is up, hence
the power-sequencing rule (`datasheets/enable_control.md`).

## 5. Layout

`slot_16` holds the blocks in its west part, next to the two pads, which the harness places at the slot's west edge;
the 14 pad-interface nets are Metal2 labels at slot x 0.12 µm, inside the 0.24 µm overlap with the pads (the
harness's pad frame does not strap custom pad pins). The slot uses no art and no Metal4 shield (owner,
2026-12-03). Renders: Appendix C.
