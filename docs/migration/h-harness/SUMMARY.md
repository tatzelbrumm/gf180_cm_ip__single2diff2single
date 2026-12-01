# SUMMARY h-harness: harness views, slot layout, test build, hand-off package

Repository `tatzelbrumm/gf180_cm_ip__single2diff2single`, branch `claude/h-harness` (from `migration` @ `afa32f0`).
Task `docs/launch/H_harness_TASK.md` on `migration`. Run log and the tool outputs cited here:
`sudelbuecher/logs/migration/h-harness/` on branch `sudel_buecher` (`RUNLOG.md`, `outputs/`). Marks: [V] verified by the
named output, [I] inferred, [U] unverified. State: 2026-12-01, about 18:15 UTC.

## Assumptions and departures (read first)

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
