# Operating limits of slot 16 and its two custom pads (gf180mcuD)

For the harness owner. Written 2026-12-03 by the session `h-harness` for the state of branch `migration` @ `ffecbeec`
of `tatzelbrumm/gf180_cm_ip__single2diff2single` (replaces the 1 Dec text, which described schematics only).

Status marks: **[V]** verified by h-harness with the named output; **[R]** reported by the named session's output on
`migration` (not rerun by h-harness); **[P]** proposed or pending, waiting for the owner (`docs/migration/coordinator/
LIMIT_CHANGES.md`, which also records the owner's decisions quoted below as "decided"); **[O]** open; **[I]** inferred.

**State of the design behind these numbers** (coordinator's decision-point table, `docs/migration/coordinator/STATUS.md`,
"Decision point 3 Dec 12:00"):

| Part | Layout | Note |
| --- | --- | --- |
| Input pad `gf180mcu_IOPadSingle2Diff`, 75 x 350 um pad part (resistor-and-diode block, CDM, input pair, outputs `x`, `y`) | DRC 0 (density / fill only), LVS match [R] | the amplifier is split: `s2d_slot` (112 x 133 um) sits in the slot behind the pad |
| Output pad `gf180mcu_IOPadDiff2Single` | **155 x 350 um** (`absorb=4`), DRC coverage only, LVS match [R] | owner 2026-12-03 11:45: split like the input pad (75 um pad part + slot block) decided; which split is still open; **not done yet [O]** |
| `slot_16`, 1274.27 x 412.71 um | re-routed on `s2d_slot`, DRC 0, LVS match (39 ports) [R] | no art and no Metal4 shield (owner, 2026-12-03) |
| Hand-off package `handoff/gf180_cm_slot16/` | slot and both pad views | views: Magic round trip XOR 0, view LVS "Circuits match uniquely" [V] (`outputs/harness_update_912d235b/` on `sudel_buecher`) |

Not run with this state: a harness build with these views, full-chip DRC / LVS. Harness run 8 (Tim's 1 Dec harness,
the earlier wide pads) found that the harness's pad frame does not wire a custom pad's core-side pins into the slot
[V] (`outputs/RUN8_RESULTS.md`); the 75 um input pad relies on the slot's own Metal2 reaching its pins directly.

## 1. Power sequencing: a hard operating limit

Owner decision 2026-12-03 11:35 UTC: no keepers on the slot's 5 V level shifters (`s16_ls5`: `std_inv_2` +
`level_shift_5v` of the harness, wired inverted, + `hv_inv_1`). Their latches are defined only while `vdd_3v3` is up.
So the harness owner must follow this order:

| | Order |
| --- | --- |
| **Switch on** | `enable` = 0; slot `vdd_3v3` (register 0x51 bit 2) **before** slot `vdd_5v0` (bit 1); then `enable` = 1 |
| **Switch off** | `enable` = 0 **first**; then `vdd_5v0` **before** `vdd_3v3` |

Decided text: g2-slot `2ef727b4` (`docs/migration/g2-slot/SUMMARY.md` section 8 and `INTERFACE.md` section 3, on
`claude/g2-slot`; it reaches `migration` with the coordinator's next g2-slot merge). With `enable` = 0 every latch holds 'off'. What happens
otherwise [R] (same section 8; decks on the slot schematic):

| Violation | Result |
| --- | --- |
| `vdd_3v3` off, `vdd_5v0` on (steady state) | `vdd_5v0` draws **up to 4.12 mA** (every corner at -40 C: 63 uA to 4.1 mA; sf 125 C 165 uA): the latch node floats near mid-supply and the next inverter cross-conducts (`en_ctrl` deck, case 4) |
| `vdd_3v3` removed while enabled | the latches hold 'on': OA, bandgap, distribution and replica stay on (`vdd_5v0` 34.0 uA at 3.3 V), `vcm` / `vref` stay driven onto the pads' nets; in `mon` mode `analog_bus0` / `analog_bus1` stay driven at about 1.10 V (1.14 V at 5.5 V) through 50 kOhm |
| `vdd_5v0` ramped up with `vdd_3v3` off, `enable` high | 18 of 20 corner / ramp cases end off; with 1 us ramps typical 3.3 V ends at 1.08 mA (latches mid-supply) and **ff 5.5 V comes up on** (`vcm`, `outp`, `analog_bus0` at 1.148 V, 2.6 mA) |

The rule does not cover the order of the register bits at chip reset (the harness's document) or a software fault [O].
The power-up order itself was not simulated [R, same section].

### 1.1 Slot 16's supplies on whenever the pad ring is up

Owner 2026-12-03 13:42 UTC, "Rule, for now" (`docs/migration/coordinator/LIMIT_CHANGES.md` @ `98b32e74`): **slot 16's
`vdd_5v0` must be on whenever the pad ring (`vdd5v0`) is up**, together with the sequencing above. Reason [R]: with the
output pad split, its disable signals come from the slot; with the slot's `vdd_5v0` off and the ring up the disabled pad
sinks up to 5.43 mA through 1 kOhm at 5.5 V (2.9 mA at 3.0 V), sources 0.72 mA through 10 kOhm, and back-powers the slot
with 74 to 202 uA (`docs/migration/l2-output-pad/results/split_cut_tt.txt`, typical 27 C, dead domain modelled as a
resistor). The unsplit pad was fail-safe here.

**This pulls a second rule with it** (g2-slot, via the coordinator): with `vdd_5v0` on, `vdd_3v3` must be on too, because
`vdd_3v3` off with `vdd_5v0` on lets the `level_shift_5v` latches float and draw up to 4.1 mA at -40 C (section 1).
So **"slot 16 off" means `enable` = 0 with both slot supplies on**, whenever the ring is up.

What the harness does, against its files [V, read only; Tim's `main` `fd1c3ba` as in fork branch
`absorb-fill10-example` `cd187f2`]:

- Register 0x51 (`verilog/rtl/housekeeping.v:79`, "user project configuration"); lines 608 to 613 write bit 0
  `proj_ena`, bit 1 `proj_5v0_ena`, bit 2 `proj_3v3_ena`, bit 3 `proj_dig_ena`, bits 7:4 `analog_bus_ena`.
- On power-on reset (`porb` low, `housekeeping.v:377` to `395`): `proj_sel <= 5'h00` ("Diagnostic project selected"),
  `proj_ena <= 1'b0` (392), `proj_5v0_ena <= 1'b0` (394), `proj_3v3_ena <= 1'b0` (395).
- Per slot (`verilog/rtl/user_project_control_base.v`): `select = (proj_sel == proj_addr)` (93); `proj_ena = select &
  enable` (129); `proj_5v0_ena = select & power_5v0_ena` (134); `proj_3v3_ena = select & power_3v3_ena` (135).

So the 0x51 power bits reach **only the slot selected in register 0x50**. After power-on reset both of slot 16's supplies
are off, and both go off again whenever another project is selected, while the ring stays up [I, from the RTL]. As the
harness stands, the rule cannot be met at chip power-up, nor while other slots are tested; the split output pad then
sits unprotected (numbers above). Ways out, for the owner: an output pad whose fail-safe does not depend on the slot's
supplies, or a per-slot power enable in the harness (a harness change, ruled out on 2 Dec).

The three checks asked for:

| # | Check | What the files say | Status |
| --- | --- | --- | --- |
| 1 | 0x51 bit 2 (`vdd_3v3`) on at reset no later than bit 1 (`vdd_5v0`) | both bits reset to 0 (`housekeeping.v:394`, `395`): neither is on at reset, so slot 16 is unpowered after reset with the ring up. One SPI write sets both bits on the same clock edge (`housekeeping.v:608` to `613`); the order is up to the software (write bit 2 alone first). Deselecting slot 16 drops both on the same `select` edge (`user_project_control_base.v:134`, `135`); which supply falls first is then set by the switches, not the logic | **[O]**: not met at reset; order at deselection not defined by the logic |
| 2 | `enable` is 0 at reset | yes: `proj_ena <= 1'b0` (`housekeeping.v:392`); the slot sees `select & enable` (`user_project_control_base.v:129`) | [V] |
| 3 | the boot firmware never turns bit 2 off while bit 1 is on | the harness repository has no firmware (no `.c`, `.h`, `.s` or `.hex` file in `git ls-files`); the only code that writes 0x51 is the test driver's encoder `verilog/dv/harness.py:296` to `300` (`proj_config()`), which sets no order | **[O]** for the owner / Tim |

## 2. Supplies

| Net (chip) | In the pad / slot | Range | Status |
| --- | --- | --- | --- |
| `vdd5v0` / `vss5v0` | pad `DVDD` / `DVSS`; slot `vdd_5v0` / `vss_5v0` (behind the slot's power gate) | **3.0 to 5.5 V**, nominal 5.0 V | design range (common rules) |
| `vddd` / `vss3v3` | pad `VDD` / `VSS` (3.3 V side) | 3.0 to 3.6 V | [I] (`docs/migration/g2-slot/INTERFACE.md` section 1) |
| `vdd3v3` | slot `vdd_3v3` (mode logic, `en_3v3` drivers, shifter inputs) | 3.0 to 3.6 V | [I] (same) |

Every device is a 6 V device (`*_06v0`, pads also `*_06v0_dss`); do not exceed 5.5 V on the ring. Temperature:
simulated -40 to 125 C.

Supply currents [R]: replica bias **Ib <= 35 uA typical** (27 C, typical MOS / R, 3.0 to 5.5 V) and **<= 46 uA over all
joint corners** (owner set this limit on 2026-12-03, replacing 25 / 38 uA; `LIMIT_CHANGES.md`); whole slot
`I(vdd_5v0)` 43.48 / 43.74 / 45.38 / 46.04 uA at 3.0 / 3.3 / 5.0 / 5.5 V (typical, slot schematic; g2-slot SUMMARY
section 8). `vdd_3v3` static, slot disabled: 240 nA except 1.16 uA at ff 125 C when
`vdd_3v3` is above `vdd_5v0` [P] (proposal 2 uA for that case).

## 3. Pad pins `s16_an[0]` (input pad) and `s16_an[1]` (output pad)

| Quantity | Value | Status |
| --- | --- | --- |
| Recommended pad voltage | `DVSS` - 0.3 V to `DVDD` + 0.3 V | [I] from the next rows |
| Pad current, ring 5.5 V, pad 0 to 5.5 V, outputs off | below 6 nA | [R] `g1-pad-devices`, `tb_pad_outside_rails.spice` (pad devices, typical 27 C) |
| Pad 0.5 / 1.0 V below `DVSS` (ring 5.5 V) | 0.10 mA / 114 mA | [R] same deck |
| Pad 0.5 / 1.0 V above `DVDD` (ring 5.5 V) | 4.8 uA / 163 mA | [R] same deck |
| Ring at 0 V, pad driven through 1 kOhm | pad clamps at <= 0.76 V, up to 4.7 mA | [R] `l2-output-pad` (extracted, 2 Dec 06:04) |
| Output pad disabled, ring 5.5 V, pad pulled past a rail through 1 kOhm | 6.07 / 6.15 V across the pad library's own output devices (6 V devices) | [P] for the owner: keep external pulls within the rails at 5.5 V, or specify 5.0 V ring when the pad may be driven while disabled |

A 5 V signal on a pad is within the ring when the ring is at 5 V, not when the ring runs at 3.3 V (then the pad
conducts heavily, from the 1.0 V row) [I].

Signal windows (`LIMIT_CHANGES.md`):

| Pad | Quantity | Value | Status |
| --- | --- | --- | --- |
| input | input window around `vref` (single-ended to differential, gain 2) | **known limit for this tape-out: INL <= 2 mV over `u` = +-0.35 V at every supply** (measured worst case >= -0.37 to +0.40 V; `vcm` fixed at about 1.12 V); 3.3 V about -0.40 to +0.46 V; at 5 V the pad range is about **0.05 to 0.92 V cold, 0.36 to 1.26 V hot** [I] (coordinator's estimate, not a simulation: the worst-case window at 5 V, about +-0.45 V, placed around the slot's `vref`, 0.47 V cold / 0.81 V hot, with the pad floor of about 0.05 V from g2-input-pad's `range_vcmlaw` run). The IHP 3.3 V window (-0.4 to +0.5 V) and the scaled 5 V window (+-0.758 V) are **not met** | decided: owner 2026-12-03 ~12:15 UTC, "keep today's design" (supply-tracking `vcm` / `vref` options declined) |
| input | `vref` from the slot | -40 C 0.47 to 0.55 V, 27 C 0.56 to 0.66 V, 125 C 0.69 to 0.81 V; inside the pad's working range (-40 C 0.10 to 1.15 V, 27 C 0.13 to 1.20 V, 125 C 0.37 to 1.28 V) | [R] interface value set by the coordinator |
| input | input offset under mismatch | one draw -20.54 mV (3.1 sd) on the extracted pad + `s2d_slot`; sd 6.54 mV extracted, 7.3 mV schematic | **known deviation**: owner 2026-12-03 ~11:40 UTC, "tolerate the offset for now"; the limit stays +-20 mV and the deck row may fail |
| output | `vref` (= `vcm`) window, INL <= 10 mV over +-1 V | 3.0 V: 0.6 to 1.1 V; 3.3 V: 0.6 to 1.4 V; 5.0 V: 0.7 to 3.0 V; 5.5 V: 0.7 to 3.5 V | [P] |
| output | load | 100 pF (phase margin about 76 deg typical) | [R] coordinator's status, extracted pad |
| output | quiescent current, 3.3 V, 45 joint corners, slot's reference | I_Q 169 to 252 uA, ring 252 to 367 uA (limits 150 to 300 / 400 uA) | [R] no change needed |
| output | offset under mismatch | sigma 8.2 mV (extremes -21.1 / +24.2 mV in 120 runs) | **known deviation**: owner 2026-12-03 ~11:45 UTC ("tolerate the offset" covers the output pad too); limit stays +-20 mV, the deck row may fail |
| both | `vcm` (input pad output = output pad input common mode) | 1.03 to 1.15 V at 3.0 V, 1.03 to 1.25 V at 3.3 to 5.5 V; slot delivers 1.082 to 1.102 V at 3.0 V | [R] interface value set by the coordinator |

## 4. Slot 16 pins

| Pin(s) | Use | Direction (seen from the pad) | Status |
| --- | --- | --- | --- |
| `s16_an_0_outn`, `_outp`, `_vref`, `_vbp`, `_vcm` | slot to input pad (`s2d_slot` drives `outn`, `outp`, `vbp`; replica bias drives `vref`, `vcm`) | input | [V] names in `slot_16.gds` and the pad views; directions from `SPLIT_PROPOSAL.md` (l2-input-pad `d5a19fc7`) |
| `s16_an_0_x`, `_y` | input pad's A/F drains to `s2d_slot` (low impedance) | output | same |
| `s16_an_1_vinp`, `_vinn`, `_vref`, `_iref`, `_en_3v3`, `_en_3v3_b` | slot to output pad (until the split) | input (`iref` inout) | [V] names |
| `enable`, `dig_in[0..6]` | master enable, key and mode bits of `s16_mode` | 3.3 V logic | [R] `docs/migration/g2-slot/CONTROL_PINLIST.md`, modes in `INTERFACE.md` |
| `analog_bus0..3` | monitor / feed of the pads' signals, `vcm` / `vref` | 0 to `vdd5v0` | [I] |
| `vdd_3v3`, `vdd_5v0`, `vss_3v3`, `vss_5v0` | supplies; `vss_3v3` = `vss_5v0` joined in the slot (substrate) | | [R] coordinator, l2-slot |

Joined nets with two pin labels: `s16_an_0_vcm` = `s16_an_1_vref` (one `vcm` net), `vss_3v3` = `vss_5v0` [R]; not
extracted by h-harness.

## 5. Known not-fail-safe states

- The power-sequencing violations of section 1 [R].
- A drawn `level_shift_5v`'s power-up state is set by layout parasitics (6/20 corners wrong, 14/20 cross-conducting
  at mid-supply in g2-output-pad's extracted pad) [R, g2-slot SUMMARY section 8]; the rule of section 1 avoids that state.
- Output pad driven past a rail while disabled at a 5.5 V ring (section 3) [P].

## 6. Open items

| Item | Status |
| --- | --- |
| Output pad split into a 75 um pad part + slot block, re-routed `slot_16`, new views and package | [O] split decided (owner 11:45), the split option still open, not done |
| Harness build with the current package | quick build to `gds-prefill` [V] (`outputs/testbuild_ec6bbe15/` on `sudel_buecher`): placement and XOR ok, all 13 pad pins reach slot metal, no shared nets, frame strips clear; gds-final, extraction, LVS, DRC not run [O] |
| Owner decisions in `LIMIT_CHANGES.md` still marked [P] above (output `vref` window, `vdd_3v3` static current, disabled-pad overvoltage) | [P] |
| Order of the slot power bits at chip reset (harness document) | [O] |
