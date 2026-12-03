# slot_16 floorplan, phase 3 (session l2-slot): placement, before routing

Slot frame 1274.27 x 412.71 um = 525904 um2 (`gf180_cm_slot16` @ 0033b25, wrapper pins kept, input pad pins at
their real positions, art left out). Blocks: the checked phase 3 blocks (`BLOCKS.md`); s2d_slot: room reserved for
l2-input-pad's block. Script: `python3 scripts/l2_slot/p3slot.py plan` (`scripts/l2_slot/p3slot.py` holds the
placement and the reasons). Render: `render/slot_16_plan.png`; GDS `macros/slot_16/layout/plan/slot_16_plan.gds`.

| inst | cell | lower left (um) | size (um) | area (um2) |
| --- | --- | --- | --- | --- |
| XC | `s16_ctrl` | 8.40, 150.50 | 157.50 x 62.10 | 9781 |
| XR | `pad_ref_rb` | 179.20, 151.20 | 136.44 x 98.79 | 13479 |
| XD | `bias_dist_pd` | 179.20, 101.50 | 182.24 x 33.08 | 6028 |
| XOA | `oa_core_pd` | 179.20, 21.00 | 66.74 x 59.96 | 4002 |
| XBG | `bg_core_pd` | 252.70, 21.00 | 116.20 x 59.70 | 6937 |
| XPD | `l2s_pd` | 128.80, 140.00 | 7.24 x 7.53 | 55 |
| XDO | `l2s_do` | 1225.00, 120.00 | 14.26 x 19.18 | 274 |
| XRB | `l2s_rbus` | 1199.60, 192.00 | 55.40 x 15.40 | 853 |
| XS2D | `s2d_slot (reserved)` | 0.00, 225.00 | 150.00 x 140.00 | 21000 |

Blocks and reservation: 62408 um2 (11.9 % of the slot). Counted as used for the
free area: every outline grown by 5.0 um (routing), and 10 um strips along the west and east edges (pin fan-in /
fan-out): 82307 um2. Free: 443597 um2 (84.3 %), before the slot-level
routing (the bundle of digital inputs, bus nets and supplies from the east edge, about 20 nets over about 900 um,
will take a corridor of about 15 um x 900 um = 13500 um2 of it).

Largest free rectangles (disjoint, largest first, from 2000 um2):

| # | from, to (um) | size (um) | area (um2) |
| --- | --- | --- | --- |
| 1 | 374.0, 0.0 to 1194.5, 412.5 | 820.5 x 412.5 | 338456 |
| 2 | 155.0, 255.0 to 374.0, 412.5 | 219.0 x 157.5 | 34492 |
| 3 | 10.0, 0.0 to 174.0, 135.0 | 164.0 x 135.0 | 22140 |
| 4 | 1194.5, 212.5 to 1264.0, 412.5 | 69.5 x 200.0 | 13900 |
| 5 | 1194.5, 0.0 to 1264.0, 115.0 | 69.5 x 115.0 | 7992 |
| 6 | 10.0, 370.0 to 155.0, 412.5 | 145.0 x 42.5 | 6162 |
| 7 | 321.0, 140.0 to 374.0, 255.0 | 53.0 x 115.0 | 6095 |
| 8 | 174.0, 0.0 to 374.0, 16.0 | 200.0 x 16.0 | 3200 |
| 9 | 1194.5, 144.5 to 1264.0, 187.0 | 69.5 x 42.5 | 2954 |
| 10 | 174.0, 86.0 to 374.0, 96.5 | 200.0 x 10.5 | 2100 |

## Open before routing

1. The s2d_slot room covers the input pad's pins (y 251.2 .. 335.5 on the west edge). With s2d_slot inside the slot,
   the pad-to-slot interface changes: the pad feeds s2d_slot's x / y, and outp / outn come from s2d_slot instead of
   the pad. slot_16's sheet (g2-slot fd5d2c48) still has the pad's outp / outn / iref / vcm / vref / en_3v3 pins and no
   s2d_slot instance. The slot routing waits for the new pin list and the s2d_slot outline and port positions.
2. s16_ctrl has no room for the level shifters' keepers (owner's open decision). With them, each s16_ls5 grows by
   about 2 x 52 um (a 0.5 / 50 um x 4 PMOS stack), about 900 um2 for the eight.
3. The slot-level devices l2s_pd (XPDV / XPDR), l2s_do (XDO0..11) and l2s_rbus (RB0..3) are l2-slot's cells of the
   earlier slot builds (b7ad4fa8), not yet accepted as phase 3 primitives.

## Routing (next step, planned)

Wrapper pins: one fan-in cell per edge (staggered Metal3 stubs from the pins to columns of their own, Via2, an
on-grid Metal2 landing labelled with the net; the east pins are 0.58 um apart). Supplies: Metal4 trunks for vdd_5v0 /
vss_5v0 (and vdd_3v3 / vss_3v3 for the control block) from the east Metal5 pins (Via4) west over the block cluster,
with Via3 drops that the router reaches on Metal3 (the owner allows supply routing above Metal3). Everything else on
Metal1 to Metal3 with the block router (`s16_core.py` glue mode), every block's port stubs on the slot's 0.7 um grid.
