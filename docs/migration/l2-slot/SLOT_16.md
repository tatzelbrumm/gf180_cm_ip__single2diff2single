# slot_16, phase 3 (session l2-slot): assembled, routed, checked

Layout `macros/slot_16/layout/slot_16.gds` (1274.27 x 412.71 um, top cell `slot_16`), built by
`scripts/l2_slot/p3slotroute.py` from the phase 3 blocks (`BLOCKS.md`), s2d_slot (l2-input-pad e28c3c62) and the slot
cells (`l2s_pd`, `l2s_do`, `l2s_rbus`, b7ad4fa8), against g2-slot's slot_16 sheet at 6d458b1e (XS2D, the
input pad split; the l2s_rbus dummies on the sheet). Floorplan and its reasons: `SLOT_PLAN.md`, `p3slot.py`.

| inst | cell | lower left (um) | orientation |
| --- | --- | --- | --- |
| XC | `s16_ctrl` | 8.4, 150.5 | R0 |
| XR | `pad_ref_rb` | 179.2, 151.2 | R0 |
| XD | `bias_dist_pd` | 179.2, 101.5 | R0 |
| XOA | `oa_core_pd` | 179.2, 21 | R0 |
| XBG | `bg_core_pd` | 252.7, 21 | MX |
| XPD | `l2s_pd` | 128.8, 140 | R0 |
| XDO | `l2s_do` | 1225, 120 | R0 |
| XRB | `l2s_rbus` | 1199.6, 192 | R270 |
| XS2D | `s2d_slot` | 4.2, 225.4 | R0 |

## Routing

Router of the blocks (`s16_core.py` glue mode, Metal1 to Metal3, 0.7 um grid) over the whole slot, A* limit raised to
4000000 expansions (the harness pins' nets detour through the bottom corridor). A keep-out over x 380 .. 1190 above
y 14 keeps the routing in a corridor along the bottom edge. Wrapper pins: Metal2 stubs over the input pad's seven
core-edge pins (x 0 .. 4.2, abutting s2d_slot's west pins; vref 0 .. 2.8 into the lane), the output pad's pins
(Metal2, the wrapper's pin boxes) reached directly, the east harness pins (0.58 um apart) through a staggered fan-in
(`p3_fane`). Routing metal: Metal1 150 um2, Metal2 6608 um2, Metal3 187 um2.

Supplies: every supply port of a block is routed (as its own net, e.g. `vdd_5v0~XR`) to a tap beside it (Metal3 pad,
four Via3, Metal4 pad); Metal4 drops (1 um) join the taps to Metal5 trunks along the top edge (vss_5v0 y 391 .. 399,
vdd_5v0 y 379 .. 387 with a riser to its pin) and the bottom edge (vdd_3v3 y 9 .. 17), and vss_3v3 (XDO's source)
by a short trunk to its pin (y 116 .. 124); Via4 columns where a drop meets its trunk. Different supplies' Metal4 stay
at least 0.3 um apart (checked when drawn). The owner allows supply routing above Metal3; the blocks use Metal1 to
Metal3 only.

### The harness strips over the west edge

The harness wrapper (`slot16_wrapper`, `chipalooza_frame`) draws one Metal3 strip per analog pin inside the slot's
west edge, each one net in the chip: `s16_an[0]` x 0.24 .. 4.24, y 272.695 .. 317.015 and `s16_an[1]` x 0.24 .. 4.24,
y 102.695 .. 147.015 (slot frame). Until 3 Dec the slot had Metal3 and Via2 there (router accesses to the input pad
stubs, the output pad's six pins on Metal3), so in the chip all seven input pad nets were one net, and all six output
pad nets another (found by h-harness's test build of 912d235b). Now the router treats both strips, from x 0 and
0.02 um larger each way, as fixed Metal3 (`s16_core.FIXED_M3`): grid nodes and every pin access keep the
Metal3 space to them, so the pad nets stay on Metal1 / Metal2 there and go up to Metal3 only east of x
4.52. The output pad pins are Metal2 (also the rule for d2s_slot's pins after the split).

Checked on every run (`strip_check`, `strip_probe`; `macros/slot_16/verification/layout/strip_probe/`):

- slot Metal3 and Via2 (flat) AND the strips grown by 0.28 um, and by 0.30 um: empty
- chip-level probe, the strips inserted into a copy of slot_16: KLayout LVS match; the labels' metal nets
  unchanged; the strips' nets carry no slot label; input pad: 7 labels on 7 nets; output pad: 6 labels on 6 nets

## Checks

| check | result |
| --- | --- |
| KLayout DRC (PDK deck, 743 rules) | 0 |
| KLayout LVS (compare) | match |
| ports (each reference port a layout pin) | ok (39 ports; joined pins s16_an_0_vcm,s16_an_1_vref, vss_3v3,vss_5v0) |
| negative LVS (MPDV W doubled in the reference) | fails as expected |
| Magic DRC / netgen | 0 / match |
| harness strips: slot Metal3 / Via2 within 0.28 um; probe with the strips inserted | none; ok |
| input pad stubs over the pad pins (x 0 .. 0.24, whole height) | outn ok, outp ok, vref ok, vbp ok, vcm ok, x ok, y ok |

### Joined nets

One net each in the layout; the LVS reference (`RN` in `p3slotroute.py`) names each group by its slot port:

| nets | joined by | layout labels on the net |
| --- | --- | --- |
| en_3v3 = s16_an_1_en_3v3 | the sheet's 0 V source Vse1 | s16_an_1_en_3v3 (wrapper) |
| en_3v3_b = s16_an_1_en_3v3_b | Vseb1 | s16_an_1_en_3v3_b (wrapper) |
| vcm = s16_an_0_vcm = s16_an_1_vref | Vsv0, Vsv1 | s16_an_0_vcm (input pad stub) **and** s16_an_1_vref (wrapper) |
| vref = s16_an_0_vref | Vsr0 | s16_an_0_vref (input pad stub) |
| bg5 = en5, bg5_b = en5_b | s16_ctrl's 0 V sources Vbg5, Vbg5b | none (inside the slot) |
| vss_3v3 = vss_5v0 | the substrate (XDO's source on vss_3v3 sits in the same p-substrate as every vss_5v0 tap; the harness joins the two grounds outside the slot too) | vss_3v3 **and** vss_5v0 (wrapper, Metal5) |

The two nets in bold carry two wrapper labels, both kept (they are the harness's pin names; coordinator). KLayout names
such a net "a,b", and the deck's own port check (`flag_missing_ports`) compares names one to one, so it fails although
the compare matches. The LVS above therefore runs the deck with `check_ports=false`, and `p3slotroute.port_check`
checks that every one of the reference's ports names a labelled net of the layout (either name of a joined net
counts).

Port names: the reference uses the wrapper's `dig_out[k]` / `dig_in[k]` where the sheet writes `dig_outk` / `dig_ink`
(with the sheet's names the twelve identical dig_out pull-downs pair up arbitrarily).

Latch-up (`lu_check.py --per-well`, whole slot):

| region | rule | max distance to its tap (um; MV <= 15) | LU.7 tap contacts / gate area (>= 3 %) |
| --- | --- | --- | --- |
| n-well 1 (287.6, 26.6; 65.6 x 3.6 um) | LU.4 | 1.28 (ok) | 60.1 % (ok) |
| n-well 2 (362.1, 34.0; 3.1 x 2.6 um) | LU.4 | 1.52 (ok) | 19.4 % (ok) |
| n-well 3 (257.6, 30.0; 6.8 x 6.8 um) | LU.4 | 0.32 (ok) | - |
| n-well 4 (266.3, 30.0; 6.8 x 6.8 um) | LU.4 | 0.32 (ok) | - |
| n-well 5 (275.0, 30.0; 6.8 x 6.8 um) | LU.4 | 0.32 (ok) | - |
| n-well 6 (257.6, 38.7; 6.8 x 6.8 um) | LU.4 | 0.32 (ok) | - |
| n-well 7 (266.3, 38.7; 6.8 x 6.8 um) | LU.4 | 0.32 (ok) | - |
| n-well 8 (275.0, 38.7; 6.8 x 6.8 um) | LU.4 | 0.32 (ok) | - |
| n-well 9 (182.2, 43.6; 52.7 x 5.5 um) | LU.4 | 0.84 (ok) | 21.9 % (ok) |
| n-well 10 (257.6, 47.4; 6.8 x 6.8 um) | LU.4 | 0.32 (ok) | - |
| n-well 11 (266.3, 47.4; 6.8 x 6.8 um) | LU.4 | 0.32 (ok) | - |
| n-well 12 (275.0, 47.4; 6.8 x 6.8 um) | LU.4 | 0.32 (ok) | - |
| n-well 13 (326.0, 34.0; 23.3 x 22.1 um) | LU.4 | 9.80 (ok) | 3.8 % (ok) |
| n-well 14 (353.0, 39.7; 5.2 x 16.5 um) | LU.4 | 2.01 (ok) | 16.1 % (ok) |
| n-well 15 (211.8, 52.9; 4.6 x 5.6 um) | LU.4 | 4.52 (ok) | 4.2 % (ok) |
| n-well 16 (211.8, 60.3; 3.1 x 3.6 um) | LU.4 | 2.52 (ok) | 9.7 % (ok) |
| n-well 17 (211.8, 65.8; 3.1 x 2.6 um) | LU.4 | 1.52 (ok) | 19.4 % (ok) |
| n-well 18 (211.8, 70.3; 3.1 x 2.6 um) | LU.4 | 1.52 (ok) | 19.4 % (ok) |
| n-well 19 (182.2, 52.9; 25.9 x 23.8 um) | LU.4 | 9.80 (ok) | 8.1 % (ok) |
| n-well 20 (355.4, 105.9; 3.1 x 5.6 um) | LU.4 | 4.52 (ok) | 4.8 % (ok) |
| n-well 21 (347.0, 105.9; 4.6 x 8.1 um) | LU.4 | 6.52 (ok) | 5.6 % (ok) |
| n-well 22 (355.4, 113.3; 3.1 x 2.6 um) | LU.4 | 1.52 (ok) | 19.4 % (ok) |
| n-well 23 (355.4, 117.8; 3.1 x 2.6 um) | LU.4 | 1.52 (ok) | 19.4 % (ok) |
| n-well 24 (347.0, 115.8; 3.1 x 5.6 um) | LU.4 | 4.52 (ok) | 4.8 % (ok) |
| n-well 25 (279.7, 105.9; 9.8 x 17.4 um) | LU.4 | 3.88 (ok) | 8.2 % (ok) |
| n-well 26 (347.0, 123.3; 3.1 x 5.6 um) | LU.4 | 4.52 (ok) | 4.8 % (ok) |
| n-well 27 (293.3, 105.9; 5.2 x 23.4 um) | LU.4 | 2.01 (ok) | 14.5 % (ok) |
| n-well 28 (182.2, 105.9; 93.8 x 23.8 um) | LU.4 | 9.80 (ok) | 4.5 % (ok) |
| n-well 29 (302.4, 105.9; 40.9 x 24.4 um) | LU.4 | 9.80 (ok) | 5.8 % (ok) |
| n-well 30 (30.4, 154.4; 3.1 x 4.2 um) | LU.4 | 2.62 (ok) | 24.2 % (ok) |
| n-well 31 (40.4, 154.4; 3.1 x 4.2 um) | LU.4 | 2.62 (ok) | 24.2 % (ok) |
| n-well 32 (10.2, 157.3; 3.1 x 4.6 um) | LU.4 | 0.80 (ok) | 106.5 % (ok) |
| n-well 33 (20.1, 157.3; 3.1 x 4.6 um) | LU.4 | 0.80 (ok) | 106.5 % (ok) |
| n-well 34 (57.9, 154.8; 8.9 x 8.0 um) | LU.4 | 3.01 (ok) | 32.7 % (ok) |
| n-well 35 (87.3, 154.8; 8.9 x 8.0 um) | LU.4 | 3.01 (ok) | 32.7 % (ok) |
| n-well 36 (116.7, 154.8; 8.9 x 8.0 um) | LU.4 | 3.01 (ok) | 32.7 % (ok) |
| n-well 37 (146.1, 154.8; 8.9 x 8.0 um) | LU.4 | 3.01 (ok) | 32.7 % (ok) |
| n-well 38 (50.0, 160.5; 4.2 x 2.6 um) | LU.4 | 2.46 (ok) | 18.8 % (ok) |
| n-well 39 (79.4, 160.5; 4.2 x 2.6 um) | LU.4 | 2.46 (ok) | 18.8 % (ok) |
| n-well 40 (108.8, 160.5; 4.2 x 2.6 um) | LU.4 | 2.46 (ok) | 18.8 % (ok) |
| n-well 41 (138.2, 160.5; 4.2 x 2.6 um) | LU.4 | 2.46 (ok) | 18.8 % (ok) |
| n-well 42 (70.2, 159.7; 3.1 x 4.2 um) | LU.4 | 2.62 (ok) | 24.2 % (ok) |
| n-well 43 (99.6, 159.7; 3.1 x 4.2 um) | LU.4 | 2.62 (ok) | 24.2 % (ok) |
| n-well 44 (129.0, 159.7; 3.1 x 4.2 um) | LU.4 | 2.62 (ok) | 24.2 % (ok) |
| n-well 45 (158.4, 159.7; 3.1 x 4.2 um) | LU.4 | 2.62 (ok) | 24.2 % (ok) |
| n-well 46 (10.2, 163.3; 3.1 x 4.6 um) | LU.4 | 0.80 (ok) | 106.5 % (ok) |
| n-well 47 (20.1, 163.3; 3.1 x 4.6 um) | LU.4 | 0.80 (ok) | 106.5 % (ok) |
| n-well 48 (30.0, 163.3; 3.1 x 4.6 um) | LU.4 | 0.80 (ok) | 106.5 % (ok) |
| n-well 49 (40.0, 163.3; 3.1 x 4.6 um) | LU.4 | 0.80 (ok) | 106.5 % (ok) |
| n-well 50 (10.2, 169.3; 3.1 x 4.6 um) | LU.4 | 0.80 (ok) | 106.5 % (ok) |
| n-well 51 (20.1, 169.3; 3.1 x 4.6 um) | LU.4 | 0.80 (ok) | 106.5 % (ok) |
| n-well 52 (30.0, 169.3; 3.1 x 4.6 um) | LU.4 | 0.80 (ok) | 106.5 % (ok) |
| n-well 53 (40.0, 169.3; 3.1 x 4.6 um) | LU.4 | 0.80 (ok) | 106.5 % (ok) |
| n-well 56 (136.1, 193.6; 26.1 x 4.3 um) | LU.4 | 4.14 (ok) | 10.9 % (ok) |
| n-well 57 (12.2, 199.6; 4.2 x 2.6 um) | LU.4 | 2.46 (ok) | 18.8 % (ok) |
| n-well 58 (41.6, 199.6; 4.2 x 2.6 um) | LU.4 | 2.46 (ok) | 18.8 % (ok) |
| n-well 59 (71.0, 199.6; 4.2 x 2.6 um) | LU.4 | 2.46 (ok) | 18.8 % (ok) |
| n-well 60 (100.4, 199.6; 4.2 x 2.6 um) | LU.4 | 2.46 (ok) | 18.8 % (ok) |
| n-well 61 (32.4, 198.7; 3.1 x 4.2 um) | LU.4 | 2.62 (ok) | 24.2 % (ok) |
| n-well 62 (61.8, 198.7; 3.1 x 4.2 um) | LU.4 | 2.62 (ok) | 24.2 % (ok) |
| n-well 63 (91.2, 198.7; 3.1 x 4.2 um) | LU.4 | 2.62 (ok) | 24.2 % (ok) |
| n-well 64 (120.6, 198.7; 3.1 x 4.2 um) | LU.4 | 2.62 (ok) | 24.2 % (ok) |
| n-well 65 (136.1, 201.4; 26.1 x 4.3 um) | LU.4 | 4.14 (ok) | 11.5 % (ok) |
| n-well 66 (20.1, 199.9; 8.9 x 8.0 um) | LU.4 | 3.01 (ok) | 32.7 % (ok) |
| n-well 67 (49.5, 199.9; 8.9 x 8.0 um) | LU.4 | 3.01 (ok) | 32.7 % (ok) |
| n-well 68 (78.9, 199.9; 8.9 x 8.0 um) | LU.4 | 3.01 (ok) | 32.7 % (ok) |
| n-well 69 (108.3, 199.9; 8.9 x 8.0 um) | LU.4 | 3.01 (ok) | 32.7 % (ok) |
| n-well 70 (207.1, 225.4; 3.1 x 2.6 um) | LU.4 | 1.52 (ok) | 19.4 % (ok) |
| n-well 71 (184.2, 209.0; 12.0 x 20.3 um) | LU.4 | 4.99 (ok) | 6.2 % (ok) |
| n-well 72 (254.3, 223.8; 5.2 x 12.6 um) | LU.4 | 1.84 (ok) | 15.5 % (ok) |
| n-well 73 (261.3, 223.8; 5.2 x 12.6 um) | LU.4 | 1.84 (ok) | 15.5 % (ok) |
| n-well 75 (235.5, 224.4; 15.0 x 20.3 um) | LU.4 | 6.99 (ok) | 4.1 % (ok) |
| n-well 76 (97.7, 232.2; 5.2 x 12.6 um) | LU.4 | 1.84 (ok) | 15.5 % (ok) |
| n-well 77 (104.6, 232.2; 5.2 x 12.6 um) | LU.4 | 1.84 (ok) | 15.5 % (ok) |
| n-well 78 (92.2, 246.5; 20.8 x 20.3 um) | LU.4 | 8.93 (ok) | 4.0 % (ok) |
| n-well 79 (52.1, 283.8; 24.8 x 20.3 um) | LU.4 | 9.53 (ok) | 3.8 % (ok) |
| n-well 80 (57.1, 311.6; 15.7 x 5.2 um) | LU.4 | 2.10 (ok) | 27.0 % (ok) |
| n-well 81 (38.1, 308.8; 13.7 x 13.9 um) | LU.4 | 5.32 (ok) | 8.4 % (ok) |
| n-well 82 (92.2, 316.8; 20.8 x 20.3 um) | LU.4 | 8.93 (ok) | 4.0 % (ok) |
| n-well 83 (9.1, 325.8; 42.3 x 22.4 um) | LU.4 | 9.64 (ok) | 3.2 % (ok) |
| n-well 84 (97.7, 338.8; 5.2 x 12.6 um) | LU.4 | 1.84 (ok) | 15.5 % (ok) |
| n-well 85 (104.6, 338.8; 5.2 x 12.6 um) | LU.4 | 1.84 (ok) | 15.5 % (ok) |
| n-well 86 (9.1, 352.2; 53.5 x 4.2 um) | LU.4 | 1.24 (ok) | 21.7 % (ok) |
| substrate | LU.3 | 10.52 (ok) | 12.5 % (ok) |

## Free area

Every shape on every layer grown by 1 um: 107932 um2 used, 417972 um2 free
(79.5 %). Largest free rectangles (disjoint):

| # | from, to (um) | size (um) | area (um2) |
| --- | --- | --- | --- |
| 1 | 380.5, 18.0 to 1189.5, 378.0 | 809.0 x 360.0 | 291240 |
| 2 | 0.0, 400.0 to 1274.5, 412.5 | 1274.5 x 12.5 | 15931 |
| 3 | 0.0, 0.0 to 119.5, 115.5 | 119.5 x 115.5 | 13802 |
| 4 | 1193.0, 208.5 to 1258.0, 378.0 | 65.0 x 169.5 | 11018 |
| 5 | 291.0, 220.5 to 351.0, 378.0 | 60.0 x 157.5 | 9450 |
| 6 | 219.5, 246.5 to 270.5, 378.0 | 51.0 x 131.5 | 6706 |

Rectangle 1 is free on every layer, Metal4 and Metal5 included (room for the art with its Metal4 shield).

## Rerun

The slot frame (wrapper pins) is read from tatzelbrumm/gf180_cm_slot16 @ 0033b25: set `SLOT16_GDS` to its
`final/gds/slot_16.gds` (default `/home/user/ext/gf180_cm_slot16/final/gds/slot_16.gds`, `slot_frame.SLOT16`).

    export SLOT16_GDS=<checkout of tatzelbrumm/gf180_cm_slot16 @ 0033b25>/final/gds/slot_16.gds
    python3 scripts/l2_slot/p3prims.py fetch
    python3 scripts/l2_slot/p3slotroute.py <checkout of claude/g2-slot 6d458b1e> route
    python3 scripts/l2_slot/p3slotroute.py <same> supplies
    python3 scripts/l2_slot/p3slotroute.py <same> check
    python3 scripts/l2_slot/p3slotroute.py <same> report
