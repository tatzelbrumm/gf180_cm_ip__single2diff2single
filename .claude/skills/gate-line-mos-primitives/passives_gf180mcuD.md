# Passives companion to the gate-line skill [gf180mcuD: poly resistors, MOS capacitors, PNP]

Written 2026-12-09 by session `l1-passives` (branch `claude/l1-passives`) for the shared skill of `l1-nmos-arrays`
(`SKILL.md`, rules R1-R9) and `l1-pmos-arrays` (`pmos_gf180mcuD.md`, R10-R14), on the owner's word of 9 Dec: "establish
and share a common set of rules and skills to learn from each other". It records what building the passive primitives
taught (generators `scripts/primitives/passives/`, cells `macros/passives/`, notes `docs/migration/l1-passives/`).
The owner has not yet reviewed the passive cells by eye (R9); the lessons below come from the checks, the device
tables and the coordinator's rounds, and the last section lists what the MOS reviews mean for passives.

## Rules for passive primitives (P1-P10)

P1. **One unit, many copies.** Build every matched resistor from one unit stripe (same W, L, orientation, pitch) and
    make the ratios from stripe counts. When several resistors with arbitrary ratios share a unit (a bandgap: R1A, R1B,
    R0, RC, RVCM), search the unit length and the integer counts together: the absolute value is set by the unit
    length (continuous), so only the count ratios carry error. Prefer the set with the smallest ratio error that keeps
    the cell inside its height budget; report the drawn values against the schematic and back-annotate the segments.

P2. **Common centroid in one row, mirrored current.** Pair adjacent stripes of one unit (Metal1 U-turn at one end),
    split each unit's pairs into a left half that interleaves the units and a right half that mirrors it, odd pairs and
    single stripes in the centre. Then every unit's centroid is the row centre and the current direction is mirror
    symmetric too. Units in two separate arrays match only as well as two rows that far apart do: say so when a block
    splits a matched set.

P3. **Ends follow the stripe count.** An even stripe count ends on the edge it starts from; an odd count ends on the
    other edge. Choose which end of an odd chain lies where so that each net stays on one edge. Never draw metal over a
    resistor body to bring an end to the other side; if it must cross, use the 0.40 um gap between two stripes of the
    same unit (a 0.28 um Metal2 line, 0.06 um clear of both poly edges), and only if the block needs it (R10 makes this
    rare).

P4. **Dummies are drawn and contacted like the active stripes** (same heads, implants, markers), tied to the
    substrate net at both ends, and they are on the sheet. Their count is a schematic matter (owner, 8 Dec: dummy
    changes are schematic changes and wait for the owner's word).

P5. **Heads: where the checkers agree.** gf180mcuD's Magic DRC wants the contact row of a high-Rs poly head exactly
    0.32-0.54 um from the body (SAB + 0.22; `gf180mcuD-cifout.tech:861-884`); the PDK's own PCell puts it at 0.35-0.57
    um and fails Magic. The KLayout deck accepts both. Merge PPlus, SAB and the RESISTOR layer over the whole row
    (PP.2, SB.2, HRES.1 would otherwise fire between stripes); RES_MK per stripe, exactly the body (HRES.12a).

P6. **Head resistance has its own temperature coefficient.** In `sm141064.ngspice` the terminal region of
    `ppolyf_u_1k` is 85.45 ohm/sq over 1 um at each end with TC1 -7.92e-3 / K, the body 1000 ohm/sq with -0.94e-3 / K.
    Short unit stripes (6-8 um) put 2-3 % of the resistance into the heads and shift the chain's TC by about -0.15e-3
    / K against a long stripe. Where a reference must track the pads' resistors (the project's design principle), keep
    the unit long or have the schematic simulate the drawn segments.

P7. **MOS capacitor recognition.** `cap_nmos_06v0` (inversion, N+ S/D in the substrate) is extracted by the KLayout
    deck only with LVPWELL (204/0) drawn over its COMP: the deck takes LVPWELL as the second plate
    (`moscap_extraction.lvs:59`), and the PDK PCell draws it even outside DNWELL. Without it the device vanishes from
    the extracted netlist (no error, just a mismatch). `cap_nmos_06v0_b` (n-well) needs no LVPWELL. Both need
    MOS_CAP_MK (166/5) for KLayout; Magic recognises the n-well varactor without it.

P8. **The PNP is the PDK's fixed cell.** `pnp_05p00x05p00` comes as a GDS (8.28 um square: emitter, base ring,
    collector ring, DRC_BJT, LVS_BJT); copy it without its text labels and array it at the cell pitch + 0.40 um (PP.2).
    Its collector ring is already a substrate tap and its base ring an n-well tap: an outer ring adds nothing (owner's
    P3, 8 Dec). A 3 x 3 common centroid of 5 x 5 um emitters is 26.04 um square; 10 x 10 um emitters do not fit a
    33 um strip as 3 x 3.

P9. **Tap strip, not ring.** Passive cells carry one p+ tap strip on one edge (the substrate port, so the cell checks
    alone) and leave the other sides open, the boundary 0.3 um beyond the RESISTOR / N+ / n-well layers (owner's P1, 8
    Dec). Latch-up: resistor arrays have no diffusion (LU.3 / LU.4, DF.13_MV / DF.14_MV do not apply); an inversion
    MOS capacitor's N+ must lie within 15 um of a substrate tap (the strip covers a gate up to about 13 um tall); an
    n-well capacitor has no PCOMP in its well (LU.4 does not apply), but other n-wells of a different potential keep
    1.7 um (NW.2b_MV) and N+ outside wells 0.6 um (DF.16_MV).

P10. **A negative test must change something both tools see.** Deleting a recognition marker is not always enough:
     Magic finds the n-well varactor without MOS_CAP_MK and the PNP from either DRC_BJT or LVS_BJT. What works:
     resistor - delete one RES_MK; capacitor - shorten one gate (netgen compares `c_width` / `c_length` at 1 %); PNP -
     delete both markers of one device (`scripts/primitives/passives/negtest.py`). And read the netgen verdict
     exactly: "Top level cell failed pin matching." contains the word "match" and is a failure; only "Circuits match
     uniquely." / "... correctly." without "Property errors were found" is a pass. netgen merges series and parallel
     resistors and parallel capacitors, so a dummy or a series segment can hide in a merge: change an active device.

P11. **Resistor dummies can be thin floating poly, 0.7 um away** (owner, 13 Dec: narrower dummies where they save
     space). A dummy with RES_MK is a `ppolyf_u_1k` device and needs W >= 1 um (HRES.2). Without RES_MK, contacts and
     Metal1 it is plain Poly2: 0.2 um wide (PL.1_MV) is legal, and it needs no tie, so the tie bars beside the row go
     too. Spacing: the KLayout deck exempts poly under SAB from HRES.5, so 0.4 um passes there, but Magic's deck wants
     hi-R poly 0.7 um from any other poly ("HRES.6 + HRES.4", plus PRES/LRES.4 0.6 um) and flags 0.4 um. Use 0.7 um.
     The dummy then gives the outer stripe a poly edge at 0.7 um instead of 0.4 um: a weaker dummy, kept for space.
     The source netlist has no dummy devices; schematic sheets that list dummies must drop them.

## What the MOS reviews (R1-R14) mean for the passive cells (R2 and R10 applied 9 / 11 Dec)

- **R2, two to four vias.** Applied in the generator (owner, 9 Dec: "use more than 1 via where space allows"): every
  channel-track and pin connection of the resistor arrays (`rstripes.py`) is a pair of Via1 side by side along the
  track, centres 0.26 um either side of the stripe centre, on a 0.90 x 0.30 um Metal1 and Metal2 pad (inside the
  1.40 um stripe pitch; a 0.38 um tall pad breaks M2.2a to the next track and M1.2a above the heads). The
  capacitors and `pnp8` already had via rows. The `--ab` crossing via (superseded) is single.
- **R10, no pin lines.** Applied to `deg_r6_ab` / `deg_r4_ab` (owner, 9 Dec): the b lines down the stripe gaps are gone,
  a and b pins are both on the top edge and the routing is left to l2. Applied to `pnp8` (owner, 11 Dec): the
  `ea` line to the bottom edge is gone, `ea` is a label on a 2.4 um Metal2 pad (4 x 4 Via1) on the centre emitter.
- **R14, no gap without a job.** The owner called a resistor channel inside a PMOS unit array "makes absolutely no
  sense". The degeneration resistors are a primitive of their own; the block places them next to the input pairs,
  not in an empty channel of the PMOS array.

## gf180mcuD values used

| Item | Value | Source |
| --- | --- | --- |
| `ppolyf_u_1k` width / space | 1.00 / 0.40 um | HRES.2 / HRES.3 |
| head Poly2 beyond body; PPlus beyond head | 0.64 / 0.18 um | PDK PCell `draw_ppolyf_u_high_Rs_res` |
| RESISTOR over Poly2; RESISTOR to COMP | 0.40 / 0.30 um | HRES.4 / HRES.6 |
| SAB over Poly2 (width); PPlus over SAB | 0.28 / exactly 0.10 um | HRES.9 / HRES.10 |
| 1k model | 1000 ohm/sq, dW 0.0148 um/side, heads 85.45 ohm/sq | `sm141064.ngspice:38844` |
| 150 kOhm in four stripes | 1 x 36.3 um each (device tables) | `deg_r.py` |
| MOS cap S/D strip between two gates | 0.52 um (contact 0.22 + 2 x 0.15) | CO.7 |
| n-well spacing, different potential | 1.7 um | NW.2b_MV |
| PNP cell pitch | 8.28 + 0.40 um | PP.2 |
