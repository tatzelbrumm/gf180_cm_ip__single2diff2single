<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# Glue library: switches, level shifters and gates for the slot's glue and test logic

Repository `tatzelbrumm/gf180_cm_ip__single2diff2single`, branch `claude/l1-logic-macros` (session
`l1-logic-macros`, task `docs/launch/L1_logic_macros_TASK.md` on `migration`). Every cell is a harness or PDK cell
**taken unchanged**; nothing here is a new design. One macro per cell, in the folder form of the GF180 project
template (`Makefile`, `schematic/xschem`, `layout`, `netlist`, `testbenches`, `verification`), with a
`PROVENANCE.md` (repository, commit, path, licence, sha256 of every source file). **One exception, designed here:**
`ls_up_fs`, a fail-safe level shifter (section 3), a port of the IHP cell of that name; **not used** by the owner's
decision of 2026-12-02 (the glue logic uses the infrastructure's level shifters), kept for reference.

Sources (Apache-2.0, `LICENSES/Apache-2.0.txt`; copyright Open Circuit Design, LLC):
`RTimothyEdwards/gf180mcu_ocd_ip__biasgen` at `96a93f8`, `RTimothyEdwards/gf180mcu_ocd_ip__analog_switches` at
`c21d8c0`; the Avalon 3.3 V standard cells `gf180mcu_as_sc_mcu7t3v3` of the installed PDK (open_pdks `e7a6777`).

## 1. The library

Supplies: `3.3 V` = slot `vdd_3v3` or the pads' always-on `VDD`; `5 V` = slot `vdd_5v0` or the ring `DVDD`, 3.0 to
5.5 V. Grounds are one net in this harness. All numbers worst case over typical / ff / ss / fs / sf and -40 / 27 /
125 C unless marked "typ" (typical, 27 C); every number is in the result file named in section 4.

| cell | function | supplies, logic levels | size (um), metals | pins (schematic order) | output when its supply is absent | key results |
| --- | --- | --- | --- | --- | --- | --- |
| `xgate` | transmission gate, nfet_05v0 2/0.6 + pfet_05v0 2/0.5, no driver | `vdd` 3.0 .. 5.5 V; needs `ena` **and** `ena_b` at `vdd` levels | 6.67 x 4.90, M1 M2 | `ena_b vdd in out vss ena` | does **not** isolate: a pin driven to 3.3 V back-powers the dead `vdd` (2.4 V) and 0.26 mA crosses the gate (typ) [V] | Ron max 33.9k / 20.6k / 8.9k / 7.8k Ohm at 3.0 / 3.3 / 5.0 / 5.5 V (typ 13.4k / 10.3k / 5.0k / 4.4k); off leakage <= 1.42 nA |
| `analog_switch_small` | complete switch: 3.3 V `enable` -> inverters (Avalon inv_4) -> `sw_lvl_shift` -> transmission gate 4 x 6 um each | `dvdd` 3.3 V logic; `avdd` 3.0 .. 5.5 V, signal 0 .. `avdd` | 46.93 x 14.36, M1 M2 M3 | `dvdd dvss avdd in avss enable out` | `avdd` off: does not isolate (7.0 mA at 3.3 V on `in`, typ) [V]; `dvdd` off with `avdd` on: holds its last state [I, from `sw_lvl_shift`] | Ron max 3.16k / 1.69k / 726 / 633 Ohm at avdd 3.0 / 3.3 / 5.0 / 5.5 V; leakage <= 15.4 nA |
| `analog_switch_med` | as `analog_switch_small`, larger gate (gate_drive_med) | as above | 64.25 x 77.83, **M1 to M4** | `dvdd dvss avdd in avss enable out` | `avdd` off: 141 mA at 3.3 V on `in` (typ) [V] | Ron max 167 / 86.5 / 37 / 32 Ohm; leakage <= 292 nA |
| `analog_pswitch_small` | PMOS-only switch (4 x 6 um), same enable path | as above; conducts only for signals above about 1 V | 31.14 x 14.30, M1 M2 M3 | `dvdd dvss avdd in avss enable out` | `avdd` off: 3.1 mA at 3.3 V (typ) [V] | Ron at `avdd` 252 .. 408 Ohm (typ); open below ~1 V; leakage <= 285 pA |
| `level_shift_5v` | differential-input latch level shifter, 3.3 V -> `vdd` | `vdd` 3.0 .. 5.5 V only, inputs `in_p`/`in_n` complementary 3.3 V levels | 9.75 x 16.30, M1 M2 M3 | `in_n in_p out vdd vss` | `vdd` off: unpowered, about 0 V [I]; input drivers off: **holds its last state** (latch) [V] | input threshold (through two Avalon inverters) 1.17 .. 1.57 V; flips at `in_p` >= 1.45 V; delay <= 1.12 ns (20 fF); static <= 8.6 nA |
| `sw_lvl_shift` | the analog switches' level shifter, outputs `out` and `outn` | `avdd` only, inputs as above | 10.77 x 13.02, M1 M2 M3 | `in_p in_n out outn avdd avss` (layout labels `vdd` / `vss`, section 5) | as `level_shift_5v` [V] | threshold 1.17 .. 1.57 V; flips at `in_p` >= 1.43 V; delay <= 1.87 ns; static <= 3.1 nA |
| `lvlshift_up` | level shifter latch of the PDK pad library (`gf180mcu_ocd_io`, core of `io_lvlshft`), unchanged; `lvlshift_up_glue` = the same with pin labels | `DVDD` 3.0 .. 5.5 V; inputs `IN`, `INB` complementary 3.3 V levels | 5.54 x 12.91, M1 | `DVDD DVSS IN INB OUT` | 3.3 V inputs unpowered: powers up low (<= 0.77 V, floating), but **holds a high state** when the 3.3 V goes off [V] | threshold 1.17 .. 1.57 V; latch flips at `IN` >= 2.38 V; delay <= 1.59 ns; static <= 0.35 nA |
| `ls_up_fs` | **not used** (owner, 2026-12-02; kept for reference): fail-safe 3.3 V -> `vddh` level shifter, needs no 3.3 V supply (designed here, port of IHP `ls_up_fs`) | `vddh` = slot `vdd_5v0`, 3.0 .. 5.5 V; inputs `in`, `in_b` complementary 3.3 V levels | 108.41 x 29.32, M1 M2 | `vddh vss in in_b out out_b` | inputs unpowered (slot 3.3 V off): `out` = 0 V, `out_b` = `vddh` in every case; `vddh` power-up peak <= 0.28 V [V] | threshold 1.58 .. 2.02 V; enable <= 7.6 ns, disable <= 4.1 ns (50 fF); `vddh` current enabled <= 581 nA at 5.5 V (143 nA at 3.0 V), disabled <= 0.12 nA |
| `hv_inv_1` | 5 V inverter pfet_05v0 2/0.5, nfet_05v0 1/0.6 | `vdd` 3.0 .. 5.5 V | 3.18 x 7.09, M1 | `vdd A X vss` | about 0 V [I] | threshold 1.15 .. 2.84 V (3.0 .. 5.5 V); delay <= 375 ps |
| `gate_drive_3v3` | strong 3.3 V **inverting** driver (out = NOT in) | `dvdd` 3.0 .. 3.6 V | 44.70 x 5.11, M1 M2 | `dvdd dvss out in` | about 0 V [I] | delay <= 587 ps into 1 pF; static <= 77 nA |
| `std_inv_2` | Avalon inv_2 + tap_2 | 3.0 .. 3.6 V | 4.22 x 4.78, M1 | `VDD VSS A Y` | rests <= 0.31 V when its supply is switched off (as the slot's `en_3v3` driver) [V] | threshold 1.15 .. 1.55 V; delay <= 124 ps (20 fF) |
| `std_nand2_2` | Avalon nand2_2 + tap_2 | 3.0 .. 3.6 V | 5.90 x 4.78, M1 | `VDD VSS A B Y` | about 0 V [I] | delay <= 157 ps |
| `std_nor2_2` | Avalon nor2_2 + tap_2 | 3.0 .. 3.6 V | 5.90 x 4.78, M1 | `VDD VSS A B Y` | about 0 V [I] | delay <= 269 ps |
| `std_tiel_4` | tie-low (Avalon tiel_4 + tap_2) | 3.0 .. 3.6 V | 4.22 x 4.78, M1 | `VDD VSS ZERO` | 0 V either way | `ZERO` <= 2.4 mV with 1 uA in |
| `std_tieh_4` | tie-high (Avalon tieh_4 + tap_2) | 3.0 .. 3.6 V | 4.22 x 4.78, M1 | `VDD VSS ONE` | about 0 V [I]: a tied-off mode bit reads 0 with the slot off | `ONE` >= VDD - 5 mV with 1 uA out |
| `std_mux4_2` | 4-to-1 mux (Avalon mux4_2 + tap_2), Y = A / B / C / D for S1 S0 = 00 / 01 / 10 / 11; added 13 Dec for the decoder's read-back | 3.0 .. 3.6 V | 20.46 x 4.78, M1 | `VDD VSS A B C D S0 S1 Y` | about 0 V [I] | uses `mux4_2_portfix.sym`: the PDK's xschem symbol netlists the pins in the wrong order (`std_mux4_2/PROVENANCE.md`) |

[V] simulated (file in section 4), [I] inferred, not simulated. Sizes are the GDS bounding boxes; metals from
`cell_info.md` (`scripts/cell_info.py`).

**Under the `papst_text` art** (common rules: no Metal4 / Metal5, if possible no Metal3; 37.35 um high): every cell
except `analog_switch_med` (Metal4, 77.8 um high). Metal1 / Metal2 only: `ls_up_fs`, `xgate`, `hv_inv_1`,
`gate_drive_3v3`, the five `std_` cells. Metal3 inside the cell (unchanged harness layouts): `level_shift_5v`, `sw_lvl_shift`,
`analog_switch_small`, `analog_pswitch_small`.

## 2. Which cell for which job

- **A switch onto an analog bus** (`analog_bus0..3`, signals 0 .. `vdd_5v0`): `analog_switch_small`, enable at
  3.3 V, `avdd` = slot `vdd_5v0`. It contains its own inverters and level shifter, so one 3.3 V logic bit drives it.
  Ron <= 726 Ohm at 5.0 V and <= 3.2 kOhm at 3.0 V over the whole signal range; 46.9 x 14.4 um. For a lower Ron,
  `analog_switch_med` (<= 167 Ohm at 3.0 V), but not under the art. `xgate` is the compact choice when the enable
  and its complement already exist at the switch's supply level (Ron up to 33.9 kOhm at 3.0 V).
  **Caution (criterion 3 of the common rules):** none of these isolates while its `avdd` is off. A pad output or bus
  driven above about 0.6 V forward-biases the PMOS drain / n-well diode, back-powers the dead rail and the switch
  conducts (milliamps for `analog_switch_small`, `results/*_unpowered.md`). g2-slot's note N1 asks for this.
  **Which use would isolate:** `xgate` with its `vdd` (the PMOS n-well) on a supply that stays up and its gates held
  off from that supply (`ena` = 0, `ena_b` = `vdd`, e.g. from `ls_up_fs` `out` / `out_b` on the same supply): that is
  its ordinary off state, leakage <= 1.42 nA (`xgate/.../xgate_switch.md`). The slot has no such supply (its
  `vdd_5v0` is switched), so inside the slot no source cell isolates while unpowered. An NMOS-only switch would
  (its drain / source diodes go to the substrate), but no source cell is one; `analog_pswitch_small` is the opposite
  (PMOS only).
- **Slot control from the slot's switched 3.3 V into its `vdd_5v0` domain** (reference select and power-down, bus
  switch enables, the master enable): by the owner's decision of 2026-12-02, the infrastructure's level shifters:
  `lvlshift_up` (PDK pad library; `IN` and `INB` from the 3.3 V decoder, e.g. `INB` from `std_inv_2`; `DVDD` =
  `vdd_5v0`) or `level_shift_5v`. **Neither is fail-safe** (section 3): with the slot's 3.3 V switched off while a bit
  is high, both keep it high. `lvlshift_up` at least powers up low with the 3.3 V off; `level_shift_5v` powers up
  **high**. `lvlshift_up`'s `OUT` is an unbuffered latch node (follow it with `hv_inv_1` for a driven output); its
  latch flips only from 2.38 V on `IN` at vddh 5.5 V (0.6 V margin to a 3.0 V logic high). `ls_up_fs` is not used.
- **3.3 V to the ring for `en_3v3` / `en_3v3_b`:** in the scheme of `docs/migration/g2-slot/INTERFACE.md`
  (branch `claude/g2-slot`) the pad makes it: `en_3v3` (weak pull-down) -> `std_inv_2` -> `in_n` -> `std_inv_2` ->
  `in_p`, both inverters on the pads' **always-on** 3.3 V `VDD`, then `level_shift_5v` on `DVDD`. Simulated
  fail-safe (section 3). Do **not** feed the shifter from inverters on the slot's switched 3.3 V: it is a latch and
  keeps the pads enabled when the slot's supply goes off.
- **A mode decoder input** (`dig_in`, `enable`, 3.3 V): `std_inv_2`, `std_nand2_2`, `std_nor2_2` on the slot's
  `vdd_3v3`; `std_tiel_4` / `std_tieh_4` to tie off a mode input (a tie cell per input keeps the choice a one-cell
  change). Into the 5 V domain: `level_shift_5v` or the level shifter inside `analog_switch_small`; logic on the 5 V
  side: `hv_inv_1`. A strong 3.3 V line (large gate or long wire): `gate_drive_3v3` (inverting).

## 3. The fail-safe question (task item 4)

With the slot's supplies off and the pad ring up, what does the level shifter's output do? Answered for
`level_shift_5v` and `sw_lvl_shift`, all corners and temperatures:

| how the shifter is driven | slot 3.3 V switched off while enabled | ring powered up while the slot is off | file |
| --- | --- | --- | --- |
| inverters on the **slot's** 3.3 V (as inside `analog_switch_small`) | out **stays high** (`level_shift_5v`: 30 of 30 at vddh 3.0 and 5.5 V; `sw_lvl_shift`: 15 of 15 at 5 V, earlier bench) | out came up **high** (same counts; 1 us and 100 us ramps for `level_shift_5v`, 10 us for `sw_lvl_shift`) | `level_shift_5v/.../level_shift_5v_failsafe.md`, `sw_lvl_shift/.../sw_lvl_shift_failsafe.md` |
| inverters on the pads' **always-on** `VDD`, `en_3v3` from the slot's driver (g2-slot's scheme) | out = 0.000 V (30 of 30, with and without a 0.5/10 um pull-down on `en_3v3`) | out = 0.000 V (30 of 30) | `level_shift_5v/.../level_shift_5v_failsafe_padscheme.md` |

So no source cell is fail-safe on its own. For the pads, `level_shift_5v` with two `std_inv_2` on their always-on
3.3 V supply is (g2-slot's scheme). **The slot itself has no always-on 3.3 V**, and g2-slot showed the harness
shifter latching there with `vdd_3v3` off (reference cores on, bus switches closed). For the slot the IHP fail-safe
shifter was therefore ported as `ls_up_fs`, the one authorized exception to "do not design".

### The three 3.3 V -> 5 V level shifters compared (owner's question of 2026-12-02)

All [V]: `testbenches/spice/run_levelshift.py` (`level_shift_5v`, `lvlshift_up`) and `run_lsfs.py` (`ls_up_fs`), 5
corners x -40 / 27 / 125 C; inputs from Avalon `inv_2` on the slot's 3.3 V; `vddh` 3.0 .. 5.5 V.

| | `level_shift_5v` (harness, biasgen) | `lvlshift_up` (PDK pad library) | `ls_up_fs` (designed here; **not used**) |
| --- | --- | --- | --- |
| size (um), metals | 9.75 x 16.30, M1 M2 M3 | 5.54 x 12.91, M1 (no pin labels as delivered; wrapper `lvlshift_up_glue` adds them) | 108.41 x 29.32, M1 M2 |
| pins | `in_n in_p out vdd vss` | `DVDD DVSS IN INB OUT` | `vddh vss in in_b out out_b` |
| inputs | complementary 3.3 V | complementary 3.3 V | complementary 3.3 V |
| output | buffered (two inverters) | latch node, not buffered | buffered, `out` and `out_b` |
| input threshold (a, through the drivers) | 1.17 .. 1.57 V | 1.17 .. 1.57 V | 1.58 .. 2.02 V |
| latch flips from `in_p` / `IN` alone at | <= 1.45 V | <= 2.38 V (vddh 5.5 V) | (no latch to flip) |
| delay | <= 1.12 ns (20 fF) | <= 1.59 ns (20 fF) | enable <= 7.6 ns, disable <= 4.1 ns (50 fF) |
| static `vddh` current | <= 8.6 nA | <= 0.35 nA | <= 581 nA enabled (5.5 V), <= 0.12 nA disabled |
| slot 3.3 V off, `vddh` powers up (1 us / 100 us) | out comes up **high** (full `vddh`), 30 of 30 | out comes up **low**: peak <= 0.77 V, ends 0.36 .. 0.77 V (floating latch node), 0 of 30 high | out low: peak <= 0.28 V, ends <= 41 nV |
| slot 3.3 V switched off while out high | **latches high**, 30 of 30 | **latches high**, 30 of 30 | goes low (<= 1.7 us) |
| slot 3.3 V switched off while out low | stays low | stays low | stays low |
| result files | `level_shift_5v/.../level_shift_5v_levelshift.md`, `_failsafe.md` | `lvlshift_up/.../lvlshift_up_levelshift.md`, `_failsafe.md` | `ls_up_fs/.../ls_up_fs.md` |

(30 = 15 corner x temperature cases at each of `vddh` 3.0 and 5.5 V.) So with the infrastructure's shifters the slot's
control is not fail-safe against its 3.3 V being switched off while a bit is high; `lvlshift_up` is the better of
the two at power-up.

### `ls_up_fs` (not used: owner's decision of 2026-12-02; kept for reference)

- **Principle (IHP):** `XN1` (gate `in`) pulls node `x` low; a weak leaker (10 x `pfet_06v0` 0.5/20 um in series)
  always pulls `x` high; `XPF` (gate `y`) latches `x` high once disabled; `y` = NOT `x`, then two inverters to `out`
  and `out_b`. Inputs unpowered: nothing pulls `x` low, so `out` = 0. All devices 6 V, at least 1 um long.
- **Changes against IHP, each from a failing simulation:**
  1. `XCX` (`pfet_06v0` 4/4 um, gate `x`, source / drain / well on `vddh`): `x` follows a fast `vddh` power-up.
     Without it `out` glitched to the full `vddh` for up to 3.2 us on a 1 us ramp (`results/ls_up_fs_ingated_nocap.md`).
  2. Leaker gates on `vss` instead of `in`: with them on `in`, a slow `vddh` ramp coupled into the undriven input
     (~0.4 V) through the leaker's gate area, and in the fs corner `XN1`'s subthreshold current held `x` low until
     `vddh` ~ 2 V: `out` peaked at 2.20 V on a 100 us ramp (`results/ls_up_fs_ingated.md`).
  3. Complementary input `in_b` with `XN2` (`nfet_06v0` 2/1 um) pulling `y` low, `XI1P` weakened to 1/2 um: the
     disable no longer waits for the leaker (it took up to 1.16 us at 3.0 V, version `51ae119`, `results/ls_up_fs.md`
     in commit `9ea4933`). A single-input variant with a stronger leaker met the delay but glitched to 1.22 V on
     power-up and drew 1.45 uA (scratch sweep, RUNLOG on `sudel_buecher`).
- **Results** (`testbenches/spice/run_lsfs.py`, `results/ls_up_fs.md`, 5 corners x -40 / 27 / 125 C, `vddh` 3.0 / 3.3
  / 5.0 / 5.5 V, inputs from Avalon `inv_2` on the slot's 3.3 V, 50 fF loads) [V]:

| quantity | result | target (coordinator, 2026-12-02) |
| --- | --- | --- |
| slot 3.3 V off, `vddh` up in 1 us / 100 us: `out` peak | <= 0.271 V / <= 0.277 V | < 0.8 V |
| `out` at the end, all 240 fail-safe cases | <= 41 nV | low |
| slot 3.3 V switched off while enabled (1 us / 100 us): `out` low after | <= 1.68 us / <= 88.3 us from the start of the ramp (follows the input) | low |
| input threshold (rising / falling) | 1.58 .. 2.02 V | |
| enable delay `in` -> `out` | <= 7.59 ns | |
| disable delay `in` falling -> `out` falling | <= 4.11 ns | <= 300 ns |
| `vddh` current, enabled, at 5.5 / 5.0 / 3.3 / 3.0 V | <= 581 / 476 / 182 / 143 nA | < 1.5 uA per bit |
| `vddh` current, disabled or unpowered input | <= 0.12 nA | |

- `in` and `in_b` both high is not a valid input (`XN2` against `XI1P`: a crowbar current while it lasts).

## 4. Checks, results and how to rerun them

Environment: `source .designinit`, `export USER=root`, `pip install --break-system-packages docopt-ng` (common
rules); in a container set up on 2026-12-01 first `bash scripts/env/repair_setup.sh` (from `migration`).

| cell | Magic DRC | KLayout DRC | netgen LVS | KLayout LVS | testbench results |
| --- | --- | --- | --- | --- | --- |
| `lvlshift_up` (as delivered) | COUNT 0 | 0 violations | topology match, **no pins** (the cell has no labels) | fails, no pins | |
| `lvlshift_up_glue` | COUNT 0 | 0 violations | match | match | `results/lvlshift_up_levelshift.md`, `_failsafe.md` |
| `ls_up_fs` | COUNT 0 | 0 violations | match | match | `results/ls_up_fs.md` (and the `ls_up_fs_ingated*` comparisons) |
| `xgate` | COUNT 0 | 0 violations | match | match | `results/xgate_switch.md`, `xgate_unpowered.md` |
| `level_shift_5v` | COUNT 0 | 0 violations | match | match | `results/level_shift_5v_levelshift.md`, `_failsafe.md`, `_failsafe_padscheme.md` |
| `hv_inv_1` | COUNT 0 | 0 violations | match | match | `results/hv_inv_1_gate.md` |
| `sw_lvl_shift` | COUNT 0 | 0 violations | topology match, **pin names differ** (section 5) | **fails**, same pin names | `results/sw_lvl_shift_levelshift.md`, `_failsafe.md` |
| `analog_switch_small` | COUNT 0 | 0 violations | match | match (flat) | `results/analog_switch_small_switch.md`, `_unpowered.md` |
| `analog_switch_med` | COUNT 0 | 0 violations | match | match (flat) | `results/analog_switch_med_switch.md`, `_unpowered.md` |
| `analog_pswitch_small` | COUNT 0 | 0 violations | match | match (flat) | `results/analog_pswitch_small_switch.md`, `_unpowered.md` |
| `gate_drive_3v3` | COUNT 0 | 0 violations | match | match (flat) | `results/gate_drive_3v3_gate.md` |
| `std_inv_2`, `std_nand2_2`, `std_nor2_2` | COUNT 0 | 0 violations | match | match (flat) | `results/<cell>_gate.md` |
| `std_tiel_4`, `std_tieh_4` | COUNT 0 | 0 violations | match | match (flat) | `results/<cell>_tie.md` |
| `std_mux4_2` | COUNT 0 | 0 violations | match | match (flat) | `std_mux4_2/verification/`; function: `macros/s16_ctrl/verification/sm_decoder` |

Reports: `<cell>/verification/drc/<cell>.magic.drc/<cell>.magic.drc.rpt`, `.../<cell>.klayout.drc/`,
`<cell>/verification/lvs/<cell>.magic.lvs/<cell>.lvs.out`, `.../<cell>.klayout.lvs/<cell>.lvsdb`; results under
`<cell>/testbenches/spice/results/`. Logs (`*.log`) are ignored by git and filed on `sudel_buecher`.

```
cd macros/glue/<cell>
make magic-drc magic-lvs klayout-drc klayout-lvs      # the template's targets, common.mk
for t in testbenches/spice/run_*.py; do python3 $t; done
```

- KLayout DRC is the PDK deck with the template's switches (`sak-drc.sh -k -l macro`, 743 rules); KLayout LVS is
  the PDK deck called directly with `combine=true`, `check_ports=true`
  (`docs/migration/g1-klayout-flow/FLOW.md` 2.2, 2.3). "(flat)": `KLAYOUT_LVS_FLAT = 1` in the macro's Makefile
  compares a flat copy without the subcells' labels (`scripts/flatten_gds.py`): the deck extracts the Avalon cells
  with extra well pins, so its hierarchical comparison fails on them although the circuit is the same.
- netgen: `sak-lvs.sh` with the xschem netlist; `common.mk` appends the Avalon library netlist
  (`STD_CELL_LIBRARY = gf180mcu_as_sc_mcu7t3v3`), which `sak-lvs.sh` does not do for `-s <netlist>`.
- Import of a harness cell: `scripts/import_cell.py <checkout> <cell>` (copies, converts the Magic layout to GDS with
  Magic 8.3.706, writes `PROVENANCE.md`). The three biasgen GDS XOR to zero against the same cells in the author's
  `gds/gf180mcu_ocd_ip__voltgen.gds.gz` (`<cell>/verification/import/*.xor_vs_voltgen_gds.txt`); the
  analog_switches repository publishes no GDS to compare with. Avalon entries: `scripts/make_std_macro.py <gate>`.
- `ls_up_fs`: source `netlist/source/ls_up_fs.spice`; schematic and symbol from it by `scripts/spice2sch.py`; layout by
  `scripts/ls_up_fs_layout.py` (on `scripts/primitives/gf180prim`):
  `python3 macros/glue/scripts/ls_up_fs_layout.py; cd macros/glue/ls_up_fs; python3 ../scripts/spice2sch.py
  netlist/source/ls_up_fs.spice ls_up_fs schematic/xschem --cols 7 --inputs in,in_b`, then the four checks.

## 5. Known issues

- **`sw_lvl_shift` pin names:** its Magic layout labels the supplies `vdd` / `vss`, its schematic calls them `avdd`
  / `avss`. Both LVS tools report the circuits equal but the top-level pins different; with only those two names
  changed in a copy of the netlist, netgen matches (`sw_lvl_shift/verification/lvs/diag_pin_rename/`). The author's
  own `validate/analog_switch_small_comp.out` shows the same mismatch inside `analog_switch_small`, which matches.
  Use `sw_lvl_shift` through `analog_switch_small`, or place it with `"pin_alias": {"avdd": "vdd", "avss": "vss"}`
  in the row placer.
- The analog switches' Ron numbers are with `dvdd` = 3.0 V; the level shifter inside drives the gates from `avdd`,
  so `dvdd` does not set Ron.
- `gate_drive_3v3` needed relaxed simulator tolerances (stated in its result file).

## 6. Row placer

`scripts/row_placer.py <row.json>` places library macros left to right with shared supply rails and writes
`<name>.gds`, `<name>.spice` (netgen) and `<name>.cdl` (KLayout). The slot session composes its control block
from such a table:

```json
{"name": "glue_two_domain_row",
 "rails": {"top": ["vdd3", "vdd5"], "bottom": ["vss"]},
 "gap": 2.0,
 "instances": [
  {"inst": "XI", "cell": "std_inv_2", "orient": "R0", "nets": {"VDD": "vdd3", "VSS": "vss", "A": "inv_a", "Y": "inv_y"}},
  {"inst": "XS", "cell": "analog_switch_small", "orient": "MX",
   "nets": {"dvdd": "vdd3", "dvss": "vss", "avdd": "vdd5", "avss": "vss", "enable": "sw_en", "in": "sw_in", "out": "sw_out"}}]}
```

- Rails: Metal2, 1.0 um, listed inner (nearest the cells) first per side. A pin whose net is a rail name is
  strapped straight out of its cell on its own metal; the innermost rail is reached on Metal2, outer rails on Metal1
  underneath the inner ones with Via1 pads. Pins on Metal3 step down to Metal2 just outside the cell. So the placer
  adds Metal1 and Metal2 only (low interconnect layers); Metal3 appears only inside the unchanged harness cells.
- The placer checks each strap's corridor against the cell's own shapes and the other straps, and refuses with a
  message rather than draw a conflict. Orientation `MX` flips a cell top to bottom (e.g. `analog_switch_small` has
  `avdd` at the bottom and `avss` at the top as drawn).
- Signals are not routed: every signal pin gets a top-level label with its net name, and a signal net on two pins
  is refused. The integration wires signals.
- `scripts/check_cell.sh <dir> <name>` runs the four checks on the result.

Demo rows (both pass all four checks, reports in `rows/*/verification/`):

| row | macros | size (um) | Magic DRC | KLayout DRC | netgen LVS | KLayout LVS |
| --- | --- | --- | --- | --- | --- | --- |
| `rows/demo_row` | `xgate`, `level_shift_5v`, `hv_inv_1` on one 5 V rail | 25.59 x 22.30 | COUNT 0 | 0 violations | match, pin lists equivalent | match |
| `rows/two_domain_row` | `std_inv_2`, `std_nand2_2`, `analog_switch_small` (MX), `gate_drive_3v3`; rails `vdd3`, `vdd5`, `vss` | 109.75 x 22.55 | COUNT 0 | 0 violations | match | match |

```
python3 macros/glue/scripts/row_placer.py macros/glue/rows/two_domain_row/two_domain_row.json
macros/glue/scripts/check_cell.sh macros/glue/rows/two_domain_row glue_two_domain_row
```

## 7. Arrays of level shifters, after Tim Edwards's bias generator (owner, 12 Dec)

**`s16_ls5` is retired as a layout primitive (owner, 12 Dec 2026).**
- The owner is redesigning the switch matrix and the control logic, and there may be more level shifters and
  transmission gates.
- The l2 layouters build arrays of `std_inv_2`, `level_shift_5v` and `hv_inv_1` directly, as Tim's
  `gf180mcu_ocd_ip__biasgen` does.
- The `s16_ls5` sheet and its 18.9 x 17.0 um layout (2117c819) stay in the repository until the new `s16_ctrl` sheet
  replaces them.

### Tim's pattern

Measured from his GDS at `96a93f8`, cells `bias_generator_ben1um`, `bias_generator_be0p` and `gf180mcu_ocd_ip__voltgen`:

| row | cells | pitch | how neighbours meet |
| --- | --- | --- | --- |
| shifters | `level_shift_5v`, one orientation (R180 in `ben1um`: vdd5 n-well down, NMOS half up) | 8.91 um (`ben1um`, `voltgen`); 10.38 um in `be0p` | at 8.91 um the 9.75 um cells overlap by 0.84 um and share their tap-ring edges |
| 3.3 V row | per bit: `inv_2` + `tap_2` (= our `std_inv_2`), plus `fillcap_4` and an antenna `diode_2` | the shifter pitch | Avalon row, continuous rails; 2.6 um from the shifters in Tim's cells |
| 5 V inverters | `hv_inv_1` | 2.68 um (`voltgen`: 9 in a row) | the 3.175 um cells overlap by 0.49 um |

### Check with our copies

`scripts/array_test.py`: 4 bits, unrouted. `arrays/array4_test.gds` and `.png` hold the `G_HV` 0.5 case.

| case | size (um) | KLayout DRC |
| --- | --- | --- |
| pitches as above; 3.3 V row 0.5 um above the shifters; `hv_inv_1` row 0.5 to 1.0 um below | 36.48 x 29.2 (266 um2 per bit) | **0** with the two joins below |
| the same, without the joins | 36.48 x 28.7 | 3 x M2.2a, 1 x NW.2b_LV |
| 3.3 V row abutting the shifters, `hv_inv_1` row overlapping them by 0.3 um | 36.48 x 27.9 | DV.2, M1.2a: too close |

**What the parent block must draw.** These are the two joins; both nets are vdd5.
- **A vdd5 Metal2 bridge between neighbouring shifters.** At 8.91 um their vdd5 Metal2 plates are 0.25 um apart
  (M2.2a needs 0.28 um), so join them. Tim's parent does the same.
- **One vdd5 n-well** across the `hv_inv_1` row and the shifters' n-wells. They are 1.27 um apart. Unjoined,
  the deck treats them as different potentials (NW.2b).

**Notes:**
- The 3.3 V row needs no join. It sits over the shifters' NMOS half, so its n-well (vdd3) is far from their
  vdd5 n-well.
- **Rails along the 3.3 V row.** Our `std_inv_2` placed at the 8.91 um bit pitch leaves 4.69 um gaps. Close them as
  Tim does: Avalon `fillcap_4`, `fill_*` or `tap_2` from the PDK library, or extra cells such as more inverters for
  a redesigned logic.
- **Antenna diodes.** Tim adds a `diode_2` per input; we add them only where the antenna check asks.
- **Latch-up.** Every cell keeps its own taps, so LU.3 / LU.4 / LU.7 hold per cell (section 4). Shared ring edges
  and fill cells only add taps.

### Does Tim mirror neighbours? (owner's question, 12 Dec)

Tim does both, in different cells. Read from his Magic sources at `96a93f8`, converted to GDS with Magic 8.3.706.

| Tim's cells | used by his delivered bias generator? | `level_shift_5v` | neighbours meet |
| --- | --- | --- | --- |
| `be0p`, `ben1um`, `ben250nm`, `fe`, `voltgen` | **yes**: `be0p` x3, `ben1um` x3, `ben250nm`, `fe` | upright, **one orientation (r180), none mirrored** | rings overlap 0.84 um (pitch 8.91 um), or a gap of +0.16 / +0.63 um |
| `be0n`, `be1n`, `be1p` | **no**: not instantiated anywhere; from his first port from IHP (fc746b3, 9 Oct) | lying on its side, **alternately r270 and m135 (mirror images)** | vdd5 side to vdd5 side, 0.14 um apart; vss side to vss side, overlapping by 0.64 um |

**Standard cells.** Tim mirrors these in both schemes, so that each group of `diode_2` + `inv_2` + `fillcap_4` sits
over its own shifter's input:
- in `be0n` / `be1n` / `be1p` the groups alternate between r0 and m90;
- in `ben1um`, `ben250nm` and `fe` the group is m90 next to an r0 `tap_2`.

**`hv_inv_1`** (`voltgen`): all m90, so one mirrored orientation for all, overlapping by 0.49 um.

**Both shifter rows check out with our copy.** The checks are KLayout DRC, KLayout LVS against N `level_shift_5v`
(flattened into devices), and a negative test (one input tied to its neighbour's in the reference).

| row | test | size, 4 shifters (um) | per shifter (um2) | DRC | LVS | negative test |
| --- | --- | --- | --- | --- | --- | --- |
| upright, r180, pitch 8.91 | `array_test.py`, `G_STD` null, `P_HV` 0 | 36.48 x 16.31 | 149 | 0 | match | fails as it should |
| mirrored, lying (r270 / m135) | `array_mirror_test.py 4` (`arrays/ls_row_mirrored4_test.*`) | 64.86 x 9.75 | 158 | 0 | match | fails as it should |

**Joins the parent draws in the mirrored row:**
- **Where the vdd5 sides face each other (0.14 um apart):** join Metal1, Metal2, the n-well and the Dualgate across
  the gap. Unjoined, M1.2a and M2.2a fire.
- **Where the vss sides overlap (0.64 um):** fill only the Dualgate seam. The two Dualgate edges end up 0.07 um
  apart (DV.2). Joining anything more there bridges shapes of both cells and breaks LVS; that was found and fixed
  while testing.
- **vdd5:** one net per facing pair, so a rail must join the pairs.

**The upright row** needs only the vdd5 Metal2 bridges between neighbours. The n-well join is needed only when an
`hv_inv_1` row sits next to it.

**Which to use:**
- **Upright, one orientation:** the denser row (149 against 158 um2 per shifter), and the scheme in Tim's
  delivered layout.
- **Mirrored, lying:** a row 9.75 um high instead of 16.3 um, for a long narrow band. Its seams need more fill.

**LVS of glue cells inside a parent.** The substrate becomes a sixth pin of `level_shift_5v`, so hierarchical KLayout
LVS reports the cell as NoMatch. Flatten the glue cells in the reference, as `scripts/l2_slot/p3block.py`
(`flatten_glue`) does.
