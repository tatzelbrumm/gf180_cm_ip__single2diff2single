<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# The proposed slot 16 switch matrix: how to read `s16_switch_matrix.sch`

**Sheet:** `macros/s16_ctrl/schematic/xschem/s16_switch_matrix.sch`, branch `claude/l1-logic-macros`.
- **Current sheet on this branch: g2-slot's revision** (`claude/g2-slot` 169c15ca, taken by path on 13 Dec, with its
  `s16_switch_matrix.sym`). Owner, 13 Dec, via the coordinator: "17 gates with the new bias_dist_pd". The 14
  bias-selection xgates (XS2D_*, XD2S_*, XIRB_*, XIOA, XIBG) and their ports are gone; the 28 one-hot select lines,
  `vpg_*` / `vpc_*` and `bus3` are new ports. This document still describes revision 2, apart from those changes.
  `gen_s16_switch_matrix.py` writes revision 2: do not run it over the current sheet. The layout follows the current
  sheet (`macros/s16_ctrl/layout/README_s16_switch_matrix.md`).
- **Revision 2, 13 Dec 2026:** rewritten after the owner's decisions of 13 Dec.
- **Revision 1:** f6a040a8, 12 Dec.
- **Renders:** `render/s16_switch_matrix.png` and `render/s16_switch_matrix.pdf`, in the same folder.

**Status: a proposal at functional level, drawn for the owner's review. It is not the final circuit, and nothing on
it is simulated.**

**What it draws.** `docs/migration/coordinator/S16_SWITCH_MATRIX_MODES.md`, revision 2, on this branch ("MODES"
below). That document holds the owner's decisions and the truth tables. The points still to confirm are marked in
red on the sheet; only TO CONFIRM 3 (RB2 / RB3) is left (section 8). The owner settled 1, 2, 4 and 5 on 13 Dec, and
they are no longer marked.

Labels used here:
- [M] taken from MODES;
- [S] a choice made for the drawing only.

**Changes against revision 1, by the owner's instructions of 13 Dec:**
- **Two switch columns:**
  - west: the signals and bus 0 / 1;
  - east: the bias voltages and currents and bus 2 / 3.
- **One kind of signal per bus line:**
  - bus 2 is the voltage line: external `vcm` or `vref` in, one monitor out;
  - bus 3 is the current line: the external bias current in, one reference current out.
- **Fewer switches.** The bus 3 copies of the voltage switches (`XVR3` on bus 3, `XMRF`), the four core-to-bus
  switches and the bus selector `XEX2` / `XEX3` are gone. In their place: `XMVR`, `XIOA`, `XIBG` and `XEXT`.
- **Smaller resistors:** RB0 / RB1 5 kΩ, RB2 / RB3 2 kΩ, instead of 50 kΩ (section 6).
- **The decoder gains `dig_out[11:0]`** (read-back), and resolves the remaining bus conflicts by priority.
- **Naming:** the replica-bias switches are renamed `XIRB_*`, so they no longer read like the resistors `RB<k>`.

## 1. Layout of the sheet

Left to right:

| Column | What is there |
| --- | --- |
| Left edge | Ports `vdd5`, `vdd3` at the top, `vss` at the bottom; the signal ports `outp`, `outn`, `vinp`, `vinn`, `analog_bus0`, `analog_bus1`; the pad enables `en_s2d`, `en_d2s`. |
| West bus resistors | `RB0`, `RB1`, between `analog_bus0` / `analog_bus1` and the internal nets `bus0` / `bus1`. |
| West trunks | `outp`, `outn`, `vinp`, `vinn`, `bus0`, `bus1`, as vertical lines. |
| **Group A, west switch column** | The 8 signal xgates, mirrored (flip): analog pins to the west, controls to the east. |
| Decoder | `XDEC` (`s16_sm_decoder.sym`), in the middle, with pins on both sides: the 3.3 V decode plus the level shifters to `vdd_5v0`. Its gate-level sheet is `s16_sm_decoder.sch` (`docs/migration/l1-logic-macros/S16_SM_DECODER.md`). |
| **Groups B1 and B2, east switch column** | B1 above: the pad bias voltages and the monitor. B2 below: the bias currents and the reference current. |
| East trunks | `vcm_rb`, `vref_rb`, `vbias`, `vcm`, `vref`, `bus2` (B1); `i_oa`, `i_bg`, `i_hb0`, `i_hb1`, `i_ext`, `s2d_iref`, `d2s_iref`, `irb`, `rx_ext_in`, `bus3` (B2). |
| East bus resistors | `RB2`, `RB3`. |
| Right edge | The bias ports, `analog_bus2` / `analog_bus3`, `enable`, `dig_in[23:0]`, `ibias0`, `ibias1`, `en_oa`, `en_oa_b`, `en_bg`, `en_bg_b`, `en_rb`, `en_rb_b`, `bch_s2d_b`, `bch_d2s_b`, `dig_out[11:0]`. |
| Text column | The bit assignment and read-back pages at the top, then each group's truth table beside the group. |

The signal-mode table (`SIG`) sits under the west column.

**Conventions:**
- **Controls.** Every switch is controlled by a pair `x` / `x_b`, which drives the xgate's `ena` / `ena_b`. `x` is
  the decoded control at 5 V, and `x_b` its complement. The pull-downs and the receivers take `x` alone.
- **Straight control wires.** Each decoder output sits at its switch's height, so each control is one straight wire
  from the decoder. Where one pair drives two switches (`ld`, `lx`, `sb`, `bd`), two short verticals tap the second
  switch.
- **Switch direction.** On every xgate, `in` is the source side and `out` the destination: `in` → `out` is the
  direction of the signal or current.
- **Trunks.** Each analog net is one vertical trunk. A dot marks every switch pin it serves, and one horizontal runs
  to its port. Lines that cross without a dot are not connected.
- **Supplies.** In each column, `vdd5` and `vss` run as straight verticals through the off-centre supply pins of
  every xgate and receiver.
  - The supply rails run along the top: `vdd5` at y 0, `vdd3` at y 40 to the decoder.
  - `vss` runs along the bottom.
- **Names.** Every net is named once:
  - by its port;
  - by a label at the decoder output (the controls);
  - or by a label on its trunk: `bus0` to `bus3`, `i_hb0`, `i_hb1`, `i_ext`, `rx_ext_in`.
- **Instance names.** `X<consumer>_<source>` for the bias switches:
  - consumers: `S2D` (input pad), `D2S` (output pad), `IRB` (replica bias generator);
  - sources: `OA`, `BG`, `HB` (harness bias), `EXT` (external).

## 2. Group A, west: signals and bus 0 / 1 (`SIG`, MODES section 3)

| Instance | Control | in → out | Function |
| --- | --- | --- | --- |
| `XLD1` | `ld` / `ld_b` | `outp` → `vinp` | straight: input-pad outputs to output-pad inputs |
| `XLD2` | `ld` / `ld_b` | `outn` → `vinn` | |
| `XLX1` | `lx` / `lx_b` | `outp` → `vinn` | crossed |
| `XLX2` | `lx` / `lx_b` | `outn` → `vinp` | |
| `XSB1` | `sb` / `sb_b` | `outp` → `bus0` | input-pad outputs to the analog bus |
| `XSB2` | `sb` / `sb_b` | `outn` → `bus1` | |
| `XBD1` | `bd` / `bd_b` | `bus0` → `vinp` | analog bus to the output-pad inputs |
| `XBD2` | `bd` / `bd_b` | `bus1` → `vinn` | |

- **Bus resistors.** `bus0` and `bus1` reach `analog_bus0` and `analog_bus1` through `RB0` and `RB1`:
  `ppolyf_u_1k_6p0`, W 1 µm, L 5 µm, about 5 kΩ (section 6).
- **Modes [M]:**

  | `SIG` | Mode | Switches on | Pads enabled |
  | --- | --- | --- | --- |
  | 000 | A, straight | ld | both |
  | 001 | B, crossed | lx | both |
  | 010 | C, input pad to bus | sb | input pad only |
  | 011 | D, bus to output pad | bd | output pad only |
  | 100 | E, A tapped to the bus | ld, sb | both |
  | 101 | F, B tapped to the bus | lx, sb | both |
  | 110 | isolate | none | both |
  | 111 | isolate | none | neither |

- **E and F tap the bus on the input-pad side, with the existing `sb` switches [M]** (decision 2). No switch is
  added for them.
- **Pad enables [M]:** the decoder outputs `en_s2d` and `en_d2s`. `slot_16` gets one enable per pad
  (`en_3v3_s2d`, `en_3v3_d2s`) instead of today's single `en_3v3`.

## 3. Group B1, east: pad bias voltages and the monitor on bus 2 (`VCM`, `VREF`, `MON`, MODES section 6)

| Instance | Control | in → out | Function |
| --- | --- | --- | --- |
| `XVC1` | `vcm_rep` / `vcm_rep_b` | `vcm_rb` → `vcm` | VCM = 00: the replica's `vcm` to both pads |
| `XVC2` | `vcm_hb` / `vcm_hb_b` | `vbias` → `vcm` | VCM = 01: the harness `vbias` |
| `XVC3` | `vcm_ext` / `vcm_ext_b` | `bus2` → `vcm` | VCM = 10: external voltage on the voltage line, bus 2 |
| `XPDV` | `vcm_off` (gate) | pull-down on `vcm` | VCM = 11: `vcm` open and pulled to `vss` |
| `XVR1` | `vref_rep` / `vref_rep_b` | `vref_rb` → `vref` | VREF = 00: the replica's `vref` to the input pad |
| `XVR2` | `vref_hb` / `vref_hb_b` | `vbias` → `vref` | VREF = 01 |
| `XVR3` | `vref_ext` / `vref_ext_b` | `bus2` → `vref` | VREF = 10: external, also on bus 2 (revision 1: bus 3) |
| `XPDR` | `vref_off` (gate) | pull-down on `vref` | VREF = 11 |
| `XMVC` | `mon_vcm` / `mon_vcm_b` | `vcm_rb` → `bus2` | MON = 01: the replica's `vcm` to bus 2 |
| `XMVR` | `mon_vref` / `mon_vref_b` | `vref_rb` → `bus2` | MON = 10: the replica's `vref` to bus 2 (revision 1: to bus 3) |

- **Bus resistor.** `bus2` reaches `analog_bus2` through `RB2`: W 1 µm, L 2 µm, about 2 kΩ.
  - Today's permanent links (bus 2 to `vcm`, bus 3 to `vref`) are gone [M].
- **Pull-downs [S]:** drawn like today's (`nfet_06v0`, W 1 µm, L 1 µm). On the sheet they are `PDV` / `PDR`; they
  become `XPDV` / `XPDR` in the netlist, by the PDK's `spiceprefix`.
- **What the monitor sees [M].** With the matching field = 00, the voltage the pads get; otherwise the unloaded
  replica.
- **Priority on bus 2 [M]** (confirmed by the owner, 13 Dec):
  - VCM = 10 and VREF = 10: VCM wins, and VREF acts as 00 (replica);
  - an external input (VCM or VREF = 10) wins over MON.

## 4. Group B2, east: bias currents and the reference current on bus 3 (`BIN`, `BOUT`, `BRB`, `IREF`, MODES sections 4 and 5)

| Instance | Control | in → out | Function |
| --- | --- | --- | --- |
| `XS2D_OA` | `s2d_oa` / `s2d_oa_b` | `i_oa` → `s2d_iref` | input pad from Oguey-Aebischer (BIN = 00) |
| `XS2D_BG` | `s2d_bg` / `s2d_bg_b` | `i_bg` → `s2d_iref` | from the Banba bandgap (BIN = 01) |
| `XS2D_HB` | `s2d_hb` / `s2d_hb_b` | `i_hb0` → `s2d_iref` | from the harness current `ibias0` (BIN = 10) |
| `XS2D_EXT` | `s2d_ext` / `s2d_ext_b` | `i_ext` → `s2d_iref` | external, from the current line (BIN = 11) |
| `XD2S_OA` … `XD2S_EXT` | `d2s_oa` … `d2s_ext` (+ `_b`) | `i_oa`, `i_bg`, `i_hb0`, `i_ext` → `d2s_iref` | output pad, BOUT = 00 … 11 |
| `XIRB_OA` … `XIRB_EXT` | `irb_oa` … `irb_ext` (+ `_b`) | `i_oa`, `i_bg`, `i_hb1`, `i_ext` → `irb` | replica bias generator, BRB = 00 … 11 |
| `XIOA` | `iref_oa` / `iref_oa_b` | `i_oa` → `bus3` | IREF = 01: OA reference current to bus 3 |
| `XIBG` | `iref_bg` / `iref_bg_b` | `i_bg` → `bus3` | IREF = 10: bandgap reference current to bus 3 |
| `XEXT` | `ext_in` / `ext_in_b` | `bus3` → `rx_ext_in` | bus 3 to the external-current receiver |
| `XRXE` | `en_rxe` | `rx_ext_in` → `i_ext` | receiver for the external current |
| `XRX0` | `en_rxh0` | `ibias0` → `i_hb0` | receiver for harness line 0: the pads (decision 3) |
| `XRX1` | `en_rxh1` | `ibias1` → `i_hb1` | receiver for harness line 1: the replica generator (decision 3) |

- **Bus resistor.** `bus3` reaches `analog_bus3` through `RB3`: W 1 µm, L 2 µm, about 2 kΩ. At 50 µA it drops under
  0.1 V.
- **Drawn as a crossbar, but the real selection is by cascode gate [M].** In the circuit, each consumer channel of
  `bias_dist_pd` gets four cascoded PMOS branches, one per source. A source is selected by its branch's cascode gate:
  `vpc` of the source, or `vdd` for off. That is today's `selbg` scheme, extended from 1 of 2 to 1 of 4.
- **What the drawn parts stand for:**
  - The xgates in this group stand for that selection.
  - `XIOA` / `XIBG` stand for one extra PMOS output branch per core.
  - `i_oa` and `i_bg` stand for the mirror gates of `oa_core_pd` and `bg_core_pd`.
  - The receivers are placeholder blocks (`s16_bias_rx.sym`). In MODES each is an NMOS diode, turned to PMOS gates.
- **One external current may serve several channels [M].** `XEXT` and `XRXE` are on if any channel selects 11.
- **`ivcm` follows `irb` [M].** Today `ivcm` always comes from the bandgap (XPBV / XPBCV). Under the proposal it
  follows the replica generator's selection, BRB. It is not drawn separately.
- **Priority on bus 3 [M]** (confirmed by the owner, 13 Dec): an external current input (any channel = 11) wins over IREF.

## 5. The decoder block (`XDEC`, `s16_sm_decoder.sym`)

Gate level since 13 Dec: `s16_sm_decoder.sch`, with 122 logic gates, 12 `std_mux4_2`, 2 tie cells and 37 level shifters. Its
structure, the level-shifter list and the checks are in `docs/migration/l1-logic-macros/S16_SM_DECODER.md`. This
section keeps the decode table, which the gates implement.

**Pins:** 75 symbol pins; `dig_in[23:0]` and `dig_out[11:0]` are vector pins.

| Kind | Pins |
| --- | --- |
| Inputs, right side | `enable`, `dig_in[23:0]` |
| West control pairs `x` / `x_b`, 4 | `ld`, `lx`, `sb`, `bd` |
| East control pairs `x` / `x_b`, 19 | `vcm_rep`, `vcm_hb`, `vcm_ext`; `vref_rep`, `vref_hb`, `vref_ext`; `mon_vcm`, `mon_vref`; `s2d_oa` … `s2d_ext`; `d2s_oa` … `d2s_ext`; `irb_oa` … `irb_ext`; `iref_oa`, `iref_bg`; `ext_in` |
| Single lines | `vcm_off`, `vref_off`, `en_rxe`, `en_rxh0`, `en_rxh1` |
| Outputs that leave the sheet | west: `en_s2d`, `en_d2s` (3.3 V); east: `en_oa`, `en_oa_b`, `en_bg`, `en_bg_b`, `en_rb`, `en_rb_b`, `bch_s2d_b`, `bch_d2s_b`, `dig_out[11:0]` |
| Supplies | `vdd3`, `vdd5`, `vss` |

**Bit assignment [M]** (approved, decision 1; fields that survive keep their bits):

| Bits | Field | | Bits | Field |
| --- | --- | --- | --- | --- |
| 2:0 | `SIG` | | 14:13 | `VCM` |
| 4:3 | `BIN` | | 16:15 | `VREF` |
| 6:5 | `BOUT` | | 18:17 | `MON` |
| 8:7 | `BRB` | | 21:20 | `KEY` (20 = 1, 21 = 0) |
| 10:9 | `IREF` | | 23:22 | `PG`, read-back page (owner, 13 Dec) |
| | | | 12, 11, 19 | spare |

**Decode** (every line is ANDed with `valid = enable AND d20 AND NOT d21` [M]):

| Output | On when |
| --- | --- |
| `ld` / `lx` / `sb` / `bd` | SIG ∈ {000, 100} / {001, 101} / {010, 100, 101} / {011} |
| `en_s2d`, `en_d2s` | SIG ∉ {011, 111}; SIG ∉ {010, 111} |
| `vcm_rep` / `vcm_hb` / `vcm_ext` | VCM = 00 / 01 / 10 |
| `vref_rep` / `vref_hb` / `vref_ext` | effective VREF = 00 / 01 / 10. Effective VREF: VREF, except 00 when VCM = 10 and VREF = 10 (priority). |
| `vcm_off`, `vref_off` | VCM = 11, VREF = 11, or NOT valid (confirmed 13 Dec; the only lines not ANDed with `valid`) |
| `mon_vcm` / `mon_vref` | MON = 01 / 10, and neither VCM nor VREF = 10 (priority) |
| `s2d_*` / `d2s_*` / `irb_*` | BIN / BOUT / BRB = 00 (oa), 01 (bg), 10 (hb), 11 (ext) |
| `ext_in`, `en_rxe` | any of BIN, BOUT, BRB = 11 |
| `iref_oa` / `iref_bg` | IREF = 01 / 10, and no channel = 11 (priority) |
| `en_rxh0` / `en_rxh1` | BIN or BOUT = 10 / BRB = 10 |
| `en_oa` | any channel = 00, or `iref_oa` |
| `en_bg` | any channel = 01, or `iref_bg` |

**Read-back `dig_out[11:0]` [M]**, in four pages (decision 5; pages decided by the owner on 13 Dec, TO CONFIRM 4
closed). The page select `PG` = `dig_in[23:22]` acts regardless of `KEY` and `valid`, and `enable` does not gate it.

| `PG` | `dig_out[11:0]` |
| --- | --- |
| 00 | the decoded state, after the priority: 0 `valid`, 1 `en_s2d`, 2 `en_d2s`, 3 `en_oa`, 4 `en_bg`, 5 `en_rxh0`, 6 `en_rxh1`, 7 `en_rxe`, 9:8 the user of bus 2 (00 none, 01 `vcm` external, 10 `vref` external, 11 monitor), 10 bus 3 carries a reference current out, 11 a priority rule dropped a request |
| 01 | the latched `dig_in[11:0]` |
| 10 | the latched `dig_in[23:12]` |
| 11 | the check pattern 0xBAD (`1011 1010 1101`; owner, 13 Dec) |

The read-back costs 12 `mux4_2` and 2 tie cells (MODES section 2). Today `slot_16` holds `dig_out` low through NMOS
pull-downs.

**When the word is not valid [M]:**
- every switch is open;
- both pads are disabled;
- every bias core is off;
- `vcm` and `vref` are pulled down.

## 6. The bus resistors: why 50 kΩ, and why smaller now

| Resistor | Line | Revision 1 | Revision 2 | `ppolyf_u_1k_6p0` |
| --- | --- | --- | --- | --- |
| `RB0`, `RB1` | signals | 50 kΩ | 5 kΩ | W 1 µm, L 5 µm |
| `RB2` | voltages | 50 kΩ | 2 kΩ | W 1 µm, L 2 µm |
| `RB3` | currents | 50 kΩ | 2 kΩ | W 1 µm, L 2 µm |

**Why 50 kΩ.** g2-slot set the value on 1 Dec (criterion 3; the comment at XRB0..3 in
`macros/slot_16/netlist/source/slot_16.spice`):
- It protects a shared bus line from a slot whose `vdd_5v0` is off. That slot's switch PMOS drain-to-n-well diodes
  would draw current from the line.
- The figure behind it was `analog_switch_small`, which conducts about 7 mA unpowered.
- All loads behind the resistors were gates, so 50 kΩ cost nothing at DC.

**Why that no longer holds:**
- The harness disconnects every slot that is not under test with its per-slot bus switch (`analog_ena`, register
  0x51 bits 7:4).
- The switches here are 2 µm xgates, which conduct about 0.26 mA unpowered (typical; `macros/glue/README.md`).
- The new uses carry current or need bandwidth:
  - **Current line:** 10 to 50 µA through 50 kΩ drops 0.5 to 2.3 V. That is more than a reference-current branch
    on a 3.0 V supply can give. 2 kΩ drops under 0.1 V.
  - **Signal lines:** the bus capacitance loads the input pad in modes C, E and F.

**RB0 / RB1 in modes E / F, simulated 13 Dec** (`macros/s16_ctrl/verification/bus_resistors/README.md`):
- Stable for any resistor from 0 to 500 kΩ and any bus capacitance from 10 pF to 1 nF, over all corners: phase margin
  ≥ 89.7°, gain margin ≥ 41 dB (mode A: 75.0°).
- Up to about 100 kΩ the value hardly matters. The bus capacitance becomes the input pad's load, and the pad slows to
  about 125 kHz at 10 pF, 30 kHz at 50 pF, 1.6 kHz at 1 nF (mode A: 1.72 MHz). 50 kΩ isolated no better than 5 kΩ.
- A 1 MΩ instrument on the bus costs 7 to 9.5 % of `outp - outn`, whatever RB is: E / F read-outs need a meter of at
  least about 100 MΩ.
- **Owner, 13 Dec:** a slower input pad is acceptable as long as the part stays stable. **RB0 / RB1 = 5 kΩ is closed.**

**Still open** (TO CONFIRM 3, now RB2 / RB3 only):
- the monitor loading the replica output with the bus capacitance (`pad_ref_rb` macro);
- the fault current into an unpowered slot.

The layout is to confirm the poly resistor's minimum length.

## 7. Ports of the sheet

| Side | Ports |
| --- | --- |
| Left | `vdd5`, `vdd3`, `vss`; `outp`, `outn`, `vinp`, `vinn`, `analog_bus0`, `analog_bus1`; `en_s2d`, `en_d2s` |
| Right | `vcm_rb`, `vref_rb`, `vbias`, `vcm`, `vref`, `analog_bus2`; `i_oa`, `i_bg`, `s2d_iref`, `d2s_iref`, `irb`, `analog_bus3`, `ibias0`, `ibias1`; `enable`, `dig_in[23:0]`; `en_oa`, `en_oa_b`, `en_bg`, `en_bg_b`, `en_rb`, `en_rb_b`, `bch_s2d_b`, `bch_d2s_b`, `dig_out[11:0]` |

**Ports `slot_16` gains [M]:**
- `dig_in7` … `dig_in23`;
- `dig_out0` … `dig_out11`, now driven;
- `ibias0`, `ibias1`, `vbias`.

## 8. What the sheet simplifies, and what is still to confirm

**Simplified:**
- **Decoder:** a block on this sheet; its gates and level shifters are on its own sheet, `s16_sm_decoder.sch`
  (section 5).
- **Bias selection:** drawn as xgates switching currents. In the circuit, the cascode gates select (section 4).
- **Receivers:** placeholder blocks.

**Left out:**
- `ivcm`, which follows `irb`.
- The harness-side enables `analog_ena`, `ibias_ena` and `vbias_ena`. The harness sets them, not the slot.
- **The bias blocks themselves.** The sheet shows only their currents and enables. MODES section 9: the owner wants
  `pad_ref_rb`, `oa_core_pd` and `bg_core_pd` as full macros, each with its own sheets, testbench and CACE suite.

**TO CONFIRM, in red on the sheet:** only 3 is left. The owner settled the others on 13 Dec, and they are no longer
marked:
- 1, the priority order;
- 2, `vcm` / `vref` pulled down while the word is not valid;
- 4, the read-back pages;
- 5, the macro builders: l2-slot the layouts, g2-slot the full macros.

| Mark | Item | Status | Where on the sheet |
| --- | --- | --- | --- |
| 3 | RB2 / RB3 2 kΩ (RB0 / RB1 5 kΩ closed 13 Dec) | monitor load on the replica output; g2-slot checks it with the `pad_ref_rb` deck | east control area, above `XMVC` |

## 9. Regenerate, check, render

```
python3 macros/glue/scripts/gen_s16_switch_matrix.py <work_dir>      # sheet, both symbols, <work_dir>/s16_switch_matrix.expect
python3 macros/glue/scripts/check_s16_switch_matrix.py <work_dir>    # xschem netlist; IS MISSING, net<N>, every pin against the intent
python3 -I sch_lint.py -v --lib macros/s16_ctrl/schematic/xschem --lib macros \
        macros/s16_ctrl/schematic/xschem/s16_switch_matrix.sch       # sudelbuecher/skills/xschem-analog-schematic/sch_lint.py
```

Once the owner edits the sheet by hand, his version is the source: do not rerun the generator over it. Check it by
netlist instead.

**Render** (light colour scheme, as `scripts/g2slot/render_sheet.sh`). The tall window gives the sheet its portrait
format:

```
cd macros/s16_ctrl/schematic/xschem
printf 'source %s/xschemrc\nset initial_geometry {1500x2000}\n' "$PWD" > /tmp/rc_tall
xvfb-run -a -s "-screen 0 1800x2200x24" xschem -q --rcfile /tmp/rc_tall \
  --command "set dark_colorscheme 0; xschem build_colors; xschem zoom_full; xschem print svg out.svg; xschem exit closewindow force" \
  s16_switch_matrix.sch
python3 -c "import cairosvg; cairosvg.svg2png(url='out.svg', write_to='render/s16_switch_matrix.png', output_width=2400, background_color='white'); cairosvg.svg2pdf(url='out.svg', write_to='render/s16_switch_matrix.pdf', background_color='white')"
```

**Results, revision 2:**
- **Netlist:** 0 "IS MISSING"; no `net<N>` in the top level. All 41 instances connect exactly as intended:
  - 31 xgates: 8 west, 23 east;
  - 3 receivers, 2 pull-downs, 4 resistors and the decoder.
- **`sch_lint -v`:**
  - no SHORT;
  - 64 "pin inside a wire", all of them supply pins on the column trunks;
  - crossings without a junction, which is the trunk style.
