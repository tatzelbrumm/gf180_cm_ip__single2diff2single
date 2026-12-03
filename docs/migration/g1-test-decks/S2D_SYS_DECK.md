# Input-pad deck on s2d_sys (after the split 98cbd21c)

> **Final (2026-12-03 11:06 UTC):** the owner fixed the sheet (R1..R4 bodies to DVDD, 5d7b49dd, migration dba1ba5d), and
> `--model design` now runs: **77 pass / 6 fail / 0 error**. The workaround models `sysbodytie` / `presplitbodytie` and their
> results (`results/{sys,presplit}bodytie{,_opaid}/`), cited below, were removed after that run. They are in git at
> dba1ba5d. See "Final design run" at the end.

Coordinator's task of 2026-12-03 04:12 UTC: switch the input-pad acceptance deck's `--model design` DUT to `s2d_sys`
(pad part + slot part), rerun it, and compare it row by row with the pre-split result (77 pass / 6 fail). Limits unchanged.

## Switch

- `scripts/acceptance/run_deck.py --design-top CELL`. The default is read from
  `macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/design_top.txt` (`s2d_sys`).
  - It netlists `<CELL>.sch` the way CACE does (`xschem -n -s -r -x -q --tcl "set top_is_subckt 1"`, with the project
    xschemrc).
  - It renames the subckt to the deck name; the inner pad-part subckt of that name becomes `gf180mcu_IOPadSingle2Diff__part`.
  - It checks that the pins are the deck's 12, in the deck's order.
  - Commit a2e958fc.
- Command (unchanged):
  `python3 scripts/acceptance/run_deck.py macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/gf180mcu_IOPadSingle2Diff.yaml --model design -p dc_3v3_params dc_5v0_params dc_iref_params range_params window_3v3_params window_5v0_params ac_params ac_mm_params noise_params pd_3v3_params pd_5v0_params mm_params fault_params track_ideal_3v3_params track_ref_3v3_params track_ideal_5v0_params track_ref_5v0_params`

## Blocked: the design run hangs (not caused by the split)

`--model design` cannot find an operating point.

- ngspice reports: `singular matrix: check node xdut.xp.xpad.net1`, then dynamic gmin, true gmin and source stepping
  fail, then transient op.
- CACE ran for 2 h with 0 data files before I stopped it.
- Cause: in `macros/gf180_cm_io/schematic/xschem/gf180_cm_io__asig_in.sch` the four series resistors R1..R4
  (`ppolyf_u`, ana to PAD) have their body pin on single-use nets `net1..net4`. It was `DVDD` before the hand edit
  e218eb73 ("hand edited macros/", 2026-12-02 23:16 +0100), which moved them on the sheet.
- The unsplit sheet at 98cbd21c^ hangs the same way.
- With the four bodies tied to `DVDD`, the op converges in 0.3 s.
- The sheet is the owner's file and is NOT edited here; the coordinator has asked the owner.

## Workaround runs (models, labelled as such; delete when the sheet is fixed)

| Model | Netlist | Pass | Fail | Error | Result folder |
| --- | --- | ---: | ---: | ---: | --- |
| (pre-split, g2-input-pad b3fa81da, 2026-12-02 08:51) | unsplit sheet before d2d92dce / e218eb73 | 77 | 6 | 0 | `results/design/` |
| `presplitbodytie` | unsplit sheet at 98cbd21c^ + R1..R4 bodies on DVDD | 72 | 6 | 5 | `results/presplitbodytie/` |
| `sysbodytie` | s2d_sys at 98cbd21c (run_deck `--design-top`) + the same tie | 72 | 6 | 5 | `results/sysbodytie/` |

Commands: the command above with `--model presplitbodytie` or `--model sysbodytie` in place of `--model design`.
They were started at 07:00:29 and 06:55:44 UTC (see each folder's COMMAND.txt).

**Netlist identity:**
- I netlisted the sheet of the pre-split run (b3fa81da) and the sheet at 98cbd21c^ the same way and joined the
  continuation lines.
- Sorted line by line, the two netlists are identical except for the four floating bodies, which are DVDD before and
  net1..net4 after.
- So d2d92dce (redrawn sheets) and e218eb73 (hand edits) changed only the ORDER of the netlist lines, plus the four
  bodies.
- ngspice's matrix ordering and the order in which it assigns mismatch draws (seed 12345) follow that line order.

## Row by row (92 rows; every row not listed is identical in all three runs to the printed digit)

| # | Row | Pre-split 77/6 | Unsplit + tie | s2d_sys + tie | Cause |
| ---: | --- | --- | --- | --- | --- |
| 8 | Integral nonlinearity (Fail before and after) | typ 6.766 mV | 6.767 mV | 6.767 mV | **d2d92dce / e218eb73**: last digit, numerical (line order only). |
| 23 | Input range, low end, 5 V group (Fail before and after) | min 0.011 / typ 0.155 / max 0.758 V | 0.008 / 0.140 / 0.310 | 0.008 / 0.140 / 0.310 | **d2d92dce / e218eb73**: only window_5v0 run_05 (ff, 5.5 V, -40 C) changed, 0.758 -> 0.008 V. 0.758 V was the template fallback (crossing in the first sweep step not found; g2-input-pad b3fa81da gives the true edge as about 0.008 V). With the reordered netlist the crossing is found. The max is now the real ss / 125 C edge, 0.310 V. |
| 45-49 | pd_3v3: ring current, VDD current, pad leakage, differential output, output CM (all off) | Pass | **Error** | **Error** | **d2d92dce / e218eb73**: 2 of 96 operating points no longer converge (run_32 / run_34: typical, ring 3.0 V, vddio 3.3 V, vpad_rel 1, pdstate 0 and 1, 27 C; "Timestep too small; trouble with node vcm#branch"). Same circuit; numerical (line order). Identical in both tie runs, so not the split. |
| 50 | Ring current, off, 5 V group | typ 1.140 nA | 1.142 | 1.142 | **d2d92dce / e218eb73**: numerical. |
| 35 | PSRR DVDD 1 kHz, mismatch (Pass) | 76.3 / 83.0 / 112.3 dB | 79.2 / 83.7 / 100.0 | 79.3 / 83.6 / 99.2 | **Both**: mismatch draws assigned by line order (d2d92dce / e218eb73), then by instance path (**split**: `xdut.xa...` -> `xdut.xslot...` / `xdut.xpad...`). Not a circuit change. |
| 36 | PSRR DVSS 1 kHz, mismatch (Pass) | 79.7 / 86.1 / 96.0 | 79.4 / 87.4 / 106.0 | 79.5 / 88.0 / 105.5 | as row 35 |
| 37 | CMRR 1 kHz, mismatch (Pass) | 82.3 / 103.1 / 117.1 | 82.3 / 88.2 / 101.5 | 82.3 / 88.2 / 101.6 | as row 35 |
| 60 | Input offset, mismatch (Pass, limit 20 mV) | -10.68 / -1.06 / 17.61 mV | -13.02 / 0.18 / 14.41 | -13.01 / 0.12 / 14.39 | as row 35 |
| 61 | Gain, mismatch (Pass) | 1.99736 / 1.99944 / 2.00105 | 1.99812 / 1.99938 / 2.00126 | 1.99814 / 1.99939 / 2.00122 | as row 35 |
| 62 | Output CM error, mismatch (Pass, limit 60 mV) | -36.3 / -2.5 / 21.5 mV | -30.8 / -4.4 / 20.4 | -25.7 / -3.6 / 16.4 | as row 35 |

## The split alone (unsplit + tie vs s2d_sys + tie)

- 86 of 92 rows are identical to the printed digit. These include all six Fail rows (Gain-type limits as before) and
  the same two non-converging pd_3v3 points.
- The 6 rows that differ are all mismatch Monte Carlo rows. They differ by sampling, because the instance paths are
  renamed, not because the circuit changed. Each stays Pass, with the same order of magnitude.
- **The split changes no deterministic number.**

## Open

1. **Owner:** reconnect the R1..R4 body pins in `gf180_cm_io__asig_in.sch`. Then rerun `--model design` and delete the
   two `*bodytie` models.
2. **pd_3v3:** 2 operating points that converged before depend on the netlist line order. That is a robustness problem
   of the op, in the design or in the deck. The template uses the ngspice defaults. A `.nodeset` or an op aid in
   `tb_pd` would be a deck change, not made here: the coordinator decides.
3. Six Fail rows remain, as before the split. They are not limit changes.

## pd_3v3 op aid (coordinator 2026-12-03 07:07)

`templates/src/tb_pd.tb`, control block only: after `op`, if `v(outp)` does not exist (the op failed), the template
prints `op aid: first op failed, retry with itl1=1000` and runs `op` again with the DC iteration limit raised from 100 to
1000. There is no new element, no `.nodeset`, and no limit change.

A first attempt set `itl1=1000` unconditionally (60aa58e0). It made the 2 points converge but moved 58 of the 94
converged points at the printed digit, because it changed the solver path. Hence the conditional retry.

Rerun: the command above with `--model sysbodytie --tag opaid -p pd_3v3_params pd_5v0_params` and the same with
`--model presplitbodytie --tag opaid` (`results/*_opaid/`, started 07:13:48 / 07:15:03 UTC).

| Model | Parameter | Converged before | Bit-identical after | Retried (now converge) |
| --- | --- | ---: | ---: | --- |
| sysbodytie | pd_3v3 | 94 / 96 | 94 | run_32, run_34 (typical, ring 3.0 V, pad 3.0 V, pdstate 0 / 1) |
| sysbodytie | pd_5v0 | 96 / 96 | 96 | none |
| presplitbodytie | pd_3v3 | 92 / 96 | 92 | run_32, run_34 (as above), run_16, run_18 (typical, ring 3.0 V, pad 1.5 V, pdstate 0 / 1) |
| presplitbodytie | pd_5v0 | 96 / 96 | 96 | none |

Values of the retried points (Iio, Icore, Ipad, Vod, Voc):
- sysbodytie run_32 / run_34: 0.863 nA, 3.3 pA, 0.244 nA, -12.6 nV, -0.194 uV.
- presplitbodytie run_32 / run_34: 0.863 nA, 3.3 pA, 0.244 nA, -12.4 nV, -0.194 uV.
- presplitbodytie run_16 / run_18: 0.918 nA, 3.3 pA, 0.068 nA, -2.1 nV, -0.199 uV.

Rows 45-49 (pd_3v3), min / typ / max:

| Row | Pre-split 77/6 | Before aid (both tie models) | After aid: sysbodytie | After aid: presplitbodytie |
| --- | --- | --- | --- | --- |
| Ring current, off (limit 1000 nA) | 0.468 / 0.681 / 2.864 nA Pass | Error | 0.468 / 0.689 / 2.864 Pass | 0.468 / 0.711 / 2.864 Pass |
| VDD current, off (100 nA) | 0.003 / 0.003 / 0.003 nA Pass | Error | 0.003 / 0.003 / 0.003 Pass | 0.003 / 0.003 / 0.003 Pass |
| Pad leakage, off (+-100 nA) | -0.887 / 0.095 / 7.727 nA Pass | Error | -0.887 / 0.095 / 7.727 Pass | -0.887 / 0.110 / 7.727 Pass |
| Differential output, off (+-1 mV) | -0.003 / 0.000 / 0.002 mV Pass | Error | -0.003 / 0.000 / 0.002 Pass | same |
| Output CM - vcm, off (+-1 mV) | -0.000 / 0.000 / 0.002 mV Pass | Error | -0.000 / 0.000 / 0.002 Pass | same |

The typ moves (0.681 -> 0.689 / 0.711 nA; 0.095 -> 0.110 nA) come from the retried points, whose currents are near the solver's
tolerance level (abstol 1 pA, reltol 1e-4 on nA currents). pd_5v0 rows 50-54 are unchanged. With the aid, both tie models
give **77 pass / 6 fail / 0 error**, the same counts as before the split.

## Final design run (after the owner's fix)

Merged migration dba1ba5d (sheet fix 5d7b49dd). Command:
`python3 scripts/acceptance/run_deck.py macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/gf180mcu_IOPadSingle2Diff.yaml --model design -j 4 -p dc_3v3_params dc_5v0_params dc_iref_params range_params window_3v3_params window_5v0_params ac_params ac_mm_params noise_params pd_3v3_params pd_5v0_params mm_params fault_params track_ideal_3v3_params track_ref_3v3_params track_ideal_5v0_params track_ref_5v0_params`
(started 11:06:28 UTC, `results/design/`).

- **Counts:** 77 pass / 6 fail / 0 error (92 rows; the same counts as the pre-split b3fa81da).
- **Netlist:** the DUT netlist that run_deck wrote from `s2d_sys.sch` equals the `sysbodytie` model with its comment lines
  removed: `diff` is empty. The fixed sheet gives exactly the netlist the workaround had.
- **Against sysbodytie:** all 17 per-parameter tables are byte-identical to `results/sysbodytie/parameters/*.md`; the
  pd tables are compared with `results/sysbodytie_opaid/`, the rerun with the op aid. The summary differs only in rows
  45-49: the old sysbodytie run (without the op aid) had Error there. Those 5 rows, and all 10 pd rows, are verbatim the
  `sysbodytie_opaid` rows. **No unexplained difference.**
- **Against the pre-split 77/6:** the numbers differ exactly as the table above says. The deterministic rows differ only
  through netlist line order (d2d92dce / e218eb73); the mismatch MC rows differ by sampling.
- **Removed:** both models and the four results folders. References outside my files are not edited:
  - l2-input-pad's `results/sysbodytie_mc/`, `results/sysbodytie_typ17/`, and `docs/migration/l2-input-pad/SPLIT_DECK.md`
    with its `split_deck_*_vs_sysbodytie.md` files (their runs used `--model sysbodytie`; `--model design` now
    reproduces that DUT exactly);
  - `docs/migration/coordinator/ACCEPTANCE.md` (history).
