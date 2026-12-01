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

## 2026-12-01 18:00-18:25 UTC: s2d_pad_in, s2d_core started

- `s2d_pad_in` (`macros/gf180mcu_IOPadSingle2Diff/scripts/layout/build_pad_in.py`): pad + `rtie_pair`, ng/pg stub joins,
  ties to the DVDD/DVSS rails, `ana` riser. First Magic LVS failed: Magic keeps a subcell's rail labels as
  hierarchical non-port names, so the rail bands stayed apart; fixed by lifting the pad's labels into the top cell.
  Then KLayout DRC 743 rules 0 items, all decks only PL.8/DCF.1a; netgen "Circuits match uniquely"; negative tests
  open_pg / short fail; contact check (`check_pad_contacts.py`) PASS. Pushed `6e59537`.
- Contact check first failed on DVDD/DVSS because they are several rail bands each; rewritten to compare net by net.
- `gen_prims.py`: `pmos_unit_array6_g56` (56 um channel for the jogs to `deg_r6_ab`), `pmos_s2d_ip` (IP 1/50): DRC 0, LVS match.
- `build_core.py` (s2d_core beside the pad) written, not run: superseded at 22:32 (wide pads, below).

## 2026-12-01 22:32 UTC: resumed after the pause; plan changed by the coordinator

- Wide pads (155 x 350 um, COMMON_RULES section 2 "Wide pads"): the whole amplifier goes into the pad, `ana` pin and
  s2d_core split dropped. Merged `migration` @ 285e3be. Chat log exported (owner's request of 18:08).
