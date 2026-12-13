# g2-slot: summary

Repository `tatzelbrumm/gf180_cm_ip__single2diff2single`, branch `claude/g2-slot`. Task `docs/launch/G2_slot_TASK.md`
(branch `migration`). State of 2026-12-01 20:00 UTC. Every number names its output file in
`docs/migration/g2-slot/results/` (this branch) and the command that wrote it (section 6). Schematic level only; no
layout. Two of the four `g1-test-decks` decks run on the design (section 2, item 4).

## 0. Departures and assumptions (read first)

1. **Shared unit cell: not departed from.** The replica bias uses the input pad's unit devices of
   `docs/migration/g2-input-pad/DEVICES.md` v1 (branch `claude/g2-input-pad`, `e5ac3e4`): OTA pair `pfet_06v0`
   20u/1u nf 2 in own wells, tails 20u/4u nf 2; tree densities as the pad's.
2. **vcm is not an IHP-style replica any more.** The coordinator set vcm as an interface value, now 1.12 V within
   1.08 .. 1.15 V over all corners and 3.0 .. 5.5 V (`docs/migration/coordinator/LIMIT_CHANGES.md`, revised 17:57 UTC). The IHP
   band-centre detector tracks the ring (1.10 .. 2.18 V here), so vcm is now **a bandgap current times a
   `ppolyf_u_1k_6p0` resistor** (RVCM 1u x 209u), buffered by the unit-device OTA: a resistor ratio times a bandgap
   voltage. Consequence: **the bandgap core runs whenever the slot is enabled**; reference selection switches the
   bandgap's distribution legs (TSN / TSP / SPU), and the Oguey-Aebischer core stays the default reference for the
   pads' `iref` and the replica tree. vref (input pad) is still the IHP-style fold-node replica; the input pad's need
   is open (asked 18:45 UTC).
3. **Bandgap tuned so its current follows the unit resistor including its temperature coefficient** (design
   principle: I x R_unit flat; 0.785 / 0.788 / 0.789 V at -40 / 27 / 125 C, typical 3.3 V). An earlier tuning for flat
   current was replaced.
4. **Distribution restructured** (function kept): every output is a cascoded leg of the selected core's own PMOS
   mirror; the IHP NMOS -> PMOS remirror gave 5 % output change from 3.0 to 5.5 V on `vdd_5v0`. IHP's spare fourth
   output dropped for area (**for the owner**).
5. **Supplies (`INTERFACE.md`):** all slot analog runs on the slot's `vdd_5v0` = the pads' ring `DVDD` (chip
   `vdd5v0`) behind the slot's < 1 Ohm power gate; logic on `vdd_3v3`. `en_3v3` to the pads is made from the 5 V
   domain with `macros/glue` `hv_inv_1`, so it is high only with both slot supplies on and `enable` = 1.
6. **Stand-ins:** behavioural mode decoder (the one block `s16_mode`); switches = harness `analog_switch_small`,
   level shifters = harness `sw_lvl_shift` (copied with provenance to `macros/slot_16/netlist/standins/`); pads
   behavioural (`standins/pads_behavioural.spice`, pin lists of `pads.txt`).
7. **Simulation choices:** slot-level decks use `.option rshunt=1e12` and linear 2.0 fF/um2 capacitors in place of
   `cap_nmos_06v0_b` (the nonlinear model stops the transient at enable edges; DC equal to 5 digits). Block sweeps use
   the PDK models unchanged. Every 6 V switch in my blocks is L = 1 um (criterion 2).

## 1. The three first criteria

**(1) Headroom at 3.0 V** (`dist_corners_oa.txt`, `dist_corners_bg.txt`, `rb_corners_oa.txt`, `slot_modes_3v0_ss.txt`)

| Block | Worst joint corner at 3.0 V | Result |
| --- | --- | --- |
| OA core + legs | ss, -40 C | 4.334 uA at 3.0 V vs 4.396 uA at 5.5 V: -1.4 % |
| BG core + legs | all | 3.0 -> 5.5 V: +3.6 .. +3.8 %, no collapse at 3.0 V |
| vcm generator | all | 1.082 .. 1.102 V at 3.0 V (5.5 V: 1.123 .. 1.144 V) |
| vref replica | all | 0.475 .. 0.792 V at 3.0 V |
| slot, behavioural pads | ss, 27 C, 3.0 V ring | every mode correct |

**Correction 2026-12-03:** these two files did NOT cover every device: devv skipped the glue cells (level shifters, `hv_inv_1`,
switches: 136 transistors) and the standard cells. With the fixed `devv.py`, ff -40 C after the input pad split: 555
devices, none above its supply, ff -40 C and ss 125 C (`results/slot_modes_split/devv_README.txt`); the two files below are superseded.

**(2) Device voltages at 5.5 V** (`devv_5v5_ff_m40.txt`, `devv_5v5_ss_125.txt`: every device of `slot_16`, all terminal
pairs, OA selected, BG selected, disabled, slot 3.3 V off)

- No device sees more than the 5.5 V supply on any terminal pair.
- Full supply across drain-source: the vref follower F (L 2 um), the start-up pull-ups MS1 (L 50 um) and the
  switches of disabled blocks; every such switch moved from the minimum length to L = 1 um ("no minimum length where
  a device can see the full supply"); results unchanged after the move.
- The harness's `analog_switch_small` (stand-in) has `nfet_05v0` L 0.6 um / `pfet_05v0` L 0.5 um across signals up to
  the ring: the harness's own cell, for the glue library to judge.
- Gate oxide: up to 5.5 V V_GS on pull-ups with V_DS = 0 (within the 6 V oxide).

**(3) Pad nets outside the rails, ring up with the slot unpowered** (`crit3.txt`: each pad net and each
analog_bus pin forced through 1 kOhm to -0.5 V, 3.3 V (buses) or 5.5 V, behavioural pads removed, ring 5.0 V)

| Slot state | Net forced | Current into the slot | Mechanism |
| --- | --- | --- | --- |
| powered | outp, outn, vinp, vinn | -1.0 / +1.3 uA | switch leakage |
| powered | vcm | -9.2 / +6.2 uA | OTA output fights |
| powered | vref to -0.5 V | -0.52 mA | the NMOS follower F sources it |
| powered | iref to 5.5 V | +48 uA | leg drain-to-n-well diode into vdd_5v0 (5.0 V) |
| powered | en_3v3, en_3v3_b | -0.21 / +0.46 mA | CMOS drivers on vdd_3v3 |
| **unpowered** | outp, outn, vinp, vinn, vcm, vref to 5.5 V | **+4.6 mA** | PMOS drain-to-n-well diodes of the switches into the dead vdd_5v0 (back-powering it) |
| unpowered | iref, en_3v3, en_3v3_b to 5.5 V | +0.42 .. +0.45 mA | the same diodes into the dead rails |
| unpowered | any net to -0.5 V | <= 7 uA | NMOS junctions |
| **unpowered, v4** | analog_bus0..3 driven to 3.3 / 5.5 V (another slot or the tester) | **+49 / +90 uA** (before the 50 kOhm bus resistors: milliamps; `analog_switch_small` alone about 7 mA, l1-logic-macros) | the same diodes, limited by RB0..RB3 |
| powered, v4 | analog_bus0..3 forced to -0.5 / 3.3 / 5.5 V | <= 19 uA | through RB0..RB3 |

In normal operation nothing drives these nets above the slot's rails (with the slot unpowered the pads are disabled
and hold outp / outn at vcm = 0 V); the 4.6 mA case needs a faulty or externally driven pad.

## 2. Acceptance checks of the task

| # | Check | Command (section 6) | Output | Result |
| --- | --- | --- | --- | --- |
| 1 | first criteria | | section 1 | see there |
| 2a | OA reference, joint corners (5 MOS with their res / moscap corners, -40 / 27 / 125 C, 3.0 / 3.3 / 5.0 / 5.5 V) | `dist_sweep.py oa` | `dist_corners_oa.txt` | 4.334 .. 5.907 uA; typical 27 C 3.3 V 4.959 uA; supply 3.0 -> 5.5 V +0.3 .. +1.4 % |
| 2b | BG reference, same | `dist_sweep.py bg` | `dist_corners_bg.txt` | 3.893 .. 7.167 uA (follows 1 / R_unit by design); supply +3.6 .. +3.8 % |
| 2c | start-up after a 1 us ramp, 5 MOS x 3 T x 3.0 / 5.5 V | `startup_psrr.py` | `startup_psrr.txt` | OA: 90 % within -0.41 .. +0.35 us of the ramp end; BG: -0.58 .. +0.44 us |
| 2d | supply rejection, typical 27 C | `startup_psrr.py` | `startup_psrr.txt` | OA 0.27 / 9.1 / 10.1 %/V at 1 kHz / 100 kHz / 1 MHz (3.3 V); BG 1.5 / 1.9 / 9.1 %/V |
| 2e | **tracking**: V = iref x R_unit (the pads' unit resistor: 4 x 36.3 um stripes of `ppolyf_u_1k_6p0`), joint corners | `tracking.py` | `tracking.txt` | **BG 0.754 .. 0.802 V (+-3.1 %), OA 0.643 .. 0.840 V (-14.2 .. +12.0 % of 0.75 V), constant ideal 5 uA 0.560 .. 0.968 V (-25 .. +29 %)**; the bandgap's 7.90 um stripes carry 2 % of their resistance in heads with a steeper TC, which costs about 1 % of tracking over temperature |
| 2f | vcm, vref over joint corners, on-slot references vs ideal 5 uA | `rb_sweep.py oa / ideal` | `rb_corners_oa.txt`, `rb_corners_ideal.txt` | section 3 |
| 2g | mismatch Monte Carlo, typical 27 C 3.3 V, 60 runs (`nf`, not `m`) | `mc.py` | `mc_oa.txt`, `mc_bg.txt`, `mc_rb.txt`, `mc_rb_idealfed.txt` | OA leg sigma 9.9 % abs., leg to leg 0.64 .. 0.74 %; BG sigma 1.67 %, leg to leg 0.78 %; vcm sigma 19.4 mV (1.089 .. 1.183 V); vref sigma 29 mV OA-fed, 5.2 mV with an ideal feed |
| 2h | total slot current, `vdd_5v0`, slot_16 with behavioural pads | `slot_modes.py` | `slot_modes_*.txt` | OA selected 39.5 (3.0 V ss) / 44.3 (3.3 V) / 46.0 (5.0 V) / 53.4 uA (5.5 V ff); BG selected 34.5 / 42.2 / 44.0 / 56.4 uA; 10 uA of it into the pads; `vdd_3v3` 0.66 uA; disabled <= 0.01 uA |
| 3 | modes and power-down at slot level | `slot_modes.py <ring> <corner>` | `slot_modes_3v3.txt`, `_5v0`, `_3v0_ss`, `_5v5_ff` | **pass**: default, key only, wrong key, swap (round trip -0.100 V), mon (buses show outp / outn), feed (+0.200 V from the buses), ext (vcm / vref 1.25 / 0.55 V from the buses), BG select, disabled (pads' vcm / vref held at 0 V), slot 5 V off, both off. **Fail-safe gap** with slot 3.3 V off and 5 V on (open problem 1) |
| 4a | `g1-test-decks` deck `pad_ref_rb` on the design (model `models/pad_ref_rb_g2slot.spice`, generated by `scripts/g2slot/make_deck_model.py`: bandgap core + vcm leg + `pad_ref_rb` + behavioural 3.3 -> 5 V enable shift behind the deck's pin list) | `python3 scripts/acceptance/run_deck.py macros/slot_16/verification/acceptance/pad_ref_rb/pad_ref_rb.yaml --model g2slot -j 4` | `macros/slot_16/verification/acceptance/pad_ref_rb/results/g2slot/summary.md` | **vcm passes every IHP band at every supply (1.088 .. 1.149 V; rerun 2 Dec on the v4 design after the deck fallback fix, the earlier 1.118 .. 1.183 V was a run before the vcm recentring)**; disabled state passes. **Fail:** supply current 32.0 uA vs 25 uA at 3.0 / 3.3 V (includes the bandgap core and vcm leg, about 20 uA, which the IHP replica did not have; 5 V limit 38 uA passes); vref above the IHP temperature bands (27 C: 0.562 .. 0.655 V vs 0.47 .. 0.51 V; the input pad's need is open); mismatch rows against the IHP vcm band 1.2 .. 1.32 V (now 1.1 .. 1.2 V by LIMIT_CHANGES: 1.053 .. 1.133 V) and vref band. Limits not changed |
| 4b | `g1-test-decks` deck `en_ctrl` on the design (model `models/en_ctrl_g2slot.spice`: `s16_ctrl` behind the deck's pins, refsel = dig_in6 with the key held valid) | `python3 scripts/acceptance/run_deck.py macros/slot_16/verification/acceptance/en_ctrl/en_ctrl.yaml --model g2slot -j 4` | `macros/slot_16/verification/acceptance/en_ctrl/results/g2slot/summary.md` | **pass**: en_3v3 / en_3v3_b / sel_bg in every case incl. supplies off, delays 1.1 .. 2.4 ns, en_3v3 low 3 us after vdd_5v0 goes off. **Fail:** static current in case 4 (slot 3.3 V off, 5 V on): 66 uA from vdd_5v0 (sf, 125 C), 0.92 uA from vdd_3v3 (limits 364 / 240 nA): the shifter latches (open problem 1) |
| 4c | decks `roundtrip`, `matched` | | | not run (need the pad netlists in the slot; next step) |

## 3. vcm and vref against what the pads need

(`rb_corners_oa.txt`, `rb_corners_ideal.txt`; joint corners per supply)

| Ring | vcm, on-slot (BG x RVCM, 26 stripes) | window incl. 3 sigma (coordinator) | margins | vcm with a constant 5 uA | vref (input pad needs >= 0.45 V) |
| --- | --- | --- | --- | --- | --- |
| 3.0 V | 1.088 .. 1.107 V | 1.03 .. 1.15 V | +58 / +43 mV | 0.802 .. 1.399 V | 0.469 .. 0.776 V |
| 3.3 V | 1.094 .. 1.113 V | 1.03 .. 1.25 V | +64 / +137 mV | | 0.472 .. 0.780 V |
| 5.0 V | 1.120 .. 1.140 V | 1.03 .. 1.25 V | +90 / +110 mV | | 0.486 .. 0.797 V |
| 5.5 V | 1.129 .. 1.149 V | 1.03 .. 1.25 V | +99 / +101 mV | 0.802 .. 1.399 V | 0.492 .. 0.806 V |

(`rb_corners_oa.txt`, `rb_corners_ideal.txt`, with the bandgap resistors and RVCM as l1-passives' 7.90 um stripe chains.)
Over temperature vcm is flat (typical 3.3 V: 1.102 / 1.104 / 1.102 V at -40 / 27 / 125 C): RVCM uses the bandgap's own
stripe, so the stripe heads' steep TC cancels in the ratio. Mismatch sigma about 19 mV: at 3.0 V the 3-sigma band
fits on the low side (58 mV margin) and exceeds the high side by about 14 mV.

## 4. Open problems

1. **(Closed 2026-12-02 by the gate-level control, section 7.)** Fail-safe of the level shifters: with `vdd_3v3` off and `vdd_5v0` on (`enable` = 1), the cross-coupled
   shifters (stand-in `sw_lvl_shift`; `macros/glue` `level_shift_5v` is the same latch) come up in a random state:
   references on (43 .. 64 uA) and monitor switches closed onto `analog_bus0/1` (`slot_modes_*.txt`, `v3_off_en1`);
   in the `en_ctrl` deck the control alone draws up to 66 uA from vdd_5v0 in that state.
   The pads stay disabled. Needs a shifter that resets low without `vdd_3v3` (asked of `l1-logic-macros`).
2. **Input pad's vref:** replica 0.48 .. 0.82 V; the input pad's operating point uses 1.0 V; asked.
3. **vcm margins:** corners fit 1.08 .. 1.15 V with 2.4 / 5.7 mV to spare; mismatch sigma about 19 mV does not fit
   at 3 sigma. Reducing the bandgap's 3.7 % supply dependence would widen the margins (NB's V_DS follows vdd; a cascode
   does not fit the 3.0 V headroom).
4. **Area:** with the drawn cells my blocks are ~15700 um2 of bare cells for the 17004 um2 strip: does not fit. Accepted
   by the coordinator: the bandgap (6150 um2 of cells) goes outside the box with RVCM and the bypass; under the art
   about 9600 um2 of cells (`DEVICES.md` v4). Monitoring through the buses needs a meter >= 10 MOhm (50 kOhm bus resistors).
9. Bandgap MS1: drawn 0.36 / 60 um, which no model bin covers; netlisted as 2 x 0.36 / 30 um in series, layout asked to match.
5. **OA reference mismatch sigma 9.9 %** of its absolute current; leg to leg 0.7 %, so pads and replica tree track.
6. IHP's spare fourth distribution output dropped; the bandgap now always runs (+15 uA in OA mode).
7. Unused harness inputs (`dig_in7..23`, `clk`, `reset`, `ibias0/1`, `vbias`) open; tie-offs with the final modes.
8. Sheets: the top-level sheet `macros/slot_16/schematic/xschem/slot_16.sch` exists (block level, generated from the
   netlist; `check_slot16_sheet.py`: 28 instances, MISMATCHES 0). The blocks have symbols only; their transistor-level
   sheets are not drawn yet (the netlists are the source). The sheet could not be rendered to an image here (no display).

## 5. Files

| Block | Netlist |
| --- | --- |
| Oguey-Aebischer core | `macros/oa_core_pd/netlist/source/oa_core_pd.spice` |
| bandgap core | `macros/bg_core_pd/netlist/source/bg_core_pd.spice` |
| distribution | `macros/bias_dist_pd/netlist/source/bias_dist_pd.spice` |
| replica bias (vcm, vref) | `macros/pad_ref_rb/netlist/source/pad_ref_rb.spice` |
| control | `macros/s16_ctrl/netlist/source/s16_ctrl.spice` |
| slot top | `macros/slot_16/netlist/source/slot_16.spice` (+ `netlist/standins/`); sheet `macros/slot_16/schematic/xschem/slot_16.sch` with block symbols `macros/<block>/schematic/xschem/<block>.sym` |
| interface, devices | `docs/migration/g2-slot/INTERFACE.md`, `DEVICES.md` (v3) |

## 6. Rerun everything

```
cd scripts/g2slot ; R=../../docs/migration/g2-slot/results
python3 dist_sweep.py $R/dist_corners_oa.json oa > $R/dist_corners_oa.txt
python3 dist_sweep.py $R/dist_corners_bg.json bg > $R/dist_corners_bg.txt
python3 tracking.py                                    # $R/tracking.txt / .json (needs the two dist files)
python3 rb_sweep.py oa $R/rb_corners_oa.json > $R/rb_corners_oa.txt
python3 rb_sweep.py ideal $R/rb_corners_ideal.json > $R/rb_corners_ideal.txt
python3 slot_modes.py 3.3 typical $R/slot_modes_3v3.json > $R/slot_modes_3v3.txt      # also 5.0 typical, 3.0 ss, 5.5 ff
python3 startup_psrr.py $R/startup_psrr.txt
python3 mc.py oa 60 3.3 $R/mc_oa.json > $R/mc_oa.txt   # also bg, rb
python3 devv.py 5.5 ff -40 default,bg_select,disabled > $R/devv_5v5_ff_m40.txt
python3 crit3.py $R/crit3.json > $R/crit3.txt
python3 devices_table.py <the four block netlists>     # tables of DEVICES.md
python3 gen_slot16_sheet.py && python3 check_slot16_sheet.py   # top sheet and symbols; MISMATCHES 0
python3 make_deck_model.py                             # model for the g1-test-decks pad_ref_rb deck, then from the repo root:
#   python3 scripts/acceptance/run_deck.py macros/slot_16/verification/acceptance/pad_ref_rb/pad_ref_rb.yaml --model g2slot -j 4
#   python3 scripts/acceptance/run_deck.py macros/slot_16/verification/acceptance/en_ctrl/en_ctrl.yaml --model g2slot -j 4
```

ngspice of the container, models `/foss/pdks/gf180mcuD/libs.tech/ngspice/sm141064.ngspice`; `scripts/g2slot/simlib.py`
applies each MOS corner jointly with its resistor and MOS-capacitor corner.

## 7. Control at gate level (2026-12-02, coordinator's request; commit after cd9e1fb)

`macros/s16_ctrl/netlist/source/s16_ctrl.spice` now uses glue cells only: decoder `s16_mode` of 22 gates
(`std_inv_2` x7, `std_nand2_2` x8, `std_nor2_2` x7) on `vdd_3v3`; every 3.3 -> 5 V crossing through the fail-safe
`ls_up_fs` (x8; from `claude/l1-logic-macros` f0f2940 until it is on `migration`, via
`scripts/g2slot/make_glue_include.py`); the 10 switches are `xgate` (each pair driven by its own `ls_up_fs`) instead of
`analog_switch_small`, whose internal `sw_lvl_shift` latch was not fail-safe; `hv_inv_1` x2 for `en_3v3`. Pin list:
`docs/migration/g2-slot/CONTROL_PINLIST.md`. Sheets `macros/slot_16/schematic/xschem/{s16_ctrl,s16_mode,s16_ls5}.sch`:
46 instances, MISMATCHES 0 (`check_ctrl_sheets.py`). Area about 25 000 um2, outside the art (`ls_up_fs` 108.4 x 27.5 um each).

| Check | Output | Result |
| --- | --- | --- |
| all 12 modes x 3.0 / 3.3 / 5.0 / 5.5 V typical, gate level vs B-source | `results/ctrl_compare/compare.txt` | functional values equal within 2 mV / 5 nA; idle bus pins 0.7 .. 1.2 mV (was 3 .. 5 mV) into 100 MOhm; disabled D2S inputs float near 0.06 V (was 0.5 .. 0.8 V); **vdd_3v3 off, vdd_5v0 on: slot fully off, vdd_5v0 < 10 nA (was ~50 uA), buses isolated: open problem 1 closed** |
| `g1-test-decks` `en_ctrl` deck | `macros/slot_16/verification/acceptance/en_ctrl/results/g2slot/summary.md` | all functional rows pass; vdd_5v0 static current now passes (<= 347 nA, was 66 uA). **Fail:** vdd_3v3 static 1.14 uA (limit 240 nA) only at ff / 125 C with vdd_3v3 3.6 V above vdd_5v0 3.0 V (case 2): `hv_inv_1` on vdd_3v3 driven by a 3.0 V high conducts slightly. **Fail:** disable delay enable -> en_3v3 falling 1.39 us (limit 410 ns): the fall of `ls_up_fs` through its weak leaker. Limits not changed; both reported to the coordinator |

### 7.1 Final `ls_up_fs` (claude/l1-logic-macros 19fbd78; supersedes the deck row above)

`s16_ls5` = `std_inv_2` (makes `in_b` on `vdd_3v3`) + `ls_up_fs` (`vddh vss in in_b out out_b`, glue include sha256
0cc6df19910921e1). Sheets: 47 instances, MISMATCHES 0. Pin list: `std_inv_2` x15, `std_nand2_2` x8, `std_nor2_2` x7,
`ls_up_fs` x8, `xgate` x10, `hv_inv_1` x2.

| Check | Command | Output | Result |
| --- | --- | --- | --- |
| 12 modes x 4 supplies typical, vs B-source | `slot_modes.py <v> typical results/ctrl_compare/gate_<v>.json` | `results/ctrl_compare/compare.txt`, `gate_51ae119_vs_19fbd78.txt` | functional values unchanged (within 2 mV); vdd_3v3 off: vdd_5v0 2.0 .. 9.1 nA, all slot nets 0; **enabled vdd_5v0 current +0.34 uA (3.0 V) .. +1.33 uA (5.5 V)**: about 0.33 uA at 5.5 V per shifter whose input is high (ext 3 high: +1.0 uA; mon 5 high: +1.7 uA) |
| vdd_3v3 off, enable high, vdd_5v0 ramped 1 / 100 us, 5 corners | `ramp_glitch.py results/ramp_glitch_19fbd78.json` | `results/ramp_glitch_19fbd78.txt` | same as 51ae119: 100 us ramp bus / vcm <= 0.026 V, vdd_5v0 peak <= 0.23 uA, en_3v3 0.000 V; 1 us ramp bus0 0.53 / 0.84 V (capacitive, on the floating testbench pin), en_3v3 0.001 V |
| `g1-test-decks` `en_ctrl` | `run_deck.py macros/slot_16/verification/acceptance/en_ctrl/en_ctrl.yaml --model g2slot -j 4` | `macros/slot_16/verification/acceptance/en_ctrl/results/g2slot/summary.md` | **disable delay now passes: 1.35 .. 3.03 ns (limit 410 ns, was 1.39 us)**; enable delay 2.3 .. 6.0 ns; functional rows and vdd_5v0-off row pass. **Fail, limit proposed, owner** (coordinator's LIMIT_CHANGES): vdd_3v3 static 1.16 uA (limit 240 nA), unchanged cause (`hv_inv_1`, case 2, ff 125 C, vdd_3v3 3.6 > vdd_5v0 3.0). **New fail, limit proposed, owner** (coordinator's LIMIT_CHANGES, 3 uA proposed for the enabled state): vdd_5v0 static 1.19 / 2.32 uA (deck limit 364 nA; was <= 347 nA) |

Cause of the new vdd_5v0 fail, one `ls_up_fs` alone, `in` = 3.6 V, `in_b` = 0 (`.op`, this session's check):
I(vddh) at 5.5 V = 0.37 uA typical 27 C, 0.58 uA ff -40 C, 0.22 uA ss 125 C; at 3.0 V 0.05 .. 0.14 uA. The pull-down
`XN1` holds `x` low against the leaker chain `XPL1..10` whenever the input is high: the static price of the fast,
fail-safe disable. The cell's own bench (`macros/glue/ls_up_fs/testbenches/spice/results/ls_up_fs.md` on
`claude/l1-logic-macros`) lists the same ("I(vddh) enabled max" 476 nA at 5.0 V). With enable high at least 4 of the 8
shifters are high (en, oa or bs, ld or lx, rc), so 4 x 0.58 = 2.3 uA, as the deck shows. One shifter alone exceeds the
proposed 364 nA, so the slot cannot fix it by wiring; the decision (deck limit for enabled operation, a weaker leaker
with slower disable, or fewer shifters, e.g. one shifter for the master enable and the rest gated in the 5 V domain) is
the owner's: the coordinator put it into LIMIT_CHANGES (3 uA proposed), no circuit change. Limit not changed here. Against the slot's own enabled vdd_5v0 current (44 .. 48 uA)
it is 3 %.

`ls_up_fs` is on `migration` since the coordinator's merge (merged into this branch): the glue include now takes it from
`macros/glue/ls_up_fs/netlist/source/ls_up_fs.spice` (sha256 unchanged, 0cc6df19910921e1), the sheets find its symbol
through `macros/glue/xschemrc_glue.tcl` (no `/var/tmp` path left; `check_ctrl_sheets.py`: 47 instances, MISMATCHES 0).

### 7.2 Decks after the `g1-test-decks` fallback fix (migration 145d268, "a failed measure never reads as the best case")

| Deck | Before | After | Changed rows |
| --- | --- | --- | --- |
| `en_ctrl` (g2slot) | 12 pass / 3 fail | 12 pass / 3 fail | none (summary rows identical) |
| `pad_ref_rb` (g2slot) | 38 / 7 | 38 / 7 | same rows pass and fail; values moved because the committed summary (a8a66e1) predated the vcm recentring (bbf8984) and v4 (cd9e1fb): vcm 1.088 .. 1.149 V, Ib 3.0 / 3.3 V max 32.0 uA (fail, limit 25 uA), mismatch vcm 1.053 .. 1.133 V (fail against the IHP band). Not an effect of the fix |
| round trip (ac, track, tran) | not run on this design | - | the deck's DUT is both pads; no g2slot model exists (pads are g2-input-pad's / g2-output-pad's) |

## 8. Infrastructure shifters only (owner decision 2026-12-02 12:30 UTC)

`ls_up_fs` is out. Each `s16_ls5` is now `std_inv_2` (in_b on `vdd_3v3`) + the harness's `level_shift_5v` (unchanged,
R. T. Edwards) **wired inverted** (`in_p` = NOT bit, `in_n` = bit, latch `out` = NOT bit: its power-up state 'high'
means 'bit off') + `hv_inv_1` on `vdd_5v0` for the true output (038cc26a). Sheets: 48 instances, MISMATCHES 0.
Cells: `std_inv_2` x15, `std_nand2_2` x8, `std_nor2_2` x7, `level_shift_5v` x8, `hv_inv_1` x10, `xgate` x10.
Why not the PDK's `lvlshift_up` (l1-logic-macros e67fee0): it powers up 'low', but as a floating latch node at
0.36 .. 0.77 V; the inverted `level_shift_5v` gives a driven full-rail 'off' in the schematic. `lvlshift_up` is smaller
(5.54 x 12.91 vs 9.75 x 16.30 um). **Caveat (g2-output-pad, extracted pad):** a drawn `level_shift_5v`'s power-up state
is set by layout parasitics (6/20 corners wrong, 14/20 cross-conducting at mid-supply), so the schematic's 'off at
power-up' below is not a guarantee for the layout.

| Check (3.3 V typical) | Output | Result |
| --- | --- | --- |
| 12 modes, vs the `ls_up_fs` version | `results/ctrl_compare/lsv_3.3.txt` / `.json` (`G2_JOBS=4 G2_TIMEOUT=3000 python3 slot_modes.py 3.3 typical ...`) | functional values identical (2 mV); vdd_5v0 0.44 .. 0.55 uA lower (no shifter static current): 43.74 uA |
| vdd_5v0 power-up, vdd_3v3 off, enable high (`v3_off_en1`, schematic) | same | every bit off: cores off, switches open, vdd_5v0 0.00 uA, buses 1 mV |
| **vdd_3v3 removed at 60 us while enabled, default mode (`v3_drop_def`)** | same | **the latches hold 'on'**: OA / bandgap / distribution / replica stay on, vdd_5v0 34.0 uA; vcm 1.104 V and vref 0.591 V stay driven onto the pads' vcm / vref nets (`rc` switch closed); pads off (en_3v3 = 0, iref 0) |
| **same in mon mode (`v3_drop_mon`)** | same | as above, and **the bus switches stay closed: analog_bus0 / 1 driven at 1.103 V** (through the 50 kOhm resistors) while the slot is meant to be off |

5.5 V typical (`results/ctrl_compare/lsv_5.5.txt`): modes identical to the `ls_up_fs` version within 2 mV, vdd_5v0 46.04 uA
(1.46 .. 1.83 uA lower); power-up with vdd_3v3 off: all off, 0.01 uA; vdd_3v3 removed while enabled: held on, vdd_5v0
36.25 uA, vcm 1.139 V / vref 0.614 V driven, in mon analog_bus0 / 1 at 1.139 V.
3.0 / 5.0 V typical (`lsv_3.0.txt`, `lsv_5.0.txt`): all 14 cases functionally within 2 mV of the `ls_up_fs` version;
vdd_5v0 43.48 / 45.38 uA; power-up with vdd_3v3 off off; vdd_3v3 loss holds on (33.73 / 35.60 uA, buses 1.098 / 1.130 V
in mon).

**vdd_5v0 power-up with vdd_3v3 off, enable high, 5 corners x 3.3 / 5.5 V x 1 / 100 us ramps**
(`G2_JOBS=4 G2_TIMEOUT=3000 python3 ramp_glitch.py results/ramp_glitch_lsv.json` -> `results/ramp_glitch_lsv.txt`): 18 of 20
end off (vdd_5v0 1.4 .. 125 nA, all slot nets <= 1.2 mV). **Two 1 us ramps do not:** typical 3.3 V ends with vdd_5v0
**1.08 mA**: all 8 latches have `S1_N` at 1.50 .. 1.51 V (mid-supply, `net1` 3.30 V) and the next inverter cross-conducts
(probe deck `results/ramp_glitch_lsv_typ33_probe.spice`); **ff 5.5 V comes up on**: vcm / outp / analog_bus0 at 1.148 V,
vdd_5v0 2.6 mA. Reason: with vdd_3v3 off the latch's low node has no pull-down at all (both inputs 0), so its level is
whatever the ramp's capacitive coupling left. The schematic's 'off at power-up' is therefore not reliable either, in
agreement with g2-output-pad's extracted result. A keeper on that node is what defines it (table below: off at
power-up and after 3.3 V loss in 14/14).

**`en_ctrl` deck** (`run_deck.py .../en_ctrl.yaml --model g2slot -j 4`, `macros/slot_16/verification/acceptance/en_ctrl/results/g2slot/summary.md`):
13 pass / 2 fail (was 12 / 3). Better: vdd_5v0 static of the first block now passes (0.99 nA, was 1.19 uA: no leaker);
delays pass (td_on <= 2.78 ns, td_off <= 3.29 ns). Unchanged fail: vdd_3v3 static 1.16 uA (`hv_inv_1`, case 2, limit
proposed). **New fail: vdd_5v0 static up to 4.12 mA in case 4 (vdd_3v3 off, vdd_5v0 on)**, every corner at -40 C
(63 uA .. 4.1 mA) and sf at 125 C (165 uA) (`parameters/pvt_params.md`). This is a DC solution: with vdd_3v3 off the
latch's low node is held only by leakage, so its steady state is where the off-leakages balance; at -40 C that is
near mid-supply and the next inverter cross-conducts. So without a keeper, a slot left with vdd_3v3 off and vdd_5v0
on can drift into mA-level cross-conduction even if it powered up 'off'. The keeper defines that node.

Single cell (`scripts/g2slot/keeper_cost.py N`, 7 corner / temperature points x vdd_5v0 3.0 / 5.5 V):

| keeper on the 'off' node | static I(vdd_5v0) per **on** bit | vdd_3v3 lost while on | power-up, vdd_3v3 off | file |
| --- | --- | --- | --- | --- |
| none | 0.1 .. 7.9 nA | stays **on** (14/14) | off (14/14, schematic only) | `results/keeper_cost_n0.txt` |
| 1 x pfet_06v0 0.5/50 um (g2-output-pad's) | 0.20 .. 2.23 uA | off within 1 us (14/14) | off (14/14) | `results/keeper_cost_n1.txt` |
| 4 x 0.5/50 um in series | 50 .. 578 nA | off within 2.5 us (14/14) | off (14/14) | `results/keeper_cost_n4.txt` |

With enable high 4 of the 8 bits are on (en, oa or bs, ld or lx, rc; 5 in mon), so the slot pays 4 x that: 0.8 .. 8.9 uA
(N = 1) or 0.2 .. 2.3 uA (N = 4). The keeper fights the latch's 'on' state, so its cost is of the same kind as
`ls_up_fs`'s leaker (0.58 uA per on bit at ff -40 C 5.5 V, N = 4 equals it). A keeper modifies the infrastructure cell
(owner decision pending); not added. Without it, an operating rule (not simulated for the power-up order): **switch on:
enable = 0, slot vdd_3v3 (register 0x51 bit 2) before vdd_5v0 (bit 1), so the latch inputs are defined when vdd_5v0
rises; switch off: enable = 0 first, then vdd_5v0 before vdd_3v3**. With enable = 0 every latch holds 'off'. The rule
does not cover the bits' order at chip reset (harness document) or a software fault; the keeper does.

**Decided (owner, 2026-12-03 11:35 UTC): no keepers on `s16_ls5`. The operating rule is the protection.** The keeper item
is closed. (A "vdd_5v0 on whenever the ring is up" rule, owner 13:42, was dropped again at about 14:10 UTC: h-harness found
in the RTL that register 0x51's power bits reach only the slot selected in 0x50 and reset to off, so it cannot be met.)
- **Switch on:** `enable` = 0; slot `vdd_3v3` on (register 0x51 bit 2) **before** slot `vdd_5v0` (bit 1); then `enable` = 1.
- **Switch off:** `enable` = 0 first; then `vdd_5v0` off **before** `vdd_3v3`.
- **Why it is required:** with `vdd_3v3` off and `vdd_5v0` on the `level_shift_5v` latches have no driven input. After a
  `vdd_3v3` loss while enabled they hold 'on' (`v3_drop_def` / `v3_drop_mon`: slot stays on, 34 uA, `vcm` / `vref` driven
  onto the pads' nets, in `mon` also `analog_bus0` / `1` at about 1.1 V); held by leakage only they drift to
  cross-conduction, **up to 4.1 mA from `vdd_5v0` at -40 C** (`en_ctrl` case 4: 63 uA .. 4.1 mA over the corners at -40 C,
  165 uA sf 125 C); and 2 of 20 in-slot `vdd_5v0` ramps came up wrong (`ramp_glitch_lsv`). The cell alone (l1-logic-macros,
  `macros/glue/level_shift_5v/testbenches/spice/results/level_shift_5v_failsafe.md`, merged at 0678f878) powers up **high
  in 30 / 30** runs with the slot's 3.3 V off; in `s16_ls5` the shifter is wired inverted (latch `out` = NOT bit), so 'high'
  is the **'bit off'** state: favourable, and not by itself the reason for the rule.
- **Harness facts and firmware requirements:** see `docs/OPERATING_LIMITS.md` section 1.1 on `migration` (h-harness,
  019060b5, merged; RTL line references there). In short: 0x51's power bits act only on the slot selected in 0x50 and
  reset to off; firmware powers slot 16 up in two writes (bit 2, then bit 1) and powers it down in the reverse order
  before changing 0x50. They are not restated here.
- **Not covered:** a reset or software fault that drops `vdd_3v3` while `vdd_5v0` stays on; then the states above apply.
- The sheet notes on `s16_ls5` / `s16_ctrl` that call the keeper an open decision are left as they are (no sheet change,
  coordinator); this section is the decided state.
Simulation note: inside the slot each deck now needs about 37 Newton iterations per time point (chatter on the latch's
internal node), 9 min per case instead of seconds; the cell alone converges normally.

## 9. Drawn xschem sheets (owner's request 2026-12-02 18:45)

Hierarchy and layout follow the IHP sheets (tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single, claude/c4-replica-bias); devices,
sizes and connections come from the gf180 netlists. Every sheet is netlisted back with xschem and compared device by device
(`python3 scripts/g2slot/check_sheets.py` -> `results/sheet_check_drawn.txt`: 12 sheets, TOTAL MISMATCHES 0; the compare
was mutation-tested). Renders: `render/<cell>.png` next to each sheet (`scripts/g2slot/render_sheet.sh`). Block symbols in the
IHP style (outline, pin stubs; `make_syms.py`). These are starting points for manual edits.

| sheet | how | notes |
| --- | --- | --- |
| `macros/oa_core_pd/schematic/xschem/oa_core_pd.sch` | IHP sheet ported (`port_sheets.py`) | no output leg, start-up 2 x 0.5/50, no dummies |
| `macros/bg_core_pd/schematic/xschem/bg_core_pd.sch` | IHP sheet ported | resistor strings as vector instances with bus labels (as IHP); PB / PBC rewired as self-biased cascode with RC[0:8] |
| `macros/bias_dist_pd/schematic/xschem/bias_dist_pd.sch` | new, IHP style | IHP's bias_dist_pd is another circuit |
| `macros/pad_ref_rb/schematic/xschem/{pad_ref_rb,bias_tree_rb,vcm_rb,vref_s2d_rb,bypass_rb}.sch` | IHP sheets ported (bypass_rb redrawn) | vcm_rb: IHP OTA kept, RVCM serpentine in place of the IHP replica stage |
| `macros/s16_ctrl/schematic/xschem/{s16_ls5,s16_mode,s16_ctrl}.sch` | `draw_logic.py` (columns, neighbour nets wired, long nets labelled) | keeper noted on s16_ls5 / s16_ctrl as an open owner decision (decided 2026-12-03: no keeper, operating rule; section 8) |
| `macros/slot_16/schematic/xschem/slot_16.sch` | `draw_logic.py` | block structure as IHP slot_7 |

## 10. Project top sheet and testbenches (coordinator 2026-12-02 ~19:15)

- **Top sheet** `schematic/xschem/gf180_cm_ip__single2diff2single.sch` / `.sym`: `slot_16`, with `gf180mcu_IOPadSingle2Diff` on
  `s16_an[0]` and `gf180mcu_IOPadDiff2Single` on `s16_an[1]`; the slot wrapper's pins are the top-level pins. Source netlist:
  `netlist/source/gf180_cm_ip__single2diff2single.spice`. Top-level check: 0 mismatches (`check_sheets.py`, 13 sheets). Render:
  `schematic/xschem/render/`. The pad symbols are from `migration`; they are identical to the heads of the pad branches
  (S2D 57651a3e, D2S d3fac75e).
- **Testbenches** `testbenches/xschem/gf180_cm_ip__single2diff2single_tb_{tran,mode,powerup}.sch` on the top symbol. The IHP
  repository has a single `_tb_tran`; `_mode` and `_powerup` were added. They are drawn with wires in the testbench style (`tb_sheets.py`).
  Each is netlisted back and checked instance by instance (0 mismatches) and simulated from its xschem netlist (a few seconds
  each). Commands and numbers: `results/testbenches.txt`. Renders: `testbenches/xschem/render/`.
- **Pad name clashes (found here, fixed by g2-output-pad, merged from `migration`):** `unit_r2.sym` was in both pads, and
  `gf180_cm_io__asig_out.sym` was in `macros/gf180_cm_io` and in the output pad. Both clashes mis-wired the output pad in the
  combined hierarchy. Now the output pad has `d2s_unit_r2` and uses the owner's pad-cell symbol. The top netlists with 34
  subckts, no duplicates and nothing missing, and both pads in it are identical to each pad netlisted alone. The merged input
  pad symbol moved its pins, so the top sheet was redrawn (0 mismatches).
- **Final numbers, from the sheet netlists:**
  - Round trip: gain 0.997, offset -0.35 mV.
  - Mode: out - vcm is +0.099 / +0.099 / -0.099 / +0.086 V in default / mon / swap / bg_select (buses 1.204 / 1.006 V in mon);
    disabled draws 0.20 uA.
  - Power-up: 0.014 uA with vdd_3v3 off (peak 0.91 uA); 43.75 uA when on; latches hold at 38.87 uA after the 3.3 V drop.
- **Simulation settings:** mode uses 1 us bit edges (1 ns edges stop the transient in the input pad's ESD diode). Power-up runs
  at reltol 3e-3 (the default crawls for more than 25 min at the enable after the 3.3 V ramp).
- `macros/slot_16` xschemrc now sets `env(PDK)` / `PDK_ROOT` defaults and keeps the caller's library-path proc, so the
  standard-cell symbols inside the glue gates resolve when the rc is used alone, too.

## 11. Layout dummies on the sheets (owner decision 4, 2026-12-03)

Lists: `S16_CORE_PARTITION.md` section 4 (`claude/l2-slot` @ e8299413) and, as the coordinator added, l2-slot's
`BACKANNOTATION.md` (resistor stripes) and l1-nmos-arrays' rebuilt `bg_npair_slot`. Goal: each cell's LVS reference
is the sheet alone. Gate-line end dummies take the gate net (owner); PMOS rules from l1-pmos-arrays via the
coordinator (continuous gate bar). Added by `scripts/g2slot/add_dummies.py` to each sheet as it was (a dashed frame
"[D] layout dummies" in free space, nothing else redrawn) and to the source netlist. Sheet vs source 0 mismatches
each; xschem netlists before / after in `results/dummies/` (`netlist_diff.txt`; the NMOS fix of the existing sheet dummies in `nmosfix_netlist_diff.txt`).

| sheet | dummies | connection | source |
| --- | --- | --- | --- |
| `oa_core_pd` | DMPL, DMPR pfet W 4 L 4 nf 4 (mirror end dummies) | D = S = B = vdd, G = vpg | `pmos_oa_core_mirror` XDEL / XDER (claude/l1-pmos-arrays c33b0ab6) |
| `oa_core_pd` | DP0 pfet W 4 L 4 nf 1 (P0's partner finger) | D = G = S = vpg, B = vdd | `pmos_oa_core_mirror` XDP0_c1 |
| `oa_core_pd` | DN nfet W 9.99 L 2 nf 6 (the cell's end fingers, merged) | D = S = B = vss, G = vnc | `oa_npair_slot` XM2 (claude/l1-nmos-arrays 89ed17e7) |
| `oa_core_pd` | DT nfet W 2 L 17.5 nf 2 | D = S = B = vss, G = vbr | `oa_triode_slot` XM2 (89ed17e7) |
| `vcm_rb` | MDM (was MDM[1:0], 2 x W 2 nf 1) nfet W 3 L 6 nf 2 | D = S = B = vss, G = bd | `nmirror_bd_slot` XM2 (89ed17e7) |
| `bias_tree_rb` | MDTN6 / MDTN7 nf 1 -> nf 2 (W 2 / 2.4 unchanged) | D = S = B = vss, G = ni | `nmirror_tree_rb` XM2 (W 4.4 nf 4; claude/l1-nmos-arrays 6a567e6a) |
| `bias_dist_pd` | DPOL, DPOR pfet W 4 L 4 nf 4 | D = S = B = vdd, G = vpg_oa | `pmos_dist_oa_mirror` XDEL / XDER (c33b0ab6) |
| `bias_dist_pd` | DPBL, DPBR pfet W 4 L 4 nf 4 | D = S = B = vdd, G = vpg_bg | `pmos_dist_bg_mirror` XDEL / XDER (c33b0ab6) |
| `bg_core_pd` | DPL, DPR pfet W 4 L 4 nf 4 | D = S = B = vdd, G = vpg | `pmos_bg_mirror` XDEL / XDER (c33b0ab6) |
| `bg_core_pd` | DNP nfet W 10 L 10 nf 2 (NA / NB pair end fingers) | D = S = B = vss, G = g | `bg_npair_slot` XM2 (claude/l1-nmos-arrays 89ed17e7) |
| `bg_core_pd` | DR0..3 ppolyf_u_1k_6p0 1 x 7.90 um (bg_res dummy stripes) | all terminals vss | `bg_res` (4 stripes on sub) |
| `vcm_rb` | DRV0..3 ppolyf_u_1k_6p0 1 x 7.90 um (l2s_rvcm dummy stripes) | all terminals vss | `l2s_rvcm` (4 stripes on sub) |

Not added: the F row ends of `vref_s2d_rb` (DFLD; removed by the owner). The PMOS dummies are copied from
l1-pmos-arrays' committed netlists (c33b0ab6): each mirror has exactly two end dummies W 4 L 4 nf 4 (1 um fingers).
Testbenches after the change: round trip gain 0.997; mode and power-up windows within 0.5 mV / 0.01 uA of before.
P8C is unchanged: the coordinator withdrew the 5 x 1.6 um remark; P8C is l2-slot's single transistor `l2s_p_w8l1nf2`
(W 8 L 1 nf 2), as on the sheet.

## 12. s2d_slot in slot_16: the input pad split (coordinator 2026-12-03, "go for s2d_slot in slot_16")

- **Merge:** `claude/g2-input-pad` @ 98cbd21c (merge commit 9755f0bf). None of g2-input-pad's files were edited.
- **Net plan (coordinator):** `XS2D` (`s2d_slot`) in `slot_16` on `vdd_5v0` / `vss_5v0`; `iref` = the `bias_dist_pd` leg `iout1`
  that fed the pad (internal net `s2d_iref`, no new leg); `en_3v3` / `en_3v3_b` / `vcm` = the slot's nets; `outp` / `outn` =
  `s16_an_0_outp` / `_outn` (`s16_ctrl` keeps them); new slot pins `s16_an_0_vbp`, `s16_an_0_x`, `s16_an_0_y`. The input pad's
  7 pins are now `outn outp vref vbp vcm x y`; `s16_an_0_iref`, `s16_an_0_en_3v3`, `s16_an_0_en_3v3_b` are gone (with the joins
  `Vse0` / `Vseb0`). D2S pins and `vref_s2d_rb` / `pad_ref_rb` are unchanged. Interface: `INTERFACE.md` section 2.
- **Changed:** `macros/slot_16/netlist/source/slot_16.spice`, `netlist/source/gf180_cm_ip__single2diff2single.spice`,
  `slot_16.sym` (`make_syms.py`), the `slot_16` and top sheets (`draw_logic.py`; on the top sheet the pad part's core-edge nets
  are on labels, because its pins are on the right of its symbol), `macros/slot_16/schematic/xschem/xschemrc` (adds the input
  pad's sheet directory; no symbol name clashes), probe names in `tb_sheets.py` (`en_3v3` is read on `s16_an_1_en_3v3`).
- **Identity proof** (`scripts/g2slot/check_slot_split.py`, the method of g2-input-pad's `check_split.py`, imported, not
  edited): old top + old `slot_16` + unsplit pad (`netlist/source/unsplit/`) against new top + new `slot_16` + pad part +
  `s2d_slot`, both flattened to primitives, devices mapped by `check_split.ref_path`, 0 V joins merged.
  `python3 -I scripts/g2slot/check_slot_split.py docs/migration/g2-slot/results/split/gf180_cm_ip__single2diff2single_before_split.spice docs/migration/g2-slot/results/split/slot_16_before_split.spice`
  -> **PASS: 362 devices, 274 nets, 0 mismatches**; the one declared difference, the supply move (`s2d_slot` on `vdd_5v0` /
  `vss_5v0` instead of the ring), is applied to and counted on 49 devices. Negative test (x / y swapped at `XS2D`): FAIL, 8
  mismatches, exit 1. Logs: `results/split/`. The drawn sheets follow from their sources: `check_sheets.py` (0 mismatches, all
  sheets incl. `slot_16` and the top) and g2-input-pad's `check_split.py --sheet` (s2d_sys sheet: 89 devices, 0 mismatches). The
  top sheet netlists with 33 subckts, no duplicates, nothing missing.
- **Testbenches with the new top** (`python3 scripts/g2slot/tb_sheets.py tran mode powerup`, `results/testbenches.txt`): every
  signal number as before (gain 0.997, offset -0.36 mV, mode windows within 0.3 mV); `I(vdd_5v0)` 43.75 -> 98.2 uA because the
  S2D core now draws from the slot's 5 V. **Total slot 5 V + ring current unchanged: 434.021 uA vs 434.022 uA before**
  (`results/split/ring_check.txt`, old tree = fd5d2c48).
- **Power-up** (`results/testbenches.txt`): off with `vdd_3v3` off 0.033 uA (0.014 before); on 98.20 uA; after the 3.3 V drop
  38.89 uA (38.87; the S2D core goes off with `en_3v3`). Peak during the `vdd_5v0` ramp 8.48 uA (0.91 before): charging
  current, 23 pC (about 7 pF now on `vdd_5v0`). The deck now runs **without KLU**: with KLU it stopped at 6.6 us in the ramp
  ("timestep too small") and the full run did not finish in 30 min; without, 6 s.
- **New state to note (INTERFACE N6):** with the slot's 5 V off and the ring up, `vbp` is undriven (0 V), so the pad part's
  tails are on; `x` / `y` see only NMOS in the slot and rise to the ring: 1.8 nA ring current (2.1 nA before), no device above 5.5 V.
- **Out of date (coordinator: g1-test-decks updates them, not g2-slot):** the behavioural-pad slot decks (`slot_modes.py`,
  `pads_behavioural` `s2d_beh`) still model the old input pad pins (`iref`, `en_3v3`, `en_3v3_b`; no `vbp` / `x` / `y`).
- Status: 0c4561a9 and e6ac9bcf accepted by the coordinator (rerun). Merge into `migration` waits for g1-test-decks' deck DUT
  switch (same hold as g2-input-pad's split).

## 13. Primitive frames [P] from l2-slot's list (coordinator 2026-12-03 04:24 / 05:26)

l2-slot's list `claude/l2-slot` 7c94103e (`docs/migration/l2-slot/frames/<sheet>.frames`, `frames.json`; made on the sheets of
fd5d2c48; supersedes 56ed83e6), accepted by the coordinator, is drawn on 8 sheets by `scripts/g2slot/draw_frames.py` (reads
l2-slot's files from git, edits none of them): 74 rectangles (`P` layer 10, dash 6, text `[P] cell (k/n)` at 0.25), appended to
each sheet, nothing else changed. Log: `results/frames.txt`.
- Per frame the script finds the instances it enclosed on the fd5d2c48 sheet and requires the same set inside it on the
  current sheet. 7 sheets are unchanged since fd5d2c48: their lines are l2-slot's, verbatim. On `slot_16` (redrawn for
  `s2d_slot`) two frames move with their instances: `l2s_do` by (560, 30) (XDO0..11), `l2s_rbus` by (560, -210) (XRB0..3);
  `l2s_pd` (XPDV, XPDR) stays. 0 errors.
- Each sheet netlisted with xschem before and after: identical (8 of 8). `check_sheets.py`: TOTAL MISMATCHES 0. The script is
  idempotent (it removes its own [P] frames before appending). Renders: `render/<cell>.png` next to each sheet.
- Edge crossings with frames already on the sheets (reported to l2-slot; not changed): small-device [P] rectangles over the
  slightly smaller function frames `[E] enable` (oa_core_pd XSVPG, XSKS; bg_core_pd two), the `[L] legs` frame of bias_dist_pd
  (three `l2s_p_w4l1`), bias_tree_rb (`nmirror_tree_rb (1/2)`, `pmos_tree_mirror` over the dummy area `[3]`), vcm_rb
  (`pmos_vcm_tail` over `[DM] layout dummies`), vref_s2d_rb (`[1]`, `[2] disable`). Text: on oa_core_pd the `[P]` titles of XSVPG
  and XSKS overlap the `[E] enable` titles, and the cascode row's `[P]` titles sit on the lower edge of
  `pmos_oa_core_mirror (1/2)`.
- **l2s_rbus dummies (coordinator 05:45, owner decision 4):** `XRR0`, `XRR1`, `XRR6`, `XRR7` added to `slot_16` (source netlist and
  sheet, in stripe order RR0 RR1 | RB0..3 | RR6 RR7 in the RB column), `ppolyf_u_1k_6p0` W 1 L 50 um, every terminal on
  `vss_5v0` (= `sub` of l2-slot's reference `claude/l2-slot` a6b25a33 `macros/slot_16/cells/l2s_rbus/netlist/l2s_rbus.spice`).
  `check_sheets` 0 mismatches; tran / mode results identical to the last digit; `check_slot_split.py` PASS (362 / 274 / 0) with
  the four listed as later additions (checked: all terminals on `vss_5v0`; not compared). The `[P] l2s_rbus` frame of
  7c94103e still holds RB0..3 only (moved with them by (560, 30)); **l2-slot asked for a new rectangle** enclosing RR0..RR7:
  x 3117.5 .. 3187.5, y -202.5 .. 742.5 on the current sheet (`Vsr0` at y -270 stays outside).
- **Frame list 0ac80fac** (l2-slot's rerun of 7c94103e on 6d458b1e): `[P] l2s_rbus` now encloses RR0 RR1 RB0..3 RR6 RR7
  (x 3117.5 .. 3187.5, y -202.5 .. 742.5); the other frames are unchanged. `draw_frames.py` now reads 0ac80fac: 74 frames, 0 errors,
  netlists identical, nothing moved; `check_sheets` 0 mismatches.

## 14. d2s_slot in slot_16: the output pad split, option (c) (coordinator's go 2026-12-03 14:10)

- **What:** `XD2S` (`d2s_slot`, g2-output-pad; `migration` 7b459279, `XPDH` at L 30 since 446c6090) in `slot_16` on
  `vdd_5v0` / `vss_5v0` / `vdd_3v3`. Inputs: `d2s_vinp` / `d2s_vinn` (switch-matrix outputs, before the split the pad
  pins `s16_an_1_vinp` / `_vinn`), `vref` = `vcm`, `iref` = `d2s_iref` (`bias_dist_pd` leg `iout2`), `en_3v3` /
  `en_3v3_b`. Slot pins `s16_an_1_{en_hvd,vfb,vabp,a,vcn2,b,vabn}` (l2-slot `p3slot.py` `PAD1_NETS` c) replace
  `s16_an_1_{vinp,vinn,vref,iref,en_3v3,en_3v3_b}`; the joins `Vse1` / `Vseb1` / `Vsv1` are gone. Project top: `XP1` is the
  12-pin pad part. `slot_16`'s xschemrc puts the output pad's sheet folder before the glue paths (two `std_inv_2.sym`
  with different pin positions).
- **Identity proof** (`scripts/g2slot/check_slot_split_d2s.py`, imports g2-output-pad's `check_split.py` read / flatten /
  MAP / ADDED / IDENT, unedited): **PASS 466 devices, 331 nets, 0 mismatches**; declared: its five ADDED pad-part devices,
  its two identifications (`ag` = `a`, `en_bdp` = `en_bd`), the supply move of `d2s_slot` (`vdd_5v0`->`vdd5v0` 51,
  `vss_5v0`->`vss5v0` 69, `vdd_3v3`->`vddd` 2). Negative test (`a` / `b` swapped at `XD2S`): FAIL 4.
- **Sheet-level check** (`scripts/g2slot/check_d2s_sheet.py`): `d2s_slot`'s five subcircuits netlist identically from the
  `slot_16` sheet, the project top and the top testbench as from the pad's own sheet; with the glue folder first (negative
  test) `XI1` / `XI2` lose all connections (`net1` .. `net8`): FAIL.
- `check_sheets.py` 0 mismatches; frames 74 / 0 errors (`l2s_rbus` moved with its 8 instances); crossings 0; the input-split
  proof still PASS (362 / 274 / 0) against the state before this split (`check_slot_split.py`, arguments 3-4).
- **Top testbenches** (`tb_sheets.py tran mode powerup`, `results/split_d2s/tb_sheets.txt`, on the merged tree): every
  signal number as before (gain 0.997001, offset -0.353 mV; mode windows within 0.05 mV); `I(vdd_5v0)` 98.2 -> 184.1 uA
  (`d2s_slot` now draws from the slot's 5 V; +0.82 uA of that from `XPDH` at L 30). Power-up: 0.033 uA with `vdd_3v3` off,
  peak 8.59 uA. **New: after the `vdd_3v3` drop `I(vdd_5v0)` is 124.8 uA (38.9 before) and the output pad stays enabled,
  driving `s16_an_1` to 1.103 V (= `vcm`)**: `d2s_slot`'s own level shifter now has its input inverters `XI1` / `XI2` on the
  slot's `vdd_3v3` (before: the pad's always-on `VDD`), so its latch holds 'on' like `s16_ls5`. The sequencing rule
  (section 8) excludes that state; the coordinator takes it into the owner report.
- **Slot benches** (real pad part instead of `d2s_beh`; on the merged tree: `XPS` w 40u nf 5, `XPDH` L 30):
  - **The slot decks now run without KLU.** With KLU they crawled after the output stage's enable delay (about 30 us: one
    `slot_modes` deck > 3000 s, run lost); without it the 14 cases take 23 s with the same values.
  - `slot_modes` 3.3 V typical (`results/split_d2s/slot_modes_3v3_d2s.txt`): 14 / 14; signals as before; `I5` 184.09 uA,
    `I3` 1.26 uA (`d2s_slot`'s `XI1` / `XI2` on `vdd_3v3`); `v3_drop_*`: output pad stays on (`pad_out` - `vcm` 0.000 V),
    `I5` 124.79 uA.
  - Output pad core-edge levels at 3.0 / 3.3 / 5.0 / 5.5 V: INTERFACE.md section 2 (`results/split_d2s/d2s_edge_levels.txt`).
  - `crit3` (`results/split_d2s/crit3_d2s.txt`, 76 decks, 51 s): slot unpowered, a new net forced to 5.5 V through 1 kOhm:
    `vabn` 0.84 mA, `a` 0.47 mA, `en_hvd` 0.33 mA, `vcn2` 0.23 mA into the dead `vdd_5v0` (PMOS drains of the bias
    tree, `XPCR`, `en_delay`); `vfb`, `vabp`, `b` about 0. In the circuit the pad part holds these nets with the slot off
    (`en_hvd` pulled down, `vabn` clamped low by `XSABN`, `vabp` high by `XSABP` onto NMOS only, `a` isolated by `XPS`), so
    the currents need a fault. Powered: forcing `en_hvd` to -0.5 V draws 0.33 mA (I5 526 uA).
  - `devv` default, 5.5 V ff -40 C (`results/split_d2s/devv_5v5_ff_m40_d2s.txt`): 644 devices, 0 without node data, worst
    5.50 V (the ring). devv now uses `rshunt` 1e9: `s2d_en`'s keeper midpoint `kpm` (two series 25 um NMOS without junction
    areas) is held by gmin only and drifted to 139 V without KLU; reported to g2-input-pad's owner via the coordinator.

## 15. Task V row 6: slot references and supply currents, CACE deck (owner 4 Dec, `docs/launch/V_gaps_TASK.md`)

**Representative subset, owner 4 Dec** ("Hold off on the full deck, choose representative subsets (a few dozen, not
6000+)"): 39 cases, the same on schematic and rcx. The list and the reason for each case are in
`macros/slot_16/verification/cace/README.md`. No full-grid results exist.

- **Deck:** `macros/slot_16/verification/cace/slot_16.yaml`, one drawn testbench sheet `templates/slot_16_tb_modes.sch`.
  - The sheet has slot_16, the input and output pad parts as loads on the core-edge pins, supplies, enable / dig_in,
    and the bus loads and drives. Sources sit in one row on one GND bus.
  - The generator is `scripts/g2slot/cace_slot16.py`. Its `--check` mode regenerates the files and compares them. It also
    netlists the sheet as CACE does and checks all 66 pins of x1 / XP0 / XP1 and the 26 sources / resistors by name.
    Negative test: the first draft's overlap (bus drives on their resistors) FAILs.
  - The table and the view comparison come from `scripts/g2slot/cace_slot16_table.py`.
- **Analysis:** DC operating point.
  - The power-up transient stalls at about 20 µs (`cap_nmos_06v0_b`).
  - At typical / 27 °C / 5.0 V the operating point equals the slot_modes transient within 0.1 mV / 0.07 µA.
  - Start-up and the en_ctrl transients are not covered (the cap_nmos_06v0_b stall). For a later run: l2-output-pad's
    charge-form model `cap_nmos_06v0_bq.spice` (claude/l2-output-pad f9467aae).
- **Limits:** from SPEC only.
  - pad_ref_rb vcm / vref bands in modes 0 / 1.
  - en_ctrl static current on vdd_3v3, slot disabled: 240 nA while vdd_3v3 ≤ vdd_5v0, 2 µA while vdd_3v3 > vdd_5v0
    (owner 4 Dec).
  - Everything else is reported without a limit.
- **Rerun** (from `macros/slot_16/verification/cace/`):
  - `cace slot_16.yaml -s schematic -j 4 --no-plot`
  - `touch netlist/rcx/slot_16.spice && cace slot_16.yaml -s rcx -j 4 --no-plot`
  - Then `scripts/g2slot/cace_slot16_table.py <RUN> <view> results/<view>`.

| Deck | View | Cases | Pass / fail / not run | Worst case (conditions) |
| --- | --- | ---: | --- | --- |
| slot_16 | schematic | 39 | 39 / 0 / 0 | vcm 1.0882 V (ss/ss 125 °C 3.0/3.0 V, bandgap; band 1.03..1.15); vref 0.4198 V (ff/ss −40 °C 3.0 V, bandgap; band 0.10..1.15) and 0.9577 V (ss/ff 125 °C 5.5 V; band ..1.28); I(vdd_3v3) disabled 65.8 nA (ff/ff 125 °C 3.6 V; limit 240 nA / 2 µA) |
| slot_16 | rcx (delivered slot_16, l2-slot 1cb9d2af, GDS md5 05e0f3ab…) | 39 | 39 / 0 / 0 | vcm 1.087 V; vref 0.4207 / 0.9588 V; I(vdd_3v3) disabled 66.5 nA (same cases); rcx − schematic ≤ 3.4 mV vcm, 2.5 mV vref, 3.8 µA I(vdd_5v0) |

- **Supply currents, reported without a limit:**
  - enabled: I(vdd_5v0) 145..273 µA; I(vdd_3v3) 0.57..2.65 µA;
  - disabled: I(vdd_5v0) ≤ 0.105 µA.
- **Mixed MOS × R corners:** they widen vref to 0.420..0.958 V. The resistor-tied corners gave 0.461..0.852 V. vcm is
  unchanged.
- **Results:** `macros/slot_16/verification/cace/results/` (`README.md`, per view `cases.md` / `cases.csv` /
  `cace_summary.md` / console output `cace_console.txt`, `compare_schematic_rcx.md`).

## 16. Replica re-sync and bypass-capacitor macro (owner 13 Dec, via the coordinator)

Base: origin/migration merged into claude/g2-slot (d612a14b). Pad sizes from claude/g2-input-pad 3510adf9 (DEVICES v6,
floor redesign v8; not yet on migration).

- **"Update the replica":** pad_ref_rb copies the pad.
  - F = 4 x CX = nfet_06v0 30u/3u nf 2 m 4 (was 40u/2u). A single 120u device has no model bin.
  - BNC = 1u/6u (was 1u/15u).
  - The pad's new BNK / bnx has no counterpart: the replica has no BN and no fold sinks, vbnc comes from BNC alone,
    and BNK's gate draws no current.
  - The sinks' doubled W does not enter the replica.
- **"Split off the bypass capacitors":** new macro `macros/bypass_cap` (sheet, symbol, source netlist, README).
  - `.subckt bypass_cap c vss area=576`: one cap_nmos_06v0_b, given by gate area in um2. The layout chooses shape and
    split and back-annotates.
  - slot_16 instantiates it on vcm_rb (XCBM, 576 um2) and vref_rb (XCBR, 1296 um2), to vss_5v0.
  - bypass_rb is removed from pad_ref_rb. CB stays in vcm_rb (the OTA's compensation).
  - slot_16's xschemrc adds the macro path. slot_modes.py and devv.py include the macro netlist.
- **Sheets:** `scripts/g2slot/check_sheets.py` 0 mismatches over 13 sheets (bypass_cap added, bypass_rb dropped). The
  slot_16 sheet places both caps in a free area below the replica (render checked).
- **Verification:** `scripts/g2slot/rb_v6.py`, results `macros/pad_ref_rb/verification/v6/README.md`. MOS x R
  independent, 180 runs per reference.

| Check | Limit | OA | Bandgap |
| --- | --- | --- | --- |
| vref | 0.47 .. 0.81 V (g2-input-pad window band at vcm 1.12 V) | 0.312 .. 0.523 V, **FAIL** at -40 / 27 C (120 / 180) | 0.283 .. 0.612 V, **FAIL** (127 / 180) |
| vcm | SPEC 1.03 .. 1.25 (1.15 at 3.0 V) | 1.088 .. 1.149 V, pass | 1.088 .. 1.150 V, pass |
| replica current | SPEC 35 uA typical / 46 uA max | 11.2 / 13.8 uA, pass | 12.0 / 16.3 uA, pass |
| start-up | none | <= 1.28 us after a 1 us ramp (7 corners) | not run |

- **Cause of the vref failure:** BNC's shorter L lowers vbnc by about 0.24 V. That is the pad's intended "lower the
  floor", and the replica's vref follows it as a copy should.
- **Open for the owner / g2-input-pad:** run the pad's window battery at vref 0.28 .. 0.47 V, or make the replica sit
  higher than the copy. No design change was made beyond the copy.
- At slot level (slot_modes default, typical, 5.0 V; behavioural input pad) vref is 0.399 V and the round trip still
  closes.

**Owner decision (13 Dec, via the coordinator), option (b):** the replica keeps BNC 1u/15u. This deliberately differs
from the pad's 1u/6u; the replica header and `macros/pad_ref_rb/README.md` say so. XF stays 30u/3u nf 2 m 4. No other
change. Rerun of check_sheets (0 mismatches) and rb_v6 (`macros/pad_ref_rb/verification/v6/README.md`):

| Check | OA | Bandgap |
| --- | --- | --- |
| vref vs 0.47 .. 0.81 V | 0.492 .. 0.841 V: 144 / 180 pass; 36 above 0.81 V at 125 C | 0.443 .. 0.994 V: 141 / 180 pass; 31 above 0.81 V at 125 C, 8 below 0.47 V at -40 C |
| vcm, replica current | pass (<= 13.7 uA) | pass (<= 16.2 uA) |
| start-up | <= 1.28 us | not run |
