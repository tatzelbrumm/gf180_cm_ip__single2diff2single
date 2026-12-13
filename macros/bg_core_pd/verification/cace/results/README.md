# Results of the `bg_core_pd` deck (schematic view), 13 Dec 2026

Deck `../bg_core_pd.yaml`; templates `../templates/bg_core_pd_tb_on.sch` / `_off.sch` / `_startup.sch` = the block testbench
`macros/bg_core_pd/testbenches/xschem/bg_core_pd_tb.sch` (drawing unchanged) with CACE model and measurement blocks, written by
`scripts/g2slot/cace_cores.py`. Corners: MOS x R independent (5 x 3) x -40 / 27 / 125 C x vdd 3.0 / 3.3 / 5.0 / 5.5 V (owner 13 Dec, Q2 (b)); MOS-cap, BJT, diode typical. 540 runs, 39 s with 4 jobs.

Limits (owner 13 Dec, Q1 option (b)): the testbench's proposed rows and start-up are limits; the regression bands are reported only.

Rerun (from `macros/bg_core_pd/verification/cace/`, then the table from the repository root):

```
cace bg_core_pd.yaml -s schematic -j 4 --no-plot
python3 scripts/g2slot/cace_cores.py --table bg_core_pd <the CACE RUN directory> macros/bg_core_pd/verification/cace/results
```

| Parameter | Runs | Pass | Fail |
| --- | ---: | ---: | ---: |
| on_params | 180 | 180 | 0 |
| off_params | 180 | 180 | 0 |
| startup_params | 180 | 180 | 0 |

| Limited quantity | Limit (source) | Worst | Result |
| --- | --- | --- | --- |
| Disabled supply current | <= 10 nA (proposed, BG-P1; owner 13 Dec) | <= 0.144 nA (ff / ff 125 C 5.5 V) | pass |
| Start-up, 90 % of the final I x R_unit after the 1 us ramp | <= 2 us (owner 13 Dec) | <= 0.50 us (ss / ff 125 C 3.0 V) | pass |

| Reported quantity | Band (not a limit) | Range | |
| --- | --- | --- | --- |
| I x R_unit | band 0.73 .. 0.83 V (regression) | 0.7476 .. 0.8029 V | inside the band |
| I x R_unit over temperature (-40 / 125 C vs 27 C) | band -2 .. +1.5 % (regression) | -1.54 .. +0.80 % | inside the band |
| I x R_unit, supply 3.0 -> 5.5 V | band -5 .. +5 % (regression) | +3.66 .. +4.18 % | inside the band |

Against the testbench's resistor-tied run (`../../../testbenches/xschem/results/bg_core_pd_tb_all.md`): I x R_unit 0.7539 .. 0.8029 V there, 0.7476 .. 0.8029 V with the resistor corner free; start-up <= 1.37 us there with the MOS-cap corner tied to the MOS corner, <= 0.50 us here with MOS-cap typical (as in every deck of this branch).
Cross-run figures (supply, temperature) are computed by the table script from the `on_params` runs (`derived.json`).

Files: `cases.csv` (every run, deck units, pass / fail), `derived.json`, `cace_summary.md` (CACE's summary).
