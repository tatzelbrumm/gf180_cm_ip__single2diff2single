#!/bin/bash
# Re-run the whole GF180 art project: card composition (with the redrawn figure) -> colour classes -> Aloisius GDS -> text GDS -> slot 16 merge -> previews -> verification.
# usage: art/run_all.sh [out_dir]      (default: this directory).  Needs: python3 with klayout, numpy, opencv-python-headless, scikit-image, Pillow, cairosvg, docopt-ng;
# klayout on the PATH; the wafer.space gf180mcuD PDK checkout (PDK_DRC_DIR, see gf180_rules.py) and the harness checkout (floorplan.json "slot_wrapper").
set -e
cd "$(dirname "$0")"
O=${1:-$PWD}
export PDK_DRC_DIR=${PDK_DRC_DIR:-/home/user/gf180_pdk_src/ws_gf180/gf180mcuD/libs.tech/klayout/tech/drc}
python3 prepare_card.py source
python3 segment_card.py > "$O/segment_card.txt"
python3 build_aloisius.py --out "$O"
python3 build_papst.py --out "$O"
python3 merge_slot16.py --art-dir "$O" --out "$O"
python3 preview_aloisius.py "$O"
python3 preview_slot16.py "$O"
python3 klayout_screenshot.py "$O/aloisius_art.gds" "$O/aloisius_klayout.png" --width 1300
python3 verify_slot16.py --art-dir "$O"
