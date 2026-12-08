# Re-joined output pad: floorplan proposal (task R, step 2; DRAFT 8 Dec, today's cells)

Task: `docs/launch/L2_REJOIN_STRETTO_TASK.md` (migration e269f33a), step 2: floorplan of the re-joined pad, proposal only,
no layout commits before the coordinator confirms the l1 state. **This draft uses today's cells** (the delivered
`d2s_slot`, gf180_cm_slot16 914eea3 = 7d37b47f). It is redone with the l1 reports of step 1 (due 9 Dec 10:00 UTC);
final due 9 Dec 20:00 UTC.

- **First draft (8 Dec afternoon, d7e388ce):** variant A, 239.3 um.
- **Evening:** variant **A2**, the same blocks in a better order, is shorter and has less wiring; it is now the proposal.

Script: `python3 scripts/l2_output_pad/plan_rejoin.py --variant A2 [--pack 20000]`. It gives block outlines, spacing
checks and a wire-length estimate; there is no routing and no layout file.

- The plan is written as rows and columns of blocks, so it follows new outlines by itself.
- `--ref <git ref>` reads the cell files at an l1 session's branch.
- `--sizes f.json` takes reported outlines (`{"<cell>": [w, h]}`).

Renders: `macros/gf180mcu_IOPadDiff2Single/render/plan_rejoin_A2.png` (the proposal), `plan_rejoin.png` (draft A),
`plan_rejoin_B2.png`.

![plan A2](../../../macros/gf180mcu_IOPadDiff2Single/render/plan_rejoin_A2.png)

## Shape

- **Pad cell:** `gf180mcu_IOPadDiff2Single`, 75 x 350 um, as delivered. In variants A / A2 its outline, its frame
  position (r270 at (26, 1918)) and the pad part inside it stay unchanged.
- **Strip cell:** the slot part, re-placed into a 75 um-wide strip at slot x = 0 in the output band
  y = 87.355 .. 162.355 um. It abuts the pad cell's core edge, so pad cell + strip form one 75 um-wide rectangle.
  - Its name stays `d2s_slot` (cell names are kept); its new outline is 75 x L.
  - Both cells have the same width, abutting edges and no overlap, so they can be merged into one long pad cell if
    Tim wants that.
- **Coordinates below:** u runs along the strip from the slot's west edge (u = slot x); v runs across it from the
  band's south edge (v = slot y - 87.355).

## Length, area, wiring (today's cells)

| | A2 (proposed) | A (first draft) |
| --- | --- | --- |
| strip length L | **229.8 um** | 239.3 um |
| strip area | 17233 um2 | 17950 um2 |
| fill (cell outlines 13478 um2) | 78.2 % | 75.1 % |
| HPWL, all non-supply nets | 3197 um | 3853 um |
| HPWL, signal nets (a, b, l1, l2, pl, pr, x, y, vfb) | 773 um | 927 um |
| re-joined rectangle | 75 x 579.8 um | 75 x 589.3 um |

Notes on the table:

- **Today's d2s_slot:** 155 x 135 = 20925 um2, 64 % fill. The coordinator's estimate was about 280 um.
- **deg_r4_ab** (1367 um2) stays inside the units' channel, as today.
- **Margins:** 1.0 um to the strip's long edges and 1.5 um between blocks. u 0 .. 2.0 is left for the pin stubs.
- **HPWL:** the half-perimeter of each net over the block centres and the pins (west pins at u = 0, slot-side ports at
  the east end), summed. It is a comparison number, not a route length.
- **Pure packing reference (`--pack`):** a rectangle packer that ignores signal flow (skyline packing under a local
  search, both orientations) finds 217.8 um for the same blocks. A2's signal-flow order therefore costs 11.9 um; A's
  costs 21.5 um. The area bound (all outlines plus gaps, no waste) is 200.8 um.

## Block order of A2 (west to east)

| section | u (um) | v | blocks (instance: cell, outline as placed) | why here |
| --- | --- | --- | --- | --- |
| pin stubs | 0 .. 2.0 | - | the 7 crossing nets | Tim's Metal3 / Via2 keep-out at u < 4.52, v 15.0 .. 59.9: no Metal3 there; the strip's comb starts east of it |
| A | 2.0 .. 25.8 | full width | Xnabs: d2s_nab_slot 15 x 17 (NCL FNL); Xptails2: d2s_ptails2 24 x 23 (PABN PCN2); Xlcasc: pmos_d2s_load_cascodes 20 x 21 (PCR); Xpabs: d2s_pab_slot 13 x 5 (FPL) | the drivers of the crossing nets vabn, vcn2, a and the vabp copy, next to their pins |
| south lane | 27.3 .. 151.4 | 1 .. 36.7 | Xunits: d2s_units4 124 x 36, turned, with deg_r4_ab in its channel | the unit array alone; its x / y run along its length under the north lane |
| north lane | 27.3 .. 149.9 | 38.2 .. 72.5 | Xloads: pmos_d2s_loads 23 x 34 (pl, pr, l2: next to lcasc); Xncasc: d2s_ncasc2 29 x 31 (l1, b; x / y from the units below); Xbpc: d2s_pbpc 6 x 9; Xtree: nmirror_tree_pad 59 x 27 (vbpc, vabp, vbn) | loads next to their cascodes in section A (pl / pr: 28 um, was 94); the fold cascodes above the units; bpc between the tree and the cascodes it biases |
| sink column | 152.9 .. 177.8 | 1 .. 65.7 | Xsink: nsink_d2s_pad 25 x 58, turned; on top Xinv1 / Xinv2 (std_inv_2) | sinks (x, y, vbn) at the units' east end, next to the tree |
| nmisc column | 179.3 .. 202.7 | 1 .. 72.6 | Xnmisc: d2s_nmisc4 23 x 59, turned (iref, ni, vbnc, en_hv, en_b); on top Xedp: d2s_edp 15 x 11 | nmisc next to the level shifter and to the iref port at the east end |
| B | 204.2 .. 228.8 | full width | Xptails: pmos_d2s_bias_tails 23 x 26; Xlsp: d2s_lsp2 19 x 14; Xlsn: d2s_lsn 16 x 13; Xedc: d2s_edc 14 x 14 + Xedn: d2s_edn3 9 x 10 | level shifter and en_delay next to the slot-side ports en_3v3 / en_3v3_b / vdd3; the en_delay trio (ed_x) within 25 um |

- **Lane order:** the best of 96 orders tried. These covered the four north-lane blocks in every order, the units in
  the south or north lane, and either column first, all at the same length. The score was HPWL with the signal nets
  counted three times.
- The positions of every block (u, v, slot y) are in the script's output.

## Where nets cross the edges

- **Pad cell to strip (slot x = 0):** today's seven nets at the same pad pins, so the pad cell is unchanged. They cross
  at slot y = 162.355 - pad x:

  | net | en_hvd | vfb | vabp | a | vcn2 | b | vabn |
  | --- | --- | --- | --- | --- | --- | --- | --- |
  | pad x | 26 | 31 | 36 | 41 | 46 | 51 | 56 |
  | slot y | 136.355 | 131.355 | 126.355 | 121.355 | 116.355 | 111.355 | 106.355 |

  - Inside the strip, section A meets them directly: ptails2 (v 19.4 .. 42.6) faces vabn / vcn2 / b / a.
  - vfb runs to the units' west end (2.3 um away).
  - vabp runs to the tree.
  - en_hvd runs from en_delay in section B, about 225 um on Metal2 (a static enable).
- **Slot side (proposal; l2-slot decides):** vinp, vinn, vref (units), iref (nmisc), en_3v3, en_3v3_b and vdd3
  (shifter).
  - **Default:** at the east end (u = L), where l2-slot re-places what is in the band today. vinp / vinn / vref then
    run about 80 um from the units' east end past the sink and nmisc columns.
  - **Alternative:** vinp / vinn / vref leave on the south edge (v = 0, slot y 87.355) right at the units' east end
    (u ≈ 150), and iref / en_3v3 / en_3v3_b / vdd3 on the east end or the north edge (v = 75, slot y 162.355) over
    the last 50 um.
- **Supplies:**
  - In the strip: a Metal3 comb along u, 2 um stripes at 5.5 um pitch across v (13 stripes, vdd / vss alternating),
    stopped east of the keep-out.
  - It is fed by the vdd_5v0 / vss_5v0 Metal4 straps of l2-slot, which cross the strip along v every 40 .. 60 um,
    with Via3 arrays.
  - The strip draws only the amplifier's bias currents. The output stage is fed by the pad's own DVDD / DVSS rails in
    the pad cell.
  - vdd_3v3 serves only the two std_inv_2 (sink column top).

## Conflicts in today's slot floorplan (from the brief; for l2-slot)

The strip occupies x = 0 .. 229.8, y = 87.355 .. 162.355:

| circuit | where it is today | conflict |
| --- | --- | --- |
| `s16_ctrl` | y 150.5 .. 212.6, x 8.4 .. 165.9 | overlaps the band's top 11.9 um |
| `bias_dist_pd` | y 101.5 .. 134.6, from x 179.2 | inside the band at x 179 .. 230 |
| `pad_ref_rb` | from y 151.2, from x 179.2 | overlaps the band's top |

Today's `d2s_slot` box below the band (x 4.2 .. 159.2, y 2 .. 87.35) becomes free.

## Variant B2: the pad cell takes section A

The brief allows rearranging the Miller capacitors and class-AB parts inside the pad cell if that shortens the strip.

- **The pad cell's free area** (today's pad part, at least 1 um from any Metal1 / Metal2 / active / poly / well):

  | zone | area | free | notes |
  | --- | --- | --- | --- |
  | D0 | 3815 um2 | 422 um2 | full: drive stubs, class-AB, Miller caps |
  | D1 | 2450 um2 | 1749 um2 | next to the core edge; cut up by the routing of the 7 pins |
  | D2 / D3 | 839 um2 each | 321 / 561 um2 | |

- **The move:** section A (1290 um2 of outlines) goes into D1, with the pin routing redone. The strip shortens by
  25.4 um to **204.4 um** (B2; HPWL 3063 um; pure packing reference 198.5 um). The first draft's order gives 214.0 um
  (B).
- **Cost:**
  - The pad cell's routing changes.
  - The crossing nets become en_hvd, vfb, vabp, b, l1, l2, pl, pr, vbpc and vbp (10 instead of 7); vabn, vcn2 and a
    then stay inside the pad cell.
  - Pad DRC, LVS, the ESD-contact check and LU must be rerun, and the harness pad view rebuilt.
- **Recommendation:** variant A2 (pad cell unchanged), unless the 25 um matter for l2-slot's floorplan.

## What the stretto and the l1 improvements can still take (estimate, to be replaced by the step-1 numbers)

- **Shared ring or tap segments where blocks abut across the strip:** A2 has 4 full-width boundaries (between A,
  the lanes, sink, nmisc and B). At 2 .. 3 um each, that is about 8 .. 12 um. The 3 boundaries inside the north lane
  do not shorten the strip, because the units set the lanes' length.
- **Single contact rows in the l1 cells (step 1):** a few percent of each outline; for the 124 um units, 3 .. 5 um.
- **Estimate:** variant A2 212 .. 220 um, variant B2 187 .. 195 um.
- **Not changeable here:** d2s_units4, 124 um along the strip. Its length sets the lanes; the north lane is 1.5 um
  shorter. Turning it across the strip would need 124 um of width. Splitting it is l1-pmos-arrays' decision (step 1).
  - If it were split into two 62 um halves stacked in both lanes, the lanes' other blocks would no longer fit beside
    them. It only pays if the cascodes, loads and tree get shorter too.

## Open, for the final version (9 Dec)

- **The l1 reports:**
  - the new outlines of pmos_d2s_loads, pmos_d2s_load_cascodes, d2s_units4, nmirror_tree_pad, nsink_d2s_pad,
    d2s_ncasc2 and the d2s_* cells;
  - which rings the block must supply.

  The plan is rerun with `--ref` / `--sizes`.
- **l2-slot:** where the slot-side ports and the Metal4 supply straps should be.
- **The owner / Tim:** two cells (pad + strip) or one long pad cell.
