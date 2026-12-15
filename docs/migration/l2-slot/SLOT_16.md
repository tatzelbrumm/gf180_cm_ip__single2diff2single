# slot_16 (session l2-slot): assembled, routed, checked

## vdd_5v0 Metal5 connection 20 um wide (14 Dec 2026, Tim's request; owner: "Redo Tim's way")

Tim: "When including the metal5 area inside the harness core, your metal5 connection to the power supply now exceeds
the 30 x 30 um maximum area without slotting. Can you please move the bottom edge of that connection up so that all of
the wire is 20um wide?" This replaces the 3 um gap of the MSLOT5.1 fix below (24c56c7b).

- **Geometry** (`scripts/l2_slot/plan_r.py`, Metal5 81/0, slot coordinates): pin bar x 1246 .. 1274.25, y 332.985 ..
  352.985 (20 um, the top 20 um of the wrapper's pin); riser x 1246 .. 1266 from y 332.985 up into the trunk (y 378.5 ..
  398). Before: riser x 1246 .. 1263 and pin pad x 1266 .. 1274.25 from y 251.145, bridges across the gap.
- **The wrapper pin**: the frame's vdd_5v0 Metal5 pin is x 1269.94 .. 1274.25, y 251.145 .. 352.985. The slot now draws
  only its top 20 um (`plan_r.M5_PIN_Y`), so no part of the connection is narrower or wider than 20 um. In the chip the
  frame's own Metal5 covers the pin from x 1271.94 east (run-14 frame cut). Label vdd_5v0 at (1273.095, 342.985): on the
  bar, inside the wrapper's pin box; the LVS port check finds it (ports True, joined none).
- **XOR against 35deb5ff**: Metal5 only, inside x 1246 .. 1274.25, y 251.145 .. 342 (2099 um2 removed, 27 um2 added
  where the gap was). Routing unchanged (routed GDS geometry XOR 0; no Via4 / Metal4 in x 1240 .. 1274.27, y 240 .. 400).
- **In context** (`mslot_context.py`, run-14 frame cut): MSLOT none.
- **Against the coordinator's interim patch** (`patch_vdd5_m5_tim.py` on d5da800, md5 b4e548f2, `migration` 5372ff9f,
  gf180_cm_slot16 main 197fb68): XOR 0 on every layer, all 4282 labels equal (layer, text, position), same 107 cells
  and 35 top instances. The bytes differ (other writer), the layout is the same.
- **Checks** (`slot_16.gds` md5 9b79433c): KLayout DRC 0, LVS match (ports, joined none), negative fails, Magic DRC 0,
  netgen match, LU.3 12.78 / LU.4 14.02 um, LU.7 7.6 / 7.5 % (report identical), art window / papst / pad rails /
  harness strips clean, strip probe match. Clean-worktree rebuild of 8e24d450 (prims fetch, route, supplies)
  byte-identical (9b79433c). rcx 3144 X, 11525 R, 14816 C; pex 9219 C (unchanged). Package (`make_package.sh`):
  MAKE_PACKAGE ok, view LVS PASS on both pads, interface DRC 0 design-rule items (27 fill / density).

## MSLOT5.1 fix (13 Dec 2026, owner's go via the coordinator; harness run 14; replaced 14 Dec, section above)

The chip's final DRC (harness run 14: Tim's main cce0874 with gf180_cm_slot16 main d5da800, slot md5 7ca0de4a) had
one item inside slot 16, MSLOT5.1: the slot's vdd_5v0 Metal5 riser + pin pad (x 1246 .. 1274.25, 28.25 um) merged with
the frame's solid Metal5 beyond the slot edge (to slot x 1290.86) into a 44.86 x 101.84 um plate without slots.

- **Fix** (`scripts/l2_slot/plan_r.py`): a 3 um gap in the riser, x 1263 .. 1266, y 262 .. 342. East of it, pad +
  frame are 24.86 um wide, west of it the riser is 17 um. The bridges below (10.9 um) and above (from y 342, full width
  above the pad) keep the pin's connection to the trunk. Metal5 only, so the routing is unchanged.
- **In context** (`scripts/l2_slot/mslot_context.py`): the frame's Metal5 / Via4 / Metal4 around slot 16, cut from the
  run-14 GDS, beside the slot; KLayout DRC `decks=mslot`. Before: MSLOT5.1 1 item (1246 .. 1290.86 x 251.145 ..
  352.985, the run-14 item). After: none (`verification/layout/mslot_context/slot16_ctx_mslot.lyrdb`).
- **Checks** (commit 8d67bc97, md5 1c2fb82b): KLayout DRC 0, LVS match, negative fails, Magic DRC 0, netgen match,
  LU.3 12.78 / LU.4 14.02 um, LU.7 7.6 / 7.5 %, art / papst / rails / strips clean, strip probe match; clean rebuild
  byte-identical; rcx 3144 X, 11525 R, 14816 C; package MAKE_PACKAGE ok, view LVS PASS on both pads, interface DRC 0
  design-rule items (27 fill / density).

## Final pass (13 Dec 2026, owner's decisions ~09:38 UTC: band S option (a), combined NMOS array OK)

Commit 912c4d91 (`claude/l2-slot`), `macros/slot_16/layout/slot_16.gds`, md5 7ca0de4a; renders
`render/slot_16_final_routed.png`, `render/slot_16_final_west.png`.

| block | source |
| --- | --- |
| `bias_dist_pd` (202.3 x 93.8 um) | this session f6df593a on g2-slot 2ccae785 (all dummies on the sheet): l1-pmos-arrays' `bd_rxh0/h1/e_pmos` (537fa1d4), l1-nmos-arrays' `bd_nmos` (d7110607), OA / BG mirrors (`bd_prims.py`), switches as simple cells without ring |
| `s16_switch_matrix` (272.3 x 162.8 um) at (379.4, 21.0) | l1-logic-macros 3c636399 (analog pins west, digital east, select lines and vdd5 / vss top-west) |
| band S | `scripts/l2_slot/band_s.py`: ibias0 / ibias1 / vbias / analog_bus0..3 from the east pins, north east of the art, west under the vdd_5v0 trunk, down the gap x 346.35 .. 366.95; 1.0 um Metal3 lines, vss Metal3 guards in every gap, vss Metal2 / Metal4 planes, guard-plane vias, Metal4 straps into the vss trunk. Router keep-out on Metal2 / Metal3: crossings go on Metal1 under the plane. ibias exits on Metal1 under the bus lines to Metal2 terminals beside bias_dist_pd; vbias / bus ends below the band, the last ~20 um to the matrix's pins routed |

| check | result |
| --- | --- |
| KLayout DRC | 0 (first run: 10 x M2.1 / M2.2a at the ibias terminals and an ibias0 / ibias1 short: the 1 um terminal pads; now the router's 0.38 um node) |
| KLayout LVS | match, ports ok, joined none; negative test fails |
| Magic DRC / netgen | 0 / match |
| latch-up | LU.3 12.78 um, LU.4 14.02 um, LU.7 7.6 / 7.5 % |
| art window / papst / pad rails / harness strips / strip probe | clean / clean (nothing under the plate, PMNDMY over it) / clean / clean / match |
| determinism | route + supplies in a clean worktree at 912c4d91: byte-identical (7ca0de4a) |
| rcx / pex | 3144 devices, 11525 R, 14816 C / 9219 C |
| package (`make_package.sh`) | MAKE_PACKAGE ok; view LVS PASS on both pads; interface DRC 0 design-rule items (27 fill / density items) |

## Floorplan v2 (13 Dec 2026, owner's GO 07:00 UTC on sketch 27b4cefa)

Owner: "Keep the bias, reference voltage, and bias blocks close to the pads"; "the bias blocks could move further west,
as can bias_dist_pd"; "Papst can move further northeast, closer to" aloisius_art; papst_text "in its own area with
nothing under it". Sketch with the analog-line plan: `render/slot_plan_v2.png` (27b4cefa); placement:
`render/slot_v2_placement.png` (f4b13563, `scripts/l2_slot/place_v2.py`); routed: `render/slot_16_v2_routed.png`,
`render/slot_16_v2_west.png`.

| inst | cell | lower left (um) | note |
| --- | --- | --- | --- |
| XOA | `oa_core_pd` (R270) | 4.2, 168.0 | between the pad strips, ports north |
| XBG | `bg_core_pd` | 55.3, 175.0 | beside it, ports north |
| XCBR / XCBM | `bypass_cap_1296` / `_576` | 167.3 / 211.4, 172.2 | moved from beside pad_ref_rb |
| XD | `bias_dist_pd` (receivers absorbed, 205.8 x 106.4) | 140.0, 250.6 | east of the input strip, ports bottom |
| XR | `pad_ref_rb` | 8.4, 338.8 | unchanged |
| XSM | `s16_switch_matrix` (dba6c16b) | 372.4, 21.0 | 26.6 um east of XD (gap for the analog band S) |
| XIS / XID | `std_inv_2` | 249.9 / 256.9, 39.9 | east of the output strip |
| papst_text | artwork (Metal5) | 539.7, 334.6 | plate 536.6 .. 997.95 x 331.6 .. 374.95, vss_5v0 by a vertical strap to the vss trunk; PMNDMY over the plate; router keep-out |
| aloisius_art | artwork | 1003.9, 164.1 | unchanged |

- **Supplies:** every tap on a Metal4 strap to the Metal5 spines (x 290 .. 325); the matrix's top vdd5 / vss pads
  strapped west to the spines (`SM_TOP_STRAP`), so nothing crosses the papst plate.
- **Analog band S** (shielded ibias0 / ibias1 / vbias / analog_bus0..3) is not in this pass: with the matrix's bus pins on
  its east edge the bus lines must go south and would cross an ibias band at the harness pins (pin order vbias, ibias0,
  ibias1, bus3 .. bus0). It comes with l1-logic-macros' cleaned-up matrix (bus / vbias pins at its bottom-west corner).
- **Routing:** attempt 0 left en_d2s_b and vpg_bg (pin access), attempt 1 routed everything.

**Checks** (commit 531e8834, `slot_16.gds` md5 984e4e9a):

| check | result |
| --- | --- |
| KLayout DRC | 0 (the first run had DE.3 x 6 from an NDMY box over the whole plate; NDMY now as in papst_text) |
| KLayout LVS | match, ports ok, joined none; negative test fails |
| Magic DRC / netgen | 0 / match |
| latch-up (`verification/layout/lu/slot_16_lu.md`) | LU.3 12.78 um, LU.4 14.02 um, LU.7 7.7 / 7.6 % |
| art window / papst / pad rails / harness strips / strip probe | clean / clean / clean / clean / match |
| rcx / pex (`scripts/l2_slot/rcx_slot16.py --source`) | 3205 devices, 12362 R, 17998 C / 11854 C (`netlist/rcx/`, `netlist/pex/`) |
| determinism | route + supplies rerun in a clean worktree at 531e8834: byte-identical (md5 984e4e9a), XOR 0 |
| package (`scripts/harness/make_package.sh`, f49be722) | MAKE_PACKAGE ok; view LVS PASS on both pads; interface DRC 0 design-rule items (46 fill / density items) |

**Next:** `bias_dist_pd` from l1 arrays (l1-pmos-arrays' `bd_rxh0/h1/e_pmos`, 3fec6251; built and checked at
1648bc01, not yet in the slot); l1-nmos-arrays' combined MN1 / MN2 array (awaiting the owner); band S with
l1-logic-macros' cleaned-up matrix.

## Slot pass with the switch matrix (13 Dec 2026, owner's option B "go for the new block", 03:50 UTC)

The deliverable is the slot with `s16_switch_matrix` only (owner, 03:55 UTC: the package with the old `s16_ctrl`,
923c8f10, is not to be used). Sheets: g2-slot 169c15ca (slot sheet taken by path; `s16_switch_matrix` netlisted from its
.sch by `scripts/l2_slot/sm_sheet.py` into `macros/slot_16/netlist/lvs/s16_switch_matrix_sheet.spice`).

| inst | cell | source | size (um) | lower left (um) |
| --- | --- | --- | --- | --- |
| XSM (sheet XC) | `s16_switch_matrix` | l1-logic-macros dba6c16b (ACCEPTANCE bb20468f) | 578.2 x 210.14 | 384.3, 21.0 |
| XD | `bias_dist_pd` | this session, common-centroid arrays (f4a04a26) | 198.8 x 92.4 | 392.0, 245.0 |
| XRX0 / XRX1 / XRXE | `s16_bias_rx` | this session (603cf34e); inside the matrix on the sheet, beside it here | 23.8 x 65.8 | 602 / 651 / 700, 245.0 |
| XIS / XID | `std_inv_2` | glue cell (the pads' en_3v3_b) | 4.2 x 4.8 | 364.0 / 371.0, 66.5 |
| others | as in the pass below | | | |

- **Switch matrix:** decoder, 17 xgates, pull-downs, bus resistors. Its harness pins are on its east edge in the wrapper's
  order, its select lines on its top edge under bias_dist_pd, its analog pins on its west edge. Supplies: vdd3 pad
  bottom, vdd5 / vss pads top. Each pad has a Metal4 strap to its Metal5 trunk, with Via3 on the pad only.
- **bias_dist_pd:** four cascoded legs per output, one-hot by cascode gate (owner, 04:10). Common centroid (owner,
  04:45): one `rot_mirror` of l1-pmos-arrays' generator per gate line, pinned 52fd4122 (`scripts/l2_slot/bd_prims.py`):

  | gate line | legs x units |
  | --- | --- |
  | OA | 5 x 20 |
  | BG | 5 x 4 |
  | EXT | 4 x 4 |
  | H1 / H0 | 2 x 4 each |

  The arrays are point-symmetric with end dummies. The irb / ivcm cascodes of each source sit on one gate line. Single
  cascodes, TN / TP / PU and PS are simple cells.
- **s16_bias_rx:** MPR as a matched 2-slot array, MN1 / MN2 on one NMOS gate line, both with end dummies.
- **Aloisius art window** (owner, 04:55 UTC): lower left (1000.0, 160.0), 145 x 215 um. It is kept free on every layer
  (router keep-out, no supply metal; `art_window_check`). The harness fan-in runs below it. With the frame's
  `aloisius_art` placed upright at (1003.8, 164.1) a copy has KLayout DRC 0. The art goes in at the end (owner, 3 Dec).
- **Harness fan-in:** 37 landings, each on a grid row of its own.

**Routing:** first attempt.

**Checks** (`macros/slot_16/verification/layout/RESULTS.json`):
- KLayout DRC: **0**.
- LVS: **match**; ports ok.
- Negative test: **fails as it must**.
- Pad rails and harness strips: **clean**.
- Art window: **empty**.
- Strip probe: **LVS match**; 9 + 7 labels on their own nets.
- Magic DRC: **0**.
- netgen: **match**.
- Latch-up: LU.3 / LU.4 **ok**; LU.7 no region below 3 %.

**rcx / pex:** 3229 devices; rcx 12012 R and 17567 C (from the candidate 1ee7acbc, `--source`).

Rerun:

    python3 scripts/l2_slot/p3prims.py fetch; python3 scripts/l2_slot/bd_prims.py fetch
    python3 scripts/l2_slot/p3slotroute.py . route; python3 scripts/l2_slot/p3slotroute.py . supplies
    python3 scripts/l2_slot/p3slotroute.py . check
    python3 scripts/l2_slot/rcx_slot16.py macros/slot_16/layout/slot_16.gds --source "<repo> @ <commit> <path>"
    (blocks: python3 scripts/l2_slot/bd_prims.py; python3 scripts/l2_slot/bd_prims.py nmos rx_mn;
     python3 scripts/l2_slot/p3block.py . bias_dist_pd all; python3 scripts/l2_slot/p3block.py . s16_bias_rx all)

## Slot pass of 13 Dec 2026 (owner's go 03:10 UTC, via the coordinator)

Layout `macros/slot_16/layout/slot_16.gds` (1274.27 x 412.71 um, top cell `slot_16`), against the sheet
`macros/slot_16/netlist/source/slot_16.spice` of migration b0e1c0e8 (merged). Built by:
- `scripts/l2_slot/p3slotroute.py . route`: router of the blocks, Metal1 to Metal3;
- `p3slotroute.py . supplies`: the task R supply network (Metal4 / Metal5).

Placement is in `p3slot.PLACE`, the strip lengths in `plan_r.STRIP_L`. The blocks are the checked ones on migration
dc058d3c.

| inst | cell | outline (um) | lower left (um) | orientation |
| --- | --- | --- | --- | --- |
| XS2D | `s2d_slot` (this session, aa0fea0f: task R east interface) | 120.985 x 75 | 0, 257.355 | R0 |
| XD2S | `d2s_slot` (l2-output-pad 0a6e1678) | 240 x 75 | 0, 87.355 | R0 |
| XC | `s16_ctrl` (old; the decoder's fallback) | 121.8 x 56.58 | 16.8, 16.8 | MY |
| XPD | `l2s_pd` | 7.24 x 7.53 | 142.1, 63.0 | R0 |
| XBG | `bg_core_pd` | 106.6 x 41.87 | 252.7, 21.0 | R0 (sheet; was MX) |
| XOA | `oa_core_pd` | 56.92 x 45.55 | 104.3, 168.0 | R0 |
| XD | `bias_dist_pd` | 162.34 x 31.3 | 165.9, 195.3 | R0 |
| XR | `pad_ref_rb` | 71.10 x 46.41 | 8.4, 338.8 | R0 |
| XCBR | `bypass_cap_1296` (vref_rb) | 39.76 x 39.06 | 84.0, 338.8 | R0 |
| XCBM | `bypass_cap_576` (vcm_rb) | 27.76 x 27.06 | 128.1, 338.8 | R0 |
| XDO, XRB | `l2s_do`, `l2s_rbus` | | east edge, unchanged | |

- **oa_core_pd / bias_dist_pd: no abutment (P1 joint dropped).** The stretto oa_core_pd's mirror rows sit 12.29 um
  below bias_dist_pd's, and its width (56.92 um) is off the 0.7 um grid, so abutting would put bias_dist_pd off the
  routing grid in x and y. Both blocks pass DRC and latch-up alone; they stand 4.68 um apart.
- **The input strip `s2d_slot`** now meets the slot at the task R interface (east pins and supply landings as agreed
  on 8 Dec), and keeps its Metal3 / Via2 off the harness wrapper's Metal3 strip over s16_an[0] and its Metal1 off the
  pad rail. Its west pins carry the top-level labels s16_an_0_{vbp, outn, outp, y, x, vref, yc, xc, vcm}, the input
  pad cell's core-edge pins (pad75, 8f87b826).
- **Bypass caps:** the sheet's `bypass_cap area=1296 / 576` are the cells of `scripts/l2_slot/bypass_cap.py`
  (2 x 36 x 18 / 2 x 24 x 12 um). Plates north, routed to vref_rb / vcm_rb; their vss is tapped below them.
- **Decoder reservation** (l1-logic-macros' s16_sm_decoder with its level shifters, any metal): box x 384.3 .. 864.3,
  y 21.0 .. 171.0 (480 x 150 um, may grow east to x 1180). Its 5 V outputs on the bottom edge face the bottom corridor;
  its 3.3 V pins on the top edge get a channel east to the harness digital pins. No supply trunk crosses it.
- **Decoder delivered and accepted, but not integrated** (l1-logic-macros 9f3acbe4, 469.0 x 90.64 um, ACCEPTANCE f265fffd
  on migration).
  - **Trial fit:** `scripts/l2_slot/decoder_fit.py` puts it into a copy of the slot at (384.3, 21.0). The 20 cells it
    shares with the slot are identical. No slot shape lies inside it (only the 0/0 boundary). KLayout DRC of the copy: 0.
  - **Why not integrated:** its 67 outputs drive the new switch matrix (`s16_switch_matrix.sch`). That sheet is a
    functional draft: xgates for the bias selection, where the plan has cascoded branches; `s16_bias_rx` exists as a
    symbol only. No slot sheet instantiates it. With the decoder alone, the slot would match no reference.
  - **Status:** reported to the coordinator at 03:50 UTC as options A (deliver with the old `s16_ctrl`) and B (the
    switch matrix first). Until decided, the slot keeps the old `s16_ctrl`.

Routing: all 67 nets on the first attempt (140 s). Metal1 170, Metal2 8465, Metal3 197 um2. Supplies (Metal4 /
Metal5) as task R: trunks, spines, the strips' via stacks, taps.

Checks (`macros/slot_16/verification/layout/RESULTS.json`):
- KLayout DRC: **0**.
- KLayout LVS: **match**. Ports by `port_check`; the one joined pin is vss_3v3 = vss_5v0, the sheet's substrate
  join.
- Negative test: **fails as it must**.
- Pad rails: slot Metal1 within 0.23 um: **none**; the negative test fails.
- Harness strips: slot Metal3 / Via2 within 0.28 um: **none**.
- Strip probe (the strips inserted into a copy): **LVS match**. The labels' nets are unchanged; input pad 9 labels on
  9 nets, output pad 7 on 7.
- Magic DRC: **0**.
- netgen: **match**.
- Latch-up: **ok**.
- Determinism: route and supplies rerun in a clean worktree at 83691efc. Result: **byte-identical**, XOR 0.
- Pad edge and contacts (`scripts/l2_slot/stretto_pad.py checks <harness fork>`): **PASS**.
  - CONTACT CHECK PASS.
  - PDK CELLS SAME (16 common cells).
  - EDGE_SUMMARY gf180mcu_IOPadSingle2Diff ok.

Extraction: `macros/slot_16/netlist/rcx/slot_16.spice` (full RC) and `.../pex/slot_16.spice` (C), for the CACE
rcx view. Both are extracted from this candidate (header: provenance and md5 ffaca20e...).
- Devices: 1194.
- rcx: 4360 R and 4538 C.
- pex: 2552 C.
- 24 floating groups, each tied to 0 by 1 TOhm.

Command:

    python3 scripts/l2_slot/rcx_slot16.py macros/slot_16/layout/slot_16.gds --source "<repo> @ <commit> <path>"

Without `--source`, the script accepts only the delivered GDS (md5 check).

Rerun (the slot frame from tatzelbrumm/gf180_cm_slot16 @ 0033b25, `SLOT16_GDS`):

    python3 scripts/l2_slot/p3prims.py fetch
    python3 scripts/l2_slot/p3slotroute.py . route
    python3 scripts/l2_slot/p3slotroute.py . supplies
    python3 scripts/l2_slot/p3slotroute.py . check

## Phase 3 and task R (history)

Layout `macros/slot_16/layout/slot_16.gds` (1274.27 x 412.71 um, top cell `slot_16`), built by
`scripts/l2_slot/p3slotroute.py` from the phase 3 blocks (`BLOCKS.md`), the two pads' slot parts s2d_slot
(l2-input-pad e28c3c62) and d2s_slot (l2-output-pad 16c69ca0, option (c), 155 x 135 at (4.2, 2)), and the slot cells
(`l2s_pd`, `l2s_do`, `l2s_rbus`, b7ad4fa8), against the slot_16 sheet at f1699549 (migration; g2-slot's
XS2D and XD2S, the l2s_rbus dummies). Floorplan and its reasons: `SLOT_PLAN.md`, `p3slot.py`. Pre-checks of d2s_slot:
`p3d2s.py` (cell) and `p3d2s.py --plan` (everything up to routing), both PASS.

| inst | cell | lower left (um) | orientation |
| --- | --- | --- | --- |
| XC | `s16_ctrl` | 8.4, 150.5 | R0 |
| XR | `pad_ref_rb` | 179.2, 151.2 | R0 |
| XD | `bias_dist_pd` | 179.2, 101.5 | R0 |
| XOA | `oa_core_pd` | 179.2, 21 | R0 |
| XBG | `bg_core_pd` | 252.7, 21 | MX |
| XPD | `l2s_pd` | 128.8, 140 | R0 |
| XDO | `l2s_do` | 1225, 120 | R0 |
| XRB | `l2s_rbus` | 1199.6, 192 | R270 |
| XS2D | `s2d_slot` | 4.2, 225.4 | R0 |
| XD2S | `d2s_slot` | 4.2, 2 | R0 |

## Routing

Router of the blocks (`s16_core.py` glue mode, Metal1 to Metal3, 0.7 um grid) over the whole slot, A* limit raised to
4000000 expansions (the harness pins' nets detour through the bottom corridor). A keep-out over x 380 .. 1190 above
y 14 keeps the routing in a corridor along the bottom edge. Pad pins: Metal2 stubs x 0 .. 4.2 over the input pad's
seven core-edge pins (`p3_pad0`, abutting s2d_slot's west pins; vref 0 .. 2.8 into the lane) and over the output
pad's seven (`p3_pad1`, abutting d2s_slot's west pins en_hvd vfb vabp a vcn2 b vabn, slot y 136.355 .. 106.355,
named by the sheet nets s16_an_1_*); the east harness pins (0.58 um apart) through a staggered fan-in
(`p3_fane`). Routing metal: Metal1 153 um2, Metal2 6683 um2, Metal3 201 um2.

Supplies: every supply port of a block is routed (as its own net, e.g. `vdd_5v0~XR`) to a tap beside it (Metal3 pad,
four Via3, Metal4 pad); Metal4 drops (1 um) join the taps to Metal5 trunks along the top edge (vss_5v0 y 391 .. 399,
vdd_5v0 y 379 .. 387 with a riser to its pin) and the bottom edge (vdd_3v3 y 9 .. 17), and vss_3v3 (XDO's source)
by a short trunk to its pin (y 116 .. 124); Via4 columns where a drop meets its trunk. d2s_slot: vdd / vss taps
0.55 um above its north edge (x 143.15 / 152.05, east of l2s_pd and its drop), vdd3 just east of it under the
vdd_3v3 trunk's west end (159.85, 9.3). Different supplies' Metal4 stay
at least 0.3 um apart (checked when drawn). The owner allows supply routing above Metal3; the blocks use Metal1 to
Metal3 only.

### The harness strips over the west edge

The harness wrapper (`slot16_wrapper`, `chipalooza_frame`) draws one Metal3 strip per analog pin inside the slot's
west edge, each one net in the chip: `s16_an[0]` x 0.24 .. 4.24, y 272.695 .. 317.015 and `s16_an[1]` x 0.24 .. 4.24,
y 102.695 .. 147.015 (slot frame). Until 3 Dec the slot had Metal3 and Via2 there (router accesses to the input pad
stubs, the output pad's six pins on Metal3), so in the chip all seven input pad nets were one net, and all six output
pad nets another (found by h-harness's test build of 912d235b). Now the router treats both strips, from x 0 and
0.02 um larger each way, as fixed Metal3 (`s16_core.FIXED_M3`): grid nodes and every pin access keep the
Metal3 space to them, so the pad nets stay on Metal1 / Metal2 there and go up to Metal3 only east of x
4.52. The output pad's stubs and d2s_slot's west pins are Metal2; d2s_slot keeps its own Metal3 /
Via2 out of that zone (cell x < 0.32 above cell y 100.4; `p3d2s.py`).

Checked on every run (`strip_check`, `strip_probe`; `macros/slot_16/verification/layout/strip_probe/`):

- slot Metal3 and Via2 (flat) AND the strips grown by 0.28 um, and by 0.30 um: empty
- chip-level probe, the strips inserted into a copy of slot_16: KLayout LVS match; the labels' metal nets
  unchanged; the strips' nets carry no slot label; input pad: 7 labels on 7 nets; output pad: 7 labels on 7 nets

### The pads' Metal1 rails

Both pads carry a Metal1 rail along their core edge (cell `3LM_METAL_RAIL`, pad x -0.16 .. 75.16) that ends at slot
x 0.025 (input pad: slot y 257.195 .. 332.515; output pad: 87.195 .. 162.515). Harness run 11's full-chip DRC found a
slot Metal1 jumper at x 0.15 (router column x 0.35) 0.125 um from the input pad's rail (M1.2a, 0.23 um). The router
now treats both rails as fixed Metal1 (`RAILS` in `KEEPOUT`), so slot Metal1 stays at x >= 0.255 along them; `rail_check`
(slot Metal1 AND the rails grown by 0.23 um, and the rails' separation check against the slot Metal1):
clean; negative test (a Metal1 box at x 0.15 added to a copy)
fails as expected.

## Checks

| check | result |
| --- | --- |
| KLayout DRC (PDK deck, 743 rules) | 0 |
| KLayout LVS (compare) | match |
| ports (each reference port a layout pin) | ok (41 ports; joined pins vss_3v3,vss_5v0) |
| negative LVS (MPDV W doubled in the reference) | fails as expected |
| Magic DRC / netgen | 0 / match |
| pads' Metal1 rails: slot Metal1 within 0.23 um; negative test | none; fails as expected |
| harness strips: slot Metal3 / Via2 within 0.28 um; probe with the strips inserted | none; ok |
| pad stubs over the pad pins (x 0 .. 0.24, whole height): input pad; output pad | outn ok, outp ok, vref ok, vbp ok, vcm ok, x ok, y ok; en_hvd ok, vfb ok, vabp ok, a ok, vcn2 ok, b ok, vabn ok |

### Joined nets

One net each in the layout; the LVS reference (`RN` in `p3slotroute.py`, restricted by `rn_for` to the sheet's own
joins) names each group by its slot port:

| nets | joined by | layout labels on the net |
| --- | --- | --- |
| vcm = s16_an_0_vcm | the sheet's 0 V source Vsv0 | s16_an_0_vcm (input pad stub) |
| vref = s16_an_0_vref | Vsr0 | s16_an_0_vref (input pad stub) |
| bg5 = en5, bg5_b = en5_b | s16_ctrl's 0 V sources Vbg5, Vbg5b | none (inside the slot) |
| vss_3v3 = vss_5v0 | the substrate (XDO's source on vss_3v3 sits in the same p-substrate as every vss_5v0 tap; the harness joins the two grounds outside the slot too) | vss_3v3 **and** vss_5v0 (wrapper, Metal5) |

The output pad split removed the sheet's joins en_3v3 = s16_an_1_en_3v3, en_3v3_b = s16_an_1_en_3v3_b and
vcm = s16_an_1_vref: en_3v3 / en_3v3_b / vcm reach d2s_slot inside the slot, and the output pad's core-edge nets are
the seven s16_an_1_* above. The net in bold carries two wrapper labels, both kept (the harness's pin names). KLayout
names such a net "a,b", and the deck's own port check (`flag_missing_ports`) compares names one to one, so it fails
although the compare matches. The LVS above therefore runs the deck with `check_ports=false`, and `p3slotroute.port_check`
checks that every one of the reference's ports names a labelled net of the layout (either name of a joined net
counts).

d2s_slot's reference: l2-output-pad's own LVS source (`lvs_src/d2s_slot_sch_lvs.spice` at 16c69ca0, "Circuits match
uniquely" there) flattened to one subcircuit (`FLAT_PARTS`): its GDS is one flat cell, and the std_inv_2 / inv_2 /
tap_2 its hierarchy calls are layout cells in s16_ctrl too, so KLayout would keep them as subcircuits inside d2s_slot.

Port names: the reference uses the wrapper's `dig_out[k]` / `dig_in[k]` where the sheet writes `dig_outk` / `dig_ink`
(with the sheet's names the twelve identical dig_out pull-downs pair up arbitrarily).

Latch-up (`lu_check.py --per-well`, whole slot):

| region | rule | max distance to its tap (um; MV <= 15) | LU.7 tap contacts / gate area (>= 3 %) |
| --- | --- | --- | --- |
| n-well 1 (182.2, 43.6; 52.7 x 5.5 um) | LU.4 | 0.84 (ok) | 21.9 % (ok) |
| n-well 2 (182.2, 52.9; 25.9 x 23.8 um) | LU.4 | 9.80 (ok) | 8.1 % (ok) |
| n-well 3 (182.2, 105.9; 93.8 x 23.8 um) | LU.4 | 9.80 (ok) | 4.5 % (ok) |
| n-well 6 (184.2, 209.0; 12.0 x 20.3 um) | LU.4 | 4.99 (ok) | 6.2 % (ok) |
| n-well 7 (207.1, 225.4; 3.1 x 2.6 um) | LU.4 | 1.52 (ok) | 19.4 % (ok) |
| n-well 8 (254.3, 223.8; 5.2 x 12.6 um) | LU.4 | 1.84 (ok) | 15.5 % (ok) |
| n-well 9 (261.3, 223.8; 5.2 x 12.6 um) | LU.4 | 1.84 (ok) | 15.5 % (ok) |
| n-well 11 (235.5, 224.4; 15.0 x 20.3 um) | LU.4 | 6.99 (ok) | 4.1 % (ok) |
| n-well 12 (61.8, 198.7; 3.1 x 4.2 um) | LU.4 | 2.62 (ok) | 24.2 % (ok) |
| n-well 13 (91.2, 198.7; 3.1 x 4.2 um) | LU.4 | 2.62 (ok) | 24.2 % (ok) |
| n-well 14 (120.6, 198.7; 3.1 x 4.2 um) | LU.4 | 2.62 (ok) | 24.2 % (ok) |
| n-well 15 (136.1, 201.4; 26.1 x 4.3 um) | LU.4 | 4.14 (ok) | 11.5 % (ok) |
| n-well 16 (20.1, 199.9; 8.9 x 8.0 um) | LU.4 | 3.01 (ok) | 32.7 % (ok) |
| n-well 17 (49.5, 199.9; 8.9 x 8.0 um) | LU.4 | 3.01 (ok) | 32.7 % (ok) |
| n-well 18 (78.9, 199.9; 8.9 x 8.0 um) | LU.4 | 3.01 (ok) | 32.7 % (ok) |
| n-well 19 (108.3, 199.9; 8.9 x 8.0 um) | LU.4 | 3.01 (ok) | 32.7 % (ok) |
| n-well 20 (136.1, 193.6; 26.1 x 4.3 um) | LU.4 | 4.14 (ok) | 10.9 % (ok) |
| n-well 21 (12.2, 199.6; 4.2 x 2.6 um) | LU.4 | 2.46 (ok) | 18.8 % (ok) |
| n-well 22 (41.6, 199.6; 4.2 x 2.6 um) | LU.4 | 2.46 (ok) | 18.8 % (ok) |
| n-well 23 (71.0, 199.6; 4.2 x 2.6 um) | LU.4 | 2.46 (ok) | 18.8 % (ok) |
| n-well 24 (100.4, 199.6; 4.2 x 2.6 um) | LU.4 | 2.46 (ok) | 18.8 % (ok) |
| n-well 25 (32.4, 198.7; 3.1 x 4.2 um) | LU.4 | 2.62 (ok) | 24.2 % (ok) |
| n-well 26 (97.7, 232.2; 5.2 x 12.6 um) | LU.4 | 1.84 (ok) | 15.5 % (ok) |
| n-well 27 (104.6, 232.2; 5.2 x 12.6 um) | LU.4 | 1.84 (ok) | 15.5 % (ok) |
| n-well 28 (92.2, 246.5; 20.8 x 20.3 um) | LU.4 | 8.93 (ok) | 4.0 % (ok) |
| n-well 29 (52.1, 283.8; 24.8 x 20.3 um) | LU.4 | 9.53 (ok) | 3.8 % (ok) |
| n-well 30 (57.1, 311.6; 15.7 x 5.2 um) | LU.4 | 2.10 (ok) | 27.0 % (ok) |
| n-well 31 (38.1, 308.8; 13.7 x 13.9 um) | LU.4 | 5.32 (ok) | 8.4 % (ok) |
| n-well 32 (92.2, 316.8; 20.8 x 20.3 um) | LU.4 | 8.93 (ok) | 4.0 % (ok) |
| n-well 33 (9.1, 325.8; 42.3 x 22.4 um) | LU.4 | 9.64 (ok) | 3.2 % (ok) |
| n-well 34 (97.7, 338.8; 5.2 x 12.6 um) | LU.4 | 1.84 (ok) | 15.5 % (ok) |
| n-well 35 (104.6, 338.8; 5.2 x 12.6 um) | LU.4 | 1.84 (ok) | 15.5 % (ok) |
| n-well 36 (9.1, 352.2; 53.5 x 4.2 um) | LU.4 | 1.24 (ok) | 21.7 % (ok) |
| n-well 37 (99.6, 159.7; 3.1 x 4.2 um) | LU.4 | 2.62 (ok) | 24.2 % (ok) |
| n-well 38 (129.0, 159.7; 3.1 x 4.2 um) | LU.4 | 2.62 (ok) | 24.2 % (ok) |
| n-well 39 (158.4, 159.7; 3.1 x 4.2 um) | LU.4 | 2.62 (ok) | 24.2 % (ok) |
| n-well 40 (10.2, 163.3; 3.1 x 4.6 um) | LU.4 | 0.80 (ok) | 106.5 % (ok) |
| n-well 41 (20.1, 163.3; 3.1 x 4.6 um) | LU.4 | 0.80 (ok) | 106.5 % (ok) |
| n-well 42 (30.0, 163.3; 3.1 x 4.6 um) | LU.4 | 0.80 (ok) | 106.5 % (ok) |
| n-well 43 (40.0, 163.3; 3.1 x 4.6 um) | LU.4 | 0.80 (ok) | 106.5 % (ok) |
| n-well 44 (10.2, 169.3; 3.1 x 4.6 um) | LU.4 | 0.80 (ok) | 106.5 % (ok) |
| n-well 45 (20.1, 169.3; 3.1 x 4.6 um) | LU.4 | 0.80 (ok) | 106.5 % (ok) |
| n-well 46 (30.0, 169.3; 3.1 x 4.6 um) | LU.4 | 0.80 (ok) | 106.5 % (ok) |
| n-well 47 (40.0, 169.3; 3.1 x 4.6 um) | LU.4 | 0.80 (ok) | 106.5 % (ok) |
| n-well 48 (148.5, 7.5; 5.2 x 12.6 um) | LU.4 | 1.84 (ok) | 15.5 % (ok) |
| n-well 49 (11.1, 10.8; 32.6 x 21.2 um) | LU.4 | 9.02 (ok) | 3.5 % (ok) |
| n-well 50 (122.2, 21.8; 34.7 x 20.3 um) | LU.4 | 9.53 (ok) | 2.9 % (< 3 %) |
| n-well 51 (127.7, 7.5; 5.2 x 12.6 um) | LU.4 | 1.84 (ok) | 15.5 % (ok) |
| n-well 52 (134.7, 7.5; 5.2 x 12.6 um) | LU.4 | 1.84 (ok) | 15.5 % (ok) |
| n-well 53 (38.7, 106.5; 7.5 x 4.2 um) | LU.4 | 1.24 (ok) | 48.4 % (ok) |
| n-well 54 (55.6, 92.4; 24.8 x 20.3 um) | LU.4 | 9.53 (ok) | 3.8 % (ok) |
| n-well 55 (83.2, 92.9; 22.8 x 20.3 um) | LU.4 | 9.36 (ok) | 3.6 % (ok) |
| n-well 56 (32.2, 104.6; 3.7 x 10.6 um) | LU.4 | 0.84 (ok) | 30.2 % (ok) |
| n-well 57 (11.1, 97.4; 18.6 x 18.9 um) | LU.4 | 8.20 (ok) | 3.8 % (ok) |
| n-well 58 (122.2, 96.0; 34.7 x 20.3 um) | LU.4 | 9.53 (ok) | 2.9 % (< 3 %) |
| n-well 59 (54.7, 119.7; 4.2 x 2.6 um) | LU.4 | 2.46 (ok) | 18.8 % (ok) |
| n-well 60 (60.2, 119.7; 4.2 x 2.6 um) | LU.4 | 2.46 (ok) | 18.8 % (ok) |
| n-well 61 (141.6, 7.5; 5.2 x 12.6 um) | LU.4 | 1.84 (ok) | 15.5 % (ok) |
| n-well 62 (127.7, 118.0; 5.2 x 12.6 um) | LU.4 | 1.84 (ok) | 15.5 % (ok) |
| n-well 63 (134.7, 118.0; 5.2 x 12.6 um) | LU.4 | 1.84 (ok) | 15.5 % (ok) |
| n-well 64 (141.6, 118.0; 5.2 x 12.6 um) | LU.4 | 1.84 (ok) | 15.5 % (ok) |
| n-well 65 (148.5, 118.0; 5.2 x 12.6 um) | LU.4 | 1.84 (ok) | 15.5 % (ok) |
| n-well 66 (10.2, 121.0; 11.5 x 14.9 um) | LU.4 | 4.62 (ok) | 44.8 % (ok) |
| n-well 67 (80.7, 117.0; 14.1 x 19.1 um) | LU.4 | 6.20 (ok) | 46.2 % (ok) |
| n-well 68 (30.4, 154.4; 3.1 x 4.2 um) | LU.4 | 2.62 (ok) | 24.2 % (ok) |
| n-well 69 (40.4, 154.4; 3.1 x 4.2 um) | LU.4 | 2.62 (ok) | 24.2 % (ok) |
| n-well 70 (10.2, 157.3; 3.1 x 4.6 um) | LU.4 | 0.80 (ok) | 106.5 % (ok) |
| n-well 71 (20.1, 157.3; 3.1 x 4.6 um) | LU.4 | 0.80 (ok) | 106.5 % (ok) |
| n-well 72 (57.9, 154.8; 8.9 x 8.0 um) | LU.4 | 3.01 (ok) | 32.7 % (ok) |
| n-well 73 (87.3, 154.8; 8.9 x 8.0 um) | LU.4 | 3.01 (ok) | 32.7 % (ok) |
| n-well 74 (116.7, 154.8; 8.9 x 8.0 um) | LU.4 | 3.01 (ok) | 32.7 % (ok) |
| n-well 75 (146.1, 154.8; 8.9 x 8.0 um) | LU.4 | 3.01 (ok) | 32.7 % (ok) |
| n-well 76 (50.0, 160.5; 4.2 x 2.6 um) | LU.4 | 2.46 (ok) | 18.8 % (ok) |
| n-well 77 (79.4, 160.5; 4.2 x 2.6 um) | LU.4 | 2.46 (ok) | 18.8 % (ok) |
| n-well 78 (108.8, 160.5; 4.2 x 2.6 um) | LU.4 | 2.46 (ok) | 18.8 % (ok) |
| n-well 79 (138.2, 160.5; 4.2 x 2.6 um) | LU.4 | 2.46 (ok) | 18.8 % (ok) |
| n-well 80 (70.2, 159.7; 3.1 x 4.2 um) | LU.4 | 2.62 (ok) | 24.2 % (ok) |
| n-well 81 (287.6, 26.6; 65.6 x 3.6 um) | LU.4 | 1.28 (ok) | 60.1 % (ok) |
| n-well 82 (347.0, 105.9; 4.6 x 8.1 um) | LU.4 | 6.52 (ok) | 5.6 % (ok) |
| n-well 83 (257.6, 38.7; 6.8 x 6.8 um) | LU.4 | 0.32 (ok) | - |
| n-well 84 (355.4, 113.3; 3.1 x 2.6 um) | LU.4 | 1.52 (ok) | 19.4 % (ok) |
| n-well 85 (266.3, 38.7; 6.8 x 6.8 um) | LU.4 | 0.32 (ok) | - |
| n-well 86 (275.0, 38.7; 6.8 x 6.8 um) | LU.4 | 0.32 (ok) | - |
| n-well 87 (355.4, 117.8; 3.1 x 2.6 um) | LU.4 | 1.52 (ok) | 19.4 % (ok) |
| n-well 88 (347.0, 115.8; 3.1 x 5.6 um) | LU.4 | 4.52 (ok) | 4.8 % (ok) |
| n-well 89 (362.1, 34.0; 3.1 x 2.6 um) | LU.4 | 1.52 (ok) | 19.4 % (ok) |
| n-well 90 (257.6, 47.4; 6.8 x 6.8 um) | LU.4 | 0.32 (ok) | - |
| n-well 91 (279.7, 105.9; 9.8 x 17.4 um) | LU.4 | 3.88 (ok) | 8.2 % (ok) |
| n-well 92 (347.0, 123.3; 3.1 x 5.6 um) | LU.4 | 4.52 (ok) | 4.8 % (ok) |
| n-well 93 (293.3, 105.9; 5.2 x 23.4 um) | LU.4 | 2.01 (ok) | 14.5 % (ok) |
| n-well 94 (266.3, 47.4; 6.8 x 6.8 um) | LU.4 | 0.32 (ok) | - |
| n-well 95 (302.4, 105.9; 40.9 x 24.4 um) | LU.4 | 9.80 (ok) | 5.8 % (ok) |
| n-well 96 (275.0, 47.4; 6.8 x 6.8 um) | LU.4 | 0.32 (ok) | - |
| n-well 97 (326.0, 34.0; 23.3 x 22.1 um) | LU.4 | 9.80 (ok) | 3.8 % (ok) |
| n-well 98 (353.0, 39.7; 5.2 x 16.5 um) | LU.4 | 2.01 (ok) | 16.1 % (ok) |
| n-well 99 (211.8, 52.9; 4.6 x 5.6 um) | LU.4 | 4.52 (ok) | 4.2 % (ok) |
| n-well 100 (211.8, 60.3; 3.1 x 3.6 um) | LU.4 | 2.52 (ok) | 9.7 % (ok) |
| n-well 101 (211.8, 65.8; 3.1 x 2.6 um) | LU.4 | 1.52 (ok) | 19.4 % (ok) |
| n-well 102 (211.8, 70.3; 3.1 x 2.6 um) | LU.4 | 1.52 (ok) | 19.4 % (ok) |
| n-well 103 (257.6, 30.0; 6.8 x 6.8 um) | LU.4 | 0.32 (ok) | - |
| n-well 104 (266.3, 30.0; 6.8 x 6.8 um) | LU.4 | 0.32 (ok) | - |
| n-well 105 (355.4, 105.9; 3.1 x 5.6 um) | LU.4 | 4.52 (ok) | 4.8 % (ok) |
| n-well 106 (275.0, 30.0; 6.8 x 6.8 um) | LU.4 | 0.32 (ok) | - |
| substrate | LU.3 | 12.78 (ok) | 10.6 % (ok) |

## Free area

Every shape on every layer grown by 1 um: 128979 um2 used, 396925 um2 free
(75.5 %). Largest free rectangles (disjoint):

| # | from, to (um) | size (um) | area (um2) |
| --- | --- | --- | --- |
| 1 | 380.5, 18.0 to 1189.5, 378.0 | 809.0 x 360.0 | 291240 |
| 2 | 0.0, 400.0 to 1274.5, 412.5 | 1274.5 x 12.5 | 15931 |
| 3 | 1193.0, 208.5 to 1258.0, 378.0 | 65.0 x 169.5 | 11018 |
| 4 | 291.0, 220.5 to 351.0, 378.0 | 60.0 x 157.5 | 9450 |
| 5 | 219.5, 246.5 to 270.5, 378.0 | 51.0 x 131.5 | 6706 |
| 6 | 159.5, 0.0 to 1274.5, 4.0 | 1115.0 x 4.0 | 4460 |

Rectangle 1 is free on every layer, Metal4 and Metal5 included (room for the art with its Metal4 shield).

## Rerun

The slot frame (wrapper pins) is read from tatzelbrumm/gf180_cm_slot16 @ 0033b25: set `SLOT16_GDS` to its
`final/gds/slot_16.gds` (default `/home/user/ext/gf180_cm_slot16/final/gds/slot_16.gds`, `slot_frame.SLOT16`).

    export SLOT16_GDS=<checkout of tatzelbrumm/gf180_cm_slot16 @ 0033b25>/final/gds/slot_16.gds
    python3 scripts/l2_slot/p3prims.py fetch
    python3 scripts/l2_slot/p3d2s.py --plan <sheets> scripts/l2_slot/.cache/p3/d2s_slot.gds scripts/l2_slot/.cache/p3/d2s_slot.net
    python3 scripts/l2_slot/p3slotroute.py <sheets: checkout of migration f1699549> route
    python3 scripts/l2_slot/p3slotroute.py <same> supplies
    python3 scripts/l2_slot/p3slotroute.py <same> check
    python3 scripts/l2_slot/p3slotroute.py <same> report
