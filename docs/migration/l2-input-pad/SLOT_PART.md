# Slot part of the split input pad: `s2d_slot` (session l2-input-pad, 2026-12-03)

Sheet: `s2d_slot` of g2-input-pad's split (`claude/g2-input-pad` `98cbd21c`, accepted, not yet on `migration`). Box and
pins: l2-slot's specification (message of 05:04, recorded in `claude/l2-slot` `0ac80fac`, `scripts/l2_slot/p3slot.py`
`S2D_PINS`). Numbers: [V] measured, with the command and file named; [I] estimate.

- Layout: `macros/gf180mcu_IOPadSingle2Diff/layout/klayout/s2d_slot.gds.gz`, cell `s2d_slot`, **112 x 133 um** (compacted,
  section 5), PR boundary 0 0 112 133, placed R0 at slot_16 (4.2, 225.4). The first build, 150 x 140 um (`d062c2ed`,
  docs `ee02c918`), is the coordinator's accepted fallback; `build_slot.py --variant 150x140` rebuilds it.
- Builder: `macros/gf180mcu_IOPadSingle2Diff/scripts/layout/build_slot.py` (docstring = the method).
- Results: `macros/gf180mcu_IOPadSingle2Diff/verification/s2d_slot/RESULTS.txt`; renders `.../render/s2d_slot*.png`.

## 1. How it is built

- **Cells:** the slot part's primitives, as in the 155 um layout but with l1-nmos-arrays' merged-channel cells
  (`migration` `6b5bf901`). The sink form is `nsink_s2d_pad` (62.18 x 35.79). Three cells are pre-assembled by the
  builder, because the router could not reach their pins otherwise:
  - `s2d_m12`: `pmos_unit_array2_g50` (M1 M2) with `deg_r2_ab` in its channel and the source jogs. The resistor's body
    tie (vss) sits inside the array's channel. A Via1/Via2 stack and one Metal3 strap bring it to a Metal2 pad 1.0 um
    west of the array.
  - `s2d_cas`: `ncasc_s2d_pad`, whose ten buses are 0.66 um apart. The router's 0.40 um access jogs leave 0.27 um
    there, below the 0.28 um rule. Every other bus is extended 2 um out of the cell (even ones west, odd ones east),
    so the router meets pins 1.32 um apart.
  - `s2d_ld`: `pmos_s2d_loads` with its `lp` stub 1.5 um longer. Its pins are 0.70 um apart and 0.12 um off the
    router's grid, so the middle one had no access.
- **Routing:** l2-slot's glue-mode block router. The builder reads `scripts/l2_slot/s16_core.py`, `router.py` and
  `prims.py` at `eea9710f` into a git-ignored cache and imports them unchanged. The router works on a 0.70 um grid,
  treats the cells' metal as exact obstacles, and reaches Metal2 pins by L-shaped Metal2 jogs and Metal1 rings by Via1
  plus a Metal2 jog. Metal3 is kept out of the whole box. The compact layout routed every net on attempt 3 (failed nets first), with about 126 um2 of
  Metal1 and 1001 um2 of Metal2 (150 x 140: attempt 2, 111 / 1210 um2).
- **Finish:** primitives flattened into `s2d_slot` and their labels removed; the pin cells' labels kept. A notch
  fill per metal layer closes gaps below 0.27 um only where the filled piece touches a single polygon, so two
  polygons (two nets) are never joined. It removed the one M2.2a notch, 0.13 um wide, between a router pad and a pin
  stub of the same net.
- **Metal3 (where / why):** one strap, box x 85.91 .. 90.61, y 66.20 .. 66.58 (150 x 140: x 74.41 .. 79.11,
  y 74.20 .. 74.58). It is the 2-unit array's resistor tie,
  which is walled in on Metal1 / Metal2 inside the array's channel. l2-slot keeps Metal3 off the box (its message of
  05:23) and has the strap as an obstacle.

**Pins [V]** (box frame; `RESULTS.txt`):

| Edge | Pin | Position (um) | Shape |
| --- | --- | --- | --- |
| West (x 0) | `outn` / `outp` / `vbp` / `vcm` / `x` / `y` | y 86.955 / 81.955 / 69.985 / 67.155 / 61.955 / 56.955 (the pad pins' y) | Metal2 x 0 .. 1.2, 0.38 high, label at x 0.2 |
| South (y 0) | `iref` / `en_3v3` / `en_3v3_b` | x 15.05 / 25.55 / 50.75 (on l2-slot's 0.35 + 0.7 k grid) | Metal2 y 0 .. 1.2, 0.38 wide |
| South (y 0) | `vdd` / `vss` | x 73.55 .. 75.55 / 80.55 .. 82.55 (150 x 140: 119.05 .. 121.05 / 134.05 .. 136.05) | Metal2 y 0 .. 1.2, 2.0 wide |

The west edge is otherwise free of Metal2 / Via1 / Via2 in x 0 .. 0.6, and box y 76.5 .. 77.4 is free at the edge
(`vref`'s pad pin, l2-slot's). `en_3v3_b` is a port of the sheet that connects to nothing inside (fail-safe enable),
so its pin is a lone stub.

## 2. Checks [V]

| Check | Command | File | Result |
| --- | --- | --- | --- |
| KLayout DRC, PDK deck, all but density / antenna | `scripts/layout/run_checks.sh layout/klayout/s2d_slot.gds.gz s2d_slot netlist/lvs/s2d_slot_lvs.spice verification/s2d_slot` | `s2d_slot.drc.lyrdb` | 743 rules, **0 items** |
| KLayout DRC, all decks | same | `s2d_slot.drc_all.lyrdb` | density and fill rules only (M1.4 .. M5.4, MT.3, DCF.1b): chip level |
| Magic + netgen LVS | same | `magic_lvs/s2d_slot.lvs.out` | **match uniquely**, 51 devices |
| negative LVS | `lvs_magic.sh` with `negative/s2d_slot_wrong_u0_xy.spice` (unit u0's drains xc / yc swapped) | `negative/magic_lvs/` | MISMATCH, as it must |
| LVS reference = g2's sheet | `scripts/layout/lvs_equiv.py --top s2d_slot --rev origin/claude/g2-input-pad --ref netlist/lvs/s2d_slot_lvs.spice --out verification/s2d_slot/lvs_equiv` | `lvs_equiv/report.txt` | **EQUIV: MATCH**, 45 devices each side after the listed reductions |
| Latch-up | `scripts/l2_slot/lu_check.py --per-well` (`1e76e21b`) | `lu_check_per_well.md` | 11 n-wells and the substrate: all ok |
| Extraction | `scripts/layout/pex_magic.sh ... verification/s2d_slot/pex "vdd vss iref en_3v3 en_3v3_b vcm vbp x y outp outn"` | `pex/net_caps.md` | 242 capacitors, no floating node. Layout C: outp 64.3 (outn 9.5 of it), outn 72.9, x 49.5 (y 16.4 of it), y 47.5, vcm 63.2, vbp 143.7 fF |

A first negative test swapped `outp` / `outn` on the two CMFB units and still matched. That swap only exchanges the
two identical units, so it tests nothing. The test above changes the topology.

## 3. Bandwidth and phase margin with both parts' wiring [V]

Model: `verification/acceptance/models/gf180mcu_IOPadSingle2Diff_pexsplit.spice`, written by
`scripts/sim_l2/split_pex_model.py`. It holds the extracted pad part and the extracted slot part, joined as g2's
`s2d_sys` (vdd = DVDD, vss = DVSS), so the deck's 12-pin DUT is unchanged. The wiring between the parts is l2-slot's
and not drawn yet, so it is estimated [I]: 20 fF on each output (the ~100 um branch down l2-slot's lane to s16_ctrl,
the stubs, the switches) and 1 fF on x, y, vbp, vcm. Deck: the typical-corner copy (`deck_typ.py`),
`run_deck.py ... --model pexsplit --tag typ -p ac_params`.

| Quantity | Compact 112 x 133, 20 fF / output | Compact, 100 fF / output | 150 x 140, 20 fF / output | 155 um layout (`pex_typ`) | Limit |
| --- | --- | --- | --- | --- | --- |
| Closed-loop -3 dB bandwidth | **2.053 .. 2.072 MHz** | 1.874 .. 1.891 MHz | 2.000 .. 2.018 MHz | 1.816 .. 1.832 MHz | >= 1 MHz |
| Phase margin, differential (equivalent) | 89.1 deg | 89.2 deg | 89.1 deg | 88.2 deg | >= 60 deg |
| Phase margin, common mode (equivalent) | 75.5 deg | 76.7 deg | 75.0 deg | 75.0 deg | >= 55 deg |

Files: `verification/acceptance/results/pexsplit_typ/` and `.../pexsplit_typ_cw100/` (the compact layout). Going from
20 to 100 fF per output costs about 9 % of bandwidth. By linear extrapolation [I], several hundred fF more per output
would still meet 1 MHz, so l2-slot's branch to the switches is not critical. PSRR, CMRR and the closed-loop gain pass
in the same run (`summary.md`).

## 4. Compaction (coordinator 06:02; box confirmed by l2-slot 06:55) [V]

Compact placement (`build_slot.py`, variant `compact`, the default): the 2-unit array upright at the east side; the
outputs' cells (cascodes, load capacitors, load cascodes, pd switches) at its mid-height next to the pad pins; the sink
below them; the enable / switch cells along the south edge; loads, tree and IP at the top. The width is set by the top
row (loads 44, tree 30.5, array 24.1 um and gaps), the height by the west column. Same lower-left corner in the slot,
same west pins; south pins vdd / vss moved west of the array; l2-slot confirmed before the build. Routed on attempt 3;
the build reproduces the study exactly (flat XOR 0).

| | 150 x 140 (`d062c2ed`) | 112 x 133 (this) |
| --- | --- | --- |
| Box area | 21000 um2 | 14896 um2 (-29 %) |
| outp routed wire (router metal / 0.30 um, pads included, `.cache/s2d_slot_route_<variant>.json`) | about 352 um | about 303 um |
| outn routed wire | about 426 um | about 355 um |
| outp / outn layout C (extraction) | 71.8 / 85.6 fF | 64.3 / 72.9 fF |
| outp-outn coupling | 21.2 fF | 9.5 fF |
| all routed metal | 1321 um2 | 1127 um2 |
| f3dB, both parts extracted, 20 fF / output | 2.008 MHz | 2.061 MHz |

The outputs cannot get much shorter in this cell set: the 2-unit array has `outp`'s gate pin at one end and `outn`'s at
the other, about 121 um apart.

## 5. Open

- The pad part and s2d_slot wait (with g2-input-pad's split) for g1-test-decks' s2d_sys deck; then the full typical
  deck on the split model.
