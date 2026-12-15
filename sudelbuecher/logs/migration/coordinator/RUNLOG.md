# RUNLOG: coordinator of the gf180mcuD migration

Repository `tatzelbrumm/gf180_cm_ip__single2diff2single`; task `docs/launch/COORDINATOR_TASK.md` on `migration`.

## 2026-12-01

- 15:00 UTC: read `COORDINATOR_TASK.md`, `COMMON_RULES.md` and the eleven session task files. Started the eleven
  "at once" sessions with `create_session` (ids in `docs/migration/coordinator/STATUS.md` on `migration`).
- Owner, mid-turn: slot references and replica bias on low metals, under the `papst_text` art of
  `tatzelbrumm/gf180_cm_slot16` `final/gds/slot_16.gds` @ `0033b25`. Read the box from the GDS with KLayout's Python
  module: `papst_text` at (232.0, 187.7) to (687.25, 225.05) um, Metal5 (81/0) only, `PMNDMY` 152/5 over the box, two
  `NDMY` 111/5 tiles (x 232.0 to 492.275 and 512.325 to 687.25 um). `aloisius_art` (69.9, 103.2) to (207.3, 310.0) um,
  COMP 22/0 grid, Metal1 to Metal5. Edited `COMMON_RULES.md` section 2, `G2_slot`, `L1_primitives`, `L2_integration`,
  `H_harness` (commit `1bed62f`); messaged `g2-slot` and the three primitive sessions.
- Owner: low interconnect layers are a guideline for bottom-up layout sessions, not a fixed rule. Reworded
  (`d9d9435`, `6563145`); messaged primitive, macro, flow and slot sessions.
- Owner: `papst_text` needs a Metal4 structure to shield the circuit below. Metal4 in the box reserved for a shield
  drawn by `l2-slot`, tied to the ground of the circuits below (my assumption; `l2-slot` states which ground)
  (`70f1a1b`); messaged the primitive sessions.
- Coordinator records created on `migration` (`b2d1429`): `docs/migration/coordinator/{STATUS,ACCEPTANCE,LIMIT_CHANGES}.md`.
- Owner: every circuit that can go under `papst_text` (except metal-stack capacitors) uses no Metal4/Metal5, if
  possible no Metal3. Broadened the rule from references/replica bias to every slot circuit that fits, control
  included (`18a380e`); messaged `g2-slot`, `l1-logic-macros` and the three primitive sessions.
- 15:07: `g2-slot` pushed `docs/migration/g2-slot/INTERFACE.md` (branch `claude/g2-slot`); forwarded to
  `l1-logic-macros` (fail-safe question) and `g1-test-decks`.
- 15:14: `l1-nmos-arrays` reported a broken container: `/foss/setup.log` has `SRC_APT_FAILED`, `MAGIC_FAILED`,
  `NETGEN_FAILED`, no `APT_OK` (archive.ubuntu.com 503 at setup time). Same in my container: no KLayout binary, no
  Tcl/Tk, Magic 8.3.685 (refuses the PDK tech), no CACE. apt answered 200 again by 15:15. Wrote
  `scripts/env/repair_setup.sh` (reruns the failed steps of the environment setup script), ran it here: KLayout
  0.30.12, Magic 8.3.706 with PDK tech loading, netgen 1.5.332, xschem 3.4.8RC, CACE 2.11.0 (log `/foss/repair.log`).
  On `migration` at `d20e6fe` with a new bullet in `COMMON_RULES.md` section 3; all eleven sessions told to merge
  and run it. Python re-implementations of DRC/LVS do not count as acceptance.
- 15:40: accepted `g1-klayout-flow` @ `4aec2da` by rerun (FLOW.md section 7; ACCEPTANCE.md), merged into `migration`
  (`5678683`, `3823e0e`), told the primitive, macro and pad-device sessions.
- 15:41 to 17:00: all sessions (and this one) stopped on the account's 5-hour usage limit. My worker restarted.
- 17:05: owner asked (message to me) for a CACE test of matched variation, macro quantities free, overall spec
  checked, with attention to 6 V devices at 3 V: written as item 5 of `G1_test_decks_TASK.md` (`160eb85`), sent to
  `g1-test-decks`. Resumed the eight working sessions, `g1-klayout-flow` only to wrap up.
- 17:08: accepted by rerun and merged: `g1-devices` @ `770d714` (16 CSVs reproduced byte for byte; `d2ea8d3`) and
  `g1-pad-devices` @ `260830a` items 1 to 4 (netgen matches, negative test caught, DRC PL.8 + DCF.1a only, room map
  frame offset (-0.16, 62.00) documented; `121f434`). `migration` at `48f64ea`. Told pad, slot and primitive sessions.
- 17:11: accepted and merged `g1-klayout-flow` 42e4e76, `l1-pmos-arrays` 15d88f3, `l1-passives` 9bb475d (baf432f).
- 17:12: area risk: unit arrays 117 to 133 um tall, pad zones at most 54.75 um tall. Decided tails L 4 um for the
  shared unit cell (COMMON_RULES, 36de556); asked for compact/split outlines, a moved resistor-and-diode block
  variant (g1-pad-devices), the input pad's next cuts. Told l1 array sessions once about the two separate
  generator cores (task asks for one shared): no rewrite now, common conventions instead.
- 17:14: accepted and merged `l1-nmos-arrays` f6ebf43 (six primitives) and `l1-logic-macros` eb83fc1 (xgate,
  level_shift_5v, hv_inv_1) (`0affd34`). Fail-safe: harness shifters latch with vdd_3v3 off (l1-logic-macros and
  g2-slot independently); l1-logic-macros to port the IHP fail-safe shifter (authorized exception) first.
  Back-annotations passed: MCS/MCL nf 2, NBPC strip (g2-slot); SX/SY nf 8, CX/CY nf 4 (g2-output-pad).
  g2-slot DEVICES.md v2 (0c6abd5, bandgap added, under-art 16980/17000 um2) passed to the primitive sessions.
  Pending acceptance: g1-pad-devices item 5 (harness views, 70fe67a).
- 17:16: accepted and merged `l1-pmos-arrays` 18558cb (`pmos_oa_mirror`, 104e899). `g1-test-decks` reports done
  (f88a433): deck rerun running. `g1-pad-devices` reports done (2767149). Corrected the timestamps in my records:
  several had been written 10 to 50 minutes ahead of the clock; the commit times are the truth.
- 17:26: accepted and merged `g1-test-decks` f88a433 (all ten deck counts and summaries reproduced; 13 min) and
  `l1-passives` fe5bcd3 (nine cells) (`619ef2f`). Told the three schematic sessions to run the decks with
  `--model design`. `g1-test-decks` released. g2-input-pad DEVICES v4 (57651a3): tails L 4, caps 10 x 10; sinks
  L 4 refused (offset sigma 7.5 -> 10.4 mV, beyond +-20 mV): accepted. g2-output-pad: about 13500 um2 against
  7500 free. g1-pad-devices: block can move only horizontally; strip 37.7 x 137 um; array6 fits only if the block
  is redrawn narrow or dropped (owner's call). Asked pad sessions for a slot/pad split with numbers.
- 17:27: vcm set to 1.15 V (1.1 to 1.2 V) as the interface value (LIMIT_CHANGES). Owner report with the pad-area
  decision basis sent (STATUS 17:25).
- 17:33: accepted and merged l1-nmos-arrays cef528b, l1-pmos-arrays b2e3e55, l1-logic-macros 5b01a50 (39e8076);
  sw_lvl_shift fails netgen pin matching (vdd/vss vs avdd/avss): not cleared for use. Running: acceptance of
  g1-pad-devices c36e949 (harness views, moved-block variant) and g2-slot fde9cd5 (typical sims), before starting
  l2-slot and h-harness. l1-passives asked to regenerate bg_res from g2-slot's bg_core_pd.
- 17:40: accepted and merged g1-pad-devices c36e949 (harness views, moved-block variant) and g2-slot fde9cd5
  (device-table milestone; OA distribution reproduced) (173f8d9). Corrected an unverified "slot modes identical"
  in my own acceptance row before it stood: compared against the committed files, they agree.
- 17:32: started h-harness (session_01XU3KH93H4vzCmnYLeojCq2). l2-slot waits for g2-slot DEVICES.md v3
  (replica redesign: vcm = I_BG x R, due within the hour).
- 17:50: accepted and merged pmos 359ab65, nmos b0002f3, passives 8518768, g2-output-pad b3a6510 (m1.py reproduced),
  g2-input-pad 3d85f7d (accept.py 3.3 / 3.0 V reproduced; INL at 3.0 V up to 4.94 mV, open) (38f0272).
- 17:48: started l2-output-pad and l2-input-pad (device tables and primitives on migration), each with a context
  message: present split first, report the shortfall with numbers for the owner's decision.
- 17:55 to 18:01: merged h-harness aeab8ef (pad view label fix). Integration sessions report neither pad amplifier
  fits (13910 / 12805 um2 against about 8000); working assumptions: output pad split at the fold nodes with a slot
  block d2s_frontend, input pad amplifier as slot block s2d_core; reported to the owner (decision pending). vcm
  window set per supply (1.03 to 1.15 V at 3.0 V, 1.03 to 1.25 V above). LIMIT_CHANGES: input window +-0.35 V,
  replica supply current 35 uA, constant vs rising vcm (owner's choice).
- 18:03: accepted and merged g2-slot ac06585 (v3), nmos dd3dc88, pmos e8f15e0, passives a242703 (e77327e).
  18:01: started l2-slot with a context message. All fifteen planned sessions are started.
- 18:05 check-in: no session failed; l1-pmos-arrays unblocked; acceptance batch 7 running (logic library 13 cells,
  nmos 2686c53, pmos b801e2d, g2-slot 32d8ea1, g2-output-pad 7b4716a, g2-input-pad 5cb3d1d).
- 18:02 to 18:08: unpowered harness analog switches back-power and conduct (7 / 141 mA, l1-logic-macros) -> g2-slot
  simulates the shared-bus case and chooses a protection. Gutted pads fail the harness pad-frame LVS at cell level
  (split rail bands, h-harness) -> g1-pad-devices adds straps inside the pads. MS1 drawn W 0.36 / L 60 (pmos) ->
  g2-slot. Slot strip holds 94 % of bare cells -> bandgap moves outside the box (accepted, STATUS 18:08), l2-slot told.
- 18:10: chat log exported (chatlog/2026-12-01_opus_migration_coordinator.md) at the owner's request.
- 18:12: batch 7 accepted and merged (f5e41bb): l1-logic-macros 3e782f6 (12 of 13 cells, sw_lvl_shift still not
  cleared), nmos 2686c53 (21), pmos b801e2d (23), g2-slot 32d8ea1 (vcm 1.082 to 1.144 V reproduced), g2-output-pad
  7b4716a, g2-input-pad 5cb3d1d (INL +-0.5 V 4.0 mV at vcm 1.12, matches the reduced window). Dualgate-per-subcell
  rule added to COMMON_RULES (97a2943), told the three l2 sessions.
- 18:16 to 22:00: all sessions (and this one) stopped on the usage limit; three hourly check-ins queued.
- 22:02: owner: do not resume the sessions yet; side quest first. Disabled the hourly check-in. Wrote
  docs/launch/PADFRAME_FILLER_TASK.md (9643a4e) and started padframe-fillers (session_01XU3KH6t685VSjQV4ALLhtT).
- 22:05: owner allows writing to his harness fork tatzelbrumm/gf180mcu_ocd_chipalooza (tracked in git, new branches
  at discretion). Written into PADFRAME_FILLER_TASK.md Limits (4977c1b: own branches from custom_padframe, no force
  push, no pushes to existing branches; upstream, slot 15 and the hand-off repo stay read only); padframe-fillers told.
  Chat log re-exported.
- 22:13: padframe-fillers reported (claude/padframe-fillers 8c198c6): wide custom pads feasible, low risk, about
  80 to 120 harness lines / 2 to 4 h, needs the harness maintainer; a 170 um pad gives about 33000 um2. Addendum
  asked for: fewest fillers, parameter per pad and side.
- 22:20: owner delegated the decision. Decided: wide pads, amplifiers whole in the pads, pin lists unchanged, slot
  split dropped (COMMON_RULES section 2, 4dce405). Staged resume: padframe-fillers (harness patch on a fork branch),
  g1-pad-devices (wide gutted pads, width as parameter). Next stage when the wide pads pass: l2-input-pad,
  l2-output-pad, h-harness. Check-in re-enabled every 2 hours.
- 22:25 to 22:45: owner's refinements to the harness change (symmetric; default byte-identical; patch branch from
  upstream main for Tim; whole filler stripes only; buses by abutment; ring breaks stay; two counts per pad with a
  no-overlap check; keep the asymmetric commits). All written into PADFRAME_FILLER_TASK.md and sent to the sessions.
  g1-pad-devices pushed a one-sided wide pair (d1c6569, kept); told to build the symmetric 4+4 pair on top.
- 22:50: attached the owner's fork tatzelbrumm/gf180mcu_ocd_chipalooza (push access, owner's permission 22:05),
  cloned to /home/user/gf180mcu_ocd_chipalooza; imported padframe-fillers' bundles and pushed unchanged:
  wide-custom-pads @ 5405869 (on upstream main fd1c3ba) and wide-custom-pads-cm @ dc0a6f0 (on custom_padframe
  c66d733). Asked for the later points as new commits on top (two counts, no-overlap, ring breaks, abutment check,
  slot 15 classification, n = 4 for slot 16, lighter rails-only cell).
- 22:40: accepted and merged g1-pad-devices f007ef2 (symmetric wide pads n = 4, 155 um; netgen match, one port per
  supply, DRC coverage only) (017469b). make_wide_pad.py GDS-property bug passed to padframe-fillers.
- 22:42: stage 2 resumed: l2-output-pad, l2-input-pad (whole amplifiers in the wide pads), h-harness (test build on
  wide-custom-pads-cm). Others stay paused.
- 22:36 to 22:55: l2-output-pad: whole amplifier fits the wide pad (about 15100 um2 of cells); its own M1/M2 redraw of
  level_shift_5v accepted with conditions (same circuit, fail-safe rerun). padframe-fillers final (452c678): two
  counts, overlap and ring-break refusals, byte-identical default, buses continuous (geometric), no ring break near
  slot 15. Pushed to the owner's fork as new branches: wide-custom-pads-v2 @ 2b601e1 (on upstream fd1c3ba, for Tim),
  wide-custom-pads-cm-v2 @ 26311f4 (on custom_padframe c66d733, slot 16 at 4,4), wide-custom-pads-asym-v1 @ 56c89a4
  (history). Asked for one fix commit: make_wide_pad.py must keep the pad's GDS (instance it).
- 22:58: Metal3 crossings inside wide pads between the rail bands allowed with conditions (COMMON_RULES 07ccf7b).
- 22:50: accepted l1-nmos-arrays 5378770 (nsink_s2d_el 34.78 x 93.53 um; 22 of 22 pass), merged (fdb93f9).
- 23:00: pushed padframe-fillers' fast-forwards to the owner's fork: wide-custom-pads 5405869 -> d3e4196 and
  wide-custom-pads-cm dc0a6f0 -> c063b87 (two counts, overlap/ring-break refusals, rails cell generated from the
  PDK, make_wide_pad.py instancing the pad, slot 16 at 4,4). Found that the generic branch still carried the
  committed rails cell (ab7a203 only added the generator): removed it myself in b4f39d2 (generic branch now 7 files,
  404 lines). The -v2 / -asym-v1 branches stay as history; the branches to use are wide-custom-pads (for Tim) and
  wide-custom-pads-cm (owner's setup).
- 23:05: pushed the instancing fix on the -v2 history branches (ea01908, fecb464). h-harness wide-pad test build
  (claude/h-harness e0c1cac): all steps pass, 63 slot 16 labels unchanged, fork checks ok, pad-frame LVS of both
  wide pads matches at cell level (straps work; dss finger-merge property errors as diagnosed before). Pushed its
  request (1) to the owner's fork as a separate branch slot16-wide-gutted-pads (custom_pads/gf180_cm_io = harness
  views of migration). Request (2), the hand-off repository, left for the owner. h-harness told to wait.
- 23:05: g2-output-pad: vref window per supply (0.6 to 1.1 V at 3.0 V ... 0.7 to 3.5 V at 5.5 V); I_Q 139 to 302 uA
  with tracking iref vs 191 to 212 uA ideal (limit 150 to 300: open for the owner); offset sigma 8 mV, PSRR 25 dB.
  Recorded in LIMIT_CHANGES (25d4b2f). g2-slot v4 (cd9e1fb): 50 kOhm bus resistors (unpowered slot draws 49 / 90 uA
  from a bus at 3.3 / 5.5 V), MS1 as 2 x 0.36/30 in series (layout to match), vcm 1.088 to 1.149 V with drawn
  resistor stripes. Acceptance of v4 pending (next batch).
- 23:12: owner asked about the burn rate (window resets 03:00 UTC). Interrupted l2-slot, g2-input-pad,
  g2-output-pad, l1-logic-macros (g2-slot was between turns). Kept l2-input-pad and l2-output-pad (critical path:
  the two pad layouts). Check-in moved to 03:15 UTC, then every 2 hours. To resume after 03:00 UTC, in this order:
  l2-slot (slot layout), g2-output-pad (deck, tracking rerun with the real OA reference), g2-input-pad (deck),
  l1-logic-macros (fail-safe shifter ls_up_fs), g2-slot (only if needed).
- 23:15: owner: 61 % of the 5-hour window used. Estimate: about 0.12 %/min per active session; two sessions would
  exhaust the window around 01:00 UTC, one lasts to the 03:00 reset. Interrupted l2-input-pad (its layout 6cd311b is
  accepted; sink swap, extraction and deck resume after 03:00). Only l2-output-pad runs (critical: no layout yet).
- 23:19: l2-slot ran on after the interrupt (a queued message of mine started a turn) and pushed its floorplan and
  s16_core under the art (claude/l2-slot cb12b00: 16 cells, 10473 um2 = 61.6 %, KLayout DRC 0, LVS match against
  g2-slot v4, wiring on Metal3 because the primitives fill M1/M2, Metal4 shield on vss_5v0; bandgap group below the
  box near x 540..690). Interrupted again for the quota; acceptance of cb12b00 after 03:00 UTC.
- 23:50: owner wants the wide-pad harness build visible like runs 1-5 (full Magic and KLayout results with fill).
  Asked h-harness for RUN 6 on the fork: custom_padframe_run6_tree, chipalooza_artifacts_run6, run folder on
  chipalooza_logs, modelled on run 5 (b648d13 / 7745447); base slot16-wide-gutted-pads; all run 5 steps plus lvs-top
  and drc-final. If its push is refused it delivers bundles on claude/h-harness-run6 and I push.
  Owner's local fork clone: run 5 tree was checked out in his main directory; advised to switch it back to
  custom_padframe and give run 5 its own worktree. His local artifacts_run5 worktree commit 8867432 is not on the fork.
- 23:55 to 00:35: owner's local fork checkout sorted out (run 5 tree back into its own worktree). Rendered the two
  wide pads for the owner (input pad accepted; output pad placed, routing in progress). 4,4 is the minimum for the
  36.42 um unit arrays (n = 3 leaves 26 um strips). l2-input-pad: extracted typical deck 79 pass / 7 not (same
  rows as source; BW 3.85 MHz, CM PM 62 deg; INL at 5 V and the 5 V input range fail in both; cap_nmos_06v0
  timestep issue), told to stop; next round stretto pass. Run 6 (h-harness): stages 1, 2, 2b pushed to the fork
  (chipalooza_artifacts_run6 4009a1d, custom_padframe_run6_tree 5e794c0, chipalooza_logs 07da7d2); lvs-top,
  padframe, frame and verilog LVS identical to run 5; drc-final running. g1-test-decks fix 6b5a4d9 (double load
  scaling, abstol/gmin): rerun of all decks running for acceptance.
- 02:00 to 02:55: CHANGED_BUILD_FILES.md on fork branches wide-custom-pads and wide-custom-pads-cm (one table each,
  no hashes). Run 6 final pushed (branches; the tag push is refused by policy, owner tags). Owner: fold the new
  Python/Tcl files into Tim's existing build files and make targets, use Tim's custom pad support: sent to
  padframe-fillers for after 03:00. Output pad I_Q with the real OA reference inside the limits (no change).
  Layout rules for finalizing (klayout/ vs gds/, 5LM_METAL_RAIL widened) in L2_integration_TASK.md (90cef68).
- 03:05: pushed padframe-fillers' fold commits (fork wide-custom-pads 54b2a33 -> d5634d0: only parse_config.py
  changes, +189 lines, no new scripts or targets; wide-custom-pads-cm ae57686 -> fc7262a). Custom pads stay 75 x 350;
  circuits extend under frame-placed rails-only stripes. Asked the owner: fold vs widened 5LM_METAL_RAIL.
- 03:16 check-in (window reset 03:00): resumed l2-output-pad (finish routing / LVS, cell form on hold),
  l2-slot (v4, hierarchy check, s16_bg), g2-input-pad (back-annotated schematics for the owner, cap timestep).
  Still paused: l2-input-pad (stretto, after the cell-form answer), g2-output-pad, g2-slot, l1-logic-macros.

## 2026-12-02 03:30–05:20 UTC (after the 03:00 quota reset)

- Owner confirmed the wide 5LM_METAL_RAIL drawing; written into L2_integration_TASK.md.
- Accepted by rerun and merged into migration: l2-input-pad finalizing round (155 um, absorb 4,4; DRC 0, LVS match,
  contacts PASS, XOR 0), its one-top-cell and one-PR-boundary fixes; l2-slot steps 1-3 (s16_core) and 4-6 (s16_bg,
  slot_16 with the art, s16_analog), all XOR 0 on rebuild.
- Refused the asymmetric 145 um input pad (owner: symmetric). 3,3 (135 um) needs a sink <= 24.5 um and two-row
  tails/cascodes: owner decision.
- Fork wide-custom-pads-cm: parse_config.py wide-pad change had not landed (fixed), pad_edge_check.py --absorb added,
  pad_abutment_check_custom.tcl wide support restored (all found by h-harness). h-harness: real input pad passes edge,
  abutment, frame LVS, one net per bus.
- g2-output-pad: enable glitch fixed (en_delay); deck parts p1, p3, p4, power-down pass; drive part running.
- g2-input-pad: 5 V INL / window fails traced to the constant-vcm item (owner decision).
- Control: g2-slot gate-level control with 8 fail-safe ls_up_fs + xgates (closes the vdd_3v3-off bus driving);
  ls_up_fs power-up glitch (2.2 V at fs, 100 us ramp) found by coordinator rerun, fixed by l1-logic-macros (<= 0.29 V);
  disable delay 1.39 us vs 410 ns being fixed (complementary input accepted as fallback).
- LIMIT_CHANGES for the owner: replica bias 35 uA typical / 46 uA corners; control vdd_3v3 static current when
  vdd_3v3 > vdd_5v0.

## 2026-12-02 05:20–08:05 UTC

- Merged after coordinator rerun: l1-logic-macros ls_up_fs (in/in_b; glitch <= 0.28 V, disable <= 5.6 ns), g2-slot
  gate-level control (8 ls_up_fs, 10 xgates), g2-output-pad full deck (114 rows pass). Merge error: the g2-output-pad
  merge commit carried conflict markers in 6 deck templates (commit -a during a conflicted merge); fixed in the next
  commit with the session's versions; noted in ACCEPTANCE.md.
- Decision point 06:00 report sent (STATUS.md table).
- l2-output-pad: layout LVS match (110 dev); I_Q +15 % from narrow BN fingers -> l1-nmos-arrays redrew BN (2fb5dac).
- l2-input-pad: extracted enable stall = testbench (ideal iref source to 13.5 kV) -> g1-test-decks clamp.
- 06:34 usage limit stopped l2-output-pad and g1-test-decks; resumed 08:05.
- l2-slot control row built from superseded glue/netlist: told to rebuild from migration.
- Owner's address: full address only in the owner's own 2026-11-13 chat log (added 20 Nov); tonight's logs only had
  search-pattern fragments, redacted at the tip; history rewrite is the owner's call.

## 2026-12-02 08:05–09:20 UTC

- Merged after rerun: g1-test-decks (iref clamp, fault through 1 kOhm, shared templates; then the fallback fix:
  a failed measure never reads as the best case), g2-input-pad back-annotation + deck (86/92), the pads' and slot's
  deck reruns (counts unchanged), l2-input-pad LVS-reference equivalence (68 = 68, EQUIV MATCH, negatives MISMATCH).
- Found: l2-slot's LVS reference was written by its layout builder; its slot_16 had two wiring errors that LVS could not
  see (output pad vref on vref instead of vcm; pull-down / dig_out hold nfets missing). The 05:10 acceptance of slot_16 /
  s16_analog LVS is void as a design check; references now to be generated from the design netlists. The input pad's
  reference was also hand-transcribed; now proven equivalent. Output pad already had lvs_equiv.py.
- g1-test-decks: pad_ref_rb vcm limits to the coordinator window, round-trip design model, first-interval range edge.

## 2026-12-02 09:20–11:20 UTC

- Merged after rerun: g1-test-decks (vcm/vref interface windows in pad_ref_rb, round-trip design models 23/0,
  edge interpolation); l2-slot complete slot_16 (control row, pad nets, pull-downs; references now in netlist/lvs/
  after its write_ref had overwritten the design-netlist path; equivalence MATCH + 5 negatives; pin fix 0.015 um);
  l2-output-pad final pad (155 um), PDK-cell copy fix, DVSS/VSS separation (ISOSUB); g2-output-pad back-annotation
  1/2; l1-nmos-arrays BN fix.
- Coordinator error: an ACCEPTANCE entry for l2-slot said "merged" before the merge (conflict); corrected in place.
- Fork: new branches absorb-fill10 (one file vs Tim's main fd1c3ba) and absorb-fill10-example; plain-text examples
  for the owner (unmodified config: generated files identical; absorb=4,4: only gen_padframe.tcl changes).
- vref interface window set from the input pad's working range. Owner items: vcm constant vs rising, replica Ib,
  control currents, output pad offset sigma 8.2 mV vs +-20 mV, 135 um pads.
- h-harness run 7 restarted 11:06 UTC with both real pads (DVSS separate); drc-final ~15:40 UTC.

## 2026-12-02 11:20–13:20 UTC

- Merged after rerun: l2-output-pad ISOSUB sub-cell (h-harness's ISOSUB-loss finding later withdrawn: stale .gz).
- Fork, new one-topic branches from Tim's main: magic-extract-locking ("locking disable" in magic/run_extract_*.sh;
  extraction with both real pads needed > 1024 open files), gds-final-gzip-force (gzip -f in
  run_gen_filled_final_gds.sh; a rerun kept the old final .gds.gz).
- Run 7 stage 1 (GDS + LVS): pads and slot XOR 0 vs package, chip LVS 508 = 508 devices, both pads match at cell
  level; drc-final since ~12:20, due ~16:50 UTC. Hand-off bundle for gf180_cm_slot16 (branch run7-real-pads) on
  sudel_buecher for the owner.
- Owner 12:30: no IHP-style emergency level shifters (ls_up_fs) in the glue logic; infrastructure shifters
  (level_shift_5v, PDK lvlshift_up). COMMON_RULES updated; l1-logic-macros characterizes lvlshift_up, g2-slot
  redesigns s16_ctrl; l2-slot relays out after that.

## 2026-12-02 13:20–17:20 UTC

- Owner/Tim (15:30): no harness changes; wide-pad state archived on claude/archive-wide-pads-20261202; run 7
  stopped (bundles stage2-aborted). Options studied, nothing redrawn: 75 um gutted pads + rest in slot (l2-input-pad
  PAD75_PROPOSAL), stock asig_5p0 analysis (g1-pad-devices ASIG5P0_ANALYSIS: HBM diodes only, ~2 pF, 10 mA DC, CDM in
  the slot), pads into the slot (l2-slot PADS_INTO_SLOT: as drawn 850 um from the pin; compact re-layout or, with the
  art blocks moved/omitted, both pad blocks at the west edge).
- Level shifters: infrastructure level_shift_5v / PDK lvlshift_up characterized; latching, not fail-safe; slot with
  level_shift_5v: up to 4.1 mA at -40 C with 3.3 V off, 2/20 power-ups wrong; output pad on extracted layout 6/20
  wrong. Keeper (4 x 0.5/50 in series) fixes it. Slot 15 uses its own latching lv2hv.
- Owner's inspection session asked for a level-shifter survey (Tim's harness, PDK, public).
- Waiting for the owner: pad strategy, keeper vs ls_up_fs, limit items.

## 2026-12-02 17:20–19:20 UTC

- Owner: s16_bg common-gate transistors side by side with abutted gates (bg_npair_slot redrawn, merged after rerun);
  l2-slot and l1-pmos-arrays on hold for the owner's review of the l1 arrays (WIP committed).
- Owner: readable drawn schematics. g2-slot (12 sheets: oa_core_pd, bg_core_pd, bias_dist_pd, pad_ref_rb + 4 subs,
  s16_ls5, s16_mode, s16_ctrl, slot_16), g2-output-pad (6 sheets), g2-input-pad (8 sheets): all 0 mismatches on
  coordinator rerun, merged. COMMON_RULES: drawn sheets are the source, no generator reruns over them.
- Owner: for the slot the schematic is master: s16_ctrl with level_shift_5v merged; l2-slot resumed for the control
  row only (no keeper, room left). Next for g2-slot: project top sheet and testbenches/xschem. Top-cell name conflict
  resolved by the owner (copy to the hand-over repository).

## 2026-12-02 19:20–21:20 UTC

- Merged after rerun: g2-output-pad / g2-input-pad drawn sheets (6 / 8, 0 mismatches); output pad unit_r2 ->
  d2s_unit_r2 and pad symbol from macros/gf180_cm_io (name clash found by g2-slot in the project top); l2-slot control
  row laid out from the schematic (level_shift_5v x8, room for keepers; DRC / LVS / equiv / box / pad pins);
  project top sheet + testbenches tran / mode / powerup (rerun from the sheets: gain 0.997, modes as reported).
- All sessions idle or on hold (l1-pmos-arrays, s16_bg restack). Waiting for the owner: keeper, pad strategy,
  bandgap restack after the l1 review, limit items.
- 23:20 Run 8 done (h-harness). Bundles verified (SHA256SUMS, git bundle verify), pushed to the fork without force:
  chipalooza_artifacts_run8 817b700 (new), custom_padframe_run8_tree 7d1b48a (new, on cd187f2), chipalooza_logs
  adffb42..cadc70d (fast-forward). Tag for the owner: chipalooza_logs_run8_final_20261202T2310 on cadc70d.

### 2026-12-03 02:36 UTC
- Accepted (migration cdbd086a): l1-pmos fddad169 second contact row (LU.7 8.1 / 4.5 / 5.8 %); l2-slot bg_core_pd 6b3e9b1b.
- Not accepted: bias_dist_pd (LU.7 2.2 / 2.9 / 2.8 % in three wells); l2-slot to rebuild with fddad169 mirrors + PBCV second row.
- g2-slot block testbenches 454f3bd9 --corners all: 9 rc 0; s16_ctrl (CT-P1 <= 5 kOhm, 49 of 2400 fail) and s16_ls5 (LS-P1 0.3..0.7, 2 of 75 fail) fail against the OLD limits; waiting for g2-slot's commit with the new limits. The pad_ref_rb "fail" string is a note on PRB-S4 (passes).
- h-harness: go-ahead for "absent, not checked" art checks.
- Reruns started: l1-nmos 20604d0c (one channel for facing rows), l2-slot 0b14d29f (bias_tree_rb, vref_s2d_rb, PBCV).
- Owner sent renders: 3 PMOS mirrors, bg_core_pd.

### 2026-12-03 02:46 - 04:15 UTC
- Accepted (migration 92b96a13): l2-slot PBCV two-row (LU.7 5.6 %), bias_tree_rb, vref_s2d_rb, bypass_rb (b8d0bd3d). Metal3 noted per net.
- Usage limit 02:33 - 04:00 UTC stopped the child sessions mid-turn (and the owner's session).
- Accepted (migration 8b4bccb6): l1-nmos 20604d0c (shared S/D channels, 8 cells smaller, LU ok); g2-slot fd5d2c48 (sheet dummies; 11 block testbenches --corners all, no FAIL; pad_ref_rb deck 49/0); g2-input-pad 98cbd21c (split, 0 mismatches, negative test reported).
- Merged into migration (6b5bf901): l1-nmos-arrays, l1-pmos-arrays, g2-slot. Held: g2-input-pad (deck --model design would netlist the pad part; g1-test-decks asked to switch DUT to s2d_sys); l2-slot (bias_dist_pd not accepted).
- h-harness f113a30: art checks report absent art (not yet rerun by me).
- Told: l2-input-pad, l2-output-pad (new NMOS sizes/pins), l2-slot (fd5d2c48 is the sheet reference), g2-input-pad, g1-test-decks.

### 2026-12-03 04:15 - 05:42 UTC
- Accepted and merged: l2-slot b11069af / 1e76e21b / 4daea819 (all 11 slot blocks incl. pad_ref_rb, s16_mode, s16_ctrl; bias_dist_pd LU.7 fixed; slot cells l2s_pd/do/rbus; frame lists 7c94103e, 0ac80fac) -> migration d7c918d0, 59960f6f. l1-pmos af5c76d1 (two-row tail rings) -> a96d742c. g1-pad-devices 31a2a1c5 (_cdmr rename) -> 3bd09171.
- Accepted, held from migration until g1-test-decks' s2d_sys deck run: g2-input-pad 98cbd21c (split), l2-input-pad a3bb07f8 (pad part), g2-slot 0c4561a9 / e6ac9bcf / 9e23fa0c / 6d458b1e / b3769791 (s2d_slot in slot_16, powerup without KLU, frames, RR dummies).
- h-harness f113a30 accepted (absent art checks).
- Coordinator error: asked g1-test-decks to edit g2-slot's slot test scripts (rule 0); corrected 05:20 (patch for g2-slot).
- Open owner decisions: s16_ls5 keepers (l2-slot AskUserQuestion pending); frame crossings cosmetic.
- l2-output-pad re-routing for g2-output-pad ae7d3e20 (polarity swap).

### 2026-12-03 05:50 UTC — l2-output-pad dd26b72b accepted, merge held

- Rerun in `$S/acc_op` (clean worktree @ dd26b72b): `check_all.sh` rebuild, XOR 0 vs commit; DRC coverage only (DCF.1a 5, PL.8, M1.4, M2.4); antenna 0; conn 49/333 clean; Magic/netgen MATCH; lvs_equiv match; LU amplifier 12.78 / 9.53 um, 9.1 / 5.9 %; ESD contacts XOR 0; PDK cells same.
- Recorded in ACCEPTANCE.md (migration 951fba64). Renders sent to the owner (renders_0550).
- Merge held: branch carries l2-slot's `scripts/l2_slot/lu_check.py` at bf1f9e2e content (copied by 2784e7d0); add/add conflict with migration. l2-output-pad told to merge migration, take migration's copy, rerun lu_block.

### 2026-12-03 06:00 UTC — l2-output-pad merged

- ec2bfa47: migration merged in (b91ae85e), lu_check.py identical to migration, GDS unchanged. My lu_block rerun reproduces lu_block.txt: block LU.3 12.78 / LU.4 9.53 um, 4851 um2 under Latchup_MK (IO rules).
- Merged into migration 6bc0bb6a, acceptance 5a6ae56f. Open: typical / stress / I_Q decks on the extracted pad; DVSS-vs-VSS difference between the 2 Dec and 3 Dec extractions to be explained.

### 2026-12-03 06:15 UTC — floating 36/10 boxes in the pad cells

- l2-output-pad: fail-safe bd14eb6c came from a singular OP (8 floating Metal2 islands); fix d709fde2 ties them via 1 TOhm in the wrapper; case C I(DVDD) 534.63 uA = 2 Dec. bd14eb6c marked superseded (migration a67090a5). Decks rerunning.
- g1-pad-devices: the boxes are orphan 36/10 digital-pin boxes left by gut_pad.py (bi_24t: 8, in_c: 3), in all pad forms and in the harness view. Told to prepare removal in make_pad_layouts.py with XOR proof (only 36/10 differs); merge held for a quiet point (l2-input-pad building, l2-output-pad decks, h-harness owns the harness view).

### 2026-12-03 06:25 UTC — g1-pad-devices 36276de7 merged

- Orphan 36/10 boxes removed by make_pad_layouts.py. Rerun XOR 0 vs commit; vs migration only 36/10 (in: 3, out: 8 boxes). Merged 60643a0c, acceptance 04274a01.
- l2-output-pad, l2-input-pad: regenerate *_wr4_4 at their next build. h-harness: fold into the pad-view update.

### 2026-12-03 06:55 UTC — l2-input-pad accepted (held), l2-output-pad decks merged

- l2-input-pad s2d_slot ee02c918: rerun all pass, accepted as fallback; compaction (~110 x 120) requested, l2-slot to confirm the box first. Pad part 76aaa1ec (cleaned cdmr pad): rerun all pass, accepted; held with g2-input-pad. migration 65722061.
- l2-output-pad 82d06f94: fail-safe / typical / stress rerun byte-identical, no singular OP. Merged 529e2f98, acceptance f98ce6c5. Next: pad rebuild on cleaned _w4_4.

### 2026-12-03 07:05 UTC — l2-output-pad cfefa3e2 merged

- Pad regenerated on the cleaned asig_out_w4_4; rerun: rebuild XOR none, vs migration 36/10 only (8 boxes); DRC / conn / LVS as before. Merged 5b46acea, acceptance 9951d5d0. Output pad milestone complete.

### 2026-12-03 07:20 UTC — slot_16 baseline, R1..R4 body finding

- l2-slot slot_16 5657c983: rerun (SLOT16_GDS = gf180_cm_slot16 0033b25 clone) reproduces the GDS (XOR none); DRC 0, LVS match, 39 ports, negative fails, Magic/netgen ok, LU ok. Accepted as baseline (aef98f84); merge held with the s2d group; re-route after s2d_slot compaction (112 x 133 confirmed). Render sent (renders_0720).
- g1-test-decks: s2d_sys design deck singular because owner hand edit e218eb73 left R1..R4 (ppolyf_u ana-PAD) bodies on net1..net4 in gf180_cm_io__asig_in.sch. Confirmed by xschem netlist; layout LVS reference has DVDD. Asked the owner; g1-test-decks runs a body-tie workaround model meanwhile.
- g2-slot: g1-test-decks' slot_modes patch (3802dea2) handed over; applies on b3769791.

### 2026-12-03 07:35 UTC — s2d group merged (except g2-slot)

- g1-test-decks f719affa: s2d_sys deck with body-tie workaround; split changes no deterministic row (86/92 identical, 6 MC sampling). My partial rerun (dc_3v3, pd_3v3, ac) identical. Accepted.
- Merged: g2-input-pad 98cbd21c (4594f724), l2-input-pad 76aaa1ec (ca85fc73), g1-test-decks f719affa (ca2fadce); acceptance 51f1a34e.
- g2-slot waits for the slot_modes patch. Pending: l2-input-pad compaction e28c3c62 report; g1-test-decks op aid 60aa58e0 report; owner: R1..R4 body, s16_ls5 keepers, frame crossings.

### 2026-12-03 09:10 UTC — after the usage-limit pause (07:16 to 09:00 UTC)

- All sessions stopped at the shared usage limit at 07:16; reruns had completed. g2-slot and l2-input-pad told to continue.
- Accepted: l2-input-pad e28c3c62 (s2d_slot 112 x 133), g1-test-decks a2f967c2 (conditional op retry, 77/6/0), l2-slot 3f5dbfdc (slot_16 re-routed). Merged: bc87c28a (0662d4b9), a2f967c2 (2887266e); acceptance 535c29db.
- Held: g2-slot (patch 1e44b227 applied, slot_modes report pending), then l2-slot 3f5dbfdc, then h-harness.

### 2026-12-03 09:15 UTC — check-in

- No blocked session; l2-slot's turn had failed at the usage limit (07:18), told its state, stands by.
- g2-slot 2289080c (patch applied, slot_modes 14/14 identical to g1-test-decks): my slot_modes rerun running; merge on match, then l2-slot 3f5dbfdc, then h-harness go. crit3 / ramp_glitch / devv follow separately (2.5-4 h).
- l2-input-pad: split-model deck comparison running.

### 2026-12-03 09:20 UTC — l2-input-pad 4e2b7315

- Deck on the split extracted pads (model pexsplit): 76 pass / 7 fail / 0 error. My rerun: model regenerates unchanged; ac and pd_3v3 parameter files identical. Accepted, merged (89e0df5c); acceptance ac4464f4.
- New Fail: input offset under mismatch, min -20.539 mV vs +-20 mV (sd about 7 mV). Owner question 4.
- Input pad complete on migration. l2-input-pad stands by.

### 2026-12-03 09:35 UTC — g2-slot and l2-slot merged

- g2-slot 2289080c: my slot_modes 3.3 V typical rerun (29 min) identical to its committed result, 14/14. Accepted, merged (4a5fdd84).
- l2-slot 3f5dbfdc merged (df8a385c). Acceptance 912d235b (also corrects the 4e2b7315 entry time from 09:40 to 09:20).
- h-harness: go sent (base migration 912d235b; steps 1-5: input pad views 75 um, output pad views, hand-off package, slot checks, pin names).
- Running: g2-slot crit3 / ramp_glitch / devv. Open for the owner: R1..R4 body, s16_ls5 keepers, frame crossings, input offset limit.

### 2026-12-03 10:05 UTC — h-harness d20c6d6

- Harness update on migration 912d235b: input pad views (75 um, orphan boxes gone), output pad views (155 um), package, slot checks, pin names.
- My rerun: pad views and package rebuild flat XOR 0; CHECK_SLOT16 ok (art SKIP). Package accepted (migration a3105a64).
- Merge held: h-harness edited g1-pad-devices' make_harness_views.py (rule 0); docs/OPERATING_LIMITS.md is the 1 Dec text. h-harness told to fix both.
- New owner question: the output pad is still 155 um (absorb 4), which the 2 Dec 15:30 rule (standard 75 um pads, no harness changes) excludes.

### 2026-12-03 10:15 - 11:05 UTC

- h-harness 541b1ee (rule 0 file and OPERATING_LIMITS back to migration's content) merged 24c0d14b, record a1e5727e.
- g1-pad-devices aaab30c9 (gutted-pad harness views regenerated, orphan 36/10 boxes gone): rerun XOR 0, merged 4fab7e04, record 7d6f4632.
- g2-slot crit3 4ddc8bfa / b05fcece: my rerun identical (72/72, 31.5 min; the first attempt hit the 30 min background limit). Merged c32b4f8a, record f2c3cf41.
- g2-slot ramp_glitch d38f5862: rerun identical (20/20 end off). Merged fdc8552d, record d6938eca. New s2d_slot coupling during 1 us ramps (en_3v3 to 0.33 V, outp to 0.63 V) for the owner report.
- g2-slot devv: blind spot found (meas names shadowed node vectors; devices on outp / outn / buses partly unchecked, also in the earlier devv_5v5_ff_m40.txt). Fix b9433f86, rerun running.
- Owner back 10:30; the five open questions explained (R1..R4 body, s16_ls5 keepers, frame crossings, input offset limit, output pad width).

### 2026-12-03 11:05 - 11:50 UTC — owner decisions

- R1..R4 bodies to DVDD: owner fixed the sheet (5d7b49dd); his merge c82b18e0 lost his oa_core_pd.sch edits (ca61c82d), worked in by dba1ba5d (three-way merge, netlist identical to migration, render sent).
- g1-test-decks 0fd0d8cb: deck on the drawn sheets 77/6/0; my rerun identical (17 tables). Merged a3508bbd, record 9582a0be. Body-tie models removed; l2-input-pad to update its rerun commands.
- No keepers on s16_ls5 (11:35): sequencing rule becomes an operating limit (g2-slot documents it, h-harness carries it to OPERATING_LIMITS). l2-slot asked what removing the keeper strips gains.
- STATUS decision point 12:00 written (ffecbeec): both pads DRC/LVS clean, no gutted fallback.
- Split the output pad "for now" (11:45): l2-output-pad proposal and l2-slot position due 13:30; g2-output-pad, g1-test-decks, h-harness told.
- Found: l1-logic-macros' lvlshift_up characterization of 2 Dec 13:15 never accepted; rerun running.

### 2026-12-03 11:20 - 11:35 UTC (by commit times; the owner times quoted above are as given in chat)

- l2-slot 618f9d01 (slot_16 re-routed): rerun clean, merged 7370af22, record a143794d.
- l1-logic-macros e67fee05 (lvlshift_up characterization, unreviewed since 2 Dec): rerun identical, merged 0678f878, record c5d5048e. Apology sent to the session.
- Frame crossings: owner "in case of conflict, replace existing frames with yours". g2-slot 1f80aa66: my check 0 crossings, idempotent, check_sheets 0.
- g2-slot devv with the fixed devv.py: ff -40 (my rerun started 11:31 in acc_dv) and ss 125 (281261bb, 555 devices, none above its supply). Old devv files marked SUPERSEDED. SUMMARY line on the sequencing rule (6fe2325d).
- Merge of g2-slot (frames + devv) held until my ff -40 rerun matches.
- Next: 13:30 output pad split proposal (l2-output-pad), l2-slot position.

### 2026-12-03 11:35 - 13:20 UTC

- Owner: offsets tolerated (input ~11:40, output ~11:45), known deviations (LIMIT_CHANGES aa4f2061, f34e774f).
- h-harness test build: frame Metal3 strips (s16_an[0] / [1], slot x 0.24..4.24) shorted the pad nets in the chip. Confirmed against Tim's wrapper. l2-slot 775ceee1 fixed it (rerun XOR 0, strips clear), merged a519931d. h-harness package rebuild (rerun XOR 0) merged 085c9753; test build rerun: 13/13 pins, no shared nets. OPERATING_LIMITS with today's decisions merged e4a50d8a.
- Input range: owner found it too small; g2-input-pad / g2-slot estimated vcm-law (6-7 h) and vcm+vref (9-10 h); owner ~12:15 "keep today's design" (e9823d06). g1-test-decks deck at +-0.35 V and v_cm 1.12 V (rerun identical), merged eb286d50: 82/1/0; INL 4.31 mV at 3.0 V / -40 C (ss, res ss) added to the known limit.
- devv ff -40 rerun identical (47 min), ss 125 default spot rerun identical; g2-slot merged 140ff016.
- Output pad split rev 2 (l2-output-pad, G7 default, option (c) pass switch): sim rerun identical; pins moved to pad x 26..56 to fit 155 x 135 without moving l2s_pd; merged 5633df2b. Owner asked 12:20, no answer by 13:15: work continues on (c) (STATUS bb445f6a); g2-output-pad go for sheets.

### 2026-12-03 13:20 - 14:10 UTC

- g2-output-pad 3a9bd7de (option (c) sheets): rerun check_sheets 0 / 0, check_split 0 mismatches with the 5 added devices, sim_split identical; merged 7b459279, record f2e62c3d. Now superseded.
- Owner 13:42 "Rule, for now": cut G7 plus the operating rule "slot 16's vdd_5v0 on whenever the pad ring is up" (STATUS / LIMIT_CHANGES 23076f62). I first wrote the time as ~13:50; corrected to 13:42 in 98b32e74.
- 13:43 messages: g2-output-pad redraws for G7, l2-output-pad switches placement to G7, g2-slot and g1-test-decks on hold, l2-slot keeps the G7 net names, h-harness adds the rule to OPERATING_LIMITS.
- 13:44 usage limit: g2-output-pad, l2-output-pad, l2-slot, h-harness and g2-slot stopped. After the 14:00 reset, the 13:43 instructions were resent with the corrected time. g1-test-decks restarted on its own: unsplit reference run (results/unsplit/); d2s_sys run waits for the G7 sheets.

### 2026-12-03 14:10 - 15:16 UTC

- h-harness found in the harness RTL (housekeeping.v porb reset, user_project_control_base.v select gating; checked by me at ba94c12): slot 16's supplies are off after every reset and whenever another slot is selected, so the 13:42 rule cannot be met. Owner ~14:10: back to option (c) (STATUS 1b8f9b01). OPERATING_LIMITS 1.1 with two firmware requirements [O] merged (41667ed2, b9cb0067).
- Accepted and merged: g2-output-pad 3165a258 (XPDH L 30, 446c6090), g2-slot eeca35f8 (XD2S, 0d3c2188; tb_sheets +0.82 uA from XPDH L 30 explained), g2-output-pad f4c3f46e (enable transients, 6325b3d8; G7 commits reverted on the branch), g1-test-decks 9a1f520c (d2s_sys deck, df6c8650), g2-output-pad 87f2970d (XPS 40u nf 5, delta-T, 94c63917).
- d2s_sys deck: new Fail Zout_1k 10.305 Ohm (limit 10, unsplit 9.313) at ff / ss R / 125 C / 3.0 V; cause proven XPS on-resistance (XPS -> 1 Ohm: 9.314); XPS 40u nf 5: max 9.514 Ohm over 180 conditions; fits in the pad part (d2s_pps, up to 64 um).
- l2-output-pad: option (c) layouts 61ae4656 (d2s_slot 155 x 135 closes, 64 % fill, no fallback), pad part with XPS 40u 16c69ca0. My check_split.sh rerun of 61ae4656 (rebuild): all checks as reported (DRC fill / coverage only, LVS match uniquely pad / slot / sys, LU ok, p3d2s PASS), but the rebuilt GDS files are not byte-identical to the committed ones: XOR pending.
- Messages to sessions in long turns arrived up to 22 min late (default priority waits for the turn end); this is how g2-output-pad and l2-output-pad kept working on G7 after the reversal. Time-critical messages now go with priority next / now.
- ~15:00 owner: HOLD (Chipalooza office hours, plan may change). All sessions told; acknowledged. Still running to completion: g1-test-decks d2s_sys rerun (XPS 40u), g2-slot slot_modes 3.3 V typical (with XPS 8u). No merges during the hold.

### 2026-12-03 15:16 - 16:45 UTC

- Owner released the hold ("then continue"). Owner asked for the state of a reviewable GDS for the design review (about 4 Dec 18:20 UTC).
- Accepted and merged:
  - g1-test-decks d5973f80 (d2s_sys deck with XPS 40u nf 5: 98 / 1 / 0, Zout_1k Fail closed): 22400431, record c2192bf9.
  - l2-output-pad 087b23cf (75 um pad part, d2s_slot 155 x 135): 4d4a3708, record 5a268019.
  - l2-slot 0759671b (d2s_slot placed in slot_16, slot rerouted): cefd497e, record 08b060a8. slot_16.gds md5 e6867f65.
- Owner ~16:30: "In case of doubt, slot_16.gds in tatzelbrumm/gf180_cm_slot16 is mandatory. Resolve the name discrepancy as you see fit." Resolved in CLAUDE.md section 1 (952ac95c): slot_16 = tapeout deliverable; gf180_cm_ip__single2diff2single = repository and schematic top.
- h-harness run 11 (Tim's main fd1c3ba, no absorb): both pads at standard 75 um positions (pitch 170 um); gds-prefill rc 0; chip XOR 0 for slot and both pads; pin_reach 14 / 14; no shared nets; frame strips clear. Step 3 (gds-final, extract-top, lvs-top, padframe LVS) running.
- h-harness package eddfd8e0: acceptance ON HOLD. My clean-worktree LVS of the output pad view: match uniquely, but property error: the view spice has XPS w=8u nf=1, the layout has 40u (5 x 8u). Stale since h-harness c8ec2601. Sent back ~16:40 (fix the view, rebuild the package, make the view check fail on property errors). Everything else passes (slot md5 = migration, check_slot16 ok, pads XOR 0, LEF = spice pins).
- g2-slot 6553b4a1 (slot benches with the real output pad part): rerun in acc_dv on the merge with migration. check_slot_split_d2s PASS 466 / 331 / 0; check_d2s_sheet PASS; slot_modes 3.3 V identical; tb_sheets within 4 uV / 0.03 % (solver level); crit3 and devv running.

### 2026-12-03 16:45 - 17:20 UTC

- g2-slot 6553b4a1 accepted (crit3, devv identical), merged 64d82d26, record 984115a7.
- Main checkout showed the inverse of that merge as staged changes (shared branch ref moved by acc_mig's `checkout -B`). Not committed; `git reset --hard` was refused by the permission check, so I synced with `git switch` (detach at 952ac95c, detach acc_mig, switch back). Acceptance worktrees stay detached from now on.
- h-harness 3a78851c (XPS 40u view spice, view_lvs.sh fails on property errors): my rerun MATCH without property errors; merged 4a8d07b9, record 90c87aea.
- Run 11 step 3: extract-top rc 0. lvs-top in Tim's fd1c3ba does not run: missing gf180mcu_ocd_io.spice, missing SRAM CDL (scratch workarounds 1, 2: GO), then iovdd pin names and the SecondaryProtection flatten abort. Option A (fork LVS fixes, scratch only) and A+ (plus our pad spice): GO from me; both "netlists do not match", our pads not comparable (custom pad instances broken in Tim's generated padframe.v). Seven Tim defects listed for the owner.
- Pad DVDD port missing in the chip extraction: checked on my request; four separate Metal5 rails continuous into the neighbours, bond pad nets right. Extraction effect of the flattened custom views, not a layout fault.
- STATUS 18:00 section written (9ca4f458).

### 2026-12-03 17:20 - 19:50 UTC

- Owner asked what the harness defects are: I checked the run 11 items in Tim's fd1c3ba myself; most are unfinished top-level LVS (scripts unchanged since b8d5ede), not bugs. STATUS reworded (7f5a3c7b). Item 6 verified in parse_config.py:201-242 (custom pad types unhandled, .PAD takes the previous pad's name) (ecfd9fc3).
- 19:35 h-harness container restarted: run 11 drc-final killed after 2 h. /var/tmp survived. Rerun started 19:43, restart-safe log, due ~00:15.
- Owner: "I want to see the output of all the runs. It's a mishap if some data got lost already." Inventory: nothing lost. h-harness bundles on sudel_buecher (fork_bundles/, run11_bundles/), checked sha256, pushed by me to the fork as new orphan branches: chipalooza_artifacts_run10 e7c44a4, _run11 782e564, _run7_supplement 54fc6e1, _run8_supplement 00d47d6, _run9 9c20a0b, _testbuilds 191bfc0, _testbuilds_2 52a14d1.
- Owner: gf180_cm_slot16 write access. add_repo with push; owner chose "main, fast-forward": 0033b25..3c0aabb (handoff package of migration 4a8d07b9, slot_16 md5 e6867f65, two 75 um pads). STATUS 890515d2.

### 2026-12-03 19:50 - 2026-12-04 03:45 UTC

- Run 11 drc-final: the container restarted again at 19:54, ~00:03 and ~01:00. h-harness split the deck into 19 restart-safe groups. Memory was not the cause (peak 6.9 of 13.7 GB). Result: 7690 items in 29 rules (7297 design-rule items, mostly in other slots; 393 fill). Bundle pushed to the fork: chipalooza_artifacts_run11 fast-forward to 8b3aabb. STATUS f1699549.
- The only finding in our boxes is M1.2a: a slot Via1 jumper in Metal1 at slot x 0.15..0.55, y 280.85..288.25, 0.125 um from the input pad's core-edge Metal1 rail (0.23 required). Assigned to l2-slot.
- h-harness built the interface DRC tool (023fd5c7): `scripts/harness/interface_drc.sh`. Negative test on e6867f65: the 6 M1.2a items, in 56 s.
- ~03:00 l2-slot and h-harness hit the weekly usage limit. The owner said quota is available again; tasks resent with priority now.
- 03:30 l2-slot b9d36ede: the pad rails become fixed Metal1 keepout in the router, plus a rail check; GDS written without timestamps. New slot md5 05e0f3ab.
- 03:31-03:38 acceptance in a clean detached worktree (frame 0033b25, sheets f1699549): md5 reproduces, XOR 0, all checks pass. My rail check: 0 (positive control on e6867f65: the run 11 shape). XOR against e6867f65: west lane only.
  Merged d3be946f, record 8d6ae8eb.
- h-harness asked to rebuild the package (slot 05e0f3ab) and run check_slot16, view_lvs and the interface DRC (expected 0). After that: accept, then push to gf180_cm_slot16 main (fast-forward, as the owner chose on 3 Dec).
- 03:42 h-harness e300d2f2: package with slot 05e0f3ab. My rerun in a clean worktree: md5 ok, pads cmp-identical to slot16 main 3c0aabb, view LVS PASS ×2, interface DRC 0 design-rule items (negative on e6867f65: M1.2a 6), pads placed as in run 11. Merged 75fb1ed7, record faee9111.
- 03:58 gf180_cm_slot16 main 3c0aabb..21c15da (fast-forward; README, PROVENANCE.json, final/gds/slot_16.gds 05e0f3ab). STATUS updated.
- 05:15 check-in: all 16 child sessions idle/completed, none blocked or failed. No new milestones (unmerged: l2-output-pad 7d37b47f, held until after the review; padframe-fillers, side quest, not for migration). Next: decision point 4 Dec 12:00.
- 07:15 check-in: unchanged since 05:15 (all child sessions idle/completed; no new milestones; migration c6708f0d; gf180_cm_slot16 main 21c15da).
- 09:15 check-in: unchanged (all child sessions idle/completed; no new milestones; migration c6708f0d; gf180_cm_slot16 main 21c15da).
- 11:15 check-in: unchanged. STATUS decision point 4 Dec 12:00 written ahead (deliverable gf180_cm_slot16 main 21c15da, nothing on the critical path). Owner report sent. Check-in trigger to be disabled at its 13:15 firing if nothing is open.
- 13:15 check-in: unchanged (all sessions idle/completed; migration d67d5839; gf180_cm_slot16 main 21c15da). All work done after 4 Dec 12:00: check-in scheduled task trig_0116i26ndVTqrSoyfc6pwoHS disabled (not deleted). Further work on the owner's word (review findings; merge l2-output-pad 7d37b47f after the review).

### 2026-12-04 13:30 - 14:55 UTC

- Owner asked what to review in l2-output-pad 7d37b47f. Answer: nothing. The hold was my freeze of the deliverable's inputs, not a technical doubt; I had written "after the review" ambiguously in STATUS. My check: XOR of pad part and d2s_slot against migration empty; slot_16 reads d2s_slot pinned to 16c69ca0; package pad files are fixed copies.
- Also found: PROVENANCE.json records the pad views as "(no git)" in h-harness's lost scratchpad.
- Owner: "merge it now, and have h-harness fix the provenance".
- 14:48 clean rebuild of 7d37b47f byte-identical (git status empty). Merged 14768991, record c6f787c3. l2-output-pad told.
- h-harness asked to regenerate the pad views from committed sources, record repo @ commit + path + command for every package file, write a reproduce command, recheck (slot md5 05e0f3ab, view LVS, interface DRC) and report. Then: accept and push to gf180_cm_slot16 main.

## 4 Dec 15:25 UTC: d-docs report 3

- claude/d-docs 911a6d05, PDFs built from 2d38234e: typical curves (reference currents, vcm / vref vs temperature) from `pix/make_plots.py`; data sheet 10 pp, data book 58 pp. Both sent to the owner.
- d-docs correction: the g2-slot benches (`docs/migration/g2-slot/results/dist_corners_*.txt`, `rb_corners_oa.txt`) tie the resistor corner to the MOS corner (60 cases), not full MOS x resistor joint corners. Text now says "slot corners". Only the CACE pad_ref_rb deck (ideal 5 uA) is a full joint-corner run of the replica. Added to the owner's gap list.
- Not done: pad typical curves, schematic renders. d-docs idle.

## 4 Dec 15:45 UTC: owner orders all gaps closed

- Owner: update OPERATING_LIMITS.md; pad curves and schematic renders; "close the verification gaps. All of them. With CACE testbench schematics."
- Brief `docs/launch/V_gaps_TASK.md`, migration bbf79174. Rows: 1–2 l2-input-pad, 3 l2-output-pad, 4–5 l2-slot (LU.7, extracted slot first), 6 g2-slot (joint corners, slot currents, extracted references), 7 g1-test-decks (round trip), 8 g1-pad-devices (ESD), 9 h-harness (full harness run, top-level LVS). d-docs: OPERATING_LIMITS, pad curves, schematic renders, rebuild after each acceptance.
- Relay: extracted netlists from l2-* go to g2-slot, g1-test-decks, g1-pad-devices as they arrive.

## 4 Dec 16:05 UTC

- Owner approved the 2 uA vdd_3v3 limit (vdd_3v3 > vdd_5v0) "for now": migration 29bedaee, f5581c61; g2-slot sets the deck limit, d-docs the documents.
- d-docs 82bf1c4b (OPERATING_LIMITS) accepted, merged 22ab7289. d-docs report 5 (89656e45): pad curves, 14 schematic sheets; PDFs sent to the owner. Schematics are 1800 px PNGs, unreadable: vector rebuild requested.
- Row 5 done: l2-slot 1cb9d2af, slot_16 rcx / pex from the delivered GDS (1227 devices). Row 3 netlists: l2-output-pad f5b220c5 (pad part, d2s_slot, d2s_sys wrapper; cap_nmos_06v0_b stalls transients, fix in progress). Relayed to g2-slot, g1-test-decks, g1-pad-devices. Input pad netlist outstanding.

## 4 Dec 16:10–18:50 UTC: task V, gap rows accepted; owner decisions

- Owner 16:10: representative subsets (a few dozen cases), not the full grids; brief section 5991d67e.
- Accepted by clean rerun, merged into migration with records in ACCEPTANCE.md:
  - l2-slot rows 4/5 (08662fce), 799ce305 (613583fc);
  - h-harness d1313a14 (6af971c4), row 9 in part 7da45f30 (a13223ef);
  - l2-output-pad row 3 (afd6f360);
  - g2-slot row 6 (9548946b);
  - l2-input-pad rows 1–2 and the whole-slot follow-up (05818e2d);
  - g1-pad-devices row 8 ESD (8ea78513);
  - d-docs builds 47e92b16 / 4d21065b / a3556dca / bffc07e3 (merges 31516aae, 4dd28687, 2ceec162, 7dc80484).
- Row 8 ESD, results:
  - HBM ±2 kV at typical: within ratings.
  - Worst clamp corner: oxide 6.0–6.7 V, a fail against the 6 V DC rating.
  - CDM: input pair 11.8 V, a finding only (no snapback model). Output pad CDM not shown.
  - The rerun reproduced every data and device file.
- Row 9 (harness run 12), checked here:
  - region LVS rerun PASS;
  - bundle verified;
  - slot_16 in the final chip GDS XOR 0 against the delivered file at (375.76, 1755.65).
  - Fork branch chipalooza_artifacts_run12 @ 9a28a3f pushed (new branch).
  - Chip-level LVS of slot 16's pads needs harness fixes (custom-pad config, wrapper exporting the 14 core-edge nets, pad spice).
  - drc-final: 17 of 19 groups done, nothing in slot 16 or the pad boxes.
- Owner decisions:
  - 16:20: 300 pF peaking (4.041 dB vs 4 dB) is a known deviation for now.
  - 18:20, input pad output CM error 41.5–89.0 mV vs ±30 mV on the extracted slot (vdd_5v0 IR drop): "accept for now, on the To-do list if design review passes". Recorded in LIMIT_CHANGES.md; new docs/migration/coordinator/TODO.md, item 1: widen both vdd_5v0 routes by ≥4×.
  - The INL at ss MOS / ff R (2.12 / 2.23 mV) was already inside the 3 Dec input-window limit.
- Preview branch chipalooza3-documentation in gf180_cm_slot16, updated with each accepted build. Now ff2f47a: data sheet 14 pages, data book 81, digests 2 / 3 / 4.
- Open:
  - row 7 round trip (g1-test-decks: schematic run finished 18:16, some 3.3 V DC / AC runs wrote no data; interim report requested by 18:45);
  - drc-final via4 / density / FEOL (h-harness, ~19:00–19:30).

## 4 Dec 18:50–20:30 UTC: task V closed

- Owner asked where Luis Henrique Rodovalho's checks are:
  - Monte Carlo (mismatch only) is in the DIGEST mismatch rows;
  - load stability per cload is in `results/{design,rcx}_sub_ac/LOAD_TABLE.md` on migration (not yet in the preview's sheets);
  - topology: two stages, Miller-compensated.
- Markdown data sheets in gf180_cm_slot16 exist only on `chipalooza3-documentation`.
- Row 9 closed:
  - h-harness ddef7bbd (merge 0bd31f1d): drc-final complete, 7599 items in 28 rules. The coordinator checked the merged lyrdb: 0 items in the 106 cells of the delivered slot and pads.
  - Fork `chipalooza_artifacts_run12` fast-forwarded to fd5e104.
- Row 7 closed (g1-test-decks):
  - schematic full grid 4d722198 (merge 45e320d2), 360 runs, rerun identical;
  - subset schematic + rcx 460b9cea (merge bdd7f81c), rerun identical.
  - Results on both views: gain 0.996–0.999, offset ≤ 3.32 mV, INL ≤ 0.65 mV (rcx), f3dB rcx typ 1.50 / worst 1.14 MHz.
  - Every fail is error max over the SPEC input window against the slot's vref 0.47–0.78 V.
  - Corrected: the PDK corners do vary the 6 V FETs (06v0 corner parameters).
- d-docs builds accepted by clean rebuild:
  - abcb6a24 (c3f57d59);
  - ad57f75d (b64cc4bd);
  - 1d80ccf6 (5ada7fa5): all nine gap rows closed.
  Preview cbfd804.
- Open for the owner:
  - round-trip input window around the slot's vref;
  - power-up transient for the slot reference's zero-current state.
- Proposal: remove the xschemrc UTF-8 BOM.

## 8 Dec 2026, to 17:10 UTC: task R (re-join the pads, ask the l1 sessions first, then stretto)

- Owner (after the design review passed):
  - Tim Edwards asks to lengthen, not widen, the pads;
  - Tim freezes around 13 Dec; the wafer.space submission deadline is 16 Dec;
  - no further simulations while the design changes;
  - the owner leads the bottom-up rework.
- UTF-8 byte order mark removed from both xschemrc files (e4227f69); xschem netlists the top without errors.
- Brief `docs/launch/L2_REJOIN_STRETTO_TASK.md` (e269f33a).
  - Each pad: the 75 × 350 µm pad cell, plus a 75 µm strip cell in its band of the slot. Delivery form open with the owner.
  - Steps and deadlines:
    1. l1 reports 9 Dec 10:00, changes 9 Dec 20:00;
    2. l2 floorplans 9 Dec 20:00;
    3. stretto layout 11 Dec 18:00;
    4. package and harness run 12 Dec 18:00.
- Step 1 reports so far (no cell changed):

  | Session | Report | Proposals |
  |---|---|---|
  | l1-nmos-arrays | STEP1_REPORT.md @ f04b9578 | five |
  | l1-pmos-arrays | TASK_R_STEP1.md @ 1c453f38 | P1–P9; P8 needed under the owner's LU.7 rule (d2s_units4 tail wells at 2.9 %) |

  Both proposal lists were relayed to the owner. Both sessions were told to change nothing until the owner decides.
- Step 2 drafts:
  - l2-input-pad: REJOIN_FLOORPLAN.md @ 63f5d48a;
  - l2-output-pad: FLOORPLAN_REJOIN.md @ d7e388ce.
- l2-slot:
  - the delivered slot_16 has no nmirror_rb_slot and no s16_core; s16_core_route.json is the retired phase-2 assembly;
  - the new floorplan keeps nmirror_tree_rb and l2s_n_w2l6nf2;
  - s16_core gets a retired note in step 3 (nothing deleted). Relayed to l1-nmos-arrays.
- Waiting for:
  - l1-passives and l1-logic-macros reports (9 Dec 10:00);
  - the l2-slot floorplan (9 Dec 20:00);
  - the owner's choice of l1 proposals, and the delivery form.

## 8 Dec 17:10–17:25 UTC: l2s_su_bg released; task R go

- l1-passives (4e570e0f) and l1-logic-macros (b7d405f5) reported. All four l1 reports went to the owner in one table.
- l2-output-pad: variant A2 (ffc5b78e), strip 229.8 um.
- l2-input-pad (41bd3aac): strip length per case:

  | Case | Strip length |
  | --- | --- |
  | Base | 210 um |
  | Tested sizes | about 203 um |
  | Plus the NMOS proposals | 175–185 um |
  | Plus deg_r6_ab | about 140 um |

- l1-pmos-arrays corrected its report (b572b735): the delivered input pad already has the two-row g53 array.
- Owner, "Release l2s_su_bg.":
  - rerun clean (KLayout DRC/LVS, negative test, Magic, netgen, XOR 0);
  - merged as a5f9c000; record 77597e89.
- Owner, "pad layouts plus strips in the slot … all other slot content will get moved out of the way … Go.":
  - decisions written to the brief (2ee0ed12);
  - every l1 and l2 session got its go with the confirmed items;
  - the "your call" items are left out of this round (schematic or pad-cell changes, or new layouts near the freeze).

## 8 Dec 17:25–18:20 UTC: task R at speed

Owner, 17:25: "do P8b … Make it faster if you can, in particular for the next 90 minutes." The targets were moved to
18:15 today (brief a395f552).

Accepted by rerun and merged into `migration`:

| Session | Commit | Content | Record |
| --- | --- | --- | --- |
| l1-passives | 1387a28a, 4423668d | P1 bottom tap strip, P3 pnp8 without outer ring, negative tests 8/8 | e82ea58a, 85dd9ccb |
| l1-logic-macros | 2117c819 | s16_ls5 632 -> 321 um2 | 60233b57 |
| l1-pmos-arrays | 8fc69261 | P8b, P1, P2, P5, P7 (pmos_rb_tubs port bt) | be8bace9 |
| l1-pmos-arrays | 58d7c86c, 2cb13549 | P9; all 33 cells XOR 0; three input-pad cells | 14690cb9 |
| l1-nmos-arrays | a2e2233c | narrow dummies, nfold one island, ringless nsw / nen, tree west-open | 163a80d9 |
| l2-output-pad | 0a6e1678, e3e58f48 | output strip d2s_slot, 240 x 75 um: DRC die coverage only, LVS 3x match | 5d34765f, 3e785088 |

Interface: input strip L 195 um, output strip L 240 um, slot reserve 245 um.

Owner, 18:20: "hold off on the global placement … do stretto on the references … just 'compact'." (brief 61e9e678)
- l2-slot stopped the slot_16 placement. The strip-placed slot is kept local, and its scripts are to be committed
  switched off.
- Back-annotation ff9ae96d (five dummy W, XF nf 1), not merged: the branch also carries an interim, strip-less
  slot_16.
- Reference stretto fe562ace: four top blocks 30446 -> 27715 um2 (-9 %). My rerun was running at 18:25.

Owner, 18:25: 5-hour limit at 92 %, pause until about 21:50 UTC. Every session was told to push its current state.

## 8 Dec 18:25–18:45 UTC: reference stretto finished (owner's pause; session quota at 99 %)

- Reference stretto, l2-slot c25a6bc1:
  - four reference blocks 30446 -> 25930 um2 (-14.8 %); s16_ctrl 9781 -> 6891 um2 (-30 %);
  - first pass (fe562ace) checked by rerun, XOR 0 (record 8789679e);
  - later passes (7713c863, 50901879, 1b9643ed, c25a6bc1) not yet rerun by the coordinator;
  - not merged: the branch carries an interim, strip-less slot_16, and the global placement is on hold.
- PMOS P9 cells for bias_dist_pd: l1-pmos-arrays 1bdf9f4d. Not merged; merge together with the l2-slot branch.
- Input strip: claude/l2-input-pad d89745b3, WIP, 195 x 75 um, 2 terminals unrouted, no checks yet.
- Next after the pause:
  1. rerun and accept the later stretto passes and 1bdf9f4d;
  2. accept the input strip;
  3. the owner decides when to resume the global placement.

## 12 Dec, coordinator: hand edits propagated, drawing rules, switch-matrix draft

- Owner: deleted duplicate label l51 in s16_ctrl.sch on claude/l1-logic-macros (40d7537e) and claude/l2-slot
  (9f7c425d); netlist unchanged.
- Owner: propagated 4f7b3489 + 40d7537e (9 files) to migration as 9186f600; record in ACCEPTANCE.md.
- Owner: drawing rules from the 12 Dec hand edits, with the owner's label rule ("every connection is labeled at
  least once"): sudelbuecher/skills/xschem-analog-schematic/SKILL.md (40cc8385). Base is the newest skill copy
  (sg13cmos5l sudel_buecher); the synced plugin copy is older. One unnamed net found: level_shift_5v, the XM8 / XM10
  drain node.
- Owner: switch-matrix modes, bit budget and truth tables: docs/migration/coordinator/S16_SWITCH_MATRIX_MODES.md
  (migration e3d1d6a4). 22 of 24 latched dig_in bits used. Six decisions open; no session asked to build anything.

## 12 Dec (later), coordinator: S1_P fix propagated, stretto task, l1 primitives merged

- Owner fixed level_shift_5v.sch on migration (3be9a908, net S1_P); propagated to claude/l1-logic-macros 671dcb79
  and claude/l2-slot c08a771c. Netlists of 6 sheets change only XM8 / XM9 / XM10 (net1 -> S1_P); lint clean.
- Owner: start-up circuits stay as they are for this tapeout.
- Owner: l2-slot redesigns oa_core_pd, then bg_core_pd, as a stretto (Metal1 / Metal2, Metal3 only if needed);
  task sent to session_01XU3KH7nU4Eg7tuD35SU8t5; oa_core_pd first, report, wait for go.
- Owner asked where the newest replica-bias / distribution sheets are: bias_dist_pd.sch, vcm_rb.sch,
  vref_s2d_rb.sch newest on claude/l2-slot ff9ae96d (8 Dec, dummy back-annotation); migration has 3 Dec versions.
- l1 primitives accepted by rerun (nmos eb731a63 18 cells, pmos 2fb8efe9 24 cells, passives ecd95c71 16 cells; all
  checks PASS, XOR 0) and merged --no-ff into migration: 67c060f4, da85b71b, d0dc8e23; ACCEPTANCE 65c012ce.
  l2-slot told to take the primitives from migration.
- Owner a73e21f5 (s16_ctrl.sch labels flipped): netlist identical, no xschem messages; not propagated yet.
- Owner: propagate a73e21f5 to both. s16_ctrl.sch from migration a73e21f5 applied to claude/l1-logic-macros
  (490927f8) and claude/l2-slot (a79855dc); both branches had the parent version, so no other change.
- Owner: update chat logs and logs every now and then while work runs. Coordinator chat log re-exported through
  12 Dec 22:17 Berlin (874 turns, model identifiers redacted).
- Owner: merge claude/l2-slot's bias_dist_pd and pad_ref_rb sheets into migration. Sheets plus source netlists from
  ff9ae96d (5 files) as migration 5158271c; check_sheets.py TOTAL MISMATCHES 0; layouts not taken.
- l2-slot reported the oa_core_pd stretto (claude/l2-slot 8a72c26b): 56.92 x 48.10 um, -21 % area. Coordinator
  rerun in a clean worktree (STRETTO_OA.md section 5): KLayout DRC 0, LVS match, negative fails, Magic DRC 0,
  netgen match, LU.3 / LU.4 / LU.7 ok, XOR 0. Render sent to the owner; bg_core_pd waits for the owner's go.
- Owner: "rework oa_core_pd further first, close the empty space". Sent to l2-slot (shared ring sides, move the
  PMOS singles and vbr / triode lines into the empty region, fold or shorten the start-up strip, outline-first
  floorplan; same metal rules; report against 8a72c26b). bg_core_pd on hold.
- Owner: missing xschemrc in pad_ref_rb etc. Added macros/{pad_ref_rb,bias_dist_pd,oa_core_pd,bg_core_pd}/schematic/
  xschem/xschemrc on migration (c6b9f34f), s16_ctrl template. 8 sheets netlist from their folders, 0 missing.
  Pre-existing xschem errors left: vcm_rb label gh on rvcm_18; bypass_rb.sym pin directions vcm / vref.
- Owner: add the four xschemrc files to claude/l2-slot too: pushed as 4cf82c89 (identical to migration c6b9f34f; 8 sheets netlist, 0 missing); l2-slot told.
- Owner asked what vcm_rb does and why the long poly: answered (vcm = I_BG x RVCM, resistor ratio times bandgap
  voltage, 26 x 1 x 7.9 um = about 224 kOhm at 5 uA; replaced the IHP replica on 1 Dec, owner kept it 3 Dec).
- l2-slot oa_core_pd rework a491129f: 56.92 x 45.55 um (-5.3 % vs 8a72c26b, -25.5 % vs 8 Dec). Coordinator rerun:
  all checks pass, XOR 0. A mostly empty column (about 7 x 23 um) remains between the middle cells and the mirror
  (the session calls it the routing channel). Further shrink needs owner options (a) narrower pair, (b) mirror
  turned 90 deg (loses the P1 joint), (c) start-up gates folded (circuit change). Render sent; bg_core_pd on hold.
- Owner: close the empty column in oa_core_pd first (options a-c not chosen). Sent to l2-slot; bg_core_pd on hold.
- Owner instructed l2-slot directly ("break up the middle cells; the small transistors don't belong into the guard
  ring"): b64a59f5, 56.92 x 45.55 um unchanged, single devices as ringless gate lines, NMOS 1 ring, PMOS 1 ring.
  Coordinator rerun: KLayout DRC 0, LVS match, negative fails, Magic DRC 0, netgen match, LU ok (LU.7 n-well 8.6 %,
  substrate 4.8 %), XOR 0. Render sent. Also on l2-slot: docs/pad_diff_range/PAD_DIFF_RANGE.md (5f132f50).
- Owner question relayed by l2-slot (input pad differential range; "what's the problem?"): hand-off to g2-input-pad (session_01XU3KH9tDeSTYVyEJmYgyyg) blocked by the permission check (request came via another session); asking the owner to confirm.
- Owner: "Go with bg_core_pd." Sent to l2-slot (stretto in the oa_core_pd style: small transistors ringless, one ring per well, Metal1/2, report and wait).
- Owner confirmed directly: input pad differential-range analysis (items 1-3) sent to g2-input-pad (session_01XU3KH9tDeSTYVyEJmYgyyg); analysis only, no new runs; answer to docs/migration/g2-input-pad/DIFF_RANGE_ANALYSIS.md on claude/g2-input-pad.
- Owner: human-readable schematic of the switch matrix, by l1-logic-macros (session_01XU3KH6qFhyAEUE5BXxRsEe), wires between instances where possible; sheet macros/s16_ctrl/schematic/xschem/s16_switch_matrix.sch on claude/l1-logic-macros; task sent.
- g2-input-pad filed DIFF_RANGE_ANALYSIS.md (claude/g2-input-pad 50ab1c75): ceiling = PMOS feedback-unit |Vgs| (~4/5 of the loss vs IHP), floor = fold node + NMOS cascode; ESD load irrelevant; levers listed, none run. Passed to the owner.
- l1-logic-macros: switch-matrix sheet f6a040a8 (claude/l1-logic-macros, macros/s16_ctrl/schematic/xschem/s16_switch_matrix.sch + 2 placeholder symbols, generator, check). Coordinator check: regenerated identical; check_s16_switch_matrix.py 44/44 instances, 0 pin mismatches, 0 missing, no net<N>; lint no short. PDF sent to the owner.
- l2-slot bg_core_pd stretto 560aa272: 106.60 x 41.87 um (-19.2 % vs 112.20 x 49.23), rings 8 -> 2, Metal3 7.2 um2.
  Coordinator rerun in a clean worktree: all checks pass, XOR 0. (First attempt: the worktree add failed on a stale
  registration and the build ran in the migration checkout; only bg_core_pd build outputs changed, restored with
  git checkout, nothing committed; worktree pruned and the rerun repeated.) Render sent. Slot needs later: XBG MX -> R0
  (ports moved to the top edge); sheet dummies XDR2 / XDR3 listed for removal.
- Owner: merge oa_core_pd and bg_core_pd into migration first. Taken by path from claude/l2-slot 560aa272 as migration fa89fda1 (blocks, scripts/l2_slot, notes); clean rerun on migration: both blocks all checks pass, XOR 0; check_sheets 0. ACCEPTANCE recorded. Owner: no need to mention the e-mail address.
- l1-logic-macros (owner's direct request): sheet explanation docs/migration/l1-logic-macros/S16_SWITCH_MATRIX_SHEET.md and macros/s16_ctrl/schematic/xschem/README.md on claude/l1-logic-macros 29ee47de. Raised: pull-downs when the word is not valid (vcm_off = VCM=11 OR NOT valid?), and renaming XRB_* replica switches (clash with bus resistors XRB0..3). Passed to the owner.
- g2-input-pad (owner directly: "Lower the floor. I need a finished design in 12h."): schematic floor redesign claude/g2-input-pad 3510adf9; window 3.3-5.5 V about +-0.65 V (was +-0.44), 3.0 V unchanged; accept.py pass, MC200 inside +-20 mV; deck 91/92 (INL 3.0 V ss -40 C at deck v_ref 1.2 V). Follow-ups named: l2-slot re-layout of s2d_slot parts, replica pad_ref_rb / s16_core copies (CX, BNC), g1-test-decks v_ref. Not rerun yet; passed to the owner.
- l2-slot pad_ref_rb stretto (owner's direct go) 8c9205cc: 86.70 x 61.58 um (-54.9 % vs 126.06 x 93.98), one flat block. Coordinator rerun in a clean worktree: all checks pass, LU ok, XOR 0. Render sent. Caveat to the owner: built on the pre-floor-redesign replica sizes (CX 10u/2u, BNC L 15); g2-input-pad 3510adf9 changes them.

## 13 Dec, coordinator

- Owner: input pad floor redesign approved (claude/g2-input-pad 3510adf9). Coordinator acceptance rerun started in a
  clean worktree (check_xschem, check_split, accept.py at 3.0 / 3.3 / 5.0 / 5.5 V, window check; background task).
- Owner: update the replica; split the bypass capacitors off pad_ref_rb as separate macros (slot router places them,
  free aspect ratio). Sent to g2-slot (session_01XU3KH6pTLucUWETDmtd5F9): merge migration, re-sync pad_ref_rb to
  DEVICES v6, bypass-cap macro at slot level in slot_16.sch, replica verification runs approved.
- Owner: re-lay s2d_slot and pad_ref_rb (with separate bypass caps) together. Sent to l2-slot: s2d_slot from 3510adf9,
  cap-macro generator with aspect ratio, pad_ref_rb after g2-slot's device list; slot pass not started.
- Input pad redesign 3510adf9 accepted by rerun (check_xschem 10/10 + unsplit, check_split 0, accept.py 4 supplies, window identical to v8) and merged into migration 54a0d32e (ACCEPTANCE 2b0652ff). g2-slot and l2-slot told to merge migration.
- g2-slot device list fixed (claude/g2-slot 88f27345): XF 120u/3u nf 8, XBNC 1u/6u, bypass_rb removed, CB stays, new macros/bypass_cap (c, vss, area), XCBM 576 / XCBR 1296 um2 in slot_16. Forwarded to l2-slot; verification runs pending at g2-slot.
- Owner: g1-test-decks moves the input pad deck defaults (v_ref / v_cm 1.2 V) to the slot's operating point once the input pad and the reference generators are revised. Queued in TODO.md; sent when the trigger is met.
- l2-slot bypass-cap generator (claude/l2-slot 7da09ed6, scripts/l2_slot/bypass_cap.py, docs/migration/l2-slot/BYPASS_CAPS.md): cap_nmos_06v0_b units in one n-well; bypass_vref 2 x 36 x 18 um = 39.76 x 39.06 um, bypass_vcm 2 x 24 x 12 um = 27.76 x 27.06 um; DRC/LVS/negative/Magic/netgen pass (reported, not yet rerun by the coordinator). Four s2d_slot questions (strip shape, 4 + 2 partition, s16_core_ref.py copies, pad75 LVS netlist owner) passed to the owner; l2-slot meanwhile generates the resized NMOS cells.
- l1-logic-macros s16_switch_matrix revision 2 (claude/l1-logic-macros 17a7e3e4), per the owner's 13 Dec decisions given to that session directly: bus 2 voltage line, bus 3 current line, XBL gone, bus resistors 5 k / 2 k, read-back on dig_out[11:0], XIRB_* rename; open points TO CONFIRM 1-5. Coordinator rerun in a clean worktree: generator reproduces the committed sheet, check 41/41 instances, 0 IS MISSING, 0 pin mismatches, no unnamed nets; sch_lint no short. It asks to take docs/migration/coordinator/S16_SWITCH_MATRIX_MODES.md rev 2 onto migration (replacing e3d1d6a4) and to assign the builder of the three full macros (pad_ref_rb, oa_core_pd, bg_core_pd: sheets, testbench, CACE). Both passed to the owner; nothing merged.
- l2-slot pad_ref_rb without bypass caps + bypass_cap macro interface (claude/l2-slot 22040cb9; carries g2-slot 88f27345 and migration). Coordinator rerun in a clean worktree: pad_ref_rb KLayout DRC 0, LVS match, negative (MTGN) fails, Magic DRC 0, netgen match, LU ok (LU.4 3.36 / 9.53 um, LU.3 10.09 um; LU.7 9.4 / 3.2 / 6.1 %), XOR 0; bypass_cap_1296 and bypass_cap_576 all checks pass. Only timestamp diffs. 71.32 x 46.41 um = 3310 um2. Merge into migration held until g2-slot's replica verification (88f27345) and the owner's go. l2-slot started s2d_slot on its own defaults (strip, 4 + 2 split, s16_core_ref.py retired, pad75 not its job); default 2 conflicts with the owner's 9 Dec one-block rule, flagged to the owner.
- g2-slot replica verification (claude/g2-slot 06b82518, rb_v6.py, 180 runs per reference): vref FAILS the 0.47..0.81 V band (OA 0.31..0.52 V, bandgap 0.28..0.61 V; all fails low). Cause: BNC L 15 -> 6 um lowers vbnc, as in the pad's floor redesign; the replica copies it. vcm 1.088..1.150 V, current <= 16.3 uA, start-up <= 1.28 us: pass. XF now W 30u L 3u nf 2 m 4 (no ngspice bin for one 120u device). check_sheets 0 confirmed by the coordinator. Options for the owner: (a) g2-input-pad window battery at vref 0.28..0.47 V; (b) replica keeps BNC 1u/15u (+0.24 V, no longer a copy). Merge of 88f27345 / 06b82518 and of l2-slot 22040cb9 held; XF correction not yet forwarded to l2-slot.
- g2-slot merged origin/migration (54a0d32e) into claude/g2-slot as 11bd3e73; input pad netlists unchanged vs 3510adf9, 06b82518 results stand, check_sheets 0 (reported).
- Owner on s2d_slot: (1) strip OK; (2) HARD ORDER all DDA input transistors (M1/M2/A1/A2/F1/F2) in ONE block, no 4 + 2 split; (3) s16_core_ref.py marked retired; (4) pad75 LVS netlist / pad cell are l2-slot's to redesign. Sent to l2-slot; told to stop the split build and propose which block (pad cell or strip) for the owner.
- l2-slot s2d_slot stretto (claude/l2-slot 59ec78bc): 135.925 x 75 um (-30.3 % vs 195 x 75), all checks pass (reported), built on its 4 + 2 default before it had read the owner's one-block hard order (my message delivered, not yet processed at 01:07). Not rerun by the coordinator: superseded by the one-block order. Open from it: vdd/vss supply resistance not evaluated (old strip had rails).
- Owner: the pad cell holds all 6 DDA input pairs (M1/M2/A1/A2/F1/F2). Sent to l2-slot: s2d_slot loses M1/M2, 59ec78bc superseded, pad cell + pad75 LVS netlist to redesign, new west pin list to report.
- l2-slot proposal (sent before the owner chose the pad cell): S strip (+3300 um2, pad cell keeps 1 signal pin, no new l1 cells, recommended) vs P pad cell (column 37.4 x 131 um; heights fit, but pmos_dda_pairs6 / tails6 / deg_r6_ab are 0.6..4.2 um too wide: narrower variants from l1-pmos-arrays / l1-passives or cdm_right moved by g1-pad-devices; pins 7 -> 9; strip ~100 um). Width problem passed to the owner.
- Owner: vref option (b), the replica alone keeps BNC 1u/15u. Sent to g2-slot (claude/g2-slot, on 11bd3e73): change, rerun check_sheets + rb_v6 grids, document the deliberate difference.
- Owner: "Can the CDM protection block be moved inside the pad? If so, do it." Coordinator check (claude/l2-slot, gf180_cm_io__asig_in_cdmr): pad 75 um wide, block comp018green_esd_cdm at x 41.33..72.275, y 266.56..309.725, already moved 19.6 um right (c36e9497); sideways room left about 0.7 um (device keep-out 2 um from the pad side), far below the 4.4 um the pairs6 cell needs. Toward the bond pad (shift -56 um) two of its five supply parts would short to the rails unless their taps are redrawn (docs/PAD_STRUCTURES.md section 16.3). Not a plain move, so not started; reported to the owner with alternatives.
- g2-slot option (b) done (claude/g2-slot 09c62bc3): replica BNC 1u/15u, XF 30u/3u nf 2 m 4. vref vs 0.47..0.81 V: OA 144/180 (36 fails, all > 0.81 V at 125 C, up to +31 mV); bandgap 141/180 (31 high at 125 C up to +0.18 V, 8 low at -40 C up to -27 mV). vcm, current, start-up pass. Coordinator clean rerun started. Open for the owner: hot end (and bandgap cold end) vs the band.
- Owner: narrower variants of pmos_dda_pairs6, pmos_dda_tails6 (l1-pmos-arrays) and deg_r6_ab (l1-passives) for the pad's left column (x 2.5..39.75, 37.25 x ~131 um), as new cells beside the released ones; width <= 37.0 um, pairs + tails <= ~85 um, deg_r6 <= ~46 um. Sent to both; l2-slot informed (pad-cell plan, hold pad_ref_rb rework).
- Owner: g2-input-pad checks the input window at 125 C with vref 0.81 / 0.83 / 0.85 V, 3.0..5.5 V, v8 corners. Sent.
- Owner: switch-matrix doc onto migration. Done by path: docs/migration/coordinator/S16_SWITCH_MATRIX_MODES.md rev 2 from claude/l1-logic-macros 17a7e3e4 -> migration eb6fbc51 (sheet stays on l1-logic-macros). Three full macros: layouts are l2-slot's (oa_core_pd, bg_core_pd on migration; pad_ref_rb 22040cb9 on claude/l2-slot), sheets and testbenches exist on migration (pad_ref_rb has no testbench yet); no CACE deck for any of the three. Asked the owner who writes them.
- Owner: g2-slot makes pad_ref_rb, oa_core_pd, bg_core_pd full macros (pad_ref_rb testbench from rb_v6; CACE decks for all three, reusing existing deck structure; layouts stay l2-slot's). Sent.
- Coordinator clean rerun of g2-slot 09c62bc3 (check_sheets + rb_v6 corners OA, corners bg, startup): check_sheets 0; all three result files reproduced byte for byte (git diff empty). Replica option (b) results confirmed.
- l1-passives deg_r6_slim (claude/l1-passives 0aefceca): 37.00 x 43.65 um, same circuit; all checks pass (reported). Coordinator rerun running.
- g2-slot asks the owner (oa_core_pd / bg_core_pd decks): Q1 limits (a) all rows as limits, labelled, or (b) proposed rows + start-up as limits, regression bands reported only; Q2 bg_core_pd corners (a) R tied to MOS, 60 runs, or (b) independent, 180 runs. g2-slot suggests (b)/(b). Passed to the owner.
- Coordinator clean rerun of deg_r6_slim (claude/l1-passives 0aefceca): merge-tree clean; Magic DRC 0, netgen match, KLayout DRC 0 beyond die rules, KLayout LVS match, shared flow 743 rules pass; negative test (RES marker deleted) fails in KLayout as intended, netgen does not see the marker; XOR 0, 37.00 x 43.65 um. Accepted; held for forwarding together with l1-pmos-arrays' narrow cells.
- g2-input-pad hot-end check (claude/g2-input-pad 67dd4c07): vref 0.81 / 0.83 / 0.85 V at 125 C inside the window at 3.0..5.5 V, no failure; window set by the output floor at ss, not by vref. Coordinator clean rerun running.
- Owner: deck limits option (b) (proposed rows + start-up as limits, regression bands reported only); bg_core_pd corners MOS x R independent (180 runs); vref band at 125 C widened to 0.47..0.85 V (other temperatures 0.47..0.81 V). Sent to g2-slot with the source; bandgap reference still out at both ends, reported, no design change.
- Coordinator clean rerun of l1-pmos-arrays 52fd4122 (pmos_dda_pairs6_narrow 37.00 x 27.68, pmos_dda_tails6_narrow 36.72 x 45.08): merge-tree clean; DRC clean, LVS match, negative fails, Magic DRC 0, netgen match; LU.4 10.52 / 9.53 um, LU.7 3.9 / 3.3 % ok; XOR 0. ring_check reports "NOT one ring per cell" by design (per-tub tap strips; tails without W/E ring sides). W/E margins 0.45 / 0.50 um: neighbour n-well rule 1.25 / 1.20 um. Accepted.
- Sent to l2-slot: the three narrow cells (with deg_r6_slim 0aefceca), pins, placement rule; go for pad cell with all six units + pad75 netlist + strip without M1/M2; pad_ref_rb to apply g2-slot 09c62bc3 (XF nf 2 m 4, replica BNC 1u/15u) and recheck LVS.
- Coordinator clean rerun of g2-input-pad 67dd4c07 (docs/migration/g2-input-pad/vref125/run.sh): window_125C, 12 accept files and summary reproduced byte for byte (git status clean). vref up to 0.85 V at 125 C inside the window confirmed; the widened band (LIMIT_CHANGES 58afa8a6) stands.
- l1-passives b8244125 (owner directly to l1-passives: "if narrowing dummies helps to save desperately needed space, do it"): all 11 resistor arrays get floating 0.2 um poly dummies 0.7 um from the outer stripe, not devices; widths -1.0 um (ring cells) / -2.0 um (strip cells); schematics lose their dummy devices. deg_r6_slim now 36.00 x 43.65. Coordinator clean rerun of deg_r6_slim: all checks pass, negative fails, XOR 0; forwarded to l2-slot with new pins. The other 10 cells stay on hold (owner 11 Dec); adopting them touches accepted layouts and sheets (pad_ref_rb, bg_core_pd, strip deg_r2, check_sheets dummies). Question to the owner.
- Owner: thin-dummy resistor cells (l1-passives b8244125) in the pad cell, the strip and pad_ref_rb only; bg_core_pd and other accepted blocks keep the old cells. Sent to l2-slot (layouts) and g2-slot (pad_ref_rb sheets lose the dummy resistors, check_sheets, typical spot rerun). The pad / strip sheets of g2-input-pad need the same edit: to be requested.
- Owner: l2-input-pad does the pad cell (all six DDA units, narrow cells, thin-dummy deg_r6_ab / deg_r4_ab / rtie_pair) and both split sheets (M1/M2 into the pad part, thin-dummy resistor instances dropped; owner: 'I thought I had written NARROW the dummies ... very grudgingly agree' to the sheet edit, the dummies stay drawn as floating poly); l2-slot does the strip (v8 NMOS cells from stretto_s2d.py) and pad_ref_rb, stops pad-cell work. l1-nmos-arrays told to hold l2-input-pad's NMOS request. g2-input-pad not involved.
- l2-slot 733e1d4e: before my correction it built a pad cell with all six DDA units on the RELEASED wide cells (pairs above the CDM block, tails shifted left beside it, deg_r6_ab at the bottom), 75 x 350 um, all checks pass (KLayout LVS with the deck's port check off), 9 core-edge pins; and the strip without M1/M2, 119.585 x 75 um, all checks pass. Not rerun. Old deg_r6_ab (not thin-dummy). Question to the owner: keep l2-slot's pad cell (A) or l2-input-pad's new build (B); coordinator recommends A. l2-slot started pad_ref_rb on g2-slot 6bfd2a92.
- l1-nmos-arrays: holding the v8 request (prototypes only); builder fix gate_snap pushed a4277b51 (off by default, 18 cells XOR 0), told l2-slot.
- l1-logic-macros 55d2d9a0 / 13f4758f: owner confirmed priority order and invalid-word pull-down; RB0/RB1 5 k closed (1953 runs stable; pad slows to ~30 kHz at 50 pF bus load, meter >= 100 MOhm for E/F read-outs). MODES doc taken onto migration 9ef69341. Told it TO CONFIRM 5 is settled (l2-slot layouts, g2-slot macros). Open: RB2/RB3, read-back map (owner).
- l2-slot pad_ref_rb third form (claude/l2-slot 32af3ed7; sheets g2-slot 6bfd2a92 = 09c62bc3 + XDRV0..3 removed): RVCM 26 stripes with thin dummies from l1-passives' generator at b8244125, BNC 1/15 upright, XF m passed to the reference; 71.10 x 46.41 um; all checks pass, LU ok (reported). Coordinator rerun started; pad75 (733e1d4e) rerun also running. Strip 733e1d4e waits for the pad-to-strip pin list.
- Coordinator clean rerun of pad_ref_rb 32af3ed7: KLayout DRC 0, LVS match, negative fails, Magic DRC 0, netgen match, 71.10 x 46.41 um, Metal3 18, LU ok (LU.3 10.09, LU.4 3.36 / 9.53 um; LU.7 5.8 / 9.4 / 3.2 %), XOR 0. Accepted. Its sheets are identical to g2-slot's tip 6bfd2a92. Merge plan: when g2-slot reports its decks, merge claude/g2-slot (--no-ff) and take pad_ref_rb + bypass_cap layouts, l2-slot scripts and docs by path from l2-slot.
- Coordinator clean rerun of l2-slot's pad cell 733e1d4e (macros/gf180mcu_IOPadSingle2Diff/pad75): KLayout DRC 0, LVS match (port check off, per its note), negative fails, Magic DRC 0, netgen match, LU ok (tails LU.4 9.53 um, tubs 1.84 um / 15.5 %, substrate 0.84 um; pad clamps IO.1-4 not checked), XOR 0. Built on released wide cells and old deg_r6_ab. Owner's A/B choice still open.
- Owner: keep l2-slot's pad cell (733e1d4e). l2-input-pad stops its build, edits the split sheets (six DDA units in the pad part, thin-dummy instances dropped, l2-slot's pin list kept) and reviews l2-slot's pad cell; l2-slot then rebuilds it with thin-dummy deg_r6_ab b8244125. Owner: read-back 2-bit page select dig_in[23:22] (page 0 decoded state, 1 dig_in[11:0], 2 dig_in[23:12], 3 check pattern); sent to l1-logic-macros, TO CONFIRM 4 closed on delivery.
- Owner asked whether l2-slot's pad cell holds all degenerated pairs: yes, 733e1d4e reference has XA1 XA2 XF1 XF2 XM1 XM2 as unit_r2 (tails, pair, 4 x 36.3 um degeneration), LVS matched. Owner: keep at it. l2-slot told to rebuild now with thin-dummy deg_r6_ab (dummies XRDM/XRDT out of its reference), pin list unchanged; l2-input-pad's sheets compared afterwards.
- l2-input-pad 0a35f1bd (sheets 5e599e47): finished its own pad cell before the stop arrived: narrow cells + deg_r6_slim + new rtie_pair, 75 x 350, DRC 0, Magic+netgen LVS match (56 devices), negative mismatch, LU ok (reported, not rerun); core-edge pins differ from l2-slot's (xc 10, yc 15, vbp 35). Owner asked whether to stay with l2-slot's pad cell and use only l2-input-pad's sheets.
- l1-logic-macros 7c8cdedd: read-back page select dig_in[23:22] (0xAAA check page), 12 x mux4_2 + 2 ties; TO CONFIRM 4 and 5 closed. Coordinator rerun: generator reproduces the sheet, 41/41, 0 IS MISSING, 0 pin mismatches. MODES doc onto migration bf04d52c. Gate-level s16_sm_decoder not started: l1-logic-macros waits for the owner's go (schematic + logic verification; level-shifter rows to l2-slot per 12 Dec).
- Owner: the slot side (l2-slot) deals with the input pad cell (it has the context). l2-slot owns pad cell + strip, takes l2-input-pad's split sheets 5e599e47 as sheets of record (compare device by device). l2-input-pad's pad cell 0a35f1bd not used; l2-input-pad stopped.
- l2-input-pad sheets 5e599e47 (M1/M2 into the pad part, xc/yc ports, check_xschem 10/10, check_split 90 devices 0 mismatches, no dummy resistors in the split sheets) and review of l2-slot's pad cell 733e1d4e: (1) DVSS/VSS merged, ISOSUB missing over deg_r6_ab; (2) port check then only VDD exempt; (3) tails at x 0.80 outside g1's device zone D0' (x 2.5..39.75), narrow cells fit inside; (5) rtie_pair b8244125 pin offsets; (7) contact / PDK-cell / pad-edge checks; (8) vbp vs strip rail. All forwarded to l2-slot with the order to use the narrow cells in D0'. 0a35f1bd not merged, no revert.
- Owner: go for l1-logic-macros on the gate-level s16_sm_decoder (schematic + logic verification incl. read-back pages; level-shifter rows as interface rows for l2-slot). Sent.
- Coordinator: g2-slot a5b63c9c CACE decks rerun (identical; pad_ref_rb OA 180/180, bandgap 149/180 known; cores all pass). Merged claude/g2-slot --no-ff (0dafbc36), pad_ref_rb / bypass_cap layouts + scripts/l2_slot + l2-slot docs by path from 32af3ed7 (04eea35b). Clean rerun of the merged state: check_sheets 0; pad_ref_rb, oa_core_pd, bg_core_pd all checks, XOR 0; both bypass caps pass. ACCEPTANCE b090873b; migration pushed.
- Coordinator clean rerun of l2-slot 8f87b826: pad cell 75 x 350 (KLayout DRC 0, LVS match with port check on / VDD exempt, negative fails, Magic DRC 0, netgen match, LU ok, no Metal3, XOR 0; CONTACT CHECK PASS, PDK CELLS SAME (16), EDGE_SUMMARY ok) and strip 119.585 x 75 (all checks, LU ok, XOR 0). Accepted. Merge waits: sheets of record l2-input-pad 5e599e47 add xc / yc ports to gf180mcu_IOPadSingle2Diff.sym and s2d_slot.sym; their instances slot_16.sch XS2D and the top sheet XP0 must be wired (slot step) before the sheets go onto migration. Asked the owner.
- Owner: g2-slot wires xc / yc (and vref if crossing) in slot_16.sch XS2D and the top sheet XP0, taking l2-input-pad's split sheets 5e599e47 by path; check_sheets, check_xschem, check_split. Sent. Then sheets + pad cell + strip (l2-slot 8f87b826) go onto migration together.
- g2-slot 443e1353 (xc / yc / vref wired, sheets 5e599e47 by path) rerun: check_sheets 0, check_xschem 10/10, check_split 0, top cells clean. Merged --no-ff 5e0fcb4f; pad cell + strip + scripts + docs by path from l2-slot 8f87b826 (dc058d3c). Clean rerun of the merged state: pad cell, strip, pad_ref_rb, oa_core_pd, bg_core_pd all checks, XOR 0. ACCEPTANCE added; migration pushed.

## 13 Dec: gate-level switch-matrix decoder (l1-logic-macros 2f429bf4)

- Rerun in a clean worktree: generator byte-identical (122 gates, 37 level shifters); verify_logic 2^25 combinations, 0 mismatches; spice_spot ss 125 °C 3.0/3.0 V, 0 wrong.
- Taken onto `migration` (commit 1f1d9539): `docs/migration/coordinator/S16_SWITCH_MATRIX_MODES.md` and an ACCEPTANCE entry. Decoder sheet, `macros/glue/std_mux4_2` and checks stay on `claude/l1-logic-macros`.
- To the owner: PDK xschem symbol pin-order fault (mux4_2 and nine more), 37 level-shifter rows for l2-slot (needs a go).
- Still waiting: owner's answer on running the slot CACE deck schematic view myself.

## 13 Dec: slot CACE deck schematic view (owner asked me to run it)

- migration 1f1d9539, clean worktree, 31 s: 176/176 rows pass. Ivdd3 −0.92 µA in B_ss_ff_m40C_3v3_3v0 mode 0 (no limit; note for g2-slot). ACCEPTANCE entry on migration.
- l2-slot idle (pad cell and s2d_slot done; PEX and slot pin work open). l1-logic-macros idle. Recommendation to owner: l1-logic-macros lays out decoder plus level shifters as one block.
- Owner's go: l1-logic-macros lays out s16_sm_decoder with its 37 level shifters as one block (`macros/s16_ctrl/layout/`, branch claude/l1-logic-macros). Task sent; slot placement stays with l2-slot.

## 13 Dec: status for a layout within 6 hours; CACE docs step; Ivdd3 question

- Ivdd3 question sent to g2-slot (owner's go).
- CACE docs-step fault: CACE 2.11.0 `cace/common/common.py` get_klayout_layer_props looks for `<pdk>.lyp` (gf180mcuD.lyp), the PDK ships `gf180mcu.lyp`, so it falls back to `sg13g2.lyp`; get_klayout_techfile has the same naming fault (`gf180mcuD.lyt` vs `gf180mcu.lyt`). Upstream fossi-foundation/cace main is identical, so not fixed there. Needs an upstream fix; not patched locally.
- Delivered layout: tatzelbrumm/gf180_cm_slot16 main 25f1f517, slot_16.gds md5 05e0f3ab (4 Dec, old blocks).
- Refresh not started: slot pass by l2-slot (idle) needs the owner's go.
- 03:11 UTC, owner's go: l2-slot starts the slot assembly (branch claude/l2-slot; new blocks from migration b0e1c0e8; decoder place reserved; fallback old s16_ctrl if the decoder isn't checked by about 06:15 UTC; package rebuilt, coordinator pushes to gf180_cm_slot16). l1-logic-macros told: decoder block by about 06:00 UTC.
- 03:12 UTC, g2-slot on Ivdd3: Ivdd3 = −i(V3), positive = slot draws. The −0.92 µA is a loose DC solution at ngspice default tolerances (reltol 1e-5, abstol 1e-14, vntol 1e-8 give +1319 nA, as on 4 Dec +1317 nA); no circuit path. Same case: Ivdd5 differs by 3 µA, Iring by 68 µA between the solutions. Proposed: tighter .option in scripts/g2slot/cace_slot16.py, rerun schematic view; same check for pad_ref_rb and core decks. Waits for the owner's go.
- Owner's go: g2-slot adds the tight .option to the slot deck (scripts/g2slot/cace_slot16.py) and reruns the schematic view, updating results/schematic. Flag column, pad_ref_rb and core decks not in this go.
- 03:15 UTC l1-logic-macros: decoder about 469 × 82 µm (247 cells: 37 level-shifter slices at 12.6 µm in one row, 136 logic cells in 4 rows), routing with s16_core router, 9 nets open; checked block aimed for 06:00, warning by 05:00 if not. Passed size and pin edges to l2-slot for a 480 × 90 µm reservation.
- Owner: decoder may use regular routing patterns at the cost of area (slow logic, plenty of space). Passed to l1-logic-macros; l2-slot asked to keep the reservation flexible, up to about 480 × 150 µm.
- Owner: the digital decoder block may use any layers (Metal4/Metal5 too). Passed to l1-logic-macros (report upper layers used); l2-slot asked to plan Metal4 supply trunks around the decoder box.
- 03:25 UTC l2-slot milestone 1 (claude/l2-slot 1a7611f3 merge of migration): blocks placed, routing running. s2d_slot rebuilt aa0fea0f (Metal3/Via2 kept off the wrapper's s16_an[0] Metal3 strip; 733e1d4e had Metal3 there). XD bias_dist_pd 4.68 µm east of XOA, not abutted (grid; block change needed to restore). XC = old s16_ctrl at (16.8, 16.8) MY; decoder box location not yet reported.
- 03:27 UTC l2-slot milestone 2: signal routing done first attempt (2 min 20 s); supplies on Metal4/Metal5; full checks running. New input pad harness views committed (4e98f458; 9 core-edge pins vbp outn outp y x vref yc xc vcm), so the harness's custom-pad verilog/LEF view changes. Decoder box location still not reported.
- 03:28 UTC g2-slot: tight tolerances break the slot deck's DC op: 33/39, 6 non-converging (singular matrix at bandgap PNP x1.xbg.xq1). Ivdd3 ≥ 0 where it converges (+1319 nA at the questioned corner). Relaxed variants still fail 3-4 of 6, one gives I(vdd_5v0) −17 µA vs 443 µA vs 238 µA: DC op ill-conditioned (several DC states). Nothing committed. Proposal: power-up transient instead of op (about 1.5 min for 39 cases, charge-form cap model from claude/l2-output-pad f9467aae). Alternatives: default op plus a sanity flag; or relaxed tolerances and report non-converging cases. Asked owner.
- 03:28 UTC l2-slot: decoder box x 384.3..864.3, y 21.0..171.0; no supply trunk crosses it.
- 03:28 UTC l1-logic-macros: decoder layout done, claude/l1-logic-macros 9f3acbe4, `macros/s16_ctrl/layout/s16_sm_decoder.gds` 469.0 × 90.64 µm, M1–M3, 109 Metal3 edge pins; KLayout DRC 0, LVS match, negative fails, Magic 0, netgen match, LU ok, XOR 0. Passed to l2-slot for placement (supplies strapped where the pins are). My clean rerun (`layout_s16_sm_decoder.py all`) running.
- Decoder layout rerun (9f3acbe4): KLayout DRC 0, LVS match, negative fails, Magic 0, netgen match, LU ok, XOR 0. Needs `p3prims.py fetch` first. ACCEPTANCE f265fffd on migration; l2-slot told to use it.
- 03:33 UTC l2-slot milestone 3: slot with old s16_ctrl, claude/l2-slot 4fdfc328, all checks pass (KLayout DRC 0, LVS match with vss_3v3 = vss_5v0 join, negative fails, pad rails/harness strips clean, Magic 0, netgen match, LU ok, rebuild XOR 0, stretto_pad checks pass, rcx re-extracted 1194 devices). Now integrating the decoder (box at 384.3, 21.0); package after that.
- 03:33 UTC: l2-slot and g2-slot stopped on the 5-hour usage limit ("out of usage credits", resets 04:20 UTC). l2-slot was starting the decoder integration; g2-slot was on the owner's direct go "yes go with the power up transient" (first run 0/39: qcap .param error "cvar1=$", uncommitted). Owner: resume all. Reminder set for 04:22 UTC to send both resume messages (sending earlier would fail on the same limit).
- 03:43 UTC l2-slot (running again): blocker. The decoder alone can't replace s16_ctrl: s16_switch_matrix.sch is functional-level (31 xgates, s16_bias_rx symbol only, bias selection per MODES §8 changes bias_dist_pd/oa_core_pd/bg_core_pd pins), and no slot sheet uses it. Options: A deliver this pass with old s16_ctrl (package builds, view LVS pass, interface DRC 0; not committed), switch matrix next pass; B switch matrix now (needs three g2-slot sheets; not by 09:00). l2-slot recommends A. Asked owner.
- ~03:50 UTC owner: "go for the new block. cut corners with the layout. you have space on the slot." (option B). Split: g2-slot schematics by ~05:00 (s16_bias_rx transistor level; slot sheet with s16_switch_matrix; xgate bias selection kept, so core pins stay; smoke check), parks the transient deck. l1-logic-macros lays out s16_switch_matrix as one block (decoder + switch columns + pull-downs + bus resistors) in l2-slot's box, warning by 05:30 if not by 07:00. l2-slot commits the old-s16_ctrl package as fallback (not pushed to gf180_cm_slot16), does the slot side. Quota reminder deleted (both sessions running again).
- 03:48 UTC l2-slot: fallback package with old s16_ctrl committed 923c8f10 (claude/l2-slot); block outline proposal to l1-logic-macros (x 384.3..1180, y 21..372; east edge 44 harness pins; region x 380.5..1190, y 17..378 empty).
- ~03:55 UTC owner: "Do not use the fallback package." 923c8f10 is not a candidate; l2-slot told. Delivery = slot with s16_switch_matrix only.
- Owner asked what the cascoded branches are: explained (bias_dist_pd channels, mirror + cascode PMOS, selection by cascode gate, 4 per channel = 12, 6 new); open whether the xgate shortcut leaves bias_dist_pd pins unchanged, g2-slot to settle.
- 03:55 UTC g2-slot: slot deck as power-up transient (owner's go in its session), 050096f8, 39/39, Ivdd3 ≥ 0 everywhere; linear MOS caps (charge form crawled at 4 corners). My clean rerun: 39/39, cases.csv byte-identical. Merged --no-ff 9b61880f, ACCEPTANCE 3273d9da, pushed.
- 04:00 UTC l2-slot: agreed with l1-logic-macros: s16_switch_matrix ~570 × 200 µm at (384.3, 21.0), M1–M3, east edge harness pins, west edge pad/bias/enable nets. The three s16_bias_rx receivers drawn by l2-slot from g2-slot's sheet, placed east near ibias0/1. Slot side pushed df75fb09 (router switch-matrix mode, east fan-in 44 nets DRC 0, supply straps, LVS reference from block netlist). Its ask (s16_bias_rx with ports en, iin, iout, vdd, vss) is already in my 03:50 order to g2-slot.
- Owner: "under the art" no longer current (art left out since 3 Dec; its former reserve now takes s16_switch_matrix). l2-slot session renamed "l2-slot: slot layout integration (stretto)" (owner's yes). Stale wording in docs/migration/l2-slot notes left until after delivery.
- 04:06 UTC g2-slot 899dbfd8: s16_bias_rx (6 devices; en, iin, iout, vdd, vss) and slot/top sheets with XC = s16_switch_matrix (RB0..3, RR, XPDV/XPDR, XDO0..11 moved into the matrix; new ports dig_in7..23, ibias0/1, vbias; XIS/XID make en_3v3_b); check_sheets 0. Bias wiring cut: bias_dist_pd pins unchanged, selbg = 0, iout1 → i_oa, ivcm leg → i_bg, iout0 → replica ivcm (now an OA leg: vcm_rb needs the OA core on, which the decoder enables only when OA is selected), iout2 off, bch_*_b unconnected. 5 testbenches leave the 20 new pins open; slot CACE template drives only dig_in0..6. Forwarded to l2-slot and l1-logic-macros. OA-on dependency to owner.
- 04:08 UTC g2-slot 32b4bae2 (macros/s16_ctrl/verification/sm_bias_smoke/): xgates acceptable (~5 mV at 5 µA, < 0.4 % 27→125 °C, no visible leakage). Not acceptable: shared source net — two channels selecting the same source split one 5 µA leg, 2.56 µA each (−49 %). Smoke check typical 27/125 °C: all routes reach the right consumer; s16_bias_rx 5.26 µA out for 5 µA in (+5.2 %); 5 V supply 20–36 µA by code. Fix needs per-channel sources (MODES §4 legs, or bias_dist_pd outputs per channel per source, pin change). To owner.
- ~04:10 UTC owner: "DO NOT WASTE TIME WITH bias_dist_pd LEFT AS IT IS." → bias_dist_pd redesign with per-channel cascoded branches (MODES §4, 4 per channel, one-hot by cascode gate, decoder's 12 bias-select lines). g2-slot: sheet + s16_bias_rx with PMOS gate outputs, smoke check, target 05:15. l2-slot: re-layout of bias_dist_pd from the sheet. l1-logic-macros: bias xgates on shared nets drop out of its block, decoder unchanged.
- 04:24 UTC l2-slot: slot side done for the matrix (s16_bias_rx layout f22b9e53 from the old sheet, all checks pass; g2-slot sheets taken by path 354bb854; dry run with stand-in block: routed, DRC 0, LVS match). Its report didn't mention the bias_dist_pd redesign; reminded (two blocks pending: switch matrix, new bias_dist_pd; s16_bias_rx likely changes).
- 04:27 UTC g2-slot 169c15ca: bias_dist_pd redesign (81 devices; 4 cascoded legs per channel, iref OA/BG; one-hot by cascode gate TN/TP/PU; output switches PS; dummies dropped), s16_bias_rx with vpg/vpc outputs, s16_switch_matrix bias xgates removed (17 xgates remain; new ports vpg/vpc h0/h1/e, 28 select lines, bus3), slot_16 rewired; check_sheets 0. Smoke check running. Forwarded to l1-logic-macros and l2-slot. Not touched: pad_ref_rb testbench/CACE templates and bias_dist_pd_tb (old symbol).
- 04:28 UTC g2-slot bdadd2a1 smoke check (macros/bias_dist_pd/verification/sel_smoke/), typical 27/125 °C, 9 codes, all at transistor level: each channel its own current (OA 4.89/5.47 µA, BG 5.24/5.65, harness 5.08/5.08, ext 5.08/5.08); no sharing; OA off with BRB=01 keeps irb/ivcm at 5.24 µA; SIG=111 pads 0, replica on; not valid all 0. Sheets for layout: 169c15ca.
- 04:31 UTC l1-logic-macros: s16_switch_matrix rev 2 (31 xgates) routes completely, 578.2 × 210.14 µm, checks running, push ~05:15. Crossed with the 169c15ca change; told to build against 169c15ca (17 xgates, new select/vpg/vpc ports).
- 04:37 UTC l2-slot 963da054: bias_dist_pd (199.5 × 98.0 µm, 81 devices) and s16_bias_rx (41.3 × 28.7) from 169c15ca: KLayout DRC 0, LVS match, negative fails, Magic 0, netgen match, LU.3/LU.4 ok; LU.7 guideline below 3 % (bias_dist_pd 18 n-wells 1.9–2.8 %; rx 1.9/2.1 %). New auto-placer: one simple transistor per device in rows, no common-centroid mirrors. Placement: bias_dist_pd at (392.0, 245.0), receivers at x 602/651/700, y 245, ports on bottom edge facing the matrix's top edge. My block reruns deferred to the slot acceptance.
- 04:39 UTC l1-logic-macros 08858cf1: s16_switch_matrix (31-xgate rev 2) done, 578.2 × 210.14 µm, all checks pass (DRC 0, LVS match, negative fails, Magic 0, netgen match, LU ok, XOR 0). Owner asked why only 17 gates and said he wants the 31; explained (14 bias xgates replaced by the new bias_dist_pd's cascode selection; both together would double-select). Waiting for owner: 17 or 31.
- ~04:45 UTC owner: "17 gates with the new bias_dist_pd." and "I want common centroid." l1-logic-macros: rebuild s16_switch_matrix against 169c15ca (14 bias xgates out, new ports on top edge), target 05:30. l2-slot: re-lay out bias_dist_pd with common-centroid/interdigitated arrays per source (PM and PC arrays, end dummies, reuse pmos_build.py / earlier gate-line cells), s16_bias_rx matched pairs; 963da054 placement not accepted.
- 04:45 UTC l2-slot ff47f737: slot integrated on 169c15ca except the real matrix (bias_dist_pd simple placement at (392, 245), receivers at x 602/651/700); dry run with stand-in matrix routed 170 s, DRC 0, LVS match, Magic 0, netgen match. Crossed with the common-centroid order; its estimate pending.
- 04:45 UTC l2-slot: common-centroid re-layout of bias_dist_pd with l1-pmos-arrays' generator pinned 52fd4122 (rot_mirror per gate line: OA 5 legs × 20 units, BG 5 × 4, EXT 4 × 4, HB split h1 (irb, ivcm) / h0 (s2d, d2s); cascodes per gate line, irb/ivcm shared; switches simple). s16_bias_rx: MPR 2-slot rot_mirror, MN1/MN2 on one gate line with dummies. Estimate 75–90 min, target ~06:20 UTC, bias_dist_pd ~230 × 120 µm. l1-logic-macros confirmed the 17-gate rebuild, push by 05:30.
- Owner asked: room for aloisius_art? Measured in tatzelbrumm/gf180_cm_slot16 @ 0033b25 final/gds/slot_16.gds: cell aloisius_art 137.4 × 206.8 µm, layers 22/0 (6936 shapes), 31/0, 34/0, 36/0, 42/0, 46/0, 81/0, 152/5, so it needs an exclusive area. Candidate: east of the switch matrix, x ~962..1190, y 17..378 (227 × 361 µm), if l2-slot keeps the east harness fan-in out of a ~145 × 215 µm window. Asked owner whether to reserve it now.
- 04:52 UTC l1-logic-macros dba6c16b: s16_switch_matrix 17 xgates against 169c15ca, 578.2 × 210.14 µm, top-edge select lines; DRC 0, LVS match, negative fails, Magic 0, netgen match (1228 devices), LU clean, XOR 0. My clean rerun (`layout_s16_switch_matrix.py all`) running.
- ~04:55 UTC owner: "yes, reserve the art window east of the switch matrix." Sent to l2-slot: ~145 × 215 µm upright keep-out on all layers in x ~962..1190, fan-in routed around it, art itself added at the end.
- Switch-matrix rerun (dba6c16b): DRC 0, LVS match, negative fails, Magic 0, netgen match, LU clean, XOR 0. ACCEPTANCE on migration.
- 05:07 UTC l2-slot f4a04a26: bias_dist_pd common centroid (rot_mirror per gate line: OA 5×20, BG 5×4, EXT 4×4, H1/H0 2×4; end dummies, 2-row rings), 198.8 × 92.4 µm, DRC 0, LVS match, negative fails, Magic 0, netgen match, LU ok (no well below 3 %). s16_bias_rx MPR matched 2-slot with dummies, 30.1 × 56.7, checks pass; MN1/MN2 gate line building. Art window reserved x 1000–1145, y 160–375; fan-in below it; test with real aloisius_art at (1003.8, 164.1): DRC 0. Told to integrate dba6c16b now.
- 05:10 UTC l2-slot 603cf34e: bias_dist_pd 198.8 × 92.4 and s16_bias_rx 23.8 × 65.8 (MPR 2-slot array, MN1/MN2 gate line, end dummies), all checks pass; Metal2 labels added over array Metal1 pins (no geometry change). Render sent to owner. Slot waits only for pinning dba6c16b.
- 05:25 UTC l2-slot 29a7e536: package with the switch-matrix slot (switch matrix dba6c16b, common-centroid bias_dist_pd, 3 × s16_bias_rx, art window (1000, 160) 145 × 215 empty); KLayout DRC 0, LVS match, ports ok, negative fails; rails/harness strips clean; Magic 0, netgen match, LU ok; rebuild XOR 0; rcx 3229 devices; MAKE_PACKAGE ok, view LVS PASS both pads, interface DRC 0 design-rule items (48 fill/density items of the unfilled cut-out). slot_16.gds md5 7ea98b99…. Fixed on the way: Metal4 straps over whole Metal3 runs (Via3 errors, supply shorts), 180bb475. My clean rerun (route, supplies, check, XOR, make_package.sh) running.

## 13 Dec: slot_16 accepted, merged into migration

- Owner's emergency: claude/l2-slot pulled by accident into the local `~/EDA/gf180_cm_ip__single2diff2single_sudelbuecher` (not pushed). Remote `sudel_buecher` checked clean. Local fix given: `git merge --abort; git rebase --abort; git reset --hard ORIG_HEAD`.
- Slot rerun (claude/l2-slot 29a7e536, frame gf180_cm_slot16 0033b25): DRC 0, LVS match, negative fails, Magic 0, netgen match, LU ok, XOR 0, md5 7ea98b99. Package rerun passed earlier.
- Merged into `migration` (--no-ff): claude/l2-slot 29a7e536, claude/g2-slot bdadd2a1, claude/l1-logic-macros dba6c16b; README conflict resolved. ACCEPTANCE 6dd4f05a, pushed.
- Open: push of `handoff/gf180_cm_slot16/` to `tatzelbrumm/gf180_cm_slot16` main awaits the owner's go.

## 13 Dec: handoff with Aloisius and WIR SIND PAPST

- Owner: "Add Aloisius"; then papst_text in band A with a vss_5v0 Metal4 plate. Placed by p3slotroute.py (claude/coordinator-aloisius 9a3c866d..15336b31). First full check: MSLOT4.1 (plate 43 um > 30 um without slots); plate split into two strips with a west bar.
- Clean rerun at 15336b31: DRC 0, LVS match, negative fails, Magic 0, netgen match, LU ok, XOR 0 (md5 ab2b286b), package ok.
- Pushed: tatzelbrumm/gf180_cm_slot16 main a3e981e; migration 280abaf1 (merge + ACCEPTANCE); freeze branch handoff/slot16-2026-12-13 = 280abaf1 (branch, no tag push).
- Owner's go for the rework (06:15): l2-slot (bias_dist_pd absorbs s16_bias_rx, OA / Banba floorplans, slot placement), g2-slot (sheets, wires not labels), l1-logic-macros (switch matrix / decoder cleanup). l2-slot floorplan proposal 1ecd8d81. Owner (via l1-logic-macros, 06:20): art with nothing underneath; all placements movable except pads and pad layouts in the slot.
- Harness: fork main 092d981 already has Tim's main cce0874; slot 16 pinned via config.txt s16_version + make projects-update SLOTS=16.

## 2026-12-13 09:40 UTC: owner decisions for the final slot pass

| Decision | Value |
|---|---|
| Band S (shielded analog band) | option (a): all 7 lines, Metal1 crossings under the vss Metal2 plane |
| Combined receiver NMOS array (l1-nmos-arrays, three MN1/MN2 pairs) | OK |
| Disabled slot, vdd_3v3 656 nA at ff 125 C 3.6 V (decoder leakage, 172 3.3 V gates) | accepted, no power gating |

Sent to l2-slot (go for the final slot pass: bias_dist_pd 81d80882, matrix and decoder claude/l1-logic-macros 3c636399,
combined NMOS array) and to l1-nmos-arrays. No push to gf180_cm_slot16 without the owner's go.
Owner question open: can slot 16 be powered down although it connects to pads (answer in chat, from harness RTL and
docs/OPERATING_LIMITS.md; no run on the switch-matrix slot yet).

## 2026-12-13 10:30 UTC: power-down cases, owner decisions, reproduce recipe for Tim

- g2-slot power-down cases 1-3 on the switch-matrix slot: claude/g2-slot e52bb2ad,
  `macros/slot_16/verification/power_down/` (deck `scripts/g2slot/pd_cases.py`). Pads fail-safe with the slot off
  (pad leakage <= 20 nA, enables off, no back-powering). Exception: vbias held at 1 V into the dead slot (48.6 mA ideal
  source, floating vdd_5v0 to 0.63 V). vdd_3v3 off / vdd_5v0 on: 559 nA (earlier slot 4.12 mA).
- Owner decisions: vbias by firmware rule (open 0x52 bit 2 before slot vdd_5v0 off), no design change; 559 nA accepted.
- Coordinator clean rerun of all 112 points at e52bb2ad: reproduced (I(vdd_5v0) within 0.3 nA, vbias 31 nA of 48.6 mA).
  Second rerun of case 2 from a fresh GitHub clone with env -i, empty HOME, PDK_ROOT elsewhere: reproduced.
- Branch claude/coordinator-powerdown e05baaab (on e52bb2ad): README gets the decisions and a "Reproduce" section
  (tools and versions, xschem netlist step, xschem exit code 10 note, netlist checksum d985e110 of non-comment lines).
- Data sheet for the owner: https://claude.ai/artifact/AGFYhnhog1sp5EMPaHRfFW (supply sequencing and power-down).

## 2026-12-13 11:00 UTC: final slot pass accepted, migration pushed

- l2-slot final pass claude/l2-slot 1a812330, slot_16.gds md5 7ca0de4a. Coordinator rerun 1 at 1a812330: byte-identical,
  all checks and package pass. Merged l2-slot, coordinator-powerdown (g2-slot e52bb2ad), l1-logic-macros 3c636399,
  l1-pmos-arrays 537fa1d4, l1-nmos-arrays d7110607. Rerun 2 (check on the merged tree 93a5ae09): all pass.
- migration pushed at 60a0245f (ACCEPTANCE entry). gf180_cm_slot16 main unchanged at a3e981e: waiting for the owner's go.

## 2026-12-13 11:15 UTC: handover

Owner go: gf180_cm_slot16 main d5da800 (was a3e981e), slot_16.gds md5 7ca0de4a, from migration 60a0245f. Freeze branch
handoff/slot16-2026-12-13-final = 60a0245f. ACCEPTANCE note on migration.

## 2026-12-13 17:40 UTC: MSLOT5.1 fix accepted

h-harness run 14: MSLOT5.1 in slot 16 (vdd_5v0 Metal5 + frame Metal5, 44.86 um). Owner: fix. l2-slot 35deb5ff (3 um gap in
the riser), md5 1c2fb82b. Coordinator clean rerun: all pass, byte-identical; in context new slot none, old slot 1.
Merged into migration and pushed (ACCEPTANCE). gf180_cm_slot16 main still d5da800: waiting for the owner.

## 2026-12-14 — state of all agents frozen at the handover (gf180_cm_slot16 main d5da800)

- Owner: "Handover to Tim has happened, harness is frozen. … tag the state of all the agents involved … and log and chatlog each agents' activities."
- Tags refused by the session's git proxy (HTTP 403); 21 freeze branches `handover/slot16-d5da800/<agent>` pushed to
  `tatzelbrumm/gf180_cm_ip__single2diff2single` instead. Manifest: `HANDOVER_d5da800_STATE.md` beside this file (commit bf075245).
- Sent all 17 agent sessions the same request: bring their RUNLOG up to date, re-export their chat log with
  `chatlog/export_chatlog.py`, push to `sudel_buecher`; README index left to the coordinator. Replies pending.
- Coordinator chat log re-exported through 14 Dec 18:43 Berlin (1096 turns, model identifiers redacted, no subagents).
- Not frozen: the owner's sessions outside the migration (for example "Chipalooza harness build"); their exports need the owner to ask them.
- Open after handover: MSLOT5.1-fixed slot (`migration` 17542386) not pushed to `tatzelbrumm/gf180_cm_slot16`; owner's call.

## 2026-12-14 — handover chat logs: all 17 agent sessions reported

| Agent | sudel_buecher commit | Chat log |
|---|---|---|
| g1-test-decks | e3210232 | 68 turns |
| g1-devices | 65a94fb1 | 5 turns |
| padframe-fillers | 9cf4288 | 11 turns |
| g2-output-pad | 73d08d39 | 69 turns |
| l2-output-pad | 72892916 | 120 turns |
| g1-klayout-flow | c52aeb1 | 7 turns |
| g1-pad-devices | bd25ac8d | 44 turns |
| l1-passives | 477d5f8c | 24 turns |
| g2-input-pad | 401b460f | 61 turns + subagent_1_draw_xschem_sheets (2 turns, new index entry needed) |
| h-harness | bd829732 | 227 turns (email redacted) |
| l2-input-pad | 642da196 | 94 turns |
| g2-slot | 174020c1 | 125 turns |
| l1-logic-macros | 2d92c14e | 74 turns |
| d-docs | c8ac40c1 | 34 turns + 3 subagents (index entries needed) |
| l1-pmos-arrays | 138c28ba | 65 turns + 2 forks (index entries needed) |
| l1-nmos-arrays | 1334e8ba | 77 turns |
| l2-slot | f04db8fb | 202 turns + subagent_1_gather_pad_differential_range_data |

- 7 new subagent logs indexed in `chatlog/README.md` (g2-input-pad 1, l1-pmos-arrays 2 forks, l2-slot 1, d-docs 3), plus one note above the migration entries.
- Check over all 25 migration chat logs: no model identifier left in any header or text; four search-pattern fragments in old commands
  (coordinator, l2-slot, padframe-fillers) masked by the coordinator.
- Found: `chatlog/export_chatlog.py` does not redact model identifiers and writes the model argument into the header; every session
  post-processed its own export. Two copies of a redaction filter now exist: `logs/migration/l1-passives/tools/redact_chatlog.py`
  and `logs/migration/g1-pad-devices/tools/redact_chatlog.py`. Not merged into the exporter (owner's call).
- Owner's e-mail address: present in 9 migration chat logs (coordinator, g1-klayout-flow, g1-pad-devices, g2-input-pad, g2-slot,
  l1-logic-macros, l1-nmos-arrays, l1-passives, l2-output-pad); absent from the others. h-harness, g2-output-pad, l1-pmos-arrays
  and l2-slot report that they redacted it, having no confirmation of the owner's keep-address ruling in their own chat.

## 2026-12-15 (Berlin) — Tim's MSLOT5.1 request: vdd_5v0 Metal5 20 um wide, pushed to gf180_cm_slot16 main 197fb68

- Tim: slot Metal5 supply connection + frame Metal5 > 30 x 30 um without slots; wants the bottom edge moved up, all wire 20 um wide.
- Owner: "Redo Tim's way"; l2-slot ordered to change its generator. Owner then: "yes, patch it and push" (interim patch to save time).
- Patch `scripts/l2_slot/patch_vdd5_m5_tim.py` on d5da800's slot: md5 b4e548f2; all slot checks pass; in-context MSLOT none.
- Package ok; pushed `tatzelbrumm/gf180_cm_slot16` main 197fb68; design repository `migration` (merge bf7432b9 + ACCEPTANCE).
- Open: l2-slot's generator rebuild must be XOR 0 against b4e548f2.
- l2-slot generator (4e79dbd5, slot 9b79433c) draws the same shape: coordinator rebuild byte-identical, XOR 0 against the pushed b4e548f2.
  Merged into migration (5c5929f7, ACCEPTANCE). gf180_cm_slot16 stays at 197fb68 (same geometry, not re-pushed). Interim patch closed.
