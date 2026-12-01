# Rules common to all working sessions of the gf180mcuD migration

Read this file completely, then your own task file in this folder, then `CLAUDE.md` in the repository root. Where
they disagree, this file and your task file win over older documents in the repository.

## The project in five sentences

`tatzelbrumm/gf180_cm_ip__single2diff2single` ports an analog design from IHP sg13cmos5l to GlobalFoundries
gf180mcuD: a single-ended-to-differential input pad (gain 2) and a differential-to-single-ended output pad (gain
1/2), built into custom I/O pad cells, with reference and replica bias circuits in the project slot (slot 16 of the
Chipalooza #3 chip). The IHP original is finished and taped out; its sources are public:
`https://github.com/tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single` (final design on branch
`claude/c4-replica-bias`) and `https://github.com/tatzelbrumm/sg13cmos5l_cm_slot7` (delivered slot). Clone both
anonymously, read only. The plan, the owner's decisions and the pad constraints are in
`docs/MIGRATION_ASSESSMENT_AND_PLAN.md` (sections 4, 6, 7, 8) and `docs/PAD_STRUCTURES.md` (section 16).
**A layout is due on 4 December 2026**, so results that are usable today beat results that are perfect on the 5th.

## Decisions that bind every session (owner, 2026-12-01)

- **Devices:** the pad circuits use the 6 V transistors `nfet_06v0`, `pfet_06v0` (and the pad's own
  `nfet_06v0_dss`, `pfet_06v0_dss`). References, replica bias and anything that must match the pads use the same
  devices. Logic that talks to the harness is at 3.3 V levels.
- **Supply:** the pad ring (`DVDD` / `DVSS` in the pad library) is nominally 5 V and may in practice be run at
  3.3 V. Design range 3.0 to 5.5 V. State every voltage range per supply (3.3 V and 5.0 V).
- **First criteria, in this order:** (1) headroom at 3.0 V, (2) the voltage every device sees at 5.5 V
  (gate-source, gate-drain, drain-source within the 6 V devices' limits), (3) what the pad pin does to the circuit
  when it is driven outside the rails or the ring is unpowered. Report these three before any other result.
- **The design principle (a main goal of the project):** the references are not trimmed or designed to an
  absolute value. Their variation over process, temperature and supply is meant to **match** the variation of the
  pad circuits they bias, so that the pads' overall behaviour (gain, bandwidth, usable swing, stability, quiescent
  current) holds. So: reference and pads use the same devices and the same resistor; corners are always applied
  jointly to reference and pads; a reference current that follows the resistor corner is intended. Every block
  that consumes `iref` reports how its key quantities move when `iref` and its own devices vary together, and how
  they move with a constant ideal 5 uA instead; the comparison is the proof of concept
  (`docs/MIGRATION_ASSESSMENT_AND_PLAN.md` section 7.2).
- **Process features:** no MIM capacitors, no deep n-well, no trim bits. Capacitors are MOS capacitors
  (`cap_nmos_06v0`, `cap_pmos_06v0` and their `_b` variants). The high-ohmic poly resistor of this shuttle is the
  1 kOhm/sq one (`docs/GF180_PROCESS_OPTIONS.md`): `ppolyf_u_1k`, and `ppolyf_u_1k_6p0` where the model set asks for
  the 6 V variant next to 6 V devices (the October front end uses it). Do not use `ppolyf_u_2k` / `_3k`.
- **Voltage limit of the 6 V devices** (harness owner, `docs/GF180_PROCESS_OPTIONS.md`): the 5 V and 6 V transistors
  are one device, and at the shortest channel length it breaks down at 6 V. Do not use minimum length where a
  device can see the full supply.
- **References:** the Oguey-Aebischer reference is the primary bias generator, the bandgap the fallback; glue
  logic in the slot selects.
- **Migrate, do not reinvent:** keep the IHP topology and block structure wherever the 6 V devices allow; re-derive
  sizes, do not copy them blindly. Starting point for the shared unit cell (IHP `unit_r2`): PMOS pair `pfet_06v0`
  W 20 um, L 1 um, 2 fingers, split tails, 150 kOhm of `ppolyf_u_1k` between the sources. If you must depart from
  it, say so at the top of your summary, because the other pad and the replica bias use the same cell.
- **Method:** bottom-up, layout-driven, as in the IHP run. Schematics are brought to work roughly, then layout
  starts; it does not wait for full verification. Layout has two stages: specialists build **matching
  primitives** with good, possibly overdesigned, guard structures; an integration session per block combines them
  and simplifies where neighbours can share a guard ring, a tap, a well or a dummy (the owner calls this stretto).
  Primitives are parametric generators, so they start from provisional sizes and are regenerated when sizes change.
- **Tools:** KLayout is primary (layout by Python, DRC, layout-versus-schematic and extraction for cells of plain
  devices), Magic and netgen secondary (cross-checks; cells containing the pad library's silicide-blocked
  transistors; the harness flow). The session `g1-klayout-flow` publishes the commands in
  `docs/migration/g1-klayout-flow/FLOW.md`; until then use the PDK deck directly as in
  `sudelbuecher/logs/pad_esd_exploration/tools/klayout_drc_pads.sh` and `klayout_lvs_pad.sh` on `sudel_buecher`.
- **Conventions:** macros follow the GF180 project template `https://github.com/Belal-Elshinnawey/
  gf180mcu_chipalooza_analog_project` (clone anonymously, read only): folder layout per macro (`schematic/xschem`,
  `layout`, `netlist`, `testbenches`, `verification`, `final`), file names, and the names of its Makefile targets
  (`klayout-drc`, `klayout-lvs`, `klayout-pex`, `magic-drc`, `magic-lvs`, `magic-pex`). Its recipes show the working
  commands (for example KLayout layout-versus-schematic through `sak-lvs.sh -d -k`).
- **Glue and test logic come from the macro library** of the session `l1-logic-macros` (`macros/glue/`), which is
  built from the harness's own switch and level-shifter cells. Do not design logic cells of your own.
- **Device tables:** a schematic session pushes `docs/migration/<session>/DEVICES.md` as soon as its sizes are
  plausible, and again on every change: every device with type, W, L, fingers, current, and which devices must
  match which. The layout sessions build from these files.
- **Layout decides:** this is layout-driven design. Where a choice that works in the layout differs from the
  schematic (which fingers are replicas, how devices are split, where a capacitor fits), the layout wins and the
  schematic is back-annotated. If a specification limit cannot be met with the layout-driven choice, report it
  with the numbers and propose the changed limit; do not miss it silently.
- **Pads:** the circuits go into the gutted pads `gf180_cm_io__asig_in` / `_out` (`layout/klayout/custom_pads/`,
  `scripts/pad_gut/README.md`). Free area per pad about 70 x 138 um on Metal1 and Metal2 only; Metal3 to Metal5 are
  the supply rails. The resistor-and-diode block stays where it is. The output transistors of the pad are the
  output stage of the output pad and the clamps of the input pad.

## Working rules

- **Branches:** start from `migration`. Push only to the branch named in your task file and to your notes folder
  on `sudel_buecher` (below). Never push to `main`, `migration`, any other session's branch, or any other
  repository. Never force-push, never rebase a pushed branch.
- **Makefiles may be edited and created**, with the originals kept traceable in git: when you take a Makefile
  from the template or from another macro, commit the unchanged copy first and your changes in a second commit
  whose message says what changed. (An earlier version of these rules forbade editing Makefiles. That was a
  misreading: the October sessions could not write them only because the file bridge to the owner's computer
  refused Makefiles, `HANDOVER_gf180_migration.md` lines 117 and 172. The owner corrected it on 2026-12-01.)
- **Evidence:** every number in your summary names the command and the output file it comes from. Mark statements
  verified, inferred or unverified. Exit codes are not evidence; read the outputs. Never loosen a limit to make a
  check pass: report the failure.
- **Messages stand on their own:** name files with repository and branch once per message; no working labels the
  reader cannot resolve (`docs/PROPOSALS_FOR_CLAUDE_CLOUD_CONFIG.md`, P9).
- **When blocked or unsure:** make the assumption that keeps you moving, write it at the top of your summary, and
  carry on. Do not wait for an answer; nobody may be watching.
- **Simulation conventions:** models `sm141064.ngspice` of the installed PDK; the mismatch model ignores the
  multiplier `m`, so use fingers `nf`; model bins end at W 100 um per device. Corners: typical, ff, ss, sf, fs;
  resistor corners with them; temperatures -40, 27, 125 C; supplies 3.0, 3.3, 5.0, 5.5 V.
- **Environment:** tools and PDK are installed in the container (`/foss/pdks/gf180mcuD`, `PDK=gf180mcuD`). In the
  repository root run `source .designinit` before `make`.
- **First commands in every session** (two gaps of the environment, checked on 2026-12-01):
  `pip install --break-system-packages docopt-ng` (the PDK's KLayout layout-versus-schematic runner `run_lvs.py`,
  which `sak-lvs.sh -k` calls, needs the module `docopt`; with `docopt-ng` it starts) and `export USER=root` (the
  PDK's KLayout PCell library fails to load without `USER`). Present: `sak-drc.sh`, `sak-lvs.sh`, `sak-pex.sh`, `kpex`,
  `klayout`, `magic`, `netgen`, `xschem`, `ngspice`, `cace`. Missing: `gdsfill` (the template's fill targets) and
  `iverilog`; neither is needed before the harness stage.

## What you leave behind

1. On your branch: the design files, and `docs/migration/<your session name>/SUMMARY.md` with: assumptions made,
   a pass / fail table against the acceptance checks of your task file (command, output file, result), the three
   first criteria above, open problems, and the exact commands to rerun everything.
2. On `sudel_buecher`, only inside `sudelbuecher/logs/migration/<your session name>/`: `RUNLOG.md` (dated entries:
   what you did, what failed, what you changed) and the tool outputs you cite. Use a second worktree for that
   branch (`git worktree add ../sudel sudel_buecher`); never switch the main checkout to it. Before pushing: fetch,
   merge (no rebase), push; retry on rejection.
3. Your chat log: `sudelbuecher/chatlog/<date>_<model>_migration_<your session name>.md` on `sudel_buecher`, made
   with `sudelbuecher/chatlog/export_chatlog.py` from your transcript (`~/.claude/projects/*/*.jsonl`), plus one
   line for it in `sudelbuecher/chatlog/README.md`. Export it when you finish and whenever you have pushed a
   milestone.
4. Push early and often: after every milestone that passes a check. Work that is not pushed does not exist.

End every commit message with the attribution lines your session's instructions give you.
