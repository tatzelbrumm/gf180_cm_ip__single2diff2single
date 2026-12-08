# Re-joined output pad: floorplan (task R, step 2, final 8 Dec evening)

> **Step 3 result (8 Dec):** the strip is laid out at **240.0 x 75 um** (DRC / LVS clean), longer than the 226 um
> planned here: the router needed channels at the west end. See `STRIP.md`.

Task: `docs/launch/L2_REJOIN_STRETTO_TASK.md`, Decisions (migration 2ee0ed12) and Pace (a395f552).

- **Delivery form (owner, 8 Dec 17:20):** the pad cell `gf180mcu_IOPadDiff2Single`, unchanged (75 x 350 um, r270 at
  (26, 1918), content as delivered), plus the strip cell `d2s_slot`, 75 um wide, at slot x = 0 in the output band
  y = 87.355 .. 162.355 um, as long as necessary.
- **Variant:** A2-type (pad cell unchanged), not B2. The slot moves out of the band.

**The plan uses the l1 changes confirmed for this round** (Decisions table):
- **l1-pmos-arrays:** P8b on d2s_units4 (owner 17:25, instead of full P8); P5 on d2s_ptails2 and
  pmos_d2s_bias_tails (the same generator call; l1-pmos-arrays 17:17, ad57c961).
- **l1-nmos-arrays:** proposal 1 on `ncasc_d2s_pad`. That accepted cell replaces my d2s_ncasc2 (same devices and
  ports; offered 17:16).
- **l1-logic-macros:** P4, the two std_inv_2 abutted.
- **l1-passives:** P1. deg_r4_ab sits inside the units' channel, so it does not affect the strip.

**Not in this round:** PMOS P3 / P4 (loads, load cascodes) and the NMOS gate-line forms (tree, sink). These stay at
today's outlines.

## Result

| case | strip length L | area | fill | HPWL | template |
| --- | --- | --- | --- | --- | --- |
| **this round** (`rejoin_sizes/round_p8b.json`) | **226.0 um**, reserved **x 0 .. 230.0** (+2.5 um signal channel, see pins) | 16952 um2 | 77.5 % | 2990 um | T9 / a2 |
| reference: today's cells + full P8 (`base.json`) | 231.2 um | 17340 um2 | 78.9 % | 3196 um | T1 / a2 |
| reference, not in this round: + PMOS P3 / P4 (`v.json`) | 229.7 um | | | | T1 / a2 |
| reference, not in this round: + NMOS gate-line forms (`vi.json`) | 216.8 um | | | | T6 / a2 |

- **The re-joined rectangle:** 75 x (350 + L) um, at most 75 x 580 um.
- **Pure packing reference:** a rectangle packer with no signal flow finds 214.8 um for the same blocks.
- **What sets the length:** d2s_units4, 124.08 um along the strip.
  - **Step-3 lever:** its resistor channel (r_gap 54 um) only has to hold deg_r4_ab (44.09 um; 43.1 with P1) plus the
    routing of its 8 terminals.
  - About -4 um is possible if the routed trial allows it; that is not counted above.

![plan](../../../macros/gf180mcu_IOPadDiff2Single/render/plan_rejoin_auto_round_p8b.png)

## Block order (this round, T9 / a2)

| section | u = slot x (um) | v = slot y - 87.355 | blocks | why here |
| --- | --- | --- | --- | --- |
| pin stubs | 0 .. 2.0 | - | the 7 pad-cell nets | Tim's Metal3 / Via2 keep-out at x < 4.52, y 102.4 .. 147.3 |
| A | 2.0 .. 23.7 | full width | d2s_nab_slot 15 x 17 + d2s_pab_slot 5 x 13 beside it; d2s_ptails2 22 x 23 (P5); pmos_d2s_load_cascodes 20 x 21 (turned) | the drivers of the crossing nets vabn, vcn2, a and the vabp copy, facing their pins |
| units' lane | 25.2 .. 149.3 | 1 .. 37.7 | d2s_units4 124 x 37 (P8b), deg_r4_ab in its channel | vfb / vref end (u2_gn, u0_gn, u1_gp, u3_gp, x, y) to the west; vinp / vinn / vref / vfb end (u0_gp, u1_gn, u2_gp, u3_gn, x, y) to the east |
| north lane | 25.2 .. 149.7 | 39.2 .. 73.5 | pmos_d2s_loads 23 x 34 (turned); ncasc_d2s_pad 39 x 15 with d2s_pbpc on top; nmirror_tree_pad 59 x 27 | loads next to their cascodes (pl, pr, l2); fold cascodes over the units (x, y; l1 to section A); bpc between the cascodes and the tree (vbpc) |
| signal channel | 149.7 .. 152.2 | full width | vinp, vinn, vref from the units' east end to the north edge | +2.5 um, so these three run on Metal2 between the lanes and the sink column |
| sink column | 152.2 .. 177.1 | 1 .. 72.5 | nsink_d2s_pad 25 x 58 (turned), d2s_edp on top | sinks (x, y, vbn) at the units' east end, next to the tree |
| nmisc column | 178.6 .. 202.0 | 1 .. 70.4 | d2s_nmisc4 23 x 59 (turned), d2s_edn3 + the abutted std_inv_2 pair on top | nmisc (iref, ni, vbnc, en_hv, en_b), the inverters next to their en_3v3 / vdd3 pins |
| B | 203.5 .. 226.0 | 1 .. 69.5 | pmos_d2s_bias_tails 23 x 23 (P5, turned); d2s_lsp2; d2s_lsn; d2s_edc | the level shifter and the rest of en_delay: all enable logic sits at x 152 .. 226 |

The positions are the script's output: `python3 scripts/l2_output_pad/plan_rejoin.py --variant auto --sizes
docs/migration/l2-output-pad/rejoin_sizes/round_p8b.json --case round_p8b`. The signal channel is added to it by hand.

## Interface to the slot: proposal to l2-slot (8 Dec 17:35, to agree by 18:15)

- **Outline:** x 0 .. 230.0 max, y 87.355 .. 162.355.
  - Inside it, the strip uses Metal1 .. Metal4; the slot draws nothing on those layers there.
  - The strip uses no Metal5.
  - Tim's keep-out stays clear.
- **West edge (x = 0):** the 7 pad-cell nets at the same pad pins (slot y = 162.355 - pad x):

  | net | en_hvd | vfb | vabp | a | vcn2 | b | vabn |
  | --- | --- | --- | --- | --- | --- | --- | --- |
  | slot y | 136.355 | 131.355 | 126.355 | 121.355 | 116.355 | 111.355 | 106.355 |

- **North edge (y = 162.355), Metal2 pins:**

  | net | vinp | vinn | vref | iref | en_3v3 | vdd3 |
  | --- | --- | --- | --- | --- | --- | --- |
  | x | 151.0 | 152.0 | 153.0 | 186.0 | 192.0 | 196.0 |

  - The positions hold within +-2 um until the layout fixes them.
  - en_3v3_b: the port is kept, with nothing connected inside.
  - The pins can be mirrored to the south edge if the sources lie south.
- **Supplies vdd_5v0 / vss:**
  - Inside the strip: a Metal3 comb along x, and Metal4 straps (vdd / vss pairs, 3 um) across it at x ≈ 30, 90, 150
    and 210.
  - Each strap ends in Metal4 pins on the north and the south edge.
  - The load is the amplifier's bias, below 1 mA. The output stage runs on the pad cell's DVDD / DVSS.

## Step 3 (strip layout): starts now with today's cells

The owner's pace: layout starts at once. l1 cells are swapped in as they are pushed.

| block | today's cell | this round's cell (when pushed) |
| --- | --- | --- |
| units | d2s_units4 35.72 x 124.08 | P8b 36.72 x 124.08; regenerated here (my call of unit_array) once l1-pmos-arrays pushes the tap_ring option |
| d2s_ptails2 | 23.84 x 23.27 | P5 21.72 x 22.52, regenerated here (my call of tail_row) |
| pmos_d2s_bias_tails | 26.48 x 22.52 | P5 22.72 x 22.52 (l1-pmos-arrays) |
| fold cascodes | d2s_ncasc2 30.98 x 29.46 | ncasc_d2s_pad: 44.84 x 15.12 today (fits the lane, which then ends at 154.6 instead of 149.7), 39.34 x 15.12 with proposal 1 |
| inverters | 2 x std_inv_2 | abutted pair, 7.58 x 4.78 |

**Back-annotation:**
- The fold cascodes change from d2s_ncasc2 (finger rows with full-L end dummies) to ncasc_d2s_pad (two gate lines CX
  CY CY CX, dummies D = S = vss, G = vbnc, 15 um in total). The dummy devices go into `BACKANNOTATION.md` and the
  sheet.
- P5 and P8b change no device.

## History

- **8 Dec afternoon, d7e388ce:** draft A, 239.3 um.
- **8 Dec evening, ffc5b78e:** draft A2, 229.8 um. Both were without P8.
- Their scripts are kept: `--variant A / A2 / B / B2`; renders `plan_rejoin.png`, `plan_rejoin_A2.png`,
  `plan_rejoin_B2.png`.
- The template search with free orientations (T1 .. T9) replaced the hand placement.
