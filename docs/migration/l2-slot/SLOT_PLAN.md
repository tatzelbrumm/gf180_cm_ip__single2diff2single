# slot_16 floorplan, phase 3 (session l2-slot): placement, before routing

Rerun: `SLOT16_GDS=<checkout of tatzelbrumm/gf180_cm_slot16 @ 0033b25>/final/gds/slot_16.gds python3
scripts/l2_slot/p3slot.py plan`.

Slot frame 1274.27 x 412.71 um = 525904 um2 (`gf180_cm_slot16` @ 0033b25, wrapper pins kept except the input
and output pads' old ones; Metal2 stubs over the two pads' seven core-edge pins each instead; art left out). Blocks: the checked
phase 3 blocks (`BLOCKS.md`); s2d_slot and d2s_slot: the boxes agreed with l2-input-pad / decided for
l2-output-pad (empty here). Script: `python3 scripts/l2_slot/p3slot.py plan` (`scripts/l2_slot/p3slot.py` holds the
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
| XS2D | `s2d_slot (reserved)` | 4.20, 225.40 | 112.00 x 133.00 | 14896 |
| XD2S | `d2s_slot (reserved)` | 4.20, 2.00 | 155.00 x 135.00 | 20925 |

Blocks and reservation: 77229 um2 (14.7 % of the slot). Counted as used for the
free area: every outline grown by 5.0 um (routing), and 10 um strips along the west and east edges (pin fan-in /
fan-out): 98234 um2. Free: 427670 um2 (81.3 %), before the slot-level
routing (the bundle of digital inputs, bus nets and supplies from the east edge, about 20 nets over about 900 um,
will take a corridor of about 15 um x 900 um = 13500 um2 of it).

Largest free rectangles (disjoint, largest first, from 2000 um2):

| # | from, to (um) | size (um) | area (um2) |
| --- | --- | --- | --- |
| 1 | 374.0, 0.0 to 1194.5, 412.5 | 820.5 x 412.5 | 338456 |
| 2 | 121.5, 255.0 to 374.0, 412.5 | 252.5 x 157.5 | 39769 |
| 3 | 1194.5, 212.5 to 1264.0, 412.5 | 69.5 x 200.0 | 13900 |
| 4 | 1194.5, 0.0 to 1264.0, 115.0 | 69.5 x 115.0 | 7992 |
| 5 | 321.0, 140.0 to 374.0, 255.0 | 53.0 x 115.0 | 6095 |
| 6 | 10.0, 363.5 to 121.5, 412.5 | 111.5 x 49.0 | 5464 |
| 7 | 164.5, 0.0 to 374.0, 16.0 | 209.5 x 16.0 | 3352 |
| 8 | 1194.5, 144.5 to 1264.0, 187.0 | 69.5 x 42.5 | 2954 |
| 9 | 164.5, 86.0 to 374.0, 96.5 | 209.5 x 10.5 | 2200 |

## Open before routing

1. s2d_slot: g2-slot's sheet with XS2D is accepted (claude/g2-slot 0c4561a9). The input pad's core-edge pins are
   Metal2 at slot y 312.355 (outn), 307.355 (outp), 302.355 (vref), 295.385 (vbp), 292.555 (vcm), 287.355 (x),
   282.355 (y). Box agreed with l2-input-pad: 150 x 140 at (4.2, 225.4), compacted to 112 x 133 (e28c3c62); its outn / outp / vbp / vcm / x / y on its west
   edge at those y (straight 4.2 um Metal2 stubs from the pad pins), the lane x 0 .. 4.2 for vref and for the
   branches of outp / outn / vcm down to s16_ctrl (Metal3), iref / en_3v3 / en_3v3_b / vdd / vss on its south edge.
   l2-input-pad confirmed the box and the pins (`p3slot.S2D_PINS`); en_3v3_b is a lone stub inside s2d_slot (fail-safe
   enable), routed to for LVS.
2. d2s_slot (the output pad's split, built by l2-output-pad, option (c), the owner's choice): box decided by the coordinator
   (3 Dec 13:16), 155 x 135 at (4.2, 2.0), up to (159.2, 137.0); nothing else moves (l2s_pd stays).
   Fallback if the 135 um box does not close: 155 x 145 with l2s_pd at (128.8, 214.9) above s16_ctrl
   (`D2S_BOX=145`). Clearances: XC (s16_ctrl) 13.5 um above; XR (pad_ref_rb) 20.0 um east; XD (bias_dist_pd) 20.0 um east; XOA (oa_core_pd) 20.0 um east; XPD (l2s_pd) 3.0 um above.
   The output pad's seven core-edge pins (Metal2) at slot y 136.355, 131.355, 126.355, 121.355, 116.355, 111.355, 106.355 (pad x 26 .. 56,
   l2-output-pad 6596c001), straight 4.2 um Metal2 stubs to d2s_slot's west pins; all inside the harness Metal3 strip
   s16_an[1] (y 102.695 .. 147.015), so Metal2 only at x < 4.52 there. Crossing nets in that order
   (option (c)): en_hvd vfb vabp a vcn2 b vabn. Placed and routed (d2s_slot at l2-output-pad 16c69ca0; `SLOT_16.md`).
3. Keepers on the level shifters: none (owner, 3 Dec 11:35). s16_ls5 and s16_ctrl stay as built (they never had
   keeper room).
4. The slot-level devices l2s_pd (XPDV / XPDR), l2s_do (XDO0..11) and l2s_rbus (RB0..3) stay as accepted with
   slot_16 on 2 Dec (coordinator); checked like the other cells by `scripts/l2_slot/p3slotcells.py` (all pass;
   l2s_rbus has four dummy stripes RR0 / RR1 / RR6 / RR7 that the sheet does not list, added to its reference).

## Routing (next step, planned)

Wrapper pins: one fan-in cell per edge (staggered Metal3 stubs from the pins to columns of their own, Via2, an
on-grid Metal2 landing labelled with the net; the east pins are 0.58 um apart). Supplies: Metal4 trunks for vdd_5v0 /
vss_5v0 (and vdd_3v3 / vss_3v3 for the control block) from the east Metal5 pins (Via4) west over the block cluster,
with Via3 drops that the router reaches on Metal3 (the owner allows supply routing above Metal3). Everything else on
Metal1 to Metal3 with the block router (`s16_core.py` glue mode), every block's port stubs on the slot's 0.7 um grid.
