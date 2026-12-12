#!/bin/sh
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
# Export the xschem sheets of slot 16 as delivered (branch migration) as vector SVG with xschem's own SVG export
# (headless, light colour scheme; the same xschem call and rc file as scripts/g2slot/render_sheet.sh, without its
# PNG step). Needs xschem, xvfb-run and PDK=gf180mcuD. Run from the repository root:
#   sh docs/chipalooza3_as_delivered/pix/make_schematics.sh
set -e
root=$(pwd)
out="$root/docs/chipalooza3_as_delivered/pix/schematics"
rc="$root/macros/slot_16/schematic/xschem/xschemrc"
mkdir -p "$out"
rm -f "$out"/*.png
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
  name=$(basename "$sch" .sch); d=$(dirname "$root/$sch"); svg="$out/$name.svg"
  (cd "$d" && PWD="$d" PDK=gf180mcuD timeout 180 xvfb-run -a xschem -q --rcfile "$rc" \
    --command "set dark_colorscheme 0; xschem build_colors; xschem zoom_full; xschem print svg $svg; xschem exit closewindow force" \
    "$root/$sch" > /dev/null 2>&1 || true)
  # xschem writes a date into the title block; nothing else in the file depends on the run
  test -s "$svg" && echo "$svg"
done
