# Logic and glue macros, gf180mcuD: lessons (companion to SKILL.md)

Written on 9 Dec 2026 by session l1-logic-macros. It records what this session learned from the glue library
(`macros/glue/`) and from the `s16_ls5` repack (task R P1). It covers cells that are taken from proven libraries
rather than drawn, mixed 3.3 V / 5 V composites, and blocks routed by a router. For cells drawn device by device,
SKILL.md (R1-R9) and the PMOS companion apply.

## L1. Take proven cells unchanged; wrap them, do not redraw them

The harness cells come from Tim Edwards's `gf180mcu_ocd_ip__biasgen` and `gf180mcu_ocd_ip__analog_switches`:
`xgate`, `level_shift_5v`, `hv_inv_1` and the analog switches. They are used byte for byte, and the source commit
is recorded. The Avalon 3.3 V standard cells are used the same way. A wrapper (`std_inv_2` = `inv_2` + `tap_2`)
adds only placement and labels.

- **To show a cell is unchanged:** XOR it against the source.
- **Departures need the owner's word.** Dropping a cell's tap ring, or moving its pins, departs from the proven
  layout; ask the owner first.

## L2. Standard-cell geometry: the bbox is not the pitch

Avalon cells sit on a 0.56 um site grid with a row height of 3.92 um. The n-well and implants overhang the cell by
0.43 um on each side, so the bbox of `std_inv_2` is 4.22 x 4.78 um while its pitch is 3.36 x 3.92 um.

- **Place by the PR boundary (0/0),** never by the bbox.
- **Avalon rows abut** with continuous rails. Mirror every other row (MX) so that neighbouring rows share a rail and
  an n-well.

## L3. LVS of standard-cell macros

- **KLayout LVS fails hierarchically on the Avalon cells.** In the layout the NMOS bulk is the substrate, not the
  VSS pin. Two ways round it:
  - compare a flat copy with the sub-cell labels dropped (`macros/glue`);
  - flatten the glue cells in the KLayout reference (`scripts/l2_slot/p3block.py`, `flatten_glue`).

  netgen keeps them as subcircuits.
- **`sak-lvs.sh -s <netlist>` does not append the standard-cell library.** `macros/glue/common.mk` appends it.
- **In KLayout CDL, MOS instance names must start with `M`.**

## L4. Sharing taps: the LU.7 guideline limits it before the distance rules do

`tap_2` has 3 n-tap contacts and 2 p-tap contacts (0.22 x 0.22 um each).

**Per cell:**
- `inv_2`: PMOS gate area 0.77 um2, NMOS 0.56 um2.
- `nand2_2` and `nor2_2`: PMOS 1.55 um2, NMOS 1.12 um2.

**The two limits:**
- **Distance** (LU.3 / LU.4, DF.13 / DF.14: 15 um MV, 20 um LV) would allow one tap per 30 um of row.
- **LU.7** (tap contact area above 3 % of the gate area, taken per merged n-well, as `lu_check.py --per-well` does)
  allows only one `tap_2` per 2 two-input cells, or per 5 inverters.

Count LU.7 per merged n-well before proposing tapless rows.

## L5. Mixed 3.3 V / 5 V composites: the spacing rules

| rule | value | what it governs |
| --- | --- | --- |
| NW.2b_MV | 1.7 um | n-wells at different potential, e.g. vdd_3v3 against vdd_5v0 |
| NW.2a_MV | 0.74 um | n-wells at equal potential; or merge them |
| DV.2 | 0.44 um | Dualgate to Dualgate; merge if closer |
| DV.3 | 0.24 um | Dualgate to unrelated COMP |
| DV.9 | none | no 3.3 V and 5 V PMOS in one n-well |

- **Do not leave a 1.7 um horizontal gap between a 3.3 V cell and a 5 V cell.** Place the 3.3 V cell beside the
  substrate (NMOS) half of the 5 V cell, so that the 1.7 um between the two wells is vertical.
  - In `s16_ls5` this put `std_inv_2`'s well top 1.735 um below the well of `level_shift_5v`.
  - The cell then shrank from 27.13 x 23.30 um to 18.90 x 17.00 um (−49 %).

## L6. Repack a routed block in the router's own flow

1. **Reproduce first.** Rebuild the existing block with the unchanged definition and XOR it against the committed
   GDS. Proceed only at XOR 0.
2. **Change only the placements, outline and port ranges,** then run the flow's full checks:
   - KLayout DRC and LVS, the negative LVS test, Magic DRC, netgen;
   - `lu_check`;
   - the render.
3. **Shrink the routing channel step by step** and let the router say when it cannot route any more. For `s16_ls5`,
   every channel from 3.5 um down to 0.35 um routed.
4. **Test abutment.** The block stage packs instances edge to edge, so check two instances with touching outlines
   in every orientation it may use: r0 r0, r0 MY, MY r0, and r0 MX top to top. Run KLayout DRC on each
   (`macros/glue/scripts/s16_ls5_abut.py`). Margins of 0.35 um sufficed here.

## L7. The router's outer track can leave the outline

`scripts/l2_slot/router.py` routes on a 0.7 um grid with tracks at 0.35 + 0.7 k. A Metal2 wire 0.4 um wide on the
last track stuck out 0.05 um past an outline of 18.7 um.

- **Check** that the bbox equals the boundary on 0/0.
- **Make the width a whole number of grid steps** (18.9 um = 27 steps). The ports then stay on the grid when the
  cell is placed at a multiple of 0.7 um.

## L8. Harness-cell pins and metal set how the block can use them

**Pins and metal inside the harness cells:**
- **`level_shift_5v`:** its `in_p`, `in_n` and `out` pins are on Metal3 (42/10). Metal2 fills its top and bottom.
- **The xgate's Metal2 lines** (vdd, ena_b, in, ena, out, vss) run across its whole width, so two xgates cannot abut
  side by side.

**What the block can do instead:**
- **Stack xgates vertically, mirrored,** so that they share the vdd or vss line.
- **Fill the seams:** the n-wells come 0.33 um apart and the Dualgates 0.17 um apart, so the block fills both.

**Plan routing access** from these cells' pin layers. SKILL.md's R10 (no long Metal2 pin lines) cannot be applied
inside an unchanged harness cell; it applies to the block's own routing.

## L9. R2 (two to four vias per connection) in routed blocks

The block router places single cuts. Its top-level routing in `s16_ls5` has 6 single Via1 connections (of 7) and
11 single Via2 connections (of 15).

`scripts/primitives/multivia.py` (l1-pmos-arrays) cannot fix this as it stands:
- it grows Via1 only;
- it checks against the metal of the flat cell it is given. In a hierarchical block, the sub-cells' metal must be
  added to the obstacles first.

**The clean fix is in the router:** two or more cuts where a connection is made. That fix is the router owner's
(l2-slot).
