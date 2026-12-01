## Area against the room map (`macros/gf180_cm_io/docs/ROOM_AND_LAYERS.md`: D0 70 x 54.75, D1 70 x 35, D2 / D3 17.75 x 47.25, about 7960 um2)

Measured = layout of an l1 session on `migration`; estimate = sum over fingers of (W/nf + 1.2) x (L + 1.2) um,
x 2 for wells, guard rings and routing (resistors (W + 1.6) x (L + 2) x 2, capacitors (W + 2.5) x (L + 2.5) x 1.2).

| block | area (um2) | source |
|---|---:|---|
| 4 units, pairs + tails (`pmos_unit_array4`) | about 4400 | measured 38.4 x 132.8 = 5105 at tail L 6; L 4 saves about 700 (inferred) |
| 4 units, resistors (`deg_r4`) | 1417 | measured 32.2 x 44.0 |
| fold sinks SX / SY (`nsink_d2s_pad`) | 1379 | measured 72.6 x 19.0 (wider than the zone's 70 um) |
| fold cascodes CX / CY (`ncasc_d2s_pad`) | 656 | measured 41.5 x 15.8 |
| driver rest (mirror, cascodes, class-AB control, NCA / NCL, RP2 / RN2, switches) | 1491 | estimate |
| bias tree (incl. vcn2 stack) | 1856 | estimate |
| Miller capacitors (2 x 20 x 20 um) + two 2 kOhm stages | 1301 | estimate |
| enable (inverter, pull-down; the level shifter itself not included) | 369 | estimate |
| **total** | **about 12900** | 1.6 x the free zone; does not fit |

Proposals, largest first (not applied; the owner / integration decides):
1. Bias tree and enable cells next to the pad on the slot side of the core edge (-2200 um2). Costs six bias lines
   instead of one current per pad across the pad edge; keeps them short if placed at the pad.
2. Miller capacitors 20 x 20 -> 17 x 17 um (-360 um2; f_c 1.45 -> 1.8 MHz, PM at 100 pF 77 -> 72 deg, at 1 nF
   38 -> 32 deg at tt).
3. Fold sinks SX / SY L 6 -> 4 um at the same W/L ratio would shorten `nsink_d2s_pad` below 70 um (not simulated).
Even with 1 and 2 the remainder (about 10300 um2) exceeds the zone: the units (5800 um2) need about three quarters of
it alone. The pad cannot hold this driver unless part of it moves to the slot side.
