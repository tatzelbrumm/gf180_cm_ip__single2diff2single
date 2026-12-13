# Slot 16 switch matrix: test modes, bit budget, truth tables

**Revision 2, 13 Dec 2026: rewritten with the owner's decisions of 13 Dec** (section 10), by l1-logic-macros on the
owner's request.
- Revision 1 was the coordinator's draft of 12 Dec (`migration` e3d1d6a4).
- The sheet that draws this revision: `macros/s16_ctrl/schematic/xschem/s16_switch_matrix.sch`, explained in
  `docs/migration/l1-logic-macros/S16_SWITCH_MATRIX_SHEET.md`.

**What changed against revision 1:**
- **Buses 2 and 3 now have one kind of signal each:**
  - bus 2 is the voltage line (external `vcm` / `vref` in, one monitor out);
  - bus 3 is the current line (external bias current in, one reference current out).
- **XBL is gone,** and the monitor and the reference current to the bus are one field each.
- **The bus series resistors are smaller:** 5 kΩ on bus 0 / 1 and 2 kΩ on bus 2 / 3, instead of 50 kΩ (section 7).
- **Remaining bus conflicts are resolved in hardware.**
- **Read-back on `dig_out`, in four pages** chosen by `PG` = `dig_in[23:22]`: the decoded state, the raw word (two
  pages) and a check pattern (section 2).
- **`pad_ref_rb`, `oa_core_pd` and `bg_core_pd` become full macros** (section 9).

**Still to confirm** (marked TO CONFIRM on the sheet; section 10): only RB2 / RB3 (section 7), which g2-slot checks
with its `pad_ref_rb` deck. Closed on 13 Dec:
- the priority order and the pull-downs while not valid (TO CONFIRM 1, 2);
- RB0 / RB1 = 5 kΩ: simulated stable in modes E / F, and the owner accepts the slower input pad there (TO CONFIRM 3);
- the read-back pages (TO CONFIRM 4);
- who builds the three bias macros (TO CONFIRM 5).

## 1. Is there enough digital I/O?

**Yes.** The harness gives slot 16 a **24-bit control word**, `dig_in[23:0]`.

- **Each slot has its own copy.** Its `user_project_control` latches the bits, gated by the slot select (harness
  `verilog/rtl/user_project_control.v`).
- **The word is held** while other slots are being programmed.
- **The harness, not the slot, sets these enables per slot:**
  - `enable`;
  - `analog_ena[3:0]`: connects the slot's analog pins to bus lines 0..3, through the harness's per-slot bus switch;
  - `ibias_ena[1:0]`: harness current bias 0 / 1;
  - `vbias_ena`: harness voltage bias.

  None of them costs a `dig_in` bit.
- **Outputs:** 12 `dig_out` bits. Revision 2 uses them for read-back, in four pages (section 2).
- **Power-up:** the latches come up random. The harness procedure zeroes a slot's word before deselecting it. Hence
  the guard code `KEY`: an all-zero or random word must leave the slot safe.

| Field | Bits | Function |
|---|---|---|
| `SIG` | 3 | signal mode: A to F, plus 2 isolation codes |
| `BIN`, `BOUT`, `BRB` | 3 × 2 | bias source of the input pad, the output pad and the replica bias generator: i to iv |
| `IREF` | 2 | reference current to the current line (bus 3): none / Oguey-Aebischer / bandgap |
| `VCM`, `VREF` | 2 × 2 | pad bias voltages: replica / harness `vbias` / external on the voltage line (bus 2) / off |
| `MON` | 2 | monitor on the voltage line (bus 2): none / replica `vcm_rb` / replica `vref_rb` |
| `KEY` | 2 | guard: the decoder acts only on `KEY = 01` |
| `PG` | 2 | read-back page on `dig_out` (owner, 13 Dec) |
| spare | 3 | |
| **Total** | **24** | 21 used |

## 2. Bit assignment (approved, decision 1) and read-back (decision 5)

The fields that survive from revision 1 keep their approved positions. Bits freed by merging fields become spares.

| Bit(s) | Field | | Bit(s) | Field |
|---|---|---|---|---|
| 2:0 | `SIG` | | 16:15 | `VREF` |
| 4:3 | `BIN` | | 18:17 | `MON` (revision 1: `MCM`, `MREF`) |
| 6:5 | `BOUT` | | 19 | spare (revision 1: `XBL`) |
| 8:7 | `BRB` | | 21:20 | `KEY` (20 = 1, 21 = 0) |
| 10:9 | `IREF` (revision 1: `OAB`) | | 23:22 | `PG`, read-back page (owner, 13 Dec) |
| 12:11 | spare (revision 1: `BGB`) | | | |
| 14:13 | `VCM` | | | |

- **Valid word:** `valid = enable AND d20 AND NOT d21`.
- **Not valid:**
  - every switch is open;
  - both pads are disabled;
  - every bias core is off;
  - `vcm` and `vref` are pulled down (confirmed by the owner, 13 Dec; section 6).
- **Normal operation is a word with only `KEY` set:**

  | Item | Normal state |
  |---|---|
  | Signal mode | A |
  | Bias of every consumer | Oguey-Aebischer |
  | Pad bias voltages | from the replica |
  | Monitor and bus 3 | off |

**Read-back, `dig_out[11:0]`, in four pages** (decision 5; pages decided by the owner on 13 Dec, TO CONFIRM 4 closed).
The page select `PG` = `dig_in[23:22]` acts **regardless of `KEY` and `valid`**, so the raw word can be read back even
when it is not valid.

| `PG` | Page | `dig_out[11:0]` |
|---|---|---|
| 00 | 0 | the decoded state after the priority (map below) |
| 01 | 1 | the latched `dig_in[11:0]` |
| 10 | 2 | the latched `dig_in[23:12]` (bits 23:22 read back as the page select itself, `10`) |
| 11 | 3 | the fixed check pattern 0xBAD, `1011 1010 1101` (bit 11 = 1, bit 0 = 1; owner, 13 Dec). Its bit-reversed read, 0xB5D, differs, so a swapped bus shows. |

- **`enable` does not gate `dig_out`.**
  - The mux runs whenever the slot's `vdd_3v3` is up, so a word can be written and read back before `enable` is set.
  - Page 0 then shows `valid` = 0 and all enables off.
  - **Today's behaviour, for comparison:** `slot_16` holds `dig_out[11:0]` low permanently, through NMOS pull-downs
    XDO0..11 (gates on `vdd_3v3`); `enable` does not gate them either.
  - The harness reads only the selected slot's `dig_out`, through its own multiplexer (`user_project_control.v`).
- **"Latched":** the slot sees `dig_in` through the harness's per-slot latches (`dlxtp_2` in `user_project_control.v`),
  so pages 1 and 2 show what those latches hold. The slot adds no latch of its own.
- **Cost:** 12 4-to-1 multiplexers (`std_mux4_2`, the Avalon `mux4_2`). Page 3 needs one tie-high and one tie-low cell.

**Page 0, the decoded state:**

| Bit | Meaning | | Bit | Meaning |
|---|---|---|---|---|
| 0 | `valid` | | 6 | `en_rxh1`: harness receiver 1 on (replica generator) |
| 1 | `en_s2d`: input pad enabled | | 7 | `en_rxe`: external current receiver on (bus 3 is an input) |
| 2 | `en_d2s`: output pad enabled | | 9:8 | user of bus 2: 00 none, 01 `vcm` external, 10 `vref` external, 11 monitor |
| 3 | `en_oa`: Oguey-Aebischer core on | | 10 | bus 3 carries a reference current out |
| 4 | `en_bg`: bandgap core on; = `valid` since 13 Dec (owner, ~07:55: "bandgap on whenever the replica runs") | | 11 | priority applied: the word asked for a conflicting use, and a request was dropped |
| 5 | `en_rxh0`: harness receiver 0 on (pads) | | | |

## 3. Signal modes, `SIG`

Nets:
- `outp`, `outn`: input-pad outputs (S2D);
- `vinp`, `vinn`: output-pad inputs (D2S);
- `bus0`, `bus1`: analog bus lines 0 and 1, behind the series resistors RB0 / RB1 (5 kΩ, section 7).

| `SIG` | Mode | ld (outp–vinp, outn–vinn) | lx (outp–vinn, outn–vinp) | sb (outp–bus0, outn–bus1) | bd (bus0–vinp, bus1–vinn) | input pad enable | output pad enable | Harness `analog_ena` |
|---|---|---|---|---|---|---|---|---|
| 000 | **A** straight | on | off | off | off | 1 | 1 | – |
| 001 | **B** crossed | off | on | off | off | 1 | 1 | – |
| 010 | **C** input pad to bus | off | off | on | off | 1 | **0** | 0, 1 |
| 011 | **D** bus to output pad | off | off | off | on | **0** | 1 | 0, 1 |
| 100 | **E** = A, tapped to bus | on | off | on | off | 1 | 1 | 0, 1 |
| 101 | **F** = B, tapped to bus | off | on | on | off | 1 | 1 | 0, 1 |
| 110 | isolate, pads on | off | off | off | off | 1 | 1 | – |
| 111 | isolate, pads off | off | off | off | off | 0 | 0 | – |

- **E and F use the existing sb switches** (decision 2). The bus carries the input-pad polarity: in F,
  `bus0 = outp = vinn`. No switch is added.
- **Pad enables are split.** `slot_16` needs `en_3v3_s2d` and `en_3v3_d2s`. A disabled pad also loses its bias: its
  channel `en<k>_b` goes high.
- **Decode** (each AND `valid`): ld on A, E; lx on B, F; sb on C, E, F; bd on D.
  - `en_s2d = valid AND NOT (D or 111)`;
  - `en_d2s = valid AND NOT (C or 111)`.

## 4. Bias current sources, `BIN` / `BOUT` / `BRB`

Three consumers, each one output channel of `bias_dist_pd`:

| Consumer | Net | Field |
|---|---|---|
| Input pad | `s2d_iref` | `BIN` |
| Output pad | `d2s_iref` | `BOUT` |
| Replica bias generator | `irb`, and `ivcm` with it | `BRB` |

Today `ivcm` always comes from the bandgap (XPBV / XPBCV). Under `BRB` it follows the replica generator's selection.

| Code | Source | Block that provides the mirror gates | Harness setting needed |
|---|---|---|---|
| 00 | i Oguey-Aebischer | `oa_core_pd` (to become a full macro, section 9) | – |
| 01 | ii Banba bandgap | `bg_core_pd` (to become a full macro) | – |
| 10 | iii harness current bias | new receivers: an NMOS diode, turned to PMOS gates. `ibias0` feeds the pads, `ibias1` the replica generator (decision 3) | `ibias_ena[0]` or `[1]` |
| 11 | iv external current | new receiver on the **current line, bus 3**, behind RB3; one switch connects it (`ext_in`) | `analog_ena[3]` |

- **Branches:** each channel gets four cascoded PMOS branches into its drain node, one per source. Today it has two.
- **Selecting a source** is done by its cascode gate (vpc of the source, or vdd for off). That is today's `selbg`
  scheme, extended from 1 of 2 to 1 of 4. It is decoded one-hot per channel: 12 lines.
- **One external current may serve several channels.** If two or three channels select iv, one receiver feeds all
  their branches. This is not a bus conflict.
- **Enables, derived, not stored:**

  | Line | Equation |
  |---|---|
  | `ext_in` = `en_rxe` | valid AND (BIN or BOUT or BRB = 11) |
  | `en_rxh0` | valid AND (BIN or BOUT = 10) |
  | `en_rxh1` | valid AND BRB = 10 |
  | OA core on | valid AND (any channel = 00 OR effective IREF = 01) |
  | BG core on | valid AND (any channel = 01 OR effective IREF = 10) |

- **Enables added by the decoder** (13 Dec). This document did not list them, but the blocks need them. All are 5 V,
  each from one level shifter:

  | Line | Equation | Goes to |
  |---|---|---|
  | `en_oa_b`, `en_bg_b` | NOT `en_oa`, NOT `en_bg` | the cores' `en_b` (`oa_core_pd`, `bg_core_pd` take `en` and `en_b`) |
  | `en_rb` / `en_rb_b` | valid / NOT valid | `pad_ref_rb` `en` / `en_b`, and the replica channel's `en_b` in `bias_dist_pd` (today `en5` / `en5_b`) |
  | `bch_s2d_b` | NOT `en_s2d` | `bias_dist_pd` input-pad channel `en_b`: a disabled pad loses its bias (section 3) |
  | `bch_d2s_b` | NOT `en_d2s` | `bias_dist_pd` output-pad channel `en_b` |

- **Harness lines:** both `ibias0` and `ibias1` *source* current into the slot (`idac1_source`, `idac2_source`).
  `slot_16` has no ports for them yet; the wrapper does.

## 5. Reference current to the current line, `IREF`

| Code | Goes to bus 3 | Harness `analog_ena` |
|---|---|---|
| 00 | none | – |
| 01 | Oguey-Aebischer current | 3 |
| 10 | bandgap current | 3 |
| 11 | none (reserved) | – |

- One extra PMOS output branch per core sources the current into bus 3, through RB3.
- The meter on the bus sinks it at a voltage inside the branch's compliance. With RB3 = 2 kΩ, the resistor adds less
  than 0.1 V at 50 µA (section 7).

## 6. Pad bias voltages, `VCM` / `VREF`, and the monitor `MON`

| Code | `vcm` to both pads (`VCM`) | `vref` to the input pad (`VREF`) | Harness setting needed |
|---|---|---|---|
| 00 | 1 replica `vcm_rb` | 1 replica `vref_rb` | – |
| 01 | 2 harness `vbias` | 2 harness `vbias` | `vbias_ena` |
| 10 | 3 external, on the **voltage line, bus 2** | 3 external, on the **voltage line, bus 2** | `analog_ena[2]` |
| 11 | off: disconnected, pulled down (XPDV) | off: disconnected, pulled down (XPDR) | – |

| `MON` | Monitor on bus 2 | Harness `analog_ena` |
|---|---|---|
| 00 | none | – |
| 01 | replica `vcm_rb` | 2 |
| 10 | replica `vref_rb` | 2 |
| 11 | none (reserved) | – |

- **What the monitor sees:**
  - with the matching field = 00, the voltage the pads actually get;
  - otherwise, the unloaded replica.
- **Pull-downs while the word is not valid** (confirmed by the owner, 13 Dec):
  - `vcm_off = VCM = 11 OR NOT valid`, and `vref_off` likewise;
  - this keeps today's behaviour: `XPDV` / `XPDR` sit on `en5_b`, so `vcm` / `vref` are pulled down whenever the slot
    is off.
- **`slot_16` changes:**
  - **Remove** today's permanent links: bus 2 to `vcm` and bus 3 to `vref`. The resistors stay, now in front of the
    switches, at their new values (section 7).
  - **Add a port** for `vbias`.

## 7. Bus lines: one use each, priority, series resistors

| Line | Kind | Users |
|---|---|---|
| bus 0, bus 1 | signals | `SIG` only (C, D, E, F) |
| bus 2 | voltages | `VCM` = 10 and `VREF` = 10 (inputs); `MON` ≠ 00 (output) |
| bus 3 | currents | any of `BIN` / `BOUT` / `BRB` = 11 (input); `IREF` ≠ 00 (output) |

**Remaining conflicts: hardware priority** (decision 4). The decoder applies the priority and sets read-back bit 11.
The order was confirmed by the owner on 13 Dec:

| Line | Request | Result |
|---|---|---|
| bus 2 | `VCM` = 10 and `VREF` = 10 | `VCM` wins; `VREF` acts as 00 (replica), so the pads keep working |
| bus 2 | an external input (`VCM` or `VREF` = 10) and `MON` ≠ 00 | the input wins; the monitor is off |
| bus 3 | an external current (any channel = 11) and `IREF` ≠ 00 | the input wins; `IREF` is off |

The cost is a handful of 3.3 V gates in the decoder.

**Series resistors.** RB0 to RB3 sit between each `analog_bus` pin and the slot.

| Item | |
|---|---|
| Why 50 kΩ (g2-slot, 1 Dec, criterion 3) | Bus protection. If the slot's `vdd_5v0` is off while another slot or the tester drives a shared bus line, the switches' PMOS drain-to-n-well diodes would draw current from that line. The number came from `analog_switch_small`, which conducts about 7 mA unpowered. All loads behind the resistors were gates, so 50 kΩ cost nothing at DC (`slot_16.spice`, comment at XRB0..3). |
| Why that no longer holds | The harness's per-slot bus switch (`analog_ena`, register 0x51 bits 7:4) disconnects the slot whenever it is not under test, and all slots share `vdd_5v0`. The switches here are small xgates, which conduct about 0.26 mA unpowered at 3.3 V even without a resistor (`macros/glue/README.md`). And the new uses carry current or need bandwidth. |
| Current line (bus 3) | The bias currents are about 10 to 50 µA. `pad_ref_rb`'s test deck measures 10.7 to 11.6 µA, and the owner's limits are 35 / 46 µA. Through 50 kΩ that drops 0.5 to 2.3 V, more than a reference-current branch on a 3.0 V supply can give. **2 kΩ: under 0.1 V.** |
| Voltage line (bus 2) | No DC current; the resistor sets only the settling and limits a fault. **2 kΩ.** |
| Signal lines (bus 0 / 1) | **5 kΩ, simulated in modes E / F** (13 Dec, `macros/s16_ctrl/verification/bus_resistors/README.md`). Stable for any value from 0 to 500 kΩ and any bus capacitance from 10 pF to 1 nF, over all corners: phase margin ≥ 89.7° (mode A: 75.0°). Up to about 100 kΩ the value hardly matters: the bus capacitance becomes the input pad's load, and the pad slows to about 125 kHz at 10 pF, 30 kHz at 50 pF, 1.6 kHz at 1 nF (mode A: 1.72 MHz). 50 kΩ isolated no better than 5 kΩ; only ≥ 500 kΩ would. **Owner, 13 Dec: slower is acceptable as long as the part stays stable.** A resistive instrument costs accuracy whatever RB is (1 MΩ: −7 to −9.5 %), so E / F read-outs need a meter of at least about 100 MΩ. |

**RB0 / RB1 = 5 kΩ: closed** (owner, 13 Dec, on the E / F simulation). **RB2 / RB3 = 2 kΩ: still a proposal** (TO
CONFIRM 3; g2-slot checks it with the `pad_ref_rb` deck, section 9). Not simulated yet:
- the monitor (`MON`) loading the replica output with the bus capacitance, to be checked with the `pad_ref_rb` macro;
- the fault current into an unpowered slot.

In `ppolyf_u_1k_6p0`, W 1 µm, the values are L 5 µm and L 2 µm; the layout is to confirm the minimum length.

## 8. Size estimate (for the floorplan, not a design)

| Item | Count |
|---|---|
| Level shifters (`s16_ls5` chains: `std_inv_2` → `level_shift_5v` → `hv_inv_1`) | **37** (gate-level decoder, 13 Dec): 4 signal; 12 bias select; 8 `vcm` / `vref` select, including the two pull-downs; 2 monitor; 3 current-line switches (`iref_oa`, `iref_bg`, `ext_in`); 3 receiver enables; 2 core enables; `en_rb`; 2 bias-channel disables. List with loads: `docs/migration/l1-logic-macros/S16_SM_DECODER.md` |
| Transmission gates (`xgate`) | about 17: 8 signal, 6 pad voltage, 2 monitor, 1 external-current input |
| Cascoded PMOS branches, selected by cascode gate | 12 bias (4 per channel; 6 of them new), 2 reference-current outputs |
| 3.3 V decoder with priority and read-back | **122 logic gates** (30 `std_inv_2`, 44 `std_nand2_2`, 48 `std_nor2_2`), 12 `std_mux4_2`, 1 `std_tieh_4`, 1 `std_tiel_4` (gate-level decoder `s16_sm_decoder.sch`, 13 Dec) |

- **Level-shifter area:** in R. T. Edwards' arrangement (8.91 µm pitch, 16.3 µm high), three rows of 13 take about
  120 × 50 µm.
- **New `slot_16` ports:** `dig_in7` … `dig_in23`, `dig_out0` … `dig_out11` (now driven), `ibias0`, `ibias1`, `vbias`.

## 9. The bias blocks as full macros (owner, 13 Dec)

Today these are layout blocks, each with GDS, LVS netlists and xschem sheets:
- `pad_ref_rb`, the replica bias generator;
- `oa_core_pd`, the Oguey-Aebischer core;
- `bg_core_pd`, the bandgap core.

Unlike `OgueyAebischerBias` and `ClassABBias` / `ClassABBiasBG`, they have **no README, no testbench and no CACE
suite**.

**Decision (owner, 13 Dec):** all three become full macros, built like `OgueyAebischerBias`. Each gets:
- its circuit sheets, with symbol and README;
- a testbench;
- a CACE suite: outputs over supply, temperature and corners; against the reference currents; start-up; power-down.

**Names and ports stay.** `pad_ref_rb` is the replica-bias macro itself; revision 1's working name `ReplicaBias` is
dropped (decision 6). Its ports stay `iref`, `ivcm`, `vcm`, `vref`, `en`, `en_b`.

**Builders (owner, 13 Dec; TO CONFIRM 5 closed):** l2-slot draws the layouts; g2-slot makes them full macros, with the
`pad_ref_rb` testbench and the CACE decks for all three. g2-slot's `pad_ref_rb` deck also covers RB2 / RB3: the
monitor loading the replica output with the bus capacitance (section 7).

## 10. Decisions (owner, 13 Dec) and what is still to confirm

| # | Question of revision 1 | Decision |
|---|---|---|
| 1 | Bit assignment, the guard `KEY`, the two isolation codes | approved; surviving fields keep their bits (section 2) |
| 2 | Bus polarity in E / F | input-pad side, with the existing sb switches |
| 3 | Harness current lines | `ibias0` to the pads, `ibias1` to the replica generator, as proposed |
| 4 | Bus 2 / bus 3 conflicts | reorder the lines first (bus 2 = voltages, bus 3 = currents); any remaining conflict by hardware priority |
| 5 | Read-back on `dig_out` | yes, after the reordering |
| 6 | The replica bias macro | `pad_ref_rb` is the macro; `oa_core_pd` and `bg_core_pd` too (section 9) |

**Also decided by the owner, 13 Dec:**
- one bus line for the external reference current, one for the external bias voltage, one for the monitor (`vcm` or
  `vref`);
- smaller bus resistors;
- separate switch columns for the signals and for the bias currents and voltages.

**To confirm** (marked TO CONFIRM on the sheet):

| # | Item | Proposal | Status |
|---|---|---|---|
| 1 | Priority order (section 7) | the external input wins over monitor or reference current; `VCM` wins over `VREF` | **confirmed**, owner, 13 Dec |
| 2 | Pull-downs while the word is not valid (section 6) | `vcm` / `vref` pulled down, as today | **confirmed**, owner, 13 Dec |
| 3 | Bus resistor values (section 7) | 5 kΩ on bus 0 / 1, 2 kΩ on bus 2 / 3 | bus 0 / 1 **closed** 13 Dec (E / F stable, slower accepted); bus 2 / 3 open, checked in g2-slot's `pad_ref_rb` deck |
| 4 | Read-back map (section 2) | the 12-bit map above | **closed**, owner, 13 Dec: four pages selected by `PG` = `dig_in[23:22]` (decoded state, raw word low / high, check pattern) |
| 5 | Who builds the three macros (section 9) | l2-slot | **closed**, owner, 13 Dec: l2-slot the layouts, g2-slot the full macros (testbench, CACE) |
