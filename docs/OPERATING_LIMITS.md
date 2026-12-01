# Operating limits of slot 16 and its two custom pads (gf180mcuD)

For the harness owner. Rewritten 2026-12-01 by the session `h-harness` from the results of the gf180mcuD migration
(branch `migration` and the session branches named below, all in `tatzelbrumm/gf180_cm_ip__single2diff2single`).
Replaces the October version, which described the IHP-derived proof of concept on 3.3 V devices; that design is
not what ships.

Status marks: **[V]** verified by the named output; **[I]** inferred; **[S]** a specification target that the
design is being built to (`docs/SPEC.md`), not yet a measured result; **[O]** open.

**State of the design behind these numbers:** the pads exist as gutted GF180 pads (protection, output transistors,
replica legs) without their amplifiers; the slot circuits exist as schematics (`claude/g2-slot`), not as layout. The
pad and slot numbers below are therefore from the pad devices alone and from the slot schematics. Update this file
when the pad schematics and the layouts are verified.

## 1. Supplies

| Net (chip) | In the pad / slot | Range | Status |
| --- | --- | --- | --- |
| `vdd5v0` / `vss5v0` | pad `DVDD` / `DVSS`; slot `vdd_5v0` / `vss_5v0` (behind the slot's power gate) | **3.0 to 5.5 V**, nominal 5.0 V, may be run at 3.3 V | design range (common rules) |
| `vddd` / `vss3v3` | pad `VDD` / `VSS` (3.3 V side, enable input) | 3.3 V (3.0 to 3.6 V) | [I] (`docs/migration/g2-slot/INTERFACE.md` section 1) |
| `vdd3v3` | slot `vdd_3v3` (mode logic, `en_3v3` drivers) | 3.3 V (3.0 to 3.6 V) | [I] (same) |

All slot analog circuits run on `vdd_5v0` = the ring behind a switch of < 1 Ohm, so the replica bias sees the pads'
own supply. Every device is a 6 V device (`*_06v0`, pads also `*_06v0_dss`); none sees more than the supply on any
terminal pair at 5.5 V [V for the slot schematics: `docs/migration/g2-slot/SUMMARY.md` section 1 (2),
`results/devv_5v5_ff_m40.txt`, `devv_5v5_ss_125.txt` on `claude/g2-slot`]. Do not exceed 5.5 V on the ring: the
6 V devices break down at 6 V at their shortest length.

Temperature: simulated -40 to 125 C (all decks).

## 2. Pad pins `s16_an[0]` (input pad) and `s16_an[1]` (output pad)

| Quantity | 3.3 V ring | 5.0 V ring | Status |
| --- | --- | --- | --- |
| Recommended pad voltage | DVSS - 0.3 V to DVDD + 0.3 V | same | [I] from the next rows |
| Pad current, ring at 5.5 V, outputs off, pad 0 to 5.5 V | | below 6 nA | [V] `g1-pad-devices`, `tb_pad_outside_rails.spice` (typical, 27 C) |
| Pad 0.5 V below DVSS / 1.0 V below (ring 5.5 V) | | 0.10 mA / 114 mA | [V] same deck (output pad, typical, 27 C) |
| Pad 0.5 V above DVDD / 1.0 V above (ring 5.5 V) | | 4.8 uA / 163 mA | [V] same deck |
| Ring tied to 0 V, pad driven through 1 kOhm with 1.65 / 3.3 / 4.95 V | pad clamped at 0.70 / 0.74 / 0.76 V, 0.95 / 2.56 / 4.19 mA | | [V] `tb_pad_unpowered.spice` |
| Ring floating, pad driven with 1.65 / 3.3 / 4.95 V | the pad back-powers DVDD to 1.19 / 2.81 / 4.45 V through the output PMOS drain diodes | | [V] `tb_pad_unpowered_float.spice` |
| Input pad: input range (gain 2, single-ended to differential) | at least 0.1 V to 1.0 V on the pad, `vref` 0.5 V (IHP) | at least 0.152 V to 1.515 V, `vref` 0.758 V (proposed) | [S] `docs/SPEC.md`; results pending (`g2-input-pad`) |
| Input pad: pad leakage, disabled | +-100 nA | +-100 nA | [S] |
| Output pad: load | 100 pF, phase margin 60 deg | same | [S] |

Outputs of the tables above marked `g1-pad-devices` are in `sudelbuecher/logs/migration/g1-pad-devices/` on branch
`sudel_buecher`; the decks are in `macros/gf180_cm_io/testbenches/spice/` on `migration`. Only the typical corner at
27 C was simulated. **A 5 V signal on the pad is within the ring when the ring is at 5 V (no current beyond leakage)
but not when the ring is run at 3.3 V**: then 5 V on the pad is 1.7 V above DVDD and the pad conducts heavily [I,
from the 1.0 V row].

## 3. Slot 16 pins

| Pin(s) | Use | Level | Status |
| --- | --- | --- | --- |
| `s16_an_0_*`, `s16_an_1_*` (13) | slot-to-pad nets: `outp outn vcm vref iref en_3v3 en_3v3_b` (input pad), `vinp vinn vref iref en_3v3 en_3v3_b` (output pad) | analog 0 to `vdd_5v0`; `iref` 5 uA sourced into the pad; `en_3v3*` 3.3 V logic | [V] names and positions (this session, `slot16_wrapper` 63 labels); levels [I] `INTERFACE.md` |
| `enable` | master enable of slot and pads | 3.3 V | [I] |
| `dig_in[0..6]` | key (`dig_in[3]`=1, `dig_in[4]`=0) and mode bits swap, mon, feed, ext, refsel | 3.3 V | [I], provisional: the owner decides the test modes last |
| `dig_in[7..23]`, `clk`, `reset`, `ibias0/1`, `vbias` | unused | | [I] |
| `dig_out[11:0]` | held low | 3.3 V | [I] |
| `analog_bus0/1` | monitor of the input pad's outputs, or feed of the output pad's inputs | 0 to `vdd5v0` | [I] |
| `analog_bus2/3` | `vcm` / `vref` (read out, or forced in the `ext` mode) | 0 to `vdd5v0` | [I] |

Slot nets forced 0.5 V outside the supplies through 1 kOhm (slot powered): `outp outn vinp vinn` about 1 uA, `vcm`
6 to 9 uA, `vref` to -0.5 V 0.52 mA, `iref` to 5.5 V 48 uA, `en_3v3*` 0.2 to 0.5 mA [V, schematic, `g2-slot`
`results/crit3.txt`].

## 4. Known not-fail-safe states [O]

- The level shifter of the glue library (`level_shift_5v`, also `sw_lvl_shift`) latches with the slot's 3.3 V
  supply off and 5 V on: `analog_bus0/1` at 1.31 V and 54 uA in the `v3_off_en1` state (`docs/migration/coordinator/
  ACCEPTANCE.md`, `g2-slot` row). Open in `g2-slot` / `l1-logic-macros`.
- With the slot unpowered and the ring up, the pads must disable themselves from `en_3v3` alone
  (`INTERFACE.md` section 2, enable rule); to be verified in the pad schematics.
