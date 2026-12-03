# Input-pad deck on the split, extracted amplifier (session l2-input-pad, 2026-12-03)

Coordinator's task (07:15 UTC): run the deck on the split model with g1-test-decks' 17 parameters
(`docs/migration/g1-test-decks/S2D_SYS_DECK.md`), compare it row by row with g1-test-decks' `sysbodytie` results, and
report the pass / fail / error counts and every row that differs, with its cause.

**Model `pexsplit`** (`verification/acceptance/models/gf180mcu_IOPadSingle2Diff_pexsplit.spice`,
`scripts/sim_l2/split_pex_model.py 20 1`):
- the extracted pad part (`76aaa1ec`, `pex_magic.sh`) and the extracted compacted `s2d_slot` (`e28c3c62`), joined as
  g2's `s2d_sys`;
- l2-slot's wiring between them estimated [I]: 20 fF on each output, 1 fF on x, y, vbp, vcm.

**Reference `sysbodytie`:** g1-test-decks' model, the `s2d_sys` sheet with the pad resistors' bodies tied to DVDD. The
owner has since fixed the sheet and the model is deleted; its netlist is identical to `--model design`'s
(g1-test-decks `0fd0d8cb`), so the reference runs are now rerun with `--model design` (the result folders keep their
`sysbodytie*` names). Numbers: [V], from the `summary.md` named. Tables: `scripts/sim_l2/compare_rows.py`.

## 1. Full deck, g1's 17-parameter command (the comparison asked for) [V]

`run_deck.py .../gf180mcu_IOPadSingle2Diff.yaml --model pexsplit -p <the 17 parameters of S2D_SYS_DECK.md> -j 4`
-> `results/pexsplit/`; reference `results/sysbodytie/` (g1-test-decks). Table: `split_deck_full_vs_sysbodytie.md`.

| | Pass | Fail | Error | Skip |
| --- | ---: | ---: | ---: | ---: |
| split, extracted (`pexsplit`) | **76** | **7** | **0** | 9 |
| `sysbodytie` (g1-test-decks) | 72 | 6 | 5 | 9 |

**Rows whose status differs (6):**

| # | Row | split | sysbodytie | Cause |
| ---: | --- | --- | --- | --- |
| 46-50 | pd_3v3 group: ring current, VDD current, pad leakage, differential output, output CM (all off) | Pass | Error | g1's two non-converging operating points (run_32 / run_34, netlist line order, S2D_SYS_DECK.md "pd_3v3") converge in the extracted netlist. Numerical, not a circuit change. |
| 61 | Input offset, mismatch (limit +-20 mV) | **Fail**: min -20.539 mV | Pass: -13.014 .. 14.394 mV | Monte Carlo sampling, section 3. The extracted netlist has other instance names and line order, so other random draws; the spread is the same. |

The other six Fail rows fail in both, as before the split: INL (rows 3, 9), input range low / high end (22, 23), and
the two PROPOSED 5 V range limits (24, 25).

**Rows with the same status and different numbers** (64 rows), grouped by cause:

| Rows | Change, split vs sysbodytie | Cause |
| --- | --- | --- |
| Bandwidth (27, 70, 76, 82, 88) | -12.6 % .. -12.9 % at every corner. min 1.665 MHz (was 1.910), typ 2.061 (2.350), max 2.595 (2.934); limit 1 MHz | Layout C of the outputs: about 70 fF each in the two parts plus the 20 fF estimate, and the layout's junction areas. |
| Phase margin (28, 29, 72, 78, 84, 90) | within -0.6 .. +0.6 deg; min 87.6 / 70.1 deg (limits 60 / 55) | Parasitic poles, small. |
| PSRR DVSS (32, 33) | -5 .. -8 dB (115.7 .. 122.2 dB at 1 kHz, limit 60 dB) | Extracted coupling of internal nodes to the routed vss and the substrate. |
| PSRR DVDD, CMRR, CM response to DVDD (30, 31, 34, 35) | -1.3 .. -3.2 dB at typ; CMvdd min -70.2 dB (was -82.5) | Same, smaller. |
| Output CM error (4, 10, 16, 21) | narrower spread, e.g. -9.0 .. 4.7 mV (was -17.1 .. 9.4); limit +-30 mV | Device geometry from the layout (drain / source areas and perimeters) shifts the operating points by a few mV. |
| INL (3, 9, 15, 20) | +-2 .. 23 % on values that fail as before (5 V row 9: 1.47 / 6.60 / 17.64 mV, was 1.19 / 6.77 / 19.90) | Same as the CM error: operating-point shifts. |
| Input range, usable swing (22-25, 71, 77, 83, 89) | a few % | Same. The 5 V low-end minimum is 0.021 V (was 0.008 V, g1's window_5v0 run_05 edge). |
| Noise (43-45) | output noise -4.6 % (lower bandwidth); input-referred within 1 % | Bandwidth. |
| Off currents, pad leakage, fault rows (51, 53, 54, 64-68) | ring current off (5 V) +16 % (nA level, limit 1515 nA); others within 1.3 % | Junction areas of the layout (leakage). |
| MC rows 36-38, 62, 63 | other values, all Pass | Monte Carlo draws (section 3). |
| Gain, ring currents | 0.0 .. 0.1 % | - |

**The split, extracted, changes no Pass into Fail except the Monte Carlo offset row; it removes the five Error rows.**

## 2. Typical corner, the same conditions for both [V]

To separate parasitics from corners: the deck's typical copy (`scripts/layout/deck_typ.py`, regenerated from the
current yaml), the 15 non-Monte-Carlo parameters of the command, on both models (`--model pexsplit` and, for the
reference, now `--model design`: same netlist as `sysbodytie`, g1-test-decks `0fd0d8cb`). `results/pexsplit_typ17/`,
`results/sysbodytie_typ17/` (`COMMAND.txt` in each); table `split_deck_typ17_vs_sysbodytie.md`.

| | Pass | Fail | Error | Skip |
| --- | ---: | ---: | ---: | ---: |
| split, extracted | 75 | 2 | 0 | 9 |
| sysbodytie | 70 | 2 | 5 | 9 |

Same pattern: both fail INL (5 V group) and the PROPOSED 5 V input-range high end; the five pd_3v3 rows are Error only
in `sysbodytie`. Bandwidth 2.061 vs 2.350 MHz (-12.3 %), PSRR DVSS -5.2 dB, CMRR -3.2 dB, output noise -4.6 %.

## 3. Monte Carlo: the offset row [V]

`run_deck.py .../gf180mcu_IOPadSingle2Diff.yaml --model <m> --tag mc -p ac_mm_params mm_params`, for `pexsplit` and the
reference (run as `sysbodytie`, rerun now as `--model design`: same netlist, g1-test-decks `0fd0d8cb`);
`results/pexsplit_mc/`, `results/sysbodytie_mc/` (the latter reproduces g1's numbers exactly, seed 12345); table `split_deck_mc_vs_sysbodytie.md`. All 30 draws per model, from the per-iteration data:

| mm_params, 30 draws | split: mean / sd / min / max | sysbodytie: mean / sd / min / max |
| --- | --- | --- |
| Input offset Vos_in (mV) | -0.81 / **6.54** / -20.54 / 8.77 | -0.87 / **7.45** / -13.01 / 14.39 |
| Output CM error (mV) | -1.00 / 12.40 / -26.63 / 22.00 | -4.72 / 11.01 / -25.74 / 16.44 |
| INL (mV) | 0.40 / 0.20 / 0.04 / 0.80 | 0.35 / 0.21 / 0.10 / 0.89 |

Input offset Vos_in: known deviation, owner 3 Dec; see `docs/migration/coordinator/LIMIT_CHANGES.md` (`aa4f2061`).

The offset's spread is the same: sd 6.5 vs 7.5 mV, ratio 0.88, well within the sampling error of 30 draws. The
-20.54 mV draw is 3.1 sd from the mean. The limit (+-20 mV) is only about 2.7 .. 3.1 sd. So a set of 30 draws exceeds
it with a probability of roughly 10 .. 15 % [I] on either netlist. The row's result depends on the draws, not on the
layout. This is a question for the owner / the coordinator (the limit, the number of draws, or the offset itself),
not a layout defect.

## 4. Files

- `results/pexsplit/` (full), `results/pexsplit_typ17/`, `results/sysbodytie_typ17/`, `results/pexsplit_mc/`,
  `results/sysbodytie_mc/` (each with `COMMAND.txt`), under `macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/`.
- Tables: `split_deck_full_vs_sysbodytie.md`, `split_deck_typ17_vs_sysbodytie.md`, `split_deck_mc_vs_sysbodytie.md`
  (this folder).
