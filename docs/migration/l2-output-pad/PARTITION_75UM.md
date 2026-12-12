# Output pad split: pad part and slot part (session l2-output-pad, 2026-12-03, proposal, revision 2)

Owner, 2026-12-03 (via the coordinator): "for now, split the output pad", as the input pad was split. The pad part
goes on the standard 75 x 350 um gutted pad `gf180_cm_io__asig_out` (no absorbed fillers). The rest becomes a compact
slot block. "For now" means the split stays reversible: every device and connection of the amplifier stays.

The 155 um layout (`cfefa3e2`, merged as `migration` 5b46acea) stays on this branch and on `migration` until the split
is merged.

**Base:** `migration` @ `ffecbeec`:
- g2-output-pad's sheets (`macros/gf180mcu_IOPadDiff2Single/schematic/xschem/`, netlist
  `netlist/source/gf180mcu_IOPadDiff2Single.spice`);
- the l1 cells as merged;
- the cell areas of the 155 um layout.

**This revision follows the coordinator's inputs of 3 Dec, 11:20-11:41 UTC:**
- **Rulings:**
  - up to 7 crossing nets;
  - prefer a cut that adds no devices; `en_bd` crosses if it must; added devices are listed with their reasons;
  - no keepers: the sequencing rule is the operating limit;
  - back-powering through SA with the slot's 5 V off stays a risk with options (a) and (b). g2-output-pad simulates
    them after the partition is fixed, and the owner decides.
- **Inputs:**
  - l2-slot's box for `d2s_slot`;
  - Tim's Metal3 strip at the slot's west edge;
  - 12:22: the pins shifted by 6 um to pad x 26 .. 56, to lie inside the box.

Revision 1 (`21abc351`) proposed a cut with five added devices. It is kept here as option (c) of risk 4. This file
replaces the stopped 2 Dec version (`4ebc5340`).

[V] = verified (command or file named), [I] = inferred, [U] = unverified. **No layout before the coordinator accepts.**

## Summary

**Proposed, per the rulings: cut G7.**
- **Pad part:** the pad's own output stage (OP, ON and the replica legs RP1 / RN1), the Miller capacitors with their
  2 kOhm stages, and the output-gate clamps SA / SB.
- **Added devices:** none.
- **7 crossing nets:** `en_hvd en_bd vfb dabp a dabn b`.
- **The output stage stays on the pad side.** No output current crosses, and the pad net never enters the slot, so
  the slot needs no wide pad-net stub. In the normal case, ring and slot powered, the split is exact: gain, offset,
  I_Q, I(DVDD), loop and headroom all equal the unsplit netlist.

**Condition: G7 is fail-safe only under option (a)**, "slot 5 V on whenever the ring is up".
- With the slot's 5 V gated off and the ring up, the pad part has nothing of its own to hold the clamps. `en_hvd` and
  `en_bd` are undriven.
- `en_bd` stays low, so SB is off. `b` then floats up and turns ON on, while the slot-side PMOS drain on `a` (XPCR, in
  the gated n-well) pulls the OP gates down.
- The table models the slot's dead domain as a resistor `rload` and forces the pad through 1 kOhm. It gives the worst
  current through the disabled pad over sources of 0 V, 1 V and DVDD:

| Cut (crossing nets) | added devices | 10 kOhm, 3.0 V | 10 kOhm, 5.5 V | 1 kOhm, 3.0 V | 1 kOhm, 5.5 V |
| --- | --- | --- | --- | --- | --- |
| today, unsplit | — | 0 | 0 | 0 | 0 |
| **G7** (`en_hvd en_bd vfb dabp a dabn b`) | 0 | 2.9 mA sunk | 0.72 mA sourced | 2.9 mA sunk | **5.4 mA sunk** |
| G (`en_hvd vfb dabp a dabn b`) | 4: inverter, pull-down | 3.2 uA | 0.72 mA sourced | 0.12 mA sourced | **5.1 mA sourced** |
| G+AB (`en_hvd vfb vabp a vcn2 b vabn`) | 4: inverter, pull-down | 0 | 0.02 uA | 64 uA sourced | 2.5 uA |
| **(c) G+AB + XPS** (same 7 nets) | 5: inverter, pull-down, pass switch | **0** | **0** | **0** | **0** |

"Sunk" means into the pad from a source at 1 V or DVDD (ON on); "sourced" means out of the pad into 0 V (OP on). Each
row is the worst of the three sources.

**Options for the dead-slot case** (risk 4), for the owner:
- **(a) Rule: the slot's 5 V is on whenever the ring is up.** G7 needs no change. It joins the existing sequencing
  rule (no keepers).
- **(b) A weak pull-up instead of SA.** It acts on `a` only. In G7, `b` floats up through the slot as well, so (b)
  also needs something on `b` or `en_bd` in the pad. That is an added device. [I] A weak pull-up holds `a` less
  firmly than SA, and SA already sags with a loaded dead domain. g2-output-pad simulates (a) and (b).
- **(c) Circuit fix, holds without a rule.** Cut G+AB with a local inverter, a pull-down on `en_hvd` and a pass switch
  on `a` (section "Option (c)"). It adds 5 devices and needs 4 cells divided. Simulated: the pad stays off and nothing
  back-powers the slot, for both loads and both supplies. In the normal case its phase margin is within 0.1 deg of G7's
  without lines, and 0.2-1.0 deg lower with lines of 250 um to 2 mm.

## Cells and sheets (G7)

| Part | Cell = sheet (layout follows sheets) | Content (instances of today's sheets) | Ports |
| --- | --- | --- | --- |
| pad part | `gf180mcu_IOPadDiff2Single` (unchanged name: the cell the frame places; h-harness regenerates its views) | `Xpad`, the gutted pad `gf180_cm_io__asig_out`: standard, 75 x 350 um; OP 10 fingers / 600 um, ON 6 / 222 um, RP1 = `prep` 120 um, RN1 = `nrep` 74 um, CDM block. `XSPA XSPB` (`d2s_sp2k`), `XCMA XCMB`. Out of `d2s_mpdda_pd`: `XSA XSB` | `DVDD DVSS VDD VSS pad` + core edge `en_hvd en_bd vfb dabp a dabn b` (12) |
| slot part | `d2s_slot` (new sheet, new layout cell in `macros/gf180mcu_IOPadDiff2Single/`) | level shifter `XI1 XI2 XM1..XM10 XIEP XIEN`, `XPDE1 XPDE2`, `Xt bias_tree_pd`, `XED en_delay`, and the rest of `d2s_mpdda_pd`: units `XA XB XC1 XC2`, sinks `XSX XSY`, cascodes `XCX XCY`, mirror `XPL XPR XPCL XPCR`, class-AB control `XABP XNCA XABN` with the copy `XFPL XNCL XFNL`, replica halves `XRP2 XRN2`, clamps `XSABP XSABN` | `vdd vss vdd3 vinp vinn vref iref en_3v3 en_3v3_b` + `en_hvd en_bd vfb dabp a dabn b` (16) |
| system wrapper (simulation, decks) | `d2s_sys` (sheet only, no layout cell) | `Xpad gf180mcu_IOPadDiff2Single` + `Xslot d2s_slot`, `vdd = DVDD`, `vss = DVSS`, `vdd3 = VDD` | the deck's 11 pins today: `DVDD DVSS VDD VSS pad vinp vinn vref iref en_3v3 en_3v3_b` |

How the parts connect in `slot_16`:
- `vdd` / `vss` are the slot's `vdd_5v0` / `vss_5v0`.
- `vdd3` is the slot's `vdd_3v3`. It feeds only the level shifter's two input inverters, which today sit on the pad's
  always-on `VDD`.
- `vinp vinn vref iref en_3v3 en_3v3_b` become slot nets and are no longer pad pins, as for the input pad.
- `en_3v3_b` is a lone stub inside `d2s_slot`; it is unused today as well.

How `d2s_slot` takes the rest of `d2s_mpdda_pd`, flattened or as a reduced sub-sheet, is g2-output-pad's choice.

The decks switch their DUT to `d2s_sys` (g1-test-decks), with the same 11 pins.

Reverting the split means putting `d2s_slot`'s instances back into the pad sheet; the wrapper and its pins stay.

[V] The regrouping changes no device and no connection: `sim_split_cut.py` section 1, cut G7, both supplies. Gain,
offset, I_Q, I(DVDD), loop gain, crossover, phase margin and bandwidth are identical to the source netlist.

**Cells to divide (G7):** `d2s_psw3` (SA SABP BPC) → SA (pad) and SABP + BPC (slot). Every other cell stays whole.

## What goes into the pad, what moves (areas)

Drawn cell areas are the bounding boxes of the cells in the 155 um layout [V]. They were read with KLayout from
`macros/gf180mcu_IOPadDiff2Single/layout/klayout/prims/` and the l1 libraries named in `build_wide.py` (`B.PLACE`);
the 26 placed cells total 16900 um2. Cells that must be divided are estimated by device width [I].

| Block | Devices | Cells today (um2) | G7 | option (c) |
| --- | --- | --- | --- | --- |
| output stage, replicas, CDM block | OP, ON, RP1, RN1, R1-R4, diodes | the gutted pad itself | pad (no free room used) | pad |
| Miller capacitors, 2 kOhm stages | XCMA XCMB, XSPA XSPB | `d2s_cma` 697, `d2s_cmb` 697, `d2s_rsa` 62, `d2s_rsb` 62, `d2s_dio` 50 | pad, 1568 | pad |
| output-gate clamps | XSA, XSB | from `d2s_psw3` (118), `d2s_nsb` 30 | pad, about 70 | pad |
| class-AB control, replica halves, their clamps | XABP XRP2, XNCA XABN XRN2, XSABP XSABN | `pmos_d2s_classab_tubs` 199, `nab_d2s_pad` 405 (both with the copy branch), parts of `d2s_psw3`, `d2s_nmisc3` | slot | pad, about 340 (cells divided) |
| added devices | XPIP XPIN, XPDH1 XPDH2, XPS | none | none | pad, about 230 [I] |
| front end | XA XB XC1 XC2 with `deg_r4_ab` | `d2s_units4` 4432, `deg_r4_ab` 1367 | slot | slot |
| fold sinks, cascodes | XSX XSY, XCX XCY | `nsink_d2s_pad` 1456, `d2s_ncasc2` 913 | slot | slot |
| mirror and its cascodes | XPL XPR XPCL XPCR | `pmos_d2s_loads` 784, `pmos_d2s_load_cascodes` 419 | slot | slot |
| bias tree, small devices | `bias_tree_pd`, TGN TDN TDI IEN BNC DC1-3 PDE1-2, BPC | `nmirror_tree_pad` 1609, `pmos_d2s_bias_tails` 596, `d2s_ptails2` 555, `d2s_nmisc3` 1477 | slot | slot |
| `en_delay`, level shifter | XED; XM1-XM10, XIEP XIEN, XI1 XI2 | `d2s_edc` 189, `d2s_edn3` 88, `d2s_edp` 171; `d2s_lsn` 213, `d2s_lsp2` 269, 2 x `std_inv_2` 40 | slot | slot |
| **total** | | **16900** | **pad about 1640, slot about 15260** | **pad about 2230, slot about 14900** |

**Pad part, in the free zone D0-D3.**
- The free zone totals 7960 um2, Metal1 / Metal2 only (`macros/gf180_cm_io/docs/ROOM_AND_LAYERS.md`); D0 alone is
  70 x 54.75 um.
- The CDM block stays in place: the standard `asig_out`, not the input pad's `cdm_right` variant.
- [V] In the 155 um layout the pad cell's base sits at x 0 .. 75, and these parts are placed in D0 at these pad
  coordinates: `Xcma` (2.6, 237.8), `Xcmb` (46.2, 237.8), `Xrsa` (29.65, 250), `Xrsb` (39.0, 250), `Xdio`
  (31.6, 228), `Xnsb` (63.35, 213).
- G7's pad part is these, plus SA; `nab`, `tubs` and the rest of `psw3` leave D0.

**Slot part `d2s_slot`, about 15260 um2 of cells (G7).** In the box l2-slot offers this needs 73 % fill (155 x 135) or
68 % (155 x 145). `s2d_slot` reached 74 % (11000 um2 of cells in 112 x 133) [I].

## The 7 signals across the pad's core edge (G7)

DC values are from an operating point of the source netlist at typical, 27 C, vd = 0, 1 kOhm from the pad to vref =
1.0 V. Each value pair is DVDD = 3.0 / 5.5 V [V].

| Pin | Net | Driven by | DC; swing | Impedance; DC current on the line | Why it crosses | Slot end | Pad end |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `en_hvd` | en_hvd | slot: `en_delay` stage XD3 (2 / 0.7 um P, 1 / 0.7 um N) on `vdd_5v0` | 0 or DVDD; switches only at enable / disable | logic; none | gate of the OP-gate clamp SA, which must sit at the OP gates; `en_delay` needs `vbp` and `en_b` (slot) | XD3 output, XSABP gate | XSA gate |
| `en_bd` | en_bd | slot: `en_delay` stage XD2 (1 / 0.7 um P and N) | DVDD or 0, the complement | logic; none | gate of the ON-gate clamp SB; crosses instead of a local inverter (ruling) | XD2 output, XSABN gate | XSB gate |
| `vfb` | ana | pad: the protected node behind the CDM block (4 x `ppolyf_u` in parallel, about 90 Ohm [I]) | follows the pad: 1.00 V here, 0 .. DVDD | low; gates only | feedback input of the units XC1 / XC2 (slot) | XC1 / XC2 gates | the `ana` stub (x 19.7-38.0, top y 309.7) |
| `dabp` | dabp | pad: RP1 (`prep`, diode-connected from DVDD) | 2.12 / 4.62 V | low (1 / gm of RP1); 10.0 / 10.3 uA, pad → slot | source and n-well of RP2 (slot): the class-AB stack RP2-RP1 | XRP2 | the `prep` stub (`pg3`, x 29.2-36.9) |
| `a` | a | slot: XPCR drain (folded-cascode output, dominant pole), with XABP source, XNCA drain | 2.04 / 4.54 V; about 0.5 V .. DVDD in large signal [I] | **high**: OP gates (10 fingers) and CMA, 1-2 pF [I]; none | the OP gates are the pad's own devices | XPCR, XABP, XNCA | OP gates (7 stubs), CMA, XSA |
| `dabn` | dabn | pad: RN1 (`nrep`, diode-connected to DVSS) | 0.70 / 0.71 V | low (1 / gm of RN1); 10.1 / 10.7 uA, slot → pad | source of RN2 (slot): the class-AB stack RN2-RN1 | XRN2 | the `nrep` stubs (`ng2`, `ng3`, x 6.7-8.1) |
| `b` | b | slot: XCY drain, with XABP drain, XABN source | 0.81 / 0.82 V; 0 .. about DVDD - 1 V [I] | **high**: ON gates (6 fingers) and CMB; none | the ON gates are the pad's own devices | XCY, XABP, XABN | ON gates (6 stubs), CMB, XSB |

**Pin positions on the core edge.** Pad-local x, y = 350, Metal2 labels 36/10 on Metal2 reaching y = 350, as the
input pad. Slot y = 162.355 - pad x (l2-slot, measured on the accepted `slot_16`).

Coordinator, 12:22: all seven pins are shifted by 6 um, to pad x 26 .. 56. The 155 x 135 box at slot (4.2, 2) ends at
slot y 137, so pins at pad x 20 / 25 (slot y 142.355 / 137.355) would fall outside it:

| `en_hvd` | `en_bd` | `vfb` | `dabp` | `a` | `dabn` | `b` |
| --- | --- | --- | --- | --- | --- | --- |
| x 26 / slot y 136.355 | 31 / 131.355 | 36 / 126.355 | 41 / 121.355 | 46 / 116.355 | 51 / 111.355 | 56 / 106.355 |

- All seven pins lie inside the box: top pin edge at slot y 136.545, below 137.
- They also lie inside Tim's Metal3 strip range: lowest pin edge 106.165, above 102.695.
- Nothing in the slot has to move.
- In the pad, all seven sit at 5 um pitch inside the PDK pad's core-edge strip x 15.34 .. 59.66 (the last pin's edge
  at 56.19), clear of the rail straps from x 71.8.
- The two switching lines (`en_hvd`, `en_bd`; they switch only at enable / disable) sit at one end, separated from
  the high-impedance lines by `vfb` and `dabp`.
- `a` sits between the two quiet replica lines `dabp | a | dabn`. `b` is at the other end, beside `dabn`; on its
  outer side run a `vss` shield in the slot.
- Inside the pad, `vfb` (x 36) lands above the `ana` stub (x 19.7-38.0; Metal2 free for x 19.25-45.25, y 312-350).
  `a`, `dabp`, `dabn` and `b` run through the band y 333.3-350, where Metal2 is free across the whole width, to the
  Metal2 side lanes (x 2.25-19.25 and 52.5-74.25) and down them to D0 and the stubs.
- The positions are agreed with l2-slot's box. They are final once the pad part is drawn, then go to h-harness and
  the coordinator; h-harness regenerates the views and the slot labels. Tim's harness is not changed.

**Not across the edge:**
- `pa` and `pb` stay inside the pad.
- `x y l1 l2 pl pr nda vabp vabn vcn2 vbp vbn vbpc vbnc ni en_hv en_b ls_*` stay inside `d2s_slot`.
- `vinp vinn vref iref en_3v3 en_3v3_b` are slot nets.
- Supplies of the pad part: DVDD / DVSS through the pad's rails; VDD / VSS only for the pad's own frame.

## Where `d2s_slot` goes (l2-slot's numbers, 3 Dec 11:20)

- **Side of the output stage: the pad.** The output stage (28 mA class) does not move, so no output current and no
  pad net enter the slot. The design-manual current density for a wide pad-net stub is not needed.
- **Box I aim for:** `d2s_slot` at slot (4.2, about 2), directly behind the `s16_an[1]` pad, **155 x 135 um** (nothing
  moved; 73 % fill for G7). If the placement does not close at that density: **155 x 145 um**, with `l2s_pd` moved
  (l2-slot: possible without a floorplan change). A larger box would force a floorplan change (+1 h); not needed.
- **Pins:** on the box's west edge at slot y = 162.355 - pad x: pad x 26 .. 56, slot y 136.355 .. 106.355. Each is a
  4.2 um Metal2 stub from the pad pin, as for `s2d_slot`. The box ends at y 137, and the top pin edge is at 136.545.
- **Tim's Metal3 strip** (coordinator, 11:41; STATUS 11:50). The frame's `slot16_wrapper.gds` carries a Metal3 strip
  for `s16_an[1]` at slot x 0.24 .. 4.24, y 102.695 .. 147.015, which shorts every slot Metal3 shape it touches.
  Therefore:
  - the stubs and everything of `d2s_slot` near that edge are Metal2 only within x 0 .. 4.24 plus the Metal3 spacing,
    at y about 102 .. 148;
  - there is no Metal3 and no Via2 there, which takes in `d2s_slot`'s west margin of about 1 um at those heights;
  - all seven pins (edges y 106.165 .. 136.545) lie inside the strip's y range;
  - the pad part's own Metal2 stubs are not affected.
- **Line length** [I]:
  - inside the pad, from the core edge to D0 and the stubs: about 90-140 um of Metal2;
  - in the slot, from the west edge to the drivers inside a 155 um box: about 20-100 um;
  - in total about 110-240 um per net.

  The 155 um layout's own wiring on `a` and `b` is longer: 373 / 330 fF extracted (`results/pex_netcap.txt`).

## Option (c): G+AB with a pass switch (revision 1's proposal)

- **Pad part:** G7's, plus the class-AB control XABP XNCA XABN, the replica halves XRP2 XRN2 and their clamps XSABP
  XSABN.
- **Crossing nets:** `en_hvd vfb vabp a vcn2 b vabn`, at pad x 26 .. 56 in that order (same positions as G7). `vabp` / `vabn` are the 10 uA
  feeds from the tree (0.91 / 3.40 V and 1.93 / 1.94 V). `vcn2` is the cascode bias (2.99 / 3.74 V).
- **Added devices, with their reasons:**

  | Device | Size | Reason |
  | --- | --- | --- |
  | XPIP, XPIN | inverter, 2 / 0.7 um P, 1 / 0.7 um N | makes `en_bdp = not en_hvd` in the pad, so SB and SABN clamp without the slot; also saves the pin that `en_bd` would take (8 otherwise) |
  | XPDH1, XPDH2 | 0.5 / 50 um each, in series | pull-down on `en_hvd`, as XPDE1 / XPDE2: an undriven `en_hvd` reads "disabled". Costs 1.0 / 3.7 uA from the slot's driver while enabled |
  | XPS | PMOS 8 / 0.7 um, n-well DVDD, gate `en_bdp` | pass switch between the crossing net `a` and the OP gates `ag`. It opens with the clamps and cuts XPCR's drain (in the gated n-well) off the clamped OP gates |

- **Cells divided:** `pmos_d2s_classab_tubs` → ABP + RP2 (pad) and FPL (slot); `nab_d2s_pad` → NCA ABN RN2 (pad) and
  NCL FNL (slot); `d2s_psw3`; `d2s_nmisc3` without SABN.
- **Other effects:**
  - The translinear loops RP2-RP1 / ABP-OP and RN2-RN1 / ABN-ON lie entirely in the pad, so I_Q no longer depends on
    the line (risk 3).
  - ABP / ABN and their copies FPL / FNL sit about 200 um apart in two thermal regions [U].

## Risks with numbers

All are simulated on the source netlist at typical, 27 C, by `python3 scripts/l2_output_pad/sim_split_cut.py`
(output `results/split_cut_tt.txt`) unless noted. Labels used below: G7 = proposed; G = 6 nets with inverter and
pull-down; GAB = G+AB with inverter and pull-down; GABS = option (c).

1. **Line length and coupling.** About 110-240 um. The lines are simulated as pi lines with neighbour coupling in the
   pin order:
   - 250 um = 100 Ohm, 50 fF, 10 fF;
   - 1 mm = 400 Ohm, 200 fF, 40 fF;
   - 2 mm = 800 Ohm, 400 fF, 80 fF.

   In the slot, route `a` and `b` away from logic and from `en_hvd` / `en_bd`, with `vss` shields where they run
   beside other signals.
2. **Loop stability through the crossing.** Without lines: phase margin 76.2 / 77.1 deg, crossover 1.44 / 1.49 MHz,
   closed-loop bandwidth 2.00 MHz at 3.0 / 5.5 V.

   | line | G7: PM 3.0 / 5.5 V (deg), crossover 3.0 V (MHz) | option (c): PM 3.0 / 5.5 V, crossover 3.0 V |
   | --- | --- | --- |
   | 250 um | 76.0 / 76.9, 1.43 | 75.8 / 76.8, 1.42 |
   | 1 mm | 75.5 / 76.4, 1.39 | 74.9 / 76.0, 1.37 |
   | 2 mm | 75.0 / 75.8, 1.35 | 74.0 / 75.1, 1.31 |

   - There is no closed-loop peaking in any case. The bandwidth is 2.00 MHz, or 1.88 MHz at 2 mm and 3.0 V; it is
     read on a 40-points-per-decade grid, so these are neighbouring points.
   - The Miller capacitors close their loops inside the pad; the line adds at most a few hundred fF to the 1-2 pF on
     `a` / `b`.
   - Headroom at 3.0 V (results section 5) is identical for the unsplit netlist and every cut: linear for vd
     -1.85 .. +1.80 V, pad 0.020 .. 2.944 V.
3. **Class-AB quiescent current against the line resistance (G7).** The replica currents (10 uA) flow through the
   `dabp` / `dabn` lines, so the line resistance enters the translinear loops.
   - At 3.0 V, I_Q goes from 198.4 uA to 201.1 uA (+1.4 %) at 250 um, 209.4 uA (+5.5 %) at 1 mm and 220.9 uA (+11 %)
     at 2 mm.
   - At 5.5 V: 236.0 → 239.2 / 249.1 / 262.8 uA.
   - At the expected 110-240 um the shift is at most about 1.4 %. Keep `dabp` / `dabn` short and wide; each 100 Ohm
     is about +1.4 %.
   - Option (c) is flat: 198.3-198.4 uA at 3.0 V and 235.9 uA at 5.5 V for every line.
   - G7 keeps every matched pair together: RP1 with OP in the pad; RP2 with ABP and FPL, RN2 with ABN and FNL in the
     slot.
4. **Fail-safe: the slot's 5 V gated off, ring up** (register 0x51 bit 1; `docs/migration/g2-slot/INTERFACE.md`
   section 1).
   - The slot's dead `vdd_5v0` is modelled as a resistor `rload` to ground, 10 kOhm or 1 kOhm. Its real load is not
     known [U]; l2-slot or g2-slot should give a number.
   - With nothing on it (1 TOhm) the node floats up through the pad nets and the operating point is not unique, so
     that case is not tabulated.
   - Pad forced through 1 kOhm from 0 V, 1 V or DVDD; the row shows the worst source. "Back-power" is the current
     into the dead `vdd_5v0`.

   | cut | rload | DVDD 3.0 V: pad current, V(a), V(b), back-power | DVDD 5.5 V: pad current, V(a), V(b), back-power |
   | --- | --- | --- | --- |
   | today (unsplit, en_3v3 = 0) | — | 0, 3.000, 0.000, — | 0, 5.500, 0.000, — |
   | **G7** | 10 kOhm | **2.93 mA sunk**, 2.325, 2.304, 74 uA | **0.72 mA sourced**, 4.428, 0.134, 202 uA |
   | **G7** | 1 kOhm | **2.92 mA sunk**, 2.114, 2.114, 92 uA | **5.43 mA sunk**, 4.765, 4.765, 182 uA |
   | G | 10 kOhm | 3.2 uA sourced, 2.265, 0.014, 72 uA | 0.72 mA sourced, 4.428, 0.052, 202 uA |
   | G | 1 kOhm | 0.12 mA sourced, 2.081, 0.008, 89 uA | 5.09 mA sourced, 3.860, 0.006, 325 uA |
   | GAB | 10 kOhm | 0, 2.638, 0.000, 36 uA | 0.02 uA, 5.024, 0.000, 102 uA |
   | GAB | 1 kOhm | 64 uA sourced, 2.118, 0.000, 86 uA | 2.5 uA, 4.786, 0.000, 132 uA |
   | **GABS (c)** | 10 kOhm / 1 kOhm | **0**, 3.000 (OP gates), 0.000, **0** | **0**, 5.500, 0.000, **0** |

   - **Mechanism on the `a` side** (every cut without XPS). In the slot, `a` is the drain of the PMOS cascode XPCR,
     whose n-well is the gated `vdd_5v0`. Pulled up towards DVDD (by SA, or in G7 by nothing firm), `a` loses
     current through that junction into the dead domain. `a` sags, and OP turns on and sources.
   - **Mechanism on the `b` side (G7).** `en_bd` comes from the dead slot and stays low, so SB is off. In the slot,
     ABP (gate `vabp` undriven) connects `a` to `b`, and `b` rises to 2.1-4.8 V, so ON turns on and sinks. The
     inverter and pull-down of G / GAB keep SB on; G+AB also clamps `vabp`; XPS removes the `a` path.
   - **The options for the owner:**
     - **(a) rule:** G7 as proposed, no change;
     - **(b) weak pull-up instead of SA:** on its own it does not cover G7's `b` side. It needs a device on `b` or
       `en_bd` in the pad, which is an added device. [I] A weak pull-up holds `a` less firmly than SA, which already
       sags.
     - **(c) GABS:** holds without a rule, at 5 added devices and 4 divided cells.
     - g2-output-pad simulates (a) and (b) after the partition is fixed, and the owner decides.
   - **Back-powering** of the dead domain: G7 74-202 uA, G 72-325 uA, GAB 36-132 uA, GABS none.
   - In the dead-slot rows of G7 and GAB, I(DVDD) differs between the three pad sources at the same node voltages:
     the floating slot domain settles in different internal states. Only pad currents, node voltages and back-power
     are quoted.
   - Enabling again with XPS (option (c)): the floating line `a` (about 50-100 fF) joins the clamped OP gates
     (1-2 pF at DVDD). In the worst case the charge sharing pulls them down by about 0.3 V, below OP's threshold [I].
     To be checked in the enable transient.
5. **The 10 mA pad limit.** The output stage and the drive of its gates are the same in every cut; the split changes
   neither. Short-circuit current, enabled, vd = 0, pad forced from 0 to DVDD:

   | DVDD | sourced (pad forced to 0 V) | sunk (pad forced to DVDD) |
   | --- | --- | --- |
   | 3.0 V | 34.4 mA | 38.3 mA |
   | 3.3 V | 42.8 mA | 45.9 mA |
   | 5.5 V | 116.9 mA | 103.2 mA |

   - These are 3.4 .. 11.7 times the 10 mA DC rating recorded in `docs/migration/coordinator/STATUS.md` ("10 mA DC",
     from the analysis of the stock `asig_5p0`). Whether that rating applies to the custom `asig_out` with its own
     driver is [U].
   - Within the spec bench (1 kOhm to vref = 1.0 V) the pad current stays at or below 4.5 mA.
   - This was already open for the owner (STATUS 2 Dec 15:20, item 4) and is not made worse by the split.
   - A current limit, such as clamping the swing of `a` / `b` or a series resistance, would be g2-output-pad's change
     to the sheets.
6. **Disabled-pad stress** (`results/sim_stress_tt.txt`, extracted 155 um layout). With the pad driven outside the
   rails while disabled, the pad's own output devices see 6.07 V (source -1 V) and 6.15 V (source +6.5 V): 1 to 2.5 %
   above the 6.0 V rating, recorded for the owner. These are the pad's devices and ESD diodes, unchanged by the split.
   - G7 moves no device that sees the pad.
   - In option (c), XPS has its n-well on DVDD and its gate at DVDD while disabled; it sees at most DVDD.
7. **Enable path on gated supplies; no keepers.** The level shifter's input inverters move from the pad's always-on
   `VDD` to the slot's gated `vdd_3v3`, and the shifter itself to the gated `vdd_5v0`.
   - If `vdd_3v3` drops while enabled and `vdd_5v0` stays up, the shifter latches "enabled". Measured by g2-output-pad
     (`macros/gf180mcu_IOPadDiff2Single/verification/sim/results/POWERUP_LS.md`): with VDD off while enabled, 10 / 10
     stay enabled, pad 1.12 V, ring 1.23-1.33 mA.
   - The owner's sequencing rule is the operating limit, and no keepers are added. The rule is: enable 0, then
     `vdd_5v0` off before `vdd_3v3` off; and `vdd_3v3` on before `vdd_5v0` on. With the split, the output pad falls
     under it, like `s16_ctrl`'s level shifters.
   - `vdd_5v0` off with the ring up is risk 4.
8. **Area in the slot.**
   - G7: 15260 um2 of cells in 155 x 135 um means 73 % fill, as dense as `s2d_slot` (74 %); in 155 x 145, 68 %.
   - Option (c): 14900 um2, 71 % / 66 %.
   - The input pad's `s2d_slot` (112 x 133 at y 225 .. 358) does not compete.
9. **Tim's Metal3 strip** at the slot's west edge (section "Where `d2s_slot` goes"):
   - no Metal3 and no Via2 in `d2s_slot` within x 0 .. 4.24 plus the Metal3 spacing, at y about 102 .. 148;
   - the pad pins come in on Metal2;
   - to be checked in `d2s_slot`'s DRC run and by l2-slot's check at slot level.

## Next (after the coordinator's go)

1. g2-output-pad draws the sheets:
   - `gf180mcu_IOPadDiff2Single` (pad part), `d2s_slot`, `d2s_sys`;
   - check_sheets / netlist identity of the whole amplifier before and after: for G7 identical, with no added
     devices;
   - (a) and (b) simulated for the owner.
2. Cell divided: `d2s_psw3` → SA alone (pad) and SABP + BPC (slot). For option (c), also `classab_tubs`,
   `nab_d2s_pad`, `nmisc3`.
3. Pad part on the standard 75 um `gf180_cm_io__asig_out`: today's D0 placement of CMA, CMB, RSA, RSB, DIO, SB plus
   SA; core-edge pins as above. Then DRC, LVS against its sheet, lu_check, renders.
4. Slot part `d2s_slot`: 155 x 135 at slot (4.2, about 2), else 155 x 145. Compact, Metal1 / Metal2, with no Metal3 /
   Via2 at the west edge (risk 9); Metal3 elsewhere only with where and why. Then DRC, LVS, lu_check.
5. Extraction of both parts, the deck on `d2s_sys`, and risk 4 on the extracted parts.

## Simulation

`python3 scripts/l2_output_pad/sim_split_cut.py` → `results/split_cut_tt.txt`. The script regroups the source
netlist into the cuts G7, G, GAB and GABS, with the slot part on its own supply nodes. Its sections:

1. equivalence;
2. lines;
3. dead slot;
4. short circuit;
5. headroom at 3.0 V.

[V] Everything is on the source netlist at typical, 27 C; there are no corners and no extraction yet. The results
file was assembled from parallel runs of the same script (`--sec`, `--cut`, `--rows`).
