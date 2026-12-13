<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# The slot 16 switch-matrix decoder, gate level: `s16_sm_decoder.sch`

**Sheet:** `macros/s16_ctrl/schematic/xschem/s16_sm_decoder.sch`, behind the symbol `s16_sm_decoder.sym` (block `XDEC` of
`s16_switch_matrix.sch`), branch `claude/l1-logic-macros`, 13 Dec 2026.
- **Renders:** `render/s16_sm_decoder.png` and `.pdf`, in the same folder.
- **Generator:** `macros/glue/scripts/gen_s16_sm_decoder.py`. The logic is a table in it; the sheet is drawn from that table.
- **Specification:** `docs/migration/coordinator/S16_SWITCH_MATRIX_MODES.md`, revision 2 ("MODES"), sections 2 to 7.
  It includes the read-back pages (owner, 13 Dec, check pattern 0xBAD).
- **Assigned:** the owner, through the coordinator, 13 Dec. The gate-level schematic and its logic check are done
  here; the level-shifter rows are interface rows for l2-slot (the owner's decision of 12 Dec).

## 1. What is in it

| Part | Cells |
| --- | --- |
| 3.3 V logic (`vdd3`) | **119 gates:** 30 `std_inv_2`, 43 `std_nand2_2`, 46 `std_nor2_2` (122 before the `en_bg` change of 13 Dec) |
| Read-back mux | 12 `std_mux4_2`, 1 `std_tieh_4`, 1 `std_tiel_4` |
| Level-shifter interface rows | **37** `s16_ls5`, each one `std_inv_2` → `level_shift_5v` → `hv_inv_1`, with `out` = in and `out_b` = NOT in, both at `vdd5` |

**Total:** 133 standard cells (119 + 12 + 2) plus 37 level-shifter chains.

**Cells used.** Only glue-library cells whose symbols are drawn as gates are used: `std_inv_2`, `std_nand2_2` and
`std_nor2_2` (the owner's symbols), the tie cells, and the new `std_mux4_2` (section 6).

**Outputs:**
- **3.3 V, straight from the logic:** `en_s2d`, `en_d2s` (the pads' `en_3v3`) and `dig_out[11:0]`.
- **5 V, all others:** each through one level shifter.

## 2. Blocks

The sheet has one column per group of blocks, left to right; every block has its title on the sheet. Connections are
labels, one per pin, as in `s16_mode.sch`.

**Net names:**
- `_3` is the 3.3 V copy of a 5 V port of the same name (`ld_3` → level shifter → `ld`, `ld_b`).
- `_n` marks an active-low net.
- `vb` = NOT `valid`.

| Block | Cells | Function (MODES section) |
| --- | --- | --- |
| Guard | 3 | `valid` = `enable` AND d20 AND NOT d21, and `vb` (2) |
| SIG d2:0 | 21 | `ld`, `lx`, `sb`, `bd`, `en_s2d`, `en_d2s` (3) |
| BIN d4:3, BOUT d6:5, BRB d8:7 | 10 each | complements, active-low raw decodes `<f>_00_n` … `<f>_11_n`, and the validated selects `s2d_*`, `d2s_*`, `irb_*` (4) |
| Receiver enables | 5 | `ext_any_3` (any channel 11) → `ext_in`, `en_rxe`; `rxh0_3` (BIN or BOUT 10) → `en_rxh0`; `en_rxh1` = `irb_hb_3` (4) |
| IREF d10:9 | 9 | `iref_oa`, `iref_bg`, blocked by an external current; `iref_req` for the read-back (5, 7) |
| Core enables | 3 | `en_oa_3`: any channel on that core, or its reference current to bus 3 (4). `en_bg` = `valid` since 13 Dec (owner, ~07:55: "bandgap on whenever the replica runs"; g2-slot 5957df7b removed XC4 / XC5 / XC6; read-back page 0 bit 4 repeats bit 0) |
| VCM d14:13 | 10 | `vcm_rep`, `vcm_hb`, `vcm_ext`; `vcm_off` = VCM 11 OR NOT valid (6) |
| VREF d16:15 | 13 | as VCM; VCM = 10 wins bus 2, and VREF then acts as 00 (`vv_conf`) (6, 7) |
| MON d18:17 | 10 | `mon_vcm`, `mon_vref`, only while bus 2 carries no external input (`bus2_free`) (6, 7) |
| Read-back page 0, bits 8 to 11 | 15 | bus-2 user, bus-3 output, "priority applied" (2, 7) |
| Read-back mux | 12 + 2 | `PG` = d23:22 selects page 0, `dig_in[11:0]`, `dig_in[23:12]` or 0xBAD, for every bit (2) |

**Fanout.** `vb` drives 26 gate inputs from one `std_inv_2`. For static decode that is enough; there is no timing
requirement.

## 3. Outputs added to MODES's list

MODES did not name the following enables, but the blocks need them. They are now 5 V outputs of the decoder, on
`s16_sm_decoder.sym` and as ports of `s16_switch_matrix.sch`. MODES section 4 lists them too.

| Output | Equation | Goes to |
| --- | --- | --- |
| `en_oa_b`, `en_bg_b` | NOT `en_oa`, NOT `en_bg` | `oa_core_pd`, `bg_core_pd`: they take `en` and `en_b` |
| `en_rb`, `en_rb_b` | `valid`, NOT `valid` | `pad_ref_rb` `en` / `en_b`, and the replica channel's `en_b` in `bias_dist_pd` (today `en5` / `en5_b`) |
| `bch_s2d_b`, `bch_d2s_b` | NOT `en_s2d`, NOT `en_d2s` | `bias_dist_pd` channel `en_b` of the input / output pad: a disabled pad loses its bias (MODES section 3) |

**Symbol:** 75 pins (was 69).

**Duplicate outputs.** `en_rxe` (= `ext_in`) and `en_rxh1` (= `irb_hb`) keep their own pins and level shifters, so
the receivers stay separate loads.

## 4. Level-shifter interface rows (for l2-slot)

Every 5 V output comes from one `s16_ls5`; the direction is always 3.3 V (`vdd_3v3`) → 5 V (`vdd_5v0`, 3.0 to 5.5 V).

**On the sheet:** two columns of 18 and 19, with the note "LEVEL-SHIFTER INTERFACE ROWS".

**Layout (owner, 12 Dec):** l2-slot builds them as arrays of `std_inv_2`, `level_shift_5v` and `hv_inv_1`. Their area
is in MODES section 8.

**Loads.** Every switch is an `xgate`. A bias select drives the cascode gate of a `bias_dist_pd` branch, whose size
is set by that block's redesign.

| # | Instance | 3.3 V input | 5 V `out` | 5 V `out_b` | Load |
| --- | --- | --- | --- | --- | --- |
| 1 | `XLS_ld` | `ld_3` | `ld` | `ld_b` | 2 xgates: ena (nfet_05v0 2/0.6) / ena_b (pfet_05v0 2/0.5) gates |
| 2 | `XLS_lx` | `lx_3` | `lx` | `lx_b` | 2 xgates: ena (nfet_05v0 2/0.6) / ena_b (pfet_05v0 2/0.5) gates |
| 3 | `XLS_sb` | `sb_3` | `sb` | `sb_b` | 2 xgates: ena (nfet_05v0 2/0.6) / ena_b (pfet_05v0 2/0.5) gates |
| 4 | `XLS_bd` | `bd_3` | `bd` | `bd_b` | 2 xgates: ena (nfet_05v0 2/0.6) / ena_b (pfet_05v0 2/0.5) gates |
| 5 | `XLS_s2d_oa` | `s2d_oa_3` | `s2d_oa` | `s2d_oa_b` | cascode-gate selector of one bias_dist_pd branch (size set by its redesign) |
| 6 | `XLS_s2d_bg` | `s2d_bg_3` | `s2d_bg` | `s2d_bg_b` | cascode-gate selector of one bias_dist_pd branch (size set by its redesign) |
| 7 | `XLS_s2d_hb` | `s2d_hb_3` | `s2d_hb` | `s2d_hb_b` | cascode-gate selector of one bias_dist_pd branch (size set by its redesign) |
| 8 | `XLS_s2d_ext` | `s2d_ext_3` | `s2d_ext` | `s2d_ext_b` | cascode-gate selector of one bias_dist_pd branch (size set by its redesign) |
| 9 | `XLS_d2s_oa` | `d2s_oa_3` | `d2s_oa` | `d2s_oa_b` | cascode-gate selector of one bias_dist_pd branch (size set by its redesign) |
| 10 | `XLS_d2s_bg` | `d2s_bg_3` | `d2s_bg` | `d2s_bg_b` | cascode-gate selector of one bias_dist_pd branch (size set by its redesign) |
| 11 | `XLS_d2s_hb` | `d2s_hb_3` | `d2s_hb` | `d2s_hb_b` | cascode-gate selector of one bias_dist_pd branch (size set by its redesign) |
| 12 | `XLS_d2s_ext` | `d2s_ext_3` | `d2s_ext` | `d2s_ext_b` | cascode-gate selector of one bias_dist_pd branch (size set by its redesign) |
| 13 | `XLS_irb_oa` | `irb_oa_3` | `irb_oa` | `irb_oa_b` | cascode-gate selector of one bias_dist_pd branch (size set by its redesign) |
| 14 | `XLS_irb_bg` | `irb_bg_3` | `irb_bg` | `irb_bg_b` | cascode-gate selector of one bias_dist_pd branch (size set by its redesign) |
| 15 | `XLS_irb_hb` | `irb_hb_3` | `irb_hb` | `irb_hb_b` | cascode-gate selector of one bias_dist_pd branch (size set by its redesign) |
| 16 | `XLS_irb_ext` | `irb_ext_3` | `irb_ext` | `irb_ext_b` | cascode-gate selector of one bias_dist_pd branch (size set by its redesign) |
| 17 | `XLS_vcm_rep` | `vcm_rep_3` | `vcm_rep` | `vcm_rep_b` | 1 xgate: ena / ena_b gate |
| 18 | `XLS_vcm_hb` | `vcm_hb_3` | `vcm_hb` | `vcm_hb_b` | 1 xgate: ena / ena_b gate |
| 19 | `XLS_vcm_ext` | `vcm_ext_3` | `vcm_ext` | `vcm_ext_b` | 1 xgate: ena / ena_b gate |
| 20 | `XLS_vcm_off` | `vcm_off_3` | `vcm_off` | unused (noconn) | pull-down XPDV gate (nfet_06v0 1/1) |
| 21 | `XLS_vref_rep` | `vref_rep_3` | `vref_rep` | `vref_rep_b` | 1 xgate: ena / ena_b gate |
| 22 | `XLS_vref_hb` | `vref_hb_3` | `vref_hb` | `vref_hb_b` | 1 xgate: ena / ena_b gate |
| 23 | `XLS_vref_ext` | `vref_ext_3` | `vref_ext` | `vref_ext_b` | 1 xgate: ena / ena_b gate |
| 24 | `XLS_vref_off` | `vref_off_3` | `vref_off` | unused (noconn) | pull-down XPDR gate (nfet_06v0 1/1) |
| 25 | `XLS_mon_vcm` | `mon_vcm_3` | `mon_vcm` | `mon_vcm_b` | 1 xgate: ena / ena_b gate |
| 26 | `XLS_mon_vref` | `mon_vref_3` | `mon_vref` | `mon_vref_b` | 1 xgate: ena / ena_b gate |
| 27 | `XLS_iref_oa` | `iref_oa_3` | `iref_oa` | `iref_oa_b` | cascode-gate selector of the OA core's bus-3 output branch |
| 28 | `XLS_iref_bg` | `iref_bg_3` | `iref_bg` | `iref_bg_b` | cascode-gate selector of the BG core's bus-3 output branch |
| 29 | `XLS_ext_in` | `ext_any_3` | `ext_in` | `ext_in_b` | 1 xgate (XEXT) |
| 30 | `XLS_en_rxe` | `ext_any_3` | `en_rxe` | unused (noconn) | receiver XRXE enable (placeholder s16_bias_rx) |
| 31 | `XLS_en_rxh0` | `rxh0_3` | `en_rxh0` | unused (noconn) | receiver XRX0 enable (placeholder s16_bias_rx) |
| 32 | `XLS_en_rxh1` | `irb_hb_3` | `en_rxh1` | unused (noconn) | receiver XRX1 enable (placeholder s16_bias_rx) |
| 33 | `XLS_en_oa` | `en_oa_3` | `en_oa` | `en_oa_b` | oa_core_pd en / en_b |
| 34 | `XLS_en_bg` | `valid` | `en_bg` | `en_bg_b` | bg_core_pd en / en_b |
| 35 | `XLS_en_rb` | `valid` | `en_rb` | `en_rb_b` | pad_ref_rb en / en_b, bias_dist_pd replica channel en_b |
| 36 | `XLS_bch_s2d` | `en_s2d` | unused (noconn) | `bch_s2d_b` | bias_dist_pd input-pad channel en_b (high: channel off) |
| 37 | `XLS_bch_d2s` | `en_d2s` | unused (noconn) | `bch_d2s_b` | bias_dist_pd output-pad channel en_b (high: channel off) |

## 5. Checks (all pass)

| Check | What | Result |
| --- | --- | --- |
| Netlist | xschem of the sheet: "IS MISSING", `net<N>`, every supply pin on its rail | 0, none, all correct |
| `sch_lint -v` | shorts, pins inside wires, nets with two names | none |
| xschem netlist warnings (sheet itself) | open nets, pin mismatches | none; the seven unused level-shifter outputs carry `noconn` |
| **Exhaustive logic check** (`verify_logic.py`) | all **2^25 = 33,554,432** combinations of `enable` and `dig_in[23:0]`; all 81 output bits (`dig_out` as 12) against an independent model of MODES rev. 2. Cell functions are read from the PDK liberty file. | **0 mismatches** |
| Transistor-level spot check (`spice_spot.py`) | ngspice with the PDK cell netlists and the level shifters' transistors; 38 vectors × 81 outputs | **0 wrong** at typical 27 C (3.3 / 5.0 V), ss 125 C (3.0 / 3.0 V), ff −40 C (3.6 / 5.5 V), and typical with `vdd5` below `vdd3` (3.6 / 3.0 V) |
| `s16_switch_matrix.sch` with the decoder | `check_s16_switch_matrix.py`, `sch_lint` | 41 of 41 instances as intended, 0 pin mismatches; 0 SHORT |

**Coverage of the exhaustive check.** It covers every code of every field: SIG, BIN, BOUT, BRB, IREF, VCM, VREF, MON,
KEY and PG, with the 5 spare bits. It covers `enable` low and high, every priority case, and all four read-back
pages, in all combinations.

**Is the check sensitive?**
- One NOR input re-wired (in the parsed netlist) is caught: 7.3 million mismatches on `ld` / `ld_b`.
- The per-output counts match the expected probabilities: `ld` 2^25 / 32, `en_rb` 2^25 / 8, `vcm_off` 2^25 × (7/8 + 1/32).

**The spot-check vectors:**
- the guard cases (`enable` low; KEY 00 / 10 / 11);
- every SIG code, with the other fields cycling;
- every bias code per channel;
- the priority cases (VCM and VREF both 10; external input against MON; external current against IREF);
- three random words per read-back page.

**Found and fixed while checking:**
- **The generator had placed `XRB0`'s VDD pin on the VSS pin of the tie cell above it.** The two labels shorted, and
  `dig_out[0]` was stuck low. The transistor-level check found it; the logic check ignored supplies. Since then:
  - cells are placed by their full extent;
  - the logic check asserts every supply pin;
  - `sch_lint` runs on the sheet.
- **The PDK's xschem symbol for `mux4_2` netlists its pins in the wrong order** (section 6).

## 6. New glue cell `std_mux4_2`, and a PDK symbol fault

**`macros/glue/std_mux4_2`** was made by the library's own generator (`make_std_macro.py mux4_2`): the Avalon cell plus
`tap_2`, unchanged. It has a gate-shaped symbol in the style of the other `std_*` symbols: data A to D on the left,
S0 and S1 below them, with the select codes on the pins.

**Checks:** Magic DRC 0, KLayout DRC 0, netgen "Circuits match uniquely", KLayout "Netlists match".

**The PDK fault.** The PDK's `xschem/mux4_2.sym` writes its pins as `S0 S1 D C B A Y`, but the SPICE subcircuit's
order is `C D Y B A S0 S1`. Any netlist made with that symbol is mis-wired.
- **Our fix:** `std_mux4_2` uses a copy with only the order corrected (`mux4_2_portfix.sym`; see its `PROVENANCE.md`).
- **The same fault** is in the PDK symbols of `mux4_1`, `and3`, `and4`, `or3`, `or4`, `nor3b`, `nor3bb`, `oa21`,
  `oa22`, `oai21` and `oai22`.
- **Not affected:** `inv`, `nand2`, `nor2`, `nand3`, `nor3`, `nand4`, `mux2`, `buff` and the tie cells.
- **Worth reporting upstream** (open_pdks, Avalon library).

## 7. Open points

- **Today's hand-off still uses `s16_ctrl` / `s16_mode`.** `slot_16` needs the new ports to take this decoder: MODES
  section 8, and section 3 here.
- **The bias blocks' own redesign** (`bias_dist_pd` with four branches per channel, the cores' bus-3 output branches,
  the receivers) is for g2-slot and l2-slot. The decoder provides their control lines.
- **`level_shift_5v` holds its last state if `vdd_3v3` drops while `vdd_5v0` stays up** (glue README;
  `docs/OPERATING_LIMITS.md`). The decoder cannot change that.

## 8. Rerun

```
python3 macros/glue/scripts/gen_s16_switch_matrix.py <work_dir>     # switch-matrix sheet, decoder symbol (75 pins)
python3 macros/glue/scripts/gen_s16_sm_decoder.py                   # decoder sheet
python3 macros/glue/scripts/check_s16_switch_matrix.py <work_dir>   # switch matrix: netlist, pins
cd macros/s16_ctrl/verification/sm_decoder
python3 verify_logic.py results                                     # exhaustive logic check, about 1 s
python3 spice_spot.py results                                       # typical 27 C, 3.3 / 5.0 V, about 1 min
python3 spice_spot.py results 3.0 3.0 ss 125                        # corners: vdd3 vdd5 corner temp
python3 spice_spot.py results 3.6 5.5 ff -40
python3 spice_spot.py results 3.6 3.0 typical 27
python3 -I sch_lint.py -v --lib macros/s16_ctrl/schematic/xschem --lib macros \
        macros/s16_ctrl/schematic/xschem/s16_sm_decoder.sch        # sudelbuecher/skills/xschem-analog-schematic
```

Each script exits 1 on a finding. Results go to `macros/s16_ctrl/verification/sm_decoder/results/`; the committed
`.md` files there are from the runs of 13 Dec.
