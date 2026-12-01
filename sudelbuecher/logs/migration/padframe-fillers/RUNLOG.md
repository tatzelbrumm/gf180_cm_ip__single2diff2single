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
