<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# The proposed slot 16 switch matrix: how to read `s16_switch_matrix.sch`

**Sheet:** `macros/s16_ctrl/schematic/xschem/s16_switch_matrix.sch`, branch `claude/l1-logic-macros`, first commit
f6a040a8 (12 Dec 2026). Renders: `render/s16_switch_matrix.png` and `render/s16_switch_matrix.pdf`, in the same
folder.

**Status: a proposal at functional level, drawn for the owner's review. It is not the final circuit, and nothing on
it is simulated.**

**What it draws.** The coordinator's draft `docs/migration/coordinator/S16_SWITCH_MATRIX_MODES.md`, as written. The
draft is on branch `migration` only (read at c6b9f34f; the file was last changed in e3d1d6a4).
- It covers the draft's sections 2 to 6.
- Its section 10 lists decisions that are still open. The sheet marks them in red, as OPEN 1 to 6 (section 9 below).

Labels used here:
- [D] taken from the draft;
- [I] inferred where the draft says "likewise" or leaves the point unstated;
- [S] a choice made for the drawing only.

## 1. Layout of the sheet

Left to right:

| Column | What is there |
| --- | --- |
| Left edge | Ports `vdd5`, `vdd3` at the top, `enable`, `dig_in[23:0]`, and `vss` at the bottom. |
| Decoder | One tall block, `XDEC` (`s16_sm_decoder.sym`). It stands for the whole 3.3 V decode plus the level shifters to `vdd_5v0`; neither is drawn. |
| Switch column | All switches, one under the other: 34 `xgate`, 2 `nfet_06v0` pull-downs, 3 receiver blocks. |
| Trunks | The analog nets as vertical lines right of the column. |
| Bus resistors | `RB0` to `RB3`, between the internal bus nets and the `analog_bus` ports. |
| Right edge | The analog and output ports. |
| Text column | The bit assignment, at the height of the decoder inputs, and each band's truth table, beside that band. |

**Top to bottom, the column has three bands**, each with a title above it:
1. the signal crossbar;
2. the pad bias voltages and the monitors;
3. the bias currents.

**Conventions:**
- **Controls.** Every switch is controlled by a pair `x` / `x_b`, which drives the xgate's `ena` / `ena_b`. `x` is
  the decoded control at 5 V, and `x_b` its complement. The pull-downs take `x` alone.
- **Straight control wires.** Each decoder output pair sits at its switch's height, so each control is one straight
  wire from the decoder. Where one pair drives two switches (`ld`, `lx`, `sb`, `bd`), two short verticals tap the
  second switch.
- **Switch direction.** On every xgate, `in` is the source side and `out` the destination: `in` → `out` is the
  direction of the signal or current.
- **Trunks.** Each analog net is one vertical trunk. A dot marks every switch pin it serves, and one horizontal
  runs to its port. Lines that cross without a dot are not connected.
- **Supplies.** `vdd5` and `vss` run as straight verticals through the switch column, through the off-centre supply
  pins of every xgate and receiver. This is the arrangement of the owner's `s16_ctrl` (12 Dec).
- **Names.** Every net is named once: by its port, by a label at the decoder output (the controls), or by a label on
  its trunk (`bus0` to `bus3`, `i_hb0`, `i_hb1`, `i_ext`, `rx_ext_in`).
- **Instance names.**
  - `X<consumer>_<source>` for the bias switches. The consumers are `S2D` (input pad), `D2S` (output pad) and `RB`
    (replica bias generator). The sources are `OA`, `BG`, `HB` (harness bias) and `EXT` (external).
  - **Naming wart [S]:** the replica-bias switches `XRB_OA` … `XRB_EXT` read much like the bus resistors `XRB0` …
    `XRB3`. On the sheet the resistors are `RB0` to `RB3`; they become `XRB<k>` only in the netlist, by the PDK's
    `spiceprefix`.

## 2. Band 1: signal crossbar (`SIG`, draft section 3)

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

- `bus0` and `bus1` reach the ports `analog_bus0` and `analog_bus1` through `RB0` and `RB1`. These are the existing
  50 kΩ resistors (`ppolyf_u_1k_6p0`, W 1 µm, L 50 µm, as in `slot_16.sch`).
- **Modes [D]:**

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

- **Pad enables [D]:** the decoder outputs `en_s2d` and `en_d2s`. The draft splits today's single `en_3v3` into one
  enable per pad.

## 3. Band 2: pad bias voltages and monitors (`VCM`, `VREF`, `MCM`, `MREF`, draft section 6)

| Instance | Control | in → out | Function |
| --- | --- | --- | --- |
| `XVC1` | `vcm_rep` / `vcm_rep_b` | `vcm_rb` → `vcm` | VCM = 00: the replica's `vcm` to both pads |
| `XVC2` | `vcm_hb` / `vcm_hb_b` | `vbias` → `vcm` | VCM = 01: the harness `vbias` |
| `XVC3` | `vcm_ext` / `vcm_ext_b` | `bus2` → `vcm` | VCM = 10: external voltage on analog bus 2 |
| `XPDV` | `vcm_off` (gate) | pull-down on `vcm` | VCM = 11: `vcm` open and pulled to `vss` |
| `XVR1` | `vref_rep` / `vref_rep_b` | `vref_rb` → `vref` | VREF = 00: the replica's `vref` to the input pad |
| `XVR2` | `vref_hb` / `vref_hb_b` | `vbias` → `vref` | VREF = 01 |
| `XVR3` | `vref_ext` / `vref_ext_b` | `bus3` → `vref` | VREF = 10: external, on analog bus 3 |
| `XPDR` | `vref_off` (gate) | pull-down on `vref` | VREF = 11 |
| `XMCM` | `mcm` / `mcm_b` | `vcm_rb` → `bus2` | monitor: the replica's `vcm` to bus 2 |
| `XMRF` | `mref` / `mref_b` | `vref_rb` → `bus3` | monitor: the replica's `vref` to bus 3 |

- **Bus resistors [D].** `bus2` and `bus3` reach `analog_bus2` and `analog_bus3` through `RB2` and `RB3`. The draft
  removes today's permanent links (bus 2 to `vcm`, bus 3 to `vref`); the resistors stay, now in front of the
  switches.
- **Pull-downs [S].** They are drawn like today's (`nfet_06v0`, W 1 µm, L 1 µm).
- **What the monitor sees [D].** With VCM = 00 it sees the voltage the pads get; otherwise it sees the unloaded
  replica.
- **Trunks shared with band 3.** `bus2` and `bus3` continue as trunks into band 3.

## 4. Band 3: bias currents (`BIN`, `BOUT`, `BRB`, `OAB`, `BGB`, `XBL`, draft sections 4 and 5)

| Instance | Control | in → out | Function |
| --- | --- | --- | --- |
| `XS2D_OA` | `s2d_oa` / `s2d_oa_b` | `i_oa` → `s2d_iref` | input pad from Oguey-Aebischer (BIN = 00) |
| `XS2D_BG` | `s2d_bg` / `s2d_bg_b` | `i_bg` → `s2d_iref` | from the Banba bandgap (BIN = 01) |
| `XS2D_HB` | `s2d_hb` / `s2d_hb_b` | `i_hb0` → `s2d_iref` | from the harness current, `ibias0` (BIN = 10) |
| `XS2D_EXT` | `s2d_ext` / `s2d_ext_b` | `i_ext` → `s2d_iref` | external, via the bus (BIN = 11) |
| `XD2S_OA` … `XD2S_EXT` | `d2s_oa` … `d2s_ext` (+ `_b`) | `i_oa`, `i_bg`, `i_hb0`, `i_ext` → `d2s_iref` | output pad, BOUT = 00 … 11 |
| `XRB_OA` … `XRB_EXT` | `rb_oa` … `rb_ext` (+ `_b`) | `i_oa`, `i_bg`, `i_hb1`, `i_ext` → `irb` | replica bias generator, BRB = 00 … 11 |
| `XOA2`, `XOA3` | `oa_bus2`, `oa_bus3` (+ `_b`) | `i_oa` → `bus2`, `bus3` | OA reference current to bus 2 / bus 3 (OAB) |
| `XBG2`, `XBG3` | `bg_bus2`, `bg_bus3` (+ `_b`) | `i_bg` → `bus2`, `bus3` | bandgap reference current to bus 2 / bus 3 (BGB) |
| `XEX2`, `XEX3` | `ext_bus2`, `ext_bus3` (+ `_b`) | `bus2`, `bus3` → `rx_ext_in` | XBL: which bus line feeds the external receiver |
| `XRXE` | `en_rxe` | `rx_ext_in` → `i_ext` | receiver for the external current |
| `XRX0` | `en_rxh0` | `ibias0` → `i_hb0` | receiver for harness line 0 (pads) |
| `XRX1` | `en_rxh1` | `ibias1` → `i_hb1` | receiver for harness line 1 (replica generator) |

- **Drawn as a crossbar, but the real selection is by cascode gate [D].** In the circuit, each consumer channel of
  `bias_dist_pd` gets four cascoded PMOS branches, one per source. A source is selected by its branch's cascode gate:
  `vpc` of the source, or `vdd` for off. That is today's `selbg` scheme, extended from 1 of 2 to 1 of 4.
- **What the drawn parts stand for:**
  - The xgates in this band stand for that selection.
  - `i_oa` and `i_bg` stand for the mirror gates of `oa_core_pd` and `bg_core_pd`.
  - The receivers are placeholder blocks (`s16_bias_rx.sym`). In the draft each is an NMOS diode, turned to PMOS
    gates [D].
- **`ivcm` follows `irb` [D].** Today `ivcm` always comes from the bandgap (XPBV / XPBCV). Under the proposal it
  follows the replica generator's selection, BRB. It is not drawn separately.

## 5. The decoder block (`XDEC`, `s16_sm_decoder.sym`)

A placeholder subcircuit with no schematic behind it: the netlist contains an empty `.subckt s16_sm_decoder`.

**Pins** (74; `dig_in[23:0]` is one vector pin of 24 bits):
- **Inputs:** `dig_in[23:0]`, `enable`.
- **Outputs, 69:**
  - 32 control pairs `x` / `x_b`: ld, lx, sb, bd; vcm_rep, vcm_hb, vcm_ext; vref_rep, vref_hb, vref_ext; mcm, mref;
    s2d_oa … s2d_ext; d2s_oa … d2s_ext; rb_oa … rb_ext; oa_bus2, oa_bus3, bg_bus2, bg_bus3; ext_bus2, ext_bus3.
  - The single lines `vcm_off`, `vref_off`, `en_rxe`, `en_rxh0`, `en_rxh1`, `en_s2d`, `en_d2s`, `en_oa`, `en_bg`.
- **Supplies:** `vdd3`, `vdd5`, `vss`.

**Bit assignment [D]:**

| Bits | Field |
| --- | --- |
| 2:0 | `SIG` |
| 4:3 | `BIN` |
| 6:5 | `BOUT` |
| 8:7 | `BRB` |
| 10:9 | `OAB` (9: bus 2, 10: bus 3) |
| 12:11 | `BGB` (11: bus 2, 12: bus 3) |
| 14:13 | `VCM` |
| 16:15 | `VREF` |
| 17 | `MCM` |
| 18 | `MREF` |
| 19 | `XBL` |
| 21:20 | `KEY` (20 = 1, 21 = 0) |
| 23:22 | spare |

**Decode** (every line is ANDed with `valid = enable AND d20 AND NOT d21` [D]):

| Output | On when | |
| --- | --- | --- |
| `ld` / `lx` / `sb` / `bd` | SIG ∈ {000, 100} / {001, 101} / {010, 100, 101} / {011} | [D] |
| `en_s2d`, `en_d2s` | SIG ∉ {011, 111}; SIG ∉ {010, 111} | [D] |
| `vcm_rep` / `vcm_hb` / `vcm_ext` / `vcm_off` | VCM = 00 / 01 / 10 / 11 (`vref_*` likewise with VREF) | [D]; see section 9 for the not-valid state |
| `mcm`, `mref` | d17, d18 | [D] |
| `s2d_*` / `d2s_*` / `rb_*` | BIN / BOUT / BRB = 00 (oa), 01 (bg), 10 (hb), 11 (ext) | [D] |
| `oa_bus2`, `oa_bus3`, `bg_bus2`, `bg_bus3` | d9, d10, d11, d12 | [D] |
| `ext_bus2` / `ext_bus3` | any of BIN, BOUT, BRB = 11, and XBL = 0 / 1 | [I] |
| `en_oa` | any channel = 00, or OAB ≠ 00 | [D] |
| `en_bg` | any channel = 01, or BGB ≠ 00 | [D] |
| `en_rxh0` / `en_rxh1` / `en_rxe` | BIN or BOUT = 10 / BRB = 10 / any channel = 11 | [I] (draft: "receivers likewise") |

**When the word is not valid [D]:** every switch is open, both pads are disabled and every bias core is off.

## 6. Ports of the sheet

| Side | Ports |
| --- | --- |
| Left | `vdd5`, `vdd3`, `vss`, `enable`, `dig_in[23:0]` |
| Right, analog | `outp`, `outn`, `vinp`, `vinn`; `analog_bus0` … `analog_bus3`; `vcm_rb`, `vref_rb`, `vbias`, `vcm`, `vref`; `i_oa`, `i_bg`, `ibias0`, `ibias1`; `s2d_iref`, `d2s_iref`, `irb` |
| Right, decoder outputs | `en_s2d`, `en_d2s`, `en_oa`, `en_bg` |

**Ports `slot_16` gains [D]:** `dig_in7` … `dig_in23`, `ibias0`, `ibias1`, `vbias`.

## 7. What the sheet simplifies or leaves out

**Simplified:**
- **Decoder:** the 3.3 V gates and the level shifters are not drawn. The draft estimates about 33 `level_shift_5v`
  chains and a few dozen Avalon gates (section 8).
- **Bias selection:** drawn as xgates switching currents. In the circuit, the cascode gates select (section 4).
- **Receivers:** placeholder blocks.
- **The extra PMOS output branch per core** for OAB / BGB: drawn as the switches `XOA2` … `XBG3`.

**Left out:**
- `ivcm`, which follows `irb`.
- The cores `oa_core_pd` and `bg_core_pd` themselves: the sheet shows only their currents `i_oa`, `i_bg` and their
  enables `en_oa`, `en_bg`.
- The harness-side enables `analog_ena`, `ibias_ena` and `vbias_ena`. The harness sets them, not the slot.
- The read-back on `dig_out`, and any hardware handling of bus conflicts: both are open (OPEN 5, OPEN 4).

## 8. Open points marked on the sheet

These are the draft's section 10. On the sheet they are red, next to the parts they concern, and repeated in the
text tables.

| Mark | Decision | Where on the sheet |
| --- | --- | --- |
| OPEN 1 | bit assignment, the `KEY` guard, the two isolation codes | at the decoder |
| OPEN 2 | E / F tap the bus on the input-pad side (sb, drawn) or the output-pad side (bd) | above `XSB1` |
| OPEN 3 | `ibias0` to the pads and `ibias1` to the replica generator (drawn), or one harness line for all | above `XRX0` |
| OPEN 4 | bus 2 / bus 3 conflicts: test script (proposed) or decoder priority | above `XMCM` |
| OPEN 5 | read-back of the decoded state on `dig_out` | at the decoder, with OPEN 1 |
| OPEN 6 | the `ReplicaBias` macro: name, and who builds it | above band 2 |

**Bus conflicts in detail (draft section 7).** At most one function may use a bus line at a time:
- **bus 2:** `OAB` bit 9, `BGB` bit 11, `VCM` = 10, `MCM`, and the external bias current with `XBL` = 0;
- **bus 3:** the same with bit 10, bit 12, `VREF` = 10, `MREF` and `XBL` = 1.

## 9. Found while writing this document, not yet on the sheet

- **The pull-downs when the word is not valid.** The draft says only "every switch open". Today `XPDV` / `XPDR` have
  their gates on `en5_b`, so `vcm` and `vref` are pulled down whenever the slot is disabled. If the proposal keeps
  that, `vcm_off` is "VCM = 11 OR NOT valid" (likewise `vref_off`). To be decided with OPEN 1.
- **The naming wart `XRB_*` / `XRB<k>`** (section 1). Renaming the replica-bias switches, for example to `XIRB_*`,
  would change no connection.

## 10. Regenerate, check, render

```
python3 macros/glue/scripts/gen_s16_switch_matrix.py <work_dir>      # sheet, both symbols, <work_dir>/s16_switch_matrix.expect
python3 macros/glue/scripts/check_s16_switch_matrix.py <work_dir>    # xschem netlist; IS MISSING, net<N>, every pin against the intent
python3 -I sch_lint.py -v --lib macros/s16_ctrl/schematic/xschem --lib macros \
        macros/s16_ctrl/schematic/xschem/s16_switch_matrix.sch       # sudelbuecher/skills/xschem-analog-schematic/sch_lint.py
```

**Render** (light colour scheme, as `scripts/g2slot/render_sheet.sh`). The tall window gives the sheet its portrait
format:

```
cd macros/s16_ctrl/schematic/xschem
printf 'source %s/xschemrc\nset initial_geometry {1300x2200}\n' "$PWD" > /tmp/rc_tall
xvfb-run -a -s "-screen 0 1600x2400x24" xschem -q --rcfile /tmp/rc_tall \
  --command "set dark_colorscheme 0; xschem build_colors; xschem zoom_full; xschem print svg out.svg; xschem exit closewindow force" \
  s16_switch_matrix.sch
python3 -c "import cairosvg; cairosvg.svg2png(url='out.svg', write_to='render/s16_switch_matrix.png', output_width=2400, background_color='white'); cairosvg.svg2pdf(url='out.svg', write_to='render/s16_switch_matrix.pdf', background_color='white')"
```

**Results at f6a040a8:**
- **Netlist:** 0 "IS MISSING"; no `net<N>` in the top level. All 44 instances connect exactly as intended: 34 xgates,
  3 receivers, 2 pull-downs, 4 resistors and the decoder.
- **`sch_lint -v`:** no SHORT. It reports 72 "pin inside a wire", all intended: the supply pins of the 34 xgates and
  3 receivers on the `vdd5` / `vss` trunks, less the two trunk ends. It also reports 199 crossings without a
  junction, which is the trunk style.
