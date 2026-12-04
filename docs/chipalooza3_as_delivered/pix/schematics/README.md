<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# Schematics

The xschem sheets of slot 16 as delivered, from branch `migration` @ `f5581c61` (merged into `claude/d-docs` at the commit of this book). They are the schematics that LVS-match the delivered layout: `slot_16` against `final/gds/slot_16.gds` (KLayout LVS match, 41 ports; netgen match), and the two pad parts against the packaged pad views (Magic/netgen view LVS: circuits match uniquely) (`handoff/gf180_cm_slot16/README.md`, `macros/slot_16/verification/layout/RESULTS.json`). Exported as vector SVG by xschem itself (`../make_schematics.sh`), one sheet per page; zoom in for device sizes and net names. The date in each title block is the export date.

## slot_16

The whole slot, top of the hierarchy (`slot_16`, 41 ports). Instances: control `XC` (`s16_ctrl`), Oguey-Aebischer core `XOA`, bandgap core `XBG`, bias distribution `XD`, replica bias `XR`, input-pad block `XS2D` (`s2d_slot`), output-pad block `XD2S` (`d2s_slot`), the switch matrix, the 50 kΩ bus resistors `XRB0`..`XRB3` and the `dig_out` pull-downs `XDO0`..`XDO11`. The slot schematic is the master of the slot layout (owner, 2 Dec). Source: `macros/slot_16/schematic/xschem/slot_16.sch`.

![slot_16](slot_16.svg)

## gf180mcu_IOPadSingle2Diff

Input pad part, 75 × 350 µm, placed by the harness at `s16_an[0]` (not inside `slot_16`): the gutted pad cell with its CDM block, the four PMOS input-pair units `XA1`, `XA2`, `XF1`, `XF2`, and the degeneration resistors. Core-edge pins `outn outp vref vbp vcm x y`. Source: `macros/gf180mcu_IOPadSingle2Diff/schematic/xschem/gf180mcu_IOPadSingle2Diff.sch`.

![gf180mcu_IOPadSingle2Diff](gf180mcu_IOPadSingle2Diff.svg)

## s2d_slot

Input pad's block in the slot, `slot_16` / `XS2D`: folded-cascode sinks and cascodes on `x`, `y`, loads, common-mode feedback to vcm, bias tree (makes `vbp`), enable `s2d_en`. Supply `vdd_5v0`. Source: `macros/gf180mcu_IOPadSingle2Diff/schematic/xschem/s2d_slot.sch`.

![s2d_slot](s2d_slot.svg)

## gf180mcu_IOPadDiff2Single

Output pad part, 75 × 350 µm, option (c), placed by the harness at `s16_an[1]`: the gutted pad cell's output transistors, Miller capacitors, class-AB stage with replica halves, clamps, the enable inverter and pull-down, and the pass switch XPS (`pfet_06v0` 40 µm / 0.7 µm, 5 fingers). Core-edge pins `en_hvd vfb vabp a vcn2 b vabn`. Source: `macros/gf180mcu_IOPadDiff2Single/schematic/xschem/gf180mcu_IOPadDiff2Single.sch`.

![gf180mcu_IOPadDiff2Single](gf180mcu_IOPadDiff2Single.svg)

## d2s_slot

Output pad's block in the slot, `slot_16` / `XD2S`: matched-pair front end, folded cascode, bias tree, level shifter and `en_delay`. Supplies `vdd_5v0`, `vdd_3v3`. Source: `macros/gf180mcu_IOPadDiff2Single/schematic/xschem/d2s_slot.sch`.

![d2s_slot](d2s_slot.svg)

## oa_core_pd

Oguey-Aebischer reference core, `slot_16` / `XOA`: the primary reference, about 5 µA, with start-up and power-down. Source: `macros/oa_core_pd/schematic/xschem/oa_core_pd.sch`.

![oa_core_pd](oa_core_pd.svg)

## bg_core_pd

Bandgap core, `slot_16` / `XBG`: the fallback reference; runs whenever the slot is enabled because it sets vcm. Source: `macros/bg_core_pd/schematic/xschem/bg_core_pd.sch`.

![bg_core_pd](bg_core_pd.svg)

## bias_dist_pd

Bias distribution, `slot_16` / `XD`: cascoded legs of the selected core's PMOS mirror, one 5 µA leg each for `s2d_slot`, `d2s_slot` and the replica bias; reference selection. Source: `macros/bias_dist_pd/schematic/xschem/bias_dist_pd.sch`.

![bias_dist_pd](bias_dist_pd.svg)

## pad_ref_rb

Replica bias, `slot_16` / `XR`: bias tree `bias_tree_rb`, vcm generator `vcm_rb`, vref replica `vref_s2d_rb`, bypass capacitors `bypass_rb`. Source: `macros/pad_ref_rb/schematic/xschem/pad_ref_rb.sch`.

![pad_ref_rb](pad_ref_rb.svg)

## vcm_rb

vcm generator, `slot_16` / `XR` / `vcm_rb`: bandgap current through a `ppolyf_u_1k_6p0` resistor (1 µm × 209 µm), buffered by a unit-device amplifier. Source: `macros/pad_ref_rb/schematic/xschem/vcm_rb.sch`.

![vcm_rb](vcm_rb.svg)

## vref_s2d_rb

vref replica, `slot_16` / `XR` / `vref_s2d_rb`: copy of the input pad's folding node with a source follower; pulled to 0 V when disabled. Source: `macros/pad_ref_rb/schematic/xschem/vref_s2d_rb.sch`.

![vref_s2d_rb](vref_s2d_rb.svg)

## s16_ctrl

Control block, `slot_16` / `XC`: mode decoder `s16_mode`, eight level-shifter cells `s16_ls5`, the transmission gates of the switch matrix, built from the harness's cells. Source: `macros/s16_ctrl/schematic/xschem/s16_ctrl.sch`.

![s16_ctrl](s16_ctrl.svg)

## s16_mode

Mode decoder, `slot_16` / `XC` / `XM`: 3.3 V standard cells; every mode bit is gated with the key (`dig_in[3]` = 1, `dig_in[4]` = 0). Source: `macros/s16_ctrl/schematic/xschem/s16_mode.sch`.

![s16_mode](s16_mode.svg)

## s16_ls5

5 V level-shifter cell, `slot_16` / `XC` / `XLBD*` (8 instances): `std_inv_2`, the harness's `level_shift_5v` wired inverted, `hv_inv_1`. No keeper (owner, 3 Dec): the reason for the power-sequencing rule. Source: `macros/s16_ctrl/schematic/xschem/s16_ls5.sch`.

![s16_ls5](s16_ls5.svg)
