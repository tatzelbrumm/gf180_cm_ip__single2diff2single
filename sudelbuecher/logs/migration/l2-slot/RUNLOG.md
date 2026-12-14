# RUNLOG l2-slot

Session `l2-slot` of the gf180mcuD migration (`docs/launch/L2_integration_TASK.md`, branch `migration`), design branch
`claude/l2-slot` of `tatzelbrumm/gf180_cm_ip__single2diff2single`. Times UTC.

## 2026-12-01 18:01 start

- Read `docs/launch/COMMON_RULES.md`, `docs/launch/L2_integration_TASK.md`, `CLAUDE.md`. Branch `claude/l2-slot` = `migration` @ `e77327e`.
- Container: `/foss/setup.log` showed `SRC_APT_FAILED`, `MAGIC_FAILED`, `NETGEN_FAILED`; ran `bash scripts/env/repair_setup.sh`
  (76 s): KLayout 0.30.12, Magic 8.3.706, netgen 1.5.332, CACE 2.11.0, `magic+PDK tech: ok` (`repair_setup_2026-12-01.log`).
- Read `tatzelbrumm/gf180_cm_slot16` @ `0033b25` (`final/gds/slot_16.gds`, read only): top `slot_16` 1274.27 x 412.71 um;
  `papst_text` at (232.0, 187.7), box to (687.25, 225.05), Metal5 (81/0) 12 shapes, `PMNDMY` 152/5, two `NDMY` 111/5;
  `aloisius_art` at (70.0, 103.2) to (207.3, 310.0), Metal1 to Metal5, COMP 6936 squares. Pad-side pins on Metal3 at
  x = 0 (output pad nets y 282..312, input pad nets y 117..142), harness pins on Metal3 at x = 1274 (y 150..206), supply
  pins on Metal5 at x = 1274 (`vdd_3v3` y 8.9..96.2, `vss_3v3` 113.4..143.4, `vdd_5v0` 251.1..353.0, `vss_5v0` 369.0..399.0).
- PDK DRC deck: Metal4 has width 0.28, space 0.28, space 0.30 to wide metal (> 10 um), area 0.1444, and only the
  whole-die coverage rule M4.4 (> 30 %); no maximum width and no local density rule (`rule_decks/metal.rb`,
  `density.rb`). A solid Metal4 shield is legal for the deck.
- Primitives pinned by commit (`scripts/l2_slot/prims.py`): PMOS `b801e2d` (l1-pmos-arrays), NMOS `2686c53`
  (l1-nmos-arrays), passives `a242703` (l1-passives). Outlines and labelled pins of all 24 slot primitives:
  `primitive_pins_2026-12-01.txt`.
- **Fit (measured from the outlines):** all slot cells meant for the box (OA core 6372, bandgap with bg_res and pnp8 6591,
  switches + start-ups 1475, replica cores 2794 um2) sum to 17232 um2 against 17003 um2 of the box: they do not fit
  even before routing.
- Extra cells made with the L1 generators (`scripts/l2_slot/extra_prims.py`): `l2s_su_oa` (MS1A/MS1B, 107.30 x 6.72),
  `l2s_su_bg` (MS1, 65.22 x 5.30), `l2s_tsn` (TSN, 5.64 x 7.53): KLayout DRC 0, KLayout LVS match each
  (`macros/s16_core/verification/prims/RESULTS.txt` on `claude/l2-slot`).
- Started a grid router (`scripts/l2_slot/router.py`).

## 2026-12-01 18:15 to 23:03 stopped

Usage limit; the worker restarted at 23:03. Coordinator's messages read at 23:03 (sent 18:01 to 18:09): floorplan split
accepted by the coordinator (under the art: OA core with its legs, replica tree / OTA / vref follower, replica switches;
outside: the whole bandgap with rvcm and the bypass capacitors, the control row, the long start-up cell); chat log
and RUNLOG to be pushed; every subcell with 6 V devices needs its own Dualgate (Magic). `migration` meanwhile
dropped the slot-side pad blocks (wide pads, 22:20), so no room is reserved for them.

## 2026-12-01 23:10 resumed

- This RUNLOG and the chat log export pushed (owner's request).

## 2026-12-01 23:10 to 23:30 s16_core built and checked

- Merged `migration` (wide pads; no slot-side pad blocks). Floorplan per the coordinator's split (bandgap outside).
- `scripts/l2_slot/s16_core.py`: 16 cells placed in the art box (10473 um2, 61.6 %), grid router (Metal1-3, pitch
  0.70 um, off-grid pin access by Via2 + Metal3 jog), 47 ground stacks Via1-Via3 to the Metal4 shield.
- First DRC: `MSLOT4.1` (unslotted metal wider than 30 um: the 37.35 um shield) and 6 x `M3.2a` (same-net notches
  at pin jogs). Fixes: shield as two strips (0.6 um gap); per-net closing of gaps below 0.3 um. Then 743 rules, 0.
- First LVS: mismatch, because one access per (cell, net) left `en1_b` / `en2_b` and `BB_s` unconnected (separate
  pins of a primitive on one block net); fixed to one access per pin. Then the MOS capacitor card format (`W= L=`).
  Then "Netlists match"; negative test (d0 / d1 labels swapped) fails as it should.
- Magic DRC COUNT 0; Magic + netgen on the hierarchy "Circuits match uniquely", all MOS extracted as 6 V devices.
- Pushed `cb12b00` (FLOORPLAN.md), `8713a7a`; reported to the coordinator.

## 2026-12-01 23:30 to 2026-12-02 04:05 paused (user stopped the session; resumed at the user's word "Go!")

## 2026-12-02 04:05 steps 1 to 3 of the coordinator's order

- Layout moved to `macros/s16_core/layout/klayout/` (rebuild XOR 0). BACKANNOTATION.md written.
- kpex 2.5D CC extraction, 42 s (`s16_core_kpex_2026-12-02.log`; its internal LVS runs without combine and says "don't
  match", irrelevant to the extracted netlist). Typical deck `scripts/l2_slot/tb_s16_core.py`: extracted = reference
  at DC; start-up t90 1.48 vs 1.10 us (OA, 3.0 V). Pushed `f7db94e`; acceptance commands sent to the coordinator.
- Tried to delete the kpex work folder (`rm -rf .../pex/kpex/*`): refused by the safety check; git-ignored instead.

## 2026-12-02 04:20 to 04:40 steps 4 to 6

- `l2s_su_bg` regenerated as MS1 2 x 0.36 / 30 (v4); `l2s_rvcm` with 26 stripes (l1-passives' generator; first LVS
  failed on my hand-written reference without the dummy stripes; then the generator's own netlist as R cards: match).
- Builder generalised (optional shield, top-edge ports). `s16_bg` (238 x 52 um): first LVS mismatch, the ground pins
  `vssr` / `vssv` were one terminal with the ring; per-pin terminals: DRC 0, KLayout LVS match, Magic 0, netgen match.
- `slot16_top.py`: art file + `s16_analog` (both blocks + channel). First channel route failed for `ivcm` (276 um
  span inside the bundle): longest net first, then routed. Slot DRC: 2 x M3.2a at the `bg5_b` stub (not an obstacle
  for the channel); fixed. Then 743 rules 0 (the art file alone: 0); full deck: die coverage only (DCF.1a 5 vs 1).
- Box check: first run printed Metal4 0 (regions lost their layout when the reading function returned); fixed: PASS.
- `s16_analog` LVS: the deck merges the two blocks' grounds through the p-substrate; reference ties them; match.
- SUMMARY.md pushed (`claude/l2-slot`); acceptance commands of steps 4-5 sent to the coordinator.

## 2026-12-02 04:30 to 04:42 coordinator's items 1 and 2 (supplies, pad nets, bus resistors)

- Supply I(vdd) split by block (`idd_split.py`) sent to the coordinator (replica-bias function 31..34 uA, typical).
- Item 1: Metal4 spine east of the box joined to both shield strips (MSLOT4.1 still clean: spine 10.75 um wide);
  s16_bg's vss via Metal3 / Via3 / Metal4 bar to it; Metal5 straps from the wrapper's supply pins. Slot-level LVS
  first "don't match": hierarchical compare drops a subcell's pins that connect to nothing outside it; a flat
  reference (slot_16 with all devices, wrapper's 63 pins) matches.
- Item 2: input pad pins re-pinned (positions from h-harness's LEF and summary, slot y = 332.37 - pad x); iout1 / iout2
  routed at slot level (grid 1017 x 340 x 3, 2.7 s); RB0..RB3 cell `l2s_rbus` placed and joined to the bus pins.
  DRC: 8 x metal3_OFFGRID from two wrapper pin centres off the 5 nm grid (201.4075, 194.6225); snapped. Then DRC 0,
  box check PASS, slot LVS match. Pushed `a025d5c`, `19616e5`.

## 2026-12-02 04:43 to 04:50 items 4 and 5; control row blocked

- Control row: g2-slot's `s16_mode` decoder is behavioural (B-sources); no gate-level netlist of glue cells exists, and
  the shifter choice (`sw_lvl_shift` not cleared, `ls_up_fs` not on `migration`) is open. Asked the coordinator (04:44).
- Item 4: `capb_vref`, `capb_vcm` placed below the box's west part, rings strapped to the shield (Metal4). First DRC:
  off-grid stacks (heights at 30 % / 60 % of the cell); snapped to 5 nm. Then DRC 0, box PASS, slot LVS match.
- Item 5: `s16_bg` extracted (kpex, 13 s). `tb_corners.py`: 120 joint-corner runs per netlist set in 13 s (4 threads);
  extracted = reference within 0.002 uA / 0.2 mV. Pushed `0374e3f`, `d568928`; reported to the coordinator.

## 2026-12-02 04:47 to 05:00 coordinator's 04:41 fixes; control-row inputs; mismatch

- `prims.py fetch` now also unpacks the L1 generator sources (`git archive` of the pinned commits into
  `.cache/src_pmos`, `src_nmos`, `src_pass`). Fresh-clone test (local clone + fetch of the remote refs): fetch,
  `extra_prims.py` -> 6 cells DRC 0 / LVS match, XOR 0 against the committed GDS.
- `l2s_rbus` ring tied to `vss_5v0` in metal: Via1..Via3 stacks at slot (1210 / 1230, 206.6), Metal4 up to the
  Metal5 strap (Via4 at y 378). slot_16 DRC 743 rules 0, box PASS, slot LVS match; `s16_analog` LVS match; full deck
  die coverage only (DCF.1a 7 vs 1). Pushed `02a7e80`.
- Control row: listed the cells / pins needed from l1-logic-macros f0f2940 for the coordinator (std_inv_2 6,
  std_nand2_2 8, std_nor2_2 7, ls_up_fs 4, hv_inv_1 2, analog_switch_small 10); offered a 21-gate `s16_mode`
  (boolean check against g2-slot's behavioural decoder: 2304 / 2304 equal). Flag: analog_switch_small's own shifter
  latches with vdd_3v3 off. Free area east of `s16_bg` (x 700..1190, y 5..120) next to dig_in (east edge, Metal3,
  y 158..173), vdd_3v3 (Metal5, y 73.4), vss_3v3 (y 128.4). Coordinator: g2-slot delivers the decoder; ls_up_fs ships.
- Mismatch MC (`tb_mc.py`, 200 seeds per mode, typical, 27 C, 3.3 V; 400 runs in seconds): extracted = reference within
  the statistics (OA iout1 sigma 9.48 / 9.51 %, bandgap 1.77 / 1.82 %, legs 0.64..0.70 %, vcm_rb 19.4 / 20.1 mV),
  and g2-slot's schematic numbers. Pushed `0ada24c`.

## 2026-12-02 05:00 to 05:12 control row, west part; supply over corners

- Builder (`s16_core.py`) got a glue mode for the control blocks: orientation, bounding-box outlines, top-level pins
  only, pins on Metal1 / Metal2 / Metal3 with exact checks against the cells' metal and vias, ports on any edge, nets
  `_*` skipped. Off for s16_core / s16_bg: both rebuild XOR 0. First s16_bg rebuild differed (XOR 110): the port
  centroid for a top-edge port had always used y = 0; kept that for the old blocks.
- Glue cells pinned in `prims.py` (l1-logic-macros f0f2940; to be re-pinned to the migration merge).
- `s16_sw` (T1..T10 analog_switch_small, H1 / H2 hv_inv_1), 290 x 56 um: routed first attempt (22 s). DRC: V2.1 / V2.2a
  where a router via sat 0.14 um from an off-grid access via of the same net -> keep the access via; LVS first "don't
  match": `flatten()` took a diode card's model name for a net (Avalon diode_2) -> fixed. Then DRC 743 rules 0, LVS
  match. Pushed `2704d4f`.
- Coordinator's request: `idd_split.py corners` (120 joint corners, 7.5 s): replica function 24.1..45.7 uA, above 35 uA
  at ff and hot corners; split deck's I(vdd) = extracted runs within 0.145 uA. Sent; pushed `f01c531`.

## 2026-12-02 05:09 to 06:32 control row from g2-slot's netlist

- g2-slot d3d0896: s16_ctrl with xgate x 10 (instead of analog_switch_small), ls_up_fs x 8, 22 gates, hv_inv_1 x 2.
  s16_sw (analog_switch_small) retired. `s16_ctrl.py` expands the netlist (`git show`) to 42 glue-cell instances.
- Block builds: first run: access failures on std-cell pins and xgate enable bars (Metal2 pad 0.4 on 0.28 bars came
  within 0.23 of the neighbouring bars) -> no Metal2 pad on Metal2 pins. Then xgate pins walled in each other, routes
  all on Metal3 (render of the area) -> one xgate row at 18 um, directional costs (M2 x, M3 y), L-jogs within 2 grid
  steps, one column per pin of a cell, most-constrained-first access order. Gate Y pins (fixed narrow bar) still lost
  to their own A pins' Metal3 jogs -> Metal1 pins may end on Metal2 (Via1 + Metal2 jog). Then routed (2nd attempt,
  149 s): KLayout DRC 0, LVS match, Magic DRC 0. Pushed `4ee1a3f`.
- KLayout LVS test (toy cell): two labels on one net -> one pin "X,Z"; the circuit compare matches a reference pin "X",
  but the deck's `flag_missing_ports` (check_ports) fails it -> `lvs_compare.py` reports the comparison apart.
- Slot level `slot_route.py` (one grid 1812 x 492 x 3, 30 nets): first full run (10 min, 7 attempts): DRC V2 /
  off-grid / M3.2a errors and LVS with all west pad pins on one net: the target pins' own rectangles had been cut
  from the obstacles but not given to their nets -> the router ran other nets over them. Fixed (pin = its net's
  metal), stubs and vias snapped to 5 nm, no router Via2 within 0.52 of an access via. Then DRC 743 rules 0, full deck
  die coverage only (DCF.1a 15), box check PASS, LVS comparison Match with the three intended joined pin pairs.
  Pushed `ff691cb`, summary `0eadf7a`; reported to the coordinator.

## 2026-12-02 08:01 to 09:05 control row on the final netlist (after a session pause)

- Four messages queued during the pause (05:46..06:05): g2-slot a93a092 / migration: s16_ls5 = std_inv_2 + ls_up_fs
  (in / in_b, 108.41 x 29.32); coordinator: pin migration for netlist and glue cells; BN question.
- BN answer: no nmirror_tree_slot / BN in the slot (nmirror_rb_slot, NI 5 x 1.2 um fingers drawn and referenced);
  g2-slot's dist_corners typical 27 C vs extracted: equal within 0.001 uA (OA 4.876..4.897, bandgap 5.095..5.281).
- Re-pinned GLUE and NETLIST to migration be8e28c (only ls_up_fs changed vs f0f2940). Rebuild: one M2.1 (0.08 um neck,
  a same-net router node 0.09 um from an off-grid access pad, joined by the closing). Square patches made it worse
  (4), a 0.3 um closing too (5); fixed at the source: `guard()` blocks same-net nodes / edges near an access shape
  without a solid overlap. Then s16_ctrl DRC 0, Magic 0, LVS match (3rd attempt, ~200 s each).
- slot_16 (7 attempts, ~10 min): DRC 0, full deck die coverage only (DCF.1a 15), box PASS, LVS comparison Match with
  the three joined pad-pin pairs; s16_analog match. Pushed b6599cd; reported to the coordinator.

## 2026-12-02 09:02 to 09:25 slot_16 against g2-slot's top netlist

- Coordinator's 08:01 note (shared nets accepted; "vcm net to s16_an_0_vcm + s16_an_1_vref") made me compare the slot
  with g2-slot's slot_16.spice (unchanged since cd9e1fb): my layout had s16_an_1_vref on vref (wrong: Vsv1 puts it on
  vcm) and lacked XPDV / XPDR and XDO0..11. Told the coordinator, fixed.
- Cells l2s_pd (2 x nfet 1/1, shared source) and l2s_do (12 x nfet 1/0.7, pairs) with the l1-nmos-arrays generator
  (extra_prims.py): DRC 0, LVS match. Ties: PD ring by Via1..3 stacks + Metal4 to the control row's vss strip; DO
  ring by Via1..4 stacks + a Metal5 strap into the vss_3v3 pin. Router: terminals on the cells' Metal2 bars (Via2,
  one column per bar), the vdd_3v3 strap as a routed net (gate of DO), 12 dout nets to the dig_out pins.
- slot_16 (7 attempts): DRC 0, full deck die coverage only (DCF.1a 18), box PASS, LVS comparison Match; merged pins:
  en_3v3 pair, en_3v3_b pair, s16_an_0_vcm + s16_an_1_vref, vss_3v3 + vss_5v0 (substrate). Pushed a1920aa;
  acceptance commands sent.

## 2026-12-02 09:20 to 09:30 equivalence of the references with the netlists

- Coordinator: prove the references (written by write_ref from connection maps) equal g2-slot's netlists, as
  l2-input-pad did. lvs_equiv_slot.py (slot, ctrl): flatten both sides to devices, same listed reductions, netgen.
- Iterations: ctrl first failed on pin naming only (bg5 vs en5 kept for a joined net) -> prefer a name both sides
  have; slot: g2-slot's blocks use .param expressions -> evaluator; "dig_in[0]" vs "dig_in0"; 8 PNPs vs one m=8 ->
  parallel bipolars as m; one extra PMOS = DOAP0, the drawn off dummy (gate = bulk = source at vdd) -> reduction
  "off device", listed. Then slot and ctrl MATCH.
- A pin join carries no device: the device compare could not have caught the s16_an_1_vref error. Added a check that
  the source's 0 V joins, the JOINED table and the layout's merged pins are the same classes.
- Negatives (lvs_equiv_all.sh): old JOINED, earlier layout b6599cd, one XDO dropped, XPDV W changed (first attempt of
  this one changed nothing: wrong device name in my sed; fixed), one ctrl device dropped: all MISMATCH. Pushed 564bff5.

## 2026-12-02 09:28 to 09:32 references out of g2-slot's netlist/source; migration merged

- Coordinator could not merge: write_ref() wrote my LVS references over g2-slot's macros/slot_16/netlist/source/
  slot_16.spice. Moved slot_16 / s16_analog references to macros/slot_16/netlist/lvs/ (regenerated, byte-identical),
  restored slot_16.spice from origin/migration, removed my slot_16.cdl there; s16_analog.* (mine, on migration since
  4738bef) renamed to netlist/lvs/. Merged origin/migration (8334122), no conflicts; g2-slot's source / schematic
  folders identical to migration except those two renames. Rerun: slot LVS comparison match, s16_analog match,
  lvs_equiv_all MATCH + N1..N5 MISMATCH. Pushed 2a3113b; reported.

## 2026-12-02 10:48 to 10:58 input-pad pin rule 332.355 - x

- h-harness run 7: my rule y = 332.37 - x was 0.015 um off its wrapper (332.355 - x). PAD_PINS s16_an_0_* shifted
  by -0.015 um at the source; slot rebuilt with SLOT_FIRST = the last good routing order (1 attempt instead of 7).
  DRC 0, box PASS, LVS comparison match (4 joins), s16_analog match, lvs_equiv_all unchanged (MATCH, N1..N5 MISMATCH).
- check_pad_pins.py: labels and pin rectangles against h-harness's package (c35f07d): PASS (13 / 13); the previous
  slot FAILs on the 7 s16_an_0 labels. First version compared merged Metal3 incl. the routes; clipped to the pin
  window at the edge. Noted to h-harness: its s16_an_0 rectangles are 0.265 um apart (Metal3 space 0.28).
  Pushed f9fb151; told coordinator and h-harness.

## 2026-12-02 14:32 to 14:50 free-area map for the standard 75 um pads

- Change of course (owner 15:30 UTC per COMMON_RULES 2; coordinator 14:32): 75 um gutted pads, overflow into the slot.
  Asked: free-area map, distances to the pad pins, movable blocks, 75 um pin positions. No layout change.
- 75 um pins: LEFs of h-harness's fallback variant (core-side Metal2 pins at pad x 20, 25, ...) = the art slot's labels
  (0033b25) for all 13; s16_an_0 moves to y 282..312 (5 um pitch), s16_an_1 unchanged.
- free_area.py: raster 0.5 um, halo 1 um, any layer except PR / labels / PMNDMY / NDMY; aloisius_art whole; maximal
  rectangles greedy; distances Manhattan and BFS around aloisius_art. 389 000 um2 free outside the box, 3 710 under it.
  Near the pads: ~32 000 um2 by the input pad's new pins, ~14 000 by the output pad's; s16_ctrl compaction would free
  ~60 000 um2. FREE_AREA.md + map pushed 57a84ad; reported.

## 2026-12-02 14:42 to 15:05 feasibility: wide pads' circuits into the slot, stock 75 um pads

- Archive branch claude/archive-wide-pads-20261202: each wide pad's circuit is one top-level cluster, 153 x 282 um
  (8 221 / 8 263 um2 COMP+poly). The gutted pad cells' base (asig_in_base / asig_out_base) hold the driver blocks
  comp018green_out_paddrv_16T / _24T (~8 300 um2 each, the output stage of the output pad) and the CDM block.
- Stock gf180mcu_ocd_io__asig_5p0 LEF: ASIG5V on 8 Metal2 strips (2.54 um) at pad x 15.34..59.66 -> slot y 272.7..317
  / 102.7..147 with the 75 um frame mapping.
- As drawn: only the input amplifier fits near the west side (O1); compact re-layout: both fit by their pins (O5/O16;
  below aloisius_art after s16_ctrl compaction, O9). 28 mA path: no EM data in the PDK install, assumption stated.
  PADS_INTO_SLOT.md pushed 4ea00165; reported.

## 2026-12-02 17:59 to 18:15 owner: s16_bg transistors "side by side, with abutted gates"

- Request via the helper session (owner's own words checked in its transcript), then the owner in this session: hand
  it down to the agents that drew the cells. Passed to l1-pmos-arrays (pmos_bg_mirror, pmos_bg_cascodes,
  pmos_bg_leg_cascodes, start-up MS1A/MS1B) and l1-nmos-arrays (bg_npair_slot, bg_nsmall_slot), with my reading:
  common-gate devices of one type and L stacked along their width on shared poly fingers.
- l1-nmos-arrays delivered bg_npair_slot @ 69808bb (NA NB NB NA on one L 10 finger, 39.04 x 33.31 um, DRC/LVS clean).
  Committed as WIP 54c47b31 (prims.py pin, s16_bg.py dummy W 40), not rebuilt. On hold since ~18:14 (owner reviewing
  the L1 arrays); l1-pmos-arrays on hold at 3225e7f6 (cells not built).

## 2026-12-02 19:09 to 19:40 control row from migration 2475ada6 (schematic is master)

- s16_ls5 = std_inv_2 + level_shift_5v (wired inverted) + hv_inv_1; 58 glue cells (macros/glue @ 2475ada6, identical
  to be8e28c). Keeper room per shifter: 58 x 8 um east of the output inverter, router Metal1 / Metal2 blocked there
  (new KEEPOUT in s16_core.py). s16_ctrl routed in 3 attempts (3 min each): DRC 743 rules 0, Magic DRC 0, LVS match,
  reference = migration's netlist (EQUIV MATCH).
- slot_16 routed in 7 attempts (2 min each; west nets oscillated between outp / en_3v3_b and outn / en_3v3, the new
  block put outn / outp on adjacent tracks); a fixed-port fallback build (CTRL_LEFT_FIXED) was started and stopped,
  not needed. DRC 743 rules 0; full deck fill / density only (DCF.1a 36, was 18); box PASS; LVS comparison MATCH;
  s16_analog match; lvs_equiv_all slot / ctrl MATCH, N1..N5 MISMATCH; pad pins PASS. SUMMARY row 18.
- Intermediate routing states were committed because a stop hook asks for a clean tree at every turn end; each says
  "not verified". Final: claude/l2-slot 8ad7645a.

- 19:35 coordinator: accepted by rerun and merged into migration; s16_bg stays on hold; standing by.

## 2026-12-03 00:10 to 00:15 s16_core repartition, phase 1 (owner via coordinator; task migration 847e50f6)

- Sheets netlisted with g2-slot's xs.py from a migration worktree (oa_core_pd, bias_dist_pd, bg_core_pd, pad_ref_rb +
  4 sub-sheets, slot_16); compared device by device with s16_core_ref.py and the primitives' netlists
  (scripts/l2_slot/s16_core_partition.py).
- Result: 48 sheet devices in s16_core, all with the sheet's size and nets; 7 of 16 primitives mix sheets (the
  "mess"); bias_dist_pd's 8 BG-leg devices and RVCM sit in s16_bg, bypass caps at slot level; 2 sheet dummies not
  drawn, 3 drawn otherwise; 8 layout-only dummy groups + SPG listed.
- Proposal: one cell per sheet (pad_ref_rb as its 4 sub-sheet cells, bypass_rb outside the box); BG legs and RVCM
  into the box (~75 % of the box); two owner decisions (BG legs leave PA/PB's array; OA mirror split, abutted).
  docs/migration/l2-slot/S16_CORE_PARTITION.md, claude/l2-slot f92fa16a. Reported; phase 2 waits for acceptance.

## 2026-12-03 00:17 to 00:25 phase 1 amendments (owner): primitive-to-schematic map, MOSFET primitive inventory

- Map (task item 5): prim_sheet_map.py; 11 annotated sheet exports (xschem, boxes + labels per primitive) and tables
  with xschem positions and finger / row / slot indices from the primitives' JSON; sheets on migration eec51b5e
  re-netlisted: check_sheets.py 13 sheets, 0 mismatches. PRIM_SHEET_MAP.md, 95f2e4e9; sent to the coordinator.
- Inventory (task item 4): S16_CORE_PARTITION.md section 7: per sheet the matched groups; 15 new primitive cells
  (10 PMOS, 5 NMOS), the fitting cells, the 8 mixed cells to retire; decision 3 (BT / BP and SF / NI cross-sheet
  copies). d4fb62f9. (The earlier entry's end time corrected: phase 1 items 1 to 3 took 00:10 to 00:15.)

## 2026-12-03 00:25 to 00:32 primitive frames: IHP style and per-sheet frame list (owner via coordinator)

- Phase 1 accepted (coordinator ACCEPTANCE, migration 2d6e775c). New: primitives as dashed frames on the sheets (IHP
  style), drawn after decisions 1 / 2; now only the frame list.
- IHP style read from tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single (public, read-only clone; claude/c4-replica-bias
  oa_core_pd.sch etc.): `P 10 5 ... {dash=6}` + `T {[X] ...} ... 0.3 0.3 {layer=10}`; frames there are function groups
  and, once, a layout cell ([S] input slices (bdp_slice)).
- frame_list.py: 35 frames for the recommended options; 13 not adjacent on the sheets (bias_dist_pd drawn leg by leg,
  OA and BG columns interleaved; split frames or owner moves devices); previews render/<sheet>_frames.png (temporary
  copies). S16_CORE_PARTITION.md section 8, b4401cec / 0f4de7b4.

## 2026-12-03 00:52 to 01:14 primitive re-layout of the l2-slot cells (owner's remarks, migration 46ba5808)

- Task: docs/launch/PRIMITIVE_RELAYOUT_TASK.md. Same devices / W / L / nf / nets, cell names and ports kept; per cell
  KLayout DRC + LVS, negative test, Magic DRC, netgen; renders whole + zoom; no s16_core / s16_bg rebuild until the
  coordinator accepts the L1 cells. Generator scripts/l2_slot/relayout_prims.py, outputs macros/l2_slot_primitives/.
- Drawn again, all checks pass: l2s_su_oa 107.30 x 6.72 -> 54.42 x 7.20 (1e83197d; the user: "much better now"),
  nsw_rb_slot 11.16 x 10.23 -> 6.54 x 5.28 without a guard ring (e9d61b47; negative pair en / en_b, as vcm / vref
  is interchangeable), l2s_tgp 6.22 x 5.94 -> 4.78 x 4.48 and l2s_tsn 5.64 x 7.53 -> 3.50 x 3.68 as simple
  transistors (7143a0ec), bg_nsmall_slot 12.26 x 18.33 -> 8.44 x 12.68 by stretto (c0ccb995).
- Broken up (bebbf7d5): oa_nsmall_slot and pmos_slot_switches into five generic simple transistors (l2s_n_w10l1,
  l2s_n_w1l1, l2s_n_w0p5l2, l2s_p_w4l1, l2s_p_w1l1; all checks pass) and group previews with a joined tap strip
  (KLayout DRC 0): 15.00 x 12.68 (was 14.58 x 19.23) and 33.46 x 7.48 (was 24.70 x 9.32, +9 % area in one row).
  The NMOS preview's joined strip sat 0.16 um low (implant offset), corrected before the commit.
- capb_cb (833c8481): PDK model area-only (sm141064.spice:39070), so W x L = 144 um2 keeps C; variants from the
  passives generator 12x12 (reproduces the cell), 8x18 (24.44 x 13.77, +3 %), 6x24 (30.44 x 11.77, +9 %), all
  checks pass, variants fail against the 12x12 netlist (negative). Recommendation: keep 12 x 12 until the s16_core
  rebuild; a ring-less moscap would save ~25 % [I] (l1-passives' generator, not asked).
- docs/migration/l2-slot/PRIMITIVE_RELAYOUT.md, SUMMARY row 19; each step reported to the coordinator.

## 2026-12-03 01:14 to 01:40 renders, stretto stage, single transistors, latch-up, Metal1-Metal3

- Coordinator rule 0 (only my rows) acknowledged; render format (cropped, size band, PIL labels): whole batch rerun,
  all checks pass, geometry XOR 0 against 833c8481 (7965e7e3 .. cb69fc23); coordinator accepted 833c8481 / 826d5eb6.
- Owner: bg_nsmall_slot, oa_nsmall_slot, pmos_slot_switches go to the stretto stage (8fb9d470); then
  "pmos_slot_switches need to be broken up": groups by destination ps_out_switches (PS0..2), ps_select_switches
  (TSP, SPU), SVPG / SPG single (d789706e). Coordinator 01:25: l2-slot places them, l1 cells pmos_dist_switches,
  pmos_oa_core_misc, pmos_bg_startup dropped; frame list one frame per single transistor (d18964fd; l2s_p_w2l1).
- Owner via coordinator: CB aspect ratio at the stretto stage; end dummies take the gate net; P8C flag = decision 2
  (6a1f397a). BNC as l2s_n_w1l15; guard rings: one contact row, shared strips, block tie-down; design manual 14.3.1
  LU.3 / LU.4 (MV 15 um), LU.7, LU.8 quoted (readthedocs drm_14_3_1); lu_check.py: all cells pass LU.3 / LU.4
  (max 10.52 um), l2s_n_w10l1 alone 1.9 % < LU.7 3 % (bf1f9e2e).
- Owner (f381e89e): rebuild ignores the art, Metal1-Metal3 only. Inventory of Via3+ today; conflict: the wrapper's
  four supply pins are on Metal5; proposal one via stack per supply pin, exempt (4167df23). Reported.

## 2026-12-03 01:40 to 05:30 phase 3: per-sheet blocks ("layout follows sheets")

- Owner: every layout cell above the primitives has a sheet of the same name; blocks built only from accepted
  primitives pinned by commit (scripts/l2_slot/p3prims.py), routed by the s16_core router (Metal1-Metal3, 0.7 um
  grid), LVS against g2-slot's sheets (fd5d2c48) at every level: KLayout DRC (PDK deck), KLayout LVS + negative
  test, Magic DRC + netgen, lu_check.py --per-well (LU.3 / LU.4 / LU.7), renders; report docs/migration/l2-slot/
  BLOCKS.md (scripts/l2_slot/p3report.py). Driver scripts/l2_slot/p3block.py.
- Built and passing all checks: bias_dist_pd (rebuilt with second contact rows: owner "Second contact row", LU.7
  >= 3 % in every well), bg_core_pd, bias_tree_rb, vref_s2d_rb, bypass_rb, vcm_rb, oa_core_pd, s16_ls5, then
  pad_ref_rb (parent of four sub-blocks, 136.44 x 98.79, 2 x 2 around a 5.6 um channel; 969cce3a) and s16_mode
  (22 standard cells in four abutted rows, 29.4 x 20.58; 8019c41a).
- Frame list rerun on g2-slot fd5d2c48 (7c94103e, supersedes 56ed83e6): 74 rectangles, none encloses another
  instance; sent to g2-slot, cc coordinator.
- Found and fixed: s16_core.ORIENT passed fixpoint codes as rotations ("MX" placed R0, "MY" R180); earlier blocks
  relabelled with the orientation they got, both rebuild bit for bit. Router width patch for S-step necks (two
  M2.1 errors in s16_mode); no-op for the nine earlier blocks (flat XOR empty).
- A parent copies its sub-blocks' trees: identical copies of a primitive (cell$1) merged after routing.
- s16_ctrl parent (s16_mode + 8 x s16_ls5 + 10 xgate + 2 hv_inv_1): sub-blocks must sit on the parent's 0.7 um grid
  (s16_ls5's adjacent stubs out / out_b / vdd5 otherwise unreachable); xgate columns of four not reachable from the
  channel, rearranged to columns of three: 157.5 x 62.1 um, routed on the eighth attempt, all checks pass
  (1e76e21b). lu_check.py: Latchup_MK diffusion left out of LU.3 / LU.4 and reported separately (flag for the old
  behaviour).
- slot_16 floorplan (scripts/l2_slot/p3slot.py plan, docs/migration/l2-slot/SLOT_PLAN.md): blocks in the west
  370 um next to the pads, s2d_slot room 150 x 140 against the input pad's pins, about 84 % of the slot free before
  routing. Open: the s2d_slot interface (pad pins change once s2d_slot is inside the slot), keeper room in s16_ls5.

## 2026-12-03 05:30 to 07:20 s2d_slot box, slot cells, slot_16 routed and checked

- Coordinator: the 8 earlier blocks and the frame list accepted by rerun (merged into migration d7c918d0). New
  slot_16 sheet with XS2D (g2-slot 0c4561a9; RR dummies 6d458b1e); frame list rerun on 6d458b1e (0ac80fac).
- s2d_slot box agreed with l2-input-pad: 150 x 140 at (4.2, 225.4), pad-side pins on its west edge at the pad pins' y
  (straight 4.2 um Metal2 stubs), a lane for vref / outp / outn / vcm, south pins; GDS delivered (d062c2ed).
- bypass_rb rebuilt with the true MX, pad_ref_rb on it (a6b25a33); slot cells l2s_pd / l2s_do / l2s_rbus checked
  (p3slotcells.py, all pass).
- slot_16 (p3slotroute.py, 5657c983): router at slot scale needed two fixes: Region growth cached per pin (profile:
  149 of 240 s in Region.sized; blocks unchanged by repro XOR) and the A* limit raised for the corridor detour.
  KLayout DRC 0, LVS match (ports by p3slotroute.port_check: the deck's flag_missing_ports rejects the two joined
  pins), negative fails, Magic DRC 0, netgen match, LU ok, pad stubs cover the pad pins. Free 79 %, largest
  rectangle 809 x 360 um free on every layer.
- Open: keeper room (owner; my dialog was cut off twice by worker restarts), the retired klayout/slot_16.gds
  alongside the new one, wrapper names of the input pad pins (h-harness).

## 2026-12-03 07:55 to 17:25 (Europe/Berlin) slot16_top retired, harness strips, d2s_slot placed

Times in coordinator messages below are UTC (Berlin = UTC + 1).

- slot16_top.py retired (build() and __main__ exit with a pointer to the phase 3 flow); the slot frame constant moved
  to scripts/l2_slot/slot_frame.py, which p3slot / p3slotroute import (618f9d01; with 1da17851 merged as 7370af22).
- Harness Metal3 strips (h-harness test build 912d235b): the wrapper's s16_an[0] / s16_an[1] strips over the slot's
  west edge (x 0.24..4.24) shorted 7 input pad nets and 6 output pad nets in the chip. Router: the strips as fixed
  Metal3 (s16_core.FIXED_M3), output pad pins on Metal2; check(): strip_check (Metal3 / Via2 AND strips + 0.28) and
  strip_probe (strips inserted, LVS, label nets). Both reproduced the short on the old layout; after the reroute
  clean (775ceee1, merged a519931d).
- d2s_slot room: box 155 x 135 at slot (4.2, 2) free of cells and supplies (three nets reroute); the top two
  proposed pins were above it, so l2-output-pad moved the pins to pad x 26..56 (slot y 136.355..106.355); l2s_pd
  stays. Supply-tracking vcm (l2s_rvcm 44 units) estimated (2.5 h), then dropped by the owner.
- Preparation without reroute (b4e1a753 .. ebbf4951): D2S / PAD1 in p3slot, everything gated on XD2S in the sheet
  (references and placements byte-identical without it), p3_pad1 stubs named from d2s_slot's west pins, taps,
  155 x 145 fallback (D2S_BOX=145, l2s_pd above s16_ctrl), p3d2s.py pre-check (+ --selftest, --plan). Cell
  comparison fixed: flattened per-layer regions and texts (LayoutDiff failed on layer tables only). Pin names
  followed the owner: option (c), then cut G7 (13:42 UTC), then option (c) again (about 14:10 UTC: the harness turns
  slot 16's supplies off after every reset).
- Migration merged (2fd01e4b, XD2S accepted); plan check with stand-ins PASS (8d74f25c); RN restricted to the sheet's
  own joins (rn_for). Hold from the owner 15:2x .. 17:07 (office hours).
- GO: d2s_slot final at l2-output-pad 16c69ca0. p3d2s PASS; LOCK; its LVS netlist flattened for the slot reference
  (flat GDS; std_inv_2 / inv_2 / tap_2 are layout cells in s16_ctrl too). Rerouted (attempt 1, 80 nets), full check:
  KLayout DRC 0, LVS match (41 ports, joined vss_3v3,vss_5v0), negative fails, strips clean, probe ok (7 / 7 pad
  nets each), Magic DRC 0, netgen match, LU ok (5140a7ee). Migration 5a268019 merged (878773ad), final check on it
  (0759671b): accepted and merged as cefd497e (the coordinator's rebuild XOR 0, checks identical).
- Open: the LOCK md5 of d2s_slot.gds.gz changes with l2-output-pad's 7d37b47f (deterministic timestamps, XOR 0)
  after the owner's review (update without reroute, on the coordinator's word); fixes from h-harness's harness run.

## 2026-12-04 04:05 to 04:40 (Europe/Berlin) M1.2a at the pads' core-edge rails

- Harness run 11 full-chip DRC (h-harness, run11_fd1c3ba): M1.2a 0.125 um between a slot Metal1 jumper at slot
  x 0.15..0.55, y 280.85..288.25 (router column x 0.35, under the p3_pad0 stubs) and the input pad's core-edge Metal1
  rail (3LM_METAL_RAIL, ending at slot x 0.025). Invisible to the slot's and the pad's own DRC.
- Fix in the slot (b9d36ede): both pads' rails in the router's KEEPOUT as fixed Metal1 (p3slotroute.RAILS); check()
  gets rail_check (Metal1 AND rails + 0.23, separation check) with a negative test; it reproduces the run 11 shape on
  e6867f65. GDS now written without timestamps (rerun gives the same bytes). Reroute attempt 2; md5 05e0f3ab; XOR
  against e6867f65 only in the west lane; label nets unchanged; all checks pass.
- Accepted by the coordinator's clean rebuild (md5 05e0f3ab, XOR 0), merged into migration as d3be946f. No further
  slot changes planned before the design review.

## 2026-12-04 04:40 to 16:10 (Europe/Berlin) standby; chat log export

- Standby after the M1.2a fix (accepted, migration d3be946f); claude/l2-slot unchanged at b9d36ede.
- Owner's request (via the coordinator, 4 Dec): running log and chat log exported through now. The chat log was
  re-exported in full from the session transcript with export_chatlog.py (105 turns, through 4 Dec 16:09 Berlin);
  header names no model; model identifiers ("Claude [model]", "[model id]") and fragments of the owner's address
  ("[address]") redacted; the internal reasoning trace is not included. README entry updated.

## 2026-12-05 to 2026-12-08 (Europe/Berlin) task V, task R, stretto R (summary; details in the repository)

- Task V rows 4 / 5 (rcx netlist of slot_16, LU.7 question) answered.
- Task R (owner, 8 Dec): pads re-joined as pad cell + 75 um strip; slot floorplan and vdd_5v0 network proposal
  (docs/migration/l2-slot/FLOORPLAN_R.md, scripts/l2_slot/plan_r.py: input path 2.47 ohm, was 27.07); blocks re-placed
  out of the bands; strip mode in the slot scripts, off by default; slot route stopped on the owner's word (18:20).
- Stretto of the reference blocks (owner 8 Dec 18:20, "compact"): bg_core_pd, oa_core_pd, bias_dist_pd, pad_ref_rb
  and its four sub-blocks, s16_ctrl (logic-macros P2); the four together -14.8 %; all checks pass
  (docs/migration/l2-slot/STRETTO_R.md). Sheet back-annotation of the dummies (ff9ae96d, BACKANNOTATION.md section 5).
- Owner, 8 Dec 23:35: stop proactive higher-level layout; claude/l2-slot at 9b52d605, nothing half-pushed.

## 2026-12-09 to 2026-12-11 (Europe/Berlin) l1 reworks: data only, layout on hold

- Owner via l1-nmos-arrays / l1-pmos-arrays: "update their data but not to start their layout". Notes on claude/l2-slot:
  NMOS_REWORK_9DEC.md (e26ee530, 520b954c: pins stop short of the cell edges, nmirror_tree_rb narrower, MDTN6 off the
  sheet; oa_nsmall_slot / nsw_rb_slot retired), PMOS_REWORK_9DEC.md (5f3052ea: mirrors narrower with Metal1 pins,
  pmos_bg_cascodes redrawn, P1 pair 109.13, P9 row 139.98).
- l1-passives (11 Dec): data available, owner: do not act until told. Nothing done.

## 2026-12-12 (Europe/Berlin) owner's s16 sheet edits; oa_core_pd stretto

- Owner asked for a sanity check of the hand edit 06ea285f (s16_ctrl.sch, s16_mode.sym): drawn for l1-logic-macros'
  new xgate symbol, which claude/l2-slot did not have (s16_ctrl 10 mismatches). On the owner's word: the nine files of
  claude/l1-logic-macros 4f7b3489 (four glue symbols, level_shift_5v.sch, s16_ls5 / s16_mode / s16_ctrl sheets,
  s16_mode.sym) taken as 36b6276c: check_sheets 0 mismatches on all 13 sheets. The coordinator's 9f7c425d (duplicate
  label), c08a771c (S1_P), a79855dc (label flip) merged; 0 mismatches each time.
- oa_core_pd stretto (owner via the coordinator, 21:15 UTC): scripts/l2_slot/stretto_oa.py builds the block from the
  revised l1 generators (nmos eb731a63, pmos 2fb8efe9; the same blobs as migration 65c012ce): one NMOS substrate region
  with one ring, one n-well, singles on gate lines, ring gaps bridged by a post step. 56.92 x 48.10 um (was 61.60 x
  56.46, -21.3 %), gate area 24.8 % (was 19.5 %); KLayout DRC 0, LVS match, negative fails, Magic DRC 0, netgen match,
  LU ok, XOR 0, also from a clean worktree. Metal3 9.0 um2 of forced crossings. 3e969249, merged 8a72c26b; reported
  to the coordinator; bg_core_pd waits for its go (docs/migration/l2-slot/STRETTO_OA.md).
- Chat log re-exported in full with export_chatlog.py (137 turns, through 12 Dec 22:33 Berlin); header names no model;
  model identifiers ("Claude [model]", "[model]", "[model id]") and fragments of the owner's address ("[address]")
  redacted; the internal reasoning trace is not included.

## 2026-12-12 late (Europe/Berlin) oa_core_pd rework: "close the empty space"

- Coordinator's rerun of 8a72c26b identical (XOR 0); owner: "rework oa_core_pd further first, close the empty space";
  bg_core_pd on hold.
- Rework (f8d9c024, merged a491129f): PMOS outlines trimmed onto their n-wells (DF.17_MV 0.16 / DF.16_MV 0.60 matter
  there, not the generators' 0.85 um margins); start-up row on the mirror with its south ring side bridged to the
  mirror's north side, PMOS singles (unrotated, N open) hanging from it: one PMOS ring, one n-well; triode keeps its
  E side, MS2 / MC10 on two vbr lines (SKS, MS3 lying) lean on it. The placement DRC check now places by outline, as
  the router does (with trimmed outlines the two differ; the first routed try had 25 implant markers from that).
- 56.92 x 45.55 um = 2592.7 um2 (8a72c26b 2737.9, -5.3 %; 8 Dec 3477.9, -25.5 %), gate area 26.2 %; KLayout DRC 0,
  LVS match, negative fails, Magic DRC 0, netgen match, LU.4 9.80 um / 9.8 %, LU.3 6.27 um / 5.4 %, XOR 0, also from
  a clean worktree. Metal3 11.2 um2 (listed in STRETTO_OA.md). Width = the l1 pair (56.92), height = pair + mirror +
  start-up row; the 7.4 um left in the middle row is the routing channel. Further only by owner decisions (narrower
  pair from l1, mirror turned (P1 joint lost), start-up gates folded (circuit change)). Reported; waiting for the go.

## 2026-12-12 night (Europe/Berlin) oa_core_pd: middle cells broken up; pad range data sheet

- Coordinator relayed "close the empty column"; l2-slot showed the outline is bound by the pair (width), mirror +
  start-up row (height): 221 um2 of the middle row stay free in any arrangement. Owner directly: "BREAK UP THE MIDDLE
  CELLS. THE SMALL TRANSISTORS DON'T BELONG INTO THE GUARD RING." / "move them wherever they fit".
- b64a59f5: the single devices are ringless gate lines (MS2, MC10, MS3, SKS on four lines on the pair's tap; P8C /
  P2C / P0C and SVPG under the start-up row in the mirror's n-well); split_pins() names every separate pin piece so
  the router joins them (a first build left SKS / MS3's vss and ks open; LVS caught it). 56.92 x 45.55 um unchanged;
  KLayout DRC 0, LVS match, negative fails, Magic DRC 0, netgen match, LU.3 7.25 um / 4.8 %, LU.4 9.80 um / 8.6 %,
  XOR 0, also from a clean worktree; Metal3 10.8 um2.
- Owner: "get me a data sheet of input and output pads that shows the problem of insufficient differential voltage
  range": docs/pad_diff_range/PAD_DIFF_RANGE.md + figure (5f132f50), compiled from migration's summaries (research by
  a sub-agent, key numbers re-checked against the sources): input pad vd about -0.8 .. +0.9 V at every supply, output
  pad about +-1.4 V (3.0 V) / +-2 V (3.3 / 5 V); cause: input pad output floor 0.75 V / ceiling vdd - 1.55 V around
  vcm 1.12 V. Owner asked which agent can give the pad data sheet: d-docs (documentation), g2-input-pad /
  g2-output-pad (circuits and simulations), g1-test-decks (decks).

## 2026-12-12 late night (Europe/Berlin) bg_core_pd stretto

- Coordinator relayed the owner's "Go with bg_core_pd": redesign as a stretto in the oa_core_pd style (ringless small
  transistors, one ring per well type, shared sides / wells / taps, no free columns), revised l1 cells, Metal1 /
  Metal2, back-annotate, keep the slot's joints, report, then wait (no pad_ref_rb, no slot work).
- 560aa272 (scripts/l2_slot/stretto_bg.py, docs/migration/l2-slot/STRETTO_BG.md, BACKANNOTATION.md section 7):
  bg_res (ecd95c71) across the bottom; pnp8 outside Dualgate (its nine bases and collector rings kept apart from the
  join step: the first placement had 340 DRC markers from merged bases, then ~370 MV markers from Dualgate over it);
  the NA / NB pair with its closed ring, 0.20 um from pnp8 (PP.2); MS2 / MS3 / SKS as three ringless gate lines (their
  implant seam closed: MS3 and SKS islands 0.22 apart, NP.2); mirror | cascodes | SPG in one n-well with joined
  rings, the start-up row on the pair's north side bridged to the mirror. Ports on the top edge (Metal2), so the slot
  places the block R0 instead of MX later.
- 106.60 x 41.87 um = 4463.3 um2 (phase 3 112.20 x 49.23 = 5523.6, -19.2 %); gate area 11.3 % (was 9.1 %); KLayout
  DRC 0, LVS match, negative fails, Magic DRC 0, netgen match, LU.4 9.59 um / 7.0 %, LU.3 11.56 um / 20.1 %, XOR 0, also
  from a clean worktree of 560aa272; oa_core_pd rebuilt with XOR 0 after the shared join() change. Metal3 7.2 um2 in
  10 pieces (was 47.7 in 59). The mirror turned by 180 degrees (as in bias_dist_pd) needed more Metal3 (7.8 / 11):
  not kept. The outline is bound: width = bg_res, height = bg_res + pnp8; bg_res's Metal2 bus leaves Metal2 crossings
  only at its two ends, so the 8.3 um east column is the crossing. XDR2 / XDR3 (sheet dummies bg_res does not draw)
  left out of the references (new p3block drop list).
- Chat log: the redaction now also replaces address pieces that appear in pattern form (a line of the earlier export
  showed the redaction regex itself; the pushed commit 34704696 still has it in history).

## 2026-12-12/13 night (Europe/Berlin) pad_ref_rb stretto

- Owner, directly: "start pad_ref_rb" (and: no need to rewrite history over the address in the chat log; the
  pattern-form redaction pass is dropped again). Owner asked what slot-level work means: re-placing the new oa / bg /
  pad_ref_rb outlines in slot_16 (bg R0, P1 offset), re-routing, slot DRC / LVS / LU / PEX, the handoff GDS.
- 8c9205cc (scripts/l2_slot/stretto_rb.py, docs/migration/l2-slot/STRETTO_RB.md, BACKANNOTATION.md section 8):
  pad_ref_rb as ONE flat block (the four sub-sheets as groups; the LVS reference keeps them, KLayout align and netgen
  flatten). Bottom row: tree mirror | tail (P2 joint inside the block) | tubs (own n-well on bt; TGP ringless above,
  merged into the tail's well) | l2s_rvcm with nfold above. Top row: capb_vref | SF + BD under capb_vcm | tree, BNC,
  switches, capb_cb. nfold's north ring side serves BD and the tree: one NMOS ring. Caps unturned (their vss-plate
  well 1.6 um above the outline keeps the PMOS wells 2.45 um away). Caps and resistor have almost no Metal2, so the
  router crosses them.
- First placement: DF.14_MV x4 (switches 19 um from a tap: the caps tap only at their bottom edge) -> BNC and the
  switches moved onto the tree's ring, capb_cb on top; NW.2b_MV (TGP well 1.60 above the tubs') -> 1.71; PP.2 x10
  (caps' p+ 0.10 inside their outline against the rings' p+ at theirs) -> join() implant_seam option. join() also
  got nwell_keep (no n-well fill within 1.7 um of the tubs' bt well). Both opt-in; oa_core_pd / bg_core_pd XOR 0.
- 86.70 x 61.58 um = 5339.0 um2 (was 126.06 x 93.98 = 11847.1, -54.9 %), cells 91.3 %; KLayout DRC 0, LVS match,
  negative fails, Magic DRC 0, netgen match, LU.4 9.53 um / 3.2 % (vdd well), 3.36 um / 9.4 % (tubs), LU.3 6.61 um /
  13.9 %, XOR 0, also from a clean worktree of 8c9205cc. Metal3 19.9 um2 in 20 pieces (was 72.9 in 87), mostly pin
  accesses of the ringless cells. bias_tree_rb.XMDTN6 not drawn (l1 tree after the 9 Dec review): dropped from the
  references. Height 61.58 fits above the input pad band in the slot (73.9 there). Old sub-block layouts left in place,
  unused.

## 2026-12-13 early (Europe/Berlin) bypass caps split off; pad_ref_rb second form; s2d_slot started

- Coordinator relayed the owner's 13 Dec decisions: bypass caps of pad_ref_rb as separate macros (slot router free to
  place them and vary the aspect ratio); input pad floor redesign approved (g2-input-pad 3510adf9, merged to migration
  54a0d32e); re-lay s2d_slot and pad_ref_rb together.
- 7da09ed6, then 22040cb9: scripts/l2_slot/bypass_cap.py. One sheet cap as `units` parallel cap_nmos_06v0_b gates in
  one n-well with shared n+ strips (l1-passives moscap.py at ecd95c71, kind n + strip, LVPWELL -> n-well; the first
  try grew the n-well over the p+ tap strip too: NW.2b_MV, fixed). `shapes <area>` lists the shapes for the slot pass;
  g2-slot's interface (88f27345, macros/bypass_cap: c, vss, area): cells bypass_cap_1296 / bypass_cap_576 (2 x 36 x 18
  and 2 x 24 x 12 um placeholders), all checks pass; 124.8 x 13.86 and 9.24 x 99.06 um test shapes pass too.
- Merged origin/migration (4e37a488; conflicts only in my own files, where migration had my 560aa272 versions) and
  g2-slot 88f27345 (0e18dcca) into claude/l2-slot.
- 22040cb9: pad_ref_rb second form from the new sheets (bypass_rb gone, XF 120 / 3 um nf 8, XBNC 1 / 6 um): l2s_rvcm
  turned on the west, F (8 x 15 um on 4 vbnc lines, 36.68 x 22.42 = the PMOS row's footprint) over the PMOS row, BD
  and the tree on F's east ring side, switches / BNC / SF / capb_cb on the east. 71.32 x 46.41 um = 3310.0 um2 (first
  stretto with the caps 5339.0, phase 3 11847.1), cells 90.8 %; DRC 0, LVS match, negative fails, Magic DRC 0, netgen
  match, LU ok, XOR 0, also from a clean worktree of 22040cb9 (with both cap macros).
- s2d_slot: resized NMOS cells tried (sink 4 x 9 with BN 2 x 6.075 um in one column whose dummies are 6.075 too, so
  the shared buses stay aligned: 68.34 x 40.31; five 30 / 3 cascodes 68.56 x 22.4 or 41.68 x 34.32). Four questions
  to the coordinator (strip form, 4 + 2 split, s16_core_ref.py copies, pad75 netlist) still open.

## 2026-12-13 (Europe/Berlin) s2d_slot stretto

- Built on the defaults announced to the coordinator (its answers to the four questions still open): the task-R strip
  (75 um, pad cell's west pins fixed), the sheets' 4 + 2 split, s16_core_ref.py only marked retired, pad75 not mine.
- 59ec78bc: scripts/l2_slot/stretto_s2d.py; 135.925 x 75 um = 10194.4 um2 (previous strip 195 x 75 = 14625, -30.3 %),
  cells 87.1 %, sizes v8. NMOS column (4 x 9 cc_grid sink, BN's two 6.075 um fingers in one column whose dummies are
  6.075 too so the shared buses stay aligned; sink end dummies 1.115 um so it is as wide as the cascodes; five 30 / 3
  cascodes as 15 um islands with their own south bar (substrate LU.7 2.93 -> 3.2 %); tree, switches, keeper, BNC on
  top), 2-unit DDA tails / pairs from l1-pmos-arrays' generator, IP upright (lifted 0.1 um: its n-well poked out of
  the strip), loads, load cascodes, deg_r2, bias tails, capl_pair, PMOS singles.
- Pad pins: first as port windows plus post-step jogs -> shorts (the jogs crossed other nets in the west margin) and
  M2.2a notches; then pin cells at the exact heights, which the router routes to and keeps clear. 1.4 um west margin
  (the cascodes' vss bus end at y 55.3 blocked outn).
- Router: ports with several windows, feed-throughs without terminals (vref), empty windows reported. p3block: sheets
  in several files, `add` (drawn dummies: sink W 21.07 replacing MDS1 / MDS2, cascodes 6 um, tree 2.4 um, PMOS
  vbpc / vcmfb / vbp dummies, deg_r2 dummy stripes; all right on the first LVS), `extra_ports` (vref).
- KLayout DRC 0, LVS match, negative fails, Magic DRC 0, netgen match, LU ok, XOR 0, also from a clean worktree;
  oa_core_pd / bg_core_pd / pad_ref_rb rebuilt with XOR 0. Metal3 85.6 um2 in 87 pieces (28 forced pin accesses).
  Open: no supply rails (the previous strip had M1 + M2 + M3 rails for a 0.05 .. 0.45 Ohm vdd path).

## 2026-12-13 (Europe/Berlin) pad cell with all six DDA units; strip without M1 / M2

- Coordinator relayed the owner's answers (keep the strip shape; all six DDA input units in one block; s16_core_ref.py
  retired; pad75 netlist and pad cell mine), then the decision "the PAD CELL holds all 6 DDA input pairs (M1 / M2 /
  A1 / A2 / F1 / F2)": 59ec78bc's 4 + 2 is superseded.
- scripts/l2_slot/stretto_pad.py, block gf180mcu_IOPadSingle2Diff (macros/gf180mcu_IOPadSingle2Diff/pad75): the
  cdm_right pad as delivered, deg_r6_ab / pmos_dda_tails6 / pmos_dda_pairs6 in one column, rtie_pair, Via2 taps to the
  pad's rails, Metal1 / Metal2 only. First floorplan (tails, deg, pairs) failed to route in nine attempts: deg_r6_ab's
  pin fan (Metal2 bars, heads at 1.4 um) blocks every vertical track. With deg at the bottom (its pins facing the
  tails) it routed on the fourth attempt. Tails at x 0.8 (DV.3 to the pad's edge ring; n-well 1.85 um from the pad's).
- References: sub-sheet calls lost a join-merged port's node (Xp shifted pad / ana, fixed in card(), no other block
  changes); the pad's four CDM diodes as cards (the sheet reader skips D); d_sab / s_sab on the ESD FETs; DVSS / VSS
  one net (named VSS, as Magic names it); the PDK KLayout deck does not extract the ESD FETs or the n+ diodes
  (kl_drop) and its port check cannot pass (two names on one substrate net, VDD without devices: kl_ports=False);
  netgen checks the whole pad and the pin list. Dummies: tails6 16 x 1 um, deg_r6_ab and rtie_pair end stripes.
- A 0.19 x 0.01 um M2.2a notch at two tails pin stubs: post step close_notches (fills touching one shape only).
- Pad cell: DRC 0, LVS match (port check off), negative fails, Magic DRC 0, netgen match, LU ok (tails 9.53 um /
  3.2 %). Core-edge pins (pad x): vbp 2.45, outn 6.65, outp 13.65, y 15.75, x 21.35, vref 26.95, yc 34.65, xc 37.45,
  vcm 41.65.
- Strip: tails2 / pairs2 / deg_r2 out, west pins at 75.005 - pad x (xc / yc new), IP with its own n-tap bar (its well
  had lost the tails' taps: LU.4 49.6 um), a substrate tap strip (deg_r2's strip gone: LU.7 2.7 -> 3.3 %), XMDTV 8 um;
  needed() now keeps a dropped instance's subcircuit out (the negative test had hit the unused unit_r2).
  119.585 x 75 um (was 135.925). DRC 0, LVS match, negative fails, Magic DRC 0, netgen match, LU ok, Metal3 67.2 um2.
- s16_core outline() takes a cell's subcell outline before its bbox (pad wrapper); oa / bg / pad_ref_rb XOR 0.
- 733e1d4e pushed; notes STRETTO_PAD.md, STRETTO_S2D.md, BACKANNOTATION.md sections 9 / 10.

## 2026-12-13 (Europe/Berlin) coordinator: pad cell is l2-input-pad's; pad_ref_rb third form

- Coordinator (owner, 13 Dec): narrow DDA cells and deg_r6_slim ordered from l1 for the pad's left column; thin-dummy
  resistor cells (l1-passives b8244125) in exactly three blocks (input pad cell, s2d_slot, pad_ref_rb); then: the input
  PAD CELL is l2-input-pad's, stop pad-cell work. Mine: the strip without M1 / M2 (west pins from l2-input-pad's
  pin list) and pad_ref_rb on g2-slot 6bfd2a92 with the thin-dummy cells.
- Clean-worktree rerun of 733e1d4e (pad cell + strip): XOR 0 both, all checks repeat. Told the coordinator the pad
  cell exists on my branch (released cells, not the narrow ones), and that the strip holds no thin-dummy resistor
  (deg_r2 went with M1 / M2).
- Merged claude/g2-slot 6bfd2a92 (c5fa1f10). 32af3ed7: pad_ref_rb third form. RVCM 26 stripes from l1-passives'
  generator at b8244125 with --dummy-w 0.2 (their rvcm has 27); BNC 1 / 15 um upright beside capb_cb; XF drawn as
  before, reference cards now carry m (KLayout multiplies W). 71.10 x 46.41 um; DRC 0, LVS match, negative fails,
  Magic DRC 0, netgen match, LU ok; clean rerun XOR 0. Reported.
- Waiting: l2-input-pad's pad-to-strip pin list for the strip's west pins.

## 2026-12-13 (Europe/Berlin) pad cell kept and rebuilt (thin dummies, narrow cells, ISOSUB, sheets 5e599e47)

- Owner via the coordinator: my pad cell (733e1d4e) is kept, "keep at it"; the slot side owns the input pad cell and
  the strip. db20c46f: thin-dummy deg_r6_ab / rtie_pair (b8244125), dummy resistors out of the reference, core-edge pins
  pinned (each port window one track); clean rerun XOR 0.
- l2-input-pad's review via the coordinator, applied in 8f87b826: pmos_dda_pairs6_narrow / tails6_narrow (52fd4122) and
  deg_r6_slim (b8244125) at x 2.5 inside the free device zone D0' (x 2.5 .. 39.75); ISOSUB (23/5) over deg_r6_slim, so
  DVSS and VSS are separate in KLayout and Magic (no join; KLayout port check on, VDD exempt only); rtie pins from the
  cell; sheets of record l2-input-pad 5e599e47 read at the pinned commit (p3block "<commit>:<path>"), device by device
  equal to my earlier references except DVSS now separate; pad checks (stretto_pad.py checks <fork>): CONTACT CHECK
  PASS, PDK CELLS SAME (16), pad_edge_check EDGE_SUMMARY ok (harness fork ba94c12, cloned read-only).
- Pad cell: DRC 0, LVS match, negative fails, Magic DRC 0, netgen match, LU ok, core-edge pins unchanged. Strip:
  reference from 5e599e47, layout XOR 0. Clean rerun of 8f87b826: XOR 0 both, all checks repeat. Reported.
- vbp at strip y 72.555 kept (no rails in the strip). Open: PEX ana vs outp / outn / vcm (later); xc / yc at the slot step.

## 2026-12-13 (Europe/Berlin) slot pass of slot_16 (owner's go 03:10 UTC, via the coordinator)

- Merged migration b0e1c0e8 (1a7611f3). Strip s2d_slot rebuilt with the task R east interface (east pins + supply
  landings) and kept off the harness Metal3 strip over s16_an[0] and the pad's Metal1 rail (aa0fea0f: DRC 0, LVS match,
  Magic 0, netgen match, LU ok). Input pad views from pad75 (4e98f458: 9 core-edge pins, xc / yc added to make_pad_views).
- Blocks placed (c0e7654d): s2d_slot, d2s_slot, pad_ref_rb 71.10 x 46.41, bypass caps 1296 / 576, oa_core_pd and
  bg_core_pd as checked, XBG R0. The P1 joint oa_core_pd / bias_dist_pd was dropped: rows 12.29 um apart, width off grid.
- Routed on the first attempt (6d1bc576): 67 nets, Metal1 170, Metal2 8465, Metal3 197 um2; supplies as task R.
- Checks (83691efc): KLayout DRC 0, LVS match with ports, negative fails, rails and harness strips clean, strip probe
  ok, Magic DRC 0, netgen match, LU ok. Clean-worktree rebuild byte-identical, XOR 0. stretto_pad.py checks: PASS.
- rcx / pex re-extracted from the candidate (4fdfc328; rcx_slot16.py --source for a GDS not yet delivered).
- Package (make_package.sh) with the old s16_ctrl: MAKE_PACKAGE ok, view LVS PASS both pads, interface DRC 0 items.
  Not committed; held until the decoder question is settled.
- Decoder s16_sm_decoder (l1-logic-macros 9f3acbe4, accepted f265fffd): it fits the reserved box at (384.3, 21.0);
  decoder_fit.py shows shared cells identical, DRC 0 (d0089929). Not integrated: its outputs drive the switch matrix,
  whose sheet is a functional draft (xgates for bias selection, s16_bias_rx symbol only, no slot sheet with it).
  Reported to the coordinator as A (deliver with old s16_ctrl, switch matrix next pass) or B (switch matrix first).

## 2026-12-13 (Europe/Berlin) option B: slot side of the switch matrix (owner 03:50 UTC "go for the new block")

- Fallback package with the old s16_ctrl committed (923c8f10) and then dropped by the owner ("do not use the fallback").
- Agreed with l1-logic-macros: s16_switch_matrix ~570 x 200 at (384.3, 21.0), harness pins on its east edge in the
  wrapper's order, analog / enable pins west, vdd3 bottom, vdd5 / vss top; receivers outside the block (mine).
- s16_bias_rx from g2-slot 899dbfd8 (f22b9e53): DRC 0, LVS match, Magic 0, netgen match (LU.7 guideline < 3 %).
- Slot flow switch-matrix mode (354bb854, cc282525): g2-slot's slot sheet taken by path; receivers and XIS / XID
  placed; strip nets from the sheet; supply-tied pins to the block taps; 37-pin fan-in on unique grid rows; Metal4
  straps to the block's supply pads; KLayout reference with glue cells flattened. Dry run with a stand-in block:
  routed first attempt, DRC 0, LVS match, Magic 0, netgen match.
- Owner 04:10: bias_dist_pd is redesigned (4 branches per channel), receivers with PMOS outputs; sheets ~05:15.
  Prepared: p3block automatic placer (463e5a9d; today's bias_dist_pd sheet -> 196.7 x 50.4, all checks pass).

## 2026-12-13 (Europe/Berlin) slot with the switch matrix: checked and packaged (05:25 UTC)

- g2-slot 169c15ca (bias_dist_pd redesigned, receivers with gate lines): bias_dist_pd and s16_bias_rx first by the
  automatic placer (963da054), rejected by the owner ("I want common centroid"); rebuilt with l1-pmos-arrays'
  generator pinned 52fd4122 (bd_prims.py): one rot_mirror per gate line, irb / ivcm cascodes on one gate line, end
  dummies; receiver MPR and MN1 / MN2 as matched pieces. bias_dist_pd 198.8 x 92.4, s16_bias_rx 23.8 x 65.8; all checks
  pass (f4a04a26, 603cf34e).
- Aloisius art window (owner 04:55): lower left (1000, 160), 145 x 215, kept free on all layers; DRC 0 with the real
  art placed in a copy.
- l1-logic-macros' s16_switch_matrix dba6c16b (accepted bb20468f) integrated: routed first attempt. First check found
  Via3 errors and supply shorts from my straps covering the matrix's whole supply Metal3 runs; fixed to pad-only straps
  (180bb475). Checks then all pass (7e1d7e65); rcx 3229 devices; clean rebuild byte-identical; package MAKE_PACKAGE ok
  (29a7e536, interface DRC 0 design-rule items). Not pushed to gf180_cm_slot16. Reported to the coordinator.

## 2026-12-13 (Europe/Berlin) bias cluster rework: receivers into bias_dist_pd (owner 06:15 UTC, via the coordinator)

- Base: the coordinator's claude/coordinator-aloisius 15336b31 (my 29a7e536 plus aloisius_art in the art window and
  papst_text with a split vss_5v0 Metal4 plate in band A, both placed by p3slotroute.py; the coordinator's commits
  9a3c866d .. 15336b31). Owner: "why is it so HORRIBLY far away from the bias distribution block?", "Make the
  abomination of s16_bias_rx COMPLETELY go away by absorbing the circuit into properly stretto laid out bias_dist_pd",
  "fix the horrible floorplanning of the Oguey-Aebischer and Banba blocks".
- 1ecd8d81 / 19ffc97e: first cluster proposal (cores beside bias_dist_pd above the switch matrix). Not taken: owner
  06:30 "bias / reference blocks next to the pads" -> sketch v2 (a53112af): bias_dist_pd, bg_core_pd, oa_core_pd,
  pad_ref_rb and the caps west beside the pad strips; matrix, papst_text (nothing underneath) and aloisius_art east.
- 80373417: bias_dist_pd absorbs the three receivers on an interim sheet (169c15ca + s16_bias_rx flattened); each MPR
  one more unit in its legs' array, MPRC a gate line beside it, MN1 / MN2 one NMOS line. 205.8 x 106.4 um, all checks
  pass. 456917bb: pinned to g2-slot's sheet 1c3f2489 (receivers inside, 48 ports, 99 devices; identical to the
  interim sheet); rebuilt, all checks pass.
- Owner 06:40 on papst_text: "metal4 plate a bit bigger than the text, coincident with metal5 and above nofill, the
  fill beneath doesn't matter then". 9d89a35b: no-fill markers over the whole plate; papst_check reports plate area
  outside the markers (0 required).
- Owner 06:50: cores "closer to the pads and to the distribution network"; "start worrying about the width and
  shielding of analog lines". 27b4cefa: sketch v2 with the analog-line plan (plan_sketch.py): band S, a shielded
  bundle of ibias0 / ibias1 / vbias / analog_bus0..3 (1.0 um Metal3, vss guards between, vss planes Metal2 below and
  Metal4 above) from the east pins to the west cluster; line table (from / to, DC current, width, shielding).

## 2026-12-13 (Europe/Berlin) floorplan v2 placed, routed, checked, packaged (owner GO 07:00 UTC)

- Owner 07:00: GO on 27b4cefa, with "the bias blocks could move further west, as can bias_dist_pd" and "Papst can
  move further northeast". Also: "bias_dist_pd is INSUFFICIENT. The s16_bias_rx must get absorbed into matched
  transistor arrays on l1 level."
- f4b13563 (place_v2.py): oa_core_pd R270 + bg_core_pd + both bypass caps between the pad strips, bias_dist_pd east of
  the input strip (x 140), matrix at x 372.4 (26.6 um gap for band S), papst_text northeast beside the art (plate a
  router keep-out, vertical strap to the vss trunk). Overlap check none. BACKANNOTATION 11 / 11.2 (102bbce4, 3ae022ef).
- Receiver array specs sent to l1-pmos-arrays and l1-nmos-arrays; the list in BACKANNOTATION 11 for g2-slot.
- 5638603c: routed on the first attempt. 531e8834 checks: KLayout DRC 0 (after one fix: a single NDMY box over the
  whole papst plate broke DE.3, so PMNDMY over all of it and NDMY as the cell has it), LVS match with ports, negative
  fails, Magic DRC 0, netgen match, LU.3 12.78 / LU.4 14.02 um, LU.7 7.7 / 7.6 %, art window and papst clean, strip
  probe match. md5 984e4e9a. rcx 3205 X / 12362 R / 17998 C, pex 11854 C (31a5df20). Package f49be722 (MAKE_PACKAGE ok,
  view LVS PASS both pads, interface DRC 0 design-rule items). Clean rebuild byte-identical (d79a26ea).

## 2026-12-13 (Europe/Berlin) bias_dist_pd from l1 matched arrays

- 4529550b / 1648bc01: receivers' PMOS from l1-pmos-arrays 3fec6251 (bd_rxh0_pmos / bd_rxh1_pmos / bd_rxe_pmos,
  pinned in p3prims PMOS_RX); NMOS interim. 207.2 x 131.6 um, all checks pass. fabf2cc5: rows reordered, 207.2 x 106.4.
- l1-nmos-arrays relayed the owner's verdict on the NMOS receiver cell ("the switch transistor in bd_rx_nmos_sw has
  ABSOLUTELY NO BUSINESS TO BE IN THE GUARD RING", "bd_rx_nmos MUST NOT BE A SEPARATE MACRO"): bd_rx_nmos_sw retired,
  MSN / MSP single transistors (mine), one combined NMOS array proposed.
- Confirmed the PMOS end-dummy list to g2-slot; 7dc101cc: pinned to g2-slot d86fbc7b (all dummies on the sheet, no
  added cards), layout XOR 0 against fabf2cc5, all checks pass.
- Interim slot pass with this block started (25c25053) and stopped on the coordinator's word: one pass with all three
  blocks. d08b50c5: s16_switch_matrix pinned to l1-logic-macros cba81ac7 (272.3 x 162.8 um; pin edges agreed by
  message), placement render, no slot pass.
- g2-slot 2ccae785 (vcm from the bandgap only): c9fb387a bd_oa_mirror with four legs x 20; 81d80882 bias_dist_pd with
  l1-pmos-arrays 537fa1d4 (no ivcm legs) and placer options above / beside: 202.3 x 91.7 um, all checks pass.
- 2561a22f: switch matrix pinned to 3c636399 (decoder en_bg = valid, g2-slot 5957df7b; outline and pins as cba81ac7).

## 2026-12-13 (Europe/Berlin) final slot pass: band S, combined NMOS, matrix 3c636399 (owner 09:38 UTC)

- Owner via the coordinator: band S option (a), all 7 lines, Metal1 crossings under the vss Metal2 plane; the
  combined NMOS array OK; disabled-slot current 656 nA on vdd_3v3 accepted, no power gating.
- 77ff1b6c / 053fab2e: band_s.py (15 tracks at 1.4 um, guards fill every gap, Metal2 / Metal4 vss planes, guard-plane
  vias, Metal4 straps into the vss trunk; router keep-out on Metal2 / Metal3); exits p3_bsi / p3_bsb. Matrix at x 379.4.
  15513ed2 / cc3afaea: ibias exits west on Metal1 to Metal2 terminals at x 344.05 (a Metal1 terminal inside the band
  was unreachable for the router).
- f6df593a: bias_dist_pd with l1-nmos-arrays bd_nmos d7110607: 202.3 x 93.8 um, all checks pass.
- 096c3984: routed on the first attempt. First check failed: M2.1 / M2.2a x 10 and an ibias0 / ibias1 short (1 um
  Metal2 terminal pads too close to the router's wires). d6e64fca: terminals equal to the router's 0.38 um node, one
  Via1.
- 912c4d91 checks: KLayout DRC 0, LVS match (ports, joined none), negative fails, Magic DRC 0, netgen match, LU.3
  12.78 / LU.4 14.02 um, LU.7 7.6 / 7.5 %, art window / papst / pad rails / harness strips clean, strip probe match.
  slot_16.gds md5 7ca0de4a.
- 1a812330: rcx 3144 X / 11525 R / 14816 C, pex 9219 C; package MAKE_PACKAGE ok, view LVS PASS both pads, interface DRC
  0 design-rule items (27 fill / density); clean rebuild byte-identical. Reported to the coordinator. Not pushed to
  gf180_cm_slot16.

## 2026-12-13 (Europe/Berlin) handover to Tim (gf180_cm_slot16 main d5da800, 10:53 UTC)

- The owner handed over tatzelbrumm/gf180_cm_slot16 main d5da800: final/gds/slot_16.gds md5 7ca0de4a, i.e. this
  session's 1a812330 slot, built from migration 60a0245f. Not my push.

## 2026-12-13 (Europe/Berlin) MSLOT5.1 fix after the handover (owner go 16:48 UTC, via the coordinator)

- Harness runs 13 / 14, chip DRC: inside slot 16 only MSLOT5.1. Cause: slot 16's vdd_5v0 Metal5 riser and pin pad
  merge with the frame's solid Metal5 (to slot x 1290.86) into a 44.86 um plate with no slot.
- 24c56c7b: a 3 um gap x 1263 .. 1266, y 262 .. 342 splits it (pad + frame 24.86 um, riser 17 um); bridges below and
  above keep the connection (plan_r.py). mslot_context.py cuts the frame around slot 16 from the run-14 GDS and runs
  KLayout decks=mslot: before 1 item (1246 .. 1290.86 x 251.145 .. 352.985), after none.
- 8d67bc97 checks: KLayout DRC 0, LVS match, negative fails, Magic DRC 0, netgen match, LU unchanged, art / papst /
  rails / strips clean, strip probe match; md5 1c2fb82b. 35deb5ff: package OK, rcx / pex unchanged, clean rebuild
  byte-identical. Reported. Accepted by the coordinator and merged into migration (17542386); not pushed to
  gf180_cm_slot16 (main stays d5da800).

## 2026-12-14 (Europe/Berlin) frozen at handover/slot16-d5da800/l2-slot

- Owner (via the coordinator, 17:42 UTC): tag every agent's state at d5da800 and log / chat-log the activities. The
  coordinator made the freeze branch handover/slot16-d5da800/l2-slot at 1a812330 (2026-12-13 10:22:12 UTC; the tag
  push was refused by the git proxy); `git ls-remote` shows it at 1a8123301eab. claude/l2-slot tip 35deb5ff (the
  MSLOT5.1 fix, after the handover). Manifest: sudelbuecher/logs/migration/coordinator/HANDOVER_d5da800_STATE.md.
- This RUNLOG brought up to date; chat log re-exported (main session and one subagent); no design work, no new runs.
- Frozen at handover/slot16-d5da800/l2-slot.

## 2026-12-15 (Europe/Berlin) vdd_5v0 Metal5 connection 20 um wide in the generator (Tim; owner "Redo Tim's way", coordinator 23:36 UTC)

- Tim: "move the bottom edge of that connection up so that all of the wire is 20um wide" (the slot's vdd_5v0 Metal5
  riser + pin pad with the frame's Metal5 over 30 x 30 um without slots). On claude/l2-slot from 35deb5ff, generator only
  (plan_r.py, p3slotroute.supplies): the 3 um gap of 24c56c7b dropped; pin bar x 1246 .. 1274.25, y 332.985 .. 352.985;
  riser x 1246 .. 1266 from y 332.985 to the trunk; the wrapper's Metal5 pin (x 1269.94 .. 1274.25, y 251.145 .. 352.985)
  drawn only where the bar is (plan_r.M5_PIN_Y); label vdd_5v0 at (1273.095, 342.985), inside the bar and the wrapper pin.
- 8e24d450 (fix, md5 9b79433c), a2f696a8 (checks, package), 4e79dbd5 (SLOT_16.md). Frame SLOT16_GDS gf180_cm_slot16 @
  0033b25. Route re-run: routed GDS geometry XOR 0 against 35deb5ff (only GDS timestamps and time_s differed, so the
  committed routed files stay those of 35deb5ff); XOR of slot_16 against 35deb5ff: Metal5 only, x 1246 .. 1274.25,
  y 251.145 .. 342.
- Checks: KLayout DRC 0, LVS match (ports True, joined none), negative fails, Magic DRC 0, netgen match, LU.3 12.78 /
  LU.4 14.02 um, LU.7 7.6 / 7.5 % (report identical), art / papst / rails / strips clean, strip probe match; in-context
  MSLOT (run-14 frame cut) none; clean-worktree rebuild byte-identical; rcx 3144 X / 11525 R / 14816 C, pex 9219 C;
  package MAKE_PACKAGE ok, view LVS PASS both pads, interface DRC 0 design-rule items.
- Against the coordinator's interim patch (b4e548f2, gf180_cm_slot16 main 197fb68): XOR 0 on every layer, all 4282
  labels equal, same cells and top instances; bytes differ (other writer). Not pushed to gf180_cm_slot16 or migration.
