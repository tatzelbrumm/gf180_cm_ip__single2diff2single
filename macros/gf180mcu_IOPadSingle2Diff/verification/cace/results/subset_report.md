## 1. Counts per view

| View | Cases run (of 41) | Rows pass | Rows fail | Rows not run |
| --- | ---: | ---: | ---: | ---: |
| schematic | 41 | 233 | 2 | 0 |
| rcx | 41 | 228 | 7 | 0 |
| rcxpadc | 8 | 80 | 0 | 155 |

## 2. Worst case per figure

| Group | Row | Unit | Min | Max | schematic: worst (case: MOS/R/T/DVDD), pass / fail | rcx: worst (case: MOS/R/T/DVDD), pass / fail | rcxpadc: worst (case: MOS/R/T/DVDD), pass / fail |
| --- | --- | --- | ---: | ---: | --- | --- | --- |
| dc_3v3_params | Gain |  | 1.99 | 2.01 | 2.002 (S02: ss/ss/-40/3.0), 5 / 0 | 2.001 (S02: ss/ss/-40/3.0), 5 / 0 | not run |
| dc_3v3_params | Input offset (systematic) | mV | -1 | 1 | -0.0002741 (S05: ff/ss/125/3.3), 5 / 0 | -0.07413 (S02: ss/ss/-40/3.0), 5 / 0 | not run |
| dc_3v3_params | Integral nonlinearity over u = +-0.35 V | mV | - | 2 | 4.313 (S02: ss/ss/-40/3.0), 3 / 2 | 4.378 (S02: ss/ss/-40/3.0), 3 / 2 | not run |
| dc_3v3_params | Output common-mode error | mV | -30 | 30 | -17.09 (S03: fs/ss/125/3.0), 5 / 0 | 36.11 (S02: ss/ss/-40/3.0), 4 / 1 | not run |
| dc_3v3_params | Ring current | uA | - | 135 | 97.41 (S05: ff/ss/125/3.3), 5 / 0 | 97.4 (S05: ff/ss/125/3.3), 5 / 0 | not run |
| dc_3v3_params | Pad 3.3 V supply current | uA | - | - | 0 (S01: typical/typical/27/3.3), 5 / 0 | 0 (S01: typical/typical/27/3.3), 5 / 0 | not run |
| dc_5v0_params | Gain |  | 1.99 | 2.01 | 1.998 (S08: sf/ss/-40/5.5), 4 / 0 | 1.998 (S08: sf/ss/-40/5.5), 4 / 0 | not run |
| dc_5v0_params | Input offset (systematic) | mV | -1 | 1 | 8.079e-06 (S06: typical/typical/27/5.0), 4 / 0 | -0.07397 (S08: sf/ss/-40/5.5), 4 / 0 | not run |
| dc_5v0_params | Integral nonlinearity over u = +-0.35 V | mV | - | 2 | 0.7487 (S07: ss/ss/125/5.5), 4 / 0 | 0.3532 (S07: ss/ss/125/5.5), 4 / 0 | not run |
| dc_5v0_params | Output common-mode error | mV | -30 | 30 | 15.47 (S08: sf/ss/-40/5.5), 4 / 0 | 57.49 (S08: sf/ss/-40/5.5), 1 / 3 | not run |
| dc_5v0_params | Ring current (PROPOSED 135 uA x 5.0/3.3) | uA | - | 205 | 106.7 (S09: ff/typical/-40/5.5), 4 / 0 | 106.7 (S09: ff/typical/-40/5.5), 4 / 0 | not run |
| dc_5v0_params | Pad 3.3 V supply current | uA | - | - | 0 (S06: typical/typical/27/5.0), 4 / 0 | 0 (S06: typical/typical/27/5.0), 4 / 0 | not run |
| dc_iref_params | Gain vs iref |  | 1.99 | 2.01 | 2 (S10: ss/typical/27/3.3), 1 / 0 | 2 (S10: ss/typical/27/3.3), 1 / 0 | not run |
| dc_iref_params | Input offset vs iref | mV | -1 | 1 | 4.505e-06 (S10: ss/typical/27/3.3), 1 / 0 | -0.08632 (S10: ss/typical/27/3.3), 1 / 0 | not run |
| dc_iref_params | INL vs iref | mV | - | - | 0.6645 (S10: ss/typical/27/3.3), 1 / 0 | 0.4846 (S10: ss/typical/27/3.3), 1 / 0 | not run |
| dc_iref_params | Output CM error vs iref | mV | -30 | 30 | -14.57 (S10: ss/typical/27/3.3), 1 / 0 | 37.69 (S10: ss/typical/27/3.3), 0 / 1 | not run |
| dc_iref_params | Ring current vs iref | uA | - | - | 133.1 (S10: ss/typical/27/3.3), 1 / 0 | 133 (S10: ss/typical/27/3.3), 1 / 0 | not run |
| dc_iref_params | VDD current vs iref | uA | - | - | 0 (S10: ss/typical/27/3.3), 1 / 0 | 0 (S10: ss/typical/27/3.3), 1 / 0 | not run |
| range_params | Gain vs vref and vcm |  | - | - | 3.168 (S11: ss/typical/-40/3.0), 1 / 0 | 3.216 (S11: ss/typical/-40/3.0), 1 / 0 | not run |
| range_params | INL vs vref and vcm (report) | mV | - | - | 114 (S11: ss/typical/-40/3.0), 1 / 0 | 116 (S11: ss/typical/-40/3.0), 1 / 0 | not run |
| range_params | Output CM error vs vref and vcm (report) | mV | - | - | -123.2 (S11: ss/typical/-40/3.0), 1 / 0 | -94.09 (S11: ss/typical/-40/3.0), 1 / 0 | not run |
| window_3v3_params | Input range, low end (vref - 0.35 V) | V | - | 0.15 | 0.122 (S13: ss/typical/125/3.0), 2 / 0 | 0.09618 (S13: ss/typical/125/3.0), 2 / 0 | not run |
| window_3v3_params | Input range, high end (vref + 0.35 V) | V | 0.85 | - | 0.922 (S13: ss/typical/125/3.0), 2 / 0 | 0.953 (S13: ss/typical/125/3.0), 2 / 0 | not run |
| window_5v0_params | Input range, low end (vref - 0.35 V) | V | - | 0.408 | 0.383 (S15: ss/typical/125/5.5), 2 / 0 | 0.343 (S15: ss/typical/125/5.5), 2 / 0 | not run |
| window_5v0_params | Input range, high end (vref + 0.35 V) | V | 1.108 | - | 1.156 (S15: ss/typical/125/5.5), 2 / 0 | 1.2 (S15: ss/typical/125/5.5), 2 / 0 | not run |
| ac_params | Closed-loop gain at 1 kHz | dB | - | - | 6.018 (S16: typical/typical/27/3.3), 8 / 0 | 6.019 (S19: ss/ff/125/5.0), 8 / 0 | 6.019 (S19: ss/ff/125/5.0), 8 / 0 |
| ac_params | Closed-loop -3 dB bandwidth | MHz | 1 | - | 1.91 (S18: ss/ss/-40/3.3), 8 / 0 | 1.669 (S18: ss/ss/-40/3.3), 8 / 0 | 1.669 (S18: ss/ss/-40/3.3), 8 / 0 |
| ac_params | Phase margin, differential (equivalent) | ° | 60 | - | 88.25 (S19: ss/ff/125/5.0), 8 / 0 | 87.53 (S19: ss/ff/125/5.0), 8 / 0 | 87.53 (S19: ss/ff/125/5.0), 8 / 0 |
| ac_params | Phase margin, common mode (equivalent) | ° | 55 | - | 70.92 (S20: sf/ff/125/3.0), 8 / 0 | 69.42 (S20: sf/ff/125/3.0), 8 / 0 | 69.41 (S20: sf/ff/125/3.0), 8 / 0 |
| ac_params | PSRR DVDD at 1 kHz, input-referred | dB | 60 | - | 122.9 (S21: ss/ss/125/3.0), 8 / 0 | 104 (S23: ff/ss/-40/5.5), 8 / 0 | 104.3 (S23: ff/ss/-40/5.5), 8 / 0 |
| ac_params | PSRR DVDD at 100 kHz, input-referred | dB | - | - | 85.08 (S23: ff/ss/-40/5.5), 8 / 0 | 83.33 (S19: ss/ff/125/5.0), 8 / 0 | 83.33 (S19: ss/ff/125/5.0), 8 / 0 |
| ac_params | PSRR DVSS at 1 kHz, input-referred | dB | 60 | - | 123.4 (S21: ss/ss/125/3.0), 8 / 0 | 106.9 (S23: ff/ss/-40/5.5), 8 / 0 | 107.2 (S23: ff/ss/-40/5.5), 8 / 0 |
| ac_params | PSRR DVSS at 100 kHz, input-referred | dB | - | - | 83.99 (S23: ff/ss/-40/5.5), 8 / 0 | 81.95 (S20: sf/ff/125/3.0), 8 / 0 | 81.93 (S20: sf/ff/125/3.0), 8 / 0 |
| ac_params | CMRR at 1 kHz (pad and vref together) | dB | 70 | - | 117.1 (S21: ss/ss/125/3.0), 8 / 0 | 112.1 (S22: ss/ss/-40/3.0), 8 / 0 | 112.3 (S22: ss/ss/-40/3.0), 8 / 0 |
| ac_params | Output CM response to DVDD at 1 kHz | dB | - | -30 | -37.75 (S22: ss/ss/-40/3.0), 8 / 0 | -35.91 (S22: ss/ss/-40/3.0), 8 / 0 | -35.85 (S22: ss/ss/-40/3.0), 8 / 0 |
| noise_params | Input noise density at 1 kHz | nV/rtHz | - | 1000 | 630.2 (S25: ss/typical/-40/-), 3 / 0 | 628.9 (S25: ss/typical/-40/-), 3 / 0 | not run |
| noise_params | Input noise density at 100 kHz | nV/rtHz | - | 250 | 138.3 (S25: ss/typical/-40/-), 3 / 0 | 138.9 (S25: ss/typical/-40/-), 3 / 0 | not run |
| noise_params | Differential output noise, 10 Hz - 10 MHz | uV | - | 1000 | 473.6 (S26: ff/typical/125/-), 3 / 0 | 451.6 (S26: ff/typical/125/-), 3 / 0 | not run |
| tran_params | Rise time 10-90 % | ns | - | - | 182.8 (S28: ss/ss/-40/3.0), 3 / 0 | 208.8 (S28: ss/ss/-40/3.0), 3 / 0 | not run |
| tran_params | Settling time to 1 % | ns | - | 1000 | 383.6 (S28: ss/ss/-40/3.0), 3 / 0 | 438.1 (S28: ss/ss/-40/3.0), 3 / 0 | not run |
| tran_params | Overshoot | % | - | 5 | 4.202e-06 (S29: ff/ff/125/5.5), 3 / 0 | 0 (S27: typical/typical/27/3.0), 3 / 0 | not run |
| tran_params | Largest output CM deviation during the step | mV | - | 50 | 32.47 (S29: ff/ff/125/5.5), 3 / 0 | 37.97 (S28: ss/ss/-40/3.0), 3 / 0 | not run |
| enable_params | Enable time | us | - | 3 | 1.164 (S32: ff/ff/125/5.5), 3 / 0 | 1.271 (S32: ff/ff/125/5.5), 3 / 0 | not run |
| enable_params | Output CM glitch, high | V | - | - | 0.486 (S32: ff/ff/125/5.5), 3 / 0 | 0.445 (S32: ff/ff/125/5.5), 3 / 0 | not run |
| enable_params | Output CM glitch, low | V | - | - | -0.01751 (S30: typical/typical/27/3.0), 3 / 0 | -0.01183 (S32: ff/ff/125/5.5), 3 / 0 | not run |
| enable_params | Differential output at the end (ideal 0.5 V) | V | - | - | 0.502 (S31: ss/ss/-40/3.0), 3 / 0 | 0.501 (S31: ss/ss/-40/3.0), 3 / 0 | not run |
| enable_params | Ring current, enabled | uA | - | - | 104.4 (S32: ff/ff/125/5.5), 3 / 0 | 104.4 (S32: ff/ff/125/5.5), 3 / 0 | not run |
| pd_3v3_params | Ring current, off | nA | - | 1000 | 1.966 (S34: ff/typical/125/3.3), 2 / 0 | 10.97 (S34: ff/typical/125/3.3), 2 / 0 | not run |
| pd_3v3_params | VDD current, off | nA | - | 100 | 0.0033 (S33: typical/typical/27/3.3), 2 / 0 | 0.0033 (S33: typical/typical/27/3.3), 2 / 0 | not run |
| pd_3v3_params | Pad leakage, off | nA | -100 | 100 | 7.727 (S34: ff/typical/125/3.3), 2 / 0 | 7.74 (S34: ff/typical/125/3.3), 2 / 0 | not run |
| pd_3v3_params | Differential output, off | mV | -1 | 1 | 0.001874 (S34: ff/typical/125/3.3), 2 / 0 | 0.01257 (S34: ff/typical/125/3.3), 2 / 0 | not run |
| pd_3v3_params | Output common mode - vcm, off | mV | -1 | 1 | -0.0002933 (S34: ff/typical/125/3.3), 2 / 0 | -0.003353 (S33: typical/typical/27/3.3), 2 / 0 | not run |
| pd_5v0_params | Ring current, off (PROPOSED 1 uA x 5.0/3.3) | nA | - | 1515 | 3.739 (S36: ff/typical/125/5.5), 2 / 0 | 19.44 (S36: ff/typical/125/5.5), 2 / 0 | not run |
| pd_5v0_params | VDD current, off | nA | - | 100 | 0.0033 (S35: ff/typical/125/5.5), 2 / 0 | 0.0033 (S35: ff/typical/125/5.5), 2 / 0 | not run |
| pd_5v0_params | Pad leakage, off | nA | -100 | 100 | 10.18 (S35: ff/typical/125/5.5), 2 / 0 | 10.19 (S35: ff/typical/125/5.5), 2 / 0 | not run |
| pd_5v0_params | Differential output, off | mV | -1 | 1 | 0.001311 (S35: ff/typical/125/5.5), 2 / 0 | 0.009862 (S35: ff/typical/125/5.5), 2 / 0 | not run |
| pd_5v0_params | Output common mode - vcm, off | mV | -1 | 1 | 0.001774 (S36: ff/typical/125/5.5), 2 / 0 | 0.01266 (S36: ff/typical/125/5.5), 2 / 0 | not run |
| fault_params | Pad current under fault (report: first criterion 3) | mA | - | - | 4.895 (S37: ff/typical/125/5.5), 2 / 0 | 4.884 (S37: ff/typical/125/5.5), 2 / 0 | not run |
| fault_params | Ring current under fault | mA | - | - | -4.895 (S37: ff/typical/125/5.5), 2 / 0 | -4.884 (S37: ff/typical/125/5.5), 2 / 0 | not run |
| fault_params | DVDD under fault | V | - | - | 5.5 (S38: ss/typical/27/5.5), 2 / 0 | 5.5 (S38: ss/typical/27/5.5), 2 / 0 | not run |
| fault_params | Higher output under fault | V | - | - | 4.695 (S38: ss/typical/27/5.5), 2 / 0 | 4.794 (S38: ss/typical/27/5.5), 2 / 0 | not run |
| fault_params | Lower output under fault | V | - | - | 0.293 (S38: ss/typical/27/5.5), 2 / 0 | 0.305 (S38: ss/typical/27/5.5), 2 / 0 | not run |
| track_ref_3v3_params | Gain, slot reference, 3.0 / 3.3 V |  | - | - | 1.999 (S39: typical/typical/27/3.3), 2 / 0 | 1.999 (S39: typical/typical/27/3.3), 2 / 0 | not run |
| track_ref_3v3_params | Bandwidth, slot reference, 3.0 / 3.3 V | MHz | - | - | 3.029 (S41: ff/ff/125/3.3), 2 / 0 | 2.678 (S41: ff/ff/125/3.3), 2 / 0 | not run |
| track_ref_3v3_params | Usable input swing (linear to 1 mV), slot reference, 3.0 / 3.3 V | V | - | - | 1.279 (S39: typical/typical/27/3.3), 2 / 0 | 1.362 (S39: typical/typical/27/3.3), 2 / 0 | not run |
| track_ref_3v3_params | Phase margin (equivalent), slot reference, 3.0 / 3.3 V | ° | - | - | 89.03 (S39: typical/typical/27/3.3), 2 / 0 | 89.03 (S39: typical/typical/27/3.3), 2 / 0 | not run |
| track_ref_3v3_params | Ring current, slot reference, 3.0 / 3.3 V | uA | - | - | 129.9 (S41: ff/ff/125/3.3), 2 / 0 | 129.8 (S41: ff/ff/125/3.3), 2 / 0 | not run |
| track_ref_3v3_params | Reference current itself, slot reference, 3.0 / 3.3 V (reported, never limited) | uA | - | - | 6.7 (S41: ff/ff/125/3.3), 2 / 0 | 6.7 (S41: ff/ff/125/3.3), 2 / 0 | not run |
| track_ref_5v0_params | Gain, slot reference, 5.0 / 5.5 V |  | - | - | 1.999 (S40: typical/typical/27/5.0), 1 / 0 | 1.999 (S40: typical/typical/27/5.0), 1 / 0 | not run |
| track_ref_5v0_params | Bandwidth, slot reference, 5.0 / 5.5 V | MHz | - | - | 2.358 (S40: typical/typical/27/5.0), 1 / 0 | 2.073 (S40: typical/typical/27/5.0), 1 / 0 | not run |
| track_ref_5v0_params | Usable input swing (linear to 1 mV), slot reference, 5.0 / 5.5 V | V | - | - | 1.267 (S40: typical/typical/27/5.0), 1 / 0 | 1.357 (S40: typical/typical/27/5.0), 1 / 0 | not run |
| track_ref_5v0_params | Phase margin (equivalent), slot reference, 5.0 / 5.5 V | ° | - | - | 88.96 (S40: typical/typical/27/5.0), 1 / 0 | 88.97 (S40: typical/typical/27/5.0), 1 / 0 | not run |
| track_ref_5v0_params | Ring current, slot reference, 5.0 / 5.5 V | uA | - | - | 101.3 (S40: typical/typical/27/5.0), 1 / 0 | 101.2 (S40: typical/typical/27/5.0), 1 / 0 | not run |
| track_ref_5v0_params | Reference current itself, slot reference, 5.0 / 5.5 V (reported, never limited) | uA | - | - | 5 (S40: typical/typical/27/5.0), 1 / 0 | 5 (S40: typical/typical/27/5.0), 1 / 0 | not run |

## 3. Case by case

| Case | Row | Unit | Min | Max | schematic | rcx | rcxpadc |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| S01 | Gain |  | 1.99 | 2.01 | 2 | 2 | not run |
| S01 | Input offset (systematic) | mV | -1 | 1 | 3.602e-06 | -0.05471 | not run |
| S01 | Integral nonlinearity over u = +-0.35 V | mV | - | 2 | 0.1912 | 0.1738 | not run |
| S01 | Output common-mode error | mV | -30 | 30 | -3.157 | 26.71 | not run |
| S01 | Ring current | uA | - | 135 | 96.37 | 96.31 | not run |
| S01 | Pad 3.3 V supply current | uA | - | - | 0 | 0 | not run |
| S02 | Gain |  | 1.99 | 2.01 | 2.002 | 2.001 | not run |
| S02 | Input offset (systematic) | mV | -1 | 1 | 2.295e-06 | -0.07413 | not run |
| S02 | Integral nonlinearity over u = +-0.35 V | mV | - | 2 | 4.313 **Fail** | 4.378 **Fail** | not run |
| S02 | Output common-mode error | mV | -30 | 30 | -5.755 | 36.11 **Fail** | not run |
| S02 | Ring current | uA | - | 135 | 94.49 | 94.4 | not run |
| S02 | Pad 3.3 V supply current | uA | - | - | 0 | 0 | not run |
| S03 | Gain |  | 1.99 | 2.01 | 2 | 2 | not run |
| S03 | Input offset (systematic) | mV | -1 | 1 | -0.0001664 | -0.0529 | not run |
| S03 | Integral nonlinearity over u = +-0.35 V | mV | - | 2 | 0.4658 | 0.5332 | not run |
| S03 | Output common-mode error | mV | -30 | 30 | -17.09 | 17.26 | not run |
| S03 | Ring current | uA | - | 135 | 95.89 | 95.8 | not run |
| S03 | Pad 3.3 V supply current | uA | - | - | 0 | 0 | not run |
| S04 | Gain |  | 1.99 | 2.01 | 2.001 | 2.001 | not run |
| S04 | Input offset (systematic) | mV | -1 | 1 | 3.007e-06 | -0.05307 | not run |
| S04 | Integral nonlinearity over u = +-0.35 V | mV | - | 2 | 2.118 **Fail** | 2.225 **Fail** | not run |
| S04 | Output common-mode error | mV | -30 | 30 | -4.122 | 25.84 | not run |
| S04 | Ring current | uA | - | 135 | 94.49 | 94.4 | not run |
| S04 | Pad 3.3 V supply current | uA | - | - | 0 | 0 | not run |
| S05 | Gain |  | 1.99 | 2.01 | 2 | 2 | not run |
| S05 | Input offset (systematic) | mV | -1 | 1 | -0.0002741 | -0.05424 | not run |
| S05 | Integral nonlinearity over u = +-0.35 V | mV | - | 2 | 0.2324 | 0.2034 | not run |
| S05 | Output common-mode error | mV | -30 | 30 | -4.557 | 23.28 | not run |
| S05 | Ring current | uA | - | 135 | 97.41 | 97.4 | not run |
| S05 | Pad 3.3 V supply current | uA | - | - | 0 | 0 | not run |
| S06 | Gain |  | 1.99 | 2.01 | 1.999 | 2 | not run |
| S06 | Input offset (systematic) | mV | -1 | 1 | 8.079e-06 | -0.05479 | not run |
| S06 | Integral nonlinearity over u = +-0.35 V | mV | - | 2 | 0.1272 | 0.1044 | not run |
| S06 | Output common-mode error | mV | -30 | 30 | -0.1957 | 32.16 **Fail** | not run |
| S06 | Ring current (PROPOSED 135 uA x 5.0/3.3) | uA | - | 205 | 101.2 | 101.2 | not run |
| S06 | Pad 3.3 V supply current | uA | - | - | 0 | 0 | not run |
| S07 | Gain |  | 1.99 | 2.01 | 1.999 | 1.999 | not run |
| S07 | Input offset (systematic) | mV | -1 | 1 | 3.388e-06 | -0.05049 | not run |
| S07 | Integral nonlinearity over u = +-0.35 V | mV | - | 2 | 0.7487 | 0.3532 | not run |
| S07 | Output common-mode error | mV | -30 | 30 | -11.2 | 27.58 | not run |
| S07 | Ring current (PROPOSED 135 uA x 5.0/3.3) | uA | - | 205 | 101.3 | 101.1 | not run |
| S07 | Pad 3.3 V supply current | uA | - | - | 0 | 0 | not run |
| S08 | Gain |  | 1.99 | 2.01 | 1.998 | 1.998 | not run |
| S08 | Input offset (systematic) | mV | -1 | 1 | 5.964e-06 | -0.07397 | not run |
| S08 | Integral nonlinearity over u = +-0.35 V | mV | - | 2 | 0.1298 | 0.1083 | not run |
| S08 | Output common-mode error | mV | -30 | 30 | 15.47 | 57.49 **Fail** | not run |
| S08 | Ring current (PROPOSED 135 uA x 5.0/3.3) | uA | - | 205 | 105 | 104.9 | not run |
| S08 | Pad 3.3 V supply current | uA | - | - | 0 | 0 | not run |
| S09 | Gain |  | 1.99 | 2.01 | 1.998 | 1.999 | not run |
| S09 | Input offset (systematic) | mV | -1 | 1 | 7.665e-06 | -0.06396 | not run |
| S09 | Integral nonlinearity over u = +-0.35 V | mV | - | 2 | 0.1209 | 0.09584 | not run |
| S09 | Output common-mode error | mV | -30 | 30 | 11.71 | 47.43 **Fail** | not run |
| S09 | Ring current (PROPOSED 135 uA x 5.0/3.3) | uA | - | 205 | 106.7 | 106.7 | not run |
| S09 | Pad 3.3 V supply current | uA | - | - | 0 | 0 | not run |
| S10 | Gain vs iref |  | 1.99 | 2.01 | 2 | 2 | not run |
| S10 | Input offset vs iref | mV | -1 | 1 | 4.505e-06 | -0.08632 | not run |
| S10 | INL vs iref | mV | - | - | 0.6645 | 0.4846 | not run |
| S10 | Output CM error vs iref | mV | -30 | 30 | -14.57 | 37.69 **Fail** | not run |
| S10 | Ring current vs iref | uA | - | - | 133.1 | 133 | not run |
| S10 | VDD current vs iref | uA | - | - | 0 | 0 | not run |
| S11 | Gain vs vref and vcm |  | - | - | 3.168 | 3.216 | not run |
| S11 | INL vs vref and vcm (report) | mV | - | - | 114 | 116 | not run |
| S11 | Output CM error vs vref and vcm (report) | mV | - | - | -123.2 | -94.09 | not run |
| S12 | Input range, low end (vref - 0.35 V) | V | - | 0.15 | 0 | 0 | not run |
| S12 | Input range, high end (vref + 0.35 V) | V | 0.85 | - | 1.1 | 1.14 | not run |
| S13 | Input range, low end (vref - 0.35 V) | V | - | 0.15 | 0.122 | 0.09618 | not run |
| S13 | Input range, high end (vref + 0.35 V) | V | 0.85 | - | 0.922 | 0.953 | not run |
| S14 | Input range, low end (vref - 0.35 V) | V | - | 0.408 | 0.214 | 0.175 | not run |
| S14 | Input range, high end (vref + 0.35 V) | V | 1.108 | - | 1.335 | 1.376 | not run |
| S15 | Input range, low end (vref - 0.35 V) | V | - | 0.408 | 0.383 | 0.343 | not run |
| S15 | Input range, high end (vref + 0.35 V) | V | 1.108 | - | 1.156 | 1.2 | not run |
| S16 | Closed-loop gain at 1 kHz | dB | - | - | 6.018 | 6.018 | 6.018 |
| S16 | Closed-loop -3 dB bandwidth | MHz | 1 | - | 2.343 | 2.06 | 2.061 |
| S16 | Phase margin, differential (equivalent) | ° | 60 | - | 89.03 | 89.03 | 89.03 |
| S16 | Phase margin, common mode (equivalent) | ° | 55 | - | 75.46 | 74.83 | 74.82 |
| S16 | PSRR DVDD at 1 kHz, input-referred | dB | 60 | - | 123.5 | 119.4 | 118.9 |
| S16 | PSRR DVDD at 100 kHz, input-referred | dB | - | - | 83.45 | 82.04 | 82.03 |
| S16 | PSRR DVSS at 1 kHz, input-referred | dB | 60 | - | 123.8 | 111.9 | 111.8 |
| S16 | PSRR DVSS at 100 kHz, input-referred | dB | - | - | 83.75 | 78.76 | 78.74 |
| S16 | CMRR at 1 kHz (pad and vref together) | dB | 70 | - | 117.6 | 114 | 114 |
| S16 | Output CM response to DVDD at 1 kHz | dB | - | -30 | -49.03 | -46.17 | -46.1 |
| S17 | Closed-loop gain at 1 kHz | dB | - | - | 6.017 | 6.018 | 6.018 |
| S17 | Closed-loop -3 dB bandwidth | MHz | 1 | - | 2.358 | 2.073 | 2.073 |
| S17 | Phase margin, differential (equivalent) | ° | 60 | - | 88.96 | 88.97 | 88.97 |
| S17 | Phase margin, common mode (equivalent) | ° | 55 | - | 75.73 | 75.03 | 75.02 |
| S17 | PSRR DVDD at 1 kHz, input-referred | dB | 60 | - | 124.6 | 115.3 | 115.7 |
| S17 | PSRR DVDD at 100 kHz, input-referred | dB | - | - | 84.64 | 83.11 | 83.11 |
| S17 | PSRR DVSS at 1 kHz, input-referred | dB | 60 | - | 123.8 | 118.3 | 118.4 |
| S17 | PSRR DVSS at 100 kHz, input-referred | dB | - | - | 83.75 | 78.79 | 78.77 |
| S17 | CMRR at 1 kHz (pad and vref together) | dB | 70 | - | 118.2 | 114.6 | 114.6 |
| S17 | Output CM response to DVDD at 1 kHz | dB | - | -30 | -58.7 | -50.43 | -50.31 |
| S18 | Closed-loop gain at 1 kHz | dB | - | - | 6.017 | 6.016 | 6.016 |
| S18 | Closed-loop -3 dB bandwidth | MHz | 1 | - | 1.91 | 1.669 | 1.669 |
| S18 | Phase margin, differential (equivalent) | ° | 60 | - | 89.43 | 89.83 | 89.83 |
| S18 | Phase margin, common mode (equivalent) | ° | 55 | - | 78.62 | 78.76 | 78.75 |
| S18 | PSRR DVDD at 1 kHz, input-referred | dB | 60 | - | 123.6 | 116.7 | 115.9 |
| S18 | PSRR DVDD at 100 kHz, input-referred | dB | - | - | 83.65 | 81.93 | 81.92 |
| S18 | PSRR DVSS at 1 kHz, input-referred | dB | 60 | - | 123.9 | 108.9 | 108.8 |
| S18 | PSRR DVSS at 100 kHz, input-referred | dB | - | - | 83.94 | 75.98 | 75.96 |
| S18 | CMRR at 1 kHz (pad and vref together) | dB | 70 | - | 117.8 | 113.2 | 113.3 |
| S18 | Output CM response to DVDD at 1 kHz | dB | - | -30 | -43.84 | -41.16 | -41.09 |
| S19 | Closed-loop gain at 1 kHz | dB | - | - | 6.018 | 6.019 | 6.019 |
| S19 | Closed-loop -3 dB bandwidth | MHz | 1 | - | 2.829 | 2.524 | 2.524 |
| S19 | Phase margin, differential (equivalent) | ° | 60 | - | 88.25 | 87.53 | 87.53 |
| S19 | Phase margin, common mode (equivalent) | ° | 55 | - | 71.62 | 69.82 | 69.81 |
| S19 | PSRR DVDD at 1 kHz, input-referred | dB | 60 | - | 124.6 | 120.3 | 120.5 |
| S19 | PSRR DVDD at 100 kHz, input-referred | dB | - | - | 84.56 | 83.33 | 83.33 |
| S19 | PSRR DVSS at 1 kHz, input-referred | dB | 60 | - | 123.6 | 121.4 | 121.4 |
| S19 | PSRR DVSS at 100 kHz, input-referred | dB | - | - | 83.56 | 81.55 | 81.53 |
| S19 | CMRR at 1 kHz (pad and vref together) | dB | 70 | - | 118 | 115 | 115 |
| S19 | Output CM response to DVDD at 1 kHz | dB | - | -30 | -66.04 | -56.16 | -56.03 |
| S20 | Closed-loop gain at 1 kHz | dB | - | - | 6.018 | 6.019 | 6.019 |
| S20 | Closed-loop -3 dB bandwidth | MHz | 1 | - | 2.886 | 2.57 | 2.571 |
| S20 | Phase margin, differential (equivalent) | ° | 60 | - | 88.35 | 87.66 | 87.65 |
| S20 | Phase margin, common mode (equivalent) | ° | 55 | - | 70.92 | 69.42 | 69.41 |
| S20 | PSRR DVDD at 1 kHz, input-referred | dB | 60 | - | 123 | 121.1 | 120.9 |
| S20 | PSRR DVDD at 100 kHz, input-referred | dB | - | - | 83.02 | 81.88 | 81.88 |
| S20 | PSRR DVSS at 1 kHz, input-referred | dB | 60 | - | 123.6 | 114.8 | 114.8 |
| S20 | PSRR DVSS at 100 kHz, input-referred | dB | - | - | 83.57 | 81.95 | 81.93 |
| S20 | CMRR at 1 kHz (pad and vref together) | dB | 70 | - | 117.3 | 114.2 | 114.2 |
| S20 | Output CM response to DVDD at 1 kHz | dB | - | -30 | -51.24 | -48.98 | -48.92 |
| S21 | Closed-loop gain at 1 kHz | dB | - | - | 6.018 | 6.017 | 6.017 |
| S21 | Closed-loop -3 dB bandwidth | MHz | 1 | - | 2.049 | 1.807 | 1.808 |
| S21 | Phase margin, differential (equivalent) | ° | 60 | - | 88.92 | 88.79 | 88.78 |
| S21 | Phase margin, common mode (equivalent) | ° | 55 | - | 75.28 | 74.39 | 74.39 |
| S21 | PSRR DVDD at 1 kHz, input-referred | dB | 60 | - | 122.9 | 119.5 | 119 |
| S21 | PSRR DVDD at 100 kHz, input-referred | dB | - | - | 82.87 | 81.51 | 81.51 |
| S21 | PSRR DVSS at 1 kHz, input-referred | dB | 60 | - | 123.4 | 111.9 | 111.9 |
| S21 | PSRR DVSS at 100 kHz, input-referred | dB | - | - | 83.4 | 77.09 | 77.07 |
| S21 | CMRR at 1 kHz (pad and vref together) | dB | 70 | - | 117.1 | 113.3 | 113.3 |
| S21 | Output CM response to DVDD at 1 kHz | dB | - | -30 | -43.92 | -42.11 | -42.06 |
| S22 | Closed-loop gain at 1 kHz | dB | - | - | 6.018 | 6.012 | 6.011 |
| S22 | Closed-loop -3 dB bandwidth | MHz | 1 | - | 1.912 | 1.671 | 1.671 |
| S22 | Phase margin, differential (equivalent) | ° | 60 | - | 89.46 | 89.89 | 89.89 |
| S22 | Phase margin, common mode (equivalent) | ° | 55 | - | 78.57 | 78.76 | 78.75 |
| S22 | PSRR DVDD at 1 kHz, input-referred | dB | 60 | - | 123.4 | 113.9 | 112.9 |
| S22 | PSRR DVDD at 100 kHz, input-referred | dB | - | - | 83.37 | 81.45 | 81.44 |
| S22 | PSRR DVSS at 1 kHz, input-referred | dB | 60 | - | 123.9 | 108.2 | 108.1 |
| S22 | PSRR DVSS at 100 kHz, input-referred | dB | - | - | 83.94 | 76.04 | 76.01 |
| S22 | CMRR at 1 kHz (pad and vref together) | dB | 70 | - | 117.6 | 112.1 | 112.3 |
| S22 | Output CM response to DVDD at 1 kHz | dB | - | -30 | -37.75 | -35.91 | -35.85 |
| S23 | Closed-loop gain at 1 kHz | dB | - | - | 6.011 | 6.013 | 6.013 |
| S23 | Closed-loop -3 dB bandwidth | MHz | 1 | - | 1.953 | 1.702 | 1.702 |
| S23 | Phase margin, differential (equivalent) | ° | 60 | - | 89.46 | 89.96 | 89.95 |
| S23 | Phase margin, common mode (equivalent) | ° | 55 | - | 79.09 | 79.27 | 79.26 |
| S23 | PSRR DVDD at 1 kHz, input-referred | dB | 60 | - | 125.1 | 104 | 104.3 |
| S23 | PSRR DVDD at 100 kHz, input-referred | dB | - | - | 85.08 | 83.3 | 83.3 |
| S23 | PSRR DVSS at 1 kHz, input-referred | dB | 60 | - | 124 | 106.9 | 107.2 |
| S23 | PSRR DVSS at 100 kHz, input-referred | dB | - | - | 83.99 | 76.3 | 76.27 |
| S23 | CMRR at 1 kHz (pad and vref together) | dB | 70 | - | 118.5 | 114.1 | 114.1 |
| S23 | Output CM response to DVDD at 1 kHz | dB | - | -30 | -46.93 | -40.73 | -40.63 |
| S24 | Input noise density at 1 kHz | nV/rtHz | - | 1000 | 552.1 | 551.4 | not run |
| S24 | Input noise density at 100 kHz | nV/rtHz | - | 250 | 136.1 | 136.5 | not run |
| S24 | Differential output noise, 10 Hz - 10 MHz | uV | - | 1000 | 459.9 | 438.5 | not run |
| S25 | Input noise density at 1 kHz | nV/rtHz | - | 1000 | 630.2 | 628.9 | not run |
| S25 | Input noise density at 100 kHz | nV/rtHz | - | 250 | 138.3 | 138.9 | not run |
| S25 | Differential output noise, 10 Hz - 10 MHz | uV | - | 1000 | 452.5 | 431.6 | not run |
| S26 | Input noise density at 1 kHz | nV/rtHz | - | 1000 | 485.7 | 485.4 | not run |
| S26 | Input noise density at 100 kHz | nV/rtHz | - | 250 | 136.3 | 136.7 | not run |
| S26 | Differential output noise, 10 Hz - 10 MHz | uV | - | 1000 | 473.6 | 451.6 | not run |
| S27 | Rise time 10-90 % | ns | - | - | 149.8 | 170.3 | not run |
| S27 | Settling time to 1 % | ns | - | 1000 | 315.7 | 359.7 | not run |
| S27 | Overshoot | % | - | 5 | 0 | 0 | not run |
| S27 | Largest output CM deviation during the step | mV | - | 50 | 16.88 | 26.93 | not run |
| S28 | Rise time 10-90 % | ns | - | - | 182.8 | 208.8 | not run |
| S28 | Settling time to 1 % | ns | - | 1000 | 383.6 | 438.1 | not run |
| S28 | Overshoot | % | - | 5 | 0 | 0 | not run |
| S28 | Largest output CM deviation during the step | mV | - | 50 | 17.8 | 37.97 | not run |
| S29 | Rise time 10-90 % | ns | - | - | 37.54 | 52.71 | not run |
| S29 | Settling time to 1 % | ns | - | 1000 | 80.68 | 113.3 | not run |
| S29 | Overshoot | % | - | 5 | 4.202e-06 | 0 | not run |
| S29 | Largest output CM deviation during the step | mV | - | 50 | 32.47 | 33.72 | not run |
| S30 | Enable time | us | - | 3 | 1.047 | 1.024 | not run |
| S30 | Output CM glitch, high | V | - | - | 0.163 | 0.194 | not run |
| S30 | Output CM glitch, low | V | - | - | -0.01751 | -0.002525 | not run |
| S30 | Differential output at the end (ideal 0.5 V) | V | - | - | 0.5 | 0.5 | not run |
| S30 | Ring current, enabled | uA | - | - | 95.58 | 95.52 | not run |
| S31 | Enable time | us | - | 3 | 1.032 | 0.9259 | not run |
| S31 | Output CM glitch, high | V | - | - | 0.138 | 0.166 | not run |
| S31 | Output CM glitch, low | V | - | - | -0.01094 | -4.543e-08 | not run |
| S31 | Differential output at the end (ideal 0.5 V) | V | - | - | 0.502 | 0.501 | not run |
| S31 | Ring current, enabled | uA | - | - | 94.49 | 94.4 | not run |
| S32 | Enable time | us | - | 3 | 1.164 | 1.271 | not run |
| S32 | Output CM glitch, high | V | - | - | 0.486 | 0.445 | not run |
| S32 | Output CM glitch, low | V | - | - | -0.008699 | -0.01183 | not run |
| S32 | Differential output at the end (ideal 0.5 V) | V | - | - | 0.5 | 0.5 | not run |
| S32 | Ring current, enabled | uA | - | - | 104.4 | 104.4 | not run |
| S33 | Ring current, off | nA | - | 1000 | 0.6265 | 7.802 | not run |
| S33 | VDD current, off | nA | - | 100 | 0.0033 | 0.0033 | not run |
| S33 | Pad leakage, off | nA | -100 | 100 | 0.02348 | 0.02348 | not run |
| S33 | Differential output, off | mV | -1 | 1 | -5.229e-07 | 0.008714 | not run |
| S33 | Output common mode - vcm, off | mV | -1 | 1 | -8.385e-05 | -0.003353 | not run |
| S34 | Ring current, off | nA | - | 1000 | 1.966 | 10.97 | not run |
| S34 | VDD current, off | nA | - | 100 | 0.0033 | 0.0033 | not run |
| S34 | Pad leakage, off | nA | -100 | 100 | 7.727 | 7.74 | not run |
| S34 | Differential output, off | mV | -1 | 1 | 0.001874 | 0.01257 | not run |
| S34 | Output common mode - vcm, off | mV | -1 | 1 | -0.0002933 | -0.0005445 | not run |
| S35 | Ring current, off (PROPOSED 1 uA x 5.0/3.3) | nA | - | 1515 | 2.68 | 18.04 | not run |
| S35 | VDD current, off | nA | - | 100 | 0.0033 | 0.0033 | not run |
| S35 | Pad leakage, off | nA | -100 | 100 | 10.18 | 10.19 | not run |
| S35 | Differential output, off | mV | -1 | 1 | 0.001311 | 0.009862 | not run |
| S35 | Output common mode - vcm, off | mV | -1 | 1 | 2.264e-05 | -0.001235 | not run |
| S36 | Ring current, off (PROPOSED 1 uA x 5.0/3.3) | nA | - | 1515 | 3.739 | 19.44 | not run |
| S36 | VDD current, off | nA | - | 100 | 0.0033 | 0.0033 | not run |
| S36 | Pad leakage, off | nA | -100 | 100 | -1.109 | -1.123 | not run |
| S36 | Differential output, off | mV | -1 | 1 | -2.345e-08 | -0.0002511 | not run |
| S36 | Output common mode - vcm, off | mV | -1 | 1 | 0.001774 | 0.01266 | not run |
| S37 | Pad current under fault (report: first criterion 3) | mA | - | - | 4.895 | 4.884 | not run |
| S37 | Ring current under fault | mA | - | - | -4.895 | -4.884 | not run |
| S37 | DVDD under fault | V | - | - | 4.895e-06 | 4.884e-06 | not run |
| S37 | Higher output under fault | V | - | - | 2.998e-07 | 3.328e-07 | not run |
| S37 | Lower output under fault | V | - | - | 1.867e-07 | 2.108e-07 | not run |
| S38 | Pad current under fault (report: first criterion 3) | mA | - | - | -0.01339 | -0.0134 | not run |
| S38 | Ring current under fault | mA | - | - | 0.101 | 0.1015 | not run |
| S38 | DVDD under fault | V | - | - | 5.5 | 5.5 | not run |
| S38 | Higher output under fault | V | - | - | 4.695 | 4.794 | not run |
| S38 | Lower output under fault | V | - | - | 0.293 | 0.305 | not run |
| S39 | Gain, slot reference, 3.0 / 3.3 V |  | - | - | 1.999 | 1.999 | not run |
| S39 | Bandwidth, slot reference, 3.0 / 3.3 V | MHz | - | - | 2.343 | 2.06 | not run |
| S39 | Usable input swing (linear to 1 mV), slot reference, 3.0 / 3.3 V | V | - | - | 1.279 | 1.362 | not run |
| S39 | Phase margin (equivalent), slot reference, 3.0 / 3.3 V | ° | - | - | 89.03 | 89.03 | not run |
| S39 | Ring current, slot reference, 3.0 / 3.3 V | uA | - | - | 96.37 | 96.31 | not run |
| S39 | Reference current itself, slot reference, 3.0 / 3.3 V (reported, never limited) | uA | - | - | 5 | 5 | not run |
| S40 | Gain, slot reference, 5.0 / 5.5 V |  | - | - | 1.999 | 1.999 | not run |
| S40 | Bandwidth, slot reference, 5.0 / 5.5 V | MHz | - | - | 2.358 | 2.073 | not run |
| S40 | Usable input swing (linear to 1 mV), slot reference, 5.0 / 5.5 V | V | - | - | 1.267 | 1.357 | not run |
| S40 | Phase margin (equivalent), slot reference, 5.0 / 5.5 V | ° | - | - | 88.96 | 88.97 | not run |
| S40 | Ring current, slot reference, 5.0 / 5.5 V | uA | - | - | 101.3 | 101.2 | not run |
| S40 | Reference current itself, slot reference, 5.0 / 5.5 V (reported, never limited) | uA | - | - | 5 | 5 | not run |
| S41 | Gain, slot reference, 3.0 / 3.3 V |  | - | - | 1.999 | 1.999 | not run |
| S41 | Bandwidth, slot reference, 3.0 / 3.3 V | MHz | - | - | 3.029 | 2.678 | not run |
| S41 | Usable input swing (linear to 1 mV), slot reference, 3.0 / 3.3 V | V | - | - | 0.91 | 0.969 | not run |
| S41 | Phase margin (equivalent), slot reference, 3.0 / 3.3 V | ° | - | - | 88.64 | 88.34 | not run |
| S41 | Ring current, slot reference, 3.0 / 3.3 V | uA | - | - | 129.9 | 129.8 | not run |
| S41 | Reference current itself, slot reference, 3.0 / 3.3 V (reported, never limited) | uA | - | - | 6.7 | 6.7 | not run |
