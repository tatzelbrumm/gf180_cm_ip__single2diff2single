# Output pad strip cell `d2s_slot` (task R, step 3)

Task: `docs/launch/L2_REJOIN_STRETTO_TASK.md` (Decisions 8 Dec 17:20, Pace a395f552). Floorplan: `FLOORPLAN_REJOIN.md`.

**Delivery form:** the pad cell `gf180mcu_IOPadDiff2Single`, unchanged, plus this strip cell. The strip sits at slot
x = 0 in the output band y = 87.355 .. 162.355 um and abuts the pad cell's core edge; together they form one 75 um-wide
rectangle.

| | |
| --- | --- |
| layout | `macros/gf180mcu_IOPadDiff2Single/layout/klayout/strip/d2s_slot.gds.gz`: top cell `d2s_slot`, flat, PR boundary 0/0 = the outline |
| outline | **240.0 x 75.0 um** (18000 um2); the split `d2s_slot` was 155 x 135 = 20925 um2 |
| placement, pins | `d2s_slot.place.json`, `d2s_slot.terms.json` next to the GDS |
| build | `python3 scripts/l2_output_pad/build_strip.py` (deterministic; the l1 cells as on `migration` 163a80d9) |
| checks | `bash scripts/l2_output_pad/check_strip.sh`: results in `macros/gf180mcu_IOPadDiff2Single/verification/strip/`, summary `check_strip.txt` |
| render | `macros/gf180mcu_IOPadDiff2Single/render/d2s_slot_strip.png` |

![strip](../../../macros/gf180mcu_IOPadDiff2Single/render/d2s_slot_strip.png)

## Cells (this round's l1 changes)

| instance | cell | from | outline as placed |
| --- | --- | --- | --- |
| Xunits | `d2s_units4` P8b (two-row side taps on the tail rings) | l1-pmos-arrays ce2ee98f | 124.78 x 37.42, turned 270 deg (vinp / vinn end east) |
| Xdeg | `deg_r4_ab` P1 (bottom tap strip) | l1-passives 1387a28a | in the units' channel, turned with them |
| Xptails2, Xptails | `d2s_ptails2`, `pmos_d2s_bias_tails` P5 (1.0 um column gap) | l1-pmos-arrays 0e6b5012 | 21.72 x 22.52, 22.72 x 22.52 |
| Xncasc | `ncasc_d2s_pad` with 1 um end dummies; it replaces `d2s_ncasc2` (same devices and ports) | l1-nmos-arrays e171c992 | 39.34 x 15.12 |
| Xinv1, Xinv2 | `std_inv_2`, abutted at 3.36 um pitch (l1-logic-macros P4) | glue | 7.58 x 4.78 together |
| the others | as delivered: `pmos_d2s_loads`, `pmos_d2s_load_cascodes`, `nmirror_tree_pad`, `nsink_d2s_pad`, `d2s_nab_slot`, `d2s_pab_slot`, `d2s_pbpc`, `d2s_nmisc4`, `d2s_lsp2`, `d2s_lsn`, `d2s_edc`, `d2s_edn3`, `d2s_edp` | | |

**Back-annotation** (`BACKANNOTATION.md`, task R section): the fold-cascode dummies change from `d2s_ncasc2`'s to
`ncasc_d2s_pad`'s. No device changes.

## Placement (template T9 / a2 of the floorplan, from the actual outlines)

| section | x (um) | blocks |
| --- | --- | --- |
| west pin channel | 0 .. 3.5 | the 7 pad-cell nets; Metal2 stubs at x 0 .. 2 |
| A | 3.5 .. 25.2 | nab + pab (bottom), ptails2, lcasc (top), with two 7 um horizontal channels between them |
| channel | 25.2 .. 30.2 | the crossing nets to the lanes; the `ncasc_d2s_pad` fan-out (l1 / b) |
| lanes | 30.2 .. 155.0 | south: d2s_units4 + deg_r4_ab; north: ncasc_d2s_pad + pbpc, loads, tree |
| signal channel | 155.0 .. 159.0 | vinp / vinn / vref pickups (x 157.0) |
| columns | 159.0 .. 208.8 | nsink_d2s_pad + edp; d2s_nmisc4 + edn + the inverter pair |
| channel | 208.8 .. 212.8 | iref / en_3v3 / vdd3 pickups (x 210.8) |
| B | 212.8 .. 235.3 | bias tails, lsp2, lsn, edc |
| east zone | 236.0 .. 240.0 | Metal4 supply spines, landings, pins (no cells) |

The strip is 240 um long, not the floorplan's 226 um. At 235 um the router could not close the west end, where the seven
pad nets and the fold cascodes meet. It needed the 3.5 um west channel, the two channels in section A and the 5 um
channel after section A. l2-slot allows L <= 245 um.

## Interface (decided by l2-slot, 8 Dec 17:25; L = 240.0 sent 17:45)

- **West edge (x = 0):** the 7 pad-cell nets at the same pins as the delivered split (y = 75 - pad x), so the pad cell
  is unchanged:

  | net | en_hvd | vfb | vabp | a | vcn2 | b | vabn |
  | --- | --- | --- | --- | --- | --- | --- | --- |
  | y | 49 | 44 | 39 | 34 | 29 | 24 | 19 |

- **East edge (x = 240.0), Metal2 signal pins:** 0.38 um wide, from x 238.4 to the edge.

  | net | vinp | vinn | vref | iref | en_3v3 | en_3v3_b |
  | --- | --- | --- | --- | --- | --- | --- |
  | y | 18.25 | 23.75 | 29.25 | 34.75 | 40.25 | 45.75 |

  en_3v3_b has the pin but no connection inside, as before.
- **East edge supply landings:** Metal2 and Metal3, both reaching the edge.

  | net | y |
  | --- | --- |
  | vss | 0.3 .. 7.7 |
  | vdd3 (vdd_3v3) | 10.3 .. 13.0 |
  | vdd (vdd_5v0) | 67.3 .. 74.7 |

- **Layers:** the strip uses Metal1 .. Metal4 and no Metal5. Tim's Metal3 / Via2 keep-out (x < 4.52, slot y 102.4 ..
  147.3) is clear: the comb starts at x 5.0.

## Supplies and long nets

- **Metal3 comb:** 13 stripes along x, from x 5.0 to the east spines. Two vdd stripes lie exactly over the turned units'
  Metal2 vdd straps, with Via2 rows along them.
- **Feed:** two Metal4 spines in the east zone carry the comb (vdd x 236.0 .. 237.5, vss x 238.0 .. 239.5, Via3 onto the
  stripes of their net), and Metal4 ties at x 60 / 120 / 180 join the stripes of each net.
- **Ring taps:** Via1 + Via2 stacks where a stripe of the ring's net crosses the ring; the rings no stripe reaches are
  routed to a stripe.
- **Supply check** (`build_strip.supply_check`, KLayout connectivity over Metal1 .. Metal4): every supply ring and strap
  is on its landing's net.
- **Metal3 tracks in the comb gaps** carry the long nets:
  - vinp, vinn, vref, iref and en_3v3 run from their pickups to the east pins;
  - vdd3 runs from the east landing to its pickup;
  - en_hvd runs internally (x 27.7 .. 184.7, y 51.25).

## Checks (`check_strip.sh`, final layout)

| check | result |
| --- | --- |
| KLayout DRC, PDK deck, all decks but antenna | only the die-coverage rules (M1.4, M2.4, M4.4, M5.4, MT.3: one item each, the cell alone) |
| KLayout DRC, antenna | clean |
| Magic DRC, drc(full) | 11 x "MV Diffusion contact width < 0.23 um (CO.1 + 2 * CO.6)", the same known class as in the delivered split (15 there); nothing else |
| LVS, structural: Magic + netgen against the strip's reference (`netlist/layout/strip/d2s_slot_struct.spice`) | MATCH |
| LVS against the design netlist `d2s_slot` (+ the primitives' dummies) | circuits match uniquely |
| LVS, pad part (unchanged) + strip against `d2s_sys` | circuits match uniquely |
| latch-up (l2-slot's `lu_check.py`) | LU.3 12.78 um, LU.4 9.53 um (<= 15); LU.7 NMOS 6.5 %, PMOS 5.5 % (>= 3 %) |
| supply connectivity | 0 supply terminals off their landing's net |
| negative test: vinp and vinn pickups shorted by a Metal2 bar | MISMATCH, as required |

- The first negative test (the vinp pickup's Via2 removed) still matched: it only left the vinp pin floating, and
  netgen matched the circuits by topology. It was replaced by the short.
- No simulation in this round.

## Builder fixes found on the way (all in `build_strip.py`)

- **`ncasc_d2s_pad` buses:** vss, l1, b and vbnc are four Metal2 buses at 0.66 um pitch; the router cannot reach the
  inner two end-on. l1 and b get Metal2 extensions of 1.2 / 2.4 um at the west end.
- **Supply nets are never ripped up** during the signals' rip-up and reroute.
- **Supply route targets** start where the stripes start (x 5.0); one had ended west of its stripe.
- **Ring taps only on the ring's own metal.**
  - The shared tap code (`build_d2s_slot.SlotBuild.supplies_direct`) took the bounding box of a ring piece inside a
    stripe window. When a ring side touched the window by a few nm, the two vertical sides joined into one U-shaped piece,
    and a tap was placed across the cell's interior: in `d2s_edp` onto en_bd's Metal1, shorting en_bd to vdd.
  - The strip builder now removes slivers from the window and requires the via on the ring's metal.
  - The delivered split was LVS-clean, so it did not hit this, but the split builder has the same latent flaw.
- **Overlapping via arrays** (V3.1 / V3.2a) and same-polygon notches (M1.2a) are cleaned up.

## Open / possible gains

- **The units' resistor channel (`r_gap` 54 um)** holds deg_r4_ab (43.1 um with P1) and its 8 terminal routes. A
  shorter channel would shorten the strip 1:1 (estimate -4 um); it needs a routed trial.
- **`d2s_units4` in its raw form:** 36.72 x 124.08 instead of l1-pmos-arrays' finalized outline (+0.7 um each way).
- **P9 shared ring sides** (l1-pmos-arrays, on request): the PMOS cells that abut along x share a well potential only
  in section A.
- **Merge with the pad cell** into one long pad cell: possible as drawn (same width, abutting edges, no overlap), if Tim
  wants it.
