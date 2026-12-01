# RUNLOG, session `l2-input-pad` (gf180mcuD migration)

Branch `claude/l2-input-pad` of `tatzelbrumm/gf180_cm_ip__single2diff2single`, started from `migration` @ `3936a5c`.

## 2026-12-01 17:50 UTC: start

- Read `docs/launch/COMMON_RULES.md`, `docs/launch/L2_integration_TASK.md`, `CLAUDE.md`.
- `/foss/setup.log` had `SRC_APT_FAILED`, `MAGIC_FAILED`, `NETGEN_FAILED`: ran `bash scripts/env/repair_setup.sh`
  (65 s, log `2026-12-01_repair.log` here): KLayout 0.30.12, magic 8.3.706, netgen 1.5.332, cace 2.11.0, `magic+PDK tech: ok`.
- `pip install --break-system-packages docopt-ng`, `export USER=root`.

## 2026-12-01 18:05 UTC: fit check, the amplifier does not fit the pad

- `python3 macros/gf180mcu_IOPadSingle2Diff/scripts/layout/fit_check.py` -> `fit_check.txt` (here and in
  `docs/migration/l2-input-pad/`). Sum of the primitive outlines 12805 um2 against 7960 (default pad) / 8043 um2
  (`cdm_right`); `pmos_unit_array6` fits no free rectangle; `nsink_s2d_pad` only D0 of the default pad.
- Wrote `docs/migration/l2-input-pad/FLOORPLAN.md`: proposal 1 = amplifier block `s2d_core` beside the pad (slot or core
  margin), pad keeps CDM block + clamp gate ties + `ana` pin at the core edge. Pushed `claude/l2-input-pad`.
- Assumption to keep moving: build `s2d_pad_in` (pad + ties, needed in every option) first, then `s2d_core` 70 um wide.
