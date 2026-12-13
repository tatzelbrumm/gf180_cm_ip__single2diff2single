# Back-annotation for the input pad schematic (session `l2-input-pad`)

Repository `tatzelbrumm/gf180_cm_ip__single2diff2single`, branch `claude/l2-input-pad`. For `g2-input-pad`: where the
layout `macros/gf180mcu_IOPadSingle2Diff/layout/klayout/gf180mcu_IOPadSingle2Diff.gds.gz` (wide pad, 155 x 350 um)
departs from the source netlists `macros/gf180mcu_IOPadSingle2Diff/netlist/source/*.spice` on `migration`. The layout's
LVS reference `macros/gf180mcu_IOPadSingle2Diff/netlist/lvs/gf180mcu_IOPadSingle2Diff_lvs.spice` (written by
`scripts/layout/write_lvs_netlist.py`) holds every item below as drawn; netgen matches it to the layout
("Circuits match uniquely", `verification/gf180mcu_IOPadSingle2Diff/magic_lvs/`).

| # | Item | Source netlist | Layout (as drawn) | Electrical effect [I] | Action for the schematic | xschem sheet (`macros/gf180mcu_IOPadSingle2Diff/schematic/xschem/`) |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Clamp gate ties RN, RP (`s2d_pad_in`) | body terminal DVSS | body on the substrate of the pad's free zone, which the pad's tap ring ties to VSS; one dummy stripe at each end (`rtie_pair`) | none (body of a poly resistor on field oxide) | body VSS; dummies optional | s2d_pad_in.sch (RN, RP) |
| 2 | Unit tails Ta, Tb | W 20 L 4 nf 2 | 4 fingers of 5 um (`pmos_unit_array*`, l1-pmos-arrays) | none | nf 4 (optional) | unit_r2.sch (Ta, Tb) |
| 3 | Units' split into arrays | one `unit_r2` per unit | A1 A2 F1 F2 in one 4-unit array (left strip EL), M1 M2 in a 2-unit array (right strip EH), about 110 um apart | CMFB units no longer matched to the signal units by placement; each unit's own a/b matching is unchanged | none (report: output common-mode error to be checked in Monte Carlo) | s2d_mpdda.sch (XA1 XA2 XF1 XF2 XM1 XM2) |
| 4 | Unit assignment inside the 4-unit array | - | A1 = u0, A2 = u1 (inner pair), F2 = u2, F1 = u3 | none | none | s2d_mpdda.sch |
| 5 | Degeneration resistors | 4 x 1 x 36.3 um per unit | the same in `deg_r4_ab` / `deg_r2_ab` (`deg_r2_ab` made here with l1-passives' `deg_r.py --units 2 --ab --dummies 1`), plus dummy stripes on DVSS | none | none | unit_r2.sch (R0..R3) |
| 6 | Sinks SX SY SXC SYC BN | SX/SY W 30 nf 5, SXC/SYC W 18 nf 3, BN 6 | `nsink_s2d_el` of l1-nmos-arrays (9 x 2 grid, 34.78 x 93.53 um): 17 active fingers W 6 L 6 (SX 5, SY 5, SXC 3, SYC 3, BN 1) and 19 dummy fingers (gate on vbn, source and drain on DVSS) | 19 dummies add gate capacitance on vbn (about 19 x 36 um2 of gate) [I] | none (dummies optional in the schematic) | s2d_mpdda.sch (SX SY SXC SYC; BN) |
| 7 | Loads LP LN D | W 24 L 4 nf 2 | 4 fingers of 6 um (`pmos_s2d_loads`) | none | nf 4 (optional) | s2d_mpdda.sch (LP LN D) |
| 8 | Enable keeper KP | W 1 L 50 (migration) | two W 1 L 25 in series (`nen_s2d_pad`, l1-nmos-arrays) | as g2-input-pad's v4.1 | already back-annotated by g2-input-pad (`5cb3d1d`) | s2d_en.sch (KP) |
| 9 | NMOS bulks | DVSS | DVSS through the cells' own p+ rings; each NMOS cell, `deg_r*_ab` and `capl_pair` stand in an ISOSUB (23/5) region, as the pad's own DVSS devices do | substrate under the amplifier tied to DVSS locally | none | every sheet with NMOS |
| 10 | `en_3v3_b` | port, not used | pin at the core edge, connected to nothing | none | none | gf180mcu_IOPadSingle2Diff.sch |
| 11 | Pad `ana` | internal | internal (no label); the `s2d_pad_in` stand-alone cell has it as a pin | none | none | s2d_pad_in.sch |
| 12 | Pad cell, tap ring (2026-12-02) | gutted pad `gf180_cm_io__asig_in_w4_4` | `gf180_cm_io__asig_in_wr4_4`: the VSS tap ring of 3LM_METAL_RAIL moved to the cell edges (x -40 / 115), its inner sides at x 0 / 75 removed (owner's rule of 03:20; `make_pad_lohi.py`) | substrate tie of the pad part and the strips by the outer ring only; rails and devices unchanged (pad LVS match, rails one net each) | none (layout of the pad cell, no device) | none |
| 13 | `vref` through `s2d_slot` (task R, 2026-12-08) | `vref` runs from the pad part to the slot beside `s2d_slot` | the strip `s2d_slot` (195 x 75 um at slot x 0 in the input band, `build_strip.py`) fills the band between the pad and the slot, so `vref` crosses it on Metal2 as a feed-through: pin at the west edge (y 45.0, from the pad) and at the east edge (y 42.0, to the slot), no device on it | wiring R and C of about 200 um of Metal2 on `vref` (a reference input, low impedance) [I] | DONE here: new port `vref` on `s2d_slot` (last in the port list), `s2d_sys` connects it; slot_16's `XS2D` must connect it to `s16_an_0_vref` (l2-slot) | s2d_slot.sch / .sym (pin `vref`, no device), s2d_sys.sch |
| 14 | ncasc end dummies (l1-nmos-arrays `e171c992`) | not in the source (dummies) | the narrow end dummies of `ncasc_s2d_pad`: W 4 L 2 nf 4 (was W 20), gate `vbnc`, the rest on vss | less gate capacitance on `vbnc` [I] | none | none |
| 15 | Six DDA units in the pad part (owner, 13 Dec) | XM1 / XM2 in s2d_slot | all six units in one block in the pad's left column: `pmos_dda_pairs6_narrow` (input pairs, 2 x 2 quads; u0 A1, u1 A2, u2 M1, u3 M2, u4 F1, u5 F2), `pmos_dda_tails6_narrow` under it, `deg_r6_slim` (ISOSUB, body on DVSS) at the bottom (`build_dda.py`) | CMFB units now matched with the signal units by placement (item 3 resolved) [I] | DONE: sheets and netlists, XM1 / XM2 in the pad part, xc / yc ports (5e599e47) | gf180mcu_IOPadSingle2Diff.sch, s2d_slot.sch, s2d_sys.sch |

The layout-forced changes for the sheets are items 1, 2, 5, 6, 7, 8 and 13 (13 done in the sheets on `claude/l2-input-pad`). Item 8 is already in g2-input-pad's v4.1.
Items 3, 4, 9, 10, 11, 12 and 14 need no change in a sheet.

Not changed: every W, L and device count of the source netlist (the LVS reference instantiates the primitives' own
netlists; their totals per device equal the source's).

## Wiring capacitance of the nets that cross on Metal3 (coordinator's condition, COMMON_RULES section 2)

Source: the layout's extraction (`scripts/layout/pex_magic.sh`, Magic, area + fringe + coupling capacitance, no
resistance), file `macros/gf180mcu_IOPadSingle2Diff/verification/gf180mcu_IOPadSingle2Diff/pex/gf180mcu_IOPadSingle2Diff.pex.spc`;
sums of all extracted capacitors on a net (wiring of the whole net, not only its Metal3 part; device capacitances
are in the device models, not here). Metal3 lengths from the builder's wire list. [V] for the numbers, [I] for the
judgement.

| Net | Impedance | Metal3 crossing (um) | Extracted wiring C (fF) | Largest parts |
| --- | --- | --- | --- | --- |
| outp (voutp) | high (output, dominant pole) | 189 | 169 | to outn 52, to DVSS 36, to DVDD 20 |
| outn (voutn) | high (output, dominant pole) | 176 | 179 | to outp 52, to DVSS 26, to DVDD 20 |
| vcm | gate input (driven from the slot) | 83 | 126 | to DVSS 21, to DVDD 20 |
| vcmfb | CMFB node (diode-connected, low) | 94 | see .pex.spc | |
| x, y, xc, yc | fold nodes (cascode sources, low) | 79 to 87 each | see .pex.spc | |
| vbn, vbp, vbpc | bias lines (low) | 79 to 99 each | see .pex.spc | |

For `g2-input-pad`: add about 170 fF per output to ground (split DVSS / DVDD as above) and 52 fF between the outputs
to the load in the simulations (the deck's load is 0.5 pF per output; the built-in load capacitors 0.22 pF each). [I]
For a load-compensated single stage this lowers the bandwidth by roughly the ratio of the loads (about 20 % against
0.72 pF) and does not lower the phase margin; the deck on the extracted netlist measures it (SUMMARY.md, "Deck").
