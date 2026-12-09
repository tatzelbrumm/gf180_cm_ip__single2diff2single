# Specification of the gf180mcuD port (acceptance limits)

Written by `python3 scripts/acceptance/spec_table.py` from the acceptance decks of the session `g1-test-decks`
(branch `claude/g1-test-decks` of `tatzelbrumm/gf180_cm_ip__single2diff2single`); the decks are the authority, this
file is their table. Change a limit in the deck generator (`gen_deck.py` next to each deck), rerun this script.

Origin of the limits (task `docs/launch/G1_test_decks_TASK.md`, item 1):

- **IHP**: the limit of the IHP deck named in each table (repository `tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single`,
  branch `claude/c4-replica-bias`), unchanged. Gain, bandwidth, linearity, noise, settling, phase margin, loads and
  leakage keep these limits at every supply.
- **3.3 V group** (supply 3.0 / 3.3 V): voltage ranges and supply currents are the IHP numbers.
- **5.0 V group** (supply 5.0 / 5.5 V): voltage ranges and supply currents scaled by 5.0 / 3.3 = 1.515, marked
  **PROPOSED** in the description. Exception (assumption of g1-test-decks): the replica bias outputs `vcm` / `vref`
  are device-referred bias voltages, not supply-referred ranges; they keep the IHP bands at every supply.
- **derived**: limits the IHP decks did not have, derived from the pad limits (round trip) or from the IHP tier-1
  results (round-trip error 6.5 mV = worst case 6.49 mV of `docs/slot7_hookup/tier1/results.txt`).
- Phase margin `PM_eq`: the IHP pad decks judged stability by peaking and overshoot; the task files ask for 60 deg
  differential / 55 deg common mode (input pad) and 60 deg at 100 pF (output pad). The decks measure the margin of
  the single loop that reproduces the closed-loop response (`H = A L / (1 + L)`).
- "any": reported, not limited. Every reference current is reported, never limited (common rules).

Conditions: corners `corner_mos` typical ff ss sf fs, `corner_r` typical ff ss, temperature -40 / 27 / 125 C, as
listed per parameter in the decks. Blocks without a GF180 netlist yet have assumed names and pins (decks' headers).

## Input pad: `gf180mcu_IOPadSingle2Diff`

Deck `macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/gf180mcu_IOPadSingle2Diff.yaml`; IHP source: `sg13cmos5l_IOPadSingle2Diff.yaml`.

| Parameter group | Quantity | Unit | Min | Typ | Max | Conditions (beyond the defaults) |
| --- | --- | --- | ---: | ---: | ---: | --- |
| dc_3v3_params | Gain |  | 1.99 | 2 | 2.01 | vdd 3.0,3.3; v_cm 1.12; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125 |
| dc_3v3_params | Input offset (systematic) | mV | -1 | 0 | 1 | vdd 3.0,3.3; v_cm 1.12; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125 |
| dc_3v3_params | Integral nonlinearity over u = +-0.35 V | mV |  |  | 2 | vdd 3.0,3.3; v_cm 1.12; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125 |
| dc_3v3_params | Output common-mode error | mV | -30 |  | 30 | vdd 3.0,3.3; v_cm 1.12; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125 |
| dc_3v3_params | Ring current | uA |  |  | 135 | vdd 3.0,3.3; v_cm 1.12; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125 |
| dc_5v0_params | Gain |  | 1.99 | 2 | 2.01 | vdd 5.0,5.5; v_cm 1.12; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125 |
| dc_5v0_params | Input offset (systematic) | mV | -1 | 0 | 1 | vdd 5.0,5.5; v_cm 1.12; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125 |
| dc_5v0_params | Integral nonlinearity over u = +-0.35 V | mV |  |  | 2 | vdd 5.0,5.5; v_cm 1.12; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125 |
| dc_5v0_params | Output common-mode error | mV | -30 |  | 30 | vdd 5.0,5.5; v_cm 1.12; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125 |
| dc_5v0_params | Ring current (PROPOSED 135 uA x 5.0/3.3) | uA |  |  | 205 | vdd 5.0,5.5; v_cm 1.12; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125 |
| dc_iref_params | Gain vs iref |  | 1.99 | 2 | 2.01 | i_ref 3e-06,4e-06,5e-06,6e-06,7e-06; vdd 3.3,5.0; v_cm 1.12; corner_mos ss,typical,ff |
| dc_iref_params | Input offset vs iref | mV | -1 | 0 | 1 | i_ref 3e-06,4e-06,5e-06,6e-06,7e-06; vdd 3.3,5.0; v_cm 1.12; corner_mos ss,typical,ff |
| dc_iref_params | Output CM error vs iref | mV | -30 |  | 30 | i_ref 3e-06,4e-06,5e-06,6e-06,7e-06; vdd 3.3,5.0; v_cm 1.12; corner_mos ss,typical,ff |
| window_3v3_params | Input range, low end (vref - 0.35 V) | V |  |  | 0.15 | v_ref 0.5; v_cm 1.12; vdd 3.0,3.3; corner_mos ss,typical,ff; temp -40,27,125 |
| window_3v3_params | Input range, high end (vref + 0.35 V) | V | 0.85 |  |  | v_ref 0.5; v_cm 1.12; vdd 3.0,3.3; corner_mos ss,typical,ff; temp -40,27,125 |
| window_5v0_params | Input range, low end (vref - 0.35 V) | V |  |  | 0.408 | v_ref 0.758; v_cm 1.12; vdd 5.0,5.5; corner_mos ss,typical,ff; temp -40,27,125 |
| window_5v0_params | Input range, high end (vref + 0.35 V) | V | 1.108 |  |  | v_ref 0.758; v_cm 1.12; vdd 5.0,5.5; corner_mos ss,typical,ff; temp -40,27,125 |
| ac_params | Closed-loop -3 dB bandwidth | MHz | 1 |  |  | vdd 3.0,3.3,5.0,5.5; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125 |
| ac_params | Phase margin, differential (equivalent) | ° | 60 |  |  | vdd 3.0,3.3,5.0,5.5; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125 |
| ac_params | Phase margin, common mode (equivalent) | ° | 55 |  |  | vdd 3.0,3.3,5.0,5.5; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125 |
| ac_params | PSRR DVDD at 1 kHz, input-referred | dB | 60 |  |  | vdd 3.0,3.3,5.0,5.5; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125 |
| ac_params | PSRR DVSS at 1 kHz, input-referred | dB | 60 |  |  | vdd 3.0,3.3,5.0,5.5; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125 |
| ac_params | CMRR at 1 kHz (pad and vref together) | dB | 70 |  |  | vdd 3.0,3.3,5.0,5.5; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125 |
| ac_params | Output CM response to DVDD at 1 kHz | dB |  |  | -30 | vdd 3.0,3.3,5.0,5.5; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125 |
| ac_mm_params | PSRR DVDD at 1 kHz, mismatch | dB | 60 |  |  | iterations 1..10; mismatch 1; vdd 3.3 |
| ac_mm_params | PSRR DVSS at 1 kHz, mismatch | dB | 60 |  |  | iterations 1..10; mismatch 1; vdd 3.3 |
| ac_mm_params | CMRR at 1 kHz, mismatch | dB | 70 |  |  | iterations 1..10; mismatch 1; vdd 3.3 |
| tran_params | Settling time to 1 % | ns |  |  | 1000 | vstep 0.5; cload 0.001,0.5; vdd 3.0,5.5; corner_mos ss,typical,ff; temp -40,27,125 |
| tran_params | Overshoot | % |  |  | 5 | vstep 0.5; cload 0.001,0.5; vdd 3.0,5.5; corner_mos ss,typical,ff; temp -40,27,125 |
| tran_params | Largest output CM deviation during the step | mV |  |  | 50 | vstep 0.5; cload 0.001,0.5; vdd 3.0,5.5; corner_mos ss,typical,ff; temp -40,27,125 |
| noise_params | Input noise density at 1 kHz | nV/rtHz |  |  | 1000 | corner_mos typical,ff,ss,sf,fs; temp -40,27,125 |
| noise_params | Input noise density at 100 kHz | nV/rtHz |  |  | 250 | corner_mos typical,ff,ss,sf,fs; temp -40,27,125 |
| noise_params | Differential output noise, 10 Hz - 10 MHz | uV |  |  | 1000 | corner_mos typical,ff,ss,sf,fs; temp -40,27,125 |
| pd_3v3_params | Ring current, off | nA |  |  | 1000 | pdstate 0,1,2,3; vpad_rel 0,0.5,1; corner_mos typical,ff; temp 27,125; vdd 3.0,3.3 |
| pd_3v3_params | VDD current, off | nA |  |  | 100 | pdstate 0,1,2,3; vpad_rel 0,0.5,1; corner_mos typical,ff; temp 27,125; vdd 3.0,3.3 |
| pd_3v3_params | Pad leakage, off | nA | -100 |  | 100 | pdstate 0,1,2,3; vpad_rel 0,0.5,1; corner_mos typical,ff; temp 27,125; vdd 3.0,3.3 |
| pd_3v3_params | Differential output, off | mV | -1 |  | 1 | pdstate 0,1,2,3; vpad_rel 0,0.5,1; corner_mos typical,ff; temp 27,125; vdd 3.0,3.3 |
| pd_3v3_params | Output common mode - vcm, off | mV | -1 |  | 1 | pdstate 0,1,2,3; vpad_rel 0,0.5,1; corner_mos typical,ff; temp 27,125; vdd 3.0,3.3 |
| pd_5v0_params | Ring current, off (PROPOSED 1 uA x 5.0/3.3) | nA |  |  | 1515 | pdstate 0,1,2,3; vpad_rel 0,0.5,1; corner_mos typical,ff; temp 27,125; vdd 5.0,5.5 |
| pd_5v0_params | VDD current, off | nA |  |  | 100 | pdstate 0,1,2,3; vpad_rel 0,0.5,1; corner_mos typical,ff; temp 27,125; vdd 5.0,5.5 |
| pd_5v0_params | Pad leakage, off | nA | -100 |  | 100 | pdstate 0,1,2,3; vpad_rel 0,0.5,1; corner_mos typical,ff; temp 27,125; vdd 5.0,5.5 |
| pd_5v0_params | Differential output, off | mV | -1 |  | 1 | pdstate 0,1,2,3; vpad_rel 0,0.5,1; corner_mos typical,ff; temp 27,125; vdd 5.0,5.5 |
| pd_5v0_params | Output common mode - vcm, off | mV | -1 |  | 1 | pdstate 0,1,2,3; vpad_rel 0,0.5,1; corner_mos typical,ff; temp 27,125; vdd 5.0,5.5 |
| enable_params | Enable time | us |  |  | 3 | u0 0.25; ven0 0; ven 3.3; venb0 3.3; venb 0; vdd 3.0,5.5; corner_mos ss,typical,ff; temp -40,27,125 |
| mm_params | Input offset, mismatch | mV | -20 |  | 20 | iterations 1..30; mismatch 1; vdd 3.3 |
| mm_params | Gain, mismatch |  | 1.93 |  | 2.07 | iterations 1..30; mismatch 1; vdd 3.3 |
| mm_params | Output CM error, mismatch | mV | -60 |  | 60 | iterations 1..30; mismatch 1; vdd 3.3 |

Reported without limits (tracking comparison, parameters `track_*`): gain, bandwidth, usable swing, phase margin, quiescent current and the reference current itself, with the ideal 5 uA and with the slot reference, over the joint corners.

## Output pad: `gf180mcu_IOPadDiff2Single`

Deck `macros/gf180mcu_IOPadDiff2Single/verification/acceptance/gf180mcu_IOPadDiff2Single.yaml`; IHP source: `sg13cmos5l_IOPadDiff2Single.yaml`.

| Parameter group | Quantity | Unit | Min | Typ | Max | Conditions (beyond the defaults) |
| --- | --- | --- | ---: | ---: | ---: | --- |
| dc_3v3_params | Gain |  | 0.49 | 0.5 | 0.51 | vdd 3.3; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125 |
| dc_3v3_params | Output offset (systematic) | mV | -5 |  | 5 | vdd 3.3; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125 |
| dc_3v3_params | Integral nonlinearity | mV |  |  | 10 | vdd 3.3; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125 |
| dc_3v3_params | Ring current | uA |  |  | 400 | vdd 3.3; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125 |
| dc_3v3_params | Pad 3.3 V supply current | nA |  |  | 100 | vdd 3.3; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125 |
| dc_3v3_params | Quiescent current, PMOS output device | uA | 150 |  | 300 | vdd 3.3; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125 |
| dc_3v3_params | Quiescent current, NMOS output device | uA | 150 |  | 300 | vdd 3.3; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125 |
| dc_3v3_params | Class-AB floor | uA | 30 |  |  | vdd 3.3; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125 |
| dc_3v0_params | Gain |  | 0.49 | 0.5 | 0.51 | vdd 3.0; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125 |
| dc_3v0_params | Output offset (systematic) | mV | -5 |  | 5 | vdd 3.0; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125 |
| dc_3v0_params | Ring current (report at 3.0 V, as IHP) | uA |  |  | 400 | vdd 3.0; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125 |
| dc_3v0_params | Pad 3.3 V supply current | nA |  |  | 100 | vdd 3.0; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125 |
| dc_3v0_params | Quiescent current, PMOS output device | uA | 150 |  | 300 | vdd 3.0; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125 |
| dc_3v0_params | Quiescent current, NMOS output device | uA | 150 |  | 300 | vdd 3.0; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125 |
| dc_3v0_params | Class-AB floor | uA | 30 |  |  | vdd 3.0; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125 |
| dc_5v0_params | Gain |  | 0.49 | 0.5 | 0.51 | vdd 5.0,5.5; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125 |
| dc_5v0_params | Output offset (systematic) | mV | -5 |  | 5 | vdd 5.0,5.5; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125 |
| dc_5v0_params | Integral nonlinearity (PROPOSED: 400 uA x 5.0/3.3; INL over the IHP +-1 V) | mV |  |  | 10 | vdd 5.0,5.5; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125 |
| dc_5v0_params | Ring current (PROPOSED: 400 uA x 5.0/3.3; INL over the IHP +-1 V) | uA |  |  | 606 | vdd 5.0,5.5; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125 |
| dc_5v0_params | Pad 3.3 V supply current | nA |  |  | 100 | vdd 5.0,5.5; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125 |
| dc_5v0_params | Quiescent current, PMOS output device | uA | 150 |  | 300 | vdd 5.0,5.5; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125 |
| dc_5v0_params | Quiescent current, NMOS output device | uA | 150 |  | 300 | vdd 5.0,5.5; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125 |
| dc_5v0_params | Class-AB floor | uA | 30 |  |  | vdd 5.0,5.5; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125 |
| dc_iref_params | Gain vs iref |  | 0.49 | 0.5 | 0.51 | i_ref 3.75e-06,5e-06,6.25e-06; vdd 3.3,5.0; corner_mos ss,typical,ff |
| dc_iref_params | IqP vs iref | uA | 120 |  | 350 | i_ref 3.75e-06,5e-06,6.25e-06; vdd 3.3,5.0; corner_mos ss,typical,ff |
| dc_iref_params | IqN vs iref | uA | 120 |  | 350 | i_ref 3.75e-06,5e-06,6.25e-06; vdd 3.3,5.0; corner_mos ss,typical,ff |
| ac_params | Closed-loop gain at 1 kHz | dB | -6.2 | -6.02 | -5.85 | vdd 3.0,3.3,5.0,5.5; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125 |
| ac_params | Closed-loop -3 dB bandwidth | MHz | 1 |  |  | vdd 3.0,3.3,5.0,5.5; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125 |
| ac_params | Closed-loop peaking above the 1 kHz value | dB |  |  | 1 | vdd 3.0,3.3,5.0,5.5; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125 |
| ac_params | Phase margin (equivalent), 1 kOhm and 100 pF | ° | 60 |  |  | vdd 3.0,3.3,5.0,5.5; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125 |
| ac_params | PSRR DVDD at 1 kHz (-20 log /pad / DVDD/) | dB | 60 |  |  | vdd 3.0,3.3,5.0,5.5; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125 |
| ac_params | PSRR DVDD at 100 kHz | dB | 25 |  |  | vdd 3.0,3.3,5.0,5.5; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125 |
| ac_params | CMRR at 1 kHz (Acl - Acm) | dB | 70 |  |  | vdd 3.0,3.3,5.0,5.5; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125 |
| ac_params | Output impedance at 1 kHz, closed loop, load included | Ω |  |  | 10 | vdd 3.0,3.3,5.0,5.5; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125 |
| ac_params | Output impedance at 1 MHz | Ω |  |  | 300 | vdd 3.0,3.3,5.0,5.5; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125 |
| ac_load_params | Bandwidth, 10 ... 300 pF | MHz | 1 |  |  | cload 1e-11,1e-10,3e-10; rload 1000,1000000000.0; vdd 3.0,5.5; corner_mos ss,typical,ff; temp -40,125 |
| ac_load_params | Peaking, 10 ... 300 pF | dB |  |  | 4 | cload 1e-11,1e-10,3e-10; rload 1000,1000000000.0; vdd 3.0,5.5; corner_mos ss,typical,ff; temp -40,125 |
| tran_params | Slew rate rising, 10-90 % | V/us | 1 |  |  | vd0 0; vdstep 1.0; cload 1e-11,1e-10,3e-10; vdd 3.0,5.5; corner_mos ss,typical,ff; temp -40,27,125 |
| tran_params | Slew rate falling, 90-10 % | V/us | 1 |  |  | vd0 0; vdstep 1.0; cload 1e-11,1e-10,3e-10; vdd 3.0,5.5; corner_mos ss,typical,ff; temp -40,27,125 |
| tran_params | Overshoot | % |  |  | 15 | vd0 0; vdstep 1.0; cload 1e-11,1e-10,3e-10; vdd 3.0,5.5; corner_mos ss,typical,ff; temp -40,27,125 |
| tran_params | Settling to 1 %, rising | us |  |  | 1 | vd0 0; vdstep 1.0; cload 1e-11,1e-10,3e-10; vdd 3.0,5.5; corner_mos ss,typical,ff; temp -40,27,125 |
| tran_params | Settling to 1 %, falling | us |  |  | 1 | vd0 0; vdstep 1.0; cload 1e-11,1e-10,3e-10; vdd 3.0,5.5; corner_mos ss,typical,ff; temp -40,27,125 |
| thd_params | THD, harmonics 2..7, 10 kHz, 1 kOhm and 100 pF | dB |  |  | -35 | vdamp 0.5,1,1.5; vdd 3.3,5.0 |
| noise_params | Output noise density at 1 kHz | nV/rtHz |  |  | 1000 | corner_mos typical,ff,ss,sf,fs; temp -40,27,125 |
| noise_params | Output noise density at 100 kHz | nV/rtHz |  |  | 200 | corner_mos typical,ff,ss,sf,fs; temp -40,27,125 |
| noise_params | Output noise, 10 Hz - 10 MHz | uV |  |  | 300 | corner_mos typical,ff,ss,sf,fs; temp -40,27,125 |
| drive_3v3_params | Output high, vd = +vdbig, 1 kOhm to vterm | V | 3.0 |  |  | vdd 3.3; v_ref 1.65; vicm 1.65; vterm 1.65; corner_mos typical,ff,ss,sf,fs; temp -40,125 |
| drive_3v3_params | Output low, vd = -vdbig, 1 kOhm to vterm | V |  |  | 0.9 | vdd 3.3; v_ref 1.65; vicm 1.65; vterm 1.65; corner_mos typical,ff,ss,sf,fs; temp -40,125 |
| drive_3v3_params | Short-circuit current, sourcing | mA | 20 |  |  | vdd 3.3; v_ref 1.65; vicm 1.65; vterm 1.65; corner_mos typical,ff,ss,sf,fs; temp -40,125 |
| drive_3v3_params | Short-circuit current, sinking | mA | 20 |  |  | vdd 3.3; v_ref 1.65; vicm 1.65; vterm 1.65; corner_mos typical,ff,ss,sf,fs; temp -40,125 |
| drive_5v0_params | Output high, vd = +vdbig, 1 kOhm to vterm (PROPOSED, x 5.0/3.3) | V | 4.545 |  |  | vdd 5.0; v_ref 2.5; vicm 2.5; vterm 2.5; vdbig 4.55; corner_mos typical,ff,ss,sf,fs; temp -40,125 |
| drive_5v0_params | Output low, vd = -vdbig, 1 kOhm to vterm (PROPOSED, x 5.0/3.3) | V |  |  | 1.364 | vdd 5.0; v_ref 2.5; vicm 2.5; vterm 2.5; vdbig 4.55; corner_mos typical,ff,ss,sf,fs; temp -40,125 |
| drive_5v0_params | Short-circuit current, sourcing | mA | 20 |  |  | vdd 5.0; v_ref 2.5; vicm 2.5; vterm 2.5; vdbig 4.55; corner_mos typical,ff,ss,sf,fs; temp -40,125 |
| drive_5v0_params | Short-circuit current, sinking | mA | 20 |  |  | vdd 5.0; v_ref 2.5; vicm 2.5; vterm 2.5; vdbig 4.55; corner_mos typical,ff,ss,sf,fs; temp -40,125 |
| pd_3v3_params | Ring current, off | nA |  |  | 1000 | pdstate 0,1,2,3; vpad_rel 0,0.5,1; corner_mos typical,ff; temp 27,125; vdd 3.0,3.3 |
| pd_3v3_params | VDD current, off | nA |  |  | 100 | pdstate 0,1,2,3; vpad_rel 0,0.5,1; corner_mos typical,ff; temp 27,125; vdd 3.0,3.3 |
| pd_3v3_params | Pad leakage, off | nA | -100 |  | 100 | pdstate 0,1,2,3; vpad_rel 0,0.5,1; corner_mos typical,ff; temp 27,125; vdd 3.0,3.3 |
| pd_5v0_params | Ring current, off (PROPOSED 1 uA x 5.0/3.3) | nA |  |  | 1515 | pdstate 0,1,2,3; vpad_rel 0,0.5,1; corner_mos typical,ff; temp 27,125; vdd 5.0,5.5 |
| pd_5v0_params | VDD current, off | nA |  |  | 100 | pdstate 0,1,2,3; vpad_rel 0,0.5,1; corner_mos typical,ff; temp 27,125; vdd 5.0,5.5 |
| pd_5v0_params | Pad leakage, off | nA | -100 |  | 100 | pdstate 0,1,2,3; vpad_rel 0,0.5,1; corner_mos typical,ff; temp 27,125; vdd 5.0,5.5 |
| enable_3v3_params | Enable time | us |  |  | 5 | ven0 0; ven 3.3; venb0 3.3; venb 0; corner_mos ss,typical,ff; temp -40,27,125; vdd 3.0,3.3 |
| enable_3v3_params | Max of pad - vref after enable | mV |  |  | 400 | ven0 0; ven 3.3; venb0 3.3; venb 0; corner_mos ss,typical,ff; temp -40,27,125; vdd 3.0,3.3 |
| enable_3v3_params | Min of pad - vref after enable | mV | -400 |  |  | ven0 0; ven 3.3; venb0 3.3; venb 0; corner_mos ss,typical,ff; temp -40,27,125; vdd 3.0,3.3 |
| enable_3v3_params | Ring current at the end | uA | 200 |  | 400 | ven0 0; ven 3.3; venb0 3.3; venb 0; corner_mos ss,typical,ff; temp -40,27,125; vdd 3.0,3.3 |
| enable_5v0_params | Enable time | us |  |  | 5 | ven0 0; ven 3.3; venb0 3.3; venb 0; corner_mos ss,typical,ff; temp -40,27,125; vdd 5.0,5.5 |
| enable_5v0_params | Max of pad - vref after enable | mV |  |  | 400 | ven0 0; ven 3.3; venb0 3.3; venb 0; corner_mos ss,typical,ff; temp -40,27,125; vdd 5.0,5.5 |
| enable_5v0_params | Min of pad - vref after enable | mV | -400 |  |  | ven0 0; ven 3.3; venb0 3.3; venb 0; corner_mos ss,typical,ff; temp -40,27,125; vdd 5.0,5.5 |
| enable_5v0_params | Ring current at the end (PROPOSED max 400 uA x 5.0/3.3) | uA | 200 |  | 606 | ven0 0; ven 3.3; venb0 3.3; venb 0; corner_mos ss,typical,ff; temp -40,27,125; vdd 5.0,5.5 |
| mm_params | Output offset, mismatch | mV | -20 |  | 20 | iterations 1..30; mismatch 1; vdd 3.3 |
| mm_params | Gain, mismatch |  | 0.49 |  | 0.51 | iterations 1..30; mismatch 1; vdd 3.3 |
| mm_params | IqP, mismatch | uA | 100 |  | 400 | iterations 1..30; mismatch 1; vdd 3.3 |

Reported without limits (tracking comparison, parameters `track_*`): gain, bandwidth, usable swing, phase margin, quiescent current and the reference current itself, with the ideal 5 uA and with the slot reference, over the joint corners.

## Replica bias: `pad_ref_rb`

Deck `macros/slot_16/verification/acceptance/pad_ref_rb/pad_ref_rb.yaml`; IHP source: `pad_ref_rb.yaml`.

| Parameter group | Quantity | Unit | Min | Typ | Max | Conditions (beyond the defaults) |
| --- | --- | --- | ---: | ---: | ---: | --- |
| vcm_3v3_params | Vcm, 3.3 V (coordinator interface value, owner may override) | V | 1.03 |  | 1.25 | corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125; vdd 3.3 |
| vcm_3v3_params | Supply current, without the reference (owner: <= 46 uA over all joint corners, LIMIT_CHANGES 95f8bf7a) | uA |  |  | 46 | corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125; vdd 3.3 |
| vcm_3v0_params | Vcm, 3.0 V (coordinator interface value, owner may override) | V | 1.03 |  | 1.15 | corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125; vdd 3.0 |
| vcm_3v0_params | Supply current, without the reference (owner: <= 46 uA over all joint corners, LIMIT_CHANGES 95f8bf7a) | uA |  |  | 46 | corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125; vdd 3.0 |
| vcm_5v0_params | Vcm, 5.0 / 5.5 V (coordinator interface value, owner may override) | V | 1.03 |  | 1.25 | corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125; vdd 5.0,5.5 |
| vcm_5v0_params | Supply current, without the reference (owner: <= 46 uA over all joint corners, LIMIT_CHANGES 95f8bf7a) | uA |  |  | 46 | corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125; vdd 5.0,5.5 |
| ib_typ_params | Supply current, typical 27 C, 3.0 .. 5.5 V (owner: <= 35 uA, LIMIT_CHANGES 95f8bf7a) | uA |  |  | 35 | vdd 3.0,3.3,5.0,5.5; corner_mos typical; corner_r typical; temp 27 |
| vref_room_params | Vref at 27 C (coordinator interface value, owner may override) | V | 0.13 |  | 1.2 | vdd 3.0,3.3,5.0,5.5; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp 27 |
| vref_hot_params | Vref at 125 C (coordinator interface value, owner may override) | V | 0.37 |  | 1.28 | vdd 3.0,3.3,5.0,5.5; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp 125 |
| vref_cold_params | Vref at -40 C (coordinator interface value, owner may override) | V | 0.1 |  | 1.15 | vdd 3.0,3.3,5.0,5.5; corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40 |
| pd_params | Vcm, disabled | V |  |  | 0.001 | ven 0; venb 3.3; iref_on 0; vdd 3.6,5.5; corner_mos typical,ff; temp 27,125 |
| pd_params | Vref, disabled | V |  |  | 0.001 | ven 0; venb 3.3; iref_on 0; vdd 3.6,5.5; corner_mos typical,ff; temp 27,125 |
| pd_params | Supply current, disabled | uA |  |  | 0.1 | ven 0; venb 3.3; iref_on 0; vdd 3.6,5.5; corner_mos typical,ff; temp 27,125 |
| mm_params | Vcm, mismatch, 3.3 V (coordinator interface value, owner may override) | V | 1.03 |  | 1.25 | iterations 1..30; mismatch 1; vdd 3.3 |
| mm_params | Vref, mismatch, 27 C band (coordinator interface value, owner may override) | V | 0.13 |  | 1.2 | iterations 1..30; mismatch 1; vdd 3.3 |

Reported without limits (tracking comparison, parameters `track_*`): gain, bandwidth, usable swing, phase margin, quiescent current and the reference current itself, with the ideal 5 uA and with the slot reference, over the joint corners.

## Enable control: `en_ctrl`

Deck `macros/slot_16/verification/acceptance/en_ctrl/en_ctrl.yaml`; IHP source: `en_ctrl_3v3.yaml`.

| Parameter group | Quantity | Unit | Min | Typ | Max | Conditions (beyond the defaults) |
| --- | --- | --- | ---: | ---: | ---: | --- |
| truth_params | en_3v3 error | V |  |  | 0.1 | case 0,1,2,3,4,5,6,7; vdd 3.3,5.0 |
| truth_params | en_3v3_b error (cases 0-3) | V |  |  | 0.1 | case 0,1,2,3,4,5,6,7; vdd 3.3,5.0 |
| truth_params | sel_bg error (cases 0-3) | V |  |  | 0.1 | case 0,1,2,3,4,5,6,7; vdd 3.3,5.0 |
| truth_params | Static current, vdd_3v3 | nA |  |  | 240 | case 0,1,2,3,4,5,6,7; vdd 3.3,5.0 |
| truth_params | Static current, vdd_5v0 (PROPOSED 240 nA x 5.0/3.3) | nA |  |  | 364 | case 0,1,2,3,4,5,6,7; vdd 3.3,5.0 |
| truth_params | Current into the enable input | nA |  |  | 0.3 | case 0,1,2,3,4,5,6,7; vdd 3.3,5.0 |
| pvt_params | en_3v3 error | V |  |  | 0.1 | case 0,1,2,3,4,5,6,7; vdd 3.0,5.5; vdd3 3.0,3.6; corner_mos typical,ff,ss,sf,fs; temp -40,125 |
| pvt_params | en_3v3_b error (cases 0-3) | V |  |  | 0.1 | case 0,1,2,3,4,5,6,7; vdd 3.0,5.5; vdd3 3.0,3.6; corner_mos typical,ff,ss,sf,fs; temp -40,125 |
| pvt_params | sel_bg error (cases 0-3) | V |  |  | 0.1 | case 0,1,2,3,4,5,6,7; vdd 3.0,5.5; vdd3 3.0,3.6; corner_mos typical,ff,ss,sf,fs; temp -40,125 |
| pvt_params | Static current, vdd_3v3 (240 nA while vdd_3v3 <= vdd_5v0; **2000 nA while vdd_3v3 > vdd_5v0**, owner 2026-12-04, "for now") | nA |  |  | 240 / 2000 | case 0,1,2,3,4,5,6,7; vdd 3.0,5.5; vdd3 3.0,3.6; corner_mos typical,ff,ss,sf,fs; temp -40,125 |
| pvt_params | Static current, vdd_5v0 (PROPOSED 240 nA x 5.0/3.3) | nA |  |  | 364 | case 0,1,2,3,4,5,6,7; vdd 3.0,5.5; vdd3 3.0,3.6; corner_mos typical,ff,ss,sf,fs; temp -40,125 |
| pvt_params | Current into the enable input | nA |  |  | 0.3 | case 0,1,2,3,4,5,6,7; vdd 3.0,5.5; vdd3 3.0,3.6; corner_mos typical,ff,ss,sf,fs; temp -40,125 |
| tran_en_params | Delay, enable rise to en_3v3 rise (50 %) | ns |  |  | 40 | scenario 0; vdd 3.0,5.5; corner_mos typical,ff,ss,sf,fs; temp -40,125 |
| tran_en_params | Delay, enable fall to en_3v3 fall (50 %) | ns |  |  | 410 | scenario 0; vdd 3.0,5.5; corner_mos typical,ff,ss,sf,fs; temp -40,125 |
| tran_vdd5_params | en_3v3 3 us after vdd_5v0 went off (enable held high) | V |  |  | 0.1 | scenario 1; vdd 3.0,5.5; corner_mos typical,ff,ss,sf,fs; temp -40,125 |



## Round trip: `roundtrip_s2d_d2s`

Deck `macros/slot_16/verification/acceptance/roundtrip/roundtrip_s2d_d2s.yaml`; IHP source: `docs/slot7_hookup/tier1 (results, no limits)`.

| Parameter group | Quantity | Unit | Min | Typ | Max | Conditions (beyond the defaults) |
| --- | --- | --- | ---: | ---: | ---: | --- |
| dc_3v3_params | Round-trip gain |  | 0.975 | 1 | 1.025 | corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125; vdd 3.0,3.3 |
| dc_3v3_params | Round-trip offset at pad_in = vref | mV | -6 |  | 6 | corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125; vdd 3.0,3.3 |
| dc_3v3_params | Round-trip error max over the window | mV |  |  | 6.5 | corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125; vdd 3.0,3.3 |
| dc_3v3_params | Ring current, both pads | uA |  |  | 535 | corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125; vdd 3.0,3.3 |
| dc_5v0_params | Round-trip gain |  | 0.975 | 1 | 1.025 | corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125; vdd 5.0,5.5; v_ref 0.758; win_hi 1.515 |
| dc_5v0_params | Round-trip offset at pad_in = vref | mV | -6 |  | 6 | corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125; vdd 5.0,5.5; v_ref 0.758; win_hi 1.515 |
| dc_5v0_params | Round-trip error max over the window (window PROPOSED x 5.0/3.3) | mV |  |  | 6.5 | corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125; vdd 5.0,5.5; v_ref 0.758; win_hi 1.515 |
| dc_5v0_params | Ring current, both pads (PROPOSED x 5.0/3.3) | uA |  |  | 811 | corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125; vdd 5.0,5.5; v_ref 0.758; win_hi 1.515 |
| ac_params | Round-trip bandwidth | MHz | 0.64 |  |  | corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125; vdd 3.0,3.3,5.0,5.5; rload 1000; cload 1e-10 |
| ac_params | Round-trip peaking | dB |  |  | 1 | corner_mos typical,ff,ss,sf,fs; corner_r typical,ff,ss; temp -40,27,125; vdd 3.0,3.3,5.0,5.5; rload 1000; cload 1e-10 |
| tran_params | Round-trip settling to 1 %, 0.5 V step | us |  |  | 2 | vstep 0.5; rload 1000; cload 1e-10; vdd 3.0,5.5; corner_mos ss,typical,ff; temp -40,27,125 |
| tran_params | Round-trip overshoot | % |  |  | 15 | vstep 0.5; rload 1000; cload 1e-10; vdd 3.0,5.5; corner_mos ss,typical,ff; temp -40,27,125 |
| pd_3v3_params | Ring current, both pads off | nA |  |  | 2000 | ven 0; venb 3.3; iref_on 0; corner_mos typical,ff; temp 27,125; vdd 3.0,3.3 |
| pd_3v3_params | Input pad leakage, off | nA | -100 |  | 100 | ven 0; venb 3.3; iref_on 0; corner_mos typical,ff; temp 27,125; vdd 3.0,3.3 |
| pd_3v3_params | Output pad leakage, off | nA | -100 |  | 100 | ven 0; venb 3.3; iref_on 0; corner_mos typical,ff; temp 27,125; vdd 3.0,3.3 |
| pd_5v0_params | Ring current, both pads off (PROPOSED x 5.0/3.3) | nA |  |  | 3030 | ven 0; venb 3.3; iref_on 0; corner_mos typical,ff; temp 27,125; vdd 5.0,5.5 |
| pd_5v0_params | Input pad leakage, off | nA | -100 |  | 100 | ven 0; venb 3.3; iref_on 0; corner_mos typical,ff; temp 27,125; vdd 5.0,5.5 |
| pd_5v0_params | Output pad leakage, off | nA | -100 |  | 100 | ven 0; venb 3.3; iref_on 0; corner_mos typical,ff; temp 27,125; vdd 5.0,5.5 |

Reported without limits (tracking comparison, parameters `track_*`): gain, bandwidth, usable swing, phase margin, quiescent current and the reference current itself, with the ideal 5 uA and with the slot reference, over the joint corners.
