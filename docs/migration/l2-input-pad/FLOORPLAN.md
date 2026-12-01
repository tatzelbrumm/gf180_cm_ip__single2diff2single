# Input pad floorplan (session `l2-input-pad`)

**Current plan (2026-12-01 22:55 UTC): the wide pad, section 0.** Sections 1 to 3 are the first fit check in the 75 um
pad and the slot split, superseded by the coordinator's decision of 22:20 UTC (COMMON_RULES section 2, "Wide pads").

## 0. Wide pad `gf180_cm_io__asig_in_w4_4` (155 x 350 um), whole amplifier in the pad

Base: `macros/gf180_cm_io/layout/gf180_cm_io__asig_in_w4_4.gds.gz` (`migration` @ 285e3be), room map
`macros/gf180_cm_io/docs/ROOM_AND_LAYERS.md` section 8. Pad-local um. [V] = read from the GDS by the commands named.

### 0.1 What constrains the placement [V]

- **Strips** EL x -38.0..-2.25 and EH x 77.25..113.0, y 66..348, 35.75 x 282 um each (device zone; Metal1/Metal2 free
  39 um wide). Supply bands on Metal3..Metal5 run across them: supply taps by Via2 anywhere.
- **Pad part** D0 (70 x 54.75, y 209.75-264.5), D1 (70 x 35, y 311.75-346.75), D2 / D3 (17.75 x 47.25 beside the
  resistor-and-diode block). **D0 is split on Metal2 by the bond-pad strap** (x 36.5-38.5, y 209.75 to the block): no
  cell with Metal2 across x 36.2-38.8 there, so `nsink_s2d_pad` (63.1 wide, buses over the full width) cannot go in D0.
- **Crossing the pad's side edges** (pad x 0 and 75): the VSS tap ring (COMP + Metal1, x 0-0.5 and 74.5-75) and the
  Metal2 rail straps (VDD x 0.75-1.95; DVDD x 72.1-72.9; DVSS x 73.3-74.1) block Metal1 and Metal2 almost everywhere.
  Metal2 crosses the **left** edge only at y 325-350; the right edge has no usable Metal1/Metal2 crossing.
- **Metal3 gaps between the rail bands** that run free over the whole 155 um (command: the gap scan in RUNLOG
  2026-12-01 22:55): y 66.0-69.5 (about 5 wires), 117.5, 125.5, 133.5, 197.5, 205.5, 229.5, 245.5, 253.5, 261.5, 285.5,
  293.5, 301.5, 309.5, 325.5, 333.5, 341.5, 349.4 (one 0.38 um wire each, 0.31 um from both bands). These carry every
  signal between EL, the pad part and EH (22 wires possible; 14 needed, below). Metal3 is otherwise not used.

### 0.2 Assignment

| Zone | Cells (outline w x h um) | Nets leaving the zone |
| --- | --- | --- |
| EL | `pmos_unit_array4` (A1, A2, F1, F2) regenerated with a 55 um channel holding `deg_r4_ab` (36.42 x 125.78); the sinks SX SY SXC SYC BN in a narrow form (asked from `l1-nmos-arrays`, at most 35 wide) | ana, vref, vcm, voutp, voutn (gates); x, y, xc, yc; vbn, vbp |
| EH | `pmos_unit_array2` (M1, M2, CMFB) with `deg_r2_ab` (22.54 x 125.78), `pmos_s2d_ip` turned upright (5.94 x 55.22), `ncasc_s2d_pad` (23.24 x 22.83), `nmirror_tree_s2d_pad` (32.2 x 26.63), `pmos_s2d_bias_tails` (26.48 x 22.52), `capl_pair` (25.76 x 15.77) | x, y, xc, yc, voutp, voutn, vcm, vbn, vbp, vcmfb, vbpc, ni, vbnc, en_b |
| D0 | `rtie_pair` (as built in `s2d_pad_in`); `nen_s2d_pad` (32.18 x 16.53) left of the bond-pad strap, `nsw_s2d_pad` (29.18 x 13.93) right of it | en_3v3, en_b, iref, ni, vbnc, voutp, voutn, vcm |
| D1 | `pmos_s2d_loads` (44.02 x 24.12) at x 1.5, `pmos_s2d_load_cascodes` (15.38 x 15.62) turned 180 degrees at x 55 | voutp, voutn, vcmfb, vbpc; outp / outn to the core edge right above |
| D2 | `pmos_s2d_pd_switches` with BPC (17.38 x 8.6) | en_3v3, voutp, voutn, vbpc, vcm |

Heights [I]: EL about 125.8 + 70 (sinks) + 3 channels of 6 = about 214 of 282; EH about 125.8 + 22.8 + 26.6 + 22.5 +
15.8 + 6 channels of 6 = about 250 of 282. Area of the primitive outlines about 13000 um2 against 20160 (strips) +
7960 (pad part).

**Everything fits** with this assignment once the narrow sink form exists. Without it, the fallback is
`nsink_s2d_narrow` (42.58 x 64.28) in the strip with 3.6 um less margin to the cell edge than the room map's 2 um
(not drawn; would need the harness maintainer's word on what the neighbouring fillers carry).

Gap wires (Metal3): EL-EH 9 (x, y, xc, yc, vbn, vbp, voutp, voutn, vcm; dropping into the pad part where a net is needed
there), EH-D0 3 (ni, vbnc, en_b), EH-D1 2 (vcmfb, vbpc). Core-side pins at the core edge of the pad part (`outp outn vcm
vref iref en_3v3 en_3v3_b`, task file); positions to `h-harness` when drawn. `en_3v3_b` stays unconnected inside
(g2-input-pad: not used). Substrate: the NMOS cells, `deg_r*_ab` and `capl_pair` are on DVSS; each gets an
`ISOSUB` (23/5) marker over its outline, as the pad's own DVSS devices have, so that Magic keeps their substrate apart
from the pad's VSS-tapped substrate.

## (superseded) First fit check, 75 um pad

Repository `tatzelbrumm/gf180_cm_ip__single2diff2single`, branch `claude/l2-input-pad`, 2026-12-01 18:05 UTC.
Inputs as on `migration` @ `3936a5c`: device table `docs/migration/g2-input-pad/DEVICES.md` v4, primitives of
`l1-pmos-arrays`, `l1-nmos-arrays`, `l1-passives`, room map `macros/gf180_cm_io/docs/ROOM_AND_LAYERS.md`.

## 1. Verdict [V]

Command: `python3 macros/gf180mcu_IOPadSingle2Diff/scripts/layout/fit_check.py` (repository root), output
`docs/migration/l2-input-pad/fit_check.txt`. It reads the outline of every primitive GDS and the free rectangles of the
room map.

| | um2 |
| --- | --- |
| amplifier core (`s2d_mpdda_pd`: unit array with `deg_r6` in its channel, sinks, cascodes, loads, load cascodes, `capl_pair`, output-tie switches) | 10545 |
| bias tree (`nmirror_tree_s2d_pad`, `pmos_s2d_bias_tails`) | 1441 |
| `nsw_s2d_pad` (tree switches and output ties), `rtie_pair` (clamp gate ties) | 508 |
| not drawn yet (estimate): `BPC`, enable cell `s2d_en` (`IN`, `IP` 1/50, `KP` 1/50) | 310 |
| **sum of primitive outlines** | **12805** |
| free device zone, default pad (D0 70 x 54.75, D1 70 x 35, D2 / D3 17.75 x 47.25) | 7960 |
| free device zone, resistor-and-diode block moved right (`cdm_right`: 37.25 x 137, 32.75 x 54.75, 32.75 x 35) | 8043 |
| **short by** | **4845 (default) / 4762 (cdm_right), about 60 % of the free area** |

Shape makes it worse: `pmos_unit_array6` (49.60 x 116.58 um) fits **no** free rectangle of either pad version, and
`nsink_s2d_pad` (63.10 x 39.53) fits only D0 of the default pad, the rectangle that the compact unit stack
(`pmos_unit_stack6` 49.60 x 68.08, only rotated) would also need. The two largest blocks cannot both be placed.

Stretto (shared rings, taps and wells) saves an estimated 10 to 15 % of the outlines (each primitive carries its own
ring of about 1.2 to 1.7 um per side) [I]: about 1300 to 1900 um2. Not enough.

The smaller steps the device table names do not close it either [I]: bias tree and enable into the slot -1750, load
capacitors out -406, stretto -1500: about 9150 against 7960 / 8043, and the shape problem stays. Dropping the
resistor-and-diode block gives one 70 x 137 um zone (about 9590 um2) at the cost of the CDM protection: still short
of the about 10500 um2 the core needs before stretto.

## 2. Proposal (ranked)

1. **Amplifier block next to the pad, not in it (recommended, fits).** One block `s2d_core` = `s2d_mpdda_pd` + bias
   tree + enable cell (+ `nsw_s2d_pad`), drawn from the primitives with stretto, about 10000 to 11000 um2 [I], placed
   outside the pad cell: in slot 16 outside the `papst_text` box (where `l2-slot` and the coordinator decide), or in
   the core margin behind the pad if the harness has one. The pad cell keeps the resistor-and-diode block where it
   is, the clamps with their gate ties (`rtie_pair`, RN / RP, needed in every option), and brings the protected node
   `ana` to the core edge on Metal2 as a new core-side pin.
   - Costs: one more pad-to-core net (`ana`, high impedance, gates of A1 / A2 only); the pad's CDM protection then
     sits at the pad end of that line, not at the gates. A local secondary protection at the block's input
     (`ppolyf_u_1k` series resistor of a few hundred ohms and two small diodes, about 100 um2) is advisable [I]. The
     harness view of the pad (`h-harness`) changes: pin `ana` added; `outp outn vcm vref iref en_3v3 en_3v3_b` move
     to the block.
   - Same electrical circuit as the schematic; nothing is re-derived.
2. **Amplifier in the pad, circuit cut by about half.** Not credible before 4 December: the unit array alone (5782 um2
   with its resistors) is 73 % of the free area, and the shape does not fit. Not pursued.
3. **The coordinator's fallback for 3 December 12:00:** the pad ships gutted and protected, with the clamp gate ties
   only. Option 1 contains this pad cell unchanged.

## 3. What this session builds meanwhile (assumption, stated at the top of `SUMMARY.md`)

Until the owner decides, this session builds what serves options 1 and 3 and does not depend on the decision:

1. `s2d_pad_in`: the gutted pad `gf180_cm_io__asig_in` (default, block in place) with `rtie_pair`, the joins of the
   eight `ng` stubs and the eight `pg` stubs, the ties to DVSS / DVDD, and `ana` on Metal2 to the core edge. Checked
   with Magic + netgen against `netlist/source/s2d_pad_in.spice`, KLayout DRC, and the contact check of
   `scripts/pad_gut/gut_pad.py`.
2. `s2d_core`: the amplifier block from the primitives, 70 um wide so that it can also stand directly behind the pad
   (same pitch), checked with KLayout DRC / LVS and Magic + netgen.
3. The top cell `gf180mcu_IOPadSingle2Diff` = both, joined by `ana`, for the block's LVS, extraction and test deck.
