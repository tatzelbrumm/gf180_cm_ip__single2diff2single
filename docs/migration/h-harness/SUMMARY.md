# SUMMARY h-harness: harness views, slot layout, test build, hand-off package

Repository `tatzelbrumm/gf180_cm_ip__single2diff2single`, branch `claude/h-harness` (from `migration` @ `afa32f0`).
Task `docs/launch/H_harness_TASK.md` on `migration`. Run log and the tool outputs cited here:
`sudelbuecher/logs/migration/h-harness/` on branch `sudel_buecher` (`RUNLOG.md`, `outputs/`). Marks: [V] verified by the
named output, [I] inferred, [U] unverified. State: 2026-12-02 23:10 UTC (run 8, next section); 14:35 UTC (run 7 aborted); 2026-12-01 23:00 UTC (wide pads); sections below the next one are the 18:15 state with the 75 um pads.

## 2026-12-02 23:10 UTC: run 8 on Tim's 1 Dec harness: slot 16 not connected to its pads

Fork `absorb-fill10-example` `cd187f2` (Tim's `main` `fd1c3ba` + `parse_config.py` absorb), real pads (absorb=4,4) and
`slot_16` of migration `457c21d` (package `9a3581e`), fetched by the harness's own `setup_custom.sh` from a local
`gf180_cm_slot16`; up to `gds-final` (`RUN8_RESULTS.md` on `sudel_buecher`, `outputs/`). [V]:
- **Tim's `gen_padframe.tcl` does not wire a custom pad's core pins** (only `label_pad`, Metal5 + label `s16_an[k]`): the
  slot 16 wrapper has 52 labels instead of 63, and all 13 pad core pins are open in the final GDS (run 7: all connected).
- `setup_custom.sh`: the LEF annotation sets FIXED_BBOX to (0,0,SIZE), dropping `ORIGIN 40 0`: pads 40 um off (pass 1).
  Without the pad LEF (pass 2) the pads sit at run 7's positions; slot and pads XOR 0 against the package.
- `make setup` fails: `scripts/setup.sh` is missing in `fd1c3ba`.
Bundles (no tag): `run8_bundles/` on `sudel_buecher`.

## 2026-12-02 14:31 UTC: run 7 ABORTED, wide-pad flow abandoned

The owner stopped the wide-pad flow (coordinator, 2 Dec): no more changes to the harness, the slot 16 pads go back
to the standard 75 um geometry. Run 7 (fork `wide-custom-pads-cm` `ba94c12`, both real pads absorb=4,4, real
`slot_16` = l2-slot `f9fb151`) is archived as it was; `drc-final` was killed after 2 h 19 min without a report.
Results up to then [V] (`RUN7_RESULTS.md`): all steps as expected; `slot_16` and both pads XOR 0 against the package
in the pre-fill and final chip GDS; both pads match at cell level in the pad-frame and chip LVS; chip LVS top level
508 = 508 devices, 1730 vs 1829 nets (as run 6, not slot 16). Harness fixes found by this run, for the maintainer:
Magic `locking disable` for `extract-top` (fork branch `magic-extract-locking`), `gzip -f` in the final-GDS script
(`gds-final-gzip-force`). Bundles (no tag): `run7_bundles/stage1-gds-lvs/`, `run7_bundles/stage2-aborted/` on
`sudel_buecher`. The package `handoff/gf180_cm_slot16/` (155 um pads, absorb 4) and its bundle
`gf180_cm_slot16_bundle/` belong to the abandoned flow; the 75 um variant `handoff/variants/fallback_75um/` is the
earlier state, not rebuilt for the current pads.

## 2026-12-02 04:30 UTC: harness views of the real input pad (coordinator's request of 04:06)

Pad `gf180mcu_IOPadSingle2Diff` (`macros/gf180mcu_IOPadSingle2Diff/layout/klayout/gf180mcu_IOPadSingle2Diff.gds.gz`
on `migration`, 155 x 350 um, absorb 4,4). Outputs: `outputs/real_input_pad/` on `sudel_buecher`.

- **Views:** `macros/gf180mcu_IOPadSingle2Diff/harness/gf180_cm_io/` (gds, mag, lef, spice, verilog), made by
  `python3 -I scripts/harness/make_pad_views.py <pad gds> gf180mcu_IOPadSingle2Diff <netlist/lvs/..._lvs.spice> <out> <rt>
  gf180_cm_io__asig_in=gf180_cm_io__asig_in_wr4_4`. For the fork: copy gds/mag/lef/verilog into
  `custom_pads/gf180_cm_io/`, and **append** the spice to `custom_pads/gf180_cm_io/spice/gf180_cm_io.spice` (the harness
  LVS reads that one file). The inner subcircuit is renamed to its layout cell's name `gf180_cm_io__asig_in_wr4_4`
  because the dummy's `gf180_cm_io__asig_in` (other ports) is in the same file. Shared cells
  `gf180_cm_io__asig_in_base`, `gf180_cm_io__fill10_rails`: XOR identical to the dummies' [V].
- **Checks [V]:** Magic round trip XOR identical; Magic/netgen LVS of the view GDS against the view spice: "Circuits
  match uniquely" (`lvs_s2d_view.log`).
- **Harness, fork `slot16-wide-gutted-pads` @ `7019c7a` (harness code of `c063b87`), real pad at `s16_an[0]` absorb=4,4,
  output pad the dummy `_w4_4`:** config, padframe, wrappers, gds-slots rc 0; abutment check `WIDE ... absorbs 4 + 4
  fill10`, `CUSTOM_OK`; pad-frame extraction (791 s) and LVS: **`gf180mcu_IOPadSingle2Diff` matches at cell level**
  ("match with 7 symmetries", no property errors; inner `gf180_cm_io__asig_in_wr4_4` matches too); its extracted cell
  has DVDD, DVSS, VDD, VSS once each (one net per bus); top level as runs 5 and 6 (189 = 189 devices, 264 vs 265 nets,
  `vdd3v3` / `vss3v3`). The 39 "Moving label" lines of padframe come from the harness's generated rails-only fill10
  (also in run 6), not from the pad.
- **Slot pins move:** the real pad's pins sit at x -2.96 (`vref`) and 75.69-80.97 um (0.66 um pitch), so
  `s16_an_0_*` move to y 251.4-256.7 um and `vref` to 335.3 um in `slot16_wrapper`; Metal3 pin spacing >= 0.28 um.
  `build_handoff.py --wrapper` re-pins the slot (trial in scratch: all checks pass); not committed as the package yet.

**Rerun on the fixed fork branch (04:30-04:50 UTC):** `wide-custom-pads-cm` @ `fed8813` (parse_config wide check and
`pad_edge_check.py --absorb` applied), same setup (real input pad 155 um absorb=4,4, output pad the dummy `_w4_4`),
views regenerated from the pad with one PR boundary (`migration` `4163601`; GDS view XOR identical to the previous on
all 33 layers, commit `9b1e3bb`). Outputs `outputs/real_input_pad_fed8813/`. [V] config, padframe, wrappers,
gds-slots rc 0; `slot16_wrapper` 63 labels, identical to the run on `slot16-wide-gutted-pads`; `pad_edge_check.py --pins
--absorb 4,4`: `EDGE_SUMMARY ok` (two warnings: Metal2 absent at the wide edges, as in the frame's rails-only stripe);
pad-frame LVS: `gf180mcu_IOPadSingle2Diff` match (7 symmetries), `gf180_cm_io__asig_in_wr4_4` match (6), extracted pad
cell DVDD / DVSS / VDD / VSS once each; top level as runs 5 and 6. **Open in the fork:** `pad_abutment_check_custom.tcl`
on that branch accepts only 75 x 350 um since `fc7262a` (`CUSTOM_BAD gf180mcu_IOPadSingle2Diff abutment 0 0 155 350 !=
0 0 75 350`); its wide support (`37b5d53`) was dropped when the branch moved to 75 um pads and not restored.

**Problems for others (state before the fork fixes of 04:55):**
1. Fork branch `wide-custom-pads-cm` head `62f46b9`: its message says `parse_config.py` accepts a wide pad with its own
   rails, but the commit changes only `CHANGED_BUILD_FILES.md`; `parse_config.py` there (from `fc7262a`) refuses every
   pad whose box is not (0, 0, 75, 350): `make config` stops for the real pad and for the dummy `_w4_4` pads
   (`try_62f46b9/config.log`). Hence the test on `slot16-wide-gutted-pads`.
2. The fork's `pad_edge_check.py` (on `7019c7a`) checks the core edge only over x 0 to 75 um, so all 7 pins of the wide
   pad (in the absorbed room) are reported missing although their Metal2 reaches y = 350 [V by KLayout].
3. The pad's top cell carries 16 extra PR boundary shapes (0/0), boundaries of the flattened primitives
   (`l2-input-pad`); the edge check wants exactly one, (-40, 0, 115, 350). The pad's GDS file also holds 16 unused
   top cells (dropped in the harness view).

## 2026-12-01 23:00 UTC: wide pads (coordinator's plan of 22:32, `migration` 017469b)

**Package now built with the wide pads** `gf180_cm_io__asig_in_w4_4` / `gf180_cm_io__asig_out_w4_4` (155 x 350 um,
`absorb=4`, rail straps of `g1-pad-devices` included): `handoff/gf180_cm_slot16/`. The 75 um gutted pads are the
fallback package `handoff/variants/fallback_75um/gf180_cm_slot16/` (same slot). The pin-list variant "split"
(commit `c4f70cc`) is dropped and removed from the branch; its machinery stays (`make_harness_views.py --pins`,
`build_handoff.py --wrapper`, re-pin rule reproduces the delivered art slot exactly).

Test build: scratch clone of the fork's `wide-custom-pads-cm` @ `dc0a6f0`, `custom_pads/gf180_cm_io/` replaced by
`macros/gf180_cm_io/harness/gf180_cm_io/` (merged `migration`), `config.txt` `s16_an[0/1]` = the `_w4_4` cells with
`absorb=4`, `s16_source` = local copy of the package. Command: `BRANCH=wide-custom-pads-cm
S16_AN0="gf180_cm_io__asig_in_w4_4<TAB>s16_an_0<TAB>absorb=4" S16_AN1="..." bash scripts/harness/test_build.sh <scratch>`.
Outputs: `outputs/wide/` on `sudel_buecher`.

| Step | Result |
| --- | --- |
| config, padframe, wrappers, symbols, gds-slots | rc 0; `config` accepts `absorb=4` (it checks the width); padframe places both `_w4_4` cells; no label moved; `slot16_wrapper` 63 labels identical to `slot_16.gds`: the widening moves no slot pin, no re-pin needed [V] |
| fork's custom-pad checks (with the wide support of that branch) | abutment: `WIDE ... absorbs 4 fill10 per side`, `CUSTOM_OK`, both; edge check `--pins --absorb 4`: `EDGE_SUMMARY ok`, both; `custom_bad 3` = the known sub-cells [V] |
| projects, setup-custom, projects-gds, gds-prefill (140 s), gds-final (74 s) | `setup-custom` finds the three views of both wide pads; `slot_16` placed once; `slot_16` and both pads XOR 0 against the package in pre-fill and final GDS; fill as before (none in the `aloisius_art` box, 5 COMP squares in the NDMY gap) [V]. `make projects` rc 2 "commit 112cd4e not found": the freeze hash of my aborted first attempt (it had cloned the old package; killed, cleaned with `make projects-clean`); the clone is on the right package (`_w4_4` pads present, XOR 0 in the chip) |
| extract-padframe (751 s), lvs-padframe | **both wide pads match at cell level** ("match with 2 symmetries with property errors", nets 10 = 10, 11 = 11; plain extraction gives each rail once: the straps work). The property errors: netgen merges the `*_dss` fingers (12 -> 5, 8 -> 1), the false error `g1-pad-devices` diagnosed [I: not itemised in the netgen output]. Top level as run 4 with placeholders: 189 = 189 devices, 264 vs 265 nets, unmatched `vdd3v3` / `vss3v3` (not slot 16) [V] |

**What the owner needs to push to the fork** (I did not): on `wide-custom-pads-cm`, (1) `custom_pads/gf180_cm_io/`
replaced by `macros/gf180_cm_io/harness/gf180_cm_io/` of `migration` (without the two `make_harness_views.magic*.log`
files of `mag/`); (2) `config.txt` lines `s16_an[0]: gf180_cm_io__asig_in_w4_4 s16_an_0 absorb=4` and
`s16_an[1]: gf180_cm_io__asig_out_w4_4 s16_an_1 absorb=4`. And, to the delivery repository `tatzelbrumm/gf180_cm_slot16`,
the content of `handoff/gf180_cm_slot16/` (its `slot_16.gds` is unchanged from that repository's).

Not rerun: the 75 um fallback with the rail straps through the harness pad-frame LVS (its views are in the same
folder; `g1-pad-devices` showed plain extraction gives each rail once for them too).

## Assumptions and departures (read first, 18:15 state)

1. **The slot carries no circuit yet.** No slot block layout exists on `migration` (`l2-slot` had not started), so
   `handoff/gf180_cm_slot16/final/gds/slot_16.gds` is a byte copy of the art slot of `tatzelbrumm/gf180_cm_slot16` @
   `0033b25`. The builder places `l2-slot`'s blocks as soon as they are listed in `handoff/slot_blocks.json` (empty
   now) and checks them against the art rules (below). I did not place unconnected primitives into the package.
2. **I changed a file of `g1-pad-devices`** (that session is idle): `macros/gf180_cm_io/scripts/make_harness_views.py`
   and the two top `.mag` views it writes, commit `aeab8ef`. Without it the harness loses all 13 slot 16 pins
   (section "Found"). The coordinator was told at about 17:55 UTC.
3. **Harness test build in a scratch clone** of the fork's `custom_padframe` @ `c66d733`, with two local changes, both
   outside the fork's files that ship: `custom_pads/gf180_cm_io/` replaced by `macros/gf180_cm_io/harness/gf180_cm_io/`
   (as `macros/gf180_cm_io/harness/README.md` says), and `config.txt` `s16_source` pointed at a local git repository
   made from `handoff/gf180_cm_slot16/` (+ `LICENSE`), so that `make projects` and `setup-custom` see exactly the
   package. Git's `file` transport was allowed for these steps only (`GIT_CONFIG_*` environment). Only slot 16 was
   fetched (`SLOTS=16`); the other slots are empty in this chip. Nothing was pushed to the fork or the hand-off repo.
4. The pad views in the package are the gutted pads of `g1-pad-devices` (pins open, gates open): the package is for
   the flow, not for tapeout, until the pad and slot layouts are in.

## Found

**Point labels drop the slot 16 pins** (fixed, `aeab8ef`): `make padframe` with the gutted-pad `.mag` views logged 13
lines `Moving label "s16_an_*" from metal3 to space in cell gf180mcu_padframe` and `slot16_wrapper` had 50 labels
instead of 63 [V] (`outputs/phaseA_try2_pointlabels/padframe.log`, `gds-slots`); the 13 ports were also gone from
`verilog/gl/slot16_wrapper_lvs.v`. Cause: the views had the core pins as point labels; `label_left_signal`
(`scripts/gen_padframe_template.tcl` of the fork) paints its Metal3 strap from the label's box, which then has zero
height. With rectangle labels over the Metal2 stub (the placeholders' form) no label moves and `slot16_wrapper` has
63 labels identical in name, layer and position to `slot_16.gds` [V] (`outputs/phaseA/padframe.log`,
`outputs/wrapper_vs_slot_labels.txt`). GDS views unchanged (XOR 0), LEF unchanged (byte-identical), Magic round trip
XOR 0 [V] (`outputs/views_regen.txt`).

## Acceptance against the task's deliverables

| Item | Check | Command | Output (sudel_buecher, `.../h-harness/outputs/`) | Result |
| --- | --- | --- | --- | --- |
| 1 | `slot_16.gds`: top cell, outline, 63 pins, art cells unchanged, XOR to source | `build_handoff.py` (runs `check_slot16.py`) | `build_handoff.txt` | **pass** (no circuit: see assumption 1) [V] |
| 1 | the checker catches violations | synthetic blocks: Metal5 / circuit Metal4 under `papst_text`, shape in `aloisius_art` box, outside outline; shield Metal4; circuit Metal3 | `negative_tests.txt` | **pass**: FAIL, FAIL, FAIL, FAIL; PASS; WARN as designed [V] |
| 1 | references and replica bias under `papst_text` below the Metal4 shield | | | **not done**: no block layout exists yet |
| 2 | pads: `gds.gz`, `.lef`, `.spice`, `pads.txt`; pin order consistent | `build_handoff.py` | `build_handoff.txt` | **pass**: spice = verilog = LEF order, both pads [V] |
| 3 | config, padframe, wrappers, symbols, gds-slots | `test_build.sh` phase A | `phaseA/*.log` | **pass** after the label fix; 18 "slotN_wrapper couldn't be read" lines as in runs 3/4 [V] |
| 3 | project fetch and custom pad import | `make projects SLOTS=16`, `make setup-custom` | `projects.log`, `setup-custom.log` | **pass** for slot 16 (all three views of both pads found under `pads/<pad>/`); `setup-custom` exits 1 for the known `asig_5p0` mine only [V] |
| 3 | project GDS | `make projects-gds SLOTS=16`, `gds-prefill`, `gds-final` | `projects-gds.log`, `gds-prefill.log`, `gds-final.log` | **pass**: `slot_16` found in `final/gds/`, placed at (375.76, 1755.65) um; prefill 154 s, final 68 s; only the 12 known SRAM read errors [V] |
| 3 | the chip contains the package | `check_chip.py` on prefill and final GDS | `check-chip-prefill.log`, `check-chip-final.log` | **pass**: `slot_16` and both pad cells flat XOR 0 against the package [V] |
| 3 | fill and the art | same, `fill_in_papst_box.log` | | no fill in the `aloisius_art` box; 5 COMP dummies in the `papst_text` box, all in the gap between the NDMY tiles (x 496 to 508 um) [V] |
| 3 | pad-frame checks (fork's tools) | `pad_edge_check.py --pins`, `pad_abutment_check_custom.tcl` | `pad_edge_check_*.log`, `pad_abutment_check_custom.log` | edge **ok** both; abutment `CUSTOM_OK` both, `custom_bad 3` = the three sub-cell views (known, `g1-pad-devices`) [V] |
| 3 | pad-frame extraction and LVS | `make extract-padframe lvs-padframe` | `phaseC/extract-padframe.log`, `phaseC/lvs-padframe.log`, `phaseC/comp_gf180mcu_padframe.out`, `padframe_lvs_vs_run4.txt` | **same as the baseline at the top level, new mismatch inside our pads**: "Netlists do not match", 199 = 199 devices, 259 vs 260 nets; run 4 with the placeholder pads: 264 vs 265, the same unmatched nets (`vdd3v3`, `pad_clk/DVSS` vs `vss3v3`), not at slot 16. Our two pad cells do **not** match at cell level (in: 12 vs 10 nets, out: 13 vs 11; the placeholders matched with 26 symmetries): the extraction leaves the pads' separate rail bands as extra nets `DVDD_uq*`, `DVSS_uq*`, `VDD_uq*`; netgen flattens the pads and the rails join at the top through the neighbouring pads [V] |
| 4 | README with provenance, verified / not verified, limits | `make_readme_table.py` | `handoff/gf180_cm_slot16/README.md`, `PROVENANCE.json` | done |
| 4 | operating limits rewritten | | `docs/OPERATING_LIMITS.md` | done, from the pad-device and slot-schematic results; pad amplifier results pending |
| last | modes and tie-offs prepared as a separate step | | `handoff/TIEOFFS.md` | prepared, not applied |

## The three first criteria (what this session can say)

This session adds no devices. The numbers are those of the sessions that own the circuits, collected in
`docs/OPERATING_LIMITS.md`:

1. **Headroom at 3.0 V:** slot references and replica bias hold at 3.0 V over the joint corners (`g2-slot` SUMMARY
   section 1: OA -1.4 % from 5.5 to 3.0 V at ss/-40 C; vcm 1.118 to 1.139 V) [V by that session; not rerun here].
   Pads: replica legs need 1.89 V of the 3.0 V ring at 100 uA (`g1-pad-devices`) [V there]. Nothing in the package
   changes these.
2. **Device voltages at 5.5 V:** no slot device beyond the supply on any terminal pair (`g2-slot`); pad output fingers
   up to 5.5 V V_DS (`g1-pad-devices`) [V there].
3. **Pad pin outside the rails / ring unpowered:** output pad (devices only): 0.10 mA at 0.5 V below DVSS, 114 mA at
   1.0 V below, 4.8 uA / 163 mA at 0.5 / 1.0 V above a 5.5 V ring; ring unpowered: the pad back-powers DVDD through the
   output PMOS drain diodes (`g1-pad-devices`) [V there]. In the harness context [I]: a 5 V signal on the pad is safe
   with a 5 V ring and not with a 3.3 V ring.

## Open problems

- **Frame strips short the slot's pad nets [V]** (quick test build, `outputs/testbuild_912d235b/RESULTS.md`): Tim's frame
  has a 4 x 44.32 um Metal3 strip per analog pin inside the slot's west edge (slot x 0.24 to 4.24 um; `s16_an[0]` y
  272.695 to 317.015, `s16_an[1]` y 102.695 to 147.015), in `chipalooza_frame` and `slot16_wrapper`. The rebuilt
  `slot_16` has Metal3 on all 7 input-pad nets and all 6 output-pad nets inside those strips, so in the chip they are
  shorted together. For l2-slot: keep Metal3 (and Via2 onto it) out of the strips.
- **`docs/OPERATING_LIMITS.md`:** rewritten 2026-12-03 for `migration` `ffecbeec` (power sequencing as a hard limit,
  owner 11:35; layouts; input pad split; numbers marked [R] / [P] with their sources). Open there: the output pad split
  and a harness build with the current package.
- **`macros/gf180_cm_io/harness/gf180_cm_io/` (g1-pad-devices' views) is stale [V]:** regenerated with its own script on
  `912d235b` it differs only on 36/10 (the orphan boxes removed at the source in `36276de7`; XOR 1.31 um2 per input pad,
  2.93 um2 per output pad, labels identical). Not mine to change (`outputs/pins_wrapper_912d235b/`).

- **The gutted pads do not pass the harness's pad-frame LVS at cell level.** Inside a gutted pad the DVDD bands (4
  pieces in `asig_in`), DVSS (3) and VDD (2) are no longer joined; the PDK pads join them inside. At the top they join
  through the neighbouring pads, so the frame result equals the baseline, but a harness owner reading
  `comp_gf180mcu_padframe.out` sees two failing pad cells. Fixes, either: straps joining the bands inside the pad
  (layout of the pad sessions; Metal3-5 are the rails, so on the rails' own layers at the pad edge or in the base
  cell), or `extract unique notopports` in the harness's extraction (the harness owner's call; `g1-pad-devices`
  uses it in its own LVS for this reason).

- No slot circuit in `slot_16.gds` (assumption 1). When `l2-slot` delivers: list its GDS in `handoff/slot_blocks.json`
  and rerun the three commands below; the Metal4 shield is a block of role `shield`.
- The pad harness views on `migration` still have point labels until `aeab8ef` is merged.
- `make setup-custom` exits 1 for every `config.txt` (fork `handoff/CHANGES_FOR_TIM.md` section 6, item 7). Which
  route the harness owner takes for the custom pads (fork's `custom_pads/` or `setup-custom` from `pads/`) is his;
  the package serves both, but the fork's `custom_pads/gf180_cm_io/` is the one `make padframe` reads.
- `pad_abutment_check_custom.tcl` reports the pads' sub-cells as bad pads (`custom_bad 3`); the README of the fork's
  `custom_pads/` asks for `custom_bad 0`. Either the script skips cells without a verilog module or the sub-cells move
  to a second directory.
- 5 COMP fill squares land in the NDMY gap under `papst_text`; with circuits there the fill keeps its spacing to them,
  but `l2-slot` may want NDMY over the gap too.
- Not run: `make drc-final` (about 5 h), chip extraction and LVS, other slots.

## Rerun everything

```
cd tatzelbrumm/gf180_cm_ip__single2diff2single          # branch claude/h-harness
bash scripts/env/repair_setup.sh                        # if /foss/setup.log shows the apt failure
pip install --break-system-packages docopt-ng; export USER=root
git clone https://github.com/tatzelbrumm/gf180_cm_slot16 <gf180_cm_slot16>        # read only, 0033b25
# pad harness views (only if the pad layouts changed): from macros/gf180_cm_io
#   PDK_ROOT=/foss/pdks PDK=gf180mcuD python3 -I scripts/make_harness_views.py harness/gf180_cm_io <scratch>
python3 -I scripts/harness/build_handoff.py --slot-src <gf180_cm_slot16>/final/gds/slot_16.gds \
    --pads-src macros/gf180_cm_io/harness/gf180_cm_io --blocks handoff/slot_blocks.json --out handoff/gf180_cm_slot16
python3 -I scripts/harness/make_readme_table.py handoff/gf180_cm_slot16
bash scripts/harness/test_build.sh <scratch>              # phases A B C, logs in <scratch>/logs/
# fork's pad checks, in <scratch>/harness with <scratch>/tools/env.sh sourced:
CUSTOM_PAD_DIRS=$PWD/custom_pads/gf180_cm_io/mag magic -dnull -noconsole \
    -rcfile $PDK_ROOT/$PDK/libs.tech/magic/$PDK.magicrc custom_pads/tools/pad_abutment_check_custom.tcl < /dev/null
python3 -I custom_pads/tools/pad_edge_check.py --pins <repo>/handoff/gf180_cm_slot16/pads/<pad>/<pad>.gds.gz <pad>
```
