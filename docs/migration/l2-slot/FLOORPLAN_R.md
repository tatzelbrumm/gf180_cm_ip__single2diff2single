<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# slot_16 with the re-joined pad strips: floorplan (task R, step 2; l2-slot, 8 Dec 2026)

Brief: `docs/launch/L2_REJOIN_STRETTO_TASK.md` (migration a395f552, with the owner's decisions of 8 Dec 17:20 UTC).
This is the plan the slot re-placement follows. It uses today's block outlines; the confirmed l1 changes (P1, P2,
P7, P9, `l2s_su_bg`, the `s16_ls5` repack, l1-passives P1 / P3) only make blocks smaller and keep the placement.

- Script: `python3 scripts/l2_slot/plan_r.py` prints the checks and the resistance tables and draws the render. It
  reads the delivered slot_16 for today's via counts.
- Render: `render/plan_r.png`.
- Numbers: [V] = measured from the delivered GDS or checked by the script; [I] = plan estimate (Magic sheet values).

![plan](render/plan_r.png)

## 1. The strips and their bands

| Strip | Band (slot y) | Draft length L | After the stretto | Reserved in the slot |
| --- | --- | --- | --- | --- |
| input, `s2d_slot` | 257.355 .. 332.355 | 190.0 (agreed 8 Dec 17:30; draft cf699c96: 210) | 175 .. 190 | x 0 .. 245 |
| output, `d2s_slot` | 87.355 .. 162.355 | 235.0 (l2-output-pad, final, 8 Dec 17:33; draft: 239.4) | fixed | x 0 .. 245 |

The band edges are the pad cells' outlines (r270 at frame (26, 2088) / (26, 1918), slot at (375.76, 1755.65); the pads'
rails reach 0.16 um beyond them).

**What "nothing else of the slot in the band" means here.**
- Inside a strip (x 0 .. L, the pad rectangle): no slot shape at all, on any layer. The slot keeps 0.5 um from the
  strip's outline. Only the pin landings abut it at x = L.
- West of the art reserve (x < 380): no slot device anywhere in a band's latitude.
- East of a strip's end, the band's latitude carries only the slot's wires and the supply feed to the strip's
  east-end pins. This cannot be avoided: the gap between the bands (R3) is closed on the east by the art reserve, so
  every connection to it crosses a band's latitude somewhere.
- At the east edge (x > 1190) the harness pins themselves lie in the band latitudes (vdd_3v3, vss_3v3, dig_out,
  dig_in). That zone stays as delivered (`l2s_do`).

Every strip length up to 245 um passes the plan's checks for both strips, 16 cases [V, script]. A longer strip
moves only the feed shapes, which are tied to x = L.

## 2. Interface (agreed with the pad sessions, 8 Dec 17:30 UTC)

| | input strip | output strip |
| --- | --- | --- |
| slot-side pins | east end, x = L: outp 58.0, outn 54.0, vcm 46.0, vref 42.0, iref 30.0, en_3v3 22.0, en_3v3_b 18.0 (strip y; Metal2 0.38 um), as l2-input-pad proposed | east end, u = 235.0: vinp 18.25, vinn 23.75, vref (net vcm) 29.25, iref 34.75, en_3v3 40.25, en_3v3_b 45.75 (v; Metal2 0.38 um, stubs u 233.4 .. 235.0) |
| supply landings at x = L (Metal2 + Metal3 exposed) | vdd_5v0 y 67 .. 75, vss_5v0 y 0 .. 8 | vss_5v0 v 0 .. 8, vdd_3v3 v 10 .. 13, vdd_5v0 v 67 .. 75 |
| layers inside the strip | all, Metal1 to Metal5 | all, Metal1 to Metal5 |
| supply straps over the strip | none (the strip draws its own) | none (the strip draws its own Metal4 straps) |

Constraints at x = 0 stay:
- the harness's Metal3 strips (x 0.24 .. 4.24; slot y 272.695 .. 317.015 and 102.695 .. 147.015): the strips' Metal3
  and Via2 stay 0.30 um from them;
- the pads' Metal1 rail: strip Metal1 at x >= 0.255 (M1.2a).

The bands lie under no art box, so no shield and no Metal4 / Metal5 restriction applies there.

## 3. Block placement (as built in step 3, 8 Dec 17:55: today's outlines after the confirmed l1 changes)

| Inst | Block | Outline (um) | Place (x, y) | Orient. | State | Ports |
| --- | --- | --- | --- | --- | --- | --- |
| XC | `s16_ctrl` | 121.8 x 57.98 (was 157.5 x 62.1; repacked `s16_ls5`) | 16.8, 16.8 (R1) | MY | moved from 8.4, 150.5 | east (MY): the pad nets; west: the harness nets and the rest (the bundle comes along the bottom) |
| XPD | `l2s_pd` | 7.24 x 7.53 | 142.1, 63.0 (R1) | R0 | moved from 128.8, 140 | next to s16_ctrl's vcm / vref |
| XBG | `bg_core_pd` | 113.6 x 58.55 | 252.7, 21.0 (R1) | MX | same place | north, straight up the output corridor |
| XOA | `oa_core_pd` | 61.6 x 59.96 | 104.3, 168.0 (R3) | R0 | moved from 179.2, 21 | north (channel y 228 .. 257) |
| XD | `bias_dist_pd` | 175.28 x 33.08 | 165.9, 195.3 (R3) | R0 | moved from 179.2, 101.5; abuts XOA (P1) | south, into the output corridor |
| XR | `pad_ref_rb` | 248.08 x 55.32 | 8.4, 338.8 (R5) | R0 | re-arranged as one row (P2 inside) | south |
| XDO, XRB | `l2s_do`, `l2s_rbus` | | east edge | | unchanged | |

- **R1** lies below the output band (y < 87), **R3** between the bands (y 162 .. 257), **R5** above the input band
  (y > 332).
- The strips' east ends face the corridors east of them (x L .. 380 in each band's latitude). Both corridors carry
  wires and the supply feeds only.
- **The oa + dist row is the P1 joint (built).** oa_core_pd's upper row runs the other way, so its core mirror
  `pmos_oa_core_mirror` (east side open) sits on the block's east edge. bias_dist_pd's `pmos_dist_oa_mirror` (west
  side open) sits on its west edge. The two blocks abut with their rows aligned: bias_dist_pd at y = oa y + 27.3, on
  the 0.7 grid; its row is at 3.7 for this. One gate line vpg_oa, one n-well and one ring run across. The slot's DRC
  is 0 with the joint, and the merged well's LU.7 is above 3 %.
- **pad_ref_rb as one row:** vref_s2d_rb | bias_tree_rb | vcm_rb | bypass_rb (built: 248.08 x 55.32, all checks pass).
  - Its 2 x 2 form (136.44 x 98.79) is taller than any gap between the bands (R3 95 um, R5 80 um).
  - bias_tree_rb (its `pmos_tree_mirror`, east side open, on its east edge) abuts vcm_rb (its `pmos_vcm_tail`, west
    side open, on its west edge). bias_tree_rb sits 15.4 um up, so that the two mirror rows meet: P2, one gate line vbp.
  - The neighbours keep today's short nets: ni / vbnc between vref_s2d_rb and bias_tree_rb, vbp between bias_tree_rb
    and vcm_rb, vcm between vcm_rb and bypass_rb. vref to its bypass capacitor runs about 200 um along the channel.
- **Free after the move:** R3 west of oa_core_pd (x 4 .. 100), R1 x 180 .. 250, R5 above pad_ref_rb.
- **Positions** snap to the 0.7 um routing grid when they are built.

## 4. Art

- The phase-3 rule stays: the art reserve x 380.5 .. 1189.5, y 18 .. 378 is free on every layer, Metal4 and Metal5
  included [V, script]. Both art pieces fit in it (papst_text 455 x 37 um, aloisius_art 137 x 207 um).
- The art's original boxes cannot all come back.
  - `aloisius_art` (70 .. 207.3, 103.2 .. 310) now overlaps both strips.
  - The original `papst_text` box (232 .. 687.25, 187.7 .. 225.05) is crossed by the two Metal5 spines (x 290 .. 325),
    as today's slot crosses it with nine Metal4 drops. If the owner wants papst_text back there, the spines move west
    of x 232 inside R3 (one more Metal4 crossing), and the blocks under it need the Metal4 shield.

## 5. vdd_5v0: slot pin to the strips

**Today (delivered slot_16)** [V for the via counts, I for the metal]:

| Segment | to s2d_slot | to d2s_slot |
| --- | ---: | ---: |
| Metal5 riser, 8 um | 0.39 | 0.39 |
| Metal5 trunk, 8 um (y 379 .. 387) | 5.92 | 5.60 |
| Via4 column, 12 vias | 0.38 | 0.38 |
| Metal4 drop, 1 um wide | 14.56 | 22.03 |
| tap Via3, 4 vias | 1.13 | 1.13 |
| Via2, 1 via | 4.50 | 4.50 |
| Metal2 to the pin | 0.2 | 0.2 |
| **total (Ohm)** | **27.07** | **34.21** |

**Proposed** [I]:

| Segment | to the input strip | to the output strip |
| --- | ---: | ---: |
| Metal5 pin pad + riser, 28.25 um wide (east zone, x 1246 .. 1274; Metal5 wider than 30 um needs slots, MSLOT5.1) | 0.12 | 0.12 |
| Metal5 top trunk, 19.5 um (y 378.5 .. 398), to the feed / spine | 2.16 | 1.93 |
| input: Metal5 feed plate, 28 um wide, down to the north-east corner | 0.09 | |
| output: Metal5 spine 15 um (x 310 .. 325) + Metal4 crossing under the vss spine + Metal5 plate (9.8 um) | | 1.21 |
| via stack Via4 / Via3 / Via2, 10 x 7.4 um, 192 vias per level | 0.07 | 0.07 |
| Metal2 + Metal3 landing | 0.03 | 0.03 |
| **total (Ohm), L_in 190 / L_out 235** | **2.47 (11.0x less)** | **3.35 (10.2x less)** |
| option: Metal4 under the trunk, x 312 .. 1190 | 1.91 (14.2x) | 2.80 (12.2x) |

- The brief asks for at least 4x and aims at 6x; the input path gets 11.0x. As built in step 3; the slot's DRC is 0
  with these shapes.
- Drop at the input strip's entry [I]: about 100 uA (pad part + s2d_slot, 5.0 V, DIGEST I1) x 2.47 Ohm = 0.25 mV.
  The rest of the slot's vdd_5v0 current shares the trunk east of x 317 (1.88 Ohm): about 0.1 .. 0.2 mV for 50 ..
  100 uA (not simulated in this round).
- Today: 100 uA x 27 Ohm = 2.7 mV plus the shared part. l2-input-pad estimated 2.4 mV at S01.
- The straight strap at the band's latitude (10 um, about 4.2 Ohm) is not used: it would cut the art reserve in two
  and lie in the input band.

**vss_5v0:**
- a Metal5 top trunk, 12.2 um (y 400 .. 412.2), with a step onto its pin;
- a 15 um Metal5 spine at x 290 .. 305, on Metal4 where it passes under the vdd_5v0 trunk;
- Metal5 plates to both strips' vss landings.

**vdd_3v3:**
- the bottom trunk (y 9 .. 17), extended west to s16_ctrl;
- a 2 um Metal4 strap up to the output strip's vdd3 landing.

**The blocks** tap the spines and trunks as today (taps, Metal4 straps, Via4 where they meet). Supplies of different
nets on one layer stay at least 1 um apart [V, script].

## 6. Stretto merges in my blocks (step 3)

Savings are along the row unless noted. One shared ring side saves 2.38 um (one contact row) or 2.88 um (two rows),
per l1-pmos-arrays P9, plus today's 2.1 um gap between cells. LU.7 is per merged n-well [I]:
- the ring contacts of the cells, less those of each shared side;
- over the PMOS gate area of the merged well.

| # | Block | Merge | Potential | Saves [I] | Latch-up |
| --- | --- | --- | --- | --- | --- |
| 1 | oa_core_pd + bias_dist_pd | **P1** (confirmed): one gate line PM \| A across the two blocks | vdd | 13.56 um of the row (cell: 238 um2) | merged well about 4.4 % (l1) |
| 2 | bias_dist_pd | A \| C, C \| D, D \| Bm: shared ring sides (P9) | vdd | 3 x 4.48 = 13.4 um | A + C + D + Bm: about 1500 contacts / 1504 um2 gate = 4.8 % |
| 3 | bias_dist_pd | the PMOS singles column joins Bm's n-well | vdd | 2.1 um + well spacing | inside the merged well |
| 4 | oa_core_pd | `l2s_su_oa` under PM: shared ring side | vdd | 4.48 um of height | 376 + 226 contacts / 274 um2 > 3 % |
| 5 | oa_core_pd | the PMOS singles (P8C, P2C, P0C, SVPG) join PM's well; the NMOS singles abut `oa_triode_slot`'s p-tap | vdd / vss | 2 x 2.1 um | LU.3: singles within 3.7 um of a tap (l1-nmos) |
| 6 | bg_core_pd | `pmos_bg_mirror` \| `pmos_bg_cascodes`: shared ring side | vdd | 4.48 um | 215 contacts / 248 um2 = 4.2 % |
| 7 | bg_core_pd | `l2s_su_bg` (released, 34.42 x 6.92) over M \| K (34.0 wide): shared ring sides; replaces the 67.3 um version | vdd | third row 67.3 -> 34.4 um long, 4.48 um of height | 32.7 % in the cell |
| 8 | bg_core_pd | `pnp8` without its outer ring (l1-passives P3) next to `bg_npair_slot`: N's ring and the block's tap serve both | vss | about 3.6 um | LU.3 from N's ring and the bottom tap |
| 9 | bg_core_pd | `bg_res` (bottom tap strip, l1-passives P1) under Q / N: one tap row | vss | about 3.2 um of height | |
| 10 | pad_ref_rb | **P2** (confirmed): pmos_tree_mirror \| pmos_vcm_tail as one gate line across bias_tree_rb and vcm_rb | vdd | 7.9 um of the row (cell: 84 um2) | about 3.4 % (l1) |
| 11 | pad_ref_rb | vref_s2d_rb \| bias_tree_rb (NMOS sides), vcm_rb \| bypass_rb (cap ring): shared p-tap | vss | 5.0 + 5.3 um | |
| 12 | vcm_rb | `l2s_rvcm` \| `nmirror_bd_slot` \| SPD: shared p-tap sides | vss | 3.4 + 2.1 um | |
| 13 | vcm_rb | `pmos_rb_tubs` one well on bt (P7, l1-pmos-arrays' cell) | bt | about 40 um2 | 15 % in the cell |
| 14 | bypass_rb | capb_vref \| capb_vcm: shared p-tap ring side | vss | 3.2 um | |
| 15 | bias_tree_rb, vref_s2d_rb | NMOS singles abut the arrays' p-tap rings (1.4 um gaps go) | vss | 1.4 um of height each | |
| 16 | s16_ctrl | `s16_ls5` repacked (l1-logic-macros P1); xgates stacked mirrored (logic-macros P2, mine) | | per l1-logic-macros | |

The four stretto cells were already broken up in phase 3 (2 Dec, `S16_CORE_PARTITION.md`) into single-device
primitives placed in the blocks that use them:

| Stretto cell | Outline | Became | Sum of outlines |
| --- | --- | --- | --- |
| `oa_nsmall_slot` | 13.66 x 18.31 (250 um2) | MC10, MS2 `l2s_n_w10l1`; SKS `l2s_n_w1l1`; MS3 `l2s_n_w0p5l2` (oa_core_pd) | 116 um2 |
| `bg_nsmall_slot` | 11.34 x 17.41 (197 um2) | MS2, SKS, MS3 as above (bg_core_pd) | 72 um2 |
| `nsw_rb_slot` | 10.24 x 9.31 (95 um2) | TGN, TDN (bias_tree_rb), SPD (vref_s2d_rb): `l2s_n_w1l1` | 39 um2 |
| `pmos_slot_switches` | 24.70 x 9.32 (230 um2) | PS0..PS2 `l2s_p_w4l1`, TSP, SPU (bias_dist_pd), SVPG (oa_core_pd), SPG (bg_core_pd): `l2s_p_w1l1` | 193 um2 |

Merges 3, 5, 15 and 16 are the remaining stretto of these singles: shared wells and tap rows with their neighbours.

## 7. Order of work (step 3, started 8 Dec)

1. Re-place the blocks with today's cells:
   - p3slot placement;
   - the two strips as reserved frames with the agreed pins;
   - the new supply network;
   - reroute, then DRC / LVS of the slot.
2. Swap in the l1 cells as they are pushed: P1 / P2 (rebuild oa_core_pd, bias_dist_pd, pad_ref_rb), `l2s_su_bg`,
   `s16_ls5`, pnp8 / bg_res. Before each, ask the l1 session for the current state (rule 10).
3. Put the strips' cells in when the pad sessions push them, then the final check and the hand-off with h-harness
   (step 4).

## 8. State, 8 Dec 18:00 UTC (claude/l2-slot fed6a5fe)

Built with every confirmed step-1 cell (migration 163a80d9; lock `R1` in `scripts/l2_slot/p3prims.py`):

| Block | Outline (um) | KLayout DRC | KLayout LVS | Magic DRC | netgen | LU (verdict) |
| --- | --- | --- | --- | --- | --- | --- |
| `s16_ctrl` | 121.8 x 57.98 | 0 | match | 0 | match | ok |
| `oa_core_pd` | 61.6 x 59.96 | 0 | dummy W only (XDN, XDMPL) | 0 | match | ok |
| `bias_dist_pd` | 175.28 x 33.08 | 0 | dummy W only (XDPOL) | 0 | match | ok |
| `bg_core_pd` | 113.6 x 58.55 | 0 | dummy W only (XDNP) | 0 | match | ok |
| `pad_ref_rb` | 248.08 x 55.32 | 0 | dummy W only (XMDM, in `vcm_rb`) | 0 | match | ok |
| sub-blocks `bias_tree_rb` / `vref_s2d_rb` / `bypass_rb` | 36.44 x 29.52 / 48.08 x 18.92 / 75.18 x 43.56 | 0 | match | 0 | match | ok |
| `vcm_rb` | 79.98 x 44.92 | 0 | dummy W only (XMDM) | 0 | match | one well 2.78 % alone; closed by the P2 joint in `pad_ref_rb` |
| `slot_16` (strips as placeholders) | 1274.27 x 412.71 | 0 | the same 5 dummy W, nothing else (reference without XS2D / XD2S) | 0 | netlists match with property errors (the same dummies); pins wait for the strips | ok |

- The negative test fails, as it must, in every block and in the slot.
- The five dummy W changes are sheet back-annotations (`BACKANNOTATION.md` section 5). The coordinator decides who
  edits the sheets.
- Open in my blocks:
  - logic-macros P2 (xgates stacked mirrored in `s16_ctrl`);
  - P9 shared ring sides (on request to l1-pmos-arrays);
  - the real strip cells, when the pad sessions push them (`STRIPS_DELIVERED` in `p3slotroute.py`; the strip LVS
    references come back then).
