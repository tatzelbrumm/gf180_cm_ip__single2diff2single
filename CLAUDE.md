# CLAUDE.md — project context

Analog-on-top IC project for **Chipalooza #3** (GlobalFoundries GF180MCU, variant `gf180mcuD`),
a port of `sg13cmos5l_cm_ip__single2diff2single` (IHP, Chipalooza 2026).
Target circuit: a **single-ended → differential → single-ended converter** between analog pads.

**Status (2026-10-06, late):** skeleton and build files retargeted to `gf180mcuD` (see
`HANDOVER_gf180_migration.md`). First GF180 design content, proof of concept: `macros/OgueyAebischerBias`
(bias reference in `03v3` and `06v0` variants: schematics, symbols, start-up testbench, full CACE suite,
run in a cloud container, results in `verification/cace/results/`), the CDM input front end of
`macros/gf180mcu_IOPadSingle2Diff` with a pad-in-the-loop testbench and a CACE input-range deck, and a
port-only skeleton of `macros/gf180mcu_IOPadDiff2Single`.
**2026-10-08:** class-AB driver port, proof of concept: `macros/ClassABDriver` (driver core + CACE fixture),
`macros/ClassABBias` (bias trees In/Out + ideal fixture), `macros/PadEnable` (enable cells); the output pad
`gf180mcu_IOPadDiff2Single` now instantiates them, the input pad got `InputEnable` and an `en` port. CACE suites run
in the cloud for all of them (results in each `verification/cace/results/`). Running log:
`_sudelbuecher/sudelbuecher/logs/main/2026-10-08_opus_classab_port_log.md`.
**2026-10-09:** bandgap reference `macros/ClassABBias/ClassABBiasBG` (+ deep-n-well variant),
GF180 re-design with CACE results; handover §9, log `…/logs/main/2026-10-08_fable_reference_redesign_log.md`. **No layout exists**; DRC/LVS/PEX targets have not
been run. Open items: `docs/IHP_TO_GF180_PORT_MAP.md`, `docs/OPERATING_LIMITS.md`, handover file §7–8.

## 1. Hard invariant: the two top-cell names (resolved 2026-12-03)

Owner, 2026-12-03: "In case of doubt, slot_16.gds in https://github.com/tatzelbrumm/gf180_cm_slot16 is mandatory."

| Name | Role | Where it must read the same |
| --- | --- | --- |
| **`slot_16`** | the **tapeout deliverable**: the GDS the harness collects (`scripts/get_project_gds.sh`: file `slot_16.gds`, top cell `slot_16`) | `final/gds/slot_16.gds` in `tatzelbrumm/gf180_cm_slot16` (authoritative; the owner pushes there); prepared in this repository as `macros/slot_16/layout/slot_16.gds` and copied to `handoff/gf180_cm_slot16/final/gds/slot_16.gds` |
| `gf180_cm_ip__single2diff2single` | this design repository and the **schematic / testbench top** (pads + slot, for simulation and the CACE decks); not a layout deliverable | `Makefile` (`TOP =`), `submission.yaml` (`top-cell:`), `schematic/xschem/`, `testbenches/xschem/`, `netlist/source/` |

The pad layouts are delivered beside `slot_16` in the package (`handoff/gf180_cm_slot16/pads/`). No `layout/gds/<TOP>.gds`
is required; Makefile layout targets that expect one do not apply to the harness flow.

## 2. Environment

IIC-OSIC-TOOLS container (check that its tag ships `gf180mcuD`; install the PDK with Ciel otherwise).
Before any `make`: `cd /foss/designs/gf180_cm_ip__single2diff2single && source .designinit`.

## 3. Two worktrees

```
~/EDA/gf180_cm_ip__single2diff2single               ← the design (branch main)
~/EDA/gf180_cm_ip__single2diff2single_sudelbuecher  ← notes, logs (orphan branch sudel_buecher)
```

Never `git switch sudel_buecher` in the main directory (it empties the working tree).

**Agent git access** (decided by the user, 2026-11-26):

- **Cloud sessions: granted.** Use git normally, within the branches the task names.
- **Local `~/EDA` setup: read-only git only, and it must not leave lock files.** Use `git --no-optional-locks status` (or `GIT_OPTIONAL_LOCKS=0`)
  for read-only commands. Ask first for anything that writes or modifies: add, commit, switch/checkout, merge, rebase, stash,
  fetch/pull/push, branch/worktree changes, config. A bare `status`/`log` can leave an unremovable `index.lock` on the local bridge;
  if one locks, name the file and stop.

## 4. Process facts (from Tim Edwards, FOSSi Chipalooza chat, 2026-10)

See `docs/GF180_PROCESS_OPTIONS.md` and `docs/OPERATING_LIMITS.md`. In short: 1 kΩ/sq poly resistor
(`ppolyf_u_1k`), 2 fF/µm² MiM type B, thick top metal, deep n-well available, the 5 V and 6 V FETs
are one device (`*_06v0`, usable at 5 V), digital slot I/O at 3.3 V, pads may see 5 V levels.

## 5. Where things are

- Harness: [RTimothyEdwards/gf180mcu_ocd_chipalooza](https://github.com/RTimothyEdwards/gf180mcu_ocd_chipalooza) — **now published** (it was empty, LICENSE only,
  on 2026-09-30). What follows was checked on 2026-11-25 by building it, in the user's fork
  [tatzelbrumm/gf180mcu_ocd_chipalooza](https://github.com/tatzelbrumm/gf180mcu_ocd_chipalooza) (fork `main` at `2f18cd4`, which carries Tim's commits; the upstream repository itself was not read):
  - Eighteen slots; each slot wrapper is **1274.27 x 412.71 µm** (`gds/slot<N>_wrapper.gds`). This project is **slot 16** (`slot_16` in the harness `config.txt`).
  - Slot 16's wrapper (`magic/slot16_wrapper.mag`, generated by the harness) carries these labels: analog pins `s16_an[0]`, `s16_an[1]` (**two** analog pins);
    supplies `vdd_3v3`, `vss_3v3`, `vdd_5v0`, `vss_5v0`; shared `analog_bus0`..`analog_bus3`, `vbias`, `ibias0`, `ibias1`; digital `dig_in[…]` (24 labels),
    `dig_out[…]` (12), `reset`, `enable`, `clk`. That file is the authority, not this list.
  - The harness collects a project's layout with `scripts/get_project_gds.sh`: a file **`slot_<N>.gds` (or `.gds.gz`) whose top cell is named `slot_<N>`**, searched in
    `final/gds/`, then `gds/`, then anywhere in the repository; for this project that is `slot_16.gds` with top cell `slot_16`. As of 2026-11-25 this repository has no such GDS
    (`make projects-gds` reported `no slot_16.gds`). Resolved 2026-12-03 (section 1): `slot_16` is the deliverable's top cell; the slot GDS is in `handoff/gf180_cm_slot16/final/gds/` on `migration`.
  - `harness_stub/`, `slot-size: tiny` and `analog-pins: 3` in `submission.yaml` are still the old IHP-based assumptions and have NOT been updated; the numbers above supersede them.
- Analog pad: `gf180mcu_ocd_io__asig_5p0` of [RTimothyEdwards/gf180mcu_ocd_io](https://github.com/RTimothyEdwards/gf180mcu_ocd_io) is **now installed in the PDK** (open_pdks `e7a6777`):
  `$PDK_ROOT/gf180mcuD/libs.ref/gf180mcu_ocd_io/` has `mag`, `gds`, `lef`, `lib`, `spice` and `verilog`. Its spice subcircuit `gf180mcu_ocd_io__asig_5p0` has the ports
  `ASIG5V DVDD DVSS VDD VSS`. The earlier note "it has HBM diodes only; CDM protection is ours" was not re-checked; `docs/PAD_STRUCTURES.md` on the branch `pad_esd_exploration` is meant to settle it.
- Notes, logs, running chat log: the `_sudelbuecher` worktree (`sudelbuecher/chatlog/`).

## 6. Layout paths

Every Makefile target reads `layout/gds/<cell>.gds` only (`LAY_GDS_DIR`). `layout/klayout/` and
`layout/magic/` are editing sources; export to `layout/gds/` before any `make` target (README, "Layout
Sources and the Exported Tapeout GDS"). Unverified guesses are labelled as such in the Makefile,
`submission.yaml` and `scripts/check_boundary.py`: `slot-size`, `analog-pins`, PR boundary layer 0. (`RENDER_TECH = gf180mcuD` matches the `sak-pdk` list; not yet run through `sak-render.py`.)
