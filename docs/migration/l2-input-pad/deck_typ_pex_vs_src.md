| Parameter | Result | Limits (min / max) | Source netlist: min / typ / max | Extracted layout: min / typ / max | Status (extracted) | Status (source) |
| --- | --- | --- | --- | --- | --- | --- |
| Gain | Gain | 1.99 / 2.01 | 1.99935 / 1.999355 / 1.99936 | 1.99935 / 1.99935 / 1.99935 | Pass ✅ | Pass ✅ |
| Input offset (systematic) | Vos_in | -1 mV / 1 mV | 0.000 mV / 0.000 mV / 0.000 mV | 0.000 mV / 0.000 mV / 0.000 mV | Pass ✅ | Pass ✅ |
| Integral nonlinearity | INL | any / 2 mV | 0.386 mV / 0.747 mV / 1.109 mV | 0.386 mV / 0.752 mV / 1.117 mV | Pass ✅ | Pass ✅ |
| Output common-mode error | Vcm_err | -30 mV / 30 mV | -2.878 mV / -2.195 mV / -1.513 mV | -2.870 mV / -2.184 mV / -1.498 mV | Pass ✅ | Pass ✅ |
| Ring current | Iio | any / 135 uA | 95.584 uA / 95.976 uA / 96.367 uA | 95.572 uA / 95.963 uA / 96.355 uA | Pass ✅ | Pass ✅ |
| Pad 3.3 V supply current | Icore | any / any | 0.000 uA / 0.000 uA / 0.000 uA | 0.000 uA / 0.000 uA / 0.000 uA | Pass ✅ | Pass ✅ |
| Gain | Gain | 1.99 / 2.01 | 1.99862 / 1.998945 / 1.99927 | 1.99862 / 1.998945 / 1.99927 | Pass ✅ | Pass ✅ |
| Input offset (systematic) | Vos_in | -1 mV / 1 mV | 0.000 mV / 0.000 mV / 0.000 mV | 0.000 mV / 0.000 mV / 0.000 mV | Pass ✅ | Pass ✅ |
| Integral nonlinearity | INL | any / 2 mV | 6.024 mV / 6.220 mV / 6.417 mV | 5.990 mV / 6.185 mV / 6.380 mV | Fail ❌ | Fail ❌ |
| Output common-mode error | Vcm_err | -30 mV / 30 mV | 1.532 mV / 1.921 mV / 2.310 mV | 1.569 mV / 1.967 mV / 2.365 mV | Pass ✅ | Pass ✅ |
| Ring current (PROPOSED 135 uA x 5.0/3.3) | Iio | any / 205 uA | 101.248 uA / 102.407 uA / 103.566 uA | 101.229 uA / 102.386 uA / 103.542 uA | Pass ✅ | Pass ✅ |
| Pad 3.3 V supply current | Icore | any / any | 0.000 uA / 0.000 uA / 0.000 uA | 0.000 uA / 0.000 uA / 0.000 uA | Pass ✅ | Pass ✅ |
| Gain vs iref | Gain | 1.99 / 2.01 | 1.99915 / 1.999305 / 1.99941 | 1.99914 / 1.9992999999999999 / 1.99941 | Pass ✅ | Pass ✅ |
| Input offset vs iref | Vos_in | -1 mV / 1 mV | 0.000 mV / 0.000 mV / 0.000 mV | 0.000 mV / 0.000 mV / 0.000 mV | Pass ✅ | Pass ✅ |
| INL vs iref | INL | any / any | 0.145 mV / 0.340 mV / 1.142 mV | 0.146 mV / 0.340 mV / 1.124 mV | Pass ✅ | Pass ✅ |
| Output CM error vs iref | Vcm_err | -30 mV / 30 mV | -4.684 mV / 0.249 mV / 3.556 mV | -4.640 mV / 0.276 mV / 3.548 mV | Pass ✅ | Pass ✅ |
| Ring current vs iref | Iio | any / any | 58.383 uA / 98.808 uA / 139.996 uA | 58.382 uA / 98.792 uA / 139.964 uA | Pass ✅ | Pass ✅ |
| VDD current vs iref | Icore | any / any | 0.000 uA / 0.000 uA / 0.000 uA | 0.000 uA / 0.000 uA / 0.000 uA | Pass ✅ | Pass ✅ |
| Gain vs vref and vcm | Gain | any / any | 1.93112 / 1.9977 / 2.06487 | 1.93019 / 1.99769 / 2.06586 | Pass ✅ | Pass ✅ |
| INL vs vref and vcm (report) | INL | any / any | 0.131 mV / 2.555 mV / 136.973 mV | 0.131 mV / 2.530 mV / 136.749 mV | Pass ✅ | Pass ✅ |
| Output CM error vs vref and vcm (report) | Vcm_err | any / any | -14.511 mV / 1.788 mV / 6.770 mV | -14.582 mV / 1.818 mV / 6.815 mV | Pass ✅ | Pass ✅ |
| Input range, low end | Vin_min | any / 0.1 V | 0.000 V / 0.007 V / 0.014 V | 0.000 V / 0.007 V / 0.015 V | Pass ✅ | Pass ✅ |
| Input range, high end | Vin_max | 1.0 V / any | 1.081 V / 1.134 V / 1.188 V | 1.080 V / 1.134 V / 1.189 V | Pass ✅ | Pass ✅ |
| Input range, low end (PROPOSED 0.1 V x 5.0/3.3) | Vin_min | any / 0.152 V | 0.136 V / 0.138 V / 0.139 V | 0.135 V / 0.137 V / 0.138 V | Pass ✅ | Pass ✅ |
| Input range, high end (PROPOSED 1.0 V x 5.0/3.3) | Vin_max | 1.515 V / any | 1.408 V / 1.414 V / 1.421 V | 1.409 V / 1.415 V / 1.422 V | Fail ❌ | Fail ❌ |
| Closed-loop gain at 1 kHz | Acl_dB | any / any | 6.015 dB / 6.018 dB / 6.018 dB | 6.015 dB / 6.018 dB / 6.018 dB | Pass ✅ | Pass ✅ |
| Closed-loop -3 dB bandwidth | f3dB | 1 MHz / any | 2.360 MHz / 2.368 MHz / 2.380 MHz | 1.816 MHz / 1.823 MHz / 1.832 MHz | Pass ✅ | Pass ✅ |
| Phase margin, differential (equivalent) | PM_eq | 60 ° / any | 88.973 ° / 89.013 ° / 89.054 ° | 88.198 ° / 88.237 ° / 88.264 ° | Pass ✅ | Pass ✅ |
| Phase margin, common mode (equivalent) | PMcm_eq | 55 ° / any | 75.528 ° / 75.696 ° / 75.938 ° | 74.875 ° / 75.019 ° / 75.247 ° | Pass ✅ | Pass ✅ |
| PSRR DVDD at 1 kHz, input-referred | PSRRp_1k | 60 dB / any | 123.165 dB / 124.048 dB / 124.905 dB | 116.374 dB / 116.841 dB / 117.189 dB | Pass ✅ | Pass ✅ |
| PSRR DVDD at 100 kHz, input-referred | PSRRp_100k | any / any | 83.165 dB / 84.048 dB / 84.905 dB | 76.331 dB / 76.791 dB / 77.134 dB | Pass ✅ | Pass ✅ |
| PSRR DVSS at 1 kHz, input-referred | PSRRn_1k | 60 dB / any | 123.753 dB / 123.754 dB / 123.755 dB | 117.536 dB / 117.584 dB / 117.824 dB | Pass ✅ | Pass ✅ |
| PSRR DVSS at 100 kHz, input-referred | PSRRn_100k | any / any | 83.753 dB / 83.754 dB / 83.755 dB | 77.542 dB / 77.590 dB / 77.829 dB | Pass ✅ | Pass ✅ |
| CMRR at 1 kHz (pad and vref together) | CMRR_1k | 70 dB / any | 117.434 dB / 117.874 dB / 118.290 dB | 112.660 dB / 112.951 dB / 113.203 dB | Pass ✅ | Pass ✅ |
| Output CM response to DVDD at 1 kHz | CMvdd_1k | any / -30 dB | -58.146 dB / -51.343 dB / -44.636 dB | -58.005 dB / -51.203 dB / -44.586 dB | Pass ✅ | Pass ✅ |
| Rise time 10-90 % | t_rise | any / any | 46.201 ns / 97.107 ns / 148.633 ns | 90.282 ns / 141.319 ns / 192.986 ns | Pass ✅ | Pass ✅ |
| Settling time to 1 % | t_settle | any / 1000 ns | 98.067 ns / 205.001 ns / 313.237 ns | 192.471 ns / 299.912 ns / 408.673 ns | Pass ✅ | Pass ✅ |
| Overshoot | Overshoot | any / 5 % | 0.000 % / 0.000 % / 0.000 % | 0.000 % / 0.000 % / 0.000 % | Pass ✅ | Pass ✅ |
| Largest output CM deviation during the step | Vcm_dev | any / 50 mV | 7.271 mV / 18.637 mV / 33.091 mV | 14.933 mV / 26.837 mV / 40.857 mV | Pass ✅ | Pass ✅ |
| Input noise density at 1 kHz | En_1k | any / 1000 nV/rtHz | 552.054 nV/rtHz / 552.054 nV/rtHz / 552.054 nV/rtHz | 552.073 nV/rtHz / 552.073 nV/rtHz / 552.073 nV/rtHz | Pass ✅ | Pass ✅ |
| Input noise density at 100 kHz | En_100k | any / 250 nV/rtHz | 136.137 nV/rtHz / 136.137 nV/rtHz / 136.137 nV/rtHz | 136.785 nV/rtHz / 136.785 nV/rtHz / 136.785 nV/rtHz | Pass ✅ | Pass ✅ |
| Differential output noise, 10 Hz - 10 MHz | Vn_out | any / 1000 uV | 461.626 uV / 461.626 uV / 461.626 uV | 417.800 uV / 417.800 uV / 417.800 uV | Pass ✅ | Pass ✅ |
| Ring current, off | Iio_pd | any / 1000 nA | 0.126 nA / 0.199 nA / 0.281 nA | 0.367 nA / 0.464 nA / 0.571 nA | Pass ✅ | Pass ✅ |
| VDD current, off | Icore_pd | any / 100 nA | 0.000 nA / 0.000 nA / 0.000 nA | 0.000 nA / 0.000 nA / 0.000 nA | Pass ✅ | Pass ✅ |
| Pad leakage, off | Ipad_pd | -100 nA / 100 nA | -0.123 nA / -0.027 nA / 0.061 nA | -0.123 nA / -0.027 nA / 0.061 nA | Pass ✅ | Pass ✅ |
| Differential output, off | Vod_pd | -1 mV / 1 mV | -0.000 mV / 0.000 mV / 0.000 mV | -0.001 mV / 0.000 mV / 0.001 mV | Pass ✅ | Pass ✅ |
| Output common mode - vcm, off | Voc_pd | -1 mV / 1 mV | 0.000 mV / 0.000 mV / 0.000 mV | -0.000 mV / 0.000 mV / 0.000 mV | Pass ✅ | Pass ✅ |
| Ring current, off (PROPOSED 1 uA x 5.0/3.3) | Iio_pd | any / 1515 nA | 0.241 nA / 0.362 nA / 0.494 nA | 0.702 nA / 0.862 nA / 1.034 nA | Pass ✅ | Pass ✅ |
| VDD current, off | Icore_pd | any / 100 nA | 0.000 nA / 0.000 nA / 0.000 nA | 0.000 nA / 0.000 nA / 0.000 nA | Pass ✅ | Pass ✅ |
| Pad leakage, off | Ipad_pd | -100 nA / 100 nA | -0.206 nA / -0.049 nA / 0.102 nA | -0.206 nA / -0.049 nA / 0.102 nA | Pass ✅ | Pass ✅ |
| Differential output, off | Vod_pd | -1 mV / 1 mV | -0.000 mV / 0.000 mV / 0.000 mV | -0.000 mV / 0.000 mV / 0.000 mV | Pass ✅ | Pass ✅ |
| Output common mode - vcm, off | Voc_pd | -1 mV / 1 mV | 0.000 mV / 0.000 mV / 0.000 mV | 0.000 mV / 0.000 mV / 0.001 mV | Pass ✅ | Pass ✅ |
| Enable time | t_on | any / 3 us | 0.862 us / 0.910 us / 0.959 us | ​ / ​ / ​ | Error ❗ | Pass ✅ |
| Output CM glitch, high | Vc_max | any / any | 0.159 V / 0.281 V / 0.402 V | ​ / ​ / ​ | Error ❗ | Pass ✅ |
| Output CM glitch, low | Vc_min | any / any | -0.031 V / -0.019 V / -0.006 V | ​ / ​ / ​ | Error ❗ | Pass ✅ |
| Differential output at the end (ideal 0.5 V) | Vd_end | any / any | 0.500 V / 0.500 V / 0.500 V | ​ / ​ / ​ | Error ❗ | Pass ✅ |
| Ring current, enabled | Iio_on | any / any | 95.583 uA / 99.574 uA / 103.565 uA | ​ / ​ / ​ | Error ❗ | Pass ✅ |
| Pad current under fault (report: first criterion 3) | Ipad_f | any / any | -0.110 mA / 0.004 mA / 3931520.000 mA | -0.110 mA / 0.004 mA / 3931520.000 mA | Pass ✅ | Pass ✅ |
| Ring current under fault | Iring_f | any / any | -3931520.000 mA / 0.044 mA / 0.103 mA | -3931520.000 mA / 0.044 mA / 0.103 mA | Pass ✅ | Pass ✅ |
| DVDD under fault | Vdvdd_f | any / any | 1.752 V / 3.616 V / 5.500 V | 1.752 V / 3.616 V / 5.500 V | Pass ✅ | Pass ✅ |
| Higher output under fault | Vout_max | any / any | 0.000 V / 1.115 V / 4.613 V | 0.000 V / 1.115 V / 4.614 V | Pass ✅ | Pass ✅ |
| Lower output under fault | Vout_min | any / any | 0.000 V / 0.144 V / 0.296 V | 0.000 V / 0.144 V / 0.296 V | Pass ✅ | Pass ✅ |
| Gain, ideal 5 uA, 3.0 / 3.3 V | Gain | any / any | 1.99935 / 1.999355 / 1.99936 | 1.99935 / 1.99935 / 1.99935 | Pass ✅ | Pass ✅ |
| Bandwidth, ideal 5 uA, 3.0 / 3.3 V | f3dB | any / any | 2.360 MHz / 2.360 MHz / 2.361 MHz | 1.816 MHz / 1.817 MHz / 1.818 MHz | Pass ✅ | Pass ✅ |
| Usable input swing (linear to 1 mV), ideal 5 uA, 3.0 / 3.3 V | Swing | any / any | 0.978 V / 1.130 V / 1.283 V | 0.976 V / 1.130 V / 1.284 V | Pass ✅ | Pass ✅ |
| Phase margin (equivalent), ideal 5 uA, 3.0 / 3.3 V | PM_eq | any / any | 89.035 ° / 89.044 ° / 89.054 ° | 88.245 ° / 88.255 ° / 88.264 ° | Pass ✅ | Pass ✅ |
| Ring current, ideal 5 uA, 3.0 / 3.3 V | Iq | any / any | 95.584 uA / 95.976 uA / 96.367 uA | 95.572 uA / 95.963 uA / 96.355 uA | Pass ✅ | Pass ✅ |
| Reference current itself, ideal 5 uA, 3.0 / 3.3 V (reported, never limited) | Iref | any / any | 5.000 uA / 5.000 uA / 5.000 uA | 5.000 uA / 5.000 uA / 5.000 uA | Pass ✅ | Pass ✅ |
| Gain, slot reference, 3.0 / 3.3 V | Gain | any / any | 1.99935 / 1.999355 / 1.99936 | 1.99935 / 1.99935 / 1.99935 | Pass ✅ | Pass ✅ |
| Bandwidth, slot reference, 3.0 / 3.3 V | f3dB | any / any | 2.360 MHz / 2.360 MHz / 2.361 MHz | 1.816 MHz / 1.817 MHz / 1.818 MHz | Pass ✅ | Pass ✅ |
| Usable input swing (linear to 1 mV), slot reference, 3.0 / 3.3 V | Swing | any / any | 0.978 V / 1.130 V / 1.283 V | 0.976 V / 1.130 V / 1.284 V | Pass ✅ | Pass ✅ |
| Phase margin (equivalent), slot reference, 3.0 / 3.3 V | PM_eq | any / any | 89.035 ° / 89.044 ° / 89.054 ° | 88.245 ° / 88.255 ° / 88.265 ° | Pass ✅ | Pass ✅ |
| Ring current, slot reference, 3.0 / 3.3 V | Iq | any / any | 95.587 uA / 95.979 uA / 96.371 uA | 95.575 uA / 95.967 uA / 96.358 uA | Pass ✅ | Pass ✅ |
| Reference current itself, slot reference, 3.0 / 3.3 V (reported, never limited) | Iref | any / any | 5.000 uA / 5.000 uA / 5.000 uA | 5.000 uA / 5.000 uA / 5.000 uA | Pass ✅ | Pass ✅ |
| Gain, ideal 5 uA, 5.0 / 5.5 V | Gain | any / any | 1.99862 / 1.998945 / 1.99927 | 1.99862 / 1.998945 / 1.99927 | Pass ✅ | Pass ✅ |
| Bandwidth, ideal 5 uA, 5.0 / 5.5 V | f3dB | any / any | 2.375 MHz / 2.377 MHz / 2.380 MHz | 1.828 MHz / 1.830 MHz / 1.832 MHz | Pass ✅ | Pass ✅ |
| Usable input swing (linear to 1 mV), ideal 5 uA, 5.0 / 5.5 V | Swing | any / any | 1.250 V / 1.261 V / 1.271 V | 1.252 V / 1.263 V / 1.273 V | Pass ✅ | Pass ✅ |
| Phase margin (equivalent), ideal 5 uA, 5.0 / 5.5 V | PM_eq | any / any | 88.973 ° / 88.982 ° / 88.991 ° | 88.198 ° / 88.214 ° / 88.229 ° | Pass ✅ | Pass ✅ |
| Ring current, ideal 5 uA, 5.0 / 5.5 V | Iq | any / any | 101.248 uA / 102.407 uA / 103.566 uA | 101.229 uA / 102.386 uA / 103.542 uA | Pass ✅ | Pass ✅ |
| Reference current itself, ideal 5 uA, 5.0 / 5.5 V (reported, never limited) | Iref | any / any | 5.000 uA / 5.000 uA / 5.000 uA | 5.000 uA / 5.000 uA / 5.000 uA | Pass ✅ | Pass ✅ |
| Gain, slot reference, 5.0 / 5.5 V | Gain | any / any | 1.99862 / 1.998945 / 1.99927 | 1.99862 / 1.998945 / 1.99927 | Pass ✅ | Pass ✅ |
| Bandwidth, slot reference, 5.0 / 5.5 V | f3dB | any / any | 2.375 MHz / 2.377 MHz / 2.380 MHz | 1.828 MHz / 1.830 MHz / 1.832 MHz | Pass ✅ | Pass ✅ |
| Usable input swing (linear to 1 mV), slot reference, 5.0 / 5.5 V | Swing | any / any | 1.250 V / 1.261 V / 1.271 V | 1.252 V / 1.263 V / 1.273 V | Pass ✅ | Pass ✅ |
| Phase margin (equivalent), slot reference, 5.0 / 5.5 V | PM_eq | any / any | 88.973 ° / 88.982 ° / 88.991 ° | 88.198 ° / 88.214 ° / 88.229 ° | Pass ✅ | Pass ✅ |
| Ring current, slot reference, 5.0 / 5.5 V | Iq | any / any | 101.252 uA / 102.411 uA / 103.570 uA | 101.233 uA / 102.389 uA / 103.545 uA | Pass ✅ | Pass ✅ |
| Reference current itself, slot reference, 5.0 / 5.5 V (reported, never limited) | Iref | any / any | 5.000 uA / 5.000 uA / 5.000 uA | 5.000 uA / 5.000 uA / 5.000 uA | Pass ✅ | Pass ✅ |

Extracted layout: 79 pass, 7 fail; source netlist: 84 pass, 2 fail.
