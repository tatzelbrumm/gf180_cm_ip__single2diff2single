Rows: 92. split: {'Pass': 76, 'Fail': 7, 'Skip': 9}. sysbodytie: {'Pass': 72, 'Fail': 6, 'Skip': 9, 'Error': 5}.
Rows that differ (status or a printed number): 70.

| # | Parameter | Result | Limits (min / max) | split: min / typ / max | sysbodytie: min / typ / max | Status split / sysbodytie | largest relative change |
| ---: | --- | --- | --- | --- | --- | --- | ---: |
| 1 | Gain | Gain | 1.99 / 2.01 | 1.99902 / 1.99934 / 1.99949 | 1.99895 / 1.99937 / 1.99959 | Pass / Pass | 0.0 % |
| 3 | Integral nonlinearity | INL | any / 2 mV | 0.224 mV / 0.755 mV / 43.333 mV | 0.219 mV / 0.770 mV / 43.341 mV | Fail / Fail | 2.3 % |
| 4 | Output common-mode error | Vcm_err | -30 mV / 30 mV | -8.957 mV / -2.284 mV / 4.708 mV | -17.107 mV / -3.902 mV / 9.427 mV | Pass / Pass | 50.1 % |
| 5 | Ring current | Iio | any / 135 uA | 94.451 uA / 96.077 uA / 97.500 uA | 94.489 uA / 96.111 uA / 97.440 uA | Pass / Pass | 0.1 % |
| 7 | Gain | Gain | 1.99 / 2.01 | 1.99774 / 1.99902 / 1.99943 | 1.99781 / 1.999025 / 1.99948 | Pass / Pass | 0.0 % |
| 9 | Integral nonlinearity | INL | any / 2 mV | 1.467 mV / 6.596 mV / 17.643 mV | 1.192 mV / 6.767 mV / 19.903 mV | Fail / Fail | 23.1 % |
| 10 | Output common-mode error | Vcm_err | -30 mV / 30 mV | -4.445 mV / 1.883 mV / 10.575 mV | -13.107 mV / 0.172 mV / 15.396 mV | Pass / Pass | 994.8 % |
| 11 | Ring current (PROPOSED 135 uA x 5.0/3.3) | Iio | any / 205 uA | 99.456 uA / 102.385 uA / 106.732 uA | 99.546 uA / 102.406 uA / 106.652 uA | Pass / Pass | 0.1 % |
| 13 | Gain vs iref | Gain | 1.99 / 2.01 | 1.99911 / 1.9992999999999999 / 1.99946 | 1.99911 / 1.99931 / 1.99947 | Pass / Pass | 0.0 % |
| 15 | INL vs iref | INL | any / any | 0.137 mV / 0.326 mV / 1.943 mV | 0.106 mV / 0.331 mV / 2.191 mV | Pass / Pass | 29.2 % |
| 16 | Output CM error vs iref | Vcm_err | -30 mV / 30 mV | -5.274 mV / 0.246 mV / 3.973 mV | -14.594 mV / -1.139 mV / 6.107 mV | Pass / Pass | 121.6 % |
| 17 | Ring current vs iref | Iio | any / any | 57.707 uA / 98.681 uA / 141.707 uA | 57.740 uA / 98.703 uA / 141.637 uA | Pass / Pass | 0.1 % |
| 19 | Gain vs vref and vcm | Gain | any / any | 1.25002 / 1.99764 / 3.17692 | 1.26745 / 1.997585 / 3.16771 | Pass / Pass | 1.4 % |
| 20 | INL vs vref and vcm (report) | INL | any / any | 0.125 mV / 1.584 mV / 649.692 mV | 0.123 mV / 1.807 mV / 627.489 mV | Pass / Pass | 12.3 % |
| 21 | Output CM error vs vref and vcm (report) | Vcm_err | any / any | -120.419 mV / 1.198 mV / 11.627 mV | -123.173 mV / -1.241 mV / 15.725 mV | Pass / Pass | 196.5 % |
| 22 | Input range, low end | Vin_min | any / 0.1 V | 0.000 V / 0.022 V / 0.191 V | 0.000 V / 0.024 V / 0.186 V | Fail / Fail | 8.3 % |
| 23 | Input range, high end | Vin_max | 1.0 V / any | 0.835 V / 1.110 V / 1.292 V | 0.840 V / 1.112 V / 1.303 V | Fail / Fail | 0.8 % |
| 24 | Input range, low end (PROPOSED 0.1 V x 5.0/3.3) | Vin_min | any / 0.152 V | 0.021 V / 0.137 V / 0.293 V | 0.008 V / 0.140 V / 0.310 V | Fail / Fail | 162.5 % |
| 25 | Input range, high end (PROPOSED 1.0 V x 5.0/3.3) | Vin_max | 1.515 V / any | 1.258 V / 1.415 V / 1.525 V | 1.239 V / 1.412 V / 1.536 V | Fail / Fail | 1.5 % |
| 26 | Closed-loop gain at 1 kHz | Acl_dB | any / any | 6.011 dB / 6.017 dB / 6.018 dB | 6.011 dB / 6.017 dB / 6.019 dB | Pass / Pass | 0.0 % |
| 27 | Closed-loop -3 dB bandwidth | f3dB | 1 MHz / any | 1.665 MHz / 2.061 MHz / 2.595 MHz | 1.910 MHz / 2.350 MHz / 2.934 MHz | Pass / Pass | 12.8 % |
| 28 | Phase margin, differential (equivalent) | PM_eq | 60 ° / any | 87.621 ° / 89.043 ° / 90.071 ° | 88.249 ° / 88.974 ° / 89.533 ° | Pass / Pass | 0.7 % |
| 29 | Phase margin, common mode (equivalent) | PMcm_eq | 55 ° / any | 70.141 ° / 75.350 ° / 79.764 ° | 70.925 ° / 75.457 ° / 79.226 ° | Pass / Pass | 1.1 % |
| 30 | PSRR DVDD at 1 kHz, input-referred | PSRRp_1k | 60 dB / any | 121.253 dB / 122.447 dB / 123.686 dB | 122.874 dB / 124.115 dB / 125.205 dB | Pass / Pass | 1.3 % |
| 31 | PSRR DVDD at 100 kHz, input-referred | PSRRp_100k | any / any | 81.283 dB / 82.474 dB / 83.716 dB | 82.874 dB / 84.115 dB / 85.205 dB | Pass / Pass | 2.0 % |
| 32 | PSRR DVSS at 1 kHz, input-referred | PSRRn_1k | 60 dB / any | 115.708 dB / 118.543 dB / 122.243 dB | 123.399 dB / 123.754 dB / 124.139 dB | Pass / Pass | 6.2 % |
| 33 | PSRR DVSS at 100 kHz, input-referred | PSRRn_100k | any / any | 75.724 dB / 78.558 dB / 82.266 dB | 83.399 dB / 83.754 dB / 84.139 dB | Pass / Pass | 9.2 % |
| 34 | CMRR at 1 kHz (pad and vref together) | CMRR_1k | 70 dB / any | 113.924 dB / 114.687 dB / 115.473 dB | 117.112 dB / 117.910 dB / 118.635 dB | Pass / Pass | 2.7 % |
| 35 | Output CM response to DVDD at 1 kHz | CMvdd_1k | any / -30 dB | -70.173 dB / -51.028 dB / -37.552 dB | -82.453 dB / -51.345 dB / -37.755 dB | Pass / Pass | 14.9 % |
| 36 | PSRR DVDD at 1 kHz, mismatch | PSRRp_1k | 60 dB / any | 78.512 dB / 86.987 dB / 96.361 dB | 79.287 dB / 83.617 dB / 99.230 dB | Pass / Pass | 4.0 % |
| 37 | PSRR DVSS at 1 kHz, mismatch | PSRRn_1k | 60 dB / any | 82.974 dB / 89.413 dB / 110.668 dB | 79.454 dB / 87.963 dB / 105.515 dB | Pass / Pass | 4.9 % |
| 38 | CMRR at 1 kHz, mismatch | CMRR_1k | 70 dB / any | 82.961 dB / 92.786 dB / 102.967 dB | 82.290 dB / 88.210 dB / 101.592 dB | Pass / Pass | 5.2 % |
| 43 | Input noise density at 1 kHz | En_1k | any / 1000 nV/rtHz | 486.108 nV/rtHz / 552.073 nV/rtHz / 629.441 nV/rtHz | 485.653 nV/rtHz / 552.119 nV/rtHz / 630.161 nV/rtHz | Pass / Pass | 0.1 % |
| 44 | Input noise density at 100 kHz | En_100k | any / 250 nV/rtHz | 135.259 nV/rtHz / 136.941 nV/rtHz / 141.248 nV/rtHz | 134.838 nV/rtHz / 136.281 nV/rtHz / 140.091 nV/rtHz | Pass / Pass | 0.8 % |
| 45 | Differential output noise, 10 Hz - 10 MHz | Vn_out | any / 1000 uV | 432.056 uV / 439.111 uV / 452.042 uV | 452.505 uV / 460.316 uV / 473.616 uV | Pass / Pass | 4.6 % |
| 46 | Ring current, off | Iio_pd | any / 1000 nA | 0.528 nA / 0.756 nA / 3.100 nA | ​ / ​ / ​ | Pass / Error | - |
| 47 | VDD current, off | Icore_pd | any / 100 nA | 0.003 nA / 0.003 nA / 0.003 nA | ​ / ​ / ​ | Pass / Error | - |
| 48 | Pad leakage, off | Ipad_pd | -100 nA / 100 nA | -0.900 nA / 0.095 nA / 7.740 nA | ​ / ​ / ​ | Pass / Error | - |
| 49 | Differential output, off | Vod_pd | -1 mV / 1 mV | -0.004 mV / 0.000 mV / 0.003 mV | ​ / ​ / ​ | Pass / Error | - |
| 50 | Output common mode - vcm, off | Voc_pd | -1 mV / 1 mV | -0.000 mV / 0.000 mV / 0.002 mV | ​ / ​ / ​ | Pass / Error | - |
| 51 | Ring current, off (PROPOSED 1 uA x 5.0/3.3) | Iio_pd | any / 1515 nA | 0.950 nA / 1.324 nA / 4.172 nA | 0.820 nA / 1.142 nA / 3.804 nA | Pass / Pass | 15.9 % |
| 53 | Pad leakage, off | Ipad_pd | -100 nA / 100 nA | -1.123 nA / 0.152 nA / 10.187 nA | -1.109 nA / 0.152 nA / 10.175 nA | Pass / Pass | 1.3 % |
| 54 | Differential output, off | Vod_pd | -1 mV / 1 mV | -0.002 mV / 0.000 mV / 0.002 mV | -0.002 mV / 0.000 mV / 0.001 mV | Pass / Pass | 100.0 % |
| 61 | Input offset, mismatch | Vos_in | -20 mV / 20 mV | -20.539 mV / -0.219 mV / 8.770 mV | -13.014 mV / 0.120 mV / 14.394 mV | Fail / Pass | 282.5 % |
| 62 | Gain, mismatch | Gain | 1.93 / 2.07 | 1.99755 / 1.99936 / 2.00129 | 1.99814 / 1.99939 / 2.00122 | Pass / Pass | 0.0 % |
| 63 | Output CM error, mismatch | Vcm_err | -60 mV / 60 mV | -26.631 mV / -1.836 mV / 22.000 mV | -25.739 mV / -3.555 mV / 16.437 mV | Pass / Pass | 48.4 % |
| 64 | Pad current under fault (report: first criterion 3) | Ipad_f | any / any | -1.095 mA / 0.005 mA / 4.899 mA | -1.083 mA / 0.005 mA / 4.895 mA | Pass / Pass | 1.1 % |
| 65 | Ring current under fault | Iring_f | any / any | -4.899 mA / -0.004 mA / 0.105 mA | -4.895 mA / -0.004 mA / 0.105 mA | Pass / Pass | 0.1 % |
| 67 | Higher output under fault | Vout_max | any / any | 0.000 V / 1.056 V / 4.719 V | 0.000 V / 1.051 V / 4.695 V | Pass / Pass | 0.5 % |
| 68 | Lower output under fault | Vout_min | any / any | 0.000 V / 0.141 V / 0.345 V | 0.000 V / 0.141 V / 0.344 V | Pass / Pass | 0.3 % |
| 69 | Gain, ideal 5 uA, 3.0 / 3.3 V | Gain | any / any | 1.99902 / 1.99934 / 1.99949 | 1.99895 / 1.99937 / 1.99959 | Pass / Pass | 0.0 % |
| 70 | Bandwidth, ideal 5 uA, 3.0 / 3.3 V | f3dB | any / any | 1.665 MHz / 2.054 MHz / 2.568 MHz | 1.910 MHz / 2.342 MHz / 2.903 MHz | Pass / Pass | 12.8 % |
| 71 | Usable input swing (linear to 1 mV), ideal 5 uA, 3.0 / 3.3 V | Swing | any / any | 0.534 V / 1.103 V / 1.593 V | 0.536 V / 1.100 V / 1.566 V | Pass / Pass | 1.7 % |
| 72 | Phase margin (equivalent), ideal 5 uA, 3.0 / 3.3 V | PM_eq | any / any | 87.670 ° / 89.058 ° / 90.071 ° | 88.308 ° / 89.006 ° / 89.533 ° | Pass / Pass | 0.7 % |
| 73 | Ring current, ideal 5 uA, 3.0 / 3.3 V | Iq | any / any | 94.451 uA / 96.077 uA / 97.500 uA | 94.489 uA / 96.111 uA / 97.440 uA | Pass / Pass | 0.1 % |
| 75 | Gain, slot reference, 3.0 / 3.3 V | Gain | any / any | 1.99905 / 1.99933 / 1.9995 | 1.99901 / 1.99934 / 1.99969 | Pass / Pass | 0.0 % |
| 76 | Bandwidth, slot reference, 3.0 / 3.3 V | f3dB | any / any | 1.627 MHz / 2.054 MHz / 2.669 MHz | 1.862 MHz / 2.342 MHz / 3.029 MHz | Pass / Pass | 12.6 % |
| 77 | Usable input swing (linear to 1 mV), slot reference, 3.0 / 3.3 V | Swing | any / any | 0.546 V / 1.079 V / 1.613 V | 0.549 V / 1.073 V / 1.655 V | Pass / Pass | 2.5 % |
| 78 | Phase margin (equivalent), slot reference, 3.0 / 3.3 V | PM_eq | any / any | 88.126 ° / 89.110 ° / 89.787 ° | 88.522 ° / 89.036 ° / 89.395 ° | Pass / Pass | 0.4 % |
| 79 | Ring current, slot reference, 3.0 / 3.3 V | Iq | any / any | 73.499 uA / 95.985 uA / 129.886 uA | 73.526 uA / 95.995 uA / 129.860 uA | Pass / Pass | 0.0 % |
| 81 | Gain, ideal 5 uA, 5.0 / 5.5 V | Gain | any / any | 1.99774 / 1.99902 / 1.99943 | 1.99781 / 1.999025 / 1.99948 | Pass / Pass | 0.0 % |
| 82 | Bandwidth, ideal 5 uA, 5.0 / 5.5 V | f3dB | any / any | 1.672 MHz / 2.069 MHz / 2.595 MHz | 1.919 MHz / 2.360 MHz / 2.934 MHz | Pass / Pass | 12.9 % |
| 83 | Usable input swing (linear to 1 mV), ideal 5 uA, 5.0 / 5.5 V | Swing | any / any | 0.941 V / 1.262 V / 1.497 V | 0.903 V / 1.256 V / 1.530 V | Pass / Pass | 4.2 % |
| 84 | Phase margin (equivalent), ideal 5 uA, 5.0 / 5.5 V | PM_eq | any / any | 87.621 ° / 89.018 ° / 90.028 ° | 88.249 ° / 88.946 ° / 89.461 ° | Pass / Pass | 0.7 % |
| 85 | Ring current, ideal 5 uA, 5.0 / 5.5 V | Iq | any / any | 99.456 uA / 102.385 uA / 106.732 uA | 99.546 uA / 102.406 uA / 106.652 uA | Pass / Pass | 0.1 % |
| 87 | Gain, slot reference, 5.0 / 5.5 V | Gain | any / any | 1.99785 / 1.998935 / 1.99935 | 1.99792 / 1.998945 / 1.99937 | Pass / Pass | 0.0 % |
| 88 | Bandwidth, slot reference, 5.0 / 5.5 V | f3dB | any / any | 1.637 MHz / 2.069 MHz / 2.691 MHz | 1.873 MHz / 2.360 MHz / 3.054 MHz | Pass / Pass | 12.6 % |
| 89 | Usable input swing (linear to 1 mV), slot reference, 5.0 / 5.5 V | Swing | any / any | 0.722 V / 1.263 V / 1.589 V | 0.680 V / 1.257 V / 1.621 V | Pass / Pass | 6.2 % |
| 90 | Phase margin (equivalent), slot reference, 5.0 / 5.5 V | PM_eq | any / any | 88.059 ° / 89.055 ° / 89.768 ° | 88.451 ° / 88.962 ° / 89.338 ° | Pass / Pass | 0.5 % |
| 91 | Ring current, slot reference, 5.0 / 5.5 V | Iq | any / any | 78.972 uA / 102.323 uA / 137.811 uA | 79.040 uA / 102.343 uA / 137.745 uA | Pass / Pass | 0.1 % |
