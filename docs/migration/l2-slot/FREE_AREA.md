# slot_16 free-area map for the standard 75 um pads (l2-slot, 2026-12-02 14:35 UTC)

Coordinator's request after the change of course (owner, 2 Dec 15:30 UTC, `docs/launch/COMMON_RULES.md` section 2 on
`migration`: standard 75 x 350 um gutted pads, what does not fit moves into the slot). Slot analysed:
`macros/slot_16/layout/klayout/slot_16.gds` as on `migration` (= `claude/l2-slot` f9fb151; identical file). No layout
change. Picture: `free_area_map.png`; every rectangle: `free_area_tables.md` (both made by the commands at the end).

## 1. West-edge pad pins: standard 75 um pads vs now

The 75 um gutted pads (`gf180_cm_io__asig_in` / `_out`, LEF in claude/h-harness `handoff/variants/fallback_75um/`)
have their core-side pins on Metal2 at the pad's top edge, 0.38 um wide, at pad x 20, 25, 30, ... um (input pad: outp
outn vcm vref iref en_3v3 en_3v3_b; output pad: vinp vinn vref iref en_3v3 en_3v3_b). In the slot they land on the
west edge at y = 332.355 - (pin centre x) for `s16_an_0` and 162.355 - (pin centre x) for `s16_an_1`; these are exactly
the labels of the art slot (tatzelbrumm/gf180_cm_slot16 @ 0033b25, = the fallback variant's slot) [V: LEF and labels
agree for all 13 pins].

| pin | 75 um pads (y, um) | now: wide pads (y, um) | shift |
| --- | --- | --- | --- |
| s16_an_0_outp | 312.165 | 255.345 | +56.82 |
| s16_an_0_outn | 307.165 | 256.005 | +51.16 |
| s16_an_0_vcm | 302.165 | 252.705 | +49.46 |
| s16_an_0_vref | 297.165 | 335.315 | -38.15 |
| s16_an_0_iref | 292.165 | 251.385 | +40.78 |
| s16_an_0_en_3v3 | 287.165 | 254.025 | +33.14 |
| s16_an_0_en_3v3_b | 282.165 | 256.665 | +25.50 |
| s16_an_1_vinp / vinn / vref / iref / en_3v3 / en_3v3_b | 142.165 / 137.165 / 132.165 / 127.165 / 122.165 / 117.165 | the same | 0 |

The input pad's pins move up by 25 to 57 um and spread to a 5 um pitch (282..312, west of `aloisius_art`, whose box
reaches y 310); its vref moves down from 335 to 297. The output pad's pins stay. Every slot-level route to `s16_an_0_*`
(iout1 and the control row's outp / outn / vcm / en_3v3 / en_3v3_b, vref) is rerouted when the pins move [I].

## 2. Free area outside the art box (any layer)

388 997 um2 free (halo 1 um around every shape, `aloisius_art`'s box counted occupied); 372 968 um2 of it in
rectangles of at least 400 um2 (`free_area_tables.md`, O1..O40). Distances to the 75 um pins (Manhattan / path around
`aloisius_art`, the one obstacle on every metal). Near the pads:

| region | where (um) | area (um2) | to s16_an_0 | to s16_an_1 | note |
| --- | --- | --- | --- | --- | --- |
| O5 | x 10..232, y 312..412 | 22 361 | 4 / 4 | 173 / 173 | above `aloisius_art`, right next to the input pad's new pins |
| O16 | x 9.5..68, y 259.5..312 | 3 071 | 3 / 3 | 120 / 119 | west strip, beside the new `s16_an_0` pins |
| O9 | x 16..68.5, y 128.5..253 | 6 536 | 39 / 38 | 10 / 10 | west strip between the pads; today crossed by the routes to the wide-pad pins |
| O31 | x 15.5..68, y 104..126 | 1 155 | 165 / 164 | 9 / 9 | west strip, beside the output pad's pins |
| O10 | x 10.5..178.5, y 61.5..100 | 6 468 | 186 / 185 | 21 / 20 | empty part of the control row's outline (above its switches) |
| O11 | x 0..225, y 16..39.5 | 5 288 | 242 / 241 | 77 / 76 | below the switches, inside the control row's outline |
| O6 | x 0..1268.5, y 0..16 | 20 296 | 266 / 265 | 101 / 100 | the band under the control row |
| O13 | x 208.5..229.5, y 128..309 | 3 801 | 202 / 203 | 202 / 242 | between `aloisius_art` and the art box |

Within about 40 um of the input pad's new pins: O5 + O16 + O9 = 31 968 um2. Within about 25 um of the output pad's
pins: O9 + O31 + O10 = 14 159 um2 (O9 counted for both). The pads' overflow, from COMMON_RULES section 2's numbers
(circuits 12 805 / 13 910 um2 against about 8 000 um2 free per 75 um pad): about 4 800 um2 (input) and 5 900 um2
(output) [I]: both fit next to their own pins.

Large regions farther away: O1 (above the art box, x 232.5..688, y 226.5..412.5, 84 723 um2, 226 um from the input
pad's pins), O2 / O3 / O4 / O7 (east half, 57 626 / 57 294 / 25 840 / 18 286 um2, 700 to 900 um from the pads).

## 3. Free area under the art box (no devices, no Metal1..Metal3)

3 710 um2 of the 17 004 um2 box: `s16_core`'s devices take 5 200 um2 of COMP / poly, its Metal3 wiring most of the
rest. Largest pieces: U1 42 x 35 um at the east end (x 645..687, y 190..225, 1 470 um2), U2 38.5 x 12 um (462 um2),
the rest below 300 um2 each. Metal4 / Metal5 there stay shield / art.

## 4. Blocks that could move to make room

| block | outline (um) | outline area / devices (um2) | could move? |
| --- | --- | --- | --- |
| `s16_ctrl` (control row) | x 8.7..1188.8, y 11.3..99.4 | 103 903 / cells 26 191 | yes, the cheapest: its cells need about a quarter of its outline. Keep the switches and `en_3v3` drivers at the west end (pad nets); pack the 8 `ls_up_fs` and the decoder into about 500 x 70 um east of x 700 (O2 / O8 / O14 / O17 region): frees x 8..700, y 11..99 (about 60 000 um2) below `aloisius_art` and the art box, 0..200 um from the output pad's pins. One block rebuild (block router, about 10 min) plus the slot routing (about 10 min per attempt) [I] |
| bypass capacitors `capb_vref`, `capb_vcm` | x 269.9..312.4 / 315.1..345.6, y 136..178 | 1 773 + 906 | yes: `capb_vcm` (30.4 x 29.8) fits under the art box in U1 (42 x 35); `capb_vref` (42.4 x 41.8) does not fit under the box. They are 120 to 160 um from the input pad's pins, not in the way of the near-pad regions [I] |
| `s16_bg` (bandgap group) | x 449..687, y 127.3..179.3 | 12 376 / 3 559 COMP + poly | possible but expensive: 8 nets run in the channel to `s16_core`; nothing near the pads gains from it [I] |
| slot-level routes in the west strip (x 6..70) | to the wide-pad pins at y 251..256, 335 | - | rerouted anyway for the 75 um pins (section 1); then O9 / O16 grow [I] |
| `l2s_rbus`, `l2s_pd`, `l2s_do` | east edge / x 696 | 853 / 55 / 274 | no need |

Recommendation [I]: the pad overflow goes into O5 / O16 (input pad) and O9 / O31 / O10 (output pad) without moving
anything; if the overflow grows or needs one contiguous area per pad, compact `s16_ctrl` (frees the band below
`aloisius_art`, next to the output pad, and below the art box).

## 5. Commands

```
python3 scripts/l2_slot/free_area.py macros/slot_16/layout/klayout/slot_16.gds docs/migration/l2-slot/free_area_tables.md /tmp/free
git show origin/claude/h-harness:handoff/variants/fallback_75um/gf180_cm_slot16/pads/gf180_cm_io__asig_in/gf180_cm_io__asig_in.lef   # pins
git show origin/claude/h-harness:handoff/variants/fallback_75um/gf180_cm_slot16/final/gds/slot_16.gds > /tmp/fb75.gds   # 75 um labels
```
