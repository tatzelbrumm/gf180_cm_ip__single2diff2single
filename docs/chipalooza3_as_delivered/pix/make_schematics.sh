#!/bin/sh
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
# Render the xschem sheets of slot 16 as delivered (branch migration) to PNG with xschem's own SVG export,
# through scripts/g2slot/render_sheet.sh (headless xschem -> SVG -> PNG, 1800 px wide; needs xschem, xvfb-run,
# cairosvg and PDK=gf180mcuD). Run from the repository root:  sh docs/chipalooza3_as_delivered/pix/make_schematics.sh
set -e
out=docs/chipalooza3_as_delivered/pix/schematics
mkdir -p "$out"
for sch in \
  macros/slot_16/schematic/xschem/slot_16.sch \
  macros/gf180mcu_IOPadSingle2Diff/schematic/xschem/gf180mcu_IOPadSingle2Diff.sch \
  macros/gf180mcu_IOPadSingle2Diff/schematic/xschem/s2d_slot.sch \
  macros/gf180mcu_IOPadDiff2Single/schematic/xschem/gf180mcu_IOPadDiff2Single.sch \
  macros/gf180mcu_IOPadDiff2Single/schematic/xschem/d2s_slot.sch \
  macros/oa_core_pd/schematic/xschem/oa_core_pd.sch \
  macros/bg_core_pd/schematic/xschem/bg_core_pd.sch \
  macros/bias_dist_pd/schematic/xschem/bias_dist_pd.sch \
  macros/pad_ref_rb/schematic/xschem/pad_ref_rb.sch \
  macros/pad_ref_rb/schematic/xschem/vcm_rb.sch \
  macros/pad_ref_rb/schematic/xschem/vref_s2d_rb.sch \
  macros/s16_ctrl/schematic/xschem/s16_ctrl.sch \
  macros/s16_ctrl/schematic/xschem/s16_mode.sch \
  macros/s16_ctrl/schematic/xschem/s16_ls5.sch
do
  name=$(basename "$sch" .sch)
  sh scripts/g2slot/render_sheet.sh "$sch" "$out/$name.png" && echo "$out/$name.png"
done
