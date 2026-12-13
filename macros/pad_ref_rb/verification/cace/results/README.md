# Results of the `pad_ref_rb` deck (schematic view), 13 Dec 2026

Deck `../pad_ref_rb.yaml`, template `../templates/pad_ref_rb_tb.sch` (= the testbench
`macros/pad_ref_rb/testbenches/xschem/pad_ref_rb_tb.sch`, the rb_v6 bench drawn; both written by
`scripts/g2slot/cace_rb.py`). Replica state: BNC 1u/15u (owner 13 Dec, option (b)), F = 4 x CX. MOS x R independent,
-40 / 27 / 125 C, vdd 3.0 / 3.3 / 5.0 / 5.5 V, OA (ref 0) and bandgap (ref 1). 368 runs, 65 s with 4 jobs.

Rerun (from `macros/pad_ref_rb/verification/cace/`, then the table from the repository root):

```
cace pad_ref_rb.yaml -s schematic -j 4 --no-plot
python3 scripts/g2slot/cace_rb.py --table <the CACE RUN directory> macros/pad_ref_rb/verification/cace/results
```

| Parameter | Runs | Pass | Fail |
| --- | ---: | ---: | ---: |
| dc_3v0_params (vdd 3.0 V) | 90 | 74 | 16 |
| dc_hi_params (vdd 3.3 / 5.0 / 5.5 V) | 270 | 211 | 59 |
| ib_typ_params (typical 27 C, 3.0 .. 5.5 V) | 8 | 8 | 0 |

| Output | Limit (source) | Range over the runs | Result |
| --- | --- | --- | --- |
| Vcm | 1.03 .. 1.15 V at 3.0 V, 1.03 .. 1.25 V above (SPEC pad_ref_rb) | 1.088 .. 1.107 V; 1.094 .. 1.150 V | pass |
| Vref | 0.47 .. 0.81 V (g2-input-pad window band at vcm 1.12 V; kept until the owner decides on the hot end) | 0.443 .. 0.994 V | **FAIL** 75 runs: OA 36 (above 0.81 V at 125 C), bandgap 31 above at 125 C + 8 below 0.47 V at -40 C |
| Ib (replica current) | <= 46 uA all corners; <= 35 uA typical 27 C (SPEC, owner LIMIT_CHANGES 95f8bf7a) | 8.34 .. 16.20 uA; typical 10.50 .. 11.98 uA | pass |
| Iref | reported | 3.89 .. 7.17 uA | - |
| Start-up vcm / vref (99 %, after the 1 us ramp) | reported (v6 README: none) | <= 2.90 / 2.86 us | - |

Per reference over the 180 dc runs each: **OA 144 / 180, bandgap 141 / 180 pass**, identical to
`../../v6/README.md` (rb_v6.py).

Simulation notes (no design change):
- `.option rshunt=1e12` in the template: without it the transient stalls (timestep too small) with the sheets'
  ad/as/pd/ps junction expressions (vref differs by 0.15 mV at typical 5.0 V).
- 40 us transient, averages over 30 .. 40 us: a 100 us run aborted once at 85 us (fs / ss, -40 C, 5.0 V; the
  cap_nmos_06v0_b timestep stall); start-up is <= 3 us everywhere.
- vcm_rb.sch: a stray label `gh` on the RVCM_17 / RVCM_18 node (a leftover of the 2 Dec sheet generator; the node also
  carries `rvcm_18`) made xschem report "Net shorted: gh - rvcm_18". Removed; connectivity unchanged, check_sheets 0.

Files: `cases.csv` (every run, deck units, pass / fail), `cace_summary.md` (CACE's summary).
