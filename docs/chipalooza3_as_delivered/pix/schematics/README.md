<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# Schematics

xschem sheets of slot 16 as delivered, from branch `migration` (merged into `claude/d-docs` at the commit of this
book), rendered with xschem's own SVG export by `../make_schematics.sh` (through `scripts/g2slot/render_sheet.sh`).
The slot schematic is the master of the slot layout (owner, 2 Dec); the pad-part sheets match the delivered pad views
by LVS (`handoff/gf180_cm_slot16/README.md`).

| File | Sheet |
|---|---|
| `slot_16.png` | `macros/slot_16/schematic/xschem/slot_16.sch`: the whole slot |
| `gf180mcu_IOPadSingle2Diff.png` | input pad part (pad cell, CDM block, input-pair units) |
| `s2d_slot.png` | input pad's block in the slot (folded cascode, loads, common-mode feedback, enable) |
| `gf180mcu_IOPadDiff2Single.png` | output pad part, option (c) |
| `d2s_slot.png` | output pad's block in the slot (front end, folded cascode, bias tree, `en_delay`) |
| `oa_core_pd.png` | Oguey-Aebischer reference core |
| `bg_core_pd.png` | bandgap core |
| `bias_dist_pd.png` | bias distribution |
| `pad_ref_rb.png` | replica bias, top |
| `vcm_rb.png` | vcm generator |
| `vref_s2d_rb.png` | vref replica of the input pad's folding node |
| `s16_ctrl.png` | control block |
| `s16_mode.png` | mode decoder |
| `s16_ls5.png` | 5 V level shifter cell |
