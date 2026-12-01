# g2-slot: summary

Repository `tatzelbrumm/gf180_cm_ip__single2diff2single`, branch `claude/g2-slot`. Task `docs/launch/G2_slot_TASK.md`
(branch `migration`). State of 2026-12-01 18:00 UTC. Every number names its output file in
`docs/migration/g2-slot/results/` (on this branch) and the command that wrote it (section 6). Schematic level only;
no layout, no CACE (the decks of `g1-test-decks` are not on `migration` yet).

## 0. Departures and assumptions (read first)

1. **Shared unit cell: not departed from.** The replica bias uses the input pad's unit devices as published in
   `docs/migration/g2-input-pad/DEVICES.md` v1 (branch `claude/g2-input-pad`, `e5ac3e4`): pair `pfet_06v0` 20u/1u nf 2,
   tails 20u/4u nf 2. The replica bias contains no unit resistor (as IHP).
2. **Distribution restructured** (function kept): every output is a cascoded leg of the selected core's own PMOS mirror
   (one Oguey-Aebischer leg and one bandgap leg per output, drains joined, PMOS series switch); selection = which core
   is enabled. The IHP structure (NMOS input diode, NMOS -> PMOS remirror) gave 5 % output change from 3.0 to 5.5 V on
   `vdd_5v0`; this one 0.3 to 1.4 % (OA). IHP's spare fourth output dropped for area (**open for the owner**).
3. **Supplies (decided here, `INTERFACE.md`):** all slot analog runs on the slot's `vdd_5v0`, which is the pads' ring
   `DVDD` (chip `vdd5v0`) behind the slot's < 1 Ohm power gate (harness document); logic on `vdd_3v3`. `en_3v3` to the
   pads is made from the 5 V domain, so it is high only with both slot supplies on and `enable` = 1.
4. **Stand-ins until `macros/glue/` exists:** mode decoder behavioural (B-sources, in the one block `s16_mode`);
   switches = harness `analog_switch_small`, level shifters = harness `sw_lvl_shift` (netlists copied with provenance
   into `macros/slot_16/netlist/standins/`), 6 V inverters for `en_3v3`. Pads behavioural
   (`standins/pads_behavioural.spice`, pin lists of `pads.txt`), until the pad netlists are wired in.
5. **Simulation choices:** slot-level decks use `.option rshunt=1e12` (convergence; a 1e10 shunt moved vcm by 160 mV,
   see open problem 2) and linear 2.0 fF/um2 capacitors in place of `cap_nmos_06v0_b` (the nonlinear model stops the
   transient at enable edges; same DC result to 5 digits). Block-level sweeps use the PDK models unchanged.
6. Resistors `ppolyf_u_1k_6p0` (as the pads; electrically identical to `ppolyf_u_1k` in the model).

## 1. The three first criteria

**(1) Headroom at 3.0 V** (`results/dist_corners_oa.txt`, `dist_corners_bg.txt`, `rb_corners_oa.txt`, `slot_modes_3v0_ss.txt`)

| Block | Worst joint corner at 3.0 V | Result |
| --- | --- | --- |
| OA core + legs | ss, -40 C | 4.334 uA at 3.0 V vs 4.396 uA at 5.5 V: -1.4 % (all MOS saturated; before the PMOS resize: 1.74 uA) |
| BG core + legs | all | 3.0 -> 5.5 V change +2.7 .. +3.3 %, no collapse at 3.0 V (ss, -40 C: 4.04 uA, includes res_ss) |
| replica bias | 3.0 V | works at every corner (vcm 1.10 .. 1.32 V, vref 0.48 .. 0.79 V) |
| slot with behavioural pads | ss, 27 C, 3.0 V ring | every mode correct (round trip +0.100 V, swap -0.100 V, feed +0.200 V) |

**(2) Device voltages at 5.5 V** (`results/devv_5v5_ff_m40.txt`, `devv_5v5_ss_125.txt`: all 103 devices of slot_16,
|V_GS|, |V_GD|, |V_DS|, |V_BS|, |V_BD| at the end of a transient; OA selected, BG selected, disabled, slot 3.3 V off)

- No device sees more than the 5.5 V supply on any terminal pair (maximum 5.50 V).
- Full supply across drain-source appears on: the replica's fold replicas CY / F (V_DS 4.4 .. 5.1 V, L 2 um), the
  start-up pull-ups MS1 (L 50 um), the disabled references' and replica's switches. **Changed after this check:**
  every 6 V switch in `oa_core_pd`, `bg_core_pd`, `pad_ref_rb` and the vcm / vref pull-downs of `slot_16` from the
  minimum length (0.6 / 0.7 um) to L = 1 um (e.g. the replica's TGP saw V_GD 5.5 V, V_DS 4.25 V while disabled):
  common rules, "no minimum length where a device can see the full supply".
- The harness's `analog_switch_small` (stand-in) uses `nfet_05v0` L 0.6 um / `pfet_05v0` L 0.5 um across signals of
  up to the ring; that is the harness's own cell (glue library to judge).
- Gate oxide sees up to 5.5 V on the pull-ups' gates (SPG, SVPG: V_GS 5.5 V with V_DS 0): within the 6 V oxide.

**(3) Pad nets driven outside the rails, ring up with the slot unpowered** (`results/crit3.txt`: each of the 13 pad
nets forced through 1 kOhm to -0.5 V or 5.5 V, behavioural pads removed, ring 5.0 V)

| Slot state | Net forced | Current into the slot | Mechanism |
| --- | --- | --- | --- |
| powered | outp, outn, vinp, vinn: -0.5 / +5.5 V | -1.0 / +1.3 uA | switch leakage and the off loads |
| powered | vcm: -0.5 / +5.5 V | -9.2 / +6.2 uA | replica OTA output fights |
| powered | vref: -0.5 V | -0.52 mA | the NMOS follower F sources it (as designed: a follower) |
| powered | iref: +5.5 V | +48 uA | leg drain-to-n-well diode into vdd_5v0 (5.0 V) |
| powered | en_3v3, en_3v3_b: -0.5 / +5.5 V | -0.21 / +0.46 mA | CMOS drivers on vdd_3v3 |
| **unpowered** | outp, outn, vinp, vinn, vcm, vref: +5.5 V | **+4.6 mA** | PMOS drain-to-n-well diodes of the switches (and legs) into the dead vdd_5v0: the net back-powers the slot's 5 V domain through 1 kOhm |
| unpowered | iref, en_3v3, en_3v3_b: +5.5 V | +0.42 .. +0.45 mA | the same diodes into the dead rails |
| unpowered | any net at -0.5 V | <= 7 uA | NMOS junctions |

In normal operation nothing drives these nets above the slot's rails: with the slot unpowered the pads are disabled
(`en_3v3` low) and hold `outp` / `outn` at `vcm` = 0 V. The 4.6 mA case needs a faulty or externally driven pad
output; the pad sessions should state whether their disabled outputs can rise (the pads' own criterion 3).

## 2. Acceptance checks of the task

| # | Check | Command | Output | Result |
| --- | --- | --- | --- | --- |
| 1 | first criteria | section 1, 2a, 2b | | see there |
| 2a | OA reference over joint corners (5 MOS x res corner, -40/27/125 C, 3.0/3.3/5.0/5.5 V) | `dist_sweep.py ... oa` | `dist_corners_oa.txt` | 4.334 .. 5.907 uA; typical 27 C 3.3 V 4.959 uA; start-up from a 5 us ramp at every corner |
| 2b | BG reference, same | `dist_sweep.py ... bg` | `dist_corners_bg.txt` | 4.036 .. 6.484 uA (follows the resistor corner by design); typical 3.3 V: 4.89 / 5.02 / 4.99 uA at -40 / 27 / 125 C |
| 2c | tracking: V = iref x R_unit (150 kOhm `ppolyf_u_1k_6p0`), joint corners | `tracking.py` | `tracking.txt` | **BG -5.5 .. +11.4 %, OA -12.8 .. +19.6 %, constant ideal 5 uA -23.2 .. +32.7 %** (nominal 0.75 V) |
| 2d | replica vcm / vref, joint corners, OA-fed and ideal-5-uA-fed | `rb_sweep.py oa / ideal` | `rb_corners_oa.txt`, `rb_corners_ideal.txt` | see section 3 |
| 2e | mismatch Monte Carlo, typical 27 C 3.3 V, 60 runs (`sw_stat_mismatch` = 1, `nf` not `m`) | `mc.py oa / bg / rb` | `mc_oa.txt`, `mc_bg.txt`, `mc_rb.txt`, `mc_rb_idealfed.txt` | OA leg current sigma **9.9 %** (abs.), leg-to-leg sigma 0.64 .. 0.74 %; BG sigma 1.5 %, leg-to-leg 0.78 %; replica OA-fed vcm sigma 9.8 mV, vref sigma 30 mV; ideal-fed vcm 4.7 mV, vref 5.2 mV (the difference is the OA current's spread, which moves the pads' own bias lines the same way) |
| 2f | total slot current (`vdd_5v0`, slot_16 with behavioural pads) | `slot_modes.py` | `slot_modes_*.txt` | OA selected 35.1 (3.0 V ss) / 37.7 (3.3 V) / 38.7 (5.0 V) / 42.3 uA (5.5 V ff); BG selected 37.3 / 45.6 / 47.4 / 60.9 uA; 10 uA of it into the pads; `vdd_3v3` 0.66 uA; disabled 0.00 uA |
| 3 | modes and power-down at slot level, behavioural pads | `slot_modes.py <ring> <corner>` | `slot_modes_3v3.txt`, `_5v0`, `_3v0_ss`, `_5v5_ff` | **pass**: default, key only, wrong key, swap, mon, feed, ext, bg select, disabled, slot 5 V off: as specified. **fail-safe gap** with slot 3.3 V off and 5 V on (open problem 1) |
| 4 | decks of `g1-test-decks` | | | not yet on `migration`; not run |

## 3. Replica bias against what the pads need

(`rb_corners_oa.txt`; window: g2-output-pad's preliminary, typical-only vref window for INL <= 2 mV, message of 15:39 UTC)

| Ring | vcm (OA-fed) | OA-fed minus ideal-fed | output pad's vref window | margin low / high |
| --- | --- | --- | --- | --- |
| 3.0 V | 1.098 .. 1.320 V | -31 .. +17 mV | 0.6 .. 1.3 V | +498 / **-20 mV** (sf and ff at 125 C) |
| 3.3 V | 1.188 .. 1.456 V | -11 .. +21 mV | 0.6 .. 1.6 V | +588 / +144 mV |
| 5.0 V | 1.647 .. 2.070 V | -43 .. +94 mV | 1.0 .. 3.2 V | +647 / +1130 mV |
| 5.5 V | 1.675 .. 2.177 V | -51 .. +98 mV | 1.0 .. 3.7 V | +675 / +1523 mV |

vref (input pad): 0.475 .. 0.820 V over all joint corners (0.48 .. 0.79 V at 3.0 V). The input pad's window has been
asked for (its own operating point uses vref 1.0 V); not yet answered.

## 4. Open problems

1. **Fail-safe of the level shifters:** with `vdd_3v3` off and `vdd_5v0` on (`enable` = 1), the stand-in `sw_lvl_shift`
   latches with both inputs low come up in a random state: in the simulation both references came on (63 uA at 3.3 V,
   78 uA at 5.5 V ff) and the monitor switches T5 / T6 closed onto `analog_bus0/1` (`slot_modes_*.txt`, `v3_off_en1`).
   The pads stay disabled (`en_3v3` low), so the pads are safe; the slot draws current and may load the shared buses.
   Needs a shifter that resets low without `vdd_3v3` (the `l1-logic-macros` task, item 4).
2. **The replica's averaging node `m`** (three PMOS diodes in series between gh and xp) is high-impedance with 6 V
   devices at a 3.0 V ring: a 10 GOhm simulator shunt moved vcm by 160 mV at ss / 3.0 V. With the real n-well-to-
   substrate junctions of the SU and SL wells (`diode_nw2ps_06v0`, 120 um2 / 44 um each, estimated) at 125 C the shift
   is -20.5 mV at ss / 3.0 V and <= 0.1 mV at ff / 3.0 V, typical / 3.3 V, ff / 5.5 V (`results/rb_well_leakage.txt`).
   Acceptable against the windows known so far; a bias current through the stack would remove it.
3. **vcm at 3.0 V** exceeds the output pad's preliminary upper edge by 20 mV at sf / ff, 125 C; recentre when both
   pads send corner-checked windows.
4. **Area:** under-art estimate 16980 um2 for 17000 um2 (no margin); bypass capacitors and control outside the box
   (accepted by the coordinator).
5. **OA reference mismatch sigma 9.9 %** of its absolute current (60 runs). The leg-to-leg match that sets pad versus
   replica is 0.7 %, so tracking holds; the pads' absolute bias moves with it. Halving it needs about 4 x the gate
   area of the PMOS unit mirror and the triode pair, which the area under the art does not have (to decide with
   the owner; the bandgap has sigma 1.5 %).
6. IHP's spare fourth distribution output dropped (owner to confirm when the test modes are decided).
7. Unused harness inputs (`dig_in7..23`, `clk`, `reset`, `ibias0/1`, `vbias`) are open; tie-offs belong to the final
   mode decision.

## 5. Files

| Block | Netlist |
| --- | --- |
| Oguey-Aebischer core | `macros/oa_core_pd/netlist/source/oa_core_pd.spice` |
| bandgap core | `macros/bg_core_pd/netlist/source/bg_core_pd.spice` |
| distribution | `macros/bias_dist_pd/netlist/source/bias_dist_pd.spice` |
| replica bias | `macros/pad_ref_rb/netlist/source/pad_ref_rb.spice` |
| control | `macros/s16_ctrl/netlist/source/s16_ctrl.spice` |
| slot top | `macros/slot_16/netlist/source/slot_16.spice` (+ `netlist/standins/`) |
| interface, devices | `docs/migration/g2-slot/INTERFACE.md`, `DEVICES.md` (v2) |

No xschem sheets yet (the template's folder layout is followed for `netlist/source`; sheets come after the numbers).

## 6. Rerun everything

```
cd scripts/g2slot ; R=../../docs/migration/g2-slot/results
python3 dist_sweep.py $R/dist_corners_oa.json oa > $R/dist_corners_oa.txt
python3 dist_sweep.py $R/dist_corners_bg.json bg > $R/dist_corners_bg.txt
python3 tracking.py                                   # writes $R/tracking.txt / .json
python3 rb_sweep.py oa $R/rb_corners_oa.json > $R/rb_corners_oa.txt
python3 rb_sweep.py ideal $R/rb_corners_ideal.json > $R/rb_corners_ideal.txt
for a in "3.3 typical" "5.0 typical" "3.0 ss" "5.5 ff"; do set -- $a
  python3 slot_modes.py $1 $2 $R/slot_modes_x.json > $R/slot_modes_$1_$2.txt; done
python3 mc.py oa 60 3.3 $R/mc_oa.json > $R/mc_oa.txt   # also bg, rb
python3 devv.py 5.5 ff -40 default,bg_select,disabled > $R/devv_5v5_ff_m40.txt
python3 crit3.py $R/crit3.json > $R/crit3.txt
python3 devices_table.py <netlists>                   # DEVICES.md tables
```

ngspice from the container (`/usr/local/bin/ngspice`), models `/foss/pdks/gf180mcuD/libs.tech/ngspice/sm141064.ngspice`;
the library `scripts/g2slot/simlib.py` applies the MOS corner jointly with its resistor and MOS-capacitor corner.
