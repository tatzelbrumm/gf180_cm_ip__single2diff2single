# Feasibility: the wide pads' circuits in slot_16, stock 75 um pads (l2-slot, 2026-12-02 ~15:00 UTC)

Coordinator's request (owner, 2 Dec ~16:00 UTC): if space allows, the two wide pads' circuits move into the slot; the
pads become standard 75 um pads (likely the PDK's `gf180mcu_ocd_io__asig_5p0`, to be confirmed), each connected to
the slot by its pad net only (`s16_an[0]`, `s16_an[1]`). Feasibility only, no layout change. Inputs: branch
`claude/archive-wide-pads-20261202` (`macros/gf180mcu_IOPadSingle2Diff/layout/klayout/`,
`macros/gf180mcu_IOPadDiff2Single/layout/klayout/`), the PDK's `gf180mcu_ocd_io.lef`, this slot as on `migration`
(free-area map `FREE_AREA.md`, regions O1..O40). [V] verified from the files, [I] inferred, [U] unverified.

## 1. What would move

| block | from | outline as drawn (um) | devices (COMP + poly, um2) | ports |
| --- | --- | --- | --- | --- |
| input amplifier (`IOPadSingle2Diff`, everything but the pad cell) | top level of `gf180mcu_IOPadSingle2Diff.gds` | 153.4 x 282.2 = 43 300 (one connected cluster) | 8 221 | `DVDD DVSS VDD VSS pad outp outn vcm vref iref en_3v3 en_3v3_b` |
| output amplifier (`IOPadDiff2Single`, idem) | top level of `gf180mcu_IOPadDiff2Single.gds` | 153.2 x 282.7 = 43 300 (one cluster) | 8 263 | `DVDD DVSS VDD VSS pad vinp vinn vref iref en_3v3 en_3v3_b` |
| output stage of the output pad | inside the gutted pad cell: `comp018green_out_paddrv_24T` (8 NMOS x 37 um, 12 PMOS x 60 um, `*_06v0_dss`) | 72 x 144 = 10 400 | 8 376 | gates `ng0..7`, `pg0..7`, pad, rails |

[V] for sizes and areas (`klayout` on the archived GDS, script in the run log). The output pad's class-AB output stage
is the pad's driver block (`scripts/pad_gut/README.md` on migration); a stock `asig_5p0` pad has no such block, so the
output stage moves too, redrawn with `nfet_06v0` / `pfet_06v0` (no `_dss` needed behind the pad's own ESD) [I]. The
input pad's driver block is only a clamp there; the stock pad's protection replaces it [I]. The resistor-and-diode
block (`comp018green_esd_cdm`) stays in the pad (the stock pad has its own) [I].

## 2. Where the pad nets enter the slot

Stock `gf180mcu_ocd_io__asig_5p0` (75 x 350 um): `ASIG5V` reaches the core edge as **8 Metal2 strips, 2.54 um wide
each (20.3 um in total)**, at pad x 15.34 .. 59.66 [V: LEF]. With the slot positions of the 75 um pads (y = 332.355 - x
for `s16_an[0]`, 162.355 - x for `s16_an[1]`, `FREE_AREA.md` section 1) [I: same frame positions]:

| pad net | strips at the west edge, slot y (um) |
| --- | --- |
| `s16_an[0]` (input pad) | 272.70 .. 317.02 (eight strips, e.g. 314.48..317.02, ..., 272.70..275.24) |
| `s16_an[1]` (output pad) | 102.70 .. 147.02 (102.70..105.24, ..., 144.48..147.02) |

The wrapper then has 2 analog pins instead of 13 (the harness makes them for stock pads, no harness change) [I].

## 3. Placement

**As drawn (153 x 282 um blocks): only one fits near the west side.** Rotated by 90 deg (282 x 153), the input
amplifier fits O1 above the art box: x 232.5..514.7, y 259.1..412.5. The output amplifier then fits nowhere within
500 um of `s16_an[1]`: the only other region of at least 153 um in both directions is the east half (x 698..1268,
y 255..412) after moving my `vdd_5v0` Metal5 strap (y 255..262), 850 um from its pad net. Below `aloisius_art` the
slot has at most 92 um (y 11..103) even with the control row compacted; between `aloisius_art` and `s16_bg` at most
241 x 176 um. [V: FREE_AREA rectangles]

**Redrawn compactly (recommended): both fit next to their own pins.** At about 50 % device density the input
amplifier needs about 16 500 um2, the output amplifier about 16 500 um2 plus its output stage (about 10 400 um2 as in
the pad, less with plain 6 V devices) [I]:

| block | place (um) | free there (um2) | pad net: entry to block |
| --- | --- | --- | --- |
| input amplifier | O5 x 10..232, y 312..412, with O16 x 9.5..68, y 259.5..312 | 22 361 + 3 071 | 0 .. 45 um (the entry 272.7..317 lies along O16 / O5's corner) |
| output stage | below `aloisius_art` at the entry: x 6..150, y 20..100 (`s16_ctrl`'s switches and `en_3v3` drivers stay at x 12..200, y 51..58; the rest of the row moves east of x 700) | 6 468 (O10) + 5 288 (O11) + the compacted row's room, ~17 500 in x 8..208, y 11..99 | 0 .. 40 um |
| output amplifier (rest) | O9 x 16..68.5, y 128.5..253 and the band below `aloisius_art` | 6 536 + the band | 10 .. 60 um |

Free area left: about 389 000 - 16 500 - 27 000 = 345 000 um2 outside the art box, almost all of it east of x 232
(O1, O2..O4, O7) [I]. Under the art box nothing changes (3 710 um2).

## 4. Route lengths (Manhattan, around `aloisius_art`, compact placement) [I]

| net | from | to | length (um) |
| --- | --- | --- | --- |
| input pad net `s16_an[0]` | west edge, y 272.7..317 | input amplifier (O5 / O16) | < 45 |
| output pad net `s16_an[1]` (28 mA) | west edge, y 102.7..147 | output stage (x 6..150, y 20..100) | < 50 |
| `iref` of the input amplifier (`iout1`) | `s16_core` port, slot (573.25, 187.7) | O5 corner (232, 312) | ~ 480 (down the gap x 208..230 between `aloisius_art` and the art box, then along y ~185) |
| `iref` of the output amplifier (`iout2`) | `s16_core` port (576.75, 187.7) | (150, 100) | ~ 520 (east along y ~100, up beside `s16_bg`) |
| `vcm` / `vref` (input amplifier) | replica outputs at the caps (330, 178) / (291, 178) or the pad nets `vcm` / `vref` (RB, control row) | O5 | ~ 240 / ~ 200 |
| `vref` (output amplifier) | (291, 178) | O9 / the band | ~ 250 |
| `outp`, `outn` (input) / `vinp`, `vinn` (output) | control row's switches, x 24..190, y 51..56 | O5 / O9 and the band | ~ 260..300 (input) / 10..150 (output) |
| `en_3v3`, `en_3v3_b` | `hv_inv_1` pair, x 12..20, y 51..58 | both amplifiers | ~ 260 (input) / < 60 (output) |

Compared with today (amplifiers in the pads): `iout1` / `iout2` are now about 330 / 260 um long to the pad pins; the
compact placement makes the input pad's `iref` about 150 um longer and the output's about 260 um longer, both 5 uA
bias currents [I].

## 5. Width of the 28 mA pad-net path

The installed PDK holds no electromigration table (`grep` over `libs.tech`, `libs.ref`: nothing) and the GF180MCU
design manual is not in this container [U]. Working assumption [U]: about 1 mA per um of width for Metal1..Metal4 at
125 C, about 2 to 3 mA/um for the thick top metal; to be replaced by the design manual's numbers.

- The stock pad itself delivers `ASIG5V` on 20.3 um of Metal2 at the core edge [V]. The slot side should not be
  narrower: per strip a Metal2 / Metal3 / Metal4 stack, the eight strips merged into one bus about 45 um wide (the
  span of the strips) [I].
- For 28 mA: at least 28 um on one thin metal, e.g. 3 x 10 um (Metal2..Metal4 in parallel) or one 15 um Metal5
  strap outside the art box; with a 2x margin, 20 um per layer for Metal2..Metal4 [U: depends on the EM numbers].
- IR drop over the compact placement's < 50 um at 30 um total width: about 0.15 ohm (0.09 ohm/sq assumed for thin
  metal [U]), 4 mV at 28 mA. The as-drawn O1 placement of the input amplifier (a 232 um run) is not a 28 mA path.

## 6. Conclusion [I]

The as-drawn blocks do not both fit near their pins: the output amplifier would be 850 um from its pad. Redrawn
compactly, both amplifiers and the output pad's output stage fit next to their pad nets: the input one in O5 / O16
above `aloisius_art`, the output one with its output stage below `aloisius_art`, after compacting `s16_ctrl` (its
switches and `en_3v3` drivers stay in place). The pad-net path to the output stage is then < 50 um long and can be
about 45 um wide on three metals. Costs: a re-layout of both amplifiers (the integration sessions' work), the
output stage redrawn with plain 6 V devices, `s16_ctrl` rebuilt east of x 700, and longer `iref` routes (5 uA).
