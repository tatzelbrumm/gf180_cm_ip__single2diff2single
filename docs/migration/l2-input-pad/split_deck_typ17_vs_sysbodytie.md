Rows: 86. split: {'Pass': 75, 'Fail': 2, 'Skip': 9}. schematic: {'Pass': 70, 'Fail': 2, 'Skip': 9, 'Error': 5}.
Rows that differ (status or a printed number): 62.

| # | Parameter | Result | Limits (min / max) | split: min / typ / max | schematic: min / typ / max | Status split / schematic | largest relative change |
| ---: | --- | --- | --- | --- | --- | --- | ---: |
| 1 | Gain | Gain | 1.99 / 2.01 | 1.99935 / 1.99935 / 1.99935 | 1.99936 / 1.999365 / 1.99937 | Pass / Pass | 0.0 % |
| 3 | Integral nonlinearity | INL | any / 2 mV | 0.386 mV / 0.752 mV / 1.117 mV | 0.388 mV / 0.745 mV / 1.103 mV | Pass / Pass | 1.3 % |
| 4 | Output common-mode error | Vcm_err | -30 mV / 30 mV | -2.870 mV / -2.184 mV / -1.498 mV | -4.529 mV / -3.853 mV / -3.176 mV | Pass / Pass | 52.8 % |
| 5 | Ring current | Iio | any / 135 uA | 95.572 uA / 95.963 uA / 96.355 uA | 95.583 uA / 95.975 uA / 96.366 uA | Pass / Pass | 0.0 % |
| 7 | Gain | Gain | 1.99 / 2.01 | 1.99862 / 1.998945 / 1.99927 | 1.99861 / 1.9989400000000002 / 1.99927 | Pass / Pass | 0.0 % |
| 9 | Integral nonlinearity | INL | any / 2 mV | 5.990 mV / 6.185 mV / 6.380 mV | 6.184 mV / 6.384 mV / 6.583 mV | Fail / Fail | 3.1 % |
| 10 | Output common-mode error | Vcm_err | -30 mV / 30 mV | 1.569 mV / 1.967 mV / 2.365 mV | -0.220 mV / 0.144 mV / 0.509 mV | Pass / Pass | 1266.0 % |
| 11 | Ring current (PROPOSED 135 uA x 5.0/3.3) | Iio | any / 205 uA | 101.229 uA / 102.386 uA / 103.542 uA | 101.247 uA / 102.406 uA / 103.565 uA | Pass / Pass | 0.0 % |
| 13 | Gain vs iref | Gain | 1.99 / 2.01 | 1.99914 / 1.9992999999999999 / 1.99941 | 1.99915 / 1.99931 / 1.99941 | Pass / Pass | 0.0 % |
| 15 | INL vs iref | INL | any / any | 0.146 mV / 0.340 mV / 1.124 mV | 0.146 mV / 0.341 mV / 1.177 mV | Pass / Pass | 4.5 % |
| 16 | Output CM error vs iref | Vcm_err | -30 mV / 30 mV | -4.640 mV / 0.276 mV / 3.548 mV | -8.142 mV / -1.489 mV / 3.485 mV | Pass / Pass | 118.5 % |
| 17 | Ring current vs iref | Iio | any / any | 58.382 uA / 98.792 uA / 139.964 uA | 58.383 uA / 98.807 uA / 139.995 uA | Pass / Pass | 0.0 % |
| 19 | Gain vs vref and vcm | Gain | any / any | 1.93019 / 1.99769 / 2.06586 | 1.93231 / 1.997695 / 2.06534 | Pass / Pass | 0.1 % |
| 20 | INL vs vref and vcm (report) | INL | any / any | 0.131 mV / 2.530 mV / 136.749 mV | 0.131 mV / 2.613 mV / 136.588 mV | Pass / Pass | 3.2 % |
| 21 | Output CM error vs vref and vcm (report) | Vcm_err | any / any | -14.582 mV / 1.818 mV / 6.815 mV | -16.198 mV / 0.105 mV / 5.017 mV | Pass / Pass | 1631.4 % |
| 22 | Input range, low end | Vin_min | any / 0.1 V | 0.000 V / 0.007 V / 0.015 V | 0.000 V / 0.007 V / 0.013 V | Pass / Pass | 15.4 % |
| 23 | Input range, high end | Vin_max | 1.0 V / any | 1.080 V / 1.134 V / 1.189 V | 1.081 V / 1.133 V / 1.186 V | Pass / Pass | 0.3 % |
| 24 | Input range, low end (PROPOSED 0.1 V x 5.0/3.3) | Vin_min | any / 0.152 V | 0.135 V / 0.137 V / 0.138 V | 0.138 V / 0.140 V / 0.141 V | Pass / Pass | 2.2 % |
| 25 | Input range, high end (PROPOSED 1.0 V x 5.0/3.3) | Vin_max | 1.515 V / any | 1.409 V / 1.415 V / 1.422 V | 1.405 V / 1.412 V / 1.419 V | Fail / Fail | 0.3 % |
| 27 | Closed-loop -3 dB bandwidth | f3dB | 1 MHz / any | 2.053 MHz / 2.061 MHz / 2.072 MHz | 2.341 MHz / 2.350 MHz / 2.363 MHz | Pass / Pass | 12.3 % |
| 28 | Phase margin, differential (equivalent) | PM_eq | 60 ° / any | 89.041 ° / 89.084 ° / 89.121 ° | 88.957 ° / 89.001 ° / 89.049 ° | Pass / Pass | 0.1 % |
| 29 | Phase margin, common mode (equivalent) | PMcm_eq | 55 ° / any | 75.348 ° / 75.497 ° / 75.728 ° | 75.432 ° / 75.599 ° / 75.839 ° | Pass / Pass | 0.1 % |
| 30 | PSRR DVDD at 1 kHz, input-referred | PSRRp_1k | 60 dB / any | 121.550 dB / 122.395 dB / 123.362 dB | 123.165 dB / 124.048 dB / 124.905 dB | Pass / Pass | 1.3 % |
| 31 | PSRR DVDD at 100 kHz, input-referred | PSRRp_100k | any / any | 81.581 dB / 82.427 dB / 83.392 dB | 83.165 dB / 84.048 dB / 84.905 dB | Pass / Pass | 1.9 % |
| 32 | PSRR DVSS at 1 kHz, input-referred | PSRRn_1k | 60 dB / any | 118.488 dB / 118.524 dB / 118.694 dB | 123.753 dB / 123.754 dB / 123.755 dB | Pass / Pass | 4.3 % |
| 33 | PSRR DVSS at 100 kHz, input-referred | PSRRn_100k | any / any | 78.502 dB / 78.538 dB / 78.707 dB | 83.753 dB / 83.754 dB / 83.755 dB | Pass / Pass | 6.3 % |
| 34 | CMRR at 1 kHz (pad and vref together) | CMRR_1k | 70 dB / any | 114.358 dB / 114.707 dB / 115.010 dB | 117.434 dB / 117.874 dB / 118.290 dB | Pass / Pass | 2.8 % |
| 35 | Output CM response to DVDD at 1 kHz | CMvdd_1k | any / -30 dB | -58.003 dB / -51.203 dB / -44.586 dB | -58.701 dB / -51.666 dB / -44.691 dB | Pass / Pass | 1.2 % |
| 40 | Input noise density at 1 kHz | En_1k | any / 1000 nV/rtHz | 552.073 nV/rtHz / 552.073 nV/rtHz / 552.073 nV/rtHz | 552.119 nV/rtHz / 552.119 nV/rtHz / 552.119 nV/rtHz | Pass / Pass | 0.0 % |
| 41 | Input noise density at 100 kHz | En_100k | any / 250 nV/rtHz | 136.785 nV/rtHz / 136.785 nV/rtHz / 136.785 nV/rtHz | 136.056 nV/rtHz / 136.056 nV/rtHz / 136.056 nV/rtHz | Pass / Pass | 0.5 % |
| 42 | Differential output noise, 10 Hz - 10 MHz | Vn_out | any / 1000 uV | 438.940 uV / 438.940 uV / 438.940 uV | 459.930 uV / 459.930 uV / 459.930 uV | Pass / Pass | 4.6 % |
| 43 | Ring current, off | Iio_pd | any / 1000 nA | 0.528 nA / 0.627 nA / 0.759 nA | ​ / ​ / ​ | Pass / Error | - |
| 44 | VDD current, off | Icore_pd | any / 100 nA | 0.003 nA / 0.003 nA / 0.003 nA | ​ / ​ / ​ | Pass / Error | - |
| 45 | Pad leakage, off | Ipad_pd | -100 nA / 100 nA | -0.123 nA / 0.023 nA / 0.166 nA | ​ / ​ / ​ | Pass / Error | - |
| 46 | Differential output, off | Vod_pd | -1 mV / 1 mV | -0.001 mV / 0.000 mV / 0.000 mV | ​ / ​ / ​ | Pass / Error | - |
| 47 | Output common mode - vcm, off | Voc_pd | -1 mV / 1 mV | -0.000 mV / 0.000 mV / 0.000 mV | ​ / ​ / ​ | Pass / Error | - |
| 48 | Ring current, off (PROPOSED 1 uA x 5.0/3.3) | Iio_pd | any / 1515 nA | 0.950 nA / 1.118 nA / 1.327 nA | 0.820 nA / 0.992 nA / 1.190 nA | Pass / Pass | 15.9 % |
| 51 | Differential output, off | Vod_pd | -1 mV / 1 mV | -0.001 mV / 0.000 mV / 0.000 mV | -0.000 mV / 0.000 mV / 0.000 mV | Pass / Pass | - |
| 52 | Output common mode - vcm, off | Voc_pd | -1 mV / 1 mV | -0.000 mV / 0.000 mV / 0.001 mV | 0.000 mV / 0.000 mV / 0.000 mV | Pass / Pass | - |
| 58 | Pad current under fault (report: first criterion 3) | Ipad_f | any / any | -0.110 mA / 0.004 mA / 4.730 mA | -0.110 mA / 0.004 mA / 4.727 mA | Pass / Pass | 0.1 % |
| 59 | Ring current under fault | Iring_f | any / any | -4.730 mA / 0.044 mA / 0.103 mA | -4.727 mA / 0.044 mA / 0.103 mA | Pass / Pass | 0.1 % |
| 61 | Higher output under fault | Vout_max | any / any | 0.000 V / 1.115 V / 4.614 V | 0.000 V / 1.111 V / 4.608 V | Pass / Pass | 0.4 % |
| 63 | Gain, ideal 5 uA, 3.0 / 3.3 V | Gain | any / any | 1.99935 / 1.99935 / 1.99935 | 1.99936 / 1.999365 / 1.99937 | Pass / Pass | 0.0 % |
| 64 | Bandwidth, ideal 5 uA, 3.0 / 3.3 V | f3dB | any / any | 2.053 MHz / 2.054 MHz / 2.055 MHz | 2.341 MHz / 2.342 MHz / 2.343 MHz | Pass / Pass | 12.3 % |
| 65 | Usable input swing (linear to 1 mV), ideal 5 uA, 3.0 / 3.3 V | Swing | any / any | 0.976 V / 1.130 V / 1.284 V | 0.977 V / 1.128 V / 1.279 V | Pass / Pass | 0.4 % |
| 66 | Phase margin (equivalent), ideal 5 uA, 3.0 / 3.3 V | PM_eq | any / any | 89.099 ° / 89.110 ° / 89.121 ° | 89.028 ° / 89.039 ° / 89.049 ° | Pass / Pass | 0.1 % |
| 67 | Ring current, ideal 5 uA, 3.0 / 3.3 V | Iq | any / any | 95.572 uA / 95.963 uA / 96.355 uA | 95.583 uA / 95.975 uA / 96.366 uA | Pass / Pass | 0.0 % |
| 69 | Gain, slot reference, 3.0 / 3.3 V | Gain | any / any | 1.99935 / 1.99935 / 1.99935 | 1.99936 / 1.999365 / 1.99937 | Pass / Pass | 0.0 % |
| 70 | Bandwidth, slot reference, 3.0 / 3.3 V | f3dB | any / any | 2.053 MHz / 2.054 MHz / 2.055 MHz | 2.341 MHz / 2.342 MHz / 2.343 MHz | Pass / Pass | 12.3 % |
| 71 | Usable input swing (linear to 1 mV), slot reference, 3.0 / 3.3 V | Swing | any / any | 0.976 V / 1.130 V / 1.284 V | 0.977 V / 1.128 V / 1.279 V | Pass / Pass | 0.4 % |
| 72 | Phase margin (equivalent), slot reference, 3.0 / 3.3 V | PM_eq | any / any | 89.099 ° / 89.110 ° / 89.121 ° | 89.028 ° / 89.039 ° / 89.049 ° | Pass / Pass | 0.1 % |
| 73 | Ring current, slot reference, 3.0 / 3.3 V | Iq | any / any | 95.575 uA / 95.967 uA / 96.358 uA | 95.586 uA / 95.978 uA / 96.370 uA | Pass / Pass | 0.0 % |
| 75 | Gain, ideal 5 uA, 5.0 / 5.5 V | Gain | any / any | 1.99862 / 1.998945 / 1.99927 | 1.99861 / 1.9989400000000002 / 1.99927 | Pass / Pass | 0.0 % |
| 76 | Bandwidth, ideal 5 uA, 5.0 / 5.5 V | f3dB | any / any | 2.067 MHz / 2.069 MHz / 2.072 MHz | 2.358 MHz / 2.360 MHz / 2.363 MHz | Pass / Pass | 12.3 % |
| 77 | Usable input swing (linear to 1 mV), ideal 5 uA, 5.0 / 5.5 V | Swing | any / any | 1.252 V / 1.263 V / 1.273 V | 1.246 V / 1.257 V / 1.267 V | Pass / Pass | 0.5 % |
| 78 | Phase margin (equivalent), ideal 5 uA, 5.0 / 5.5 V | PM_eq | any / any | 89.041 ° / 89.055 ° / 89.069 ° | 88.957 ° / 88.965 ° / 88.974 ° | Pass / Pass | 0.1 % |
| 79 | Ring current, ideal 5 uA, 5.0 / 5.5 V | Iq | any / any | 101.229 uA / 102.386 uA / 103.542 uA | 101.247 uA / 102.406 uA / 103.565 uA | Pass / Pass | 0.0 % |
| 81 | Gain, slot reference, 5.0 / 5.5 V | Gain | any / any | 1.99862 / 1.998945 / 1.99927 | 1.99861 / 1.9989400000000002 / 1.99927 | Pass / Pass | 0.0 % |
| 82 | Bandwidth, slot reference, 5.0 / 5.5 V | f3dB | any / any | 2.067 MHz / 2.069 MHz / 2.072 MHz | 2.358 MHz / 2.360 MHz / 2.363 MHz | Pass / Pass | 12.3 % |
| 83 | Usable input swing (linear to 1 mV), slot reference, 5.0 / 5.5 V | Swing | any / any | 1.252 V / 1.263 V / 1.273 V | 1.246 V / 1.257 V / 1.267 V | Pass / Pass | 0.5 % |
| 84 | Phase margin (equivalent), slot reference, 5.0 / 5.5 V | PM_eq | any / any | 89.041 ° / 89.055 ° / 89.069 ° | 88.957 ° / 88.966 ° / 88.974 ° | Pass / Pass | 0.1 % |
| 85 | Ring current, slot reference, 5.0 / 5.5 V | Iq | any / any | 101.233 uA / 102.389 uA / 103.545 uA | 101.251 uA / 102.410 uA / 103.569 uA | Pass / Pass | 0.0 % |
