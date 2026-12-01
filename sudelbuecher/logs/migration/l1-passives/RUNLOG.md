# RUNLOG l1-passives

Session `l1-passives` of the gf180mcuD migration. Design repository `tatzelbrumm/gf180_cm_ip__single2diff2single`,
branch `claude/l1-passives` (from `migration`); task `docs/launch/L1_primitives_TASK.md`, rules
`docs/launch/COMMON_RULES.md`. Tool outputs cited below are in `tool_logs/` next to this file.

## 2026-12-01

**15:05 UTC, start.** Read the common rules and the task file on `migration` (at `03254e5`), merged `migration` into
`claude/l1-passives` (fast-forward). Messages from the coordinator: slot primitives go under the `papst_text` art
(strip 37.35 um high), Metal1/Metal2 preferred, Metal3 only if unavoidable, never Metal4/Metal5 there.

**15:10, container broken.** No `klayout` binary; `magic` and `netgen` did not start (`libtcl8.6.so` not found).
Cause, from `/foss/setup.log` (`tool_logs/2026-12-01_container_setup.log`): the setup script's apt step got
`503 Service Unavailable` from archive.ubuntu.com and security.ubuntu.com, so tcl/tk, libglu, the KLayout .deb were
not installed, and the source builds of Magic 8.3.706 and netgen 1.5.332 (which need tcl-dev, tk-dev) failed; the old
Magic 8.3.685 was kept, which the PDK's tech file refuses ("Magic version 8.3.693 is required"). A conda-forge route
to KLayout's libraries was refused by the session's permission classifier; dropped. Coordinator told.

**15:22, fixed.** A retry of the setup script's own apt line succeeded at the first try (archive back;
`tool_logs/2026-12-01_apt_retry.log`): KLayout 0.30.12 (from the klayout.org .deb), tcl/tk 8.6, ruby. Then the setup
script's `src_apt` and `src_build` steps, unchanged (`tool_logs/2026-12-01_src_build.sh`): Magic 8.3.706, netgen
1.5.332 built. Coordinator told, with the command.

**15:15-15:45, first primitive: degeneration resistor arrays `deg_r6`, `deg_r4`.**
- IHP source: `unit_r2` in `macros/sg13cmos5l_IOPadDiff2Single/netlist/source/units.spice` (branch
  `claude/c4-replica-bias` of `tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single`): 4 rhigh segments in series between
  the split-tail sources; six units in `s2d_mpdda` (A1 A2 F1 F2 M1 M2), four in the output pad. The replica-bias cells
  `vcm_rb` and `vref_s2d_rb` contain no unit cell and no resistor, so the degeneration array is a pad primitive only.
- GF180: 150 kOhm in 4 stripes of `ppolyf_u_1k_6p0`, W 1.00 um (HRES.2 minimum), L 36.22 um, 37.50 kOhm per stripe by
  the model's formula (`sm141064.ngspice:38844`). Pattern d d | u0..u5 | u5..u0 | d d, pairs of stripes per unit, common
  centroid in x, mirrored current direction.
- Wrote `scripts/primitives/passives/` (layers, geom, rstripes engine with Metal2 channel router, deg_r, checks,
  render, run_all.sh).
- Failures on the way, each fixed:
  - dummies at both ends were one net split in two runs; the router rejected them (fixed: runs handled separately);
  - `gds flatglob *` in the Magic script left an empty top cell ("There is nothing here to extract") and gave a false
    DRC count of 0. The runner now checks that the cell was loaded;
  - Magic DRC 80 x "Unsalicided resistor spacing to poly contact must be 0.22um (PRES/LRES/HRES.7)" with the PDK
    PCell's contact position (0.35-0.57 um from the body): Magic wants 0.32-0.54 (`gf180mcuD-cifout.tech:861-884`).
    Contacts moved; KLayout deck fine with both;
  - M2.2a (0.26 < 0.28 um) between a pin stub and the last track: pin vias moved 0.1 um out;
  - my netgen parser took "Top level cell failed pin matching." for a pass (it looked for the word "match"). Now only
    "Circuits match uniquely." / "Circuits match correctly." pass.
- Final checks (`bash scripts/primitives/passives/run_all.sh`, `tool_logs/deg_r6/`, `tool_logs/deg_r4/`; summary in
  `macros/passives/verification/<cell>/summary.json` on the design branch): Magic DRC 0; netgen "Circuits match
  uniquely."; KLayout DRC deck only DCF.1b, M1.4-M5.4, MT.3 (die coverage); KLayout LVS (`run_lvs.py --variant=D`)
  "Netlists match".
- Negative test on `deg_r4` (`tool_logs/negative_test/`): one Via1 removed -> netgen "Top level cell failed pin
  matching.", KLayout "Netlists don't match"; pin labels a0/a1 swapped -> netgen "Netlists do not match.", KLayout
  "Netlists don't match". (A swap of a0/b0 matched, correctly: a resistor is symmetric.)
- Pushed `5af8991` on `claude/l1-passives`.
