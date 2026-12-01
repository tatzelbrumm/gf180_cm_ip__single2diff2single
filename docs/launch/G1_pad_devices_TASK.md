# Task G1-pad-devices: the gutted pads as schematic devices, with layout-versus-schematic

Session name `g1-pad-devices`. Branch `claude/g1-pad-devices`. Read `docs/launch/COMMON_RULES.md` first.

**Goal:** make the two gutted pads usable in schematics and checkable against them, and tell the layout sessions
exactly what room and which layers they have.

**Inputs:** `scripts/pad_gut/` (script, README), `layout/klayout/custom_pads/` (the gutted GDS and their reports with
the 17 open stubs each: `ng0`..`ng7`, `pg0`..`pg7`, `ana`), `scripts/pcells/`, `docs/PAD_STRUCTURES.md` sections 3 to 6
and 16, and the pad library in the PDK: `$PDK_ROOT/gf180mcuD/libs.ref/gf180mcu_ocd_io/` (`spice`, `mag`, `gds`, `lef`).

**Deliver** in a new macro folder `macros/gf180_cm_io/`:

1. **Netlists and symbols.** A SPICE subcircuit and an xschem symbol for what each gutted pad contains: the output
   transistors with their gate groups as pins (which fingers and how much width each of `ng0`..`ng7` and
   `pg0`..`pg7` controls), the four resistors and the diodes of the resistor-and-diode block with the node `ana`,
   the supply pins `DVDD DVSS VDD VSS` and `PAD`. Take the devices from the PDK's pad netlist
   (`io_out`, `io_out_24`, and the resistor and diode lines of `gf180mcu_ocd_io__in_c` and `__bi_24t`).
2. **Layout-versus-schematic of the gutted pads with Magic and netgen** (the harness's tools): read each gutted GDS
   into Magic, extract, compare with the subcircuit of item 1. The PDK's KLayout LVS deck does not handle these
   pads; do not spend time on it.
3. **Replica legs (decided by the owner, 2026-12-01): inside the block.** The PCell `esd_outdrv` in
   `scripts/pcells/` (README section "Replica legs") produces the output block with chosen legs taken off the pad
   and, by default, diode-connected through their own gates. Place such a variant into the gutted output pad in
   place of the PDK block (same origin), choose the legs so that the replica terminals come out on gate stubs
   that are not shared with output fingers (the base cell ties some PMOS gates into groups), relabel those stubs
   (`nrep`, `prep`), and give the schematic subcircuit of item 1 the same split. This is layout-driven: if another
   choice of legs, or no diode connection, suits the layout better, change the cell and say so; the output pad
   session follows the layout.
4. **Room and layers.** A drawing (PNG) and a table of the free zone of each pad in pad coordinates: usable
   rectangles on COMP / Poly2 / Metal1 / Metal2, where the supply rails on Metal3 can be tapped for `DVDD`, `DVSS`
   (and `VDD`, `VSS`), where the core-side pins must reach the pad edge, and the positions of the 17 stubs.
5. **Harness views.** `mag`, `lef`, `spice` and `verilog` views of the two gutted pads with the pin lists of
   `docs/MIGRATION_ASSESSMENT_AND_PLAN.md` section 3 (input: `outp outn vcm vref iref en_3v3 en_3v3_b`; output:
   `vinp vinn vref iref en_3v3 en_3v3_b`), in the form the harness fork expects (`custom_pads/README.md` on branch
   `custom_padframe` of `https://github.com/tatzelbrumm/gf180mcu_ocd_chipalooza`, read only). The views live in
   this repository; nothing is pushed to the fork.

**Acceptance:** netgen reports a match for both gutted pads against item 1 (its output file filed and cited);
item 4's table agrees with the gut reports; KLayout DRC of anything you draw shows no rule beyond the die coverage
rules.

**Order:** items 1 and 4 first and pushed within three hours, because three other sessions wait for them.
