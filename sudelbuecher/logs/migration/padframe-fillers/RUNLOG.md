# RUNLOG padframe-fillers

## 2026-12-01 (about 22:00 to 23:00 UTC)

- Read `docs/launch/COMMON_RULES.md` and `docs/launch/PADFRAME_FILLER_TASK.md` (branch `migration`, `b0c2642` fetched).
  Branch `claude/padframe-fillers` created from `origin/migration`.
- Container setup had failed (`SRC_APT_FAILED MAGIC_FAILED NETGEN_FAILED`); `bash scripts/env/repair_setup.sh` fixed it
  (Magic 8.3.706, netgen 1.5.332, CACE 2.11.0, `magic+PDK tech: ok`, 67 s).
- Cloned the harness fork `custom_padframe` @ `c66d733` into a scratch directory. Read `custom_pads/README.md`,
  `handoff/MINESWEEPING_NOTES.md`, `scripts/gen_padframe_template.tcl` (spacer procedures: 95 um left/right, 127 um
  top/bottom), `scripts/parse_config.py` (template substitution), `scripts/run_gen_user_wrappers.sh` (slot boxes).
- Filler inventory from the committed `magic/gf180mcu_padframe.mag` (`inventory.py`; first attempt used the `.mag` box
  lines, wrong, then the LEF widths with the transforms): `outputs/inventory_baseline.txt`.
- Filler cell content from the PDK GDS: rails Metal3-5 y 70-348.4, MOS decap (poly about 1490 um2 per fill10) y 64-350.
- Slot 15 (`gitea.osmocom.org/no2/gf180mcu_no2_chipalooza_3__usb_tests` @ `bb56245`): `fstx_test` x2 (75 x 151 um),
  `pad_rails`, `pad_rails_shift`, `asw_5v0` inside the slot at its left edge; `fstx_test` ports read from its `.mag`.
- Prototype: rails-only fillers (`mkrails.tcl`; Magic `erase *,-m3,...` left `mvnmoscap` and Metal1; a per-type erase
  removed Metal1, `mvnmoscap` removed by `awk` on the `.mag`). Wide pad `gf180_cm_io__asig_out_w` (170 um) as a text
  copy of the gutted `asig_out.mag` plus ten filler instances; first version kept `GDS_*` properties (would write the old
  GDS), removed. `config.txt` and one template line changed.
- `make clean-config config padframe wrappers`: all rc 0, `padframe.log` only `open_source couldn't be read` (known);
  inventory diff: only `vss3v3_5` gap and `s16_an_1` changed; slot 16 wrapper labels identical (63).
- By mistake ran `git stash` in the scratch harness clone after the wrappers step; `git stash pop` restored it at once
  (scratch clone only, nothing pushed anywhere).
- Abutment and edge checks fail on the hard-coded 75 um, as expected (`outputs/abut.log`, `outputs/edge_w.log`).
- KLayout XOR of the rails-only fillers (as written into the wide pad's GDS) against the PDK fillers on 42/40/46/41/81:
  0.0 um2 each.
- Upstream `main` `fd1c3ba` template: same spacer lines (raw file over HTTPS; the GitHub API refused the repository).
- Report `docs/migration/padframe-fillers/REPORT.md` pushed on `claude/padframe-fillers` (`8c198c6`).

## 2026-12-01 (about 22:15 to 23:30 UTC): owner's notes of 22:05, 22:10, 22:12

- Coordinator messages relayed the owner's notes; checked them in `docs/launch/PADFRAME_FILLER_TASK.md` on `migration`
  (`4977c1b`, `32dbab3`, `6fbb5ef`): fork writable on own branches; take only as many fillers as needed, table per stripe
  count; the stripe count a parameter per pad and side.
- `add_repo` for `tatzelbrumm/gf180mcu_ocd_chipalooza` with push access: **refused by the session's permission system**.
  Not worked around. Built the change on a local branch `padframe-fillers/absorb-fillers` of the scratch clone and
  exported `git format-patch` files to `docs/migration/padframe-fillers/fork_patches/` on `claude/padframe-fillers`.
- Orientation per side from the padframe transforms: bottom `1 0 c 0 1 f`, right `0 -1 c 1 0 f`, top `-1 0 c 0 -1 f`,
  left `0 1 c -1 0 f`: pad-local low x faces the previous run on bottom/right, the next run on top/left.
- `parse_config.py` (absorb field, FIXED_BBOX width check, spacer trims), template `place_spacers_*` trim argument,
  `make_wide_pad.py` (wide pad = pad `.mag` + rails stripes at x < 0 and x >= 75, negative abutment x0),
  `gf180_cm_io__fill10_rails.mag`, both checks.
- First abutment-check version read `instance list abutment`, which `getcell` normalises to x0 = 0 (reported 0 + 6);
  changed to read `FIXED_BBOX`. First edge-check version printed `(-0,0;75,350)` for plain pads (a false error);
  fixed. First inventory of the wide pads ignored the negative x0; `widths.txt` takes an x0 column now.
- Runs (`outputs2/`): unchanged config -> placement identical, `.mag` differs only by the logo cell; `absorb=2,3` on the
  3 + 3 cell -> `make config` stops; `absorb=3,3` both slot 16 pads -> config, padframe, wrappers rc 0, only the slot 16
  pads and the runs beside them changed, bond pads unmoved, wrapper labels of slots 15/16/17 identical; abutment check
  `custom_bad 0`; edge check ok on both wide and both plain pads.
- Commits on the local fork branch: `da54dcf` (mechanism), `1521c0c` (slot 16 prototype `absorb=3,3`); `git am` of the
  patches on `c66d733` reproduces the tree of `1521c0c`.
- Report updated: stripes-per-side table, pick `absorb=0,6` (135 um) for both slot 16 pads, slot 15 `absorb=8,0`.
  Pushed `29dc75c` on `claude/padframe-fillers`.

## 2026-12-01 (about 22:20 to 23:10 UTC): owner's requirements of 22:25 (symmetric, byte-identical default, upstream-based branch)

- Coordinator messages relayed the decision (COMMON_RULES section 2 "Wide pads", `4dce405`) and the owner's 22:25
  requirements (`PADFRAME_FILLER_TASK.md`, `cf15893`); checked in the files on `migration`.
- Upstream `main` `fd1c3ba` cloned: no `custom_pads/`, custom pads come through `setup_custom.sh` into `magic/custom_io/`;
  its `parse_config.py` has no custom pad types ("Bad pad type gf180_cm_io__*" on its own `config.txt`, pre-existing).
- Design: template untouched; `scripts/wide_pads.py` replaces the spacer lines beside a wide pad with explicit
  `place_pad_<side>` lines (n fewer fill10), so absent fields leave the output byte-identical.
- Upstream branch `wide-custom-pads`: `eeb6596`, `135b8ad`, `5719015`, `5405869`. Byte test: original vs patched
  scripts on unmodified and comment-patched `config.txt`: `gen_padframe.tcl`, `gf180mcu_padframe.v`,
  `chipalooza_frame_wrapper.v` identical (`cmp`), logs identical.
- Fork branch `wide-custom-pads-cm` on `c66d733`: cherry-picks, hooks re-applied (`a221c6b`; byte test identical),
  checks + `make_wide_pad.py` (`035b4f2`), slot 16 `absorb=3` (`ce71601`), note (`dc0a6f0`).
- First padframe run printed `Bad cell path` for the rails cell (the instance inherits the pad's path); fixed by copying
  the rails cell next to the wide pad in `make_wide_pad.py`. Rerun clean (only the known logo line).
- Tests: placement (only slot 16 pads and the runs beside them change, bond pads in place), wrapper labels of slots
  15/16/17 identical, abutment check `custom_bad 0`, edge check ok, width mismatch stops `make config`, `absorb=1` on a
  plain right-edge pad shifts the following pads by 10 / 20 um (composition reproduced).
- `add_repo` not retried (refused before). Branches delivered as bundles and format-patch series in
  `docs/migration/padframe-fillers/fork_patches/` (old one-sided patches removed); `git am` reproduces both trees.
- Report section 6 (symmetric sizing, pick n = 3, parameter, branches, evidence). Pushed `91eb182`.

## 2026-12-01 (about 22:30 to 23:45 UTC): owner's items 4 to 8 (two counts, no overlap, ring breaks, buses, patches)

- Checked the owner's items in `PADFRAME_FILLER_TASK.md` on `migration` (`ba2b33e` .. `82cfd31`).
- `brk5` vs `fill5` (KLayout, PDK GDS): `brk5` keeps only the two VSS bands on Metal3-5, cuts all DVDD/DVSS/VDD bands.
  Ring breaks in the frame: runs 17 and 82 only; none next to slot 15 (runs 71-73 plain). Slot 15's kinked rails are its
  own `pad_rails` / `pad_rails_shift` cells inside the slot.
- `wide_pads.py` v2: `absorb=<lo>,<hi>`, box check (-10lo,0,75+10hi,350), per-run overlap check naming both pads,
  ring-break refusal, expanded spacer lines (template untouched). Byte test identical on `fd1c3ba` and `c66d733`
  (original and documented config). Overlap (`5,5`) refused; ring-break refusal by a direct call.
- Generic series on `fd1c3ba`: rails cell, wide_pads + hooks, `scripts/make_wide_pad.py`, README/config comment, note.
  Owner series on `c66d733`: the same, checks (from the first version), slot 16 `absorb=4,4`; config/padframe/wrappers
  pass, placement and labels as expected, checks pass.
- Bus continuity: segment `vss3v3_5`..`s15_an[1]` written to GDS by Magic from the padframe's use blocks; 18 unbroken
  bands per layer on Metal3/4/5, same as the unchanged frame (`bus_continuity.txt`). Geometric, not a netlist extraction.
- Three format-patch directories (history / generic / owner); `git am` reproduces each tree. Report section 6
  rewritten; pushed `452c678`.

## 2026-12-02 (about 23:45 to 00:40 UTC): new commits on the pushed fork heads

- The coordinator had pushed the one-count bundles (`wide-custom-pads` @ `5405869`, `wide-custom-pads-cm` @ `dc0a6f0`) and
  asked for new commits on top: two counts (`absorb=<n>` as shorthand), refusals with tests, extraction of the frame
  segment, slot 16 at 4,4, a decision on the committed rails cell, and (finding of g1-pad-devices) `make_wide_pad.py`
  instancing the pad instead of copying its text.
- Rails cell now generated by `scripts/gen_fill10_rails.tcl` (sourced by `gen_padframe.tcl` only when a wide pad is
  declared); identical to the committed cell except the timestamp.
- `make_wide_pad.py` instances the pad; XOR against the gutted pads over the pad area: 0 on all mask layers, ESD_MK kept,
  only label-datatype 36/10 pin boxes added. Tried point labels: the frame generator lost all 13 slot 16 pins
  (strap painted from the label box), so the unpushed point-label commits were dropped (local reset) and box labels kept.
- Rails path from the wide cell to `magic/` relative: no `Bad cell path` warning.
- Byte tests identical on both heads; 4,4: config / padframe / wrappers / checks pass; overlap 5,5 refused.
- Magic extraction of the segment `vss3v3_5`..`s15_an[1]` (19 cells, 5 min): one net per DVDD, DVSS, VDD, VSS.
- Bundles and patch series in `fork_patches/` (heads `d3e4196`, `c063b87`); the earlier unpushed two-count series on
  the bare bases removed. Report pushed (`feaee05` and the follow-up).

## 2026-12-02 (about 00:45 UTC): instancing fix on the pushed v2 branches

- The coordinator had pushed the v2 series as `wide-custom-pads-v2` @ `2b601e1`, `wide-custom-pads-cm-v2` @ `26311f4`,
  `wide-custom-pads-asym-v1` @ `56c89a4`, and asked for one commit on each v2 head with the instancing `make_wide_pad.py`.
- Built on the local branches with identical trees (`fcb3d2b`, `eafe8aa`): `2efedce` and `cb5dcad` (cm: slot 16 `_w4_4`
  cells rebuilt, rails copy beside them removed). XOR on the gutted pads: 0 on mask layers, ESD_MK kept, only 36/10 pin
  boxes. cm: config reproduces committed generated files, padframe / wrappers / checks pass. Patches in
  `fork_patches/fix_on_*`; report section 6.5a; pushed `fe9ddc6`.

## 2026-12-02 (03:00 to about 03:40 UTC): fold into Tim's flow

- Owner's order via the coordinator: no new Python/Tcl files; use Tim's custom pad support; default byte-identical;
  CHANGED_BUILD_FILES.md one table. Fork heads fetched: wide-custom-pads 54b2a33, wide-custom-pads-cm ae57686.
- Design: the custom pad stays 75 x 350 (setup_custom.sh / magic/custom_io); absorb=<lo>,<hi> = room for its circuits;
  gen_padframe.tcl places rails-only fill10 (generated inline from the PDK fill10) there. All in parse_config.py.
- Byte test identical on both; overlap refused; cm 4,4: config/padframe/wrappers pass, pad positions unchanged, 16 rails
  cells, labels unchanged, abutment check ok, 18 unbroken bands. Patches fold_on_* (git am checked). Report 6.5b.

## 2026-12-02 (about 03:20 to 03:45 UTC): both pad forms

- absorb= accepts a 75 um pad (frame rails) or a 75+10(lo+hi) um pad with own rails (fillers only left out). Byte tests identical; committed 4,4 unchanged; mixed test (155 um test cell + 75 um pad) placed as expected, labels unchanged. Patches twoform_on_*; report 6.5c.

## 2026-12-02 03:45 UTC to 2026-12-04 15:15 UTC

- No work between the both-pad-forms delivery (report `2880b32` on `claude/padframe-fillers`) and the owner's request of
  4 Dec to export the logs.
- 2026-12-04: chat log re-exported through 4 Dec 16:11 Berlin with `export_chatlog.py`; header names no model; model
  identifiers replaced by `[model id]` / `[model]`, any personal e-mail address by `[owner's address]` (none found);
  reasoning trace not included (the script never reads it). README entry updated.
- 2026-12-04 (correction from the owner): re-exported with no e-mail address redaction (there was none in this transcript); header and README now say only model identifiers are redacted.

## 2026-12-04 15:15 UTC to 2026-12-14: handover

- 2026-12-04: chat log re-exported per the owner's correction (only model identifiers redacted; sudel_buecher `9c5c9ed`).
- No design work after the delivery of 2026-12-02 (both pad forms, report `2880b32` on `claude/padframe-fillers`). The
  fork patch series in `docs/migration/padframe-fillers/fork_patches/` were applied and pushed to
  `tatzelbrumm/gf180mcu_ocd_chipalooza` by the coordinator; this session never pushed to the fork (its push access was
  refused on 2026-12-01).
- 2026-12-14: harness handed over to the harness maintainer and frozen (owner). Coordinator's manifest:
  `sudelbuecher/logs/migration/coordinator/HANDOVER_d5da800_STATE.md` (state at `tatzelbrumm/gf180_cm_slot16` `d5da800`).
  Chat log re-exported in full through the handover; no subagents were used by this session.
- frozen at handover/slot16-d5da800/padframe-fillers (commit `2880b327` of `claude/padframe-fillers`).
