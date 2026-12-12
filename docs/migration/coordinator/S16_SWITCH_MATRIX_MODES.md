# Slot 16 switch matrix: test modes, bit budget, truth tables

Draft for the owner's review, 12 Dec 2026 (coordinator). Basis for a detailed design; nothing here is drawn yet.

- **Asked by the owner (12 Dec):**
  - signal modes A to F;
  - bias source i to iv for each pad and the replica bias generator;
  - reference current to the analog bus (v);
  - pad bias voltages 1 to 3, and the replica-voltage monitor 4;
  - the replica bias generator as a proper macro.
- **Replaces** the 7-bit code of `s16_mode` (migration 9186f600).

## 1. Is there enough digital I/O?

**Yes.** The harness gives slot 16 a **24-bit control word**, `dig_in[23:0]`.

- **Each slot has its own copy.** Its `user_project_control` latches the bits, gated by the slot select
  (harness `verilog/rtl/user_project_control.v`).
- **The word is held** while other slots are being programmed.
- **The harness, not the slot, sets these enables per slot:** `enable`, `analog_ena[3:0]` (connects the slot to
  analog bus line 0..3), `ibias_ena[1:0]` (harness current bias 0 / 1) and `vbias_ena` (harness voltage bias). None
  of them costs a `dig_in` bit.
- **Outputs:** the 12 `dig_out` bits are free for read-back. Today all are tied low.
- **Power-up:** the latches come up random. The harness procedure zeroes a slot's word before deselecting it. Hence
  the guard code in section 2: an all-zero or random word must leave the slot safe.

| Field | Bits | Function |
|---|---|---|
| `SIG` | 3 | signal mode: A to F, plus 2 isolation codes |
| `BIN`, `BOUT`, `BRB` | 3 × 2 | bias source of the input pad, the output pad and the replica bias generator: i to iv |
| `OAB`, `BGB` | 2 × 2 | Oguey-Aebischer and Banba bandgap current to analog bus 2 / 3 / both / none (v) |
| `VCM`, `VREF` | 2 × 2 | pad bias voltages: replica / harness `vbias` / external on the bus / off (1 to 3) |
| `MCM`, `MREF` | 2 × 1 | replica `vcm_rb` / `vref_rb` to the external voltmeter on the bus (4) |
| `XBL` | 1 | which bus line carries the external bias current (iv) |
| `KEY` | 2 | guard: the decoder acts only on `KEY = 01` |
| spare | 2 | |
| **Total** | **24** | 22 used |

## 2. Bit assignment (proposal)

| Bit(s) | Field | | Bit(s) | Field |
|---|---|---|---|---|
| 2:0 | `SIG` | | 16:15 | `VREF` |
| 4:3 | `BIN` | | 17 | `MCM` |
| 6:5 | `BOUT` | | 18 | `MREF` |
| 8:7 | `BRB` | | 19 | `XBL` |
| 10:9 | `OAB` (9: bus 2, 10: bus 3) | | 21:20 | `KEY` (20 = 1, 21 = 0) |
| 12:11 | `BGB` (11: bus 2, 12: bus 3) | | 23:22 | spare |
| 14:13 | `VCM` | | | |

- **Valid word:** `valid = enable AND d20 AND NOT d21`. This is the scheme of today's `s16_mode`
  (`valid = d3 AND NOT d4`), moved.
- **Not valid:** every switch is open, both pads are disabled and every bias core is off.
- **Normal operation is a word with only `KEY` set:**

  | Item | Normal state |
  |---|---|
  | Signal mode | A |
  | Bias of every consumer | Oguey-Aebischer |
  | Pad bias voltages | from the replica |
  | Monitors and bus outputs | off |

## 3. Signal modes, `SIG`

Nets, as in `s16_ctrl`:
- `outp`, `outn`: input-pad outputs (S2D);
- `vinp`, `vinn`: output-pad inputs (D2S);
- `bus0`, `bus1`: analog bus lines 0 and 1, behind the existing 50 kΩ series resistors XRB0 / XRB1.

| `SIG` | Mode | ld (outp–vinp, outn–vinn) | lx (outp–vinn, outn–vinp) | sb (outp–bus0, outn–bus1) | bd (bus0–vinp, bus1–vinn) | input pad enable | output pad enable | Harness `analog_ena` |
|---|---|---|---|---|---|---|---|---|
| 000 | **A** straight | on | off | off | off | 1 | 1 | – |
| 001 | **B** crossed | off | on | off | off | 1 | 1 | – |
| 010 | **C** input pad to bus | off | off | on | off | 1 | **0** | 0, 1 |
| 011 | **D** bus to output pad | off | off | off | on | **0** | 1 | 0, 1 |
| 100 | **E** = A, tapped to bus | on | off | on | off | 1 | 1 | 0, 1 |
| 101 | **F** = B, tapped to bus | off | on | on | off | 1 | 1 | 0, 1 |
| 110 | isolate, pads on (proposed) | off | off | off | off | 1 | 1 | – |
| 111 | isolate, pads off (proposed) | off | off | off | off | 0 | 0 | – |

- **Pad enables are split.** Today `en_3v3` drives both pads. C and D disable one pad, so `slot_16` needs
  `en_3v3_s2d` and `en_3v3_d2s`. A disabled pad also loses its bias: its channel `en<k>_b` goes high.
- **E and F use the existing sb switches.**
  - The bus therefore carries the input-pad polarity: in F, `bus0 = outp = vinn`.
  - The alternative is the output-pad polarity (bd instead of sb). **Owner to decide.**
- **Decode:**

  | Switch | On when `valid` and `SIG` is |
  |---|---|
  | ld | A, E |
  | lx | B, F |
  | sb | C, E, F |
  | bd | D |

  - `en_s2d = valid AND NOT (D or 111)`;
  - `en_d2s = valid AND NOT (C or 111)`.

## 4. Bias current sources, `BIN` / `BOUT` / `BRB`

There are three consumers. Each is one output channel of `bias_dist_pd`:

| Consumer | Net | Field |
|---|---|---|
| Input pad | `s2d_iref` | `BIN` |
| Output pad | `d2s_iref` | `BOUT` |
| Replica bias generator | `irb`, and `ivcm` with it | `BRB` |

Today `ivcm` always comes from the bandgap (XPBV / XPBCV). Under `BRB` it follows the replica generator's selection.

| Code | Source | Block that provides the mirror gates | Harness setting needed |
|---|---|---|---|
| 00 | i Oguey-Aebischer | `oa_core_pd` (exists) | – |
| 01 | ii Banba bandgap | `bg_core_pd` (exists) | – |
| 10 | iii harness current bias | new receiver: NMOS diode, turned to PMOS gates. `ibias0` feeds the pads, `ibias1` the replica generator (proposal) | `ibias_ena[0]` or `[1]` |
| 11 | iv external, via the analog bus | new receiver on bus 2 or bus 3 (`XBL`), same circuit | `analog_ena[2]` or `[3]` |

- **Branches:** each channel gets four cascoded PMOS branches into its drain node, one per source. Today it has two.
- **Selecting a source** is done by its cascode gate (vpc of the source, or vdd for off). That is today's `selbg`
  scheme, extended from 1 of 2 to 1 of 4. Decoded one-hot per channel: 12 lines.
- **Core enables are derived, not stored:**
  - OA core on = valid AND (any channel = 00 OR `OAB` ≠ 00);
  - BG core on = valid AND (any channel = 01 OR `BGB` ≠ 00);
  - receivers likewise.
- **Harness lines:** both harness lines (`ibias0` / `ibias1`) *source* current into the slot (`idac1_source`,
  `idac2_source`). `slot_16` has no ports for them yet; the wrapper does.

## 5. Reference current to the analog bus, `OAB` / `BGB` (v)

| Code (bit bus 3, bit bus 2) | Oguey-Aebischer current (`OAB`) / bandgap current (`BGB`) goes to | Harness `analog_ena` |
|---|---|---|
| 00 | none | – |
| 01 | bus 2 | 2 |
| 10 | bus 3 | 3 |
| 11 | bus 2 and bus 3 in parallel (ties the two lines) | 2, 3 |

- One extra PMOS output branch per core sources the current into the bus line.
- The meter on the bus sinks it at a voltage inside the branch's compliance, to be set in the detailed design.

## 6. Pad bias voltages, `VCM` / `VREF`, and monitors `MCM` / `MREF`

| Code | `vcm` to both pads (`VCM`) | `vref` to the input pad (`VREF`) | Harness setting needed |
|---|---|---|---|
| 00 | 1 replica `vcm_rb` | 1 replica `vref_rb` | – |
| 01 | 2 harness `vbias` | 2 harness `vbias` | `vbias_ena` |
| 10 | 3 external on bus 2 | 3 external on bus 3 | `analog_ena[2]` / `[3]` |
| 11 | off: disconnected, pulled down (XPDV) | off: disconnected, pulled down (XPDR) | – |

| Bit | Monitor | Harness `analog_ena` |
|---|---|---|
| `MCM` = 1 | replica `vcm_rb` to bus 2 | 2 |
| `MREF` = 1 | replica `vref_rb` to bus 3 | 3 |

- **What the monitor sees:**
  - with `VCM` = 00, `MCM` measures the voltage the pads actually get;
  - with `VCM` ≠ 00, it measures the unloaded replica.
- **`slot_16` changes:**
  - **Remove** the permanent links of today: XRB2 (`analog_bus2` – `vcm`) and XRB3 (`analog_bus3` – `vref`). Their
    50 kΩ resistors stay, now in front of the switches.
  - **Add a port** for `vbias`.

## 7. Bus line conflicts (bus 2, bus 3)

At most **one** function may use a bus line at a time.

| Line | Users |
|---|---|
| bus 2 | `OAB` bit 9, `BGB` bit 11, `VCM` = 10, `MCM`, external bias current with `XBL` = 0 |
| bus 3 | `OAB` bit 10, `BGB` bit 12, `VREF` = 10, `MREF`, external bias current with `XBL` = 1 |
| bus 0, bus 1 | `SIG` only |

- **Exception:** `OAB` = 11 (or `BGB` = 11) uses both lines alone.
- **Owner to decide:**
  - (a) the test script rejects conflicting words, with no hardware cost; or
  - (b) the decoder enforces a priority, at the cost of more 3.3 V gates.
  - Recommendation: (a), plus read-back of the decoded state on `dig_out`.

## 8. Size estimate (for the floorplan, not a design)

| Item | Count |
|---|---|
| Level shifters (`level_shift_5v` chains) | about 33: 4 signal, 12 bias select, 4 core / receiver enable, 4 to-bus, 6 vcm / vref select, 2 monitor, 1 `XBL` |
| Transmission gates (`xgate`) | about 22, plus 6 new cascoded bias branches (2 per channel) |
| 3.3 V decoder | a few dozen `gf180mcu_as_sc_mcu7t3v3` gates |

- **Level-shifter area:** three rows of 12 in R. T. Edwards' arrangement (8.91 µm pitch, 16.3 µm high) take about
  110 × 50 µm.
- **New `slot_16` ports:** `dig_in7..dig_in23`, `ibias0`, `ibias1`, `vbias`.

## 9. Replica bias generator as a macro (owner, 12 Dec)

`pad_ref_rb` is today a layout block: GDS, LVS netlists and xschem sheets. Unlike `OgueyAebischerBias` and
`ClassABBias` / `ClassABBiasBG`, it has **no README, no testbench and no CACE suite**.

**Proposal:** a macro, working name **`ReplicaBias`**, built like `OgueyAebischerBias`:
- the circuit sheets, `bias_tree_rb` + `vcm_rb` + `vref_s2d_rb` + `bypass_rb`, with symbol and README;
- a testbench and a CACE suite: `vcm` and `vref` over supply, temperature and corners; against `iref` / `ivcm`;
  start-up; power-down.
- `pad_ref_rb` stays its layout implementation, as `oa_core_pd` is for the Oguey-Aebischer bias.
- The ports stay `iref`, `ivcm`, `vcm`, `vref`, `en`, `en_b`.

## 10. Decisions for the owner

1. Bit assignment, the guard `KEY`, and the two isolation codes (sections 2 and 3).
2. Bus polarity in E / F: input-pad side (sb, proposed) or output-pad side (bd).
3. Harness current lines: `ibias0` to the pads and `ibias1` to the replica generator (proposed), or one line for all.
4. Bus 2 / bus 3 conflicts: test script (proposed) or hardware priority.
5. Read-back on `dig_out`: yes / no, and which bits.
6. The `ReplicaBias` macro: name, and who builds it.
