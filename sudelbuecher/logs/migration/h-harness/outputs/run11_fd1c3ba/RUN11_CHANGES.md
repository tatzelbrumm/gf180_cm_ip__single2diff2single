# Run 11: every change made by hand (session h-harness)

Base: Tim's `main` `fd1c3ba` (fetched through the fork, branch `absorb-fill10-example` = `fd1c3ba` + 2 commits; checked
out detached at `fd1c3ba`, so none of the fork's commits are in the run). Scratch clone `/var/tmp/run11/gf180mcu_ocd_chipalooza`.
Nothing of this is pushed to the fork or to Tim's repository; no tags.

| # | change | why |
|---|---|---|
| 1 | `config.txt` (`logs/config_s16.diff`): `s16_source` -> `file:///var/tmp/run11/gf180_cm_slot16` (a LOCAL repository); line 169 `s16_an[0]` pad type `gf180_cm_io__asig_in` -> `gf180mcu_IOPadSingle2Diff`, line 170 `s16_an[1]` `gf180_cm_io__asig_out` -> `gf180mcu_IOPadDiff2Single`; no `absorb` field (both pads standard 75 um) | the real slot and pads; `tatzelbrumm/gf180_cm_slot16` still has placeholders and is not pushed to |
| 2 | local repository `gf180_cm_slot16` `b3f1321`: package `handoff/gf180_cm_slot16` of `claude/h-harness` `eddfd8e0` (slot_16 md5 `e6867f65`, both pads with gds.gz, lef, spice) | input of `make projects` / `setup-custom` |
| 3 | before `extract-top`: `logs/PATCH_extract_top_locking.patch` applied to `magic/run_extract_chipalooza_top.sh` (adds `locking disable`; applied diff in `logs/locking_patch_applied.diff`). **Results of extract-top / lvs-top are run with this local workaround** | run 7: Magic's file locking keeps one descriptor per `.mag`; with the real pads `extract-top` could not read further files at the 1024 limit; coordinator's go 2026-12-03 16:11, scratch clone only, never pushed |
| 4 | none: `make setup` is not run (`scripts/setup.sh` does not exist in `fd1c3ba`) | as runs 7..10 |

Not changed: no other harness file, no other project.
