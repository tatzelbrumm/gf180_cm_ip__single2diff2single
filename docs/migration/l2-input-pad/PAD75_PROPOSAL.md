# Input pad back in the 75 um gutted pad: proposal (session l2-input-pad, 2026-12-02, no layout yet)

Change of course, owner, 2 Dec 15:30 UTC (COMMON_RULES section 2): the pad is the standard 75 x 350 um
`gf180_cm_io__asig_in`, protection structures removed. What fits goes into the pad, the rest into the slot. The
155 um work is archived on `claude/archive-wide-pads-20261202`. Numbers: [V] = measured outlines of the drawn
primitives (`build_pad_wide.py --place-only`), room map `macros/gf180_cm_io/docs/ROOM_AND_LAYERS.md`; [I] = estimate.

## 1. Blocks and their drawn areas [V]

| Block (primitive) | Devices | Outline w x h (um) | Area (um2) |
| --- | --- | --- | --- |
| `pmos_unit_array4_g53` with `deg_r4_ab` in its channel | A1 A2 (input pair, gates `ana` / `vref`), F1 F2 (feedback, gates `outp` / `outn` / `vcm`), tails, 4 x 150 kOhm | 36.42 x 123.78 | 4508 |
| `nsink_s2d_el` | sinks SX SY SXC SYC, BN, 19 dummies | 34.78 x 93.53 | 3253 |
| `pmos_unit_array2_g50` with `deg_r2_ab` | M1 M2 (CMFB units) | 22.54 x 120.78 | 2722 |
| `pmos_s2d_loads` | LP LN D | 44.02 x 24.12 | 1062 |
| `nmirror_tree_s2d_pad` (turned) | NI NBP NBPC | 26.63 x 32.20 | 857 |
| `pmos_s2d_bias_tails` | BP PBN PBNC | 26.48 x 22.52 | 596 |
| `nen_s2d_pad` | IN, KP (2 x 1/25) | 32.18 x 16.53 | 532 |
| `ncasc_s2d_pad` | CX CY CXC CYC | 23.24 x 22.83 | 531 |
| `nsw_s2d_pad` | TGN TDN, output ties | 29.18 x 13.93 | 406 |
| `capl_pair` | CLP CLN (2 x 0.22 pF) | 25.76 x 15.77 | 406 |
| `pmos_s2d_ip` | IP (1/50) | 5.94 x 55.22 | 328 |
| `pmos_s2d_load_cascodes` | LPC LNC DC | 15.38 x 15.62 | 240 |
| `pmos_s2d_pd_switches` | TPP TPN TNP TNN, BPC | 17.38 x 8.60 | 149 |
| `rtie_pair` | RN RP (gate ties of the pad's clamps) | 9.80 x 10.40 | 102 |
| **Sum of outlines** | | | **15692** |

The 155 um layout used about 1.8 times this as device room for the primitives, routing and margins: 15692 um2 of
outlines in 28124 um2 of room (strips 2 x 10082 um2, pad part 7960 um2).

## 2. What fits the 75 um pad

Free room of the gutted pad: D0 70 x 54.75 (above the stubs, split on Metal2 by the PAD strap at x 36.5..38.5), D1
70 x 35 (under the core edge), D2 / D3 17.75 x 47.25 (beside the resistor-and-diode block), about 7960 um2 in all;
Metal1 / Metal2 only. Variant with the block moved 19.6 um right (`layout/variants/cdm_right/`, made and checked by
g1-pad-devices: LVS match, DRC coverage only, contacts identical): D0' 37.25 x 137 (one tall rectangle, x 2.5..39.75,
y 209.75..346.75), D1' 32.75 x 54.75, D2' 32.75 x 35, about 8040 um2.

**Must sit at the bond pad:** `rtie_pair`, the gate ties of the pad's clamps (the gutted pad is not protected without
them), 102 um2. It fits either variant (D0 at its stub bars, or D1' at the bars' right end).

**Should sit at the bond pad:** the input pair A1 A2, whose gates are the node `ana` behind the CDM resistor and
diodes. Kept in the pad, `ana` never leaves it and the CDM block protects gates a few um away. A1 A2 are drawn
together with F1 F2 in the 4-unit array, the shared unit cell.

| Option | In the pad | Fits? |
| --- | --- | --- |
| **B, recommended** | `rtie_pair` + the 4-unit array (A1 A2 F1 F2, 4508 um2) | **only in the cdm_right variant**: 36.42 wide in D0' (37.25), 123.78 + about 9 um of pin channels in its 137 um height [V for the outlines, I for the channels]. In the default pad no free rectangle holds it (the tallest is D0, 54.75 um). |
| B' | `rtie_pair` + a 2-unit array with only A1 A2 (`pmos_unit_array2_g50`, 22.54 x 120.78) | same: only in D0' (122 um tall); no gain over B in the default pad, so B is better (F1 F2 come along for 1786 um2 more) |
| A | `rtie_pair` only | yes, in either variant |
| (not) | the sinks too (`nsink_s2d_el` 34.78 x 93.53) | no: with the 4-unit array in D0' the rest of the pad (D1' 32.75 wide, D2' 35 tall) is too narrow |

Each unit has pins on both edges (north: u0_gp `ana`, u0_y, u1_gn `vref`, u1_x, u2_gp `outn`, u2_y, u3_gn `outp`,
u3_x; south: u0_gn `vref`, u0_x, u1_gp `ana`, u1_y, u2_gn / u3_gp `vcm`, u2_x, u3_y). In B the north channel lies
right under the core edge. The south channel's `x`, `y`, `vref`, `vcm` must climb past the array: a Metal2 lane of
about 2.5 um between the array (x <= 38.9) and the moved block's n-well (x 41.9), 4 tracks at 0.66 um pitch [I, to
be proven in layout]. `ana` goes from both channels to the moved block's `ana` stub (x 57) through D1'.

## 3. What moves to the slot

- **B:** sinks, fold cascodes, CMFB units M1 M2 with `deg_r2_ab`, loads, load cascodes, `capl_pair`, bias tree,
  bias tails, nsw, nen with IP, pd switches: 11082 um2 of outlines, about 20000 um2 with routing at the 155 um
  layout's density [I]. Placed right behind the pad in the slot, outside the art box (the art box is the slot's own
  circuits').
- **A:** everything except `rtie_pair`: 15590 um2 of outlines, about 28000 um2 with routing [I].

## 4. Signals across the pad's core edge (pad -> slot)

| | B (array in the pad) | A (only the gate ties in the pad) |
| --- | --- | --- |
| signals | `x`, `y` (fold nodes, to the sinks and cascodes), `vref`, `vcm` (from the slot's replica bias), `outp`, `outn` (feedback into F1 F2, the amplifier's outputs), `vbp` (tail bias) | `ana` |
| count | 7 | 1 |
| supplies | through the pad's rails as now (DVDD for the tails, DVSS for the resistors' bodies) | none in addition |
| impedance | `x`, `y` low (cascode sources, about 1/gm); `vref`, `vcm`, `vbp` low (driven bias); `outp`, `outn` high (dominant-pole nodes, rail-to-rail swing) | `ana` high (a gate node fed through the pad's CDM resistor from the outside world) |
| current | only the unit tails' currents through `x` / `y` (some 10 uA each [I]); no supply current through a signal pin | none |

Pin pitch: the core edge is free on Metal2 over the whole width from y 333.3 up (room map, section 2). The DVDD/DVSS
rail straps take x 72.1..74.1 up to y 341 / 348.4, so pins stay below x 71.8. Seven pins at 5 um pitch fit inside
the PDK pad's own Metal2 strip at the core edge, x 15.34..59.66, with room to spare. Who decides the positions:
h-harness (the custom pad class takes labelled Metal2 pins that reach y = 350).

## 5. Risks

- **A: the pad's input node leaves the pad.**
  - `ana` reaches the input gates in the slot over a long route. The CDM diodes stay at the pad, so the gates no
    longer sit right behind them. Gate-oxide protection under CDM is then a question for g1-pad-devices / ESD,
    especially if the slot's supply is the ring behind a switch.
  - The most sensitive node is routed past the slot's logic: coupling and added capacitance (about 0.1 fF/um,
    e.g. 30 fF over 300 um) [I].
- **B: the cdm_right variant is needed.**
  - Rule: "the resistor-and-diode block stays where it is unless a layout session must move it". It must be moved
    here; the owner's or coordinator's word is asked.
  - The array fills D0' to within 0.4 um per side. The south-channel lane (about 2.5 um, 4 tracks) and the routing
    of `ana` are unproven.
- **B: wiring capacitance on sensitive nodes.**
  - Outputs: `outp` / `outn` (dominant pole) run from the slot back into the pad. Their wiring capacitance lowers
    the bandwidth. The 155 um layout measured 1.82 MHz against 1 MHz needed with about 170 fF per output; keep the
    slot part right behind the pad.
  - Fold nodes: `x` / `y` add a non-dominant pole by their wiring capacitance (phase margin; measured 88 deg / 75
    deg with the 155 um wiring) [I].
- **Matching:** the input units (in the pad) and the CMFB units M1 M2 (in the slot) are far apart, as they already
  were in the 155 um layout (output common-mode error to be checked by Monte Carlo).
- **Coupling at the core edge:** in B, `outp` / `outn` (rail-to-rail) run next to `x` / `y` and `vref` / `vcm` at the
  core edge. Order them with `vref` / `vcm` / `vbp` between outputs and fold nodes, at 5 um pitch [I].
- **Pin count:** 7 in B, 1 in A, both well within the core edge. Not a risk.
- **The pad net itself (PAD) never leaves the pad** in either option. In A, `ana` (the post-CDM node) leaves it.

**Recommendation:** B (rtie_pair + the 4-unit array in the cdm_right pad), if the owner accepts the moved
resistor-and-diode block. Otherwise A, with an ESD review of the input gates in the slot by g1-pad-devices.
