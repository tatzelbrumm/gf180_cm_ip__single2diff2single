# Task L1-logic-macros: a macro library for glue and test logic, from the harness's own cells

Session name `l1-logic-macros`. Branch `claude/l1-logic-macros`. Read `docs/launch/COMMON_RULES.md` first.

**Goal:** a small library of ready, checked macros (transmission gates, level shifters, inverters, the few gates a
mode decoder needs) so that the slot's glue and test logic can be composed, and recomposed at short notice, without
designing a cell. The owner decides the options and test modes late; the library is what makes that cheap.

**Take the cells, do not design them.** Sources, both submodules of the harness and under the Apache 2.0 licence
(clone anonymously, read only; keep their copyright and licence notices with every file you take):

- `https://github.com/RTimothyEdwards/gf180mcu_ocd_ip__analog_switches`: `analog_switch_small`, `analog_switch_med`,
  `analog_pswitch_small`, `sw_lvl_shift`, `gate_drive_3v3` (xschem schematics, Magic layouts).
- `https://github.com/RTimothyEdwards/gf180mcu_ocd_ip__biasgen`: `xgate`, `level_shift_5v`, `hv_inv_1` (xschem,
  Magic).
- For plain 3.3 V gates (inverter, NAND, NOR): the standard cell libraries installed with the PDK, or the
  template's `macros/inverter`. Other participants' public designs only if these do not suffice, and only with a
  licence that allows it; name source, commit and licence.

**Deliver** in `macros/glue/`, one macro per cell in the form of the GF180 project template (common rules):

1. For each cell: schematic and symbol (xschem), layout (the source's Magic layout converted to GDS, unchanged),
   netlist, and a provenance line (repository, commit, path, licence, sha256 of the source file).
2. Checks per cell: KLayout DRC with the PDK deck; layout-versus-schematic (the flow of the session
   `g1-klayout-flow`; Magic and netgen if KLayout does not handle a cell); a testbench that shows the function at
   3.0, 3.3, 5.0 and 5.5 V on the relevant supplies: on-resistance and leakage of the switches over the signal
   range, thresholds and delays of the level shifters.
3. `macros/glue/README.md`: one table of the library (cell, function, supplies and logic levels, size, pins, what
   its output does when its supply is absent), and which cell to use for which job: a switch onto an analog bus, a
   3.3 V to ring-supply level shift for `en_3v3` / `en_3v3_b`, a mode decoder input.
4. The fail-safe question, answered by simulation: with the slot's supplies off and the pad ring up, what do the
   level shifter's outputs do? The pads' enables must then be inactive. If no source cell does that, say so at
   once; the IHP design solved it with a shifter that needs no low-voltage supply (`macros/en_ctrl_3v3` on branch
   `claude/c4-replica-bias` of the IHP repository), and porting that one cell is then the single exception to
   "do not design".
5. A row placer: a script that places a list of library macros in a row with shared supply rails and writes the
   GDS and the matching netlist, so that the slot session can compose its control block from a table.

**Acceptance:** every cell of the README table passes its checks, with the report files cited; the row placer
produces a DRC-clean row of at least three different macros whose layout-versus-schematic matches.

**Order:** one transmission gate and one level shifter complete first, pushed within three hours.
