# Results of the `oa_core_pd` deck (schematic view), 13 Dec 2026

Deck `../oa_core_pd.yaml`; templates `../templates/oa_core_pd_tb_on.sch` / `_off.sch` / `_startup.sch` = the block testbench
`macros/oa_core_pd/testbenches/xschem/oa_core_pd_tb.sch` (drawing unchanged) with CACE model and measurement blocks, written by
`scripts/g2slot/cace_cores.py`. Corners: MOS x -40 / 27 / 125 C x vdd 3.0 / 3.3 / 5.0 / 5.5 V (resistor corner typical: the core has no resistor); MOS-cap, BJT, diode typical. 180 runs, 10 s with 4 jobs.

Limits (owner 13 Dec, Q1 option (b)): the testbench's proposed rows and start-up are limits; the regression bands are reported only.

Rerun (from `macros/oa_core_pd/verification/cace/`, then the table from the repository root):

```
cace oa_core_pd.yaml -s schematic -j 4 --no-plot
python3 scripts/g2slot/cace_cores.py --table oa_core_pd <the CACE RUN directory> macros/oa_core_pd/verification/cace/results
```

| Parameter | Runs | Pass | Fail |
| --- | ---: | ---: | ---: |
| on_params | 60 | 60 | 0 |
| off_params | 60 | 60 | 0 |
| startup_params | 60 | 60 | 0 |

| Limited quantity | Limit (source) | Worst | Result |
| --- | --- | --- | --- |
| Disabled supply current | <= 10 nA (proposed, OA-P1; owner 13 Dec) | 0.015 .. 0.077 nA (max ff 125 C 5.5 V) | pass |
| Disabled vdd - vpg | <= 50 mV (proposed, OA-P2; owner 13 Dec) | <= 0.0009 mV | pass |
| Start-up, 90 % of the final unit current after the 1 us ramp | <= 2 us (owner 13 Dec) | <= 0.17 us (ss 125 C 3.0 V) | pass |

| Reported quantity | Band (not a limit) | Range | |
| --- | --- | --- | --- |
| Unit current | band 0.195 .. 0.317 uA (regression) | 0.2045 .. 0.3018 uA | inside the band |
| Unit current, supply 3.0 -> 5.5 V | band -2.5 .. +2.5 % (regression) | +0.43 .. +1.35 % | inside the band |

Equal to the testbench's all-corner run (`../../../testbenches/xschem/results/oa_core_pd_tb_all.md`: unit current 0.2045 .. 0.3018 uA, supply +0.43 .. +1.35 %).
Cross-run figures (supply, temperature) are computed by the table script from the `on_params` runs (`derived.json`).

Files: `cases.csv` (every run, deck units, pass / fail), `derived.json`, `cace_summary.md` (CACE's summary).
