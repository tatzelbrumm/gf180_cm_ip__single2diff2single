#!/bin/bash
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
#
# Generate every passive primitive of the session l1-passives and run its checks (Magic DRC, Magic + netgen LVS,
# PDK KLayout DRC deck), then draw its picture. Run from the repository root:
#   source .designinit && bash scripts/primitives/passives/run_all.sh [cell ...]
# Outputs: macros/passives/layout/gds/<cell>.{gds,json}, macros/passives/netlist/source/<cell>.spice,
#          macros/passives/verification/<cell>/{summary.json,magic_drc.txt,netgen_lvs.out,klayout_drc.lyrdb,...},
#          docs/migration/l1-passives/img/<cell>.png
set -u
cd "$(dirname "$0")/../../.."
export USER=${USER:-root} PYTHONPATH=scripts/primitives${PYTHONPATH:+:$PYTHONPATH}
OUT=macros/passives
IMG=docs/migration/l1-passives/img
mkdir -p $OUT $IMG

gen() {   # gen <cell> <python module> <args...>
  local cell=$1 mod=$2; shift 2
  python3 -m passives.$mod --out $OUT --name $cell "$@" || { echo "$cell: GENERATION FAILED"; return 1; }
  rm -rf $OUT/verification/$cell
  python3 -m passives.checks $OUT/layout/gds/$cell.gds $cell $OUT/netlist/source/$cell.spice \
      $OUT/verification/$cell > /dev/null
  python3 -m passives.render $OUT/layout/gds/$cell.gds $cell $IMG/$cell.png 1400 > /dev/null
  python3 - "$OUT/verification/$cell/summary.json" <<'PY'
import json, sys
s = json.load(open(sys.argv[1]))
real = {k: v for k, v in s.get("klayout_drc_rules", {}).items()
        if k not in {"PL.8", "M1.4", "M2.4", "M3.4", "M4.4", "M5.4", "MT.3", "DCF.1a", "DCF.1b", "DCF.1d", "CO.12"}}
print(f"{s['cell']}: magic_drc {s['magic_drc_total']} | netgen lvs {s['lvs_final']} | klayout_drc beyond die rules {real or 0}"
      f" | klayout lvs {s.get('klayout_lvs_result', s.get('klayout_lvs'))}")
print("  shared flow (FLOW.md): " + str(s.get("flow_summary", s.get("flow"))).replace("\n", "; "))
PY
}

neg() {   # negative test of a changed cell: one device marker deleted, both comparisons must fail
  python3 -m passives.negtest $OUT/layout/gds/$1.gds $1 $OUT/netlist/source/$1.spice $OUT/verification/$1/negative \
      > /dev/null 2>&1
  python3 -c "import json; r=json.load(open('$OUT/verification/$1/negative/negative.json')); \
print('  negative test:', 'PASS' if r['negative_test_passed'] else 'FAIL', '| removed', r['removed'], '| netgen', r['netgen'], \
'| klayout', r['klayout_lvs'])"
}

CELLS=("$@")
sel() { [ ${#CELLS[@]} -eq 0 ] && return 0; for c in "${CELLS[@]}"; do [ "$c" = "$1" ] && return 0; done; return 1; }

# Dummies (owner, 13 Dec: narrower dummies where they save space): every resistor array has one dummy per end drawn
# as a floating 0.2 um Poly2 line 0.7 um from the outer stripe (--dummy-w 0.2), not a device; strip cells get narrow
# sides (no tie bars). Was a full 1 um dummy stripe 0.4 um away, tied to vss.
# degeneration resistors of the unit cell: 6 units (input pad), 4 units (output pad); 150 kOhm in 4 stripes each,
# stripe 1 x 36.3 um as in docs/migration/g2-input-pad/DEVICES.md v2 and g2-output-pad/DEVICES.md
sel deg_r6 && gen deg_r6 deg_r --units 6 --l 36.3 --dummy-w 0.2 && neg deg_r6
sel deg_r4 && gen deg_r4 deg_r --units 4 --l 36.3 --dummy-w 0.2 && neg deg_r4
# the same with the bottom tap strip instead of the ring (P1), for the channel of l1-pmos-arrays' pmos_unit_array6 / 4.
# The names are historical: until 9 Dec the b pins dropped to the bottom edge (--ab); the owner (9 Dec) wants a and b
# on the top edge and the routing left to l2. One dummy per end (owner, 9 Dec), via pairs at every pin and track.
sel deg_r6_ab && gen deg_r6_ab deg_r --units 6 --l 36.3 --strip --dummy-w 0.2 && neg deg_r6_ab
sel deg_r4_ab && gen deg_r4_ab deg_r --units 4 --l 36.3 --strip --dummy-w 0.2 && neg deg_r4_ab
# deg_r6_ab narrowed for the input pad's free left column (37.25 um wide; coordinator for the owner, 13 Dec): dummies
# tied to the tap strip over themselves, tap strip and sides pulled in; same stripes, pattern, pins on the top edge
sel deg_r6_slim && gen deg_r6_slim deg_r --units 6 --l 36.3 --narrow --dummy-w 0.2 && neg deg_r6_slim
# one-sided blocks of 3 and 2 units for l1-pmos-arrays' pmos_unit_stack6 / 4 (a block above and one below the stack,
# pins facing it; the block above is this cell mirrored in y)
sel deg_r3 && gen deg_r3 deg_r --units 3 --l 36.3 --dummy-w 0.2 && neg deg_r3
sel deg_r2 && gen deg_r2 deg_r --units 2 --l 36.3 --dummy-w 0.2 && neg deg_r2
# MOS capacitors. Input pad load CLP / CLN: cap_nmos_06v0 10 x 10 (g2-input-pad DEVICES.md v4; was 15 x 15)
sel capl_pair && gen capl_pair moscap --kind n --w 10 --l 10 --caps voutp:vss,voutn:vss --strip && neg capl_pair
# Output pad Miller CMA (gate a, well pa) / CMB (gate pb, well b): cap_nmos_06v0_b 20 x 20 (g2-output-pad DEVICES.md)
sel capm_pair && gen capm_pair moscap --kind nb --w 20 --l 20 --caps a:pa,pb:b
# Slot replica bias (g2-slot DEVICES.md v1): bypass_rb XCBR (vref) 36 x 36 and XCBM (vcm) 24 x 24, outside the art;
# vcm_rb XCB 12 x 12 under the art. cap_nmos_06v0_b, well on vss
sel capb_vref && gen capb_vref moscap --kind nb --w 36 --l 36 --caps vref:vss --strip && neg capb_vref
sel capb_vcm && gen capb_vcm moscap --kind nb --w 24 --l 24 --caps vcm:vss --strip && neg capb_vcm
sel capb_cb && gen capb_cb moscap --kind nb --w 12 --l 12 --caps vcm:vss --strip && neg capb_cb
# Resistor pairs. Output pad: 2 kOhm in series with the Miller wells pa / pb (2 x 4 um, g2-output-pad DEVICES.md)
sel rser_pair && gen rser_pair rpair --w 2 --l 4 --res pa:pad_a,pb:pad_b --dummy-w 0.2
# Input pad: clamp gate ties RN (ng to DVSS) and RP (pg to DVDD), 1 x 5 um (g2-input-pad DEVICES.md v2)
sel rtie_pair && gen rtie_pair rpair --w 1 --l 5 --res ng:dvss,pg:dvdd --strip --dummy-w 0.2 && neg rtie_pair
# Bandgap (slot, under the art): PNP array 1 : 8, 3 x 3 common centroid of pnp_05p00x05p00 (IHP bg_pnp_c; October GF180
# ClassABBiasBG: Q1 m=1, Q2 m=8 of pnp_05p00x05p00)
sel pnp8 && gen pnp8 pnp_array --no-ring && neg pnp8
# Bandgap resistors of bg_core_pd and the vcm resistor RVCM (g2-slot DEVICES.md v3, 19:00 UTC): ppolyf_u_1k_6p0
# W 1 um, R1A 259 (ea-vss), R1B 235 (eb-vss), R0 24 (eb-e2), RC 75 um (vpg-vpc); RVCM 216 um (ivcm-vss), same segment.
# One unit stripe 1 x 7.90 um (8.32 kOhm): R1A 32, R1B 29, R0 3, RC 9, RVCM 27 stripes, the count set with the smallest
# ratio error over R1A / R1B / R0 / RVCM (all within 0.8 %; RC -3.4 %, compensation only). Odd chains end on the bottom
# edge: eb (R1B, R0), vpg; RVCM's vss end vssv. bg_res under the art, rvcm outside the box (DEVICES.md v3).
sel bg_res && gen bg_res bg_res --unit-l 7.90 --res R1A:ea:vssr:32,R1B:vssr:eb:29,R0:e2:eb:3,RC:vpc:vpg:9 --strip --dummy-w 0.2 && neg bg_res
sel rvcm && gen rvcm bg_res --unit-l 7.90 --res RVCM:ivcm:vssv:27 --dummy-w 0.2 && neg rvcm
exit 0
