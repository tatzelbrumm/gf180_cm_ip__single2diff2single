# Re-joined output pad: floorplan proposal (task R, step 2; DRAFT 8 Dec, today's cells)

Task: `docs/launch/L2_REJOIN_STRETTO_TASK.md` (migration e269f33a), step 2: floorplan of the re-joined pad, proposal only,
no layout commits before the coordinator confirms the l1 state. **This draft uses today's cells** (the delivered
`d2s_slot`, gf180_cm_slot16 914eea3 = 7d37b47f). It is redone with the l1 reports of step 1 (due 9 Dec 10:00 UTC);
final due 9 Dec 20:00 UTC.

Script: `python3 scripts/l2_output_pad/plan_rejoin.py` (block outlines and checks; no routing, no layout file). Render:
`macros/gf180mcu_IOPadDiff2Single/render/plan_rejoin.png`.

![plan](../../../macros/gf180mcu_IOPadDiff2Single/render/plan_rejoin.png)

## Shape

- **Pad cell:** `gf180mcu_IOPadDiff2Single`, 75 x 350 um, as delivered: outline, frame position (r270 at (26, 1918)),
  and the pad part inside it unchanged in variant A.
- **Strip cell:** the slot part, re-placed into a 75 um-wide strip at slot x = 0 in the output band
  y = 87.355 .. 162.355 um. It abuts the pad cell's core edge, so pad cell + strip form one 75 um-wide rectangle.
  - Its name: `d2s_slot` (kept, as the cell names stay), new outline 75 x L.
  - Both cells have the same width, abutting edges and no overlap, so they can be merged into one long pad cell if
    Tim wants that.
- **Coordinates below:** u along the strip from the slot's west edge (u = slot x); v across it from the band's south
  edge (v = slot y - 87.355).

## Length and area (variant A, today's cells)

| | value |
| --- | --- |
| strip length L | **239.4 um** (coordinator's estimate: about 280) |
| strip area | 17957 um2 (d2s_slot today: 155 x 135 = 20925 um2) |
| cell outlines | 13478 um2 (+ deg_r4_ab 1367 um2 inside the units' channel, as today) |
| fill | 75.1 % (today 64.4 %) |
| margins | 1.0 um to the strip's long edges, 1.5 um between blocks; u 0 .. 2.0 for the pin stubs |
| re-joined rectangle | 75 x (350 + 239.4) = 75 x 589.4 um |

## Block order (west to east)

| section | u (um) | v lanes | blocks (instance: cell, outline) | why here |
| --- | --- | --- | --- | --- |
| pin stubs | 0 .. 2.0 | - | the 7 crossing nets | Tim's Metal3 / Via2 keep-out at u < 4.52, v 15.0 .. 59.9 (no Metal3 there; the strip's comb starts east of it) |
| A | 2.0 .. 25.8 | full width | Xnabs: d2s_nab_slot 15 x 17 (NCL FNL); Xptails2: d2s_ptails2 24 x 23 (PABN PCN2); Xlcasc: pmos_d2s_load_cascodes 20 x 21 (PCR); Xpabs: d2s_pab_slot 13 x 5 (FPL) | drivers of the crossing nets vabn, vcn2, a and the vabp copy, next to their pins |
| south lane | 27.3 .. 206.8 | v 1 .. 36.7 | Xncasc: d2s_ncasc2 29 x 31 (CX CY: b); Xloads: pmos_d2s_loads 23 x 34; Xunits: d2s_units4 124 x 36 (turned; deg_r4_ab in its channel) | fold cascodes next to b and to the loads; the unit array (vfb, vinp, vinn, vref) ends at the east end |
| north lane | 27.3 .. 206.6 | v 38.2 .. 74 | Xtree: nmirror_tree_pad 59 x 27 (NABP: vabp); Xsink: nsink_d2s_pad 58 x 25; Xnmisc: d2s_nmisc4 59 x 23 (iref); in their spare width: Xinv1 / Xinv2 (std_inv_2), Xbpc: d2s_pbpc, Xedn: d2s_edn3 | bias tree opposite the cascodes it biases; the sinks opposite the units (x, y); nmisc (iref) toward the east end |
| B | 208.3 .. 238.4 | full width | Xptails: pmos_d2s_bias_tails 23 x 26; Xlsp: d2s_lsp2 19 x 14; Xlsn: d2s_lsn 16 x 13; Xedc: d2s_edc 14 x 14; Xedp: d2s_edp 15 x 12 | level shifter and en_delay next to the slot-side ports en_3v3 / en_3v3_b / vdd3; bias tails next to the units' tails |

The two lanes end within 0.2 um of each other. Positions of every block (u, v, slot y): `plan_rejoin.py` output.

## Where nets cross the edges

- **Pad cell to strip (slot x = 0):** the seven nets of today, at the same pad pins, so the pad cell is unchanged.
  They cross at slot y = 162.355 - pad x:

  | net | en_hvd | vfb | vabp | a | vcn2 | b | vabn |
  | --- | --- | --- | --- | --- | --- | --- | --- |
  | pad x | 26 | 31 | 36 | 41 | 46 | 51 | 56 |
  | slot y | 136.355 | 131.355 | 126.355 | 121.355 | 116.355 | 111.355 | 106.355 |

  - Inside the strip, section A meets them directly: ptails2 (v 19.4 .. 42.6) faces vabn / vcn2 / b / a.
  - vabp runs to the tree; en_hvd runs from en_delay in section B, about 230 um on Metal2 (a static enable).
- **Slot side (proposal; l2-slot decides):** vinp, vinn, vref (units), iref (nmisc), en_3v3, en_3v3_b and vdd3 (shifter)
  at the **east end** (u = L), where l2-slot re-places what is in the band today. Alternative: the same ports on the
  north edge (v = 75, slot y 162.355) over the last 40 um, if s16_ctrl / pad_ref_rb go north of the band.
- **Supplies:**
  - In the strip: a Metal3 comb along u, 2 um stripes at 5.5 um pitch across v (13 stripes, vdd / vss alternating),
    stopped east of the keep-out.
  - Fed by vdd_5v0 / vss_5v0 Metal4 straps of l2-slot crossing the strip along v, every 40 .. 60 um, with Via3 arrays.
  - The strip draws only the amplifier's bias currents. The output stage is fed by the pad's own DVDD / DVSS rails in
    the pad cell.
  - vdd_3v3 only for the two std_inv_2 at the east end.

## Conflicts in today's slot floorplan (from the brief; for l2-slot)

The strip occupies x = 0 .. 239.4, y = 87.355 .. 162.355:

| circuit | where it is today | conflict |
| --- | --- | --- |
| `s16_ctrl` | y 150.5 .. 212.6, x 8.4 .. 165.9 | overlaps the band's top 11.9 um |
| `bias_dist_pd` | y 101.5 .. 134.6, from x 179.2 | inside the band at x 179 .. 239 |
| `pad_ref_rb` | from y 151.2, from x 179.2 | overlaps the band's top |

Freed: today's `d2s_slot` box below the band (x 4.2 .. 159.2, y 2 .. 87.35).

## Variant B: the pad cell takes section A

The brief allows rearranging the Miller capacitors and class-AB parts inside the pad cell if that shortens the strip.

- **The pad cell's free area** (today's pad part, at least 1 um from any Metal1 / Metal2 / active / poly / well):

  | zone | area | free | notes |
  | --- | --- | --- | --- |
  | D0 | 3815 um2 | 422 um2 | full: drive stubs, class-AB, Miller caps |
  | D1 | 2450 um2 | 1749 um2 | next to the core edge; cut up by the routing of the 7 pins |
  | D2 / D3 | 839 um2 each | 321 / 561 um2 | |

- **The move:** section A (1290 um2 of outlines) into D1, with the pin routing redone. That shortens the strip by
  25.3 um, to **about 214 um**.
- **Cost:**
  - The pad cell's routing changes.
  - The crossing nets become en_hvd, vfb, vabp, b, l1, l2, pl, pr, vbpc and vbp (10 instead of 7). vabn, vcn2 and a
    then stay inside the pad cell.
  - Pad DRC, LVS, ESD-contact check and LU must be rerun, and the harness pad view rebuilt.
- **Recommendation:** variant A (pad cell unchanged), unless the 25 um matter for l2-slot's floorplan.

## What the stretto and the l1 improvements can still take (estimate, to be replaced by the step-1 numbers)

- **Shared ring or tap segments where blocks abut along u:** about 6 abutments x 2 .. 3 um = 12 .. 18 um.
- **Section B:** edp cannot go elsewhere today. It forces an extra 7.6 um, which goes if a lane's spare width grows by
  0.6 um.
- **Single contact rows in the l1 cells** (step 1): a few percent of each outline.
- **Estimate:** variant A 215 .. 225 um, variant B 190 .. 200 um.
- **Not changeable here:** d2s_units4 (124 um along the strip). Its length sets the lanes. Turning it across the
  strip would need 124 um of width; splitting it is l1-pmos-arrays' decision (step 1).

## Open, for the final version (9 Dec)

- The l1 reports: new outlines of pmos_d2s_loads, pmos_d2s_load_cascodes, d2s_units4, nmirror_tree_pad, nsink_d2s_pad,
  d2s_ncasc2 and the d2s_* cells, and which rings the block must supply.
- l2-slot: where the slot-side ports and the Metal4 supply straps should be.
- The owner / Tim: two cells (pad + strip) or one long pad cell.
