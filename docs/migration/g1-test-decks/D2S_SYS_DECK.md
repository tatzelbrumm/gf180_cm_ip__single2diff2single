# Output-pad deck on d2s_sys (split option c, XPDH at L 30)

> **Rerun 2026-12-03 15:00 UTC with XPS 40u / 0.7u nf 5** (g2-output-pad 87f2970d, migration 94c63917 / a315b53d): see
> "Rerun with XPS 40u" at the end. Result: 98 / 1 / 0 (+15 skip), the same counts as unsplit. The Zout_1k Fail described
> below (XPS 8u) is gone.

Coordinator's GO, 2026-12-03 14:14 UTC. Merged migration a2b0a011 (3165a258 as 446c6090).

## Runs

- **DUT:** `--model design` with `design_top.txt` = `d2s_sys` (0dd8feb3).
  - Probes: `design_top.conditions.yaml`, `@m.xdut.xpad.xpad.xmp0 / xmn0 .m0[id]`, k 10 / 6.
  - Pre-run checks: the 11 pins are in the deck's order, and both probes resolve.
- **Reference:** `--model unsplit` (82865bfc), i.e. `netlist/source/unsplit` plus the check_split.py set, the pad cell
  and std_inv_2, with the same probes.
- **Parameter groups:** the same 19 for both runs. tran, thd and enable_* are not run: g2-output-pad runs them on the
  `linc` model because of the MOS-cap simulator limit, so neither run includes them. The enable-edge solver stall
  g2-output-pad found on d2s_sys (f4c3f46e) is therefore not exercised here.
- **Commands:**
  - `python3 scripts/acceptance/run_deck.py macros/gf180mcu_IOPadDiff2Single/verification/acceptance/gf180mcu_IOPadDiff2Single.yaml --model design --tag d2ssys -j 4 -p dc_3v3_params dc_3v0_params dc_5v0_params dc_iref_params range_params ac_params ac_load_params ac_1nF_params noise_params drive_3v3_params drive_5v0_params pd_3v3_params pd_5v0_params mm_params fault_params track_ideal_3v3_params track_ref_3v3_params track_ideal_5v0_params track_ref_5v0_params`
    (started 14:15:50 UTC)
  - the same with `--model unsplit` and no tag (started 14:03:23 UTC).
- **Comparison:** `python3 macros/gf180mcu_IOPadDiff2Single/verification/acceptance/compare_rows.py design_d2ssys unsplit`
  (full output below).

## Counts (114 rows; 15 Skip = tran, thd, enable)

| Run | Pass | Fail | Error | Skip |
| --- | ---: | ---: | ---: | ---: |
| unsplit (reference) | 98 | 1 | 0 | 15 |
| d2s_sys | 97 | 2 | 0 | 15 |

**Status changes:**
- **New Fail:** `ac` "Output impedance at 1 kHz, closed loop", max 10.305 Ohm against the 10 Ohm limit (unsplit 9.419).
  - Worst case: ff MOS / ss R / 125 C / 3.0 V (run_131): 10.305 Ohm, against 9.313 Ohm unsplit at the same corner.
  - Next highest: 3.3 V at 9.999 Ohm (9.165 unsplit), 5.5 V at 9.917 Ohm (9.419 unsplit).
  - The worst cases sit at the ff / ss / 125 C corner, already within 6 to 10 % of the limit before the split.
- **Fail in both:** `mm` "Output offset, mismatch" (known deviation, owner 11:45). Max 21.15 mV against 21.26 mV, min
  -24.2 mV against -13.0 mV. The draws are different because the device and instance names changed.

**Largest differences that do not change a status (d2s_sys against unsplit):**
- **Ring current:** up 1 to 3 % (3.3 V max 311.0 -> 314.6 uA; 5 V group max 353.2 -> 363.5 uA). This is consistent with
  the pull-down XPDH, which g2-output-pad measured at +0.7 / +2.4 uA (3.0 / 5.5 V) in 3165a258.
- **Systematic offset:** max 1.31 -> 1.68 mV at 3.3 V and 1.27 -> 1.70 mV at 3.0 V (limit 5 mV).
- **CMRR at 1 kHz:** min 88.9 -> 83.1 dB (limit 70 dB). PSRR DVDD at 1 kHz: min 65.8 -> 65.3 dB.
- **Output impedance at 1 MHz:** max 201.8 -> 204.9 Ohm (limit 300). Peaking (10 ... 300 pF): max 2.885 -> 2.951 dB (4 dB).
- **Off-state ring current:** typ about doubles, 0.43 -> 0.70 nA at 3.3 V and 0.70 -> 1.15 nA at 5 V (limits 1000 / 1515 nA).
- **Gain, bandwidth, phase margin, noise, drive, tracking:** within 0.1 to 0.8 %.

**Likely cause:**
- The split adds 5 devices to the pad part (check_split.py `ADDED`): XPIP / XPIN (inverter en_bdp), XPDH1 / XPDH2 (the
  pull-down on en_hvd), and **XPS**, a PMOS pass switch a -> ag (8u / 0.7u, gate en_bdp) in series with the output-stage
  gate drive.
- XPS's on-resistance in the class-AB gate path plausibly explains the output impedance, CMRR and offset shifts, and
  XPDH the ring current.
- This is an inference: I did not simulate the split without XPS.

## Full comparison output (compare_rows.py)

```
new (rows, pass, fail, error, skip): (114, 97, 2, 0, 15)
compared 99: identical 15, differing 84, skipped 15
differing by more than 0.1 % or in status: 55; largest relative change of the rest: 9.27e-04
#1 [dc_3v3] Output offset (systematic) (rel 27.70%, ref unsplit)
   ref: -5 mV | 0.018 mV | any | 0.039 mV | 5 mV | 1.314 mV | Pass ✅
   new: -5 mV | 0.021 mV | any | 0.043 mV | 5 mV | 1.678 mV | Pass ✅
#2 [dc_3v3] Integral nonlinearity (rel 5.87%, ref unsplit)
   ref: any | 0.147 mV | any | 0.370 mV | 10 mV | 2.556 mV | Pass ✅
   new: any | 0.148 mV | any | 0.370 mV | 10 mV | 2.706 mV | Pass ✅
#3 [dc_3v3] Ring current (rel 1.16%, ref unsplit)
   ref: any | 293.837 uA | any | 300.761 uA | 400 uA | 311.030 uA | Pass ✅
   new: any | 295.039 uA | any | 303.725 uA | 400 uA | 314.636 uA | Pass ✅
#5 [dc_3v3] Quiescent current, PMOS output device (rel 0.12%, ref unsplit)
   ref: 150 uA | 197.583 uA | any | 203.769 uA | 300 uA | 213.599 uA | Pass ✅
   new: 150 uA | 197.620 uA | any | 204.022 uA | 300 uA | 213.609 uA | Pass ✅
#8 [dc_3v0] Gain (rel 0.10%, ref unsplit)
   ref: 0.49 | 0.495261 | 0.5 | 0.499952 | 0.51 | 0.499978 | Pass ✅
   new: 0.49 | 0.494763 | 0.5 | 0.499951 | 0.51 | 0.499979 | Pass ✅
#9 [dc_3v0] Output offset (systematic) (rel 33.73%, ref unsplit)
   ref: -5 mV | 0.018 mV | any | 0.039 mV | 5 mV | 1.272 mV | Pass ✅
   new: -5 mV | 0.023 mV | any | 0.044 mV | 5 mV | 1.701 mV | Pass ✅
#10 [dc_3v0] Integral nonlinearity (report at 3.0 V, as IHP) (rel 3.08%, ref unsplit)
   ref: any | 0.251 mV | any | 0.843 mV | any | 7.474 mV | Pass ✅
   new: any | 0.252 mV | any | 0.869 mV | any | 7.474 mV | Pass ✅
#11 [dc_3v0] Ring current (report at 3.0 V, as IHP) (rel 0.90%, ref unsplit)
   ref: any | 285.112 uA | any | 292.613 uA | 400 uA | 301.835 uA | Pass ✅
   new: any | 286.818 uA | any | 294.448 uA | 400 uA | 304.548 uA | Pass ✅
#17 [dc_5v0] Output offset (systematic) (rel 13.46%, ref unsplit)
   ref: -5 mV | 0.019 mV | any | 0.044 mV | 5 mV | 1.776 mV | Pass ✅
   new: -5 mV | 0.020 mV | any | 0.047 mV | 5 mV | 2.015 mV | Pass ✅
#18 [dc_5v0] Integral nonlinearity (PROPOSED: 400 uA x 5.0/3.3; INL over the IHP +-1 V) (rel 3.67%, ref unsplit)
   ref: any | 0.109 mV | any | 0.174 mV | 10 mV | 2.396 mV | Pass ✅
   new: any | 0.109 mV | any | 0.174 mV | 10 mV | 2.484 mV | Pass ✅
#19 [dc_5v0] Ring current (PROPOSED: 400 uA x 5.0/3.3; INL over the IHP +-1 V) (rel 2.91%, ref unsplit)
   ref: any | 317.216 uA | any | 334.188 uA | 606 uA | 353.226 uA | Pass ✅
   new: any | 321.241 uA | any | 339.880 uA | 606 uA | 363.491 uA | Pass ✅
#27 [dc_iref] Ring current vs iref (rel 1.40%, ref unsplit)
   ref: any | 211.072 uA | any | 319.679 uA | any | 440.527 uA | Pass ✅
   new: any | 212.698 uA | any | 323.078 uA | any | 446.694 uA | Pass ✅
#29 [range] Offset vs vref (rel 30.00%, ref unsplit)
   ref: any | -2.762 mV | any | 0.010 mV | any | 0.735 mV | Pass ✅
   new: any | -2.688 mV | any | 0.013 mV | any | 0.905 mV | Pass ✅
#30 [range] INL vs vref (report) (rel 58.00%, ref unsplit)
   ref: any | 0.050 mV | any | 4.671 mV | any | 1043.500 mV | Pass ✅
   new: any | 0.021 mV | any | 4.657 mV | any | 1044.230 mV | Pass ✅
#32 [ac] Closed-loop gain at 1 kHz (rel 0.13%, ref unsplit)
   ref: -6.2 dB | -6.107 dB | -6.02 dB | -6.021 dB | -5.85 dB | -6.021 dB | Pass ✅
   new: -6.2 dB | -6.115 dB | -6.02 dB | -6.021 dB | -5.85 dB | -6.021 dB | Pass ✅
#33 [ac] Closed-loop -3 dB bandwidth (rel 0.13%, ref unsplit)
   ref: 1 MHz | 1.503 MHz | any | 1.913 MHz | any | 2.530 MHz | Pass ✅
   new: 1 MHz | 1.501 MHz | any | 1.911 MHz | any | 2.530 MHz | Pass ✅
#35 [ac] Phase margin (equivalent), 1 kOhm and 100 pF (rel 0.25%, ref unsplit)
   ref: 60 ° | 70.605 ° | any | 76.175 ° | any | 80.888 ° | Pass ✅
   new: 60 ° | 70.427 ° | any | 76.090 ° | any | 80.822 ° | Pass ✅
#36 [ac] PSRR DVDD at 1 kHz (-20 log (rel 0.81%, ref unsplit)
   ref: ngspice | PSRR_1k | 60 dB | 65.832 dB | any | 71.034 dB | any | 73.003 dB | Pass ✅
   new: ngspice | PSRR_1k | 60 dB | 65.301 dB | any | 70.903 dB | any | 72.796 dB | Pass ✅
#37 [ac] PSRR DVDD at 100 kHz (rel 0.46%, ref unsplit)
   ref: 25 dB | 29.345 dB | any | 31.194 dB | any | 33.007 dB | Pass ✅
   new: 25 dB | 29.209 dB | any | 31.062 dB | any | 32.892 dB | Pass ✅
#38 [ac] CMRR at 1 kHz (Acl - Acm) (rel 6.47%, ref unsplit)
   ref: 70 dB | 88.863 dB | any | 114.180 dB | any | 123.407 dB | Pass ✅
   new: 70 dB | 83.115 dB | any | 113.067 dB | any | 122.927 dB | Pass ✅
#39 [ac] Output impedance at 1 kHz, closed loop, load included (rel 9.41%, ref unsplit)
   ref: any | 0.104 Ω | any | 0.178 Ω | 10 Ω | 9.419 Ω | Pass ✅
   new: any | 0.105 Ω | any | 0.181 Ω | 10 Ω | 10.305 Ω | Fail ❌
#40 [ac] Output impedance at 1 MHz (rel 1.56%, ref unsplit)
   ref: any | 82.669 Ω | any | 131.857 Ω | 300 Ω | 201.790 Ω | Pass ✅
   new: any | 83.715 Ω | any | 133.812 Ω | 300 Ω | 204.930 Ω | Pass ✅
#41 [ac_load] Bandwidth, 10 ... 300 pF (rel 0.72%, ref unsplit)
   ref: 1 MHz | 1.503 MHz | any | 2.082 MHz | any | 2.877 MHz | Pass ✅
   new: 1 MHz | 1.499 MHz | any | 2.067 MHz | any | 2.872 MHz | Pass ✅
#42 [ac_load] Peaking, 10 ... 300 pF (rel 2.29%, ref unsplit)
   ref: any | -0.000 dB | any | 0.000 dB | 4 dB | 2.885 dB | Pass ✅
   new: any | 0.000 dB | any | 0.000 dB | 4 dB | 2.951 dB | Pass ✅
#43 [ac_load] Phase margin (equivalent), 10 ... 300 pF (stated) (rel 0.78%, ref unsplit)
   ref: any | 42.030 ° | any | 74.019 ° | any | 87.145 ° | Pass ✅
   new: any | 41.701 ° | any | 73.875 ° | any | 87.122 ° | Pass ✅
#44 [ac_1nF] Bandwidth, 1 nF (report) (rel 0.59%, ref unsplit)
   ref: any | 1.380 MHz | any | 1.516 MHz | any | 1.664 MHz | Pass ✅
   new: any | 1.373 MHz | any | 1.507 MHz | any | 1.655 MHz | Pass ✅
#45 [ac_1nF] Peaking, 1 nF (report) (rel 0.80%, ref unsplit)
   ref: any | 3.574 dB | any | 4.768 dB | any | 6.615 dB | Pass ✅
   new: any | 3.601 dB | any | 4.806 dB | any | 6.667 dB | Pass ✅
#46 [ac_1nF] Phase margin (equivalent), 1 nF (stated) (rel 0.69%, ref unsplit)
   ref: any | 26.980 ° | any | 33.606 ° | any | 38.688 ° | Pass ✅
   new: any | 26.793 ° | any | 33.439 ° | any | 38.540 ° | Pass ✅
#56 [noise] Output noise, 10 Hz - 10 MHz (rel 0.27%, ref unsplit)
   ref: any | 226.313 uV | any | 229.059 uV | 300 uV | 233.402 uV | Pass ✅
   new: any | 226.933 uV | any | 229.447 uV | 300 uV | 233.822 uV | Pass ✅
#58 [drive_3v3] Output low, vd = -vdbig, 1 kOhm to vterm (rel 0.31%, ref unsplit)
   ref: any | 0.654 V | any | 0.727 V | 0.9 V | 0.783 V | Pass ✅
   new: any | 0.656 V | any | 0.727 V | 0.9 V | 0.783 V | Pass ✅
#60 [drive_3v3] Short-circuit current, sinking (rel 0.31%, ref unsplit)
   ref: 20 mA | 27.717 mA | any | 41.753 mA | any | 60.692 mA | Pass ✅
   new: 20 mA | 27.631 mA | any | 41.682 mA | any | 60.636 mA | Pass ✅
#62 [drive_5v0] Output low, vd = -vdbig, 1 kOhm to vterm (PROPOSED, x 5.0/3.3) (rel 0.37%, ref unsplit)
   ref: any | 1.277 V | any | 1.322 V | 1.364 V | 1.349 V | Pass ✅
   new: any | 1.278 V | any | 1.322 V | 1.364 V | 1.354 V | Pass ✅
#65 [pd_3v3] Ring current, off (rel 104.48%, ref unsplit)
   ref: any | 0.223 nA | any | 0.432 nA | 1000 nA | 4.078 nA | Pass ✅
   new: any | 0.456 nA | any | 0.700 nA | 1000 nA | 4.514 nA | Pass ✅
#68 [pd_5v0] Ring current, off (PROPOSED 1 uA x 5.0/3.3) (rel 105.43%, ref unsplit)
   ref: any | 0.387 nA | any | 0.701 nA | 1515 nA | 5.971 nA | Pass ✅
   new: any | 0.795 nA | any | 1.153 nA | 1515 nA | 6.699 nA | Pass ✅
#79 [mm] Output offset, mismatch (rel 1476.69%, ref unsplit)
   ref: -20 mV | -12.987 mV | any | -0.236 mV | 20 mV | 21.264 mV | Fail ❌
   new: -20 mV | -24.217 mV | any | 3.249 mV | 20 mV | 21.153 mV | Fail ❌
#81 [mm] IqP, mismatch (rel 3.67%, ref unsplit)
   ref: 100 uA | 181.894 uA | any | 204.070 uA | 400 uA | 229.211 uA | Pass ✅
   new: 100 uA | 175.218 uA | any | 208.131 uA | 400 uA | 233.357 uA | Pass ✅
#86 [track_ideal_3v3] Gain, ideal 5 uA, 3.0 / 3.3 V (rel 0.10%, ref unsplit)
   ref: any | 0.495261 | any | 0.499953 | any | 0.499978 | Pass ✅
   new: any | 0.494763 | any | 0.499952 | any | 0.499978 | Pass ✅
#87 [track_ideal_3v3] Bandwidth, ideal 5 uA, 3.0 / 3.3 V (rel 0.13%, ref unsplit)
   ref: any | 1.506 MHz | any | 1.903 MHz | any | 2.496 MHz | Pass ✅
   new: any | 1.504 MHz | any | 1.901 MHz | any | 2.495 MHz | Pass ✅
#88 [track_ideal_3v3] Usable output swing (within 10 mV of the line), ideal 5 uA, 3.0 / 3.3 V (rel 0.27%, ref unsplit)
   ref: any | 1.058 V | any | 1.820 V | any | 2.320 V | Pass ✅
   new: any | 1.058 V | any | 1.815 V | any | 2.314 V | Pass ✅
#89 [track_ideal_3v3] Phase margin (equivalent), ideal 5 uA, 3.0 / 3.3 V (rel 0.25%, ref unsplit)
   ref: any | 70.605 ° | any | 75.857 ° | any | 80.254 ° | Pass ✅
   new: any | 70.427 ° | any | 75.736 ° | any | 80.189 ° | Pass ✅
#90 [track_ideal_3v3] Ring current, ideal 5 uA, 3.0 / 3.3 V (rel 1.16%, ref unsplit)
   ref: any | 285.112 uA | any | 296.752 uA | any | 311.030 uA | Pass ✅
   new: any | 286.818 uA | any | 298.299 uA | any | 314.636 uA | Pass ✅
#93 [track_ref_3v3] Gain, slot reference, 3.0 / 3.3 V (rel 0.14%, ref unsplit)
   ref: any | 0.494698 | any | 0.4999495 | any | 0.49998 | Pass ✅
   new: any | 0.494028 | any | 0.4999495 | any | 0.499982 | Pass ✅
#94 [track_ref_3v3] Bandwidth, slot reference, 3.0 / 3.3 V (rel 0.80%, ref unsplit)
   ref: any | 1.428 MHz | any | 1.926 MHz | any | 2.639 MHz | Pass ✅
   new: any | 1.426 MHz | any | 1.917 MHz | any | 2.618 MHz | Pass ✅
#95 [track_ref_3v3] Usable output swing (within 10 mV of the line), slot reference, 3.0 / 3.3 V (rel 0.68%, ref unsplit)
   ref: any | 1.083 V | any | 1.953 V | any | 2.344 V | Pass ✅
   new: any | 1.083 V | any | 1.953 V | any | 2.360 V | Pass ✅
#96 [track_ref_3v3] Phase margin (equivalent), slot reference, 3.0 / 3.3 V (rel 0.23%, ref unsplit)
   ref: any | 71.684 ° | any | 75.859 ° | any | 79.164 ° | Pass ✅
   new: any | 71.518 ° | any | 75.748 ° | any | 79.094 ° | Pass ✅
#97 [track_ref_3v3] Ring current, slot reference, 3.0 / 3.3 V (rel 0.80%, ref unsplit)
   ref: any | 211.985 uA | any | 299.008 uA | any | 433.449 uA | Pass ✅
   new: any | 213.687 uA | any | 301.061 uA | any | 436.046 uA | Pass ✅
#98 [track_ref_3v3] Output-stage quiescent current, slot reference, 3.0 / 3.3 V (rel 0.23%, ref unsplit)
   ref: any | 139.244 uA | any | 203.162 uA | any | 302.044 uA | Pass ✅
   new: any | 139.250 uA | any | 203.170 uA | any | 302.739 uA | Pass ✅
#101 [track_ideal_5v0] Bandwidth, ideal 5 uA, 5.0 / 5.5 V (rel 0.13%, ref unsplit)
   ref: any | 1.511 MHz | any | 1.924 MHz | any | 2.535 MHz | Pass ✅
   new: any | 1.509 MHz | any | 1.922 MHz | any | 2.535 MHz | Pass ✅
#102 [track_ideal_5v0] Usable output swing (within 10 mV of the line), ideal 5 uA, 5.0 / 5.5 V (rel 0.16%, ref unsplit)
   ref: any | 1.849 V | any | 2.186 V | any | 2.468 V | Pass ✅
   new: any | 1.846 V | any | 2.186 V | any | 2.471 V | Pass ✅
#103 [track_ideal_5v0] Phase margin (equivalent), ideal 5 uA, 5.0 / 5.5 V (rel 0.20%, ref unsplit)
   ref: any | 71.403 ° | any | 76.673 ° | any | 80.888 ° | Pass ✅
   new: any | 71.259 ° | any | 76.567 ° | any | 80.822 ° | Pass ✅
#104 [track_ideal_5v0] Ring current, ideal 5 uA, 5.0 / 5.5 V (rel 2.91%, ref unsplit)
   ref: any | 317.216 uA | any | 334.188 uA | any | 353.226 uA | Pass ✅
   new: any | 321.241 uA | any | 339.880 uA | any | 363.491 uA | Pass ✅
#108 [track_ref_5v0] Bandwidth, slot reference, 5.0 / 5.5 V (rel 0.49%, ref unsplit)
   ref: any | 1.444 MHz | any | 1.948 MHz | any | 2.671 MHz | Pass ✅
   new: any | 1.442 MHz | any | 1.945 MHz | any | 2.658 MHz | Pass ✅
#109 [track_ref_5v0] Usable output swing (within 10 mV of the line), slot reference, 5.0 / 5.5 V (rel 0.12%, ref unsplit)
   ref: any | 2.070 V | any | 2.167 V | any | 2.517 V | Pass ✅
   new: any | 2.070 V | any | 2.167 V | any | 2.514 V | Pass ✅
#110 [track_ref_5v0] Phase margin (equivalent), slot reference, 5.0 / 5.5 V (rel 0.20%, ref unsplit)
   ref: any | 72.615 ° | any | 76.711 ° | any | 79.826 ° | Pass ✅
   new: any | 72.470 ° | any | 76.608 ° | any | 79.755 ° | Pass ✅
#111 [track_ref_5v0] Ring current, slot reference, 5.0 / 5.5 V (rel 2.32%, ref unsplit)
   ref: any | 247.116 uA | any | 337.294 uA | any | 478.913 uA | Pass ✅
   new: any | 252.850 uA | any | 342.633 uA | any | 482.854 uA | Pass ✅
```

## Rerun with XPS 40u / 0.7u nf 5 (2026-12-03, started 15:00:26 UTC)

Merged migration a315b53d (XPS 40u nf 5, 94c63917). The pin-order and probe checks passed, and the netlist has `XPS a en_bdp
ag DVDD pfet_06v0 L=0.7u W=40u nf=5`. Same command, same 19 groups, `--tag d2ssys` (overwrites the XPS 8u run, which
stays in git at 9a1f520c).

| Run | Pass | Fail | Error | Skip |
| --- | ---: | ---: | ---: | ---: |
| unsplit | 98 | 1 | 0 | 15 |
| d2s_sys, XPS 8u (9a1f520c) | 97 | 2 | 0 | 15 |
| **d2s_sys, XPS 40u nf 5** | **98** | **1** | **0** | 15 |

**Status:**
- **Zout_1k:** Pass again, max 9.514 Ohm (unsplit 9.419; XPS 8u 10.305). This matches g2-output-pad's own sweep, 9.514 Ohm.
- **Offset under mismatch:** the only Fail, in both runs (known deviation): max 21.148 mV, min -24.222 mV.

**Rows that differ from unsplit by more than 0.1 % (43), the larger ones:**
- **Ring current:** +0.9 to +2.9 % (XPDH).
- **Systematic offset max:** 1.314 -> 1.378 mV (3.3 V), 1.272 -> 1.345 mV (3.0 V), 1.776 -> 1.820 mV (5 V); limit 5 mV.
  - These are much closer to unsplit than with XPS 8u (1.68 / 1.70 / 2.02 mV).
- **CMRR 1 kHz min:** 88.9 -> 87.6 dB (XPS 8u: 83.1).
- **PSRR DVDD 100 kHz min:** 29.35 -> 28.69 dB (limit 25). PSRR DVDD 1 kHz min: 65.83 -> 65.50 dB.
- **Output impedance:**
  - Zout_1MHz max: 201.8 -> 210.7 Ohm (limit 300).
  - Zout_1k typ: 0.178 -> 0.183 Ohm.
- **Peaking:**
  - Peaking (10 ... 300 pF) max: 2.885 -> 3.039 dB (limit 4).
  - Peaking (1 nF, report): 6.615 -> 6.766 dB.
- **Bandwidth:**
  - Closed-loop BW: down 0.7 to 0.8 %.
  - Bandwidth (10 ... 300 pF, 1 nF): down 1.7 to 2.0 %.
- **Phase margins:** down 0.2 to 0.8 degrees.
- **Ring current off:** typ about doubles, to 0.70 / 1.15 nA (limits 1000 / 1515 nA).
- **Noise, INL, drive:** within 0.15 to 1.1 %.

The bandwidth, Zout_1MHz and peaking changes are larger than with XPS 8u. That is plausibly the 5x larger XPS adding
capacitance at the output-stage gates ag (an inference, not simulated separately).

Full comparison: `python3 macros/gf180mcu_IOPadDiff2Single/verification/acceptance/compare_rows.py design_d2ssys unsplit`

```
new (rows, pass, fail, error, skip): (114, 98, 1, 0, 15)
compared 99: identical 16, differing 83, skipped 15
differing by more than 0.1 % or in status: 43; largest relative change of the rest: 8.53e-04
#1 [dc_3v3] Output offset (systematic) (rel 4.87%, ref unsplit)
   ref: -5 mV | 0.018 mV | any | 0.039 mV | 5 mV | 1.314 mV | Pass ✅
   new: -5 mV | 0.018 mV | any | 0.040 mV | 5 mV | 1.378 mV | Pass ✅
#2 [dc_3v3] Integral nonlinearity (rel 1.10%, ref unsplit)
   ref: any | 0.147 mV | any | 0.370 mV | 10 mV | 2.556 mV | Pass ✅
   new: any | 0.147 mV | any | 0.370 mV | 10 mV | 2.584 mV | Pass ✅
#3 [dc_3v3] Ring current (rel 1.16%, ref unsplit)
   ref: any | 293.837 uA | any | 300.761 uA | 400 uA | 311.030 uA | Pass ✅
   new: any | 295.024 uA | any | 303.723 uA | 400 uA | 314.634 uA | Pass ✅
#9 [dc_3v0] Output offset (systematic) (rel 5.74%, ref unsplit)
   ref: -5 mV | 0.018 mV | any | 0.039 mV | 5 mV | 1.272 mV | Pass ✅
   new: -5 mV | 0.019 mV | any | 0.041 mV | 5 mV | 1.345 mV | Pass ✅
#10 [dc_3v0] Integral nonlinearity (report at 3.0 V, as IHP) (rel 0.40%, ref unsplit)
   ref: any | 0.251 mV | any | 0.843 mV | any | 7.474 mV | Pass ✅
   new: any | 0.252 mV | any | 0.843 mV | any | 7.474 mV | Pass ✅
#11 [dc_3v0] Ring current (report at 3.0 V, as IHP) (rel 0.90%, ref unsplit)
   ref: any | 285.112 uA | any | 292.613 uA | 400 uA | 301.835 uA | Pass ✅
   new: any | 286.815 uA | any | 294.445 uA | 400 uA | 304.546 uA | Pass ✅
#17 [dc_5v0] Output offset (systematic) (rel 2.48%, ref unsplit)
   ref: -5 mV | 0.019 mV | any | 0.044 mV | 5 mV | 1.776 mV | Pass ✅
   new: -5 mV | 0.019 mV | any | 0.045 mV | 5 mV | 1.820 mV | Pass ✅
#18 [dc_5v0] Integral nonlinearity (PROPOSED: 400 uA x 5.0/3.3; INL over the IHP +-1 V) (rel 0.67%, ref unsplit)
   ref: any | 0.109 mV | any | 0.174 mV | 10 mV | 2.396 mV | Pass ✅
   new: any | 0.109 mV | any | 0.174 mV | 10 mV | 2.412 mV | Pass ✅
#19 [dc_5v0] Ring current (PROPOSED: 400 uA x 5.0/3.3; INL over the IHP +-1 V) (rel 2.91%, ref unsplit)
   ref: any | 317.216 uA | any | 334.188 uA | 606 uA | 353.226 uA | Pass ✅
   new: any | 321.229 uA | any | 339.879 uA | 606 uA | 363.489 uA | Pass ✅
#27 [dc_iref] Ring current vs iref (rel 1.40%, ref unsplit)
   ref: any | 211.072 uA | any | 319.679 uA | any | 440.527 uA | Pass ✅
   new: any | 212.697 uA | any | 323.075 uA | any | 446.685 uA | Pass ✅
#29 [range] Offset vs vref (rel 10.00%, ref unsplit)
   ref: any | -2.762 mV | any | 0.010 mV | any | 0.735 mV | Pass ✅
   new: any | -2.751 mV | any | 0.011 mV | any | 0.766 mV | Pass ✅
#30 [range] INL vs vref (report) (rel 10.00%, ref unsplit)
   ref: any | 0.050 mV | any | 4.671 mV | any | 1043.500 mV | Pass ✅
   new: any | 0.045 mV | any | 4.669 mV | any | 1044.150 mV | Pass ✅
#33 [ac] Closed-loop -3 dB bandwidth (rel 0.78%, ref unsplit)
   ref: 1 MHz | 1.503 MHz | any | 1.913 MHz | any | 2.530 MHz | Pass ✅
   new: 1 MHz | 1.493 MHz | any | 1.898 MHz | any | 2.517 MHz | Pass ✅
#35 [ac] Phase margin (equivalent), 1 kOhm and 100 pF (rel 0.33%, ref unsplit)
   ref: 60 ° | 70.605 ° | any | 76.175 ° | any | 80.888 ° | Pass ✅
   new: 60 ° | 70.374 ° | any | 75.960 ° | any | 80.694 ° | Pass ✅
#36 [ac] PSRR DVDD at 1 kHz (-20 log (rel 0.90%, ref unsplit)
   ref: ngspice | PSRR_1k | 60 dB | 65.832 dB | any | 71.034 dB | any | 73.003 dB | Pass ✅
   new: ngspice | PSRR_1k | 60 dB | 65.495 dB | any | 70.406 dB | any | 72.343 dB | Pass ✅
#37 [ac] PSRR DVDD at 100 kHz (rel 2.25%, ref unsplit)
   ref: 25 dB | 29.345 dB | any | 31.194 dB | any | 33.007 dB | Pass ✅
   new: 25 dB | 28.685 dB | any | 30.545 dB | any | 32.374 dB | Pass ✅
#38 [ac] CMRR at 1 kHz (Acl - Acm) (rel 1.44%, ref unsplit)
   ref: 70 dB | 88.863 dB | any | 114.180 dB | any | 123.407 dB | Pass ✅
   new: 70 dB | 87.586 dB | any | 113.941 dB | any | 123.182 dB | Pass ✅
#39 [ac] Output impedance at 1 kHz, closed loop, load included (rel 2.88%, ref unsplit)
   ref: any | 0.104 Ω | any | 0.178 Ω | 10 Ω | 9.419 Ω | Pass ✅
   new: any | 0.107 Ω | any | 0.183 Ω | 10 Ω | 9.514 Ω | Pass ✅
#40 [ac] Output impedance at 1 MHz (rel 4.60%, ref unsplit)
   ref: any | 82.669 Ω | any | 131.857 Ω | 300 Ω | 201.790 Ω | Pass ✅
   new: any | 86.298 Ω | any | 137.919 Ω | 300 Ω | 210.744 Ω | Pass ✅
#41 [ac_load] Bandwidth, 10 ... 300 pF (rel 1.68%, ref unsplit)
   ref: 1 MHz | 1.503 MHz | any | 2.082 MHz | any | 2.877 MHz | Pass ✅
   new: 1 MHz | 1.483 MHz | any | 2.047 MHz | any | 2.869 MHz | Pass ✅
#42 [ac_load] Peaking, 10 ... 300 pF (rel 5.34%, ref unsplit)
   ref: any | -0.000 dB | any | 0.000 dB | 4 dB | 2.885 dB | Pass ✅
   new: any | -0.000 dB | any | 0.000 dB | 4 dB | 3.039 dB | Pass ✅
#43 [ac_load] Phase margin (equivalent), 10 ... 300 pF (stated) (rel 1.81%, ref unsplit)
   ref: any | 42.030 ° | any | 74.019 ° | any | 87.145 ° | Pass ✅
   new: any | 41.269 ° | any | 73.648 ° | any | 87.127 ° | Pass ✅
#44 [ac_1nF] Bandwidth, 1 nF (report) (rel 2.04%, ref unsplit)
   ref: any | 1.380 MHz | any | 1.516 MHz | any | 1.664 MHz | Pass ✅
   new: any | 1.352 MHz | any | 1.485 MHz | any | 1.632 MHz | Pass ✅
#45 [ac_1nF] Peaking, 1 nF (report) (rel 2.55%, ref unsplit)
   ref: any | 3.574 dB | any | 4.768 dB | any | 6.615 dB | Pass ✅
   new: any | 3.665 dB | any | 4.879 dB | any | 6.766 dB | Pass ✅
#46 [ac_1nF] Phase margin (equivalent), 1 nF (stated) (rel 1.91%, ref unsplit)
   ref: any | 26.980 ° | any | 33.606 ° | any | 38.688 ° | Pass ✅
   new: any | 26.465 ° | any | 33.153 ° | any | 38.270 ° | Pass ✅
#56 [noise] Output noise, 10 Hz - 10 MHz (rel 0.45%, ref unsplit)
   ref: any | 226.313 uV | any | 229.059 uV | 300 uV | 233.402 uV | Pass ✅
   new: any | 227.332 uV | any | 230.033 uV | 300 uV | 234.278 uV | Pass ✅
#58 [drive_3v3] Output low, vd = -vdbig, 1 kOhm to vterm (rel 0.15%, ref unsplit)
   ref: any | 0.654 V | any | 0.727 V | 0.9 V | 0.783 V | Pass ✅
   new: any | 0.655 V | any | 0.727 V | 0.9 V | 0.783 V | Pass ✅
#65 [pd_3v3] Ring current, off (rel 104.48%, ref unsplit)
   ref: any | 0.223 nA | any | 0.432 nA | 1000 nA | 4.078 nA | Pass ✅
   new: any | 0.456 nA | any | 0.700 nA | 1000 nA | 4.514 nA | Pass ✅
#68 [pd_5v0] Ring current, off (PROPOSED 1 uA x 5.0/3.3) (rel 105.43%, ref unsplit)
   ref: any | 0.387 nA | any | 0.701 nA | 1515 nA | 5.971 nA | Pass ✅
   new: any | 0.795 nA | any | 1.153 nA | 1515 nA | 6.698 nA | Pass ✅
#79 [mm] Output offset, mismatch (rel 1475.00%, ref unsplit)
   ref: -20 mV | -12.987 mV | any | -0.236 mV | 20 mV | 21.264 mV | Fail ❌
   new: -20 mV | -24.222 mV | any | 3.245 mV | 20 mV | 21.148 mV | Fail ❌
#81 [mm] IqP, mismatch (rel 3.67%, ref unsplit)
   ref: 100 uA | 181.894 uA | any | 204.070 uA | 400 uA | 229.211 uA | Pass ✅
   new: 100 uA | 175.215 uA | any | 208.127 uA | 400 uA | 233.354 uA | Pass ✅
#87 [track_ideal_3v3] Bandwidth, ideal 5 uA, 3.0 / 3.3 V (rel 0.74%, ref unsplit)
   ref: any | 1.506 MHz | any | 1.903 MHz | any | 2.496 MHz | Pass ✅
   new: any | 1.497 MHz | any | 1.889 MHz | any | 2.478 MHz | Pass ✅
#89 [track_ideal_3v3] Phase margin (equivalent), ideal 5 uA, 3.0 / 3.3 V (rel 0.33%, ref unsplit)
   ref: any | 70.605 ° | any | 75.857 ° | any | 80.254 ° | Pass ✅
   new: any | 70.374 ° | any | 75.636 ° | any | 80.060 ° | Pass ✅
#90 [track_ideal_3v3] Ring current, ideal 5 uA, 3.0 / 3.3 V (rel 1.16%, ref unsplit)
   ref: any | 285.112 uA | any | 296.752 uA | any | 311.030 uA | Pass ✅
   new: any | 286.815 uA | any | 298.238 uA | any | 314.634 uA | Pass ✅
#94 [track_ref_3v3] Bandwidth, slot reference, 3.0 / 3.3 V (rel 1.09%, ref unsplit)
   ref: any | 1.428 MHz | any | 1.926 MHz | any | 2.639 MHz | Pass ✅
   new: any | 1.417 MHz | any | 1.905 MHz | any | 2.613 MHz | Pass ✅
#96 [track_ref_3v3] Phase margin (equivalent), slot reference, 3.0 / 3.3 V (rel 0.39%, ref unsplit)
   ref: any | 71.684 ° | any | 75.859 ° | any | 79.164 ° | Pass ✅
   new: any | 71.402 ° | any | 75.655 ° | any | 78.975 ° | Pass ✅
#97 [track_ref_3v3] Ring current, slot reference, 3.0 / 3.3 V (rel 0.80%, ref unsplit)
   ref: any | 211.985 uA | any | 299.008 uA | any | 433.449 uA | Pass ✅
   new: any | 213.685 uA | any | 301.059 uA | any | 435.479 uA | Pass ✅
#101 [track_ideal_5v0] Bandwidth, ideal 5 uA, 5.0 / 5.5 V (rel 0.73%, ref unsplit)
   ref: any | 1.511 MHz | any | 1.924 MHz | any | 2.535 MHz | Pass ✅
   new: any | 1.503 MHz | any | 1.910 MHz | any | 2.522 MHz | Pass ✅
#103 [track_ideal_5v0] Phase margin (equivalent), ideal 5 uA, 5.0 / 5.5 V (rel 0.32%, ref unsplit)
   ref: any | 71.403 ° | any | 76.673 ° | any | 80.888 ° | Pass ✅
   new: any | 71.178 ° | any | 76.440 ° | any | 80.694 ° | Pass ✅
#104 [track_ideal_5v0] Ring current, ideal 5 uA, 5.0 / 5.5 V (rel 2.91%, ref unsplit)
   ref: any | 317.216 uA | any | 334.188 uA | any | 353.226 uA | Pass ✅
   new: any | 321.229 uA | any | 339.879 uA | any | 363.489 uA | Pass ✅
#108 [track_ref_5v0] Bandwidth, slot reference, 5.0 / 5.5 V (rel 0.87%, ref unsplit)
   ref: any | 1.444 MHz | any | 1.948 MHz | any | 2.671 MHz | Pass ✅
   new: any | 1.434 MHz | any | 1.931 MHz | any | 2.653 MHz | Pass ✅
#110 [track_ref_5v0] Phase margin (equivalent), slot reference, 5.0 / 5.5 V (rel 0.37%, ref unsplit)
   ref: any | 72.615 ° | any | 76.711 ° | any | 79.826 ° | Pass ✅
   new: any | 72.345 ° | any | 76.481 ° | any | 79.637 ° | Pass ✅
#111 [track_ref_5v0] Ring current, slot reference, 5.0 / 5.5 V (rel 2.32%, ref unsplit)
   ref: any | 247.116 uA | any | 337.294 uA | any | 478.913 uA | Pass ✅
   new: any | 252.850 uA | any | 342.632 uA | any | 482.633 uA | Pass ✅
```
