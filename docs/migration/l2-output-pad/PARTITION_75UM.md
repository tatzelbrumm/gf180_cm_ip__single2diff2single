# Output pad back on the 75 um gutted pad: partition proposal (session l2-output-pad, 2026-12-02)

Repository `tatzelbrumm/gf180_cm_ip__single2diff2single`, branch `claude/l2-output-pad`. A proposal only: no layout has
been made for it. It answers the coordinator's request of 2 Dec, after the owner's change of course
(`docs/launch/COMMON_RULES.md` section 2 on `migration` @ `03c82de`: standard 75 x 350 um pad
`gf180_cm_io__asig_out`, no harness changes). The 155 um layout stays on `claude/archive-wide-pads-20261202` and on this
branch (`365d0c4`). [V] = verified (command or file named), [I] = inferred, [U] = unverified.

**Status: stopped unfinished (coordinator, 2 Dec 14:41 UTC).** The owner changed the plan again: the wide pads'
circuits may move into the slot whole. This file is kept as it stood. The pin and geometry findings of section 0,
and risks 3 and 4 of section 5, also apply to that plan, because the output transistors are the pad's own.

## 0. The binding limit is the pin count, not the area

- [V] The harness gives this pad **six core-side pins**: `vinp vinn vref iref en_3v3 en_3v3_b`. Sources: harness fork
  `tatzelbrumm/gf180mcu_ocd_chipalooza`, branch `wide-custom-pads-cm` @ `ba94c12` (read-only clone):
  - `custom_pads/gf180_cm_io/verilog/gf180_cm_io.v`, module `gf180_cm_io__asig_out`;
  - LEF: Metal2 pins 0.38 um wide at pad x = 20, 25, 30, 35, 40, 45 um, y 348.4-350;
  - `magic/slot16_wrapper.mag`: slot pins `s16_an_1_vinp` .. `s16_an_1_en_3v3_b` at slot y 141.975 .. 116.975 um.
- [I] The pin list was not changed by the wide-pad work.
- Adding a pin means changing the pad's Verilog, LEF and mag and the slot wrapper on the harness fork. Under the
  15:30 rule that is not allowed. So at most **six nets** can cross between pad and slot.
- What crosses is free to choose; the names stay. The pin named `vinp` can carry any net. The slot-side labels keep
  the harness names.
- [V] **Geometry, from the harness views** (`magic/gf180mcu_padframe.mag`, `chipalooza_frame.mag`,
  `slot16_wrapper.mag`; wide build, frame coordinates):
  - The pad `pad_s16_an_1` sits on the chip's left edge at frame y 1817-1892 um, with its core edge at x 350 um.
  - Slot 16's left edge is at x 349.76 um.
  - The six pad pins map to frame y 1872 .. 1847, which is slot y 142.4 .. 117.4. They face the slot pins directly.
  - So the harness link is a few um long. The line length is set by where the slot-side block sits.
- [V] Slot keep-out: `aloisius_art` (slot x 70-207.3, y 103.2-310, COMP and Metal1-5) is about 66 um from the pins
  (COMMON_RULES section 2).
- [I] The block therefore belongs at slot x about 5-68 um, around y 90-165, or below the art. Then the lines are
  about 20-150 um long.

## 1. Blocks and drawn areas

These are the bounding boxes of the cells used in the 155 um layout. [V] They were read with KLayout from
`macros/gf180mcu_IOPadDiff2Single/layout/klayout/prims/*.gds` and from the l1 libraries named in
`scripts/l2_output_pad/build_wide.py`.

| Block | Devices | Cells | Area (um2) |
|---|---|---|---:|
| Output stage | OP (10 fingers, 600 um), ON (6 fingers, 222 um), replicas RP1 (`prep`) / RN1 (`nrep`) | the pad's own transistors, below the free zone | 0 |
| Front end | XA XB XC1 XC2 (pairs, tails, 150 kOhm degeneration) | `d2s_units4` (with `deg_r4_ab` in its channel), 35.7 x 124.1 | 4432 |
| Fold sinks | XSX XSY | `nsink_d2s_pad` | 1653 |
| Fold cascodes | XCX XCY | `d2s_ncasc2` | 969 |
| PMOS mirror and cascodes | XPL XPR XPCL XPCR | `pmos_d2s_loads` 784, `pmos_d2s_load_cascodes` 419 | 1203 |
| Class-AB control | NCL FNL NCA ABN RN2; ABP FPL RP2 | `nab_d2s_pad` 590, `pmos_d2s_classab_tubs` 199 | 789 |
| Miller capacitors and 2 kOhm stages | XCMA XCMB, XSPA XSPB (resistors, diodes) | `d2s_cma` 697, `d2s_cmb` 697, `d2s_rsa` 62, `d2s_rsb` 62, `d2s_dio` 50 | 1568 |
| Gate clamps and switches | SA SABP IEP; SB | `d2s_psw2` 141, `d2s_nsb` 41 | 182 |
| Bias tree | NI NBP NABP NBPC BN; BP PBN PBNC; PABN PCN2 BPC | `nmirror_tree_pad` 1756, `pmos_d2s_bias_tails` 596, `d2s_ptails2` 555 | 2907 |
| Tree and enable, small devices | TGN TDN TDI SABN IEN BNC DC1-3 PDE1-2 | `d2s_nmisc2` | 1642 |
| `en_delay` | XDLP XDIP XDIN XDC XD2P/N XD3P/N | `d2s_edp` 196, `d2s_edn3` 107, `d2s_edc` 216 | 519 |
| Level shifter | XM1-XM10, XI1 XI2 | `d2s_lsn` 240, `d2s_lsp` 210, 2 x `std_inv_2` 40 | 490 |
| **Total** | | | **16354** |

**Free room in the pad.** [V] `macros/gf180_cm_io/docs/ROOM_AND_LAYERS.md`: about 7960 um2, on Metal1 and Metal2
only. It is made of:
- D0: 70 x 54.75 um;
- D1: 70 x 35 um;
- D2 and D3: 17.75 x 47.25 um each.

The resistor-and-diode block stays in place.

[I] About 5000 um2 of cells is the most that routes there. This comes from the 1 Dec attempt on the 75 um pad: 4958
um2 of cells, 18 of 21 nets routed before the course changed (RUNLOG 1 Dec).

## 2. What goes into the pad

**The output devices are already in the pad.** OP, ON and their replica legs are the pad's own transistors, so
"preferring the class-AB output devices" costs no free room. The question is which of their neighbours fit through
six pins. The candidate cuts are:

| Cut | In the pad, besides the output stage | Nets that cross | Pad cells (um2) | Fits 6 pins |
|---|---|---|---:|---|
| **G, at the output gates (proposed)** | Miller capacitors with the 2 kOhm stages; the gate clamps SA and SB; a 2-device inverter `en_bd = not en_hvd`; a weak pull-down on `en_hvd` (as PDE1 / PDE2) | `a`, `b`, `dabp`, `dabn`, `vfb`, `en_hvd` | about 2100 | yes, all 6 |
| G+AB | as G, plus ABP, ABN, NCA, RP2, RN2, so the class-AB translinear loop stays local | `a`, `b`, `vabp`, `vabn`, `vcn2`, `vfb`, `en_hvd` | about 2500 | no (7) |
| F, at the fold nodes (the 1 Dec assumption A1) | fold cascodes, mirror, class-AB control, switches, Miller capacitors with the 2 kOhm stages | `x`, `y`, `vfb`, `vabp`, `vabn`, `vbnc`, `vbpc`, `vcn2`, `en_hvd`, `en_bd` | about 5000 | no (10) |
| All in the pad | everything | the 6 original pins | 16354 | area: no |

Why some parts must stay in the pad whatever the cut:

- **Miller capacitors and 2 kOhm stages.** Otherwise the bond-pad net itself, with its ESD exposure, would have to
  enter the slot.
- **Gate clamps SA and SB, with their own pull-down and inverter.** These are needed for criterion 3. The slot's 5 V
  is power-gated (register 0x51 bit 1); the ring is not. With the slot off, `a` would fall low and OP would drive the
  pad high. The pull-down makes a floating `en_hvd` mean "clamped", so OP and ON stay off and the pad stays at high
  impedance.

About 5900 um2 of the free room stays empty under G. It can take ring decoupling as MOS capacitors (DVDD-DVSS), which
the output stage can use. It is reserved for F, should the owner allow more pins.

## 3. What moves to the slot (cut G)

About 14250 um2 of cells:

- the front end (units and resistors);
- the fold sinks and cascodes, and the mirror and its cascodes;
- the whole class-AB control (NCL FNL NCA ABN RN2 ABP FPL RP2) with SABP and SABN;
- IEP and IEN;
- the bias tree and `d2s_nmisc2`, without PDE: it stays on `en_3v3`, which is now slot-internal;
- `en_delay`;
- the level shifter.

All of these run on the slot's `vdd_5v0` / `vss_5v0`, which is DVDD behind the slot's power gate
(`docs/migration/g2-slot/INTERFACE.md` section 1).

- The level shifter's input inverters move from the pad's always-on `VDD` to the slot's gated `vdd_3v3`. g2-slot
  should check that this is acceptable.
- The old pins `vinp vinn vref iref en_3v3` become slot-internal nets; the slot already makes all of them.
- [I] With routing, the block needs about 20000 to 24000 um2 at 60-70 % fill. It should sit next to the pad, as in
  section 0. l2-slot owns that floorplan and shares the strip left of `aloisius_art` with the input pad's slot-side
  block.
- [I] The wide layout's strips can be reused almost as drawn: EL (units, sinks) and EH (tree, mirror,
  `nmisc2`, level shifter) are each about 36-40 um wide and 280 um tall.

## 4. The six crossing nets (cut G)

DC values are from an operating point of the source netlist at typical, 27 C, with 1 kOhm from the pad to vref (the
same bench as `results/iq_trace_tt.txt`). Each row gives the values at DVDD = 3.0 V and at 5.5 V.

| Harness pin (pad x / slot y, um) | Net | From → to | DC voltage | DC current | Impedance and sensitivity |
|---|---|---|---|---|---|
| `vinp` (20 / 142.0) | `a`: OP gates (7 stubs `pg*`) and CMA | slot → pad | 2.04 / 4.54 V | 0 | high: dominant-pole node, the folded cascode's output (PCR drain); about 1-2 pF of OP gate and CMA at the pad end [I] |
| `vinn` (25 / 137.0) | `dabp`: RP1 (`prep`), and RP2 in the slot | both ways | 2.12 / 4.62 V | 10.0 / 10.3 uA (RP2) | low (diode-connected replica leg) |
| `vref` (30 / 132.0) | `b`: ON gates (6 stubs `ng*`) and CMB | slot → pad | 0.81 / 0.82 V | 0 | high, like `a` (CY drain) |
| `iref` (35 / 127.0) | `dabn`: RN1 (`nrep`), and RN2 in the slot | both ways | 0.70 / 0.71 V | 10.1 / 10.7 uA (RN2) | low |
| `en_3v3` (40 / 122.0) | `vfb`: the pad's protected node `ana`, to the gates of C1 and C2 | pad → slot | 1.00 V | 0 | driven by the pad through the CDM block's resistors |
| `en_3v3_b` (45 / 117.0) | `en_hvd`: ring level, high = enabled | slot → pad | 0 V or DVDD | gates only, plus the pull-down (about 1 uA) | the only switching line; it switches only on enable and disable |

- Pitch: 5 um at both ends, Metal2.
- Order: `a` and `b` are each flanked by a quiet low-impedance replica line (`dabp` between them, `dabn` below `b`).
  `en_hvd` sits at the far end, behind `vfb`.

**Stability with the lines.** This was simulated on the source netlist by putting a pi line on each of `a`, `b`,
`dabp`, `dabn` and `vfb` between the slot part and the pad part, plus coupling between neighbours. Not finished; see section 6. Script: `scripts/l2_output_pad/sim_partition_lines.py`.

## 5. Risks

1. **Stability with longer gate lines.** [I] Low risk. The Miller capacitors stay at the gates and close their loops
   inside the pad. A 200 um Metal2 line adds about 40 fF against about 1-2 pF already on `a` and `b`. Not simulated
   (section 6).
2. **Coupling into `a` and `b`.** These are high-impedance nodes.
   - Inside the slot, route them away from logic, with DVSS shields if they run beside it.
   - On the pad side they run about 10-20 um of Metal2 from the pins to the stubs.
   - `en_hvd` switches only at enable and disable, when the clamps are acting anyway.
3. **Pin count.** All six pins are used and none is spare. The names no longer describe the nets (`vinp` carries
   `a`). Documentation and the slot-side labels must state the mapping. Chip-level LVS compares by name, which is
   unaffected.
4. **Back-powering of the slot.** When the slot's 5 V is off and the pad is clamped, SA holds `a` at DVDD. In the
   slot, `a` is the drain of PCR, whose n-well is on the gated `vdd_5v0`. That junction then conducts from DVDD,
   through SA, into the dead slot domain. [U] Estimate: up to SA's current, below 1 mA; not simulated. Options:
   - keep the slot's 5 V on whenever the ring is up (operating rule);
   - replace SA by a weak pull-up of about 1-10 uA, which also keeps OP off; check it against pad edges coupling
     through OP's gate-drain capacitance;
   - g2-output-pad picks one.
5. **Class-AB quiescent current.** The translinear loops RP2-RP1 / ABP-OP and RN2-RN1 / ABN-ON now span pad and slot:
   about 100 um or more, and two thermal regions, since the output stage heats when it drives. I_Q follows gradients
   and self-heating more than before. These were already different device types. [U] To check over the joint
   corners with a temperature difference between pad and slot.
6. **Fail-safe and ESD.**
   - With the ring off, nothing changes.
   - The pad pin driven outside the rails: same pad structure; the clamps are local.
   - `vfb` (`ana`, behind the pad's CDM block) now runs on into the slot to the gates of C1 and C2. The protection is
     still the pad's block.
7. **Slot area and supplies.** About 14250 um2 of cells (about 20000 or more with routing) next to the slot's left
   edge. The strip left of `aloisius_art` is about 66 um wide and is shared with the input pad's slot-side block;
   l2-slot to confirm. The level shifter's input supply changes, as in section 3.

If the owner allows the pad pin list to grow (a harness change), cut F keeps `a` and `b` inside the pad. That is the
better circuit, but it needs 10 pins.

## 6. Simulated check of the lines

The lines were added to the source netlist; the loop and closed-loop decks of `d2s_sim.py` were run at typical,
27 C.

**Not finished.** The run was stopped when the plan changed. There are no results and no output file.
