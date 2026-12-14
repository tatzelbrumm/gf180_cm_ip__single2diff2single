# RUNLOG l1-passives

Session `l1-passives` of the gf180mcuD migration. Design repository `tatzelbrumm/gf180_cm_ip__single2diff2single`,
branch `claude/l1-passives` (from `migration`); task `docs/launch/L1_primitives_TASK.md`, rules
`docs/launch/COMMON_RULES.md`. Tool outputs cited below are in `tool_logs/` next to this file.

## 2026-12-01

**15:05 UTC, start.** Read the common rules and the task file on `migration` (at `03254e5`), merged `migration` into
`claude/l1-passives` (fast-forward). Messages from the coordinator: slot primitives go under the `papst_text` art
(strip 37.35 um high), Metal1/Metal2 preferred, Metal3 only if unavoidable, never Metal4/Metal5 there.

**15:10, container broken.** No `klayout` binary; `magic` and `netgen` did not start (`libtcl8.6.so` not found).
Cause, from `/foss/setup.log` (`tool_logs/2026-12-01_container_setup.log`): the setup script's apt step got
`503 Service Unavailable` from archive.ubuntu.com and security.ubuntu.com, so tcl/tk, libglu, the KLayout .deb were
not installed, and the source builds of Magic 8.3.706 and netgen 1.5.332 (which need tcl-dev, tk-dev) failed; the old
Magic 8.3.685 was kept, which the PDK's tech file refuses ("Magic version 8.3.693 is required"). A conda-forge route
to KLayout's libraries was refused by the session's permission classifier; dropped. Coordinator told.

**15:22, fixed.** A retry of the setup script's own apt line succeeded at the first try (archive back;
`tool_logs/2026-12-01_apt_retry.log`): KLayout 0.30.12 (from the klayout.org .deb), tcl/tk 8.6, ruby. Then the setup
script's `src_apt` and `src_build` steps, unchanged (`tool_logs/2026-12-01_src_build.sh`): Magic 8.3.706, netgen
1.5.332 built. Coordinator told, with the command.

**15:15-15:45, first primitive: degeneration resistor arrays `deg_r6`, `deg_r4`.**
- IHP source: `unit_r2` in `macros/sg13cmos5l_IOPadDiff2Single/netlist/source/units.spice` (branch
  `claude/c4-replica-bias` of `tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single`): 4 rhigh segments in series between
  the split-tail sources; six units in `s2d_mpdda` (A1 A2 F1 F2 M1 M2), four in the output pad. The replica-bias cells
  `vcm_rb` and `vref_s2d_rb` contain no unit cell and no resistor, so the degeneration array is a pad primitive only.
- GF180: 150 kOhm in 4 stripes of `ppolyf_u_1k_6p0`, W 1.00 um (HRES.2 minimum), L 36.22 um, 37.50 kOhm per stripe by
  the model's formula (`sm141064.ngspice:38844`). Pattern d d | u0..u5 | u5..u0 | d d, pairs of stripes per unit, common
  centroid in x, mirrored current direction.
- Wrote `scripts/primitives/passives/` (layers, geom, rstripes engine with Metal2 channel router, deg_r, checks,
  render, run_all.sh).
- Failures on the way, each fixed:
  - dummies at both ends were one net split in two runs; the router rejected them (fixed: runs handled separately);
  - `gds flatglob *` in the Magic script left an empty top cell ("There is nothing here to extract") and gave a false
    DRC count of 0. The runner now checks that the cell was loaded;
  - Magic DRC 80 x "Unsalicided resistor spacing to poly contact must be 0.22um (PRES/LRES/HRES.7)" with the PDK
    PCell's contact position (0.35-0.57 um from the body): Magic wants 0.32-0.54 (`gf180mcuD-cifout.tech:861-884`).
    Contacts moved; KLayout deck fine with both;
  - M2.2a (0.26 < 0.28 um) between a pin stub and the last track: pin vias moved 0.1 um out;
  - my netgen parser took "Top level cell failed pin matching." for a pass (it looked for the word "match"). Now only
    "Circuits match uniquely." / "Circuits match correctly." pass.
- Final checks (`bash scripts/primitives/passives/run_all.sh`, `tool_logs/deg_r6/`, `tool_logs/deg_r4/`; summary in
  `macros/passives/verification/<cell>/summary.json` on the design branch): Magic DRC 0; netgen "Circuits match
  uniquely."; KLayout DRC deck only DCF.1b, M1.4-M5.4, MT.3 (die coverage); KLayout LVS (`run_lvs.py --variant=D`)
  "Netlists match".
- Negative test on `deg_r4` (`tool_logs/negative_test/`): one Via1 removed -> netgen "Top level cell failed pin
  matching.", KLayout "Netlists don't match"; pin labels a0/a1 swapped -> netgen "Netlists do not match.", KLayout
  "Netlists don't match". (A swap of a0/b0 matched, correctly: a resistor is symmetric.)
- Pushed `5af8991` on `claude/l1-passives`.

**15:41-17:00, stopped** on the account's usage limit (coordinator's message; all sessions).

**17:06, resumed.** Merged `migration` (`160eb85`: shared library `scripts/primitives/gf180prim`, FLOW.md). Added the
shared flow (`gf180prim.checks.run_all`: KLayout DRC without density decks, KLayout LVS `combine=true`, sak-drc,
sak-lvs) to my runner; `deg_r6`, `deg_r4` pass it. Pushed `9bb475d`, coordinator told.

**17:10-17:50, MOS capacitors and resistor pairs.** Device tables read: g2-input-pad v2 (CLP/CLN `cap_nmos_06v0`
15 x 15; RN/RP 1 x 5 um; resistor stripes 1 x 36.3 um), g2-output-pad (CMA/CMB `cap_nmos_06v0_b` 20 x 20 in own
wells; 2 kOhm 2 x 4 um series resistors), g2-slot v1 (bypass `cap_nmos_06v0_b` 36 x 36 and 24 x 24 outside the art,
CB 12 x 12 under it; OA core without resistors; bandgap not designed yet).
- `moscap.py`: first `capl_pair` failed KLayout LVS: the extracted netlist was empty. The PDK's own `cap_nmos` PCell
  extracted (`C$1 g $1 cap_nmos_06v0 A=225P`); the difference was LVPWELL (204/0), which the PCell draws over the
  COMP even outside DNWELL and which the deck uses as the second plate (`moscap_extraction.lvs:59`). Added; passes.
- A shared S/D strip between two gates needs 0.52 um (CO.7 0.15 on both sides), not the PCell's 0.44 end strip;
  fixed before the first run.
- `DCF.1d` (70 % global COMP density) fires on the dense capacitor cells: a whole-die rule, added to the list.
- `rpair.py` for `rser_pair`, `rtie_pair`; `deg_r` regenerated at L 36.3 um (tables).
- All nine cells pass everything; pushed `a54726f`, `fe5bcd3`; coordinator told.

**17:50-18:20, slot primitives.** `pnp8`: the PDK's fixed `pnp_05p00x05p00` cell (8.28 um square), 3 x 3 at 8.68 um,
Q1 centre; 29.84 um square, passes everything at the first run. `bg_res`: interleaved chains of 10 kOhm unit stripes,
provisional October values (R1A 360k, R0 100k, R1B 320k), 119.0 x 16.72 um, passes. Pushed `dd9ae0c`, `420a200`,
`120b643`; coordinator told. SUMMARY.md pushed `1f3d7ed`.

Tool logs of every cell: `tool_logs/<cell>/` (Magic DRC, extraction, netgen, KLayout DRC and LVS logs).

**18:28-19:00, changes after the device tables moved.**
- Bandgap designed (g2-slot DEVICES.md v2, `0c6abd5`): R1A 216, R1B 196, R0 34, RC 75 um of `ppolyf_u_1k_6p0`,
  W 1. Searched unit lengths 6-25 um for the integer stripe counts with the smallest ratio error (script inline in the
  session): best R1A/R1B/R0/RC = 32/29/5/11 stripes of 6.63 um, all within +-0.7 %, R1A/R1B 0.14 %; next best
  (4: 26/23/9 at 8.26 um) has R1A/R1B 2.6 % off. `bg_res.py` reworked for odd chains (single stripe at the centre,
  end pin on the bottom edge; ends chosen so that each net stays on one edge). 117.6 x 17.41 um, passes. `pnp8`
  unchanged (still 1 : 8 `pnp_05p00x05p00`). Pushed `8518768`.
- `capl_pair` to 10 x 10 (g2-input-pad v4): 25.76 x 15.77 um, passes.
- l1-pmos-arrays asked for a variant with a pins on top and b pins at the bottom (channel 45.46 / 31.58 um wide,
  45.3 um high). Four vertical stripes always end on the side they start, so each b end crosses to the bottom on a
  0.28 um Metal2 line in the 0.4 um gap between the unit's last two stripes (no metal over a resistor body). First run
  3 x M1.2a per unit (jog 0.21 um above the neighbouring head pad); crossing row raised 0.05 um; passes. Compact ring
  (0.5 COMP, 0.9 gap, 0.3 margin) pays for the extra row: `deg_r6_ab` 42.20 x 45.29, `deg_r4_ab` 31.00 x 44.09 um.
  Plain `deg_r4` (32.20) would not fit their 31.58 um. Pushed `c80d8d2`; told l1-pmos-arrays with pin positions.
- All 13 cells regenerated with the changed engine: all pass. PRIMITIVES.md (zone fit table), SUMMARY.md updated;
  `migration` `afa32f0` merged, one cell rechecked after the merge. Pushed `433622e`; coordinator told.

**19:00-19:25.**
- l1-pmos-arrays changed to compact stacks with each unit's two sources on one edge: `deg_r3` / `deg_r2` (one-sided
  blocks, 26.60 x 43.49 / 21.00 x 42.89 um), pass. Pushed `a2d5dd9`, told them (with the remark that 3 + 3 blocks
  match across blocks only as two rows 40 um apart do).
- g2-slot DEVICES.md v3: bandgap retuned (R1A 259, R1B 235, R0 24, RC 75 um) and RVCM 216 um (ivcm-vss), same segment.
  Count search over R1A, R1B, R0, RVCM (RC excluded from the fit): 5.86 um unit 0.36 % worst but 134 stripes; chose
  7.90 um: 32 / 29 / 3 / 9 / 27 stripes, 100 in all, worst 0.81 % (RVCM), RC -3.4 %. `bg_res` 112.00 x 18.08 um,
  `rvcm` 47.60 x 14.49 um (outside the box), both pass. Pushed `a242703`, coordinator told.

**2026-12-01, 19:30.** l1-pmos-arrays confirmed that `deg_r6_ab` / `deg_r4_ab` fit the channel of their unit arrays
and `deg_r3` / `deg_r2` go above and below their compact stacks; their cells' origin moved to the lower left
(`macros/l1_pmos_primitives/layout/OUTLINES.md` on their branch). No change on my side.

## 2026-12-04

**16:09 (Berlin), export on the owner's request** (coordinator's message): running log appended, chat log re-exported
through now with `export_chatlog.py`, then post-processed by `tools/redact_chatlog.py`: header names no model ("model
not named"), a line saying what is redacted, versioned model identifiers -> `[model]`, the owner's e-mail address and
every piece of it -> `[address]`. The script recognises the address parts by truncated SHA-256 hashes, so it does not
contain the address. A first draft of that script spelled the address pattern out; it was rewritten before any commit.
**Earlier exports of this chat log on this branch (commits `61004be`, `d984ad4`, 1 December) contain pieces of the
address in the text of my own check commands** (a grep for fragments of it); the history keeps them. No work on the
primitives since 1 December 19:25; design branch unchanged at `a242703`.

**16:14, correction from the owner** (coordinator's message): leave the owner's e-mail address in the chat log, keep
model identifiers redacted. `tools/redact_chatlog.py` got `--keep-address` (model identifiers only, header line
"Redacted: model identifiers."); chat log re-exported with it; README entry says so. The note above about the address
pieces in `61004be` / `d984ad4` is moot under this correction.

## 2026-12-08

**17:00-17:55 UTC, task R step 1** (coordinator's message; brief `docs/launch/L2_REJOIN_STRETTO_TASK.md`, `migration`
`e269f33a`). Report `docs/migration/l1-passives/STEP1_REPORT.md` (design branch `4e570e0f`), no cell changed.
- State: no passive cell changed since 1 Dec; the owner's 3 Dec remark on `capb_cb` (aspect ratio) went to l2-slot.
  Placed cells found in the blocks' build scripts on `migration`: `deg_r4_ab`, `rtie_pair` (input pad part),
  `deg_r2_ab` and `capl_pair` (input slot part; `deg_r2_ab` made by l2-input-pad with my generator), `deg_r4_ab`,
  `d2s_cma/cmb`, `d2s_rsa/rsb` (output pad; the last four made by l2-output-pad with `moscap.py` / `rpair.py`), `pnp8`,
  `bg_res`, `capb_cb`, `capb_vcm`, `capb_vref` (slot; l2-slot uses its own `l2s_rvcm`).
- Prototype in a scratch copy of the generators (diff: `tool_logs/step1_prototype/generators.diff`): bottom tap strip
  instead of the ring (`strip`), one dummy per end, `pnp8 --no-ring` with the label on the collector grid. Every
  prototype cell through all checks: all pass (`tool_logs/step1_prototype/<cell>_summary.json`). Savings 10 to 50 %
  per cell, totals input pad 2604 -> 2182, output pad 2885 -> 2403, slot 5922 -> 5045 um2.
- Waiting for the coordinator's confirmation before changing cells (brief: changes due 9 Dec 20:00 UTC).

**17:20-18:05 UTC, task R step 1 built** (owner's decision 8 Dec 17:20 via the coordinator: P1, P3, P5; not P2, P4;
"make it faster"). Prototype options ported to the generators (`--strip`, `pnp_array --no-ring`; defaults unchanged).
Eight placed cells regenerated with P1 / P3, dummies unchanged. New `negtest.py`: first version deleted the device
marker nearest the centre; for the n-well capacitor Magic still found the varactor without MOS_CAP_MK (netgen
matched), so capacitors now get their gate shortened by 2 um (netgen property error on c_length); for `pnp8` Magic
takes either BJT marker, so both are deleted. All eight: Magic DRC 0, netgen match, KLayout DRC clean, KLayout LVS
match, negative test PASS (`tool_logs/step1_built/<cell>/`). Pushed `1387a28a` (cells), `e7ccfe2d` (pnp8 negative),
docs; outlines sent to the coordinator, l2-input-pad, l2-output-pad, l2-slot.

## 2026-12-09

**16:25-17:00 UTC.** l1-pmos-arrays relayed the owner's word of 9 Dec ("coordinate with the other l1 agents ... a common
set of rules and skills") and the shared skill `.claude/skills/gate-line-mos-primitives/` (SKILL.md R1-R9 on
`claude/l1-nmos-arrays`, `pmos_gf180mcuD.md` R10-R14 on `claude/l1-pmos-arrays`). Wrote the passives companion
`passives_gf180mcuD.md` (P1-P10), pushed `ab852b3c`. Measured my placed cells against R2 / R10: single Via1 in every
connection of the resistor arrays (`deg_r4_ab` 16, `bg_res` 78, `rtie_pair` 4); long Metal2 pin lines in `deg_r4_ab`
(39.8 um) and `pnp8` (22.3 um). `multivia.py` on scratch copies: DRC / LVS clean, grows `bg_res` 12 / 78, `deg_r4_ab`
10 / 16, `rtie_pair` 4 / 4. Proposed a generator fix (two vias along each track) and R10 labels to the coordinator;
no cell changed, waiting for the word.

**~19:00-20:40 UTC, owner review (direct from the owner, 9 Dec).** Requests: `deg_r4_ab` / `deg_r6_ab` without the long
Metal2 lines taking b to the bottom (b at the top like a, l2 routes); one dummy per end on every resistor array; `pnp8`:
share the p+ outer guard rings if legal; more than one via where space allows. Mid-turn question from the owner: "move
the BJTs on top of each other? maybe overlapping guard rings? does this hurt DRC?"
- `pnp8` shared rings (pitch 7.54, 23.76 um square): Magic DRC 0, netgen match, KLayout LVS shorts `ea|e2|vss` with one
  merged DRC_BJT (collector terminal = extents of p+ in DRC_BJT). DRC_BJT per device cut on the shared segment (0.02 um
  gap) with contacts drawn once: KLayout LVS match, but KLayout DRC BJT.2 x9 (DRC_BJT must cover all PCOM in psub it
  touches, `drc_bjt.rb:41`) and DF.3c_LV x28 (0.32 COMP space inside DRC_BJT, broken at the cut). Verdict: not legal
  under the KLayout deck; kept as opt-in `--share`.
- Instead: separate rings 0.34 um apart (DF.3c_LV 0.32; PDK DRC_BJT 0.16 beyond COMP -> markers 0.02 apart, BJT.3 0.18),
  p+ filled across the gaps (PP.2), pitch 8.30 (was 8.68): all checks pass, 26.04 -> 25.28 um square.
- Via pairs in `rstripes`: first version with 0.38 um tall pads gave M2.2a x10 / M1.2a x4 on `deg_r6` (0.26 to the
  next track, 0.21 notch over the heads); pads cut to the 0.30 um track width, clean.
- Eleven cells regenerated (`deg_r6 deg_r4 deg_r6_ab deg_r4_ab deg_r3 deg_r2 rser_pair rtie_pair pnp8 bg_res rvcm`):
  Magic DRC 0, netgen and KLayout LVS match, KLayout DRC clean beyond die rules, shared flow pass, negative tests pass
  (resistors: netgen "match uniquely" + "Property errors were found" = fail, KLayout "Netlists don't match").
  Areas -3 to -13 % (rser_pair / rtie_pair unchanged size, via pairs only). Pushed `3843234e` on `claude/l1-passives`
  (after merging `migration` at `7e6b9e7b`); STEP1_REPORT.md section 6 has sizes and pins.

## 2026-12-11

**Owner: "yes, make the pnp8 ea pin a label on the emitter and then release your primitives for your higher-ups (l2
and coordinator)"; mid-turn: "tell the higher ups that data is available, but they should not act on it until I tell
them to."**
- `pnp_array.py`: no `ea` line to the bottom edge; `ea` is a 2.4 x 2.4 um Metal2 pad (4 x 4 Via1) on the centre
  emitter with its label at (12.64, 12.64); the Metal2 channel x 10.64-11.84 stays free (`ea_channel_x_um` in
  `pnp8.json`). `run_all.sh pnp8`: Magic DRC 0, netgen match, KLayout DRC clean, KLayout LVS match, shared flow pass,
  negative test PASS (netgen "Netlists do not match.", KLayout "Netlists don't match"). Outline unchanged.
- All 16 cells regenerated into scratch from `run_all.sh`'s own lines: KLayout XOR 0 shapes against the committed GDS.
- STEP1_REPORT.md section 7 (release table, on hold), SUMMARY.md and the skill companion (R2, R10 applied) updated.
  Pushed `ecd95c71`. Hold notice with the owner's words sent to the coordinator, l2-input-pad, l2-output-pad, l2-slot.

## 2026-12-12

**Owner: "export the chat log to sudel_buecher".** `export_chatlog.py` on the whole transcript (it follows the chain
across the compaction; 20 turns, 1 to 12 December, the compaction summary not exported), then
`tools/redact_chatlog.py --keep-address` (header names no model, model identifiers -> `[model]`: 4 identifiers and
41 names; no identifier left, only regex patterns of earlier redaction commands). Written over
`sudelbuecher/chatlog/2026-12-01_opus_migration_l1-passives.md`; README entry extended to 12 December.

## 2026-12-13

**Coordinator, for the owner (13 Dec): narrow variant of `deg_r6_ab`** for the input pad's free left column (37.25 um
device keep-out, about 131 um for `pmos_dda_pairs6` + `pmos_dda_tails6` + this cell); new cell, released one unchanged,
width <= 37.0, height <= about 46.
- `deg_r6_ab`'s 38.00 um = 36.00 um of stripes + 1.0 um per side (tie bars 0.5-0.9 um beside the row, boundary 0.1
  beyond them). New `narrow` option in `rstripes.build` / `deg_r.py --narrow`: dummies tied to the tap strip by
  0.6 um Metal1 over themselves, tap strip 0.3 um beyond the poly, sides 0.1 um beyond RESISTOR.
- First run 43.80 high: `--narrow` without `--strip` took the ring's 1.6 um bottom gap; `deg_r.py` now sets strip
  when narrow. Result `deg_r6_slim` 37.00 x 43.65 um: Magic DRC 0, netgen match, KLayout DRC clean, KLayout LVS match,
  shared flow pass, negative test PASS. All 16 released cells regenerated: XOR 0. Pushed `0aefceca`; cell name,
  outline, pins and commit sent to the coordinator.

**Owner: "export the chat log to sudel_buecher, and if narrowing dummies helps to save desperately needed space, do
it."**
- A RES_MK dummy is a device (HRES.2: 1 um). Plain Poly2 dummy (no RES_MK, contacts, Metal1): new `dummy_w` in
  `rstripes`. Prototype 0.4 um poly at 0.4 um: KLayout DRC clean (HRES.5 exempts poly under SAB), LVS match in both
  tools, but Magic DRC 2 x "High value resistor spacing to poly < 0.7um (HRES.6 + HRES.4)" and 4 x "Poly resistor
  spacing to unrelated poly < 0.6um (PRES/LRES.4)" per cell. With 0.7 um: clean. Chosen: 0.2 um (PL.1_MV) at 0.7 um.
- Applied to all 11 resistor arrays (`--dummy-w 0.2`); strip cells lose their tie bars (narrow sides). Widths -1.0 um
  (ring cells) / -2.0 um (strip cells); `deg_r6_slim` 36.00 x 43.65 = `deg_r6_ab`. All 11: Magic DRC 0, netgen and
  KLayout LVS match, KLayout DRC clean, shared flow pass, negative tests PASS (netgen now fails on topology).
- Noted: the binding limit in the input pad column is height, which the dummies do not touch. Matching cost: the
  outer stripes (u0) see poly at 0.7 um instead of 0.4 um.
- Pushed `b8244125`; coordinator, l2-slot (slim changed: 36.00 wide, pins -0.5 um), l2-input-pad, l2-output-pad told
  (released cells still on the owner's hold). Skill companion rule P11.
- Chat log re-exported through now (below).

## 2026-12-14

**Coordinator, for the owner (handover to the harness maintainer; harness frozen at `gf180_cm_slot16` d5da800):** tag
the state of every agent and log and chat-log each agent's activities. My state is frozen by the coordinator as
branch `handover/slot16-d5da800/l1-passives` = `claude/l1-passives` @ `b8244125` (checked with `git ls-remote`;
manifest `sudelbuecher/logs/migration/coordinator/HANDOVER_d5da800_STATE.md`). No design work and no runs after
`b8244125`.

State at the handover (`claude/l1-passives` @ `b8244125`):
- 17 cells in `macros/passives/`: resistor arrays `deg_r6`, `deg_r4`, `deg_r6_ab`, `deg_r4_ab`, `deg_r6_slim`,
  `deg_r3`, `deg_r2`, `bg_res`, `rvcm`, `rser_pair`, `rtie_pair` (one thin poly dummy per end, via pairs, a and b pins
  on the top edge); MOS capacitors `capl_pair`, `capm_pair`, `capb_vref`, `capb_vcm`, `capb_cb`; PNP array `pnp8`
  (rings 0.34 um apart, `ea` a label on the centre emitter). Each passes Magic DRC, netgen, KLayout DRC and LVS and
  the shared flow; negative tests pass where a block places the cell.
- Released to l2 and the coordinator on 11 Dec and on hold by the owner's word ("they should not act on it until I
  tell them to"), except `deg_r6_slim`, which the coordinator requested for the input pad on 13 Dec.
- Open for the schematics (g2 / l2), not done here: dummy devices to be removed from the sheets (`bg_res` DR0..DR3
  and the others); `deg_r2_ab` (generated by l2-input-pad) to drop `--ab` and add `--dummy-w 0.2`.
- Documents: `docs/migration/l1-passives/SUMMARY.md`, `PRIMITIVES.md`, `STEP1_REPORT.md` (sections 5 to 8), skill
  companion `.claude/skills/gate-line-mos-primitives/passives_gf180mcuD.md` (P1-P11).

Chat log re-exported through this entry with `export_chatlog.py`, then `tools/redact_chatlog.py --keep-address`
(model identifiers redacted, the owner's address left in as the owner ruled on 4 Dec); README index left to the
coordinator. No subagent transcripts exist for this session.

Frozen at handover/slot16-d5da800/l1-passives.
