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
