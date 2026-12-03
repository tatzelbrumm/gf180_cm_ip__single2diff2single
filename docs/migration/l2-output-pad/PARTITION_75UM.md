# Output pad split: pad part and slot part (session l2-output-pad, 2026-12-03, proposal)

Owner, 2026-12-03 (via the coordinator): "for now, split the output pad", as the input pad was split. The pad part
goes on the standard 75 x 350 um gutted pad `gf180_cm_io__asig_out` (no absorbed fillers). The rest becomes a compact
slot block. "For now" means the split stays reversible: every device and connection of the amplifier stays, plus the
five devices this proposal adds (below).

The 155 um layout (`cfefa3e2`, merged as `migration` 5b46acea) stays on this branch and on `migration` until the split
is merged.

**Base:** `migration` @ `ffecbeec`:
- g2-output-pad's sheets (`macros/gf180mcu_IOPadDiff2Single/schematic/xschem/`, netlist
  `netlist/source/gf180mcu_IOPadDiff2Single.spice`);
- the l1 cells as merged;
- the cell areas of the 155 um layout.

This file replaces the stopped 2 Dec version (`4ebc5340`), which had cut G with the old fixed list of 6 harness pins.

[V] = verified (command or file named), [I] = inferred, [U] = unverified. **No layout before the coordinator accepts.**

## Summary

**Proposed: cut G+AB with the pass switch XPS (`GABS` below): 7 core-edge pins.**

- **What stays in the pad:**
  - the output stage (the pad's own OP / ON and replicas RP1 / RN1);
  - the Miller capacitors with their 2 kOhm stages;
  - the output-gate clamps;
  - the class-AB control ABP / NCA / ABN with the replica halves RP2 / RN2 and their clamps;
  - a local enable inverter and pull-down;
  - one 8 / 0.7 um PMOS pass switch on `a`.
- **What moves to the slot:** the front end, the folded cascode, the mirror, the bias tree, `en_delay` and the level
  shifter.

**Why not cut G as asked (6 pins).** Cut G fails the case "slot 5 V gated off, ring up" (risk 4). The slot side of
`a` is a PMOS drain (XPCR) whose n-well is the slot's gated `vdd_5v0`. When the slot's dead domain draws current,
that drain pulls the clamped OP gates down, and the *disabled* pad drives.

Simulated, with the dead domain as a resistor. The table gives the current the disabled pad sources into 0 V through
1 kOhm:

| Variant | dead domain 10 kOhm, DVDD 5.5 V | dead domain 1 kOhm, DVDD 5.5 V | dead domain 1 kOhm, DVDD 3.0 V |
| --- | --- | --- | --- |
| G | 0.72 mA | 5.1 mA | 0.12 mA |
| G+AB | 0.02 uA | 2.5 uA | 64 uA |
| G+AB with XPS | 0 | 0 | 0 |

- **G+AB** clamps `vabp` / `vabn` in the pad and removes the second path (through the replica legs). It still leaks
  through XPCR's junction.
- **G+AB with XPS:** the pass switch opens with the clamps and cuts XPCR's drain off the OP gates. Nothing back-powers
  the slot, and the pad stays off for both loads.
- **The pass switch costs nothing enabled.** Gain, offset, I_Q, loop gain, phase margin and bandwidth equal the
  unsplit netlist (results section 1).
- **G+AB also keeps the class-AB translinear loops inside the pad.** The output-stage I_Q is then independent of the
  line resistance; in G it rises 1.4 % for a 250 um line and 5.5 % for 1 mm.

The 7th pin was not available on 2 Dec. It is now: up to 7, as the input pad has.

## Cells and sheets

| Part | Cell = sheet (layout follows sheets) | Content (instances of today's sheets) | Ports |
| --- | --- | --- | --- |
| pad part | `gf180mcu_IOPadDiff2Single` (unchanged name: the cell the frame places; h-harness regenerates its views) | `Xpad` gutted pad `gf180_cm_io__asig_out` (standard, 75 x 350 um; OP, ON, RP1 = `prep`, RN1 = `nrep`, CDM block); `XSPA XSPB` (`d2s_sp2k`), `XCMA XCMB`; out of `d2s_mpdda_pd`: `XSA XSB`, `XABP XNCA XABN XRP2 XRN2`, `XSABP XSABN`; new: `XPIP XPIN` (inverter `en_bdp = not en_hvd`), `XPDH1 XPDH2` (pull-down on `en_hvd`, as XPDE1 / XPDE2), `XPS` (pass switch, gate `en_bdp`) | `DVDD DVSS VDD VSS pad` + core edge `en_hvd vfb vabp a vcn2 b vabn` (12) |
| slot part | `d2s_slot` (new sheet, new layout cell in `macros/gf180mcu_IOPadDiff2Single/`) | level shifter `XI1 XI2 XM1..XM10 XIEP XIEN`, `XPDE1 XPDE2`, `Xt bias_tree_pd`, `XED en_delay`, and the rest of `d2s_mpdda_pd`: units `XA XB XC1 XC2` (`d2s_unit_r2`), sinks `XSX XSY`, cascodes `XCX XCY`, mirror `XPL XPR XPCL XPCR`, copy branch `XFPL XNCL XFNL` | `vdd vss vdd3 vinp vinn vref iref en_3v3 en_3v3_b` + `en_hvd vfb vabp a vcn2 b vabn` (16) |
| system wrapper (simulation, decks) | `d2s_sys` (sheet only, no layout cell) | `Xpad gf180mcu_IOPadDiff2Single` + `Xslot d2s_slot`, `vdd = DVDD`, `vss = DVSS`, `vdd3 = VDD` | the deck's 11 pins today: `DVDD DVSS VDD VSS pad vinp vinn vref iref en_3v3 en_3v3_b` |

How the parts connect in `slot_16`:
- `vdd` / `vss` are the slot's `vdd_5v0` / `vss_5v0`.
- `vdd3` is the slot's `vdd_3v3`. It feeds only the level shifter's two input inverters, which today sit on the pad's
  always-on `VDD`.
- `vinp vinn vref iref en_3v3 en_3v3_b` become slot nets. They are no longer pad pins (as `iref` and `en_3v3` for the
  input pad).
- `en_3v3_b` is a lone stub inside `d2s_slot`; it is unused today as well.

How `d2s_slot` takes the rest of `d2s_mpdda_pd`, flattened or as a reduced sub-sheet, is g2-output-pad's choice.

The decks switch their DUT from `gf180mcu_IOPadDiff2Single` to `d2s_sys` (g1-test-decks), with the same 11 pins.

Reverting the split means putting `d2s_slot`'s instances back into the pad sheet; the wrapper and its pins stay.

[V] The regrouping changes no device and no connection apart from the additions listed. `sim_split_cut.py` section 1,
both supplies:
- gain, offset, I_Q and loop are identical to the source netlist;
- I(DVDD) rises by 1.0 uA at 3.0 V and 3.7 uA at 5.5 V: the pull-down on `en_hvd`.

## What goes into the pad, what moves (areas)

Drawn cell areas are the bounding boxes of the cells in the 155 um layout [V]. They were read with KLayout from
`macros/gf180mcu_IOPadDiff2Single/layout/klayout/prims/` and the l1 libraries named in `build_wide.py` (`B.PLACE`);
the 26 placed cells total 16900 um2. Cells that must be divided are estimated by device width [I].

| Block | Devices | Cells today (um2) | G+AB |
| --- | --- | --- | --- |
| output stage, replicas, CDM block | OP 600 um, ON 222 um, RP1 120 um, RN1 74 um, R1-R4, diodes | the gutted pad itself | pad (no free room used) |
| Miller capacitors, 2 kOhm stages | XCMA XCMB, XSPA XSPB | `d2s_cma` 697, `d2s_cmb` 697, `d2s_rsa` 62, `d2s_rsb` 62, `d2s_dio` 50 | pad, 1568 |
| output-gate clamps | XSA, XSB | from `d2s_psw3` (SA SABP BPC, 118), `d2s_nsb` 30 | pad, about 90 |
| class-AB control and replica halves | XABP XRP2; XNCA XABN XRN2; XSABP XSABN | from `pmos_d2s_classab_tubs` (ABP FPL RP2, 199), `nab_d2s_pad` (NCL FNL NCA ABN RN2, 405), `d2s_psw3`, `d2s_nmisc3` | pad, about 340 |
| new: enable inverter, pull-down, pass switch | XPIP XPIN, XPDH1 XPDH2 (0.5 / 50 um each), XPS (8 / 0.7 um) | none | pad, about 230 [I] |
| front end | XA XB XC1 XC2 with `deg_r4_ab` | `d2s_units4` 4432, `deg_r4_ab` 1367 | slot |
| fold sinks, cascodes | XSX XSY, XCX XCY | `nsink_d2s_pad` 1456, `d2s_ncasc2` 913 | slot |
| mirror and its cascodes | XPL XPR XPCL XPCR | `pmos_d2s_loads` 784, `pmos_d2s_load_cascodes` 419 | slot |
| copy branch of the class-AB control | XFPL, XNCL XFNL | the rest of `classab_tubs` and `nab_d2s_pad` | slot, about 290 |
| bias tree, small devices | `bias_tree_pd`, TGN TDN TDI IEN BNC DC1-3 PDE1-2, BPC | `nmirror_tree_pad` 1609, `pmos_d2s_bias_tails` 596, `d2s_ptails2` 555, `d2s_nmisc3` 1477 (less SABN) | slot |
| `en_delay`, level shifter | XED; XM1-XM10, XIEP XIEN, XI1 XI2 | `d2s_edc` 189, `d2s_edn3` 88, `d2s_edp` 171; `d2s_lsn` 213, `d2s_lsp2` 269, 2 x `std_inv_2` 40 | slot |
| **total** | | **16900** | **pad about 2230, slot about 14900** |

**Pad part, about 2230 um2, in the free zone D0-D3.**
- The free zone totals 7960 um2, Metal1 / Metal2 only (`macros/gf180_cm_io/docs/ROOM_AND_LAYERS.md`); D0 alone is
  70 x 54.75 um.
- The CDM block stays in place: the standard `asig_out`, not the input pad's `cdm_right` variant.
- [V] Today's D0 already holds this set at these pad coordinates. In the 155 um layout the pad cell sits with its
  base at x 0 .. 75, and the placements are:
  - `Xcma` (2.6, 237.8), `Xcmb` (46.2, 237.8), `Xrsa` (29.65, 250), `Xrsb` (39.0, 250), `Xdio` (31.6, 228);
  - `Xnab` (2.6, 213), `Xtubs` (46.09, 213), `Xpsw` (46.09, 227.6), `Xnsb` (63.35, 213).
- The pad part is therefore today's D0, with `nab` / `tubs` / `psw3` replaced by their pad-side halves, plus the
  enable devices in D1.
- The stub connections (a, b, dabp, dabn) and the hand prewires to the `nab` bus ends are a starting point; they
  change with the divided cells.

**Slot part `d2s_slot`, about 14900 um2 of cells.**
- At the density of `s2d_slot` (11000 um2 of cells in 112 x 133 um, 74 %) that is about 20000 um2; at the density of
  the 155 um layout's strips (about 57 %) about 26000 um2 [I].
- The 155 um layout's strips EL (units, sinks, cascodes) and EH (tree, mirror, `nmisc3`, shifter) are each about
  36-40 um wide and 280 um tall. They are a starting point, but a compact block calls for re-placement, not reuse.

**Cells to divide (l1 / l2 work after acceptance):**
- `pmos_d2s_classab_tubs` → ABP + RP2 (pad) and FPL (slot);
- `nab_d2s_pad` → NCA ABN RN2 (pad) and NCL FNL (slot);
- `d2s_psw3` → SA SABP (pad) and BPC (slot);
- `d2s_nmisc3` without SABN.

Cut G would keep `tubs` and `nab` whole (in the slot) and divide only `psw3`.

## The 7 signals across the pad's core edge

DC values are from an operating point of the source netlist at typical, 27 C, vd = 0, 1 kOhm from the pad to vref =
1.0 V. Each value pair is DVDD = 3.0 / 5.5 V [V].

| Pin | Net | Driven by | DC; swing | Impedance | Why it crosses | Slot end | Pad end |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `en_hvd` | en_hvd | slot: `en_delay` stage XD3 on `vdd_5v0` | 0 or DVDD; switches only at enable / disable | logic (2 / 0.7 um PMOS, 1 / 0.7 um NMOS); pull-down in the pad about 1 / 4 uA when high | the delayed release of the clamps; `en_delay` needs `vbp` and `en_b` (slot) | XD3 output; XSABP is gone from the slot | XSA, XSABP gates; XPIP / XPIN → `en_bdp` (XSB, XSABN, XPS); XPDH |
| `vfb` | ana | pad: the protected node behind the CDM block (4 x `ppolyf_u` in parallel, about 90 Ohm [I]) | follows the pad: 1.00 V here, 0 .. DVDD | low; gates only at the slot end | feedback input: the gates of XC1 XC2 (units, in the slot) | units XC1 / XC2 | the `ana` stub (x 19.7-38.0, top y 309.7) |
| `vabp` | vabp | slot: XNABP (tree) sinks 10.0 / 10.3 uA through the pad's stack RP2-RP1 | 0.91 / 3.40 V | low (two diodes, about 1 / gm of RP2) | sets ABP (pad) and its copy FPL (slot) | XNABP drain, XFPL gate | XRP2, XABP gate, XSABP |
| `a` | a | slot: XPCR drain (folded-cascode output, dominant pole) | 2.04 / 4.54 V; about 0.5 V .. DVDD in large signal [I] | **high**: OP gates (10 fingers) and CMA, 1-2 pF [I] | the OP gates are the pad's own devices | XPCR drain only (ABP, NCA moved) | XPS → `ag`: OP gates (7 stubs), CMA, XABP source, XNCA drain, XSA |
| `vcn2` | vcn2 | slot: XPCN2 into the DC1-DC3 stack | 2.99 / 3.74 V | low DC (PCN2 0.14 / 2.1 uA) | gate of NCA (pad) and of its copy NCL (slot) | XPCN2, XDC3, XNCL gate | XNCA gate |
| `b` | b | slot: XCY drain (fold cascode) | 0.81 / 0.82 V; 0 .. about DVDD - 1 V [I] | **high**: ON gates (6 fingers) and CMB | the ON gates are the pad's own devices | XCY drain only (ABP, ABN moved) | ON gates (6 stubs), CMB, XABP drain, XABN source, XSB |
| `vabn` | vabn | slot: XPABN (tree) sources 10.1 / 10.7 uA into the pad's stack RN2-RN1 | 1.93 / 1.94 V | low | sets ABN (pad) and its copy FNL (slot) | XPABN drain, XFNL gate | XRN2, XABN gate, XSABN |

**Pin order on the core edge.** Pad-local x, y = 350, Metal2 labels 36/10 on Metal2 reaching y = 350, as the input
pad. In slot coordinates, slot y = 162.165 - pad x (the harness's output pad pins today: `s16_an_1_vinp` at pad x 20 =
slot y 142.165):

| `en_hvd` | `vfb` | `vabp` | `a` | `vcn2` | `b` | `vabn` |
| --- | --- | --- | --- | --- | --- | --- |
| x 20 / slot y 142.165 | 25 / 137.165 | 30 / 132.165 | 35 / 127.165 | 40 / 122.165 | 45 / 117.165 | 50 / 112.165 |

- All seven pins sit at 5 um pitch inside the PDK pad's core-edge strip x 15.34 .. 59.66, clear of the rail straps
  from x 71.8.
- The two high-impedance gate lines `a` and `b` are each flanked by quiet, driven DC lines: `vabp | a | vcn2 | b |
  vabn`.
- The only switching line, `en_hvd`, sits at the far end, behind `vfb`.
- `vfb` lands right above the `ana` stub (Metal2 is free for x 19.25-45.25, y 312-350).
- Inside the pad, `a` and `b` run down the Metal2 side lanes (x 2.25-19.25 and 52.5-74.25) to D0.
- The positions are proposed. They are fixed when the pad part is drawn and then sent to h-harness and the
  coordinator; h-harness regenerates the views and the slot labels (`s16_an_1_<pin>`). Tim's harness is not
  changed.

**Not across the edge:**
- `dabp`, `dabn`, `nda`, `ag`, `en_bdp`, `pa`, `pb` stay inside the pad.
- `x y l1 l2 pl pr vbp vbn vbpc vbnc ni en_hv en_b en_bd ls_*` stay inside `d2s_slot`.
- `vinp vinn vref iref en_3v3 en_3v3_b` are slot nets.
- Supplies of the pad part: DVDD / DVSS through the pad's rails; VDD / VSS only for the pad's own frame.

## Cut G (as asked) for comparison: 6 pins

- **Pad:** the output stage, Miller capacitors and 2 kOhm stages, XSA XSB, XPIP XPIN XPDH1 XPDH2. Pad part about 1800
  um2, slot about 15300 um2.
- **Crossing nets:** `en_hvd vfb dabp a dabn b` (pad x 20 .. 45). `dabp` and `dabn` are the replica legs' sources:
  low impedance, with 10.0 / 10.3 uA (RP2) and 10.1 / 10.7 uA (RN2) flowing through the line.
- **Advantage:** every matched pair stays together. RP1 with OP in the pad; RP2 with ABP and FPL, RN2 with ABN and FNL
  in the slot. Only `psw3` needs dividing.
- **Against:** risk 4 (dead slot) and risk 3 (I_Q depends on the line resistance on `dabp` / `dabn`), under "Risks
  with numbers".

## What l2-slot needs (room behind the pad)

**Where the pad sits.** [V] `scripts/l2_slot/p3slot.py` and the wrapper pins in `docs/migration/g2-slot/INTERFACE.md`:
- The output pad faces the slot's west edge at slot y about 87 .. 162.
- Its pins are today at slot y 117 .. 142 (`s16_an_1_*`).
- The largest free rectangle there is #3 of `SLOT_PLAN.md`: x 10 .. 174, y 0 .. 135, 164 x 135 = 22140 um2.
- `s16_ctrl` starts at y 150.5, and `l2s_pd` sits at (128.8, 140).

**Proposed box.** [I] About 150 x 140 um at slot (10, 0) .. (160, 140), for 20000-26000 um2 routed:
- The pins at y 112 .. 142 reach its west edge with short Metal2 stubs, as for `s2d_slot`.
- The top 5 um next to `l2s_pd` may need a notch, or `l2s_pd` moves.
- The slot nets now routed to the pad pins `s16_an_1_vinp vinn vref iref en_3v3 en_3v3_b` go to `d2s_slot`'s pins
  instead: from `s16_ctrl`'s switch matrix, `pad_ref_rb`, `bias_dist_pd`, and the enable driver.
- l2-slot owns this floorplan and confirms the box.

**Line length.** [I]
- Inside the pad: from the core edge to D0, about 90-140 um of Metal2 down the side lanes.
- In the slot: from the west edge to the drivers (XPCR, XCY, the tree), about 20-100 um.
- In total about 110-240 um per net. The 155 um layout's own wiring on `a` and `b` is longer: 373 / 330 fF
  extracted, `results/pex_netcap.txt`.

## Risks with numbers

All are simulated on the source netlist at typical, 27 C, by `python3 scripts/l2_output_pad/sim_split_cut.py`
(output `results/split_cut_tt.txt`) unless noted.

1. **Line length and coupling.** About 110-240 um (section "What l2-slot needs"). The lines are simulated as pi lines
   with neighbour coupling in the pin order above:
   - 250 um = 100 Ohm, 50 fF, 10 fF;
   - 1 mm = 400 Ohm, 200 fF, 40 fF;
   - 2 mm = 800 Ohm, 400 fF, 80 fF.

   `a` and `b` are high-impedance nodes:
   - in the slot, route them away from logic and the switching `en_hvd`, with `vss` shields where they run beside
     other signals;
   - on the pad side, they run 90-140 um of Metal2 to the stubs.
2. **Loop stability through the crossing** (section 2 of the results).
   - Without lines: phase margin 76.2 / 77.1 deg, crossover 1.44 / 1.49 MHz, closed-loop bandwidth 2.00 MHz at
     3.0 / 5.5 V.
   - G+AB with XPS, through the lines:

     | line | PM at 3.0 / 5.5 V (deg) | crossover at 3.0 V (MHz) | bandwidth at 3.0 V (MHz) |
     | --- | --- | --- | --- |
     | 250 um | 75.8 / 76.8 | 1.42 | 2.00 |
     | 1 mm | 74.9 / 76.0 | 1.37 | 2.00 |
     | 2 mm | 74.0 / 75.1 | 1.31 | 1.88 |

     There is no closed-loop peaking in any case. The bandwidth is read on a 40-points-per-decade grid: 1.88 and 2.00
     are neighbouring points.
   - G+AB without XPS gives the same to within 0.5 deg. G gives 76.0 / 75.5 / 75.0 deg at 3.0 V.
   - The Miller capacitors close their loops inside the pad, and the line adds at most a few hundred fF to the 1-2 pF
     on `a` / `b`.
   - The pass switch XPS (R_on about 0.6-2 kOhm [I]) costs 0.1-0.5 deg.
   - Headroom at 3.0 V (results section 5) is the same for the unsplit netlist, G, G+AB and G+AB with XPS: linear for
     vd -1.85 .. +1.80 V, pad 0.020 .. 2.944 V. The switch does not limit the swing.
3. **Class-AB quiescent current against the line resistance.**
   - G+AB: the translinear loops RP2-RP1 / ABP-OP and RN2-RN1 / ABN-ON are all inside the pad. No DC current crosses
     except the 10 uA feeds on `vabp` / `vabn`, which set voltages at the pad end, so I_Q does not move with the line.
     I_Q is 198.4 / 198.3 / 198.3 uA for 250 um / 1 mm / 2 mm at 3.0 V and 235.9 uA at 5.5 V, against 198.4 / 236.0
     uA unsplit.
   - Cut G: the replica currents flow through the `dabp` / `dabn` lines, so the line resistance enters the loop. At
     3.0 V, I_Q goes from 198.4 uA to 201.1 uA (+1.4 %) at 250 um, 209.4 uA (+5.5 %) at 1 mm and 220.9 uA (+11 %) at
     2 mm. At 5.5 V: 236.0 → 239.2 / 249.1 / 262.8 uA.
   - G+AB's price: the class-AB elements ABP / ABN are now in the pad, their copies FPL / FNL in the slot, about
     200 um apart and in two thermal regions. Their mismatch shifts the folded cascode's balance; the loop gain
     (81 dB) suppresses it at the output [I]. Not yet simulated with a temperature difference between pad and
     slot [U].
4. **Fail-safe: the slot's 5 V gated off, ring up** (register 0x51 bit 1; `docs/migration/g2-slot/INTERFACE.md`
   section 1).
   - The pad part must hold OP and ON off on its own, without the slot. The local pull-down on `en_hvd` makes an
     undriven `en_hvd` read low, so SA, SB, SABP, SABN clamp and XPS opens.
   - The open question is what the slot's dead `vdd_5v0` does. The table models it as a resistor `rload` to
     ground. With nothing on it (1 TOhm) the node floats up through the pad nets and the operating point is not
     unique, so that case is not tabulated.
   - Pad forced to 0 V through 1 kOhm (the worst of the sources 0 V, 1 V and DVDD). V(OP gates) is `a` (`ag` behind
     XPS). Back-power is the current into the dead `vdd_5v0`:

   | cut | rload | DVDD 3.0 V: sourced by the pad, V(OP gates), back-power | DVDD 5.5 V: sourced by the pad, V(OP gates), back-power |
   | --- | --- | --- | --- |
   | today (unsplit, en_3v3 = 0) | — | 0.00 uA, 3.000 V, — | 0.00 uA, 5.500 V, — |
   | G | 10 kOhm | 3.2 uA, 2.265 V, 72 uA | **720 uA**, 4.428 V, 202 uA |
   | G | 1 kOhm | 116 uA, 2.081 V, 89 uA | **5.09 mA**, 3.860 V, 325 uA |
   | G+AB | 10 kOhm | 0.00 uA, 2.638 V, 36 uA | 0.02 uA, 5.024 V, 102 uA |
   | G+AB | 1 kOhm | **64 uA**, 2.118 V, 86 uA | 2.5 uA, 4.786 V, 132 uA |
   | G+AB + XPS | 10 kOhm | 0.00 uA, 3.000 V, 0 | 0.00 uA, 5.500 V, 0 |
   | G+AB + XPS | 1 kOhm | 0.00 uA, 3.000 V, 0 | 0.00 uA, 5.500 V, 0 |

   - **Mechanism.** In the slot, `a` is the drain of the PMOS cascode XPCR, whose n-well is the gated `vdd_5v0`.
     With SA pulling `a` to DVDD, that junction conducts into the dead domain, and SA's drop lets OP turn on.
     - Cut G has a second path from DVDD through RP1-RP2 on `dabp` / `vabp` to XSABP's drain in the dead well.
     - In cut G, ABP (slot) has a floating gate between the two clamps.
     - G+AB removes both: `vabp` / `vabn` are clamped in the pad.
     - XPS removes the first: with the switch open, XPCR's drain is disconnected from the OP gates.
   - **Back-powering of the dead domain** (current from the pad nets into the slot's `vdd_5v0`):
     - G: 72-325 uA;
     - G+AB: 36-132 uA;
     - G+AB with XPS: none. The dead `vdd_5v0` stays at 0 V, and I(DVDD) is 0.00 uA.

     In the dead-slot rows of G+AB, I(DVDD) differs between the three pad sources by up to 233 uA at the same node
     voltages: the floating slot domain settles in different internal states. Only the pad current, the node
     voltages and the back-power are quoted.
   - **XPS when the pad is enabled again.** The slot-side line `a` (about 50-100 fF, floating while disabled) joins
     the clamped gates `ag` (1-2 pF at DVDD). In the worst case this charge sharing pulls them down by about 0.3 V,
     less than OP's threshold [I]. To be checked in the enable transient of the deck.
   - Inputs coming from the slot's 3.3 V side (`en_3v3`) behave as today; that path is all inside the slot now.
   - **The slot's real dead-domain load is not known [U].** The bias references may start when back-powered. The
     10 kOhm and 1 kOhm rows bracket it; l2-slot / g2-slot to give a number.
5. **The 10 mA pad limit.** The output stage, and the drive of its gates, are the same in every cut, and the split
   changes neither. Short-circuit current, enabled, vd = 0, pad forced from 0 to DVDD:

   | DVDD | sourced (pad forced to 0 V) | sunk (pad forced to DVDD) |
   | --- | --- | --- |
   | 3.0 V | 34.4 mA | 38.3 mA |
   | 3.3 V | 42.8 mA | 45.9 mA |
   | 5.5 V | 116.9 mA | 103.2 mA |

   - These are 3.4 .. 11.7 times the 10 mA DC rating recorded in `docs/migration/coordinator/STATUS.md`
     (asig_5p0 analysis: "10 mA DC"). Whether that rating applies to the custom `asig_out` with its own driver is
     [U].
   - Within the spec bench (1 kOhm to vref = 1.0 V) the pad current stays at or below 4.5 mA.
   - This was already open for the owner (STATUS, 2 Dec 15:20, item 4) and is not made worse by the split.
   - A current limit, such as clamping the swing of `a` / `b` or a series resistance, would be g2-output-pad's change
     to the sheets.
   - XPS does not limit the current. It carries only XPCR's pull-up current into the OP gates. The gates are pulled
     down inside the pad, through ABP and NCA-ABN to `b`.
6. **Disabled-pad stress** (today's `results/sim_stress_tt.txt`, extracted 155 um layout). With the pad driven outside
   the rails while disabled, the pad's own output devices see 6.07 V (source -1 V) and 6.15 V (source +6.5 V): 1 to
   2.5 % above the 6.0 V rating, recorded for the owner. These are the pad's devices and its ESD diodes, unchanged by
   the split. XPS adds one more device on the `a` side:
   - its n-well is on DVDD;
   - its gate is `en_bdp` = DVDD while disabled;
   - when disabled, its drain is the dead line `a` and its source the clamped `ag` = DVDD, so it sees at most DVDD.
7. **Enable path on gated supplies.** The level shifter's input inverters move from the pad's always-on `VDD` to the
   slot's gated `vdd_3v3`, and the shifter itself to the gated `vdd_5v0`.
   - If `vdd_3v3` drops while enabled and `vdd_5v0` stays up, the shifter latches "enabled". Measured today by
     g2-output-pad (`verification/sim/results/POWERUP_LS.md`): with VDD off while enabled, 10 / 10 stay enabled, pad
     1.12 V, ring 1.23-1.33 mA.
   - The owner's sequencing rule (STATUS 3 Dec: enable 0, `vdd_5v0` off before `vdd_3v3` off; `vdd_3v3` on before
     `vdd_5v0` on) covers this. With the split, the output pad falls under that rule, like `s16_ctrl`'s level
     shifters.
   - If `vdd_5v0` drops, risk 4 applies.
8. **Area in the slot.** About 20000-26000 um2 routed, next to the slot's west edge (box above); l2-slot to confirm.
   The input pad's `s2d_slot` (112 x 133) sits behind the other pad, at y 225 .. 358; it does not compete.

## Next (after the coordinator's go)

1. g2-output-pad draws the sheets:
   - `gf180mcu_IOPadDiff2Single` (pad part), `d2s_slot`, `d2s_sys`;
   - check_sheets / netlist identity of the whole amplifier before and after, with the additions XPIP XPIN XPDH1
     XPDH2 XPS listed;
   - XPS and its size: 8 / 0.7 um proposed. Without it, G+AB still lets the disabled pad source 64 uA at 3.0 V with
     a 1 kOhm dead domain.
2. Cells divided: `classab_tubs`, `nab_d2s_pad`, `psw3`, `nmisc3` (owners as for the originals).
3. Pad part on the standard 75 um `gf180_cm_io__asig_out`: today's D0 placement minus the slot halves; the enable
   devices in D1; core-edge pins as above. Then DRC, LVS against its sheet, lu_check, renders.
4. Slot part `d2s_slot`: compact, Metal1 / Metal2 (Metal3 only with where / why), in the box l2-slot confirms. Then
   DRC, LVS, lu_check.
5. Extraction of both parts, the deck on `d2s_sys`, and the dead-slot case of risk 4 on the extracted parts.

## Simulation

`python3 scripts/l2_output_pad/sim_split_cut.py` → `results/split_cut_tt.txt`. The script regroups the source
netlist into the cuts G, GAB and GABS, with the slot part on its own supply node. Its sections:

1. equivalence;
2. lines;
3. dead slot;
4. short circuit;
5. headroom at 3.0 V.

The results file was assembled from five parallel runs of the same script (`--sec`, `--cut`, `--rows`).

[V] Everything is on the source netlist at typical, 27 C; there are no corners and no extraction yet.
