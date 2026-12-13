# Smoke check: bias selection with per-channel legs (13 Dec redesign)

One check with typical models at 27 °C and 125 °C, using DC operating points. It is not a CACE suite.
Bench: `run_sel_smoke.py`. The output is in `results.txt`.

## Bench

- The circuit is transistor level throughout: `s16_switch_matrix` (decoder), `bias_dist_pd` (with the three bias current receivers, absorbed 13 Dec 06:15), `oa_core_pd` and `bg_core_pd`.
- Rerun after the receivers moved into `bias_dist_pd`: every value is the same to the last digit shown.
- The earlier check `macros/s16_ctrl/verification/sm_bias_smoke` is retired. It tested the xgate bias path and the standalone `s16_bias_rx`, and neither exists any more.
- 5 µA is sourced into each of `ibias0`, `ibias1` and `analog_bus3`; the last one is the external current.
- Consumers: `s2d_iref`, `d2s_iref`, `irb` and `ivcm` each feed an NMOS diode (6u/6u) behind a 0 V ammeter.

## Results

- **Every code gives every channel its own copy of the current.** No channel shares a leg.
- **Per-source currents:**

  | Source | 27 °C | 125 °C |
  |---|---|---|
  | OA | 4.89 µA | 5.47 µA |
  | Bandgap | 5.24 µA | 5.65 µA |
  | Harness | 5.08 µA | 5.08 µA |
  | External | 5.08 µA | 5.08 µA |

  Harness and external currents copy the input 1:1 (+1.7 %).
- **Mixed codes:** each channel takes its own source's value. For example, BIN 00 / BOUT 01 / BRB 10 gives 4.890 / 5.243 / 5.084 µA.
- **OA core off:**
  - BRB = 01 keeps `irb` and `ivcm` at 5.24 µA, so vcm_rb no longer depends on the OA core.
  - BRB = 10 or 11 likewise.
- **Pads off and not valid:**
  - SIG = 111 turns both pad channels off (0 µA) and keeps the replica.
  - "not valid" turns everything off.
- **Supply current I(vdd5):** 17–38 µA, depending on the code.
  - When the external current is not selected, the bench's ideal 5 µA source on analog_bus3 has no path. It returns through drain junctions to vdd5, which is why I(vdd5) reads −3.6 µA when not valid. This is a bench artifact.

## Rerun 13 Dec ~09:10 UTC: the bandgap runs whenever the word is valid (owner)

Decoder: en_bg = valid (XC4 / XC5 / XC6 removed). bias_dist_pd: ivcm is one bandgap leg on vpc_bg. Results in
`results.txt`:
- en_bg = 5 V in every valid code;
- ivcm = 5.244 uA (bandgap) in every valid code, 0 when not valid;
- every channel's own current is unchanged.
I(vdd_5v0) in OA-only codes rises by the bandgap core: about +11 .. +12 uA in this bench (all OA: 18.8 -> 30.2 uA).
