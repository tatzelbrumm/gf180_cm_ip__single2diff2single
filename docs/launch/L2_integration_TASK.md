# Task L2: block integration by stretto (one session per block)

Session names and branches: `l2-input-pad` (`claude/l2-input-pad`), `l2-output-pad` (`claude/l2-output-pad`), `l2-slot`
(`claude/l2-slot`). Your first message says which one you are. Read `docs/launch/COMMON_RULES.md` first.

**Goal:** the layout of one block from the primitives of the L1 sessions, simplified where neighbours allow it,
routed, checked, and matched to its schematic.

**Inputs:** the block's schematic and device table (`macros/…`, `docs/migration/g2-*/DEVICES.md`), the primitive
generators (`scripts/primitives/`, `docs/migration/l1-*/PRIMITIVES.md`), for the pads the gutted pad and its room map
(`layout/klayout/custom_pads/`, `docs/migration/g1-pad-devices/`), the flow (`docs/migration/g1-klayout-flow/FLOW.md`).

**For `l2-slot`:** the references, the distribution, the replica bias, and the control logic and switches where they
fit, go under the `papst_text` art, box (232.0,
187.7) to (687.25, 225.05) um in `slot_16`, without Metal4 and Metal5, if possible without Metal3 (common rules,
section 2, "Slot layout under the art"). Capacitors in the metal stack, if any, sit outside the box.
Floorplan inside that strip; check with the art cells merged in (start from `final/gds/slot_16.gds` of
`https://github.com/tatzelbrumm/gf180_cm_slot16`) that DRC stays clean and that nothing of the circuits lies on Metal4 or
Metal5 in the box. **You draw the Metal4 shield** over the circuits in the box (common rules, section 2): tied to
the ground of the circuits below (state which slot ground and why), within the Metal4 width and density rules,
slotted if needed, with no via up to the art's Metal5 (the art stays floating). What does not fit may sit elsewhere in the slot, never inside `aloisius_art`.

**Method:**

1. Floorplan from the primitives' outlines; signal flow short, matched groups together, the pad's kept blocks and
   stubs as fixed points.
2. **Stretto:** where two primitives meet, let their boundary structures overlap instead of standing side by side:
   one shared guard ring segment instead of two, one shared row of taps, merged wells of the same potential,
   dummies that serve both neighbours. Do this only where the potentials agree and matching is not disturbed, and
   list every merge with the area it saved.
3. Routing on the allowed layers; supply taps to the rails at the positions of the room map.
4. Where the layout forces a change (a size, a split, a replica choice), make it, and write it into
   `docs/migration/<session>/BACKANNOTATION.md` for the schematic session.

**Acceptance:** DRC with the PDK deck shows nothing beyond the die coverage rules; layout-versus-schematic matches
(Magic and netgen for the pads, because of the pad library's devices); extraction done and the block's test deck
run on the extracted netlist at the typical corner, results in the summary; for the pads, the contacts of the
kept ESD blocks are on the same nets as in the gutted pad (the check of `scripts/pad_gut/gut_pad.py`).

**If the block does not fit:** say so with the numbers as soon as you know, and propose what moves or shrinks.

## Finalizing the layouts (owner, 2026-12-02 01:58 UTC; for the next round, no action before then)

- **Folders, per macro:** the hierarchical layout (primitives as subcells, the editing source) goes into
  `macros/<macro>/layout/klayout/`; only the finalized layout, exported once it matches the finalized schematic, goes
  into `macros/<macro>/layout/gds/` (what every Makefile target and the harness read). Template: the IHP repository
  `tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single`, branch `claude/c4-replica-bias`, `macros/*/layout/klayout/` and
  `layout/gds/`; there the pads have no `layout/gds/` yet: here they get one.
- **Wide pads: the area enclosed by the `5LM_METAL_RAIL` structure** of the gutted pad is widened to the full pad
  width (155 um for absorb=4,4); the rail itself stays as narrow as it is, and the height stays the same (owner,
  03:20). The pad cell is then 155 um wide. Do this when finalizing the pad layout; check DRC, the rail
  extraction (one net per supply) and the harness's edge/abutment checks afterwards.
- **Stretto / compaction pass** before finalizing (task method item 2): list each merge with the area saved. Its goal
  for the pads (owner, 03:25): **narrow the wide pads back towards 75 um**, i.e. fewer absorbed filler stripes than
  4 per side; report after the pass how many stripes per side the compacted pad needs.
- **Back-annotation to the building-block schematics:** every layout-forced change (finger split, series device,
  merged dummy, size) goes into BACKANNOTATION.md at once and is taken by the schematic session into the xschem sheet of
  that building block (`macros/<macro>/schematic/xschem/<block>.sch`), not only into the netlist.
