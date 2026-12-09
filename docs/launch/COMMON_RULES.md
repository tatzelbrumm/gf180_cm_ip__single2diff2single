# Rules common to all sessions of the gf180mcuD migration

Read this file completely, then your own task file in this folder, then `CLAUDE.md` in the repository root. This
file and your task file are the binding state. Where an older document in the repository disagrees with them,
including `docs/MIGRATION_ASSESSMENT_AND_PLAN.md` (background and history of the decisions), these two win.

## 1. The project

`tatzelbrumm/gf180_cm_ip__single2diff2single` ports an analog design from IHP sg13cmos5l to GlobalFoundries
gf180mcuD: a single-ended-to-differential input pad (gain 2) and a differential-to-single-ended output pad (gain
1/2), built into custom I/O pad cells, with reference and replica bias circuits in the project slot (slot 16 of the
Chipalooza #3 chip). The IHP original is finished and taped out. Its sources are public; clone them anonymously,
read only: `https://github.com/tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single` (final design on branch
`claude/c4-replica-bias`) and `https://github.com/tatzelbrumm/sg13cmos5l_cm_slot7` (the delivered slot).

**A layout is due on 4 December 2026.** Results that are usable today beat results that are perfect on the 5th.

## 2. Decisions of the owner

**What is built**

- **Devices:** the pad circuits use the 6 V transistors `nfet_06v0`, `pfet_06v0`, and the pad's own
  `nfet_06v0_dss`, `pfet_06v0_dss`. References, replica bias and anything that must match the pads use the same
  devices. The 5 V and 6 V transistors are one device that breaks down at 6 V at the shortest channel length: no
  minimum length where a device can see the full supply.
- **Supply:** the pad ring (`DVDD` / `DVSS` in the pad library) is nominally 5 V and may in practice be run at
  3.3 V. Design range 3.0 to 5.5 V. State every voltage range per supply (3.3 V and 5.0 V). Logic towards the
  harness is at 3.3 V levels.
- **Process features:** no MIM capacitors, no deep n-well, no trim bits. Capacitors are MOS capacitors
  (`cap_nmos_06v0`, `cap_pmos_06v0` and their `_b` variants). The high-ohmic poly resistor is the 1 kOhm/sq one:
  `ppolyf_u_1k`, or `ppolyf_u_1k_6p0` where the model set asks for the 6 V variant. Not `ppolyf_u_2k` / `_3k` (the
  October schematics use `_3k`; replace it).
- **References:** the Oguey-Aebischer reference is the primary bias generator, the bandgap the fallback; logic in
  the slot selects.
- **Pads:** the circuits go into the gutted pads `gf180_cm_io__asig_in` / `_out` (`layout/klayout/custom_pads/`,
  `scripts/pad_gut/README.md`). Free area per pad about 70 x 138 um on Metal1 and Metal2 only; Metal3 to Metal5 are
  the supply rails. The resistor-and-diode block stays where it is unless a layout session must move it. The pad's
  output transistors are the output stage of the output pad and the clamps of the input pad; the class-AB replicas
  are legs of that block (`scripts/pcells/README.md`, "Replica legs").
- **Wide pads (coordinator's decision, 2026-12-01 22:20 UTC, delegated by the owner):** the pad circuits do not fit
  the 75 um gutted pads (measured 12805 / 13910 um2 against about 8000 free). Instead of moving amplifier parts into
  the slot, each custom pad is **widened into the pad-frame filler run beside it** (study:
  `docs/migration/padframe-fillers/REPORT.md` on `claude/padframe-fillers`): the bond pad stays in place, the supply
  rails continue through the added width, no other pad moves. The amplifiers stay **whole in the pads**, the core-side
  pin lists stay as they are, and nothing of the pads moves into the slot (the `d2s_frontend` / `s2d_core` split of
  the integration sessions is dropped). The number of absorbed filler cells is a **parameter per pad**, and only as
  many as needed are taken (owner). **The widening is symmetric** around the pad (the same number of fillers on both
  sides, the bond pad stays centred) and **some fillers stay between neighbouring pads** (owner, 22:25). The harness change lives on a branch of the owner's fork and needs the
  harness maintainer's acceptance; until he accepts it, the 75 um gutted pads remain the fallback (protected pad
  without amplifier, `COORDINATOR_TASK.md` section 4).
  **Metal3 crossings in wide pads (coordinator, 22:58):** signals between the two extension strips may cross the
  pad on Metal3 **inside the gaps between the rail bands**, at DRC spacing from the bands, never touching a band and
  never reaching the cell's outer edges (abutment). Prefer low-impedance nets (bias, enables, supplies of the
  circuit); a high-impedance signal node crosses only if the integration session states its added capacitance to
  the rails and the schematic session checks it.
- **Slot layout under the art (owner, 2026-12-01):** every slot circuit that can go under the art goes there: the
  current references (Oguey-Aebischer, bandgap), the current distribution, the replica bias (`vcm`, `vref`), and the
  control logic and switches where they fit. Those circuits use **no Metal4 and no Metal5, and if possible no
  Metal3**. The only exception are capacitors built in the metal stack, should any be used: they may use the upper
  metals and sit outside the art's box. The circuits fit together **under the `papst_text` art ("WIR SIND
  PAPST")** of the slot layout in `https://github.com/tatzelbrumm/gf180_cm_slot16` (`final/gds/slot_16.gds`, commit
  `0033b25`, read only). Its box in `slot_16` coordinates is (232.0, 187.7) to (687.25, 225.05) um: 455.25 x 37.35 um,
  about 17000 um2. The art is Metal5 only, with `PMNDMY` (152/5) over the box and two `NDMY` (111/5) tiles, x 232.0 to
  492.275 um and 512.325 to 687.25 um, that keep the harness fill out. Metal5 inside that box belongs to the art,
  and **Metal4 inside that box is a shield** between the art and the circuits below (owner, 2026-12-01): a Metal4
  structure over the circuits, tied to the ground of those circuits, drawn by the integration session `l2-slot`
  within the Metal4 width and density rules (slotted if a solid plane violates them). Both are hard limits. Both art cells stay in `slot_16` unchanged and at their positions; the other one,
  `aloisius_art` at (70.0, 103.2) to (207.3, 310.0) um, occupies COMP and Metal1 to Metal5: nothing goes there.
- **Glue and test logic** come from the macro library `macros/glue/` of the session `l1-logic-macros`, built from
  the harness's own switch and level-shifter cells. Do not design logic cells. Which options and test modes ship
  is decided by the owner near the end; keep mode inputs easy to reassign or tie off.

**How it is judged**

- **First criteria, in this order:** (1) headroom at 3.0 V; (2) the voltage every device sees at 5.5 V
  (gate-source, gate-drain, drain-source); (3) what the pad pin does to the circuit when it is driven outside the
  rails or the ring is unpowered. Report these three before any other result.
- **The design principle, a main goal of the project:** the references are not trimmed or designed to an absolute
  value. Their variation over process, temperature and supply is meant to **match** the variation of the pad
  circuits they bias, so that the pads' overall behaviour holds (gain, bandwidth, usable swing, stability,
  quiescent current). Therefore: reference and pads use the same devices and the same resistor; corners are always
  applied jointly to reference and pads; limits apply to the pads' behaviour, never to a reference current by
  itself. Every block that consumes `iref` reports its key quantities over the joint corners twice: with `iref`
  varying with its own devices, and with a constant ideal 5 uA. That comparison is the proof of concept.
- **Specification:** the IHP limits, with voltage ranges re-derived per supply (`docs/SPEC.md` once the session
  `g1-test-decks` has written it; until then the limits in your task file).

**How the work is done**

- **Migrate, do not reinvent:** keep the IHP topology and block structure wherever the 6 V devices allow; re-derive
  sizes. Shared unit cell (IHP `unit_r2`), starting point: PMOS pair `pfet_06v0` W 20 um, L 1 um, 2 fingers, split
  tails, 150 kOhm of `ppolyf_u_1k` between the sources. Both pads and the replica bias use the same cell; if you
  must depart from it, say so at the top of your summary.
  **Coordinator's decision, 2026-12-01 17:12 UTC (area):** the tails of the shared unit cell are **L 4 um** in both
  pads and the replica bias (the October and v2 schematics had L 6 um). Reason: the first layouts
  (`pmos_unit_array6` 52.3 x 116.8 um, `pmos_unit_array4` 38.4 x 132.8 um, on `migration`) do not fit the pads' free
  zones (`macros/gf180_cm_io/docs/ROOM_AND_LAYERS.md`: D0 70 x 54.75, D1 70 x 35, D2 / D3 17.75 x 47.25 um), and
  `g2-input-pad` names L 4 um as its first cut (0.03 V less input window at 3.0 V, about 0.5 mV more offset sigma).
  A pad session that loses a limit by it reports the numbers; it is then reconsidered.
- **Bottom-up and layout-driven,** as in the IHP run. Schematics are brought to work roughly, then layout starts;
  it does not wait for full verification. Layout has two stages: specialists build **matching primitives** with
  good, possibly overdesigned, guard structures; one integration session per block combines them and lets
  neighbours share guard rings, taps, wells and dummies where potentials agree (the owner calls this stretto).
  Primitives are parametric generators: they start from provisional sizes and are regenerated when sizes change.
- **Device tables:** a schematic session pushes `docs/migration/<session>/DEVICES.md` as soon as its sizes are
  plausible, and again on every change: every device with type, W, L, fingers, current, and which devices must
  match which. The layout sessions build from these files.
- **Layout decides:** where a choice that works in the layout differs from the schematic (which legs are replicas,
  how devices are split, where a capacitor fits), the layout wins and the schematic is back-annotated. If a limit
  cannot be met with the layout-driven choice, report it with the numbers and propose the changed limit.
- **Low interconnect layers (owner, 2026-12-01; a guideline, not a fixed rule):** in agentic bottom-up layout the
  low-level layout sessions (primitives, macros) stay on low interconnect layers, Metal1 and Metal2, and leave the
  upper metals to integration, supply and the harness. Depart from it where a cell cannot reasonably be done
  otherwise, and say so with the reason in your summary. Hard limits are only the physical ones: Metal3 to Metal5
  are the supply rails in the pads; under the `papst_text` art, Metal5 is the art and Metal4 its shield.
- **Tools:** KLayout is primary (layout by Python, DRC, layout-versus-schematic and extraction for cells of plain
  devices); Magic and netgen are secondary (cross-checks; any cell that contains the pad library's
  silicide-blocked transistors or diodes, where the KLayout comparison is known to fail; the harness flow). The
  commands are in `docs/migration/g1-klayout-flow/FLOW.md` once the session `g1-klayout-flow` has pushed it; until
  then use the recipes of the template's Makefile (next point).
- **Dualgate in every subcell (found by `l1-pmos-arrays`, 2026-12-01):** Magic extracts each cell on its own, so a
  subcell that holds 6 V devices but not its own `Dualgate` shape is extracted as `pfet_03v3` / `nfet_03v3`, while
  KLayout (flat) still matches. Give every cell with 6 V devices its own `Dualgate` over them, or write primitives
  flat, and run the Magic/netgen check on hierarchical layouts.
- **Conventions:** macros follow the GF180 project template
  `https://github.com/Belal-Elshinnawey/gf180mcu_chipalooza_analog_project` (clone anonymously, read only): folder
  layout per macro (`schematic/xschem`, `layout`, `netlist`, `testbenches`, `verification`, `final`), file names, and
  the Makefile targets `klayout-drc`, `klayout-lvs`, `klayout-pex`, `magic-drc`, `magic-lvs`, `magic-pex`.

- **Level shifters (owner, 2 Dec 12:30 UTC):** the digital glue logic does not use IHP-style emergency level
  shifters (`ls_up_fs`). It uses the infrastructure's level shifters (Tim's `level_shift_5v`, the PDK's
  `gf180mcu_ocd_io` `lvlshift_up`), characterized in `macros/glue/`. The coordinator's exception of 1 Dec for
  `ls_up_fs` is withdrawn.

- **Change of course (owner, 2 Dec 15:30 UTC): standard pad geometry, no harness changes.** The wide pads
  (absorb=4,4, 155 um) and every change to Tim's harness (`parse_config.py`, extraction scripts) are abandoned;
  the state is saved on branch `claude/archive-wide-pads-20261202` (and the session branches). The pads keep
  the standard 75 x 350 um geometry: the gutted pads `gf180_cm_io__asig_in` / `_out` (protection structures
  removed). Put into each pad what fits; move the rest into the slot. No new branches or changes on the
  harness fork.

- **Drawn schematics are the source (owner, 2 Dec 19:30 UTC).** The drawn xschem sheets of the slot and the pads
  (merged on migration) may be hand-edited by the owner; no session reruns a sheet generator over them. For the
  slot the schematic is master: the layout follows it.

## 3. Working rules

- **Branches:** start from `migration`. Push only to the branch named in your task file and to your notes folder
  on `sudel_buecher` (section 4). Never push to `main`, to `migration` (only the coordinator does), to another
  session's branch, or to any other repository. Never force-push, never rebase a pushed branch. To pick up what
  others have delivered, merge `migration` into your branch.
- **Makefiles** may be edited and created. When you take one from the template or from another macro, commit the
  unchanged copy first and your changes in a second commit that says what changed.
- **Evidence:** every number in your summary names the command and the output file it comes from. Mark statements
  verified, inferred or unverified. Exit codes are not evidence; read the outputs. Never loosen a limit to make a
  check pass: report the failure.
- **Messages stand on their own:** name files with repository and branch once per message; no working labels the
  reader cannot resolve.
- **When blocked or unsure:** make the assumption that keeps you moving, write it at the top of your summary, and
  carry on. Do not wait for an answer; nobody may be watching.
- **Simulation:** models `sm141064.ngspice` of the installed PDK. The mismatch model ignores the multiplier `m`:
  use fingers `nf`. Model bins end at W 100 um per device. Corners: typical, ff, ss, sf, fs, with the resistor
  corners; temperatures -40, 27, 125 C; supplies 3.0, 3.3, 5.0, 5.5 V.
- **Broken container setup (2026-12-01):** if `/foss/setup.log` shows `SRC_APT_FAILED`, `MAGIC_FAILED` or
  `NETGEN_FAILED`, or has no `APT_OK` (archive.ubuntu.com answered 503 during setup), then KLayout, Tcl/Tk, the
  right Magic and netgen and CACE are missing. Run `bash scripts/env/repair_setup.sh` (from `migration`; about one
  minute, log `/foss/repair.log`) before anything else; it ends by printing the tool versions (KLayout 0.30.12,
  Magic 8.3.706, netgen 1.5.332, CACE 2.11.0) and `magic+PDK tech: ok`. Results obtained without the real tools
  (for example DRC rules re-implemented in Python) do not count as acceptance; rerun them with the PDK decks.
- **Environment:** tools and PDK are installed (`/foss/pdks/gf180mcuD`, `PDK=gf180mcuD`); in the repository root
  run `source .designinit` before `make`. **First commands in every session:**
  `pip install --break-system-packages docopt-ng` (the PDK's KLayout layout-versus-schematic runner needs the
  module `docopt`) and `export USER=root` (the PDK's KLayout PCell library needs `USER`). Not installed: `gdsfill`,
  `iverilog`.

## 4. What you leave behind

1. On your branch: the design files, and `docs/migration/<your session name>/SUMMARY.md`: assumptions made; a
   pass / fail table against the acceptance checks of your task file (command, output file, result); the three
   first criteria; open problems; the exact commands to rerun everything.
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
