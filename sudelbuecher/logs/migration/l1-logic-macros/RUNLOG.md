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
