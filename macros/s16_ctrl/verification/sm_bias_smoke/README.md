# Smoke check: switch matrix bias selection with s16_bias_rx (13 Dec)

One check with typical models at 27 °C and 125 °C, using DC operating points. It is not a CACE suite.
Bench: `run_sm_bias_smoke.py`. It netlists `s16_switch_matrix.sch` with xschem, transistor level throughout.
The output is in `results.txt`.

## Bench

- Supplies: vdd5 = 5 V, vdd3 = 3.3 V, enable = 3.3 V.
- Code word: KEY valid (d20 = 1, d21 = 0), SIG = 000, IREF = 00, VCM = VREF = MON = 00, PG = 00.
- Harness currents: `ibias0` and `ibias1` each have 5 µA sourced into the slot.
- `i_oa` and `i_bg` are stand-ins for the bias_dist_pd legs: one 5 µA PMOS mirror each (20u/4u nf 2) from vdd5.
- Consumers: `s2d_iref`, `d2s_iref` and `irb` each feed an NMOS diode (nfet_06v0 6u/6u) behind a 0 V ammeter.

## Results

| Case | Is2d | Id2s | Irb |
|---|---|---|---|
| A: BIN = 10, BOUT = 00, BRB = 10 (27 °C) | 5.261 µA (ibias0 via XRX0) | 5.124 µA (i_oa) | 5.261 µA (ibias1 via XRX1) |
| B: BIN = 00, BOUT = 00, BRB = 01 (27 °C) | **2.564 µA** (i_oa, shared) | **2.564 µA** (i_oa, shared) | 5.124 µA (i_bg) |
| C: BIN = 01, BOUT = 10, BRB = 00 (27 °C) | 5.124 µA (i_bg) | 5.261 µA (ibias0) | 5.124 µA (i_oa) |
| A at 125 °C | 5.244 | 5.128 | 5.244 |
| B at 125 °C | 2.567 | 2.567 | 5.128 |

## Findings

- **The xgates are electrically fine.**
  - The on-switch drops about 5 mV at 5 µA: i_hb0 sits at 1.025 V, the consumer diode at 1.020 V.
  - From 27 °C to 125 °C the currents move by less than 0.4 %. Off-switch leakage does not show at this resolution.
- **s16_bias_rx gives 5.26 µA for 5 µA in (+5.2 %).** This is the mirrors' systematic error; the drain voltages are not matched.
- **The topology shares a source.** As drawn, the matrix has one `i_oa` and one `i_bg` net. When two channels select the same core, they split its single 5 µA leg: case B gives 2.56 µA each, **−49 %**. The same holds for `i_hb0`, which feeds both pads when BIN = BOUT = 10, and for `i_ext`.
  - This is the "cascoded PMOS branches per channel" point of MODES §4 (one branch per source and channel).
  - Wiring today, with bias_dist_pd's pins unchanged: `i_oa` = iout1, `i_bg` = the ivcm leg.
