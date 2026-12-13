<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# Bus resistors RB0 / RB1 in signal modes E and F (TO CONFIRM 3)

**Question (owner, 13 Dec):** simulate the bus resistors in modes E and F. The proposal is 5 kΩ on RB0 / RB1, down
from 50 kΩ (`s16_switch_matrix.sch` revision 2; `docs/migration/coordinator/S16_SWITCH_MATRIX_MODES.md` section 7).

**Answer:**
- **Stability is not a concern.** Modes E / F are stable for every resistor from 0 to 500 kΩ, and every bus
  capacitance from 10 pF to 1 nF, over all corners. The lowest phase margin is 89.7°; mode A's is 75.0°.
- **Between 0 and about 100 kΩ the resistor value hardly matters.** The bus capacitance becomes the input pad's
  load, so in E / F the whole signal path slows down, the path to the output pad included:
  - about 125 kHz with 10 pF;
  - 30 kHz with 50 pF;
  - 8 kHz with 200 pF;
  - 1.6 kHz with 1 nF;
  - against 1.72 MHz in mode A.
- **50 kΩ isolated the bus no better than 5 kΩ** (24 kHz against 30 kHz at 50 pF).
- **Isolation needs 200 kΩ or more:**
  - at 500 kΩ the pad keeps 1.3 MHz;
  - the bus then carries a slow copy (22 kHz at 10 pF, 5 kHz at 50 pF);
  - modes C / D would be just as slow.
- **The instrument on the bus matters more than the resistor.** A 1 MΩ input lowers `outp - outn` by 7 to 9.5 % and
  moves the common mode by 80 to 113 mV, whatever the resistor. E / F read-outs need a meter of at least about
  100 MΩ.

- **Transient:** no overshoot in any case.
  - With 5 kΩ, 1 % settling takes 4.8 to 28 µs at 10 / 50 pF; mode A takes 0.36 to 0.48 µs.
  - 50 kΩ and 200 kΩ settle *slower* than 5 kΩ: the pole-zero doublet adds a slow tail.

**Decision (owner, 13 Dec):** "It is acceptable for the (already crappy) input pad to become slower when loaded by
the analog bus lines, as long as the part remains stable." It is stable everywhere, so **RB0 / RB1 = 5 kΩ is
closed.** E / F are monitor modes for DC and low frequencies. Their bandwidth is set by the bus, and they need a
high-impedance meter.

## Bench

`sim_bus_ef.py` adds the bus branch of mode E to the input pad's own benches
(`macros/gf180mcu_IOPadSingle2Diff/scripts/sim`: `tb.py`, `loop.py`, `ng.py`; the unsplit pad, as in its loop and
bandwidth checks). Per output:

```
outp -- XSB1 xgate (vdd = vdd_5v0 = DVDD) -- bus0 -- RB0 ppolyf_u_1k_6p0 W 1 um, L swept -- analog_bus0 pin
     -- harness bus switch analog_switch_med (analog_ena) -- bus line: Cbus to ground [, instrument resistance]
```

and `outn` the same to bus 1.

**What else loads the outputs:**
- the pad's own load allowance of 0.5 pF per output (switches, route, output-pad inputs);
- the laid-out wiring, 170 fF each and 52 fF between the outputs.

**Models:**
- `xgate` and `analog_switch_med` are the netlists of `macros/glue`. The harness uses `analog_switch_med` as its
  per-slot bus switch: `chipalooza_frame.sch` of the harness, instance `x23[3:0]` per slot.
- The resistor is the PDK device.
- `Cbus` lumps the on-chip bus line, the 17 other slots' switches, the pad, the package, the board and the instrument.

**E and F load the input pad identically.** F swaps only which output-pad input each output drives through `lx`, so
one bench covers both.

**Analyses:**

| Analysis | What |
| --- | --- |
| `loop` | the input pad's differential and common-mode loop gain, broken at the feedback inputs as in `loop.py`: phase margin, gain margin, crossover, number of 0 dB crossings |
| `closed` | closed-loop AC from the pad to `outp - outn`, and to the bus lines at the instrument: -3 dB bandwidth, peaking |
| `dcload` | `outp - outn` with the pad at vref + 0.25 V: mode A, mode E unloaded, mode E with 1 MΩ on each bus line |
| `tran` | pad step of 0.1 V (`outp - outn` 0.2 V): overshoot and 1 % settling of `outp - outn` and of the bus lines. The pad's two MOS load capacitors are linear here (`netlist/sim/s2d_mpdda_lincap.spice`), as in its own transient checks. |

**Sweep:**
- `typ`: typical, 27 C, ring 3.0 / 3.3 / 5.0 V; RB 0, 2, 5, 10, 20, 50, 100, 200, 500 kΩ; Cbus 10 p, 50 p, 200 p, 1 n.
- `corners`: 5 MOS corners × -40 / 27 / 125 C × ring 3.0 / 3.3 / 5.5 V; RB 0, 5, 50, 200 kΩ; all four Cbus.
- `dc` and `tran`: subsets, see the tables.

The ring sets both the pad and the switches' `vdd` (`vdd_5v0` is the pad `DVDD`).

## Why the resistor does not isolate the bus below about 100 kΩ

The input pad's amplifier is an OTA with a high-impedance output.

**Its gm·β.** In mode A the loop crosses 0 dB at 1.72 MHz with about 0.77 pF of differential output load. So
gm·β ≈ 2π · 1.72 MHz · 0.77 pF ≈ 8 µS, and 1/(gm·β) ≈ 120 kΩ.

**The bus branch** is the series resistance R_s in front of Cbus:
- R_s = xgate (4.4 to 34 kΩ, `macros/glue/README.md`) + RB + harness switch (≤ 0.17 kΩ).

**If R_s ≪ 1/(gm·β):**
- the loop sees Cbus;
- it crosses over at gm·β / (2π·Cbus), about 1.72 MHz · 0.77 pF / Cbus;
- a single pole: phase margin about 90°, bandwidth about 130 kHz at 10 pF.

**If R_s ≫ 1/(gm·β):**
- the loop gain behind the zero at 1/(2π·R_s·Cbus) stays above 1;
- the crossover returns to the pad's own output pole;
- the bus becomes an RC low-pass, 1/(2π·R_s·Cbus).

**In between** (about 100 to 200 kΩ), a pole-zero doublet: the phase margin is large, but the closed-loop response
sags.

**The DC load follows the same logic.** With a resistive load R_L on the bus, the DC loop gain falls to about
gm·β·R_L, which is about 8 for 1 MΩ. For 0.1 % the instrument must be above about 1000 / (gm·β), about 120 MΩ.

## Results

<!-- generated by report_bus_ef.py; rerun it after a new sweep -->
### Typical, 27 C

#### Ring 3.0 V

Mode A (no bus): closed-loop bandwidth 1.72 MHz, loop fc 1.72 MHz, phase margin DM 89.4 / CM 79.9 deg.

Mode E / F. Each cell: closed-loop bandwidth pad to outp - outn | pad to the bus lines at the instrument | lowest phase margin of the DM and CM loops (deg).

| RB0 / RB1 | Cbus 10p | Cbus 50p | Cbus 200p | Cbus 1n |
| --- | --- | --- | --- | --- |
| none | 129.2 kHz \| 129.1 kHz \| 91 | 31.6 kHz \| 31.5 kHz \| 92 | 8.2 kHz \| 8.2 kHz \| 92 | 1.7 kHz \| 1.7 kHz \| 92 |
| 2 k | 126.9 kHz \| 126.6 kHz \| 92 | 30.9 kHz \| 30.9 kHz \| 93 | 8.1 kHz \| 8.0 kHz \| 93 | 1.6 kHz \| 1.6 kHz \| 93 |
| 5 k | 123.9 kHz \| 123.2 kHz \| 94 | 30.1 kHz \| 29.9 kHz \| 95 | 7.9 kHz \| 7.8 kHz \| 95 | 1.6 kHz \| 1.6 kHz \| 95 |
| 10 k | 119.6 kHz \| 117.9 kHz \| 96 | 29.0 kHz \| 28.5 kHz \| 98 | 7.5 kHz \| 7.4 kHz \| 98 | 1.5 kHz \| 1.5 kHz \| 98 |
| 20 k | 112.9 kHz \| 108.6 kHz \| 102 | 27.2 kHz \| 26.1 kHz \| 104 | 7.1 kHz \| 6.8 kHz \| 105 | 1.4 kHz \| 1.4 kHz \| 105 |
| 50 k | 101.5 kHz \| 87.4 kHz \| 120 | 24.2 kHz \| 20.7 kHz \| 125 | 6.3 kHz \| 5.4 kHz \| 126 | 1.3 kHz \| 1.1 kHz \| 126 |
| 100 k | 97.9 kHz \| 65.7 kHz \| 144 | 23.4 kHz \| 15.4 kHz \| 146 | 6.1 kHz \| 4.0 kHz \| 146 | 1.2 kHz \| 813 Hz \| 146 |
| 200 k | 179.3 kHz \| 43.7 kHz \| 108 | 49.4 kHz \| 10.1 kHz \| 108 | 13.3 kHz \| 2.6 kHz \| 108 | 3.7 kHz \| 546 Hz \| 108 |
| 500 k | 1.30 MHz \| 21.7 kHz \| 91 | 1.30 MHz \| 5.0 kHz \| 91 | 1.31 MHz \| 1.3 kHz \| 91 | 1.38 MHz \| 296 Hz \| 91 |

#### Ring 3.3 V

Mode A (no bus): closed-loop bandwidth 1.72 MHz, loop fc 1.72 MHz, phase margin DM 89.4 / CM 79.9 deg.

Mode E / F. Each cell: closed-loop bandwidth pad to outp - outn | pad to the bus lines at the instrument | lowest phase margin of the DM and CM loops (deg).

| RB0 / RB1 | Cbus 10p | Cbus 50p | Cbus 200p | Cbus 1n |
| --- | --- | --- | --- | --- |
| none | 129.9 kHz \| 129.9 kHz \| 91 | 31.7 kHz \| 31.7 kHz \| 91 | 8.3 kHz \| 8.3 kHz \| 92 | 1.7 kHz \| 1.7 kHz \| 92 |
| 2 k | 127.6 kHz \| 127.3 kHz \| 92 | 31.1 kHz \| 31.0 kHz \| 93 | 8.1 kHz \| 8.1 kHz \| 93 | 1.6 kHz \| 1.6 kHz \| 93 |
| 5 k | 124.5 kHz \| 123.9 kHz \| 93 | 30.3 kHz \| 30.1 kHz \| 95 | 7.9 kHz \| 7.8 kHz \| 95 | 1.6 kHz \| 1.6 kHz \| 95 |
| 10 k | 120.2 kHz \| 118.5 kHz \| 96 | 29.1 kHz \| 28.7 kHz \| 98 | 7.6 kHz \| 7.5 kHz \| 98 | 1.5 kHz \| 1.5 kHz \| 98 |
| 20 k | 113.3 kHz \| 109.1 kHz \| 102 | 27.3 kHz \| 26.2 kHz \| 104 | 7.1 kHz \| 6.8 kHz \| 104 | 1.4 kHz \| 1.4 kHz \| 105 |
| 50 k | 101.7 kHz \| 87.8 kHz \| 120 | 24.3 kHz \| 20.8 kHz \| 124 | 6.3 kHz \| 5.4 kHz \| 126 | 1.3 kHz \| 1.1 kHz \| 126 |
| 100 k | 98.1 kHz \| 65.9 kHz \| 144 | 23.4 kHz \| 15.4 kHz \| 146 | 6.1 kHz \| 4.0 kHz \| 146 | 1.2 kHz \| 815 Hz \| 146 |
| 200 k | 178.5 kHz \| 43.8 kHz \| 108 | 49.0 kHz \| 10.2 kHz \| 108 | 13.2 kHz \| 2.6 kHz \| 108 | 3.6 kHz \| 547 Hz \| 108 |
| 500 k | 1.30 MHz \| 21.8 kHz \| 91 | 1.30 MHz \| 5.0 kHz \| 91 | 1.31 MHz \| 1.3 kHz \| 91 | 1.38 MHz \| 297 Hz \| 91 |

#### Ring 5.0 V

Mode A (no bus): closed-loop bandwidth 1.73 MHz, loop fc 1.73 MHz, phase margin DM 89.3 / CM 79.8 deg.

Mode E / F. Each cell: closed-loop bandwidth pad to outp - outn | pad to the bus lines at the instrument | lowest phase margin of the DM and CM loops (deg).

| RB0 / RB1 | Cbus 10p | Cbus 50p | Cbus 200p | Cbus 1n |
| --- | --- | --- | --- | --- |
| none | 132.3 kHz \| 132.3 kHz \| 90 | 32.3 kHz \| 32.3 kHz \| 91 | 8.4 kHz \| 8.4 kHz \| 91 | 1.7 kHz \| 1.7 kHz \| 91 |
| 2 k | 129.8 kHz \| 129.7 kHz \| 91 | 31.6 kHz \| 31.5 kHz \| 92 | 8.2 kHz \| 8.2 kHz \| 92 | 1.7 kHz \| 1.7 kHz \| 92 |
| 5 k | 126.6 kHz \| 126.1 kHz \| 93 | 30.7 kHz \| 30.6 kHz \| 94 | 8.0 kHz \| 8.0 kHz \| 94 | 1.6 kHz \| 1.6 kHz \| 94 |
| 10 k | 122.0 kHz \| 120.7 kHz \| 96 | 29.5 kHz \| 29.1 kHz \| 97 | 7.7 kHz \| 7.6 kHz \| 97 | 1.6 kHz \| 1.5 kHz \| 97 |
| 20 k | 114.8 kHz \| 110.9 kHz \| 101 | 27.6 kHz \| 26.6 kHz \| 103 | 7.2 kHz \| 6.9 kHz \| 104 | 1.5 kHz \| 1.4 kHz \| 104 |
| 50 k | 102.7 kHz \| 89.0 kHz \| 119 | 24.5 kHz \| 21.0 kHz \| 124 | 6.3 kHz \| 5.4 kHz \| 125 | 1.3 kHz \| 1.1 kHz \| 125 |
| 100 k | 98.7 kHz \| 66.7 kHz \| 145 | 23.4 kHz \| 15.6 kHz \| 147 | 6.1 kHz \| 4.0 kHz \| 147 | 1.2 kHz \| 822 Hz \| 147 |
| 200 k | 177.7 kHz \| 44.2 kHz \| 108 | 48.3 kHz \| 10.2 kHz \| 108 | 13.0 kHz \| 2.6 kHz \| 108 | 3.5 kHz \| 550 Hz \| 108 |
| 500 k | 1.30 MHz \| 21.9 kHz \| 91 | 1.31 MHz \| 5.0 kHz \| 91 | 1.31 MHz \| 1.3 kHz \| 91 | 1.39 MHz \| 297 Hz \| 91 |

### Corners: 5 MOS corners x -40 / 27 / 125 C x ring 3.0 / 3.3 / 5.5 V

| Mode | RB0 / RB1 | Cbus | runs | errors | PM min (deg), where | GM min (dB) | loop fc range | 0 dB crossings max |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | – | – | 90 | 0 | 75.0 (cm, ff, 125 C, 3.0 V) | 36.5 | 1.38 MHz .. 2.38 MHz | 1 |
| E | none | 10p | 90 | 0 | 89.7 (cm, ff, 27 C, 5.5 V) | 43.5 | 108.5 kHz .. 168.4 kHz | 1 |
| E | none | 50p | 90 | 0 | 90.3 (cm, fs, -40 C, 5.5 V) | 43.5 | 26.6 kHz .. 40.9 kHz | 1 |
| E | none | 200p | 90 | 0 | 90.5 (cm, fs, -40 C, 5.5 V) | 43.5 | 7.0 kHz .. 10.6 kHz | 1 |
| E | none | 1n | 90 | 0 | 90.5 (cm, fs, -40 C, 5.5 V) | 43.5 | 1.4 kHz .. 2.2 kHz | 1 |
| E | 5 k | 10p | 90 | 0 | 92.4 (cm, ff, 125 C, 5.5 V) | 42.5 | 108.8 kHz .. 168.8 kHz | 1 |
| E | 5 k | 50p | 90 | 0 | 93.7 (cm, fs, 27 C, 5.5 V) | 42.5 | 26.7 kHz .. 41.0 kHz | 1 |
| E | 5 k | 200p | 90 | 0 | 93.9 (cm, fs, 27 C, 5.5 V) | 42.5 | 7.0 kHz .. 10.7 kHz | 1 |
| E | 5 k | 1n | 90 | 0 | 93.9 (dm, fs, 27 C, 5.5 V) | 42.5 | 1.4 kHz .. 2.2 kHz | 1 |
| E | 50 k | 10p | 90 | 0 | 116.5 (cm, ff, 125 C, 5.5 V) | 41.2 | 130.7 kHz .. 194.9 kHz | 1 |
| E | 50 k | 50p | 90 | 0 | 121.0 (dm, ff, 125 C, 5.5 V) | 41.2 | 33.1 kHz .. 48.3 kHz | 1 |
| E | 50 k | 200p | 90 | 0 | 122.0 (dm, ff, 125 C, 5.5 V) | 41.2 | 8.7 kHz .. 12.6 kHz | 1 |
| E | 50 k | 1n | 90 | 0 | 122.3 (dm, ff, 125 C, 5.5 V) | 41.2 | 1.8 kHz .. 2.6 kHz | 1 |
| E | 200 k | 10p | 90 | 0 | 106.6 (cm, ff, 125 C, 5.5 V) | 41.2 | 1.21 MHz .. 2.02 MHz | 1 |
| E | 200 k | 50p | 90 | 0 | 106.4 (cm, ff, 125 C, 5.5 V) | 41.2 | 1.23 MHz .. 2.05 MHz | 1 |
| E | 200 k | 200p | 90 | 0 | 106.4 (cm, ff, 125 C, 5.5 V) | 41.2 | 1.23 MHz .. 2.06 MHz | 1 |
| E | 200 k | 1n | 90 | 0 | 106.4 (cm, ff, 125 C, 5.5 V) | 41.2 | 1.23 MHz .. 2.06 MHz | 1 |

### DC: a 1 MOhm instrument on each bus line (pad at vref + 0.25 V, ideal outp - outn = 0.5 V)

| Ring | Corner | RB0 / RB1 | outp - outn, A (mV) | E, no load | E, 1 MOhm | error | common mode shift (mV) | bus lines, 1 MOhm (mV) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 3.0 V | ff -40 C | none | 499.5 | 499.5 | 463.2 | -7.3 % | -81 | 461.7 |
| 3.0 V | ff -40 C | 5 k | 499.5 | 499.5 | 463.4 | -7.2 % | -81 | 459.6 |
| 3.0 V | ff -40 C | 50 k | 499.5 | 499.5 | 464.6 | -7.0 % | -78 | 443.4 |
| 3.0 V | ff -40 C | 200 k | 499.5 | 499.5 | 468.3 | -6.3 % | -70 | 396.7 |
| 3.0 V | ss 125 C | none | 499.3 | 499.2 | 452.0 | -9.5 % | -103 | 447.0 |
| 3.0 V | ss 125 C | 5 k | 499.3 | 499.2 | 452.2 | -9.4 % | -103 | 444.7 |
| 3.0 V | ss 125 C | 50 k | 499.3 | 499.2 | 454.3 | -9.0 % | -98 | 425.0 |
| 3.0 V | ss 125 C | 200 k | 499.3 | 499.2 | 460.1 | -7.8 % | -85 | 370.4 |
| 3.0 V | typical 27 C | none | 499.5 | 499.4 | 457.8 | -8.3 % | -93 | 455.1 |
| 3.0 V | typical 27 C | 5 k | 499.5 | 499.4 | 458.0 | -8.3 % | -92 | 452.9 |
| 3.0 V | typical 27 C | 50 k | 499.5 | 499.4 | 459.7 | -8.0 % | -89 | 434.6 |
| 3.0 V | typical 27 C | 200 k | 499.5 | 499.4 | 464.3 | -7.0 % | -78 | 383.1 |
| 3.3 V | ff -40 C | none | 499.7 | 499.7 | 463.5 | -7.2 % | -88 | 462.2 |
| 3.3 V | ff -40 C | 5 k | 499.7 | 499.7 | 463.7 | -7.2 % | -88 | 460.2 |
| 3.3 V | ff -40 C | 50 k | 499.7 | 499.7 | 464.9 | -7.0 % | -85 | 443.9 |
| 3.3 V | ff -40 C | 200 k | 499.7 | 499.7 | 468.5 | -6.2 % | -76 | 397.1 |
| 3.3 V | ss 125 C | none | 499.7 | 499.7 | 452.9 | -9.4 % | -113 | 449.0 |
| 3.3 V | ss 125 C | 5 k | 499.7 | 499.7 | 453.2 | -9.3 % | -112 | 446.6 |
| 3.3 V | ss 125 C | 50 k | 499.7 | 499.7 | 455.2 | -8.9 % | -107 | 426.8 |
| 3.3 V | ss 125 C | 200 k | 499.7 | 499.7 | 460.9 | -7.8 % | -93 | 371.8 |
| 3.3 V | typical 27 C | none | 499.7 | 499.7 | 458.1 | -8.3 % | -101 | 455.9 |
| 3.3 V | typical 27 C | 5 k | 499.7 | 499.7 | 458.3 | -8.3 % | -101 | 453.7 |
| 3.3 V | typical 27 C | 50 k | 499.7 | 499.7 | 459.9 | -8.0 % | -97 | 435.4 |
| 3.3 V | typical 27 C | 200 k | 499.7 | 499.7 | 464.6 | -7.0 % | -85 | 383.7 |
| 5.5 V | ff -40 C | none | 499.5 | 499.5 | 463.3 | -7.3 % | -88 | 462.8 |
| 5.5 V | ff -40 C | 5 k | 499.5 | 499.5 | 463.4 | -7.2 % | -87 | 460.8 |
| 5.5 V | ff -40 C | 50 k | 499.5 | 499.5 | 464.7 | -7.0 % | -84 | 444.5 |
| 5.5 V | ff -40 C | 200 k | 499.5 | 499.5 | 468.3 | -6.3 % | -75 | 397.6 |
| 5.5 V | ss 125 C | none | 499.6 | 499.6 | 452.5 | -9.4 % | -113 | 451.4 |
| 5.5 V | ss 125 C | 5 k | 499.6 | 499.6 | 452.7 | -9.4 % | -112 | 449.0 |
| 5.5 V | ss 125 C | 50 k | 499.6 | 499.6 | 454.8 | -9.0 % | -107 | 429.0 |
| 5.5 V | ss 125 C | 200 k | 499.6 | 499.6 | 460.6 | -7.8 % | -93 | 373.6 |
| 5.5 V | typical 27 C | none | 499.6 | 499.6 | 457.8 | -8.4 % | -101 | 457.2 |
| 5.5 V | typical 27 C | 5 k | 499.6 | 499.6 | 458.0 | -8.3 % | -100 | 455.0 |
| 5.5 V | typical 27 C | 50 k | 499.6 | 499.6 | 459.7 | -8.0 % | -96 | 436.5 |
| 5.5 V | typical 27 C | 200 k | 499.6 | 499.6 | 464.4 | -7.1 % | -85 | 384.6 |

### Transient: pad step 0.1 V (outp - outn step 0.2 V), linear MOS load capacitors

| Ring | Corner | Mode | RB0 / RB1 | Cbus | outp - outn: overshoot, 1 % settling | bus lines: overshoot, 1 % settling |
| --- | --- | --- | --- | --- | --- | --- |
| 3.0 V | ff -40 C | A | – | – | 0.0 %, 0.36 us | – |
| 3.0 V | ff -40 C | E | none | 10p | 0.0 %, 4.76 us | 0.0 %, 4.78 us |
| 3.0 V | ff -40 C | E | none | 50p | 0.0 %, 19.60 us | 0.0 %, 19.70 us |
| 3.0 V | ff -40 C | E | 5 k | 10p | 0.0 %, 4.94 us | 0.0 %, 5.02 us |
| 3.0 V | ff -40 C | E | 5 k | 50p | 0.0 %, 20.46 us | 0.0 %, 20.80 us |
| 3.0 V | ff -40 C | E | 50 k | 10p | 0.0 %, 6.44 us | 0.0 %, 7.12 us |
| 3.0 V | ff -40 C | E | 50 k | 50p | 0.0 %, 27.22 us | 0.0 %, 30.22 us |
| 3.0 V | ff -40 C | E | 200 k | 10p | 0.0 %, 10.70 us | 0.0 %, 14.28 us |
| 3.0 V | ff -40 C | E | 200 k | 50p | 0.0 %, 46.00 us | 0.0 %, 61.80 us |
| 3.0 V | ss 125 C | A | – | – | 0.0 %, 0.48 us | – |
| 3.0 V | ss 125 C | E | none | 10p | 0.0 %, 6.60 us | 0.0 %, 6.68 us |
| 3.0 V | ss 125 C | E | none | 50p | 0.0 %, 26.84 us | 0.0 %, 27.14 us |
| 3.0 V | ss 125 C | E | 5 k | 10p | 0.0 %, 6.84 us | 0.0 %, 6.98 us |
| 3.0 V | ss 125 C | E | 5 k | 50p | 0.0 %, 27.90 us | 0.0 %, 28.52 us |
| 3.0 V | ss 125 C | E | 50 k | 10p | 0.0 %, 8.82 us | 0.0 %, 9.78 us |
| 3.0 V | ss 125 C | E | 50 k | 50p | 0.0 %, 36.74 us | 0.0 %, 40.86 us |
| 3.0 V | ss 125 C | E | 200 k | 10p | 0.0 %, 14.48 us | 0.0 %, 19.32 us |
| 3.0 V | ss 125 C | E | 200 k | 50p | 0.0 %, 61.34 us | 0.0 %, 82.20 us |
| 3.0 V | typical 27 C | A | – | – | 0.0 %, 0.42 us | – |
| 3.0 V | typical 27 C | E | none | 10p | 0.0 %, 5.64 us | 0.0 %, 5.68 us |
| 3.0 V | typical 27 C | E | none | 50p | 0.0 %, 23.10 us | 0.0 %, 23.26 us |
| 3.0 V | typical 27 C | E | 5 k | 10p | 0.0 %, 5.86 us | 0.0 %, 5.96 us |
| 3.0 V | typical 27 C | E | 5 k | 50p | 0.0 %, 24.06 us | 0.0 %, 24.52 us |
| 3.0 V | typical 27 C | E | 50 k | 10p | 0.0 %, 7.62 us | 0.0 %, 8.42 us |
| 3.0 V | typical 27 C | E | 50 k | 50p | 0.0 %, 31.96 us | 0.0 %, 35.50 us |
| 3.0 V | typical 27 C | E | 200 k | 10p | 0.0 %, 12.60 us | 0.0 %, 16.84 us |
| 3.0 V | typical 27 C | E | 200 k | 50p | 0.0 %, 53.86 us | 0.0 %, 72.34 us |
| 5.5 V | ff -40 C | A | – | – | 0.0 %, 0.36 us | – |
| 5.5 V | ff -40 C | E | none | 10p | 0.0 %, 4.66 us | 0.0 %, 4.66 us |
| 5.5 V | ff -40 C | E | none | 50p | 0.0 %, 19.22 us | 0.0 %, 19.26 us |
| 5.5 V | ff -40 C | E | 5 k | 10p | 0.0 %, 4.84 us | 0.0 %, 4.90 us |
| 5.5 V | ff -40 C | E | 5 k | 50p | 0.0 %, 20.08 us | 0.0 %, 20.38 us |
| 5.5 V | ff -40 C | E | 50 k | 10p | 0.0 %, 6.32 us | 0.0 %, 6.98 us |
| 5.5 V | ff -40 C | E | 50 k | 50p | 0.0 %, 26.86 us | 0.0 %, 29.78 us |
| 5.5 V | ff -40 C | E | 200 k | 10p | 0.0 %, 10.56 us | 0.0 %, 14.12 us |
| 5.5 V | ff -40 C | E | 200 k | 50p | 0.0 %, 45.62 us | 0.0 %, 61.30 us |
| 5.5 V | ss 125 C | A | – | – | 0.0 %, 0.48 us | – |
| 5.5 V | ss 125 C | E | none | 10p | 0.0 %, 6.40 us | 0.0 %, 6.42 us |
| 5.5 V | ss 125 C | E | none | 50p | 0.0 %, 26.00 us | 0.0 %, 26.10 us |
| 5.5 V | ss 125 C | E | 5 k | 10p | 0.0 %, 6.62 us | 0.0 %, 6.72 us |
| 5.5 V | ss 125 C | E | 5 k | 50p | 0.0 %, 27.08 us | 0.0 %, 27.50 us |
| 5.5 V | ss 125 C | E | 50 k | 10p | 0.0 %, 8.60 us | 0.0 %, 9.50 us |
| 5.5 V | ss 125 C | E | 50 k | 50p | 0.0 %, 35.96 us | 0.0 %, 39.80 us |
| 5.5 V | ss 125 C | E | 200 k | 10p | 0.0 %, 14.26 us | 0.0 %, 18.96 us |
| 5.5 V | ss 125 C | E | 200 k | 50p | 0.0 %, 60.64 us | 0.0 %, 81.08 us |
| 5.5 V | typical 27 C | A | – | – | 0.0 %, 0.42 us | – |
| 5.5 V | typical 27 C | E | none | 10p | 0.0 %, 5.50 us | 0.0 %, 5.52 us |
| 5.5 V | typical 27 C | E | none | 50p | 0.0 %, 22.60 us | 0.0 %, 22.64 us |
| 5.5 V | typical 27 C | E | 5 k | 10p | 0.0 %, 5.72 us | 0.0 %, 5.80 us |
| 5.5 V | typical 27 C | E | 5 k | 50p | 0.0 %, 23.56 us | 0.0 %, 23.90 us |
| 5.5 V | typical 27 C | E | 50 k | 10p | 0.0 %, 7.46 us | 0.0 %, 8.24 us |
| 5.5 V | typical 27 C | E | 50 k | 50p | 0.0 %, 31.48 us | 0.0 %, 34.88 us |
| 5.5 V | typical 27 C | E | 200 k | 10p | 0.0 %, 12.42 us | 0.0 %, 16.60 us |
| 5.5 V | typical 27 C | E | 200 k | 50p | 0.0 %, 53.38 us | 0.0 %, 71.64 us |

## Rerun

```
cd macros/s16_ctrl/verification/bus_resistors
S2D_TMP=/tmp/busres python3 sim_bus_ef.py results            # all stages, about 25 min on 4 cores
python3 report_bus_ef.py results > /tmp/tables.md             # the tables above
```

Not covered here:
- **Mode D:** RB in series with the output pad's input gates; at 5 kΩ that is a pole far above the pad's bandwidth.
- **RB2 / RB3.** Bus 3 carries 10 to 50 µA (< 0.1 V across 2 kΩ). Bus 2's monitor (`MON`) loads the replica bias
  output with the bus capacitance in the same way as here. That check belongs to the `pad_ref_rb` macro: it has
  bypass capacitors and an output resistance of ≤ 30 kΩ.
