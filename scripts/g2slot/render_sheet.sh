#!/bin/sh
# render_sheet.sh <sheet.sch> <out.png>: headless xschem -> SVG -> PNG (light colour scheme, 1800 px wide)
set -e
here=$(cd "$(dirname "$0")" && pwd); sch=$(readlink -f "$1"); png=$(readlink -f "$2"); d=$(dirname "$sch"); svg=$(mktemp --suffix=.svg)
cd "$d"
PWD="$d" PDK=gf180mcuD timeout 180 xvfb-run -a xschem -q --rcfile "$here/../../macros/slot_16/schematic/xschem/xschemrc" \
  --command "set dark_colorscheme 0; xschem build_colors; xschem zoom_full; xschem print svg $svg; xschem exit closewindow force" "$sch" > /dev/null 2>&1 || true
python3 -c "import cairosvg,sys; cairosvg.svg2png(url=sys.argv[1], write_to=sys.argv[2], output_width=1800, background_color='white')" "$svg" "$png"
rm -f "$svg"
