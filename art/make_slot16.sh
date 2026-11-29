#!/bin/bash
# gds/slot_16.gds: the file the harness reads for slot 16 (top cell slot_16) = the harness fork's dummy slot (pins with stubs for the
# custom_padframe wrapper, art/source/harness_custom_padframe/) + the two art cells at the floorplan positions.  Then XOR, DRC and fill test.
# usage: art/make_slot16.sh      (after art/run_all.sh, or with the committed art GDS files)
set -e
cd "$(dirname "$0")"
export PDK_DRC_DIR=${PDK_DRC_DIR:-/home/user/gf180_pdk_src/ws_gf180/gf180mcuD/libs.tech/klayout/tech/drc}
mkdir -p ../gds
python3 merge_slot16.py --base source/harness_custom_padframe/slot_16_dummy.gds --top slot_16 --out-file ../gds/slot_16.gds --placement slot_16_placement.json > /dev/null
python3 verify_slot16.py --orig source/harness_custom_padframe/slot_16_dummy.gds --top slot_16 --merged ../gds/slot_16.gds --placement slot_16_placement.json \
        --report slot_16_verify_report --work "${TMPDIR:-/tmp}/gf180_slot16_verify"
