---
name: gate-line-mos-primitives
description: Draw compact analog MOS layout primitives (current mirrors, sinks, cascodes, matched pairs, series long-L devices, switch groups) as gate lines — fingers turned so W runs along one shared poly line (gates connected by abutment), Metal1 S/D stubs wide enough for 2 to 4 vias, one Metal2 bus per net per channel, narrow strapped end dummies, small or odd-sized devices out of the array, series nodes as short local bridges, ties only where latch-up needs them. Use before drawing or reworking any transistor-level primitive in this project (gf180mcuD now, the same rules in other PDKs), and before reporting a primitive as done.
---

# Gate-line MOS primitives [generic + gf180mcuD]

Written 2026-12-09 (session l1-nmos-arrays) from the owner's corrections of the first NMOS primitives
(`docs/migration/l1-nmos-arrays/`), on the template of the IHP primitive skills of the predecessor project
`tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single`, branch `sudel_buecher`:
`sudelbuecher/sg13cmos5l_IOPadDiff2Single_build/agents/A3_oa_nmos_primitives/out/skill/` ("rotated-row MOS arrays")
and `.../A4_oa_pmos_primitives/out/skill/` ("compact MOS primitives"). Read those first when starting a new kind of
primitive: their `generic/rules.md` (rules 1-28, G1-G24), `generic/patterns.md` (score notation) and the porting tables
in their `generic/SKILL_draft.md` apply here unchanged unless a rule below says otherwise. The block-assembly skill
(level 2, placing primitives) is `.../bg_core_pd_2026-10-28/skill/generic/` there.

Process values, rule numbers and pitfalls of gf180mcuD: `gf180mcuD.md` (NMOS, `nfet_06v0`) and `pmos_gf180mcuD.md`
(PMOS, `pfet_06v0`, written by `l1-pmos-arrays`) next to this file.

## Lesson first: what the owner rejected (9 Dec), and the rule that prevents it

The first set of 21 cells passed KLayout / Magic DRC, LVS and a negative LVS test, was accepted by the coordinator
on reruns and XOR, and was then rejected by the owner as "completely premature". DRC / LVS clean is necessary, not
sufficient. Every item below came from looking at the pictures:

| owner's correction | rule | template |
| --- | --- | --- |
| "rotate transistors by 90 degrees, connect poly by abutment" (finger rows with vertical gates and gate heads) | R1 | A3 rule 1, A4 G9 |
| "widen drain and source connections to allow more than 1 via (3 or 4)" (one 0.26 um via per finger) | R2 | A3 rule 3, A4 G10 |
| "unnecessary duplication of center routes", "remove redundant horizontal metal2 lines" | R3 | A3 rule 2 |
| "move short transistors out of the array", "break up array of differently sized transistors" | R4 | A3 rule 8 (coda) |
| "reverse direction of one long transistor to shorten kpm connection" | R5 | A3 rule 20 (flip) |
| "get rid of unnecessarily wide poly gate connections" (short device's poly run up to the row's head) | R6 | A3 rule 6 |
| full-size dummies, DFLD dummies on no sheet | R7 | A3 rule 5, A4 G1 |
| "DOUBLE GUARD RING MAY BE EXCESSIVE" | R8 | A3 rule 4, A4 G5 |
| acceptance before the owner looked | R9 | — |

Second review, same day, of the reworked cells (the first rework had followed the list above literally and still
fell short):

| owner's correction | rule |
| --- | --- |
| "long vertical metal2 buses running full width are a nuisance"; l2 may move pins anywhere, also inside a primitive | R3, R10 |
| "extend the via strips ... to the full width of the metal1 source/drain contact line"; "full transistor array width drain contacts" | R2 |
| "one dummy at each side is quite enough", "the one with matching width"; "what's the point of the dummies in the middle of the array?" | R7 |
| "lining up transistors of different width in an array makes no sense" | R4 |
| "place vbpc transistors at the ends of the matched array, inside of the dummies" | R4 |
| "this not-so-primitive needs to be broken up into several primitives" (mirror + BN of another bias line) | R4, R14 |
| "Why the full sized dummy at the edge of a row? If it complements a diode connected single transistor, both should be in the middle" | R7 |
| questions on row counts and "special ESD transistors": write down why a layout has its shape (strip width, constraint) in the cell's docstring | R9 |

## Rules

R1. **Gate lines.** Turn every finger so that W runs along x and L across: each finger is one COMP island, and all
    islands of one gate net and one L sit side by side on ONE horizontal poly line (islands at the minimum COMP
    space; only field poly between them). The S terminals are the contact rows on one side of the line, the D terminals
    on the other. Gate contacts only at the two line ends. Several lines stack in y, alternating up / down so that
    facing sides share one channel. A device whose gate or L differs gets its own line, never a second poly comb.

R2. **Via strips over the full contact line.** The Metal1 stub from a contact row to its bus is as wide as the
    contact line, and lands with as many vias as fit (1 um islands 2, 1.5 um 3, 2 um 4, 40 um 77). Adjacent islands
    with the same net on the same side form ONE contact line (Metal1 bridged across the gaps) with ONE stub and via strip
    over the whole run: full transistor-array width where the pattern allows it, full single-transistor width where it
    does not (owner, 9 Dec: "Full transistor array width drain contacts, or, if DRCs don't allow it, full single
    transistor width drain contacts"; "extend the via strips ... to the full width of the metal1 source/drain contact
    line"). Gate connections too: 2 or 3 vias where there is room. Where stubs of facing lines cross in a shared
    channel, move the stub first and drop vias one at a time only if no position is clean; report every stub left
    below its maximum. (The first form of this rule, "3 or 4 vias", was too timid.)

R3. **One bus per net per channel; no duplicated routes.** Two facing line sides share ONE set of Metal2 buses
    (nets of the lower side only, then nets of both, then nets of the upper side only). A net with buses in two
    channels gets one Metal1 strap at the side, not a second full-width bus in the same channel. Prefer pure lines (one
    S net, one D net per side), as in the template's pattern P1, where the matching allows it: then the
    side needs one bus. A bus is only as long as its landings (from the first via strip to the last, plus a strap or
    the ring where the net goes there); never a full-width Metal2 line to the cell edges (owner, 9 Dec: "long ... metal2
    buses running full width are a nuisance"; R10).

R4. **Same-size transistors only in a matched array.** A device of another W, L or gate (switches, diodes of
    another bias line, cascode bias devices) goes out of the cell. The level-2 stage places it as a single
    transistor; list it in `BACKANNOTATION.md`. Never line up transistors of different width in one array (owner,
    9 Dec, on `oa_nsmall_slot` / `bg_nsmall_slot`: "makes no sense"). A cell that holds several unrelated groups (a
    "not-so-primitive", such as a mirror plus a diode of another bias line) is broken up into one primitive per
    matched group. A small device on the SAME gate net and L that belongs to the group (a cascode bias such as NBPC)
    sits at the ends of the matched array, just inside the dummies, symmetric (owner, 9 Dec), not after them.

R5. **Series devices: short internal node.** Two series devices on one gate go on one line, the second one turned
    (its S/D swapped), so that both terminals of the internal node are side by side on the same side of the line.
    One Metal1 bridge joins them: no bus, no pin, no strap.

R6. **Poly only as long as needed.** In finger rows (gate vertical) each segment's gate head sits just above its own
    COMP (`head_gap` 0.40 um), and Metal1 carries the gate up to the bus. Never run a short device's poly up to the
    head height of the tallest device in the row. Not to be confused with the gate contact strip at each end of a
    gate line: it runs along the full L next to the outer island, and that is wanted, also for long L (owner, 9 Dec,
    on `nmisc_d2s_pad` with L 50 um: "long gate contact strips are good in this case").

R7. **Dummies: one at each end, the one with matching width.** One end dummy per line end (owner: "one dummy at each
    side is quite enough"), same L, the line's gate, D = S = the bulk net, both terminals tied by ONE Metal1 plate over
    the island (no bus on the drain side for them). Width: the neighbouring transistor's for narrow units (<= 1.5 um:
    "the one with matching width", "narrow the dummy transistors to the vref transistor width"), 1 um for wide units.
    No dummies in the middle of an array: choose a pattern that fills the grid (owner: "what's the point of the dummies
    in the middle of the array?"). The one exception: a full-size dummy that completes a grid for a single odd device
    (the sinks' diode BN) sits next to it in the middle, for an approximate common centroid. Never add dummies that are
    on no sheet (DFLD); a sheet dummy that the layout does not need is removed from the sheet.

R8. **Ties.** One contact row (single-row guard ring, 0.38 um); a channel that carries only the bulk net between two
    lines becomes a P+ tap strip that the sources reach directly (LU.3 distance and the LU.7 tap-area guideline
    for large sinks). The template's stricter form — no ring, tie segments only where latch-up needs them — applies
    to cells built for abutment: those are drawn ringless and checked inside a P+ test ring (fixture).

R9. **Look before reporting.** Render every cell at legible scale, and check it against R1-R8 by eye. The questions
    to ask are: can a poly line be shared? Is any terminal on one via? Is any bus or route doubled? Does a small
    device widen the array? Is any poly or metal longer than its job? Then report DRC / LVS results, sizes before /
    after and the pictures, and say plainly that the owner has not reviewed them yet. A rerun, XOR or DRC by a
    coordinator is not acceptance of the layout style.

## Rules from the owner's PMOS review (9 Dec, relayed by `l1-pmos-arrays`; common to both polarities)

`l1-pmos-arrays` uses this skill as the common one (owner: "establish and share a common set of rules and skills");
its PMOS values and pitfalls go into `pmos_gf180mcuD.md` next to this file.

R10. **A pin is a label on the bus where the net already is.** No Metal2 pin lines that run from an internal bus or
     channel track to a cell edge ("the pins do not have to be on top"); the l2 stage connects to the bus and may
     remove interconnect stubs. Do not over-apply it: a line that is the net's own connection stays. In particular
     the Metal2 line inside the ring that joins abutted gate heads stays; only its continuation over the ring to a cell
     edge, there just to offer a pin, goes. Owner, after it had been replaced by poly: "no, the vertical metal2
     connection within the guard ring between two horizontal abutted gates is okay. DO NOT REPLACE WITH ONLY POLY."
     (`pmos_gf180mcuD.md`, pitfall 5.) The l2 stage is free to move pins anywhere, also into the primitive where it can
     route there (owner, 9 Dec).

R11. **Symmetry about a shared bias line.** Two devices that share a gate (a cascode pair on `vbpc`, `vpc_bg`) put
     that gate line in the vertical middle of the cell, and the two devices are mirror images under a flip about it.

R12. **Unrelated switches are not a primitive.** An array of switches that do not match each other is broken up;
     the l2 stage places them as single transistors (R4, stronger).

R13. **Fold long transistors.** A transistor much longer than the rest of the cell is split into islands on lines
     stacked vertically; a small transistor next to it moves out of the array. (An owner decision for one cell
     wins: `nfold_rb_slot` keeps F as one 40 um island, 8 Dec.)

R14. **Only what matches goes together, and no gap without a job.** Degenerated differential input pairs sit close
     together and match; input transistors and cascoded current sources are separate primitives; no empty channel
     that carries nothing (a 50 um resistor channel in a unit array: "makes absolutely no sense").

## Procedure

1. **Netlist to devices.** From the sheet (not from an older layout): D / G / S / B, W, L, nf per device. Mark which
   devices must match (one array) and which are switches / bias diodes (R4: out, or coda).
2. **Lines.** Group the matched devices by (gate, L): one line each. Choose finger W (keep the sheet's finger W
   where the model's narrow-width effect matters, e.g. BN of the output pad tree), the island order (common centroid
   along the line; across lines for a 2-D pattern), and each island's orientation (which net on which side; R5).
3. **Stack.** Alternate up / down so drain sides face drain sides and bulk-net source sides face each other
   (tap strip). Odd line counts leave one own channel: its nets get straps.
4. **Build** with the generator (below); read `info`: `vias_per_stub`, `stubs_reduced`, `straps`, `tap_strips`.
5. **Check**: KLayout DRC and LVS (PDK decks), Magic DRC, netgen LVS, a negative LVS test (one device's W changed
   must fail), latch-up (LU.3, LU.7: `scripts/l2_slot/lu_check.py` of `claude/l2-slot`). Ringless cells: DRC bare
   (only DF.14_MV may fire) and everything else inside the fixture.
6. **Pictures**: `render/<cell>_legible.png` etc.; review by R9.
7. **Document**: sizes before / after, pin changes, `BACKANNOTATION.md` rows (finger splits, island count, devices
   moved out, swapped S/D of series devices, dummy W).

## Generator (this project)

- `scripts/primitives/nmos/line_array.py` (`LineArray`): gate lines. Per line: `gate`, `l`, `islands`
  (`dev`, `w`, `s`, `d`), optional `local` (series nodes, R5), `lying`. `line_opts`: `share`, `tb`, `gap`,
  `ring_gap`, `orient`, `rotate` (90: cell turned, gate lines vertical), `nv_max` (none: full contact line),
  `runs` (same-net neighbours on one contact line), `gate_vias` (3), `trim` (buses only between their landings),
  `bus_order` (shared buses ordered for the least crossing), `split` (crossing stubs share the overlap),
  `dummy_strap` (default on), `taps`, `tap_rows`, `min_ext`, `open_margin`; spec `ring` (any side may be open),
  `ring_w` (0.84 = two contact rows where LU.7 needs it).
- `scripts/primitives/nmos/mos_array.py` (`MosArray`): finger rows (gate vertical) for the few cells still drawn
  that way; per-segment gate heads (R6).
- `scripts/primitives/nmos/nmos_arrays.py`: one spec function per cell (`*_line`), `RELAYOUT` / `REWORK` tables.
- `scripts/primitives/nmos/run_nmos.py <cell|all> [--out dir]`: build, all checks, negative test, renders.
  Environment: `export USER=root PDK=gf180mcuD PDKPATH=/foss/pdks/gf180mcuD`.

## Porting

Same as the template: fill the rule values of the new PDK (`gf180mcuD.md` shows which values each rule needs), run
one self-test cell (two lines, a shared channel, a tap strip, a strapped dummy, a local bridge) through the PDK's DRC
and LVS before the real cells.
