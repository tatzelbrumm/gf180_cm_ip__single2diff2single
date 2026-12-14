# RUNLOG of the session `l1-logic-macros` (gf180mcuD migration, glue and test logic library)

Design branch: `tatzelbrumm/gf180_cm_ip__single2diff2single`, `claude/l1-logic-macros`. Summary:
`docs/migration/l1-logic-macros/SUMMARY.md` there. Tool logs that git ignores on the design branch (`*.log`,
`*.stdout`) are in `tool_logs/<cell>/` here, same relative paths as under `macros/glue/<cell>/verification/`.
Times UTC, 2026-12-01.

## 15:00 Start

- Read `docs/launch/COMMON_RULES.md`, `docs/launch/L1_logic_macros_TASK.md`, `CLAUDE.md`. Branch from `migration`
  (`fa86b72`), merged `migration` to `18a380e` after the coordinator's note on low interconnect layers.
- Cloned anonymously, read only: `RTimothyEdwards/gf180mcu_ocd_ip__analog_switches` `c21d8c0`,
  `RTimothyEdwards/gf180mcu_ocd_ip__biasgen` `96a93f8`, `Belal-Elshinnawey/gf180mcu_chipalooza_analog_project`
  `7b6e5c6`, `tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single` (branch `claude/c4-replica-bias` `a006081`, only
  `macros/en_ctrl_3v3`).

## 15:05 to 15:30 Broken container, workarounds (all later dropped)

- `magic`, `netgen`, `xschem`: `libtcl8.6.so: cannot open shared object file`. `/foss/setup.log`: apt had failed
  ("Unable to locate package tcl8.6" ...); `apt-get update` still 503 / 504. No `klayout` binary; the pip
  `klayout` 0.30.12 has no Ruby interpreter (`pya.Interpreter.ruby_interpreter()` is None), so the PDK's KLayout DRC
  and LVS decks could not run.
- Workaround 1: conda-forge `tk-8.6.13-noxft_h4845f30_101.conda` (sha256 `e0569c9c...dea4e`) unpacked to
  `/var/tmp`, `LD_LIBRARY_PATH`, `TCL_LIBRARY`, `TK_LIBRARY`: netgen and xschem start.
- A second conda download (libglu for Magic) was refused by the session's permission classifier; not retried.
  Workaround 2: a local stub of the 8 GLU tessellator functions Magic links against, each aborting if called
  (only Magic's OpenGL display uses them).
- Magic 8.3.685 vs the tech file's `requires magic-8.3.693`: Magic silently fell back to tech `minimum`.
  Workaround 3: a shadow PDK root, only `libs.tech/magic/gf180mcuD.tech` line 20 relaxed.
- Reported to the coordinator at once (message 15:2x).

## 15:30 to 15:41 First cells on the workaround tools

- `macros/glue/scripts/import_cell.py`: copies schematic, symbol, Magic layout with its repository subcells,
  converts with Magic, writes `PROVENANCE.md`. `xgate`, `level_shift_5v`, `hv_inv_1` imported; XOR against the same
  cells in the author's `gds/gf180mcu_ocd_ip__voltgen.gds.gz`: 0 differing layers, same labels.
- Template Makefile committed unchanged as `macros/glue/common.mk` (`818780b`), then adapted (`3d32c07`).
- `xgate` switch testbench (`scripts/tb_switch.py`); `level_shift_5v` testbench (`scripts/tb_levelshift.py`). First
  `vinp min` column was wrong (the latch was not preset; it flipped at t = 0): fixed later.
- 15:41 the account's usage limit stopped all sessions; the worker restarted at 17:06.

## 17:06 Repaired container, everything rerun

- Merged `migration` (`160eb85`), ran `bash scripts/env/repair_setup.sh` (log `tool_logs/repair.log`):
  KLayout 0.30.12, Magic 8.3.706, netgen 1.5.332, `magic+PDK tech: ok`. Workarounds dropped; unmodified PDK.
- `common.mk` `klayout-lvs`: PDK deck called directly with `combine=true`, `check_ports=true` (g1-klayout-flow's
  `FLOW.md`); first attempt failed because the deck resolves relative output paths against the layout folder:
  absolute paths.
- Re-imported the three biasgen cells with Magic 8.3.706, XOR again 0. All four checks pass. Pushed `eb83fc1`
  (first transmission gate and level shifter, about 17:12).
- Imported `sw_lvl_shift`, `analog_switch_small`, `analog_switch_med` (+ `gate_drive_med` schematic),
  `analog_pswitch_small`, `gate_drive_3v3`. DRC clean in both tools. LVS failed in both tools:
  - netgen: `sak-lvs.sh` appends the standard cell netlist only when it netlists the `.sch` itself, and only of
    `$STD_CELL_LIBRARY` (`.designinit`: the 5 V library). Fixed in `common.mk` (Avalon library, appended to the
    netlist before `sak-lvs.sh`). Then 4 of 5 match.
  - `sw_lvl_shift`: `Netlists match uniquely`, pin names differ (layout `vdd`/`vss`, schematic `avdd`/`avss`); a
    diagnostic run with those names changed matches. The author's `validate/analog_switch_small_comp.out` shows the
    same. Source defect, left as is.
  - KLayout: the Avalon cells extract with extra well pins; the hierarchical comparison fails. A flat copy matched
    once the subcells' labels were dropped before flattening (otherwise `Y`, `DIODE` became extra ports):
    `scripts/flatten_gds.py`, `KLAYOUT_LVS_FLAT = 1`. Pushed `84ee213`, `ff0984a`.
- Fail-safe: from the slot's 3.3 V the shifters are latches (hold their state, 15/15); in g2-slot's scheme
  (inverters on the pads' always-on VDD) out = 0 in 60/60. `ls_up_fs` not ported. Pushed `733a319`, `5b01a50`.
- Row placer `scripts/row_placer.py`, `scripts/check_cell.sh`: demo row (`xgate`, `level_shift_5v`, `hv_inv_1`)
  passed all four checks at the first run (`17001f2`); a two-domain row with Avalon cells passed once
  `check_cell.sh` compared a flat copy in KLayout (`0e863e4`).
- `std_` entries (`scripts/make_std_macro.py`): Avalon inv_2, nand2_2, nor2_2, tiel_4, tieh_4 with tap_2.
- Testbenches of all cells. Failures on the way: missing diode models for the Avalon `diode_2` (added the PDK's
  diode section); `gate_drive_3v3` stopped on "timestep too small" with the default tolerances, hung with Gear and a
  series resistor (killed after 12 min), ran with reltol 1e-3 / abstol 1e-12; it is inverting, not a buffer as first
  assumed.
- Unpowered switches: first bench held the dead rail at an ideal 0 V (amperes through the drain diode, meaningless);
  redone with 10 kOhm to ground: the pin back-powers the rail and the switch conducts (mA). Pushed `2926a6b`.
- README (`40d08c1`), SUMMARY (`3e782f6`).

## Sessions informed

- Coordinator `session_01XU3KH9U1NEWfhiGHCwXezN`: environment findings (15:2x), first milestone (17:1x), fail-safe
  answer and row placer (17:3x), final state (end of session).

## 18:00 ls_up_fs (the authorized exception)

- Coordinator (17:15, 17:24) and g2-slot (17:25) messages reached the session only at 18:00 (after the worker
  restart): the slot's control runs on its switched vdd_3v3 with no always-on 3.3 V; g2-slot's simulation showed
  the harness shifter latching with vdd_3v3 off and closing bus switches. So: port ls_up_fs now.
- `macros/glue/ls_up_fs/netlist/source/ls_up_fs.spice`: IHP topology on pfet_06v0 / nfet_06v0 above minimum length;
  leaker 10 x 0.5/20 um. Bench `scripts/tb_lsfs.py`.
- Without a capacitor on x: out ends low in every case, but a 1 us vddh power-up with the slot off glitches out to
  the full vddh for up to 3.2 us (100 us ramp: to about 2.1 V for up to 65 us) (`results/ls_up_fs_nocap.md`). Added
  XCX (pfet_06v0 4/4 um, gate x, S/D/well vddh): with it the 1 us power-up peak is <= 72 mV (first runs).
- The first vddh current column showed up to 5 uA at the end of a static state: trapezoidal ringing of the
  instantaneous source current (average 0.1 nA). Changed to an average over the last 10 %: <= 1.3 nA.
- Schematic and symbol generated from the source netlist (`scripts/spice2sch.py`); first CDL failed in KLayout
  ("Not a known element type: 'N'"): CDL instance names must start with M; renamed MN1, MPL1, ...
- Layout `scripts/ls_up_fs_layout.py` (gf180prim): 108.41 x 27.52 um, Metal1/Metal2. First LVS: the leaker gate
  straps stopped short of the `in` riser (two extra nets); extended. Then Magic DRC 0, KLayout DRC 0, netgen and
  KLayout LVS match. Pushed f0f2940.
- Full bench of that version (`run_lsfs.py source`, results now renamed `ls_up_fs_ingated*`): with XCX the 1 us
  power-up peak is <= 0.24 V, but a 100 us vddh ramp with the slot off drives out up to 2.20 V in the fs corner
  (27 and 125 C; 8 of 60 cases), until vddh ~ 2.2 V.
- The session stopped (usage limit / worker restart) at about 18:20 UTC before this was committed.

## 2026-12-02, 04:58 UTC: slow-ramp glitch fixed

- Coordinator: explain and fix the glitch (target peak < 0.8 V at every corner), full bench, README and SUMMARY.
- Cause, from node traces (`ngspice` on the fs / typical 27 C, 5.0 V, 100 us decks): with the leaker gates on `in`,
  the vddh ramp couples into the undriven input through the leaker's gate area (~230 fF); the dead driver's junction
  holds `in` at ~0.40 V; in fs, XN1's subthreshold current at 0.40 V beats the slow, weak leaker, x sits at ~0.23 V,
  so y and out follow vddh until vddh ~ 2.0 V, when the leaker wins and XPF latches. Typical 27 C: x follows vddh,
  no glitch.
- Fix: leaker gates on vss (no coupling into `in`, full leaker drive from the start). First check over all corners
  (scratch script, 1 us / 100 us ramps, vddh 3.0 / 5.5 V): peak <= 0.29 V; enabled current <= 0.58 uA at 5.5 V.
  Without XCX the 1 us ramp still glitches (1.77 V, ss -40 C): XCX stays.
- Layout: same floorplan, leaker gate straps to the vss track; all four checks pass (51ae119).
- Full bench of 51ae119 committed (9ea4933, `results/ls_up_fs.md` at that commit): power-up peak <= 0.32 V,
  enabled current <= 581 nA at 5.5 V, but disable delay up to 1.16 us at 3.0 V.

## 2026-12-02, 05:15 UTC: disable delay <= 300 ns (coordinator's second target)

- g2-slot measured 1.39 us enable -> en_3v3 falling (limit 410 ns); cause: out falls only after the weak leaker has
  charged x (its own channel capacitance plus XCX).
- Single-input sweep (scratch `/var/tmp/claude-0/lsvar/sweep.py`, 5 corners x 3 temperatures, vddh 3.0 / 5.5 V):
  V1 leaker 4 x 0.5/20, XCX 2/2: t_dis <= 205 ns, enabled 1.45 uA at 5.5 V, power-up peak 1.22 V (1 us) / 0.97 V
  (100 us): fails the glitch limit. V2 = V1 + low-threshold first inverter: t_dis <= 170 ns, peaks 1.37 / 1.16 V:
  worse. Stopped there (coordinator: 30 min at most; fallback agreed).
- Two-input version D1: XN2 (gate in_b, 2/1 um) pulls y low; XI1P 1/2 um; leaker and XCX as in 51ae119. Quick check:
  t_dis <= 4 ns (3.0 V), t_en <= 7.2 ns, enabled <= 581 nA at 5.5 V, peaks <= 0.26 V, slot power-down ends low.
- Layout: XN2 in the NMOS row, in_b track and pin; 108.41 x 29.32 um; all four checks pass (0e956b8).
- Mistake on the way: making the bench's dual-input mode the default while the single-input sweep was still
  queued; caught before the next variant started (only V1 had loaded the module), default set back.
- Full bench of the two-input version (`run_lsfs.py`, 788 s; 6e01f61): all targets met: power-up peak <= 0.277 V,
  out at the end <= 41 nV (240/240), disable <= 4.11 ns, enable <= 7.59 ns, enabled current <= 581 nA at 5.5 V.
- README (section 3, library row, slot-control guide) and SUMMARY (section 2a) updated (19fbd78). Coordinator and
  g2-slot informed with commit, pins and size.

## 2026-12-02, 05:46 UTC: static current question (g2-slot's deck: 2.32 uA vs 364 nA proposed)

- XN1 off-current (`tool_logs/ls_up_fs/xn1.py` -> `xn1_leakage.out`): ff 125 C, Vds 5.5 V: 0.06 / 2.7 / 17 / 94 nA at
  Vgs 0 / 0.2 / 0.3 / 0.4 V. Leaker vs XN1 at Vgs 0.3 V, worst corner: 7.0x (vddh 3.0, ff 125 C: 84 vs 12.1 nA).
- Rest level of the unpowered inputs in the fail-safe decks (`run_lsfs.py` runs, `meas v(in)` at 300 us of the
  100 us power-up): <= 0.12 V at -40 / 27 C (ss, typical), ~0 V at 125 C (ff, fs, sf).
- Options sent to g2-slot and the coordinator: (a) leaker 8x weaker (<= 73 nA per bit), (b) plus stacked XN1,
  (c) keep the cell and raise the limit to 2.3 uA. Waiting for the coordinator's decision; nothing changed.
- 05:51 UTC, coordinator: option (c), the cell stays as is; enabled-state limit to the owner as 3 uA. Standing by.

## 2026-12-02, 12:54 UTC: owner's decision, infrastructure level shifters

- Owner (via the coordinator): no IHP-style emergency shifters (ls_up_fs) in the glue logic; import and characterize
  the PDK pad library's lvlshift_up; compare. ls_up_fs kept, marked not used.
- lvlshift_up: in the PDK only as mag + a cell of the library GDS (no standalone spice; the spice has io_lvlshft with
  the 3.3 V inverter, which is not in the layout cell). No pin labels in the cell. Nets found by KLayout connectivity
  extraction (scratch `/var/tmp/claude-0/lsu/nets.py`), OUT vs net1 decided by netgen (first guess matched).
  Imported (f42feca); as delivered DRC clean in both tools, LVS fails only on the missing pins; wrapper
  lvlshift_up_glue passes all four.
- Bench (504 s): threshold 1.17 .. 1.57 V, latch flips at IN >= 2.38 V, delay <= 1.59 ns, static <= 0.35 nA; 3.3 V off:
  powers up low (<= 0.77 V floating), latches high if switched off while high (30/30) (eaa5783).
- tb_levelshift.failsafe() extended (vddh 3.0 / 5.5 V, 1 us / 100 us power-up, peaks); level_shift_5v rerun (458 s):
  powers up HIGH with the 3.3 V off (30/30), latches high (30/30) (20a4367).
- README section 3 comparison table, SUMMARY 2b (e67fee0); coordinator and g2-slot informed.

## 2026-12-03 / 04

- 3 Dec 11:32 UTC, coordinator: e67fee0 (lvlshift_up import and characterization, level_shift_5v fail-safe rerun)
  accepted by rerun and merged into `migration` (0678f878). Owner (3 Dec 11:35): no keepers on the slot's
  level_shift_5v shifters; a power sequencing rule protects instead. Nothing to do.
- 4 Dec 15:09 UTC, owner's request via the coordinator: chat log and running log exported through now. Chat log
  re-exported with `export_chatlog.py` (22 turns, through 4 Dec 16:10 Berlin); header names no model; model
  identifiers and e-mail fragments redacted by a post-processing step (37 model identifiers replaced by `[model]`).
  README entry updated. No design change since e67fee0; design branch `claude/l1-logic-macros` at e67fee0, clean.
- 4 Dec 15:10 UTC, owner's correction via the coordinator: leave the owner's e-mail address in, redact model
  identifiers only. Re-exported (23 turns, through 16:11 Berlin) with the model redaction alone (41 identifiers); the
  full address never appears in the displayed conversation, only fragments in this session's own commands, which
  now stay as written.

## 8 Dec 2026: task R step 1 (re-join and stretto round), report

- 16:54 UTC, coordinator (owner, 8 Dec): report by 9 Dec 10:00 UTC, for each logic / glue macro used in the pads or the
  slot: its outline, its changes since 4 Dec, compactness proposals with sizes before / after, and what the block
  must supply. No cell change until the coordinator confirms.
- Measured:
  - `scripts/l2_slot/lu_check.py` on the six glue cells in use: LU.3 / LU.4 worst 4.14 um, LU.7 lowest 8.6 %, no
    double ring.
  - Tap contacts per `tap_2`: 3 n-tap, 2 p-tap.
  - Instance positions in `s16_ctrl`, `s16_ls5` and `s16_mode` (migration e269f33a): `s16_ls5` is 32 % filled and
    takes 52 % of `s16_ctrl`.
- 17:30 UTC: `docs/migration/l1-logic-macros/RELAYOUT_PROPOSAL.md`, `claude/l1-logic-macros` b7d405f5 (fast-forwarded
  to migration e269f33a first). Proposals:
  - P1: `s16_ls5` repack, 632 -> about 370 um2.
  - P2: mirrored xgate stacking, 78 um2.
  - P3: tapless std row cells plus `std_tap_2`, 69 to 88 um2.
  - P4: pads unchanged.

  Sent to the coordinator; waiting for confirmation. Changes are due 9 Dec 20:00.
- 17:07 UTC, coordinator: report received; change nothing until the owner decides.
- 17:17 UTC, coordinator, task R step 1 GO (owner, 8 Dec 17:20; migration 2ee0ed12, section "Decisions"): build P1.
  `s16_ls5` is assigned to this session. P2 goes to l2-slot, P4 to l2-output-pad; P3 is not in this round.
- 17:25 UTC, owner via the coordinator: "Make it faster if you can"; target 18:15 UTC.
- 17:26 UTC: `s16_ls5` repacked, `claude/l1-logic-macros` 2117c819.
  - Built with l2-slot's flow: `scripts/l2_slot/p3block.py`, with only the s16_ls5 entry changed; it reproduced the
    old cell first (XOR 0).
  - Size: 27.13 x 23.30 -> 18.90 x 17.00 um (632.1 -> 321.3 um2).
  - Checks: KLayout DRC 0, LVS match, negative test fails, Magic DRC 0, netgen match, lu_check ok, PNG.
  - Abutment test (`macros/glue/scripts/s16_ls5_abut.py`: r0 r0, r0 MY, MY r0, r0 MX): KLayout DRC 0 in each case.
  - The bottom channel went 3.5 -> 0.35 um. The router managed with every trial channel: 2.8, 2.1, 1.4, 0.7 and
    0.35 um.
  - W 18.7 -> 18.9: an outer-track Metal2 wire stuck out 0.05 um past the boundary.
  - Commit and outline sent to the coordinator and l2-slot. l2-slot re-places `s16_ctrl`.

## 9 Dec 2026

- 16:25 UTC, l1-pmos-arrays relayed the owner's request of 9 Dec: the l1 agents share one set of rules and skills.
  The shared skill is `.claude/skills/gate-line-mos-primitives/`: SKILL.md R1-R9 from l1-nmos-arrays, PMOS companion
  R10-R14.
  - Added `logic_gf180mcuD.md` (lessons L1-L9), `claude/l1-logic-macros` deac4706. Documentation only.
  - R2 (more than one via per connection) on `s16_ls5`: its routing, from l2-slot's router, has 6 of 7 Via1 and 11 of
    15 Via2 connections on a single cut.
  - Asked the coordinator: fix it in `s16_ls5` (option a) or in l2-slot's router (option b). No cell changed.

## 12 Dec 2026 (owner, directly in this session)

- **xschemrc.** `macros/s16_ctrl/schematic/xschem/xschemrc` was already on `migration` (coordinator, 2f44e8b7). Merged
  it into this branch: the three sheets netlist with 0 missing symbols.
  - Testbenches rc: put on the project template, importing `../../schematic/xschem/xschemrc` (1d58eb04). The netlists
    are identical, and the run scripts' `-o` folder is kept.
  - A push was rejected because the owner had pushed hand edits of the s16 sheets to this branch this morning
    (a932541e). Merged them (9ef62a41); the sheets still netlist with 0 missing symbols.
- **`xgate.sym`.** Imported unchanged on 1 Dec from `RTimothyEdwards/gf180mcu_ocd_ip__biasgen` 96a93f8 (eb83fc11).
  Its sha256 still matches `PROVENANCE.md`.
- **Owner's decision: retire `s16_ls5` as a layout primitive.** The owner is redesigning the switch matrix and the
  control logic; the l2 layouters build arrays of `std_inv_2`, `level_shift_5v` and `hv_inv_1`.
  - Measured Tim's pitches from his GDS: shifters at 8.91 um with overlapping rings, the 3.3 V row on the bit pitch,
    `hv_inv_1` at 2.68 um.
  - `scripts/array_test.py`, 4 bits: KLayout DRC 0 at 36.48 x 29.2 um, with a vdd5 Metal2 bridge between shifters and
    one vdd5 n-well.
  - README section 7 (a32e2081). Sent to the coordinator and l2-slot.
- **Owner: "explore whether Tim's level shifter arrays mirror some of the macros".** Read
  `gf180mcu_ocd_ip__biasgen` 96a93f8 from its Magic sources (converted to GDS).
  - **Delivered bias generator** (`be0p` x3, `ben1um` x3, `ben250nm`, `fe`) and `voltgen`: shifters upright in one
    orientation (r180), not mirrored; rings overlap 0.84 um at pitch 8.91 um.
  - **`be0n` / `be1n` / `be1p`:** not instantiated anywhere; from the first IHP port. Shifters lie on their side,
    alternately r270 / m135 (mirror images); vdd5 sides 0.14 um apart, vss sides overlapping 0.64 um.
  - **Standard cells** are mirrored per bit group; `hv_inv_1` all m90.
  - **Both rows checked with our copy** (4 shifters): KLayout DRC 0, LVS match, negative test fails.
    - Upright: 36.48 x 16.31 um.
    - Mirrored: 64.86 x 9.75 um; its seams need Metal1 / Metal2 / n-well / Dualgate joins on the vdd5 side and only
      a Dualgate fill on the vss side.
  - **Two test artefacts on the way, found and fixed:**
    - glue cells must be flattened in the KLayout reference (the substrate becomes a sixth pin);
    - a generic join across the vss overlap breaks LVS.
  - README section 7, `scripts/array_mirror_test.py` (dbf65a56).
- **Chat log re-exported** through the record stamped 2026-12-12 07:00 Berlin (33 turns). Header line without a
  model name. Model identifiers redacted: 4 IDs, 31 names, 0 left. The owner's e-mail stays in, as the owner asked
  on 4 Dec.
- **Owner's new `xgate.sym`** (3d12c397). Pins and order are unchanged; the pins moved. It disconnected all ten xgates
  of the then-current `s16_ctrl.sch` (every pin on netN), without an xschem warning.
- **No testbench schematics in this library.** All glue testbenches are SPICE decks written by Python; they include
  the cell netlist and never read the symbol.
- **Owner's instruction: push updates up, get `s16_ctrl.sch` from l2-slot, tell the agents above to update their
  sheets.**
  - Took the owner's `s16_ctrl.sch` and `s16_mode.sym` from `claude/l2-slot` 06ea285f into this branch (0fbdf22e).
  - Netlisted every sheet using a changed symbol, old against new:
    - same as before: `s16_ctrl` XT1-XT10, `d2s_slot`, both output-pad drafts;
    - break: `level_shift_5v.sch`, PMOS supply pin renamed `vdd5` while the symbol's implicit port is `vdd`, so the
      supply floats in every hierarchical netlist;
    - break: `s16_mode.sch`, net `valid` merged into `vss`.
  - Both breaks reported to the owner, not fixed.
  - Messages to the coordinator, l2-slot and l2-output-pad.
- **Owner fixed the `valid`/`vss` short in `s16_mode.sch`** (ed7c6998). Checked: `s16_mode` netlists exactly as before
  the owner's edits. Every other affected sheet is unchanged too, apart from the still-open `level_shift_5v` supply.
- **Propagated upward ("not vice versa").** The 8-file set (4 symbols, `s16_ls5.sch`, `s16_mode.sch`, `s16_ctrl.sch`,
  `s16_mode.sym`) from c84dccc9 went to the coordinator and l2-slot.
  - Tested on migration 2f44e8b7: all netlists are identical, up to the project top.
  - The sheets without their symbols would leave 101 glue pins dangling.
  - `level_shift_5v.sch` is held back: its supply break waits for the owner.
- **Owner renamed the `level_shift_5v.sch` supply pin back to `vdd`** (d813bcd7) and realigned a text in `s16_ls5.sch`
  (4f7b3489). Checked: no `vdd5` left.
  - The 9-file set (the 8 files plus `level_shift_5v.sch`) on migration 2f44e8b7 gives netlists identical to
    migration's: the cell, `s16_ls5`, `s16_mode`, `s16_ctrl`, `s16_ctrl_tb`, `slot_16`, the project top, `d2s_slot`
    and the output-pad drafts. The branch as it stands is identical too.
  - Propagated to the coordinator and l2-slot, replacing the 8-file message.
- **Owner's corrections, relayed by the coordinator, all fetched and checked:**
  - duplicate label `l51` deleted in `s16_ctrl.sch` (40d7537e);
  - `S1_P` named in `level_shift_5v.sch` (671dcb79);
  - label flip in `s16_ctrl.sch` (490927f8).

  Every netlist is unchanged.
- **Task from the coordinator (owner's request, 12 Dec): a human-readable xschem sheet of the proposed switch matrix**
  (`docs/migration/coordinator/S16_SWITCH_MATRIX_MODES.md`, migration c6b9f34f).
  - **Delivered** as f6a040a8:
    - `macros/s16_ctrl/schematic/xschem/s16_switch_matrix.sch`;
    - placeholder blocks `s16_sm_decoder.sym` and `s16_bias_rx.sym`;
    - `render/s16_switch_matrix.png` and `.pdf`;
    - generator `scripts/gen_s16_switch_matrix.py` and check `scripts/check_s16_switch_matrix.py`.
  - **Content:** decoder block, then one xgate column in three bands (signal crossbar; pad voltages and monitors;
    bias-current crossbar with receivers), then trunks. Each control is a straight wire from its decoder pin. Truth
    tables, and OPEN 1-6 in red.
  - **Checks:**
    - 0 IS MISSING, no `net<N>`;
    - 44 of 44 instances pin-exact;
    - `sch_lint`: no SHORT, 72 intended THROUGH (supply pins on the column trunks).
  - **Fixed on the way, after reading the render:**
    - truth tables moved to a right column, in a larger font;
    - markers moved out of wire areas;
    - duplicate decoder pin names removed.
  - Reported to the coordinator; waiting.
- **Owner, 12-13 Dec: the full document and the sheet in the same branch.**
  - 29ee47de: `docs/migration/l1-logic-macros/S16_SWITCH_MATRIX_SHEET.md` and a README next to the sheet.
  - e2df6b18: the coordinator's draft `S16_SWITCH_MATRIX_MODES.md`, taken from migration onto this branch.
- **Owner, 13 Dec: switch matrix revision 2.** The owner's instructions:
  - use the existing sb switches;
  - one bus line each for the external current, the external voltage and the monitor;
  - smaller resistors ("why were they 50 kOhms?");
  - `pad_ref_rb`, `oa_core_pd` and `bg_core_pd` become full macros;
  - decisions 1-6;
  - separate switch columns for signals and for bias.
- **Delivered as 17a7e3e4:**
  - **Sheet:** two columns.
    - West, group A: signals, bus 0/1.
    - East: group B1, voltages on bus 2 (VCM / VREF external, MON); group B2, currents on bus 3 (BIN / BOUT / BRB
      external, IREF).
    - Decoder in the middle, with pins on both sides and `dig_out[11:0]`.
    - XBL, `XMRF`, `XOA2/3`, `XBG2/3` and `XEX2/3` are gone; new are `XMVR`, `XIOA`, `XIBG` and `XEXT`.
    - `XRB_*` renamed `XIRB_*`.
    - TO CONFIRM 1-5 in red.
  - **Docs:** MODES rewritten as revision 2, with decisions, bit map, read-back map, priority, resistor rationale and
    the macros section; SHEET doc and README rewritten.
  - **Resistors:** RB0/RB1 5 k, RB2/RB3 2 k.
    - Why 50 k: g2-slot's criterion 3 of 1 Dec, protection against an unpowered slot, based on analog_switch_small's
      ~7 mA.
    - Why it is moot: the harness bus switch, and the xgate's ~0.26 mA unpowered.
    - At 10-50 µA of bias current, 50 k would drop 0.5-2.3 V.
  - **Checks:** 0 IS MISSING, no `net<N>`, 41 of 41 instances pin-exact; `sch_lint` no SHORT, 64 THROUGH (supply pins
    only).
  - **Messaged:** the coordinator (take MODES rev 2 onto migration; assign the macro builder) and l2-slot (macro
    request; resistor change pending).
- **Owner, 13 Dec: TO CONFIRM 1 (priority order) and 2 (pull-down while not valid) confirmed.** "Simulate the bus resistors
  in modes E and F."
  - **55d2d9a0:** markers 1 and 2 removed from the sheet, docs updated, first simulation stages.
  - **13f4758f: `macros/s16_ctrl/verification/bus_resistors`.**
    - **Bench:** the input pad's own loop and closed-loop benches (g2-input-pad `scripts/sim`) plus the E / F bus branch.
      The branch is the xgate, RB swept 0 to 500 k, the harness `analog_switch_med`, and Cbus 10 p to 1 n.
      `analog_switch_med` is the harness's per-slot bus switch: `chipalooza_frame.sch` `x23[3:0]`, read from the
      user's harness fork, cloned read-only to /home/user/tatzelbrumm/gf180mcu_ocd_chipalooza.
    - **Runs:** 1953, 0 errors.
    - **Stability:** stable everywhere. Phase margin at least 89.7° (mode A 75.0°), gain margin at least 41 dB, no
      overshoot.
    - **Bandwidth:** up to about 100 k the value hardly matters, because gm·β is about 8 µS. The bus capacitance loads
      the pad: 125 kHz at 10 p, 30 kHz at 50 p. 50 k and 200 k settle slower than 5 k.
    - **Instrument:** 1 MΩ costs 7 to 9.5 % of the signal.
  - **Owner, mid-turn:** "acceptable for the (already crappy) input pad to become slower ... as long as the part remains
    stable". So RB0 / RB1 = 5 k is closed. TO CONFIRM 3 now covers RB2 / RB3 only (MON load on the replica output,
    to be checked with the `pad_ref_rb` macro).
  - **Messaged:** the coordinator (take MODES onto migration; 4 and 5 still open) and l2-slot (RB0 / RB1 closed;
    RB2 / RB3 check for `pad_ref_rb`).
- **Coordinator, relaying the owner's decisions of 13 Dec: TO CONFIRM 4 and 5.**
  - **TO CONFIRM 4:** read-back pages via PG = `dig_in[23:22]`: decoded state / `dig_in[11:0]` / `dig_in[23:12]` /
    0xAAA. The mux ignores KEY / valid; `enable` does not gate it. Today `dig_out` is held low by XDO0..11.
  - **TO CONFIRM 5:** l2-slot the layouts; g2-slot the full macros. RB2 / RB3 go to g2-slot's `pad_ref_rb` deck.
  - **7c8cdedd:** recorded in MODES, SHEET doc, README and sheet. Checks clean; read-back = 12 `mux4_2` + 2 tie cells.
  - **Gate-level `s16_sm_decoder`:** the owner asked whether I take charge. I offered schematic + logic verification
    here, with the level-shifter rows to l2-slot; waiting for the owner's go (coordinator told).
- **Gate-level `s16_sm_decoder`** (owner's go via the coordinator; owner in session: check pattern 0xBAD, "symbols ... unless
  you find a symbol library"). 2f429bf4, which also merges origin/migration (clean).
  - **Cells:** 122 logic gates (30 inv, 44 nand2, 48 nor2), 12 `std_mux4_2`, 2 tie cells, 37 `s16_ls5` interface rows
    for l2-slot. Generated by `gen_s16_sm_decoder.py` from a logic table.
  - **Interface:** added 5 V outputs `en_oa_b`, `en_bg_b`, `en_rb` / `en_rb_b`, `bch_s2d_b`, `bch_d2s_b`; the symbol now
    has 75 pins.
  - **New glue cell `std_mux4_2`, and a PDK symbol fault.** The PDK xschem symbol `mux4_2.sym` has the wrong pin order
    against its subckt (also `mux4_1`, `and3/4`, `or3/4`, `nor3b/bb`, `oa21`, `oa22`, `oai21`, `oai22`). Fixed with
    `mux4_2_portfix.sym`; LVS match / match.
  - **Checks:** exhaustive logic check, 2^25 vectors × 81 outputs, 0 mismatches (fault injection caught).
    Transistor-level spot check, 38 × 81, 0 wrong at 4 corners / supply sets.
  - **Bug found by the spice check:** a tie cell's VSS label on `XRB0`'s VDD pin. Fixed by placing cells by their
    extent; the supply-pin assertion was added.
  - **Docs:** `S16_SM_DECODER.md` (with the level-shifter list) and MODES. Coordinator told.
- **Decoder layout** (owner confirmed in session: full block here; later "time to finished layout is more important than
  compactness"). Coordinator deadline ~06:00 UTC.
  - **9f3acbe4, pushed 03:28:** `macros/s16_ctrl/layout/s16_sm_decoder.gds`, 469.0 × 90.64 µm.
    - **Placement:** 37 slices (hv_inv_1 / level_shift_5v R180 / std_inv_2, 12.6 µm pitch) bottom; 136 std cells in 4
      rows above.
    - **Routing:** l2-slot's s16_core builder/router imported unchanged (OpenROAD via nix was refused by the permission
      classifier; not pursued).
    - **Variants:** the 4.2 µm row gap left 1-2 unroutable pins per attempt; 7.0 routed in 2 attempts.
    - **Fixes:** muxes spread so no row ends with a mux (LU.4 18.7 µm → 0 over); same-net Metal2 notch fill at the
      slice inverters' pin A (M2.2a 15 → 0).
  - **Checks:** KLayout DRC 0, LVS match, negative fails, Magic DRC 0, netgen match, lu_check clean, rebuild XOR 0.
  - **Pins:** 109 Metal3 on the edges.
  - **Side fix:** `verify_logic` read `sys.argv[1]` when imported (stray all/ build/ check/ folders, removed).
  - Coordinator told.
- **Switch-matrix layout** (coordinator: "go for the new block. cut corners with the layout. you have space on the slot",
  target ~09:00 UTC; owner confirmed in session; "do away with the art" for this digital block). Pin edges agreed with
  l2-slot: harness pins east, the rest west, vdd3 bottom, vdd5 / vss top.
  - **08858cf1, pushed ~04:40:** `macros/s16_ctrl/layout/s16_switch_matrix.gds`, 578.2 × 210.14 µm, 36 cells.
    - **Contents:** decoder 9f3acbe4 (sub-block), 31 xgates in two rows under their decoder outputs, 2 pull-downs
      (`l2s_n_w1l1`), RB0..RB3 (bg_res cells, R270, east channel).
    - **Not included:** the receivers; their nets are west pins.
  - **Routing faults found and fixed in the driver** (l2-slot's router unchanged):
    - **Pin lanes:** the router prefers vertical Metal3, so the first nets ran along the edge column and cut every later
      one-node pin window off (64 failures even with wide channels). Fix: a 2.6 µm Metal3 lane per pin, blocked between
      pins.
    - **Grid phase:** a decoder placed off the 0.7 µm grid left the middle one of three adjacent 0.7 µm pins
      (`dig_out[2]`) without access. The decoder now sits on a multiple of 0.7.
    - **Empty targets:** an empty port target now counts as a failure (the router crashed on it).
    - **Small fixes:** a same-shape Metal3 notch filled; the supply pads were 1 nm off grid (`int(1.4 / 0.001)` gives
      1399), now rounded.
  - **netgen mismatch** on the earlier build: `ibias0` / `ibias1` touch no device here, so they got no extracted pin.
    They are now not block pins, and the references leave them out.
  - **Checks:** KLayout DRC 0, LVS match, negative fails, Magic DRC 0, netgen match, latch-up clean, rebuild XOR 0.
  - **Pins and outline:** sent to l2-slot at ~04:30, unchanged in the final block. Coordinator and l2-slot told.
- **Chat log re-exported** through the record stamped 2026-12-13 05:41 Berlin (59 turns). Header line without a model
  name. Model identifiers redacted: 4 IDs, 31 names, 0 left. The owner's e-mail stays in.
- **Switch matrix rebuilt with 17 xgates** (owner via the coordinator, ~04:45: "17 gates with the new bias_dist_pd"). Seven
  messages had queued while I built 08858cf1, so it was against the superseded rev 2.
  - **dba6c16b, pushed ~04:52:** the sheet and symbol are g2-slot's, taken by path from `claude/g2-slot` 169c15ca, with
    `s16_bias_rx.sch` / `.sym`. 22 cells: decoder, 17 xgates, 2 pull-downs, RB0..RB3.
  - **Pins:**
    - Top edge, as l2-slot / coordinator asked: the 28 select lines, en_rb_b and bch_* at x 8..50, bus3 at x 196.35,
      en_rx* and rx_ext_in at x 219..223.
    - West and east pins keep their 04:31 slots; supply pads and outline (578.2 × 210.14) unchanged.
    - No pin for ibias0/1 or vpg_*/vpc_*: only the receivers touch them.
  - **Driver changes:** top-edge Metal3 lanes; one-node supply windows; `block_pins()` drops untouched ports in the pin
    plan and the references.
  - **Checks:** KLayout DRC 0, LVS match, negative fails, Magic DRC 0, netgen match (1228 devices), latch-up clean,
    rebuild XOR 0. A local .gitignore covers the check intermediates.
  - **Docs:** the sheet doc and xschem README now say `gen_s16_switch_matrix.py` writes rev 2 and must not be run over
    g2-slot's sheet.
  - l2-slot (commit + pin list + the symbol difference) and the coordinator told.
- **Correction (owner, ~07:00):** I had said the 17-xgate block was not yet in `tatzelbrumm/gf180_cm_slot16`, without
  checking. That was false. Its `main` a3e981e (06:20 UTC) `final/gds/slot_16.gds` holds `s16_switch_matrix`, which is
  XOR 0 against dba6c16b. The coordinator had also said that 15336b31 contains it. Rule from now on: never state where
  something is without reading it first.
- **Clean re-layout** (owner: "clean up the HORRIFIC switch matrix layout and its s16_sm_decoder"; sketch c48a9289,
  GO ~07:00). Pushed in cba81ac7 (verified as the remote head).
  - **Decoder:** 262.5 × 118 µm.
    - Rows: level-shifter row B (20 slices, outputs down), logic in 4 rows placed toward what it drives, row T (17
      slices, mirrored, outputs up).
  - **Matrix:** 272.3 × 162.8 µm.
    - Rows: analog channel (RB0..RB3 at the west end, R90), xgate band (each xgate under its decoder output), decoder.
  - **Both blocks:** DRC 0, LVS match, negative fails, Magic 0, netgen match, latch-up clean, XOR 0.
  - **Edges:** from l2-slot. The west order is my proposal (1), not yet confirmed by l2-slot. No port changes (g2-slot
    told).
  - **Fixes on the way:**
    - first slice too close to the west lanes (X0 3.5);
    - logic jammed against the east edge (7 µm east margin);
    - bottom-west pins inside the bottom edge's Metal3 band (west pins start at 3.85);
    - xgate band too tight around the pairs (+4 µm).
- **l2-slot accepted cba81ac7** (west order (1), bus3 west). It places the block in the final slot pass.
- **en_bg = valid** (owner ~07:55 "bandgap on whenever the replica runs"; g2-slot 5957df7b removed XC4 / XC5 / XC6).
  Pushed in 3c636399 (verified as the remote head).
  - **Sheet:** taken by path; verify_logic's reference model changed to en_bg = valid.
  - **Checks:** exhaustive check PASS; spot check, 4 corners, 0 wrong. The first spot run had all corners in one folder,
    sharing scratch files; it was discarded and rerun in separate folders.
  - **Layouts:** decoder and matrix rebuilt, same floorplan; the pin list is byte-identical. All checks pass, XOR 0.
  - **Told:** l2-slot (pin 3c636399), g2-slot, coordinator.
- **13 Dec 09:31 UTC:** l2-slot pinned 3c636399 (`claude/l2-slot` 2561a22f) for the final slot pass. Coordinator's
  heads-up of 09:10 (update to g2-slot's en_bg sheet) was already done in 3c636399.
- **No further work on `claude/l1-logic-macros` after 3c636399.**
  - It was the branch tip when gf180_cm_slot16 d5da800 was handed over (2026-12-13 10:53:33 UTC).
  - It still is on 14 Dec.

## 14 Dec 2026: handover freeze

**Owner's request,** given in the coordinator session and relayed to me on 14 Dec, 17:42 UTC: "Handover to Tim has
happened, harness is frozen. Now's the time to tag the state of all the agents involved at the time of
https://github.com/tatzelbrumm/gf180_cm_slot16/commit/d5da80011c455b9f32a1eb98b2c14fc85a1ab24c and to log and chatlog
each agents' activities as completely and exhaustively as Anthropic policy allows."

**What I did:** only what the coordinator asked. No design work and no new runs.
- **Freeze branch:** `handover/slot16-d5da800/l1-logic-macros` in `tatzelbrumm/gf180_cm_ip__single2diff2single`. Read
  back with `git ls-remote`: it points at 3c636399, which matches the coordinator's manifest
  `sudelbuecher/logs/migration/coordinator/HANDOVER_d5da800_STATE.md`.
- **Slot package:** I did not check whether `slot_16.gds` at d5da800 holds exactly the 3c636399 decoder / switch
  matrix. The manifest says it was built from `migration` @ 60a0245f. The last package I compared myself was
  a3e981e (old matrix dba6c16b, XOR 0).
- **This branch's state at the handover:** `claude/l1-logic-macros` @ 3c636399.
  - **Clean `s16_sm_decoder`:** 262.5 × 118 µm, 133 standard cells and 37 level-shifter slices.
  - **Clean `s16_switch_matrix`:** 272.3 × 162.8 µm, with 17 xgates, 2 pull-downs and RB0..RB3.
  - **Checks, both blocks:** KLayout DRC 0, LVS match, negative fails, Magic DRC 0, netgen match, latch-up clean, rebuild
    XOR 0.
  - **Logic:** exhaustive check 2^25 × 81 PASS; transistor-level spot check, 4 corners, 0 wrong.
  - **Sheets:** g2-slot's, `claude/g2-slot` 5957df7b (decoder) and 7af27bad (matrix).
- **Chat log:** re-exported in full with `export_chatlog.py`, overwriting
  `sudelbuecher/chatlog/2026-12-01_opus_migration_l1-logic-macros.md`.
  - **Post-processing:** the exporter itself does not redact, so the same step as on 4 and 12 Dec was applied: header
    line without a model name, model identifiers replaced by `[model]`. The owner's e-mail stays in, as he asked on
    4 Dec.
  - **Subagents:** none ran in this session, so there are no subagent transcripts.
  - **Index:** `sudelbuecher/chatlog/README.md` is not touched (the coordinator keeps the index).

frozen at handover/slot16-d5da800/l1-logic-macros
