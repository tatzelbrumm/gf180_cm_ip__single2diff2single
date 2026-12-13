# Results of the `pad_ref_rb` deck (schematic view), 13 Dec 2026

Deck `../pad_ref_rb.yaml`; templates `../templates/pad_ref_rb_tb.sch` (DC operating point: vcm, vref, currents) and
`../templates/pad_ref_rb_tb_startup.sch` (transient: start-up), both the drawing of the testbench
`macros/pad_ref_rb/testbenches/xschem/pad_ref_rb_tb.sch` (the rb_v6 bench drawn); all written by
`scripts/g2slot/cace_rb.py`. Replica: BNC 1u/15u (owner 13 Dec, option (b)), F = 4 x CX, no resistor dummies.
DC: MOS x R independent, -40 / 27 / 125 C, vdd 3.0 / 3.3 / 5.0 / 5.5 V, OA (ref 0) and bandgap (ref 1); start-up: the seven
cases of `../../v6/README.md`. 375 runs, 39 s with 4 jobs.

Rerun (from `macros/pad_ref_rb/verification/cace/`, then the table from the repository root):

```
cace pad_ref_rb.yaml -s schematic -j 4 --no-plot
python3 scripts/g2slot/cace_rb.py --table <the CACE RUN directory> macros/pad_ref_rb/verification/cace/results
```

## Rerun 13 Dec 07:55 UTC: ivcm from the bandgap whenever the replica runs (owner decision)

The owner decided: the bandgap runs whenever the replica runs, and the replica's vcm leg takes the bandgap current.
In bias_dist_pd, ivcm is one bandgap leg with its cascode gate on vpc_bg. In the decoder, en_bg = valid.

| Reference | DC pass | Vcm | Vref |
| --- | ---: | --- | --- |
| OA (ref 0) | **180 / 180** | 1.088 .. 1.149 V | 0.492 .. 0.841 V |
| bandgap (ref 1) | 149 / 180 (unchanged) | 1.088 .. 1.150 V | 0.443 .. 0.994 V (the known vref corners) |

ib_typ 8 / 8, start-up 7 / 7. The 07:05 section below records the state with ivcm following BRB.

## Rerun 13 Dec 07:05 UTC: bias_dist_pd with per-channel legs (ivcm follows BRB)

The bench now uses the redesigned `bias_dist_pd` (1c3f2489): every channel on the reference that `ref` selects, `ivcm`
included (MODES section 4: "Under BRB it follows the replica generator's selection"); receivers and IREF off.

| Reference | DC pass | Vcm | Vref |
| --- | ---: | --- | --- |
| OA (ref 0) | **53 / 180** | **0.773 .. 1.442 V** (limit 1.03 .. 1.15 / 1.25 V) | 0.492 .. 0.841 V |
| bandgap (ref 1) | 149 / 180 (unchanged) | 1.088 .. 1.150 V | 0.443 .. 0.994 V (as before) |

ib_typ 8 / 8, start-up 7 / 7. **Finding:** with ivcm from an OA leg, vcm_rb leaves its band at 127 of 180 OA corners;
before (ivcm always from the bandgap leg) OA passed 180 / 180. Reported to the coordinator; no design change made.
The table below is the state before this rerun.

| Parameter | Runs | Pass | Fail |
| --- | ---: | ---: | ---: |
| dc_3v0_m40C / 27C / 125C (vdd 3.0 V) | 30 / 30 / 30 | 27 / 30 / 26 | 3 / 0 / 4 |
| dc_hi_m40C / 27C / 125C (vdd 3.3 / 5.0 / 5.5 V) | 90 / 90 / 90 | 85 / 90 / 71 | 5 / 0 / 19 |
| ib_typ (typical 27 C, 3.0 .. 5.5 V) | 8 | 8 | 0 |
| startup_* (seven cases, one parameter each) | 7 | 7 | 0 |

| Output | Limit (source) | Range | Result |
| --- | --- | --- | --- |
| Vcm | 1.03 .. 1.15 V at 3.0 V, 1.03 .. 1.25 V above (SPEC pad_ref_rb) | 1.088 .. 1.150 V | pass |
| Vref | 0.47 .. 0.81 V at -40 / 27 C; 0.47 .. 0.85 V at 125 C (g2-input-pad 3510adf9 section 9; at 125 C owner 13 Dec, g2-input-pad 67dd4c07 `docs/migration/g2-input-pad/vref125/README.md`) | OA 0.492 .. 0.841 V; bandgap 0.443 .. 0.994 V | OA **pass 180 / 180**; bandgap **FAIL 31 / 180** (23 above 0.85 V at 125 C, up to 0.994 V; 8 below 0.47 V at -40 C, down to 0.443 V) |
| Ib (replica current) | <= 46 uA all corners; <= 35 uA typical 27 C (SPEC, owner LIMIT_CHANGES 95f8bf7a) | OA <= 13.7 uA, bandgap <= 16.2 uA; typical 10.50 .. 11.98 uA | pass |
| Iref | reported | 3.89 .. 7.17 uA | - |
| Start-up vcm / vref (99 %, after the 1 us ramp) | reported (v6 README: none) | <= 1.28 / 0.68 us | - |

The bandgap reference's iref follows 1 / R, so the resistor corner moves vref more than with the OA reference. No
design change (owner: report it).

Simulation notes (no design change):
- DC operating point for vcm / vref / currents: a 100 us (and a 40 us) transient of this bench stalled or hung at random
  corners (`cap_nmos_06v0_b`; once at 85 us, once at 29 us, four hangs with a 0.1 us step). The op equals the transient at
  typical 5.0 V within 0.05 mV and at the stalling corners to the printed digits.
- `.option rshunt=1e12` in both templates (the transient stalls without it, with the sheets' ad/as/pd/ps expressions).
- vcm_rb.sch: a stray label `gh` on the RVCM_17 / RVCM_18 node (a leftover of the 2 Dec sheet generator) made xschem
  report "Net shorted: gh - rvcm_18". Removed; connectivity unchanged, check_sheets 0.

Files: `cases.csv` (every run, deck units, pass / fail), `cace_summary.md` (CACE's summary).
