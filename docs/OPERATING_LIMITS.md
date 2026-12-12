# Operating limits of slot 16 and its two custom pads (gf180mcuD)

For the harness owner. Written 2026-12-03 by the session `h-harness`; brought up to date on 2026-12-04 by the session
`d-docs` for the accepted state of branch `migration` @ `bbf79174` of `tatzelbrumm/gf180_cm_ip__single2diff2single`
(coordinator's status, "Decision point 4 Dec 12:00"). Each change against the 3 Dec text names its source; the list of
changes is section 7.

Status marks: **[V]** verified with the named output; **[R]** reported by the named session's output on `migration`
(not rerun for this file); **[P]** proposed or pending, waiting for the owner (`docs/migration/coordinator/
LIMIT_CHANGES.md`, which also records the owner's decisions quoted below as "decided"); **[O]** open; **[I]** inferred.

**State of the design behind these numbers** (`docs/migration/coordinator/STATUS.md`, "Decision point 4 Dec 12:00"):

| Part | Layout | Note |
| --- | --- | --- |
| Input pad `gf180mcu_IOPadSingle2Diff`, 75 x 350 um pad part (pad cell, CDM block, input pairs, outputs `x`, `y`) | DRC 0 (fill / density only), LVS match; view LVS match, no property errors [R] | the amplifier is split: `s2d_slot` (112 x 133 um) sits in the slot behind the pad |
| Output pad `gf180mcu_IOPadDiff2Single`, 75 x 350 um pad part, option (c) (pass switch XPS `pfet_06v0` 40 um / 0.7 um, 5 fingers) | DRC only DCF.1a / PL.8 of the pad cell, LVS match; view LVS match, no property errors [R] | split like the input pad: `d2s_slot` (155 x 135 um) sits in the slot; fail-safe without a supply rule (owner ~14:10, 3 Dec) |
| `slot_16`, 1274.27 x 412.71 um, md5 `05e0f3ab` | KLayout DRC 0, LVS match (41 ports), Magic DRC 0, netgen match, latch-up script, pad-rail spacing check [R] | no art and no Metal4 shield (owner, 2026-12-03); `macros/slot_16/verification/layout/RESULTS.json` |
| Hand-off package `handoff/gf180_cm_slot16/` | slot and both pad views | delivered as `tatzelbrumm/gf180_cm_slot16`; view LVS "Circuits match uniquely", interface DRC 0 design-rule items [R] (`handoff/gf180_cm_slot16/README.md`) |

Not run with this state: a full harness run (harness run 11 used the previous slot `e6867f65`, which differs only in the
west lane x 0.15 to 12.45, y 159 to 321 um), and full-chip LVS in the harness flow (its top-level LVS does not run as
committed) [R] (STATUS 4 Dec 12:00, "Chip-level evidence"). Closing these is row 9 of `docs/launch/V_gaps_TASK.md` [O].

## 1. Power sequencing: a hard operating limit

Owner decision 2026-12-03 11:35 UTC: no keepers on the slot's 5 V level shifters (`s16_ls5`: `std_inv_2` +
`level_shift_5v` of the harness, wired inverted, + `hv_inv_1`). Their latches are defined only while `vdd_3v3` is up.
So the harness owner must follow this order:

| | Order |
| --- | --- |
| **Switch on** | `enable` = 0; slot `vdd_3v3` (register 0x51 bit 2) **before** slot `vdd_5v0` (bit 1); then `enable` = 1 |
| **Switch off** | `enable` = 0 **first**; then `vdd_5v0` **before** `vdd_3v3` |

Decided text: g2-slot `2ef727b4` (`docs/migration/g2-slot/SUMMARY.md` section 8 and `INTERFACE.md` section 3). With
`enable` = 0 every latch holds 'off'. What happens otherwise [R] (decks on the slot schematic):

| Violation | Result | Source |
| --- | --- | --- |
| `vdd_3v3` off, `vdd_5v0` on (steady state) | `vdd_5v0` draws **up to 4.12 mA** (every corner at -40 C: 63 uA to 4.1 mA; sf 125 C 165 uA): the latch node floats near mid-supply and the next inverter cross-conducts | `en_ctrl` deck, case 4: `macros/slot_16/verification/acceptance/en_ctrl/results/g2slot/summary.md` |
| `vdd_3v3` removed while enabled (delivered circuit, both amplifier blocks in the slot) | the latches hold 'on': `vdd_5v0` draws 124.79 uA; `d2s_slot` keeps the **output pad enabled at vcm** (1.103 V); vcm 1.104 V / vref 0.591 V stay driven onto the input pad; in `mon` mode `analog_bus0` / `analog_bus1` sit at 1.102 V (typical, 27 C, 3.3 V) | `docs/migration/g2-slot/results/split_d2s/slot_modes_3v3_d2s.txt`, cases `v3_drop_*` |
| `vdd_5v0` ramped up with `vdd_3v3` off, `enable` high (after the input-pad split, before the output-pad split) | all 20 cases (5 MOS corners x 3.3 / 5.5 V x 1 / 100 us ramps) end off: end current <= 145.6 nA; peak `vdd_5v0` <= 87.11 uA; `en_3v3` <= 0.33 V and `analog_bus0` <= 0.84 V during 1 us ramps | `docs/migration/g2-slot/results/slot_modes_split/ramp_glitch_split.txt` |

The earlier ramp result (ff 5.5 V coming up on at 2.6 mA, `results/ramp_glitch_lsv.txt`) belonged to the circuit before
the input-pad split and is superseded by the row above. No ramp run exists for the delivered circuit with `d2s_slot` [O].
The rule does not cover the order of the register bits at chip reset or a software fault (section 1.1) [O].

### 1.1 What the harness does with the slot's supplies, and what the firmware must do

History: on 2026-12-03 at 13:42 UTC the owner chose a rule "slot 16's `vdd_5v0` on whenever the pad ring is up", because
the split output pad then under discussion was not fail-safe with the slot unpowered. The harness RTL below showed that
the rule cannot be met (the slot is unpowered after reset and whenever another project is selected), and at about
14:10 UTC the owner dropped it and returned the output pad split to option (c), which is fail-safe without such a rule.

The harness's register logic [V, read only; Tim's `main` `fd1c3ba` as in fork branch `absorb-fill10-example` `cd187f2`],
as context for the sequencing rule of section 1:

- Register 0x51 (`verilog/rtl/housekeeping.v:79`, "user project configuration"); lines 608 to 613 write bit 0
  `proj_ena` (the slot's `enable`), bit 1 `proj_5v0_ena`, bit 2 `proj_3v3_ena`, bit 3 `proj_dig_ena`, bits 7:4
  `analog_bus_ena`.
- On power-on reset (`porb` low, `housekeeping.v:377` to `395`) all of them are 0: `proj_sel <= 5'h00` ("Diagnostic
  project selected"), `proj_ena <= 1'b0` (392), `proj_5v0_ena <= 1'b0` (394), `proj_3v3_ena <= 1'b0` (395). After reset
  slot 16 is unpowered and disabled.
- The bits reach **only the slot selected in register 0x50** (`verilog/rtl/user_project_control_base.v`: `select =
  (proj_sel == proj_addr)` (93); `proj_ena = select & enable` (129); `proj_5v0_ena = select & power_5v0_ena` (134);
  `proj_3v3_ena = select & power_3v3_ena` (135)). Changing 0x50 away from slot 16 drops its `enable` and both supplies
  on the same edge.
- One SPI write sets all bits of 0x51 on the same clock edge (`housekeeping.v:608` to `613`): the logic defines no order
  between bits 1 and 2.
- The harness repository has no firmware (no `.c`, `.h`, `.s` or `.hex` file); the only code that writes 0x51 is the
  test driver's encoder `verilog/dv/harness.py:296` to `300` (`proj_config()`), which sets no order.

So the sequencing rule of section 1 is up to the firmware. Requirements on it **[O]** (for the owner / Tim):

| # | Requirement |
| --- | --- |
| 1 | With 0x50 = slot 16 and bit 0 (`enable`) = 0, power slot 16 up with **two writes** to 0x51: first bit 2 (`vdd_3v3`) alone, then bits 2 and 1 (`vdd_5v0`); then set bit 0. Not one write with both bits. |
| 2 | Before changing 0x50 away from slot 16: clear bit 0 (`enable`), then bit 1 (`vdd_5v0`), then bit 2 (`vdd_3v3`), each as its own write, because changing the selection drops `enable` and both supplies at once. |

## 2. Supplies

| Net (chip) | In the pad / slot | Range | Status |
| --- | --- | --- | --- |
| `vdd5v0` / `vss5v0` | pad `DVDD` / `DVSS`; slot `vdd_5v0` / `vss_5v0` (behind the slot's power gate) | **3.0 to 5.5 V**, nominal 5.0 V | design range (common rules) |
| `vddd` / `vss3v3` | pad `VDD` / `VSS` (3.3 V side) | 3.0 to 3.6 V | [I] (`docs/migration/g2-slot/INTERFACE.md` section 1) |
| `vdd3v3` | slot `vdd_3v3` (mode logic, level-shifter inputs, `dig_out` pull-down gates, `d2s_slot`'s input inverters) | 3.0 to 3.6 V | [I] (same) |

Devices: every analog device is a 6 V device (`*_06v0`, pads also `*_06v0_dss`). The slot's glue cells from the harness
contain other devices: `nfet_05v0` / `pfet_05v0` (100 each, in `level_shift_5v` and the analog switches) and
`nfet_03v3` / `pfet_03v3` (94 each, standard cells on `vdd_3v3`) [R] (`macros/slot_16/verification/layout/magic/
slot_16.magic.lvs/slot_16.lvs.out`). The device-voltage check of the delivered circuit (644 devices, ring 5.5 V, ff,
-40 C, default mode) finds no device above its supply; the largest values, 5.50 V, include `pfet_05v0` in
`level_shift_5v` [R] (`docs/migration/g2-slot/results/split_d2s/devv_5v5_ff_m40_d2s.txt`). Do not exceed 5.5 V on the
ring. Temperature: simulated -40 to 125 C. Ratings from the foundry documents: data sheet
`docs/chipalooza3_as_delivered/DIGEST.md`, "Absolute maximum ratings".

Supply currents:

| Quantity | Value | Status, source |
| --- | --- | --- |
| whole slot, enabled, default mode | `vdd_5v0` **184.09 uA** (bandgap mode 189.15 uA), `vdd_3v3` 1.26 uA; typical, 27 C, 3.3 V only | [R] `docs/migration/g2-slot/results/split_d2s/slot_modes_3v3_d2s.txt`; other corners and supplies: gap row 6 of `docs/launch/V_gaps_TASK.md` [O] |
| whole slot, disabled | `vdd_5v0` 0.01 uA, `vdd_3v3` 0.00 uA (same conditions) | [R] same |
| replica bias Ib | **<= 35 uA typical** (27 C, typical MOS / R, 3.0 to 5.5 V) and **<= 46 uA over all joint corners** (owner, 2026-12-03, replacing 25 / 38 uA); deck: 22.77 to 33.80 uA | [R] `macros/slot_16/verification/acceptance/pad_ref_rb/results/g2slot/summary.md` |
| output pad ring current (pad part + `d2s_slot`, schematic) | 286.8 to 363.5 uA over joint corners, 3.0 to 5.5 V | [R] `macros/gf180mcu_IOPadDiff2Single/verification/acceptance/results/design_d2ssys/summary.md` |
| `vdd_3v3` static current of the enable control block (`en_ctrl` deck, every static case) | limit 240 nA; 2 uA when `vdd_3v3` is above `vdd_5v0` (measured 1.16 uA at ff 125 C, vdd_3v3 3.6 V, vdd_5v0 3.0 V, **enabled with the bandgap selected**, en_ctrl case 2; whole slot disabled at the same corner: 66 nA, g2-slot e37ccae3) | [R] limit set by the owner 2026-12-04, "for now" (`LIMIT_CHANGES.md`) |

The 3 Dec text gave 43.48 / 43.74 / 45.38 / 46.04 uA at 3.0 / 3.3 / 5.0 / 5.5 V for the whole slot: that was the slot
before `s2d_slot` (+54.4 uA) and `d2s_slot` (+85.9 uA) moved in (`docs/migration/g2-slot/SUMMARY.md` sections 12, 14).

## 3. Pad pins `s16_an[0]` (input pad) and `s16_an[1]` (output pad)

| Quantity | Value | Status |
| --- | --- | --- |
| Recommended pad voltage | `DVSS` - 0.3 V to `DVDD` + 0.3 V | [I] from the next rows |
| Pad current, ring 5.5 V, pad 0 to 5.5 V, outputs off | below 6 nA | [R] `g1-pad-devices`, `tb_pad_outside_rails.spice` (pad devices, typical 27 C) |
| Pad 0.5 / 1.0 V below `DVSS` (ring 5.5 V) | 0.10 mA / 114 mA | [R] same deck |
| Pad 0.5 / 1.0 V above `DVDD` (ring 5.5 V) | 4.8 uA / 163 mA | [R] same deck |
| Ring at 0 V, output pad driven through 1 kOhm | pad clamps at <= 0.76 V, up to 4.7 mA | [R] `l2-output-pad`, extracted earlier 155 um pad (`docs/migration/l2-output-pad/SUMMARY.md`); the split leaves the pad cell's devices unchanged [I] |
| Slot unpowered, ring up, output pad driven through 1 kOhm (0 V, 1 V, DVDD) | pad current 0.00 uA, no back-powering of the slot (option (c)) | [R] `macros/gf180mcu_IOPadDiff2Single/verification/sim/results/split_gabs.md` section 3 (schematic, typical, 27 C) |
| Output pad disabled, ring 5.5 V, pad pulled past a rail through 1 kOhm | 6.07 / 6.15 V across the pad library's own output devices (6 V devices; gate-node DC rating 6.0 V) | [P] for the owner: keep external pulls within the rails at 5.5 V, or specify 5.0 V ring when the pad may be driven while disabled; measured on the earlier 155 um extracted pad |

A 5 V signal on a pad is within the ring when the ring is at 5 V, not when the ring runs at 3.3 V (then the pad
conducts heavily, from the 1.0 V row) [I].

Signal windows (`LIMIT_CHANGES.md`):

| Pad | Quantity | Value | Status |
| --- | --- | --- | --- |
| input | input window around `vref` (single-ended to differential, gain 2) | **known limit for this tape-out: INL <= 2 mV over `u` = +-0.35 V at every supply**, `vcm` fixed at about 1.12 V. At 3.0 V, -40 C, ss MOS / ss resistor the INL reaches 4.31 mV (86 of 90 runs <= 1.98 mV; schematic). The IHP 3.3 V window (-0.4 to +0.5 V) and the scaled 5 V window (+-0.758 V) are **not met** | decided: owner 2026-12-03 ~12:15 UTC, "keep today's design"; addendum 12:35; extracted run with these definitions: gap row 1 [O] |
| input | `vref` from the slot | 0.469 to 0.806 V at 3.0 to 5.5 V; -40 C 0.47 to 0.50 V, 27 C 0.58 to 0.62 V, 125 C 0.75 to 0.81 V; inside the pad's working range (-40 C 0.10 to 1.15 V, 27 C 0.13 to 1.20 V, 125 C 0.37 to 1.28 V) | [R] `docs/migration/g2-slot/results/rb_corners_oa.txt` (5 MOS corners, resistor corner tied to them); interface value set by the coordinator |
| input | input offset under mismatch | one draw -20.54 mV (3.1 sd) on the extracted pad + `s2d_slot`; sd 6.54 mV extracted | **known deviation**: owner 2026-12-03 ~11:40 UTC, "tolerate the offset for now"; the limit stays +-20 mV |
| output | `vref` (= `vcm`) window, INL <= 10 mV over +-1 V | 3.0 V: 0.6 to 1.1 V; 3.3 V: 0.6 to 1.4 V; 5.0 V: 0.7 to 3.0 V; 5.5 V: 0.7 to 3.5 V (unsplit schematic) | [P] |
| output | load | 1 kOhm and 10 to 300 pF; phase margin 70.4 to 80.7 deg at 100 pF over joint corners (schematic, delivered split circuit) | [R] `design_d2ssys/summary.md` |
| output | quiescent current, joint corners, 3.0 to 5.5 V | IqP / IqN 191.5 to 250.6 uA (limits 150 to 300 uA) | [R] same |
| output | offset under mismatch | -24.22 / +21.15 mV in 30 draws (split, schematic); sigma 8.2 mV in 120 runs (unsplit) | **known deviation**: owner 2026-12-03 ~11:45 UTC; limit stays +-20 mV |
| both | `vcm` (input pad output = output pad input common mode) | window 1.03 to 1.15 V at 3.0 V, 1.03 to 1.25 V at 3.3 to 5.5 V; slot delivers **1.0882 to 1.1071 V at 3.0 V**, 1.0936 to 1.1494 V at 3.3 to 5.5 V | [R] `docs/migration/g2-slot/results/rb_corners_oa.txt` (resistor corner tied to the MOS corner; full joint corners: gap row 6 [O]); interface value set by the coordinator |

## 4. Slot 16 pins

| Pin(s) | Use | Direction (seen from the slot) | Status |
| --- | --- | --- | --- |
| `s16_an_0_outp`, `_outn` | input pad outputs into the slot's switch matrix | in | [V] `.subckt slot_16` in `macros/slot_16/netlist/source/slot_16.spice`; labels in `slot_16.gds` |
| `s16_an_0_vref`, `_vcm` | replica bias to the input pad | out | same |
| `s16_an_0_vbp` | `s2d_slot`'s tail bias to the pad part's PMOS tails (about `vdd_5v0` - 1.2 V) | out | same; levels `docs/migration/g2-slot/INTERFACE.md` section 2 |
| `s16_an_0_x`, `_y` | input pairs' drain currents into `s2d_slot`'s folded cascode (about 0.48 V) | in (sink) | same |
| `s16_an_1_en_hvd` | delayed enable to the output pad part, on the ring level; undriven reads "disabled" | out | same |
| `s16_an_1_vfb` | the output pad behind its CDM block, feedback into `d2s_slot` | in | same |
| `s16_an_1_vabp`, `_a`, `_vcn2`, `_b`, `_vabn` | bias and drive nets of the output stage | out | same; levels `results/split_d2s/d2s_edge_levels.txt` |
| `enable`, `dig_in[0..6]` | master enable; key `dig_in[3]` = 1, `dig_in[4]` = 0; modes `dig_in[0]` swap, `[1]` mon, `[2]` feed, `[5]` ext; `dig_in[6]` reference select (1 = bandgap) | 3.3 V logic | [R] `docs/migration/g2-slot/CONTROL_PINLIST.md` |
| `dig_in[7..23]`, `clk`, `reset`, `vbias`, `ibias0`, `ibias1` | not used, open | | [R] same |
| `dig_out[11:0]` | held low by `nfet_06v0` pull-downs (gate on `vdd_3v3`) | | [R] `slot_16.spice` |
| `analog_bus0..3` | each through 50 kOhm (`ppolyf_u_1k_6p0`) into the slot; bus0 / bus1: monitor / feed of the pads' signals; bus2 = `vcm`, bus3 = `vref` (no switch in the slot: the harness's per-slot bus switch, register 0x51 bits 7:4 `analog_bus_ena`, disconnects them; which bit serves which bus [I]) | 0 to `vdd5v0` | [R] `slot_16.spice`; [I] range |
| `vdd_3v3`, `vdd_5v0`, `vss_3v3`, `vss_5v0` | supplies; `vss_3v3` = `vss_5v0` joined in the slot (substrate) | | [R] KLayout LVS: the only joined pin pair (`macros/slot_16/verification/layout/RESULTS.json`) |

The slot has 41 ports (KLayout LVS match). The 3 Dec join `s16_an_0_vcm` = `s16_an_1_vref` no longer exists: the output
pad's `vref` input moved into `d2s_slot` with the split [R] (`slot_16.spice`).

## 5. Known not-fail-safe states

- The power-sequencing violations of section 1 [R], including the output pad held enabled after a `vdd_3v3` drop.
- A drawn `level_shift_5v`'s power-up state is set by layout parasitics (6/20 corners wrong, 14/20 cross-conducting
  at mid-supply in g2-output-pad's extracted pad) [R, g2-slot SUMMARY section 8]; the rule of section 1 avoids that state.
- Output pad driven past a rail while disabled at a 5.5 V ring (section 3) [P].
- Slot unpowered, ring up: the output pad is fail-safe (section 3); a pad-interface net forced to 5.5 V through 1 kOhm
  drives up to 4.58 mA into the dead `vdd_5v0` (outp / outn), which needs a fault in the pad part [R]
  (`docs/migration/g2-slot/results/split_d2s/crit3_d2s.txt`).

## 6. Open items

| Item | Status |
| --- | --- |
| Full harness run with the delivered package; top-level LVS | [O] gap row 9 of `docs/launch/V_gaps_TASK.md` |
| Extracted simulation of the delivered output pad and slot; slot corners not resistor-tied; whole-slot currents over corners | [O] gap rows 3, 5, 6 |
| Owner decisions in `LIMIT_CHANGES.md` still marked [P] above (output `vref` window, disabled-pad overvoltage, 5 V control current when enabled); `vdd_3v3` static current set 2026-12-04 | [P] |
| Firmware requirements 1 / 2 of section 1.1 | [O] |
| Harness `config.txt` lines 169 / 170 still name the placeholders `gf180_cm_io__asig_in` / `_out`; they should become `gf180mcu_IOPadSingle2Diff` / `gf180mcu_IOPadDiff2Single` | [O] STATUS 4 Dec 12:00 |

## 7. Changes against the text of 2026-12-03 (d-docs, 2026-12-04)

| Item | 3 Dec text | Now | Source |
| --- | --- | --- | --- |
| Output pad | 155 x 350 um, not split | 75 x 350 um pad part + `d2s_slot`, option (c) | STATUS 4 Dec 12:00 |
| Slot | re-routed on `s2d_slot`, 39 ports | md5 `05e0f3ab`, both blocks, 41 ports | `macros/slot_16/verification/layout/RESULTS.json` |
| Harness build | quick build to `gds-prefill` with an earlier package | run 11 with the previous slot; delivered slot not run | STATUS 4 Dec 12:00 |
| `vdd_3v3` drop while enabled | 34.0 uA, pads not held | 124.79 uA, output pad held enabled at vcm | `slot_modes_3v3_d2s.txt` |
| `vdd_5v0` ramp with `vdd_3v3` off | ff 5.5 V comes up on at 2.6 mA | after the input-pad split: all 20 cases end off (<= 145.6 nA) | `ramp_glitch_split.txt` |
| Whole-slot current | 43.48 to 46.04 uA | 184.09 uA (typical 3.3 V) | `slot_modes_3v3_d2s.txt` |
| Devices | "every device is a 6 V device" | analog: 6 V; glue cells: also `*_05v0`, `*_03v3` | `slot_16.lvs.out`, `devv_5v5_ff_m40_d2s.txt` |
| vcm at 3.0 V | 1.082 to 1.102 V | 1.0882 to 1.1071 V (resistor corner tied) | `rb_corners_oa.txt` |
| vref per temperature | -40 C 0.47 to 0.55, 27 C 0.56 to 0.66, 125 C 0.69 to 0.81 V | 3.0 to 5.5 V: -40 C 0.47 to 0.50, 27 C 0.58 to 0.62, 125 C 0.75 to 0.81 V | `rb_corners_oa.txt` |
| Output pad slot pins | `vinp vinn vref iref en_3v3 en_3v3_b`, join `s16_an_0_vcm` = `s16_an_1_vref` | `en_hvd vfb vabp a vcn2 b vabn`; join removed | `slot_16.spice` |
| Input pad offset sd | "6.54 mV extracted, 7.3 mV schematic" | 6.54 mV extracted (the delivered split); other figures belong to earlier netlists | `docs/migration/l2-input-pad/SPLIT_DECK.md` |
