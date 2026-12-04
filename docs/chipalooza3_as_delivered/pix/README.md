<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# Figures

| File | What | Made by |
|---|---|---|
| `slot16_block_diagram.svg` | block diagram of slot 16 as delivered | `make_block_diagram.py` (from `docs/migration/g2-slot/INTERFACE.md`, `slot_16.spice`) |
| `layout/slot_16.png` | the delivered `slot_16` | `make_layout_png.py` (KLayout, PDK layer colours) from `handoff/gf180_cm_slot16/final/gds/slot_16.gds` |
| `layout/gf180mcu_IOPadSingle2Diff.png` | the delivered input pad part | same, from `handoff/gf180_cm_slot16/pads/` |
| `layout/gf180mcu_IOPadDiff2Single.png` | the delivered output pad part | same |
| `plots/reference_current_vs_temp.png` | reference currents over temperature, slot corners | `make_plots.py` from `docs/migration/g2-slot/results/dist_corners_oa.json`, `dist_corners_bg.json` |
| `plots/input_pad_inl_bw.png` | input pad INL (schematic) and bandwidth (extracted), every deck run | `make_plots.py` from `macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/results/{design,pexsplit}/parameters/` |
| `plots/output_pad_inl_bw_pm_iq.png` | output pad INL, bandwidth, phase margin, quiescent current, every deck run | `make_plots.py` from `macros/gf180mcu_IOPadDiff2Single/verification/acceptance/results/design_d2ssys/parameters/` |
| `schematics/*.svg` | xschem sheets of the delivered design, vector | `make_schematics.sh` (captions in `schematics/README.md`) |
| `plots/vcm_vref_vs_temp.png` | vcm and vref over temperature, slot corners | `make_plots.py` from `docs/migration/g2-slot/results/rb_corners_oa.json` |

Layers shown in the renders: Nwell, COMP, Poly2, Metal1 to Metal5. Transient waveforms (step, enable) are not plotted: the decks keep only the measured values, not the waveforms.
