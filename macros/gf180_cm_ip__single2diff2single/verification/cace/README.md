# Round-trip deck on the delivered top (task V, row 7)

s16_an_0 → input pad → slot_16 → output pad → s16_an_1. Deck `gf180_cm_ip__single2diff2single.yaml`; xschem testbench
sheets `templates/tb_dc.sch`, `tb_ac.sch` (drawn by `gen_templates.py`). Report:
`docs/migration/g1-test-decks/ROUNDTRIP_DELIVERED.md`.

## Views and runs

| Results folder | View | Cases | What |
| --- | --- | ---: | --- |
| `results/design` | schematic | 360 | full grid (joint corners x SPEC supplies), run before the owner's subset instruction; kept |
| `results/design_subset` | schematic | 24 | **representative subset, owner 4 Dec** (`subset.yaml`) |
| `results/rcx_subset` | rcx | 24 | the same subset on the extracted top (`models/gf180_cm_ip__single2diff2single_rcx.spice`) |
| `results/design_subset_sparse` | schematic | 24 | the same subset with the rcx view's solver settings (check of the solver dependence) |

Case-by-case comparisons: `results/COMPARE_design_subset_vs_rcx_subset.md`,
`results/COMPARE_design_subset_sparse_vs_rcx_subset.md`. Per run folder: `WORST_CASES.md` (`worst_cases.py`).

## Representative subset (owner, 4 Dec: "a few dozen cases, not 6000+")

`subset.yaml` lists the 24 cases with the reason for each: typical at the nominal supplies; the worst corner of
each figure in the full-grid schematic results; the mixed corners ss MOS / ff R and ff MOS / ss R; sf and fs; the
input pad's INL corner (3.0 V, -40 C, ss, R ss); the corners where the schematic run met the zero-current state.
The same 24 cases run on both views. No other cut.

## Rerun

```
source .designinit
D=macros/gf180_cm_ip__single2diff2single/verification/cace/gf180_cm_ip__single2diff2single.yaml
python3 scripts/acceptance/run_deck.py $D --model design --cases subset.yaml --tag subset    # 2 min
python3 scripts/acceptance/run_deck.py $D --model rcx --cases subset.yaml --tag subset       # 7 min
python3 scripts/acceptance/run_deck.py $D                                                    # full grid, 15 min
cd macros/gf180_cm_ip__single2diff2single/verification/cace
python3 worst_cases.py design_subset; python3 worst_cases.py rcx_subset
python3 compare_views.py design_subset rcx_subset
```

## Solver settings per view

Schematic: KLU, the transient-op fallback off (conditions `solver: klu`, `optran: 0`). rcx: Sparse, the fallback on
(`models/gf180_cm_ip__single2diff2single_rcx.conditions.yaml`). With the schematic settings the extracted top mostly
finds no op; with the rcx settings the schematic hangs at two cold corners (c07, c09). The conditions only pick the
solver path; the circuit and the limits are the same.
