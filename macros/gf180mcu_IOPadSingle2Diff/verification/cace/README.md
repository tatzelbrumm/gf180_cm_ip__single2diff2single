# Input pad, task V deck: representative subset, owner 4 Dec (session l2-input-pad)

Task: `docs/launch/V_gaps_TASK.md` rows 1 and 2. Row 1 is the input pad extracted, with the current definitions and the
rest of the pad deck. Row 2 is settling and enable time of the delivered split circuit. Both rows run on two views:
schematic and rcx.

**Representative subset, owner 4 Dec:** "Hold off on the full deck, choose representative subsets (a few dozen, not
6000+)". The deck `gf180mcu_IOPadSingle2Diff.yaml` holds 41 cases. Each case is one CACE parameter block,
`<group>__S<nn>`, whose conditions each have exactly one value. The same 41 cases run on both views, so they compare
case for case.

**Full-grid results: none.** A probe of the full joint-corner grid (rcx view, settling and enable, 270 cases) was
stopped at the owner's instruction after 16 min, with 0 cases finished. The grid itself is
`gf180mcu_IOPadSingle2Diff_fullgrid.yaml` (`gen_cace_deck.py --full`, 5665 cases per view). It was not run.

## Files

| File | What |
| --- | --- |
| `gen_cace_deck.py` | writes the deck from g1-test-decks' acceptance deck (`../acceptance/gf180mcu_IOPadSingle2Diff.yaml`, blob in the yaml header). Limits, supplies per parameter (`docs/SPEC.md`) and testbenches are unchanged. |
| `templates/` | the acceptance deck's xschem testbench schematics `tb_*.sch` and their sources `src/`, byte copies |
| `design_top.txt` | `s2d_sys`: the schematic view's DUT, netlisted by `run_deck.py` |
| `models/gf180mcu_IOPadSingle2Diff_rcx.spice` | rcx view: delivered pad part + delivered `s2d_slot`, both R + C (`../delivered/README.md`) |
| `models/gf180mcu_IOPadSingle2Diff_rcxpadc.spice` | the same with the C-only pad part (DVSS and VSS kept apart), for the PSRR-DVSS rows |
| `models/cap_nmos_06v0_q.spice`, `models/gf180mcu_IOPadSingle2Diff_schq.spice`, `models/gf180mcu_IOPadSingle2Diff_rcxq.spice` | the transient views: the two output load capacitors `cap_nmos_06v0` in their charge form (next section), schematic and rcx; `scripts/sim_l2/make_qcap_models.py` |
| `run_subset.sh` | the runs, in order (below) |
| `results/<model>[_<tag>]/` | `summary.md` (CACE), `parameters/*.md` (every run with its conditions), `COMMAND.txt` |
| `SUMMARY.md` | the result rows: deck, view, cases, pass / fail / not run, worst case with conditions |
| `gf180mcu_IOPadSingle2Diff_input_poc.yaml` | the October 2026 proof-of-concept deck (input front end only), renamed to free the deck name; content unchanged |

## The load capacitors in the transients (settling S27-S29, enable S30-S32)

ngspice (47) stalls in transients on the PDK's capacitance form of `cap_nmos_06v0`, the two 100 um2 output load
capacitors of `s2d_slot` (`sm141064.ngspice`: `c = cap_nmos_06v0_corner * L * W * (cvar1 + cvar2 * tanh(cvar3 * V +
cvar4))`). The issue was first seen in `docs/migration/l2-input-pad/ENABLE_DIAG.md` ("MOS-capacitor stall").
l2-output-pad found the same for `cap_nmos_06v0_b` and wrote its charge form (`claude/l2-output-pad` `f9467aae`,
`cap_nmos_06v0_bq.spice`, README "The Miller capacitors in transients"). Here the same rewrite, with the constants of
`cap_nmos_06v0`: `Q(V) = corner * L * W * (cvar1 * V + cvar2 / cvar3 * ln(cosh(cvar3 * V + cvar4)))`, whose dQ/dV is
the PDK's C(V), with the same corner factor. It is called `cap_nmos_06v0_q` (ngspice keeps the first subcircuit of a
name). The two instances are renamed. Nothing else changes.

Used in the six transient cases only, on both views (`--model schq`, `--model rcxq`), so the views still compare case
for case. All other cases use the unmodified netlists.

Evidence [V]:
- The enable case typical / typical R / -40 C / 3.0 V on rcx (the stopped probe's first enable case), run by ngspice
  directly, did not finish in 16 min with the PDK form; four such cases in the probe did not either. With the
  charge form it finished in 17 s: enable time 0.976 us, differential output at the end 0.500 V.
- `run_subset.sh` step 6, S30 on the schematic with the PDK form: "Timestep too small" at t = 0.30 ns ("trouble with
  node vcm#branch"), transient aborted, no result; S27 there: no end within the 30 min limit (`results/pdk_cap_transients.md`).
- `results/qcap_check.txt` (`scripts/sim_l2/qcap_check.py`): small-signal C of a 10 x 10 um capacitor, PDK form vs
  charge form, at -1 .. 5 V in 0.25 V steps, moscap typical / ss / ff: identical at all 75 points (largest relative
  difference 0). Charge through a 0 -> 3.3 V ramp: 0.575062 / 0.575063 pC (typical), the same to 6 digits at ss and ff.
  A single capacitor runs with the PDK form; the stall needs the whole circuit.

## The cases and why

The worst corners come from the latest schematic run of the acceptance deck, `../acceptance/results/design/`
(g1-test-decks, `eec84be4`), found with `scripts/sim_l2/worst_case.py`. "design run_NN" names its run. That run has no
settling or enable results, so S27-S32 are the expected slowest and fastest corners. The rule set:
- nominal cases (typical MOS, typical R, 27 C, nominal supply);
- the schematic's worst corner for each figure (owner: 3.0 V / -40 C / ss MOS / ss R for INL);
- mixed MOS x R corners: ss/ff in S04 and S19, ff/ss in S05 and S23;
- sf and fs once where they are the worst corner (S03 fs, S08 and S20 sf).

| Case | Group | Conditions | Reason |
| --- | --- | --- | --- |
| S01 | dc_3v3 | corner_mos typical, corner_r typical, temp 27, vdd 3.3 | nominal, 3.3 V group |
| S02 | dc_3v3 | corner_mos ss, corner_r ss, temp -40, vdd 3.0 | INL and gain worst on the schematic (INL 4.31 mV, Fail; design run_12); named by the owner |
| S03 | dc_3v3 | corner_mos fs, corner_r ss, temp 125, vdd 3.0 | output CM error worst, 3.3 V group (-17.1 mV, design run_74); the fs case |
| S04 | dc_3v3 | corner_mos ss, corner_r ff, temp -40, vdd 3.0 | mixed MOS x R: ss MOS / ff R at the supply and temperature of the INL worst case |
| S05 | dc_3v3 | corner_mos ff, corner_r ss, temp 125, vdd 3.3 | mixed MOS x R: ff MOS / ss R |
| S06 | dc_5v0 | corner_mos typical, corner_r typical, temp 27, vdd 5.0 | nominal, 5 V group |
| S07 | dc_5v0 | corner_mos ss, corner_r ss, temp 125, vdd 5.5 | INL worst, 5 V group (0.75 mV, design run_87) |
| S08 | dc_5v0 | corner_mos sf, corner_r ss, temp -40, vdd 5.5 | output CM error worst, 5 V group (15.5 mV, design run_28); the sf case of the DC rows |
| S09 | dc_5v0 | corner_mos ff, corner_r typical, temp -40, vdd 5.5 | ring current highest (106.7 uA, design run_16) |
| S10 | dc_iref | corner_mos ss, corner_r typical, temp 27, vdd 3.3, i_ref 7e-06 | output CM error and INL worst vs iref (design run_24) |
| S11 | range | corner_mos ss, corner_r typical, temp -40, vdd 3.0, v_ref 1.65, v_cm 1.0 | gain and CM error extremes of the vref / vcm report (design run_018) |
| S12 | window_3v3 | corner_mos typical, corner_r typical, temp 27, vdd 3.3 | nominal, 3.3 V group |
| S13 | window_3v3 | corner_mos ss, corner_r typical, temp 125, vdd 3.0 | input range worst, 3.3 V group (0.122 / 0.922 V, design run_12) |
| S14 | window_5v0 | corner_mos typical, corner_r typical, temp 27, vdd 5.0 | nominal, 5 V group |
| S15 | window_5v0 | corner_mos ss, corner_r typical, temp 125, vdd 5.5 | input range worst, 5 V group (0.383 / 1.156 V, design run_15) |
| S16 | ac | corner_mos typical, corner_r typical, temp 27, vdd 3.3 | nominal, 3.3 V |
| S17 | ac | corner_mos typical, corner_r typical, temp 27, vdd 5.0 | nominal, 5.0 V |
| S18 | ac | corner_mos ss, corner_r ss, temp -40, vdd 3.3 | bandwidth lowest (1.91 MHz, design run_027) |
| S19 | ac | corner_mos ss, corner_r ff, temp 125, vdd 5.0 | differential phase margin lowest (88.3 deg, design run_157); mixed ss MOS / ff R |
| S20 | ac | corner_mos sf, corner_r ff, temp 125, vdd 3.0 | common-mode phase margin lowest (70.9 deg, design run_128); the sf case of the AC rows |
| S21 | ac | corner_mos ss, corner_r ss, temp 125, vdd 3.0 | PSRR DVDD / DVSS and CMRR at 1 kHz lowest (design run_132) |
| S22 | ac | corner_mos ss, corner_r ss, temp -40, vdd 3.0 | output CM response to DVDD worst (-37.8 dB, design run_012) |
| S23 | ac | corner_mos ff, corner_r ss, temp -40, vdd 5.5 | mixed ff MOS / ss R at the supply and temperature of the 100 kHz PSRR minimum (ff / ff, design run_051) |
| S24 | noise | corner_mos typical, corner_r typical, temp 27 | nominal |
| S25 | noise | corner_mos ss, corner_r typical, temp -40 | input noise at 1 kHz highest (630 nV/rtHz, design run_02) |
| S26 | noise | corner_mos ff, corner_r typical, temp 125 | output noise 10 Hz - 10 MHz highest (474 uV, design run_11) |
| S27 | tran | corner_mos typical, corner_r typical, temp 27, vdd 3.0, cload 0.5 | settling, nominal (SPEC supplies 3.0 / 5.5 V only); no schematic settling result existed |
| S28 | tran | corner_mos ss, corner_r ss, temp -40, vdd 3.0, cload 0.5 | settling, expected slowest (lowest bandwidth corner, largest load) |
| S29 | tran | corner_mos ff, corner_r ff, temp 125, vdd 5.5, cload 0.001 | settling, expected largest overshoot (fastest corner, smallest load) |
| S30 | enable | corner_mos typical, corner_r typical, temp 27, vdd 3.0 | enable time, nominal (SPEC supplies 3.0 / 5.5 V only); no schematic enable result existed |
| S31 | enable | corner_mos ss, corner_r ss, temp -40, vdd 3.0 | enable time, expected slowest |
| S32 | enable | corner_mos ff, corner_r ff, temp 125, vdd 5.5 | enable, expected fastest / largest CM glitch |
| S33 | pd_3v3 | corner_mos typical, corner_r typical, temp 27, vdd 3.3, pdstate 0, vpad_rel 0.5 | off, nominal |
| S34 | pd_3v3 | corner_mos ff, corner_r typical, temp 125, vdd 3.3, pdstate 0, vpad_rel 1 | off: pad leakage worst, 3.3 V group (7.7 nA, design run_89) |
| S35 | pd_5v0 | corner_mos ff, corner_r typical, temp 125, vdd 5.5, pdstate 0, vpad_rel 1 | off: pad leakage worst, 5 V group (10.2 nA, design run_89) |
| S36 | pd_5v0 | corner_mos ff, corner_r typical, temp 125, vdd 5.5, pdstate 2, vpad_rel 0 | off: output CM - vcm worst (design run_61) |
| S37 | fault | corner_mos ff, corner_r typical, temp 125, vdd 5.5, fault 2 | fault: pad / ring current highest (4.9 mA, design run_44) |
| S38 | fault | corner_mos ss, corner_r typical, temp 27, vdd 5.5, fault 0 | fault: output extremes (design run_12) |
| S39 | track_ref_3v3 | corner_mos typical, corner_r typical, temp 27, vdd 3.3 | slot reference, nominal 3.3 V |
| S40 | track_ref_5v0 | corner_mos typical, corner_r typical, temp 27, vdd 5.0 | slot reference, nominal 5.0 V |
| S41 | track_ref_3v3 | corner_mos ff, corner_r ff, temp 125, vdd 3.3 | slot reference: ring and reference current highest (design run_81) |

Left out, stated in the yaml header:
- `mm_params`, `ac_mm_params`: Monte Carlo at typical, 30 / 10 draws. Results exist for the schematic netlist
  (`../acceptance/results/sysbodytie_mc/`, the same netlist as `design`) and for the C-only split
  (`../acceptance/results/pexsplit_mc/`). The offset row is a known deviation (owner 3 Dec, LIMIT_CHANGES `aa4f2061`).
- `track_ideal_*`: the same quantities as `dc_*` / `ac_params` with the ideal 5 uA.

## Rerun (from the repository root)

```
python3 macros/gf180mcu_IOPadSingle2Diff/verification/cace/gen_cace_deck.py
bash macros/gf180mcu_IOPadSingle2Diff/verification/cace/run_subset.sh "1 2 3 4" 3
```

The steps of `run_subset.sh`:
1. schematic, the 35 cases without a transient -> `results/design/`;
2. schematic, charge-form load capacitors, the 6 transients -> `results/schq_tran/`;
3. rcx, the 35 cases without a transient -> `results/rcx/`;
4. rcx, charge-form load capacitors, the 6 transients -> `results/rcxq_tran/`;
5. `rcxpadc` (C-only pad part), the AC cases S16-S23 -> `results/rcxpadc_ac/`;
6. evidence: schematic with the PDK capacitor form, S27 and S30, at most 30 min -> `results/design_tran/` (on 4 Dec it
   wrote none: S30 aborted, S27 hit the limit; `results/pdk_cap_transients.md`).

`python3 macros/gf180mcu_IOPadSingle2Diff/scripts/sim_l2/make_qcap_models.py` rewrites the `schq` / `rcxq` models.
