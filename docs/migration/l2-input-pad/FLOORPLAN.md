# Input pad floorplan: the amplifier does not fit the pad (session `l2-input-pad`)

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
