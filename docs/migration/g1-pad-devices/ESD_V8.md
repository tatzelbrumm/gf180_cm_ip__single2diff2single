# Task V row 8: ESD of the delivered pads (HBM, CDM) - representative subset, owner 4 Dec

Session `g1-pad-devices`, 4 Dec 2026. Brief: `docs/launch/V_gaps_TASK.md` row 8 ("ESD of the delivered pads: HBM and
CDM transient with the pad library's protection devices. State what the models can and cannot show (snapback).").
Owner, 4 Dec ~16:10 UTC, via the coordinator: "Hold off on the full deck, choose representative subsets (a few dozen,
not 6000+)". The decks therefore run **48 cases, a representative subset**, not the full corner set of the V rules.
Marks: [V] read in the file named or simulated in the deck, [I] inferred or assumed (with the basis).

## 1. What runs

| | |
| --- | --- |
| Decks | `macros/gf180mcu_IOPadSingle2Diff/verification/cace/gf180mcu_IOPadSingle2Diff_esd.yaml`, `macros/gf180mcu_IOPadDiff2Single/verification/cace/gf180mcu_IOPadDiff2Single_esd.yaml` (CACE 2.11, format 5.2) |
| Testbench schematics | `cace/templates_esd/<pad>_tb_esd_hbm.sch`, `<pad>_tb_esd_cdm.sch` in each pad's folder (xschem; drawn with `scripts/esd/make_esd_sheets.py`, the sheets are the source) |
| Views | condition `view`: `schematic` = the netlist CACE makes from the migration sheets (they match the delivered `.spice` of `handoff/gf180_cm_slot16/pads/` up to dummy devices, netgen, section 6); `pexc` = the C-only extraction of the delivered pad GDS by l2-input-pad (`7eb2bd88`, md5 of the GDS `b9f5a964...`) and l2-output-pad (`f77f6191`, GDS md5 `220df963...`), copied by `scripts/esd/prep_pexc.py` into `cace/netlist_esd/pexc/` (net names with `/ # .` renamed, output pad wrapped to the symbol's port order; provenance in the file header). Full-RC extraction joins DVSS and VSS in these pads (l2-output-pad, 4 Dec) and is not used. |
| Stresses, per pad | HBM +-2 kV pad against DVSS, against DVDD, against VSS (tester ground on that ring node, the others open); field-induced CDM +-500 V, pad discharged. Levels: the pad library's targets, HBM 2000 V, CDM 500 V ("Target", OCD `docs/specs/16_ESD_Protection.csv`) |
| Corners | typical (tt, res_typical, 27 C) on both views; the rail clamp's worst corner (mos ss: weakest clamp NMOS; res_ff: shortest RC trigger; 125 C) on the schematic view |
| Count | 8 stresses x 3 = 24 per pad, 48 in all |
| Rerun | from each pad's `verification/cace`: `PDK_ROOT=... PDK=gf180mcuD cace <pad>_esd.yaml -s schematic -j 4 --no-plot`, then `python3 -I scripts/esd/esd_collect.py macros/<pad>/verification/cace` (formatting only) |

## 2. Bench (both stress types, both pads)

| Element | Value | Basis |
| --- | --- | --- |
| HBM network | 100 pF charged to vstress, 7.5 uH, 1.5 kOhm into the pad; 300 ns (2 time constants; the peaks are in the first 20 ns) | JS-001 equivalent circuit [I] |
| CDM network | chip frame: every chip node starts at 0 V, the field plate at -vcdm; body capacitances to the plate DVSS 4 pF, DVDD 2 pF, VSS 0.5 pF, VDD 0.3 pF (6.8 pF in all); pogo 60 Ohm + 6 nH; 3 ns | assumption: into a short this gives 6.15 A, 0.115 ns rise, about 1 ns duration, the order of the JS-002 small-module waveform at 500 V [I, from memory of the standard, not checked] |
| Rail clamp | the RC-triggered clamp of the pad library's power pad `gf180mcu_ocd_io__dvss` (4 mm NMOS, inverter chain, RC timer), `scripts/esd/gf180mcu_ocd_io__dvss_folded.spice`: the PDK cell with the MOS capacitors' `m` folded into `c_width` (ngspice-47 rejects `m` on `cap_nmos_06v0`; same capacitance, checked) | PDK `libs.ref/gf180mcu_ocd_io/spice/gf180mcu_ocd_io.spice` [V] |
| Ring | DVDD 0.18 Ohm, DVSS 0.26 Ohm from the pad to the clamp: 510 um to the nearest power pad over the pad's Metal3/4/5 bands (60 / 42 um wide), 90 / 90 / 40 mOhm/sq | sheet resistances `gf180mcuD-extract.tech`; distance `docs/PAD_STRUCTURES.md` 6.2 [I] |
| Ring decoupling | 35 pF DVDD-DVSS: two stock `gf180mcu_ocd_io__asig_5p0` cells (`XC1`, 17.6 pF each); a lower bound, the frame has many more | PDK netlist [V], count [I] |
| VSS-DVSS | 1 Ohm (shared substrate; the input pad's sheet has its own 1 Ohm `Rsub` in parallel) | assumption [I] |
| Slot-side pins | each 1 pF in parallel with 10 MOhm to DVSS; the slot itself is not simulated | assumption [I] |
| Solver | ngspice-47, gear, `wnflag=1` (the clamp's 4 mm / 80-finger NMOS and 120 um PMOS need per-finger binning; model bins end at W = 100 um), `uic` start | |

## 3. Ratings (PDK documents)

`DRM:` = the foundry design manual, `google/gf180mcu-pdk` `de3240d`, `docs/physical_verification/design_manual/`.

| Quantity | Rating | Source |
| --- | --- | --- |
| Gate-oxide voltage, 5 V / 6 V devices (thick gate) | "Maximum absolute value of DC voltage allowed between the gate and any other FET node ... 6.5V/6V for 5V/6V process thick gate"; overshoot up to the TDDB duty cycle, no number for ns pulses | DRM 14.1.4.2 (`drm_14_1.rst:51-53`) |
| Supply / drain overshoot | 10 % over the maximum operating voltage | DRM 14.1.2 (`drm_14_1.rst:14-16`) |
| 5 V / 6 V grounded-gate NMOS (no ESD implant), TLP | Vt1 ~10.7 V, Vsp ~6.2 V, It2 ~7 mA/um, Vt2 ~8 V | DRM 14.5.5 (`tables_clear/64_ESD5_Performance_178.csv`) |
| 5 V / 6 V grounded-gate PMOS, TLP | Vt1 ~9.7 V, It2 ~5.3 mA/um, Vt2 ~14.1 V | DRM 14.5.6 (`65_ESD6_Performance_179.csv`) |
| 5 V / 6 V N+/PWELL diode, TLP | It2 ~30 mA/um, Vt2 ~6.7 V (per um of finger; test structure 4 x 25 um) | DRM 14.5.7 (`66_ESD7_Performance_180.csv`) |
| 5 V / 6 V P+/NWELL diode, TLP | It2 ~31 mA/um, Vt2 ~6.9 V | DRM 14.5.8 (`67_ESD8_Performance_181.csv`) |
| TLP method | 100 ns pulses, 10 ns rise; "not un-common to see drastic deviations from the TLP based ESD robustness prediction and actual Human Body Model ESD qualification levels" | DRM 14.4 (`drm_14_4.rst:9-11`) |
| Library ESD targets | HBM 2000 V, MM 200 V, CDM 500 V, latch-up +-100 mA, all "Target" | OCD `docs/specs/16_ESD_Protection.csv` |

There is no transient (ns) oxide-breakdown rating in the PDK. The deck reports every value; none of the ratings is a
limit in the deck (`docs/SPEC.md` has no ESD limits). The comparison is in section 5.

## 4. What the models can and cannot show

| | |
| --- | --- |
| Can | forward conduction of every diode and drain junction; reverse junction breakdown at the model's bv (diodes 11 V / 10.5 V; MOSFET source/drain junctions `bvs=11`, `diomod=1`); the RC-triggered rail clamp conducting in MOS mode; IR drops of ring, salicide-block resistors and the pad's poly resistors; capacitive coupling; the gate-oxide voltage of every device (sampled at the inner MOSFET, behind the salicide-block resistors) |
| Cannot | **snapback**: no parasitic lateral bipolar (BSIM4.5, level 54, `rbodymod=0`, no substrate resistance network), so a grounded-gate NMOS or PMOS never triggers at Vt1 and never holds at Vsp; the simulation shows the drain junction in avalanche (at 11 V) instead. **Thermal failure** (second breakdown at It2): no self-heating in any model; the deck reports current densities to compare with It2. **Oxide breakdown and tunnelling**: `igcmod=0`, `igbmod=0`; an over-stressed oxide stays an ideal insulator. **Diode high-injection and breakdown at ESD currents**: level-3 diodes with `ik` far below ESD currents and a hard breakdown knee; this is also where ngspice stops early in some cases (section 6). **Process spread of ESD behaviour**: the TLP data have no corners. |
| Model substitutions in the decks | the PDK MOS capacitors (`cap_nmos_06v0`, `cap_nmos_06v0_b`, behavioural `c = f(tanh(V))`) stop ngspice under ESD edges (timestep too small at t ~ 0 to 10 ps, at the capacitor's own current probe); the decks use linear capacitors at the model's maximum per area (`scripts/esd/moscap_linear.spice`): the clamp's decoupling and timer capacitance and the output pad's Miller capacitors are at their largest value |

## 5. Results

Full tables, with the worst device of every class per case: `macros/<pad>/verification/cace/results/<pad>_esd/summary.md`;
per case the conditions, the CACE data line and the table of every device: `.../cases/<case>/`. "complete" means the
transient reached its stop time (300 ns HBM, 3 ns CDM); a case that stopped early is listed with the time it reached,
and its values cover only that time. Ratings for comparison (section 3): gate oxide 6 V DC (+10 %: 6.6 V); ggNMOS Vt1
~10.7 V, ggPMOS ~9.7 V; It2 ~7 / ~5.3 mA/um (ggNMOS / ggPMOS, snapback) and ~30 / ~31 mA/um (diodes).

### 5.1 Input pad gf180mcu_IOPadSingle2Diff: 24 cases, 18 complete

| stress | pol. | view | corner | tend (ns) | complete | Vpad (V) | Ipk (A) | Vrail (V) | Vox core (V) | Vox ESD (V) | Vox cap (V) | Vds ESD (V) | J ESD (mA/um) | J dio (mA/um) |
| --- | ---: | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| hbm_dvss | 2000 | schematic | typical/res_typical/27 C | 300.000 | yes | 5.86 | 1.22 | 4.62 | 5.37 | 5.48 | 0.00 | 5.86 | 2.53 | 0.10 |
| hbm_dvss | -2000 | schematic | typical/res_typical/27 C | 300.000 | yes | 1.35 | 1.22 | 0.22 | 0.86 | 1.56 | 0.00 | 1.56 | 4.00 | 0.10 |
| hbm_dvss | 2000 | pexc | typical/res_typical/27 C | 300.000 | yes | 5.85 | 1.22 | 4.61 | 5.32 | 5.47 | 0.00 | 5.85 | 2.53 | 0.10 |
| hbm_dvss | -2000 | pexc | typical/res_typical/27 C | 300.000 | yes | 1.35 | 1.22 | 0.20 | 0.87 | 1.54 | 0.00 | 1.54 | 4.00 | 0.10 |
| hbm_dvss_wc | 2000 | schematic | ss/res_ff/125 C | 300.000 | yes | 7.27 | 1.22 | 6.00 | 6.60 | 6.55 | 0.00 | 7.27 | 2.52 | 0.17 |
| hbm_dvss_wc | -2000 | schematic | ss/res_ff/125 C | - | **no** | - | - | - | - | - | - | - | - | - |
| hbm_dvdd | 2000 | schematic | typical/res_typical/27 C | 300.000 | yes | 1.49 | 1.22 | 0.14 | 1.01 | 1.49 | 0.00 | 1.49 | 2.53 | 0.10 |
| hbm_dvdd | -2000 | schematic | typical/res_typical/27 C | 300.000 | yes | 1.35 | 1.22 | 4.68 | 5.01 | 5.58 | 0.00 | 5.84 | 3.99 | 0.10 |
| hbm_dvdd | 2000 | pexc | typical/res_typical/27 C | 300.000 | yes | 1.47 | 1.22 | 0.12 | 0.98 | 1.47 | 0.00 | 1.47 | 2.53 | 0.10 |
| hbm_dvdd | -2000 | pexc | typical/res_typical/27 C | 300.000 | yes | 1.35 | 1.22 | 4.64 | 4.93 | 5.56 | 0.00 | 5.81 | 3.99 | 0.10 |
| hbm_dvdd_wc | 2000 | schematic | ss/res_ff/125 C | 11.510 | **no** | 1.52 | 1.17 | 0.12 | 0.89 | 1.52 | 0.00 | 1.52 | 2.42 | 0.17 |
| hbm_dvdd_wc | -2000 | schematic | ss/res_ff/125 C | 300.000 | yes | 1.40 | 1.22 | 6.01 | 5.86 | 6.64 | 0.00 | 7.20 | 3.98 | 0.17 |
| hbm_vss | 2000 | schematic | typical/res_typical/27 C | 300.000 | yes | 5.96 | 1.22 | 4.72 | 5.47 | 5.80 | 0.00 | 5.96 | 2.53 | 0.10 |
| hbm_vss | -2000 | schematic | typical/res_typical/27 C | 300.000 | yes | 1.35 | 1.22 | 0.08 | 0.86 | 1.27 | 0.00 | 1.35 | 4.00 | 0.10 |
| hbm_vss | 2000 | pexc | typical/res_typical/27 C | 300.000 | yes | 5.89 | 1.22 | 4.67 | 5.38 | 5.78 | 0.00 | 5.89 | 2.53 | 0.10 |
| hbm_vss | -2000 | pexc | typical/res_typical/27 C | 300.000 | yes | 1.35 | 1.22 | 0.07 | 0.91 | 1.28 | 0.00 | 1.35 | 4.00 | 0.10 |
| hbm_vss_wc | 2000 | schematic | ss/res_ff/125 C | 0.103 | **no** | 0.24 | 0.03 | 0.03 | 0.19 | 0.19 | 0.00 | 0.24 | 0.04 | 0.01 |
| hbm_vss_wc | -2000 | schematic | ss/res_ff/125 C | 9.609 | **no** | 1.39 | 1.12 | 0.09 | 0.76 | 1.30 | 0.00 | 1.39 | 3.65 | 0.17 |
| cdm | 500 | schematic | typical/res_typical/27 C | 3.000 | yes | 1.40 | 6.06 | 10.37 | 5.30 | 10.21 | 0.00 | 11.77 | 19.71 | 0.12 |
| cdm | -500 | schematic | typical/res_typical/27 C | 0.288 | **no** | 13.91 | 6.01 | 12.52 | 11.76 | 12.27 | 0.00 | 13.91 | 12.17 | 0.45 |
| cdm | 500 | pexc | typical/res_typical/27 C | 3.000 | yes | 1.40 | 6.07 | 10.19 | 4.44 | 9.11 | 0.00 | 11.58 | 19.67 | 0.14 |
| cdm | -500 | pexc | typical/res_typical/27 C | 0.279 | **no** | 13.60 | 6.02 | 12.20 | 11.70 | 10.53 | 0.00 | 13.60 | 11.71 | 0.37 |
| cdm_wc | 500 | schematic | ss/res_ff/125 C | 3.000 | yes | 1.47 | 6.06 | 11.28 | 5.89 | 11.09 | 0.00 | 12.74 | 19.70 | 0.37 |
| cdm_wc | -500 | schematic | ss/res_ff/125 C | 3.000 | yes | 14.96 | 6.01 | 13.50 | 11.78 | 13.17 | 0.00 | 14.96 | 12.14 | 0.83 |

Reading [I]:
- **HBM, typical corner, both views, all three pin pairs, both polarities: within every rating.** Positive pad: the
  current goes through the pad's PMOS drain junctions (12 fingers, 0.10 A each, which add up to the 1.22 A of the
  zap) into DVDD and through the rail clamp; pad 5.9 V, DVDD-DVSS 4.6 V; largest circuit oxide 5.37 V at
  `xa1.xma` (input pair, gate on `ana`). Negative pad: the NMOS drain junctions conduct; pad -1.35 V; oxide below 1.6 V.
  Schematic and extracted view agree within 0.1 V.
- **HBM, the clamp's worst corner (ss, res_ff, 125 C): the circuit oxide reaches 6.60 V** (pad against DVSS, +2 kV,
  `xa1.xma`): above the 6 V DC rating, at the 10 % overshoot tolerance; the pad's own fingers 6.55-6.64 V. Pad 7.3 V,
  below the ggNMOS trigger. Three of the six worst-corner cases stopped early (section 6).
- **CDM +500 V: the pad stays at 1.4 V, but DVDD-DVSS rises to 10.2-11.3 V**: the chip's DVDD charge has no fast way
  out; the RC-triggered rail clamp does not turn on within the 1 ns event. The 2 pF body capacitance of DVDD holds
  1 nC at 500 V, which on the bench's 35 pF of ring decoupling alone would be 28 V; the rail ends at the junction
  breakdown of the models (11 V). With the full ring's decoupling (hundreds of pF) the rise would be smaller [I]. The NMOS drain junctions carry 19.7 mA/um forward: below the diode It2 (~30 mA/um), above the ggNMOS It2
  (~7 mA/um, a snapback rating). Circuit oxide 4.4-5.9 V.
- **CDM -500 V: the pad rises to 14-15 V, DVDD-DVSS to 12.5-13.5 V, and the input pair `xa1.xma` sees 11.7-11.8 V
  across its oxide, about twice the 6 V rating.** Both typical-corner cases stopped at 0.28 ns with these values
  already reached; the worst-corner case completed with 11.78 V. This is the one result outside the ratings by a
  wide margin. It comes from a bench without snapback (a real grounded-gate NMOS would trigger near 10.7 V and hold
  near 6.2 V), with one clamp and 35 pF on the ring, and with an assumed body capacitance split; each of these makes
  it pessimistic, and none of them is measured. It is a finding, not a verdict: the CDM robustness of the input pair
  behind `ana` is not shown by these models.

### 5.2 Output pad gf180mcu_IOPadDiff2Single: 24 cases, 15 complete

| stress | pol. | view | corner | tend (ns) | complete | Vpad (V) | Ipk (A) | Vrail (V) | Vox core (V) | Vox ESD (V) | Vox cap (V) | Vds ESD (V) | J ESD (mA/um) | J dio (mA/um) |
| --- | ---: | --- | --- | ---: | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| hbm_dvss | 2000 | schematic | typical/res_typical/27 C | 300.000 | yes | 5.75 | 1.22 | 4.59 | 4.71 | 5.41 | 4.95 | 5.75 | 2.02 | 0.44 |
| hbm_dvss | -2000 | schematic | typical/res_typical/27 C | 300.000 | yes | 1.36 | 1.22 | 0.19 | 0.61 | 0.84 | 0.47 | 1.55 | 5.47 | 0.11 |
| hbm_dvss | 2000 | pexc | typical/res_typical/27 C | 300.000 | yes | 5.75 | 1.22 | 4.58 | 4.49 | 5.39 | 4.93 | 5.75 | 2.02 | 0.30 |
| hbm_dvss | -2000 | pexc | typical/res_typical/27 C | 300.000 | yes | 1.36 | 1.22 | 0.17 | 0.58 | 0.85 | 0.50 | 1.53 | 5.47 | 0.11 |
| hbm_dvss_wc | 2000 | schematic | ss/res_ff/125 C | 300.000 | yes | 7.09 | 1.22 | 5.92 | 5.97 | 6.36 | 5.76 | 7.09 | 2.02 | 0.89 |
| hbm_dvss_wc | -2000 | schematic | ss/res_ff/125 C | - | **no** | - | - | - | - | - | - | - | - | - |
| hbm_dvdd | 2000 | schematic | typical/res_typical/27 C | 300.000 | yes | 1.46 | 1.22 | 0.12 | 0.68 | 1.02 | 0.55 | 1.46 | 2.03 | 0.11 |
| hbm_dvdd | -2000 | schematic | typical/res_typical/27 C | 300.000 | yes | 1.36 | 1.22 | 4.58 | 4.55 | 5.24 | 4.77 | 5.80 | 5.45 | 0.47 |
| hbm_dvdd | 2000 | pexc | typical/res_typical/27 C | 300.000 | yes | 1.45 | 1.22 | 0.11 | 0.65 | 1.04 | 0.57 | 1.45 | 2.03 | 0.11 |
| hbm_dvdd | -2000 | pexc | typical/res_typical/27 C | 300.000 | yes | 1.36 | 1.22 | 4.56 | 4.44 | 5.14 | 4.67 | 5.78 | 5.44 | 0.32 |
| hbm_dvdd_wc | 2000 | schematic | ss/res_ff/125 C | - | **no** | - | - | - | - | - | - | - | - | - |
| hbm_dvdd_wc | -2000 | schematic | ss/res_ff/125 C | 300.000 | yes | 1.41 | 1.22 | 5.88 | 5.84 | 6.04 | 5.41 | 7.17 | 5.42 | 0.84 |
| hbm_vss | 2000 | schematic | typical/res_typical/27 C | 300.000 | yes | 5.85 | 1.22 | 4.69 | 4.80 | 5.73 | 5.26 | 5.85 | 2.02 | 0.41 |
| hbm_vss | -2000 | schematic | typical/res_typical/27 C | 300.000 | yes | 1.36 | 1.22 | 0.10 | 0.63 | 0.83 | 0.47 | 1.36 | 5.47 | 0.11 |
| hbm_vss | 2000 | pexc | typical/res_typical/27 C | 300.000 | yes | 5.84 | 1.22 | 4.68 | 4.56 | 5.71 | 5.24 | 5.84 | 2.02 | 0.22 |
| hbm_vss | -2000 | pexc | typical/res_typical/27 C | 300.000 | yes | 1.36 | 1.22 | 0.10 | 0.61 | 0.84 | 0.51 | 1.36 | 5.47 | 0.11 |
| hbm_vss_wc | 2000 | schematic | ss/res_ff/125 C | 300.000 | yes | 7.18 | 1.22 | 6.01 | 6.05 | 6.68 | 6.07 | 7.18 | 2.01 | 0.87 |
| hbm_vss_wc | -2000 | schematic | ss/res_ff/125 C | - | **no** | - | - | - | - | - | - | - | - | - |
| cdm | 500 | schematic | typical/res_typical/27 C | 0.470 | **no** | 1.41 | 6.06 | 10.21 | 10.14 | 8.81 | 1.46 | 11.62 | 26.85 | 0.12 |
| cdm | -500 | schematic | typical/res_typical/27 C | - | **no** | - | - | - | - | - | - | - | - | - |
| cdm | 500 | pexc | typical/res_typical/27 C | 2.098 | **no** | 1.41 | 6.07 | 10.08 | 13.81 | 8.37 | 1.79 | 11.49 | 26.81 | 1.04 |
| cdm | -500 | pexc | typical/res_typical/27 C | 1.142 | **no** | 13.87 | 6.02 | 12.48 | 12.26 | 12.32 | 1.86 | 13.87 | 9.70 | 0.86 |
| cdm_wc | 500 | schematic | ss/res_ff/125 C | 0.012 | **no** | 1.08 | 0.98 | 0.02 | 0.14 | 0.67 | 0.00 | 1.09 | 2.40 | 0.07 |
| cdm_wc | -500 | schematic | ss/res_ff/125 C | - | **no** | - | - | - | - | - | - | - | - | - |

Reading [I]:
- **HBM, typical corner, both views, all pin pairs, both polarities: within every rating.** Pad 5.75-5.85 V
  (positive) / -1.36 V (negative); largest circuit oxide 4.80 V, Miller capacitors 5.26 V, the pad's output fingers
  (the class-AB output stage itself) 5.73 V. Schematic and extracted view agree within 0.25 V.
- **HBM, the clamp's worst corner: at the 6 V rating.** Positive pad against DVSS / VSS: circuit oxide 5.97 / 6.05 V
  (`xnca`, class-AB control NMOS), Miller capacitor 5.76 / 6.07 V, output fingers 6.36 / 6.68 V. Three of the six
  worst-corner cases did not finish (section 6).
- **CDM: no case completed.** Three stopped after the main discharge (0.47-2.1 ns) with the same pattern as the input
  pad: +500 V lifts DVDD-DVSS to about 10 V (devices whose gate is held by a slot-side pin then see 10-14 V, e.g.
  `xsabp`, gate `en_hvd`); the NMOS drain junctions carry 26.8 mA/um forward, close to the diode It2 (~30 mA/um);
  -500 V lifts the pad to 13.9 V. One stopped at 12 ps, before the stress had developed; two did not run.
  **The CDM robustness of the output pad is not shown by this deck.**

## 5.3 Summary

| Pad | HBM +-2 kV, typical (both views, 3 pin pairs) | HBM, worst clamp corner | CDM +-500 V |
| --- | --- | --- | --- |
| input `gf180mcu_IOPadSingle2Diff` | 12 / 12 complete, within all ratings; max circuit oxide 5.47 V | 3 / 6 complete; circuit oxide up to **6.60 V** (> 6 V DC, = +10 %) | 4 / 6 complete; +500 V: rails to junction breakdown (10-11 V), circuit oxide <= 5.9 V; -500 V: input pair oxide **11.8 V** (pessimistic bench, no snapback) |
| output `gf180mcu_IOPadDiff2Single` | 12 / 12 complete, within all ratings; max circuit oxide 4.80 V, Miller C 5.26 V | 3 / 6 complete; circuit oxide up to **6.05 V**, Miller C **6.07 V**, output fingers 6.68 V | 0 / 6 complete; partial: rails to ~10 V, gates held by slot-side pins see 10-14 V |

Against the ratings of section 3 (pass = the transient completed and every value is within its rating; the 6 V DC
oxide rating is used as the limit because the PDK gives none for ns pulses; fail = completed with a value over a
rating; stopped = did not complete) [V] from the two `summary.md` files:

| Pad | pass | fail | stopped | worst completed case |
| --- | ---: | ---: | ---: | --- |
| input | 12 | 6 | 6 | `cdm_wc`, -500 V, schematic, ss / res_ff / 125 C: input pair `xa1.xma` oxide 11.78 V, pad 14.96 V |
| output | 12 | 3 | 9 | `hbm_vss_wc`, +2 kV pad to VSS, schematic, ss / res_ff / 125 C: `xnca` oxide 6.05 V, Miller C 6.07 V, output fingers 6.68 V |

The 12 passes per pad are the 12 typical-corner HBM cases. The input pad's six failures: both completed HBM
worst-corner cases (6.60 / 6.64 V) and all four completed CDM cases (pad-device oxide 9.1-13.2 V, |Vds| of the pad
fingers 11.6-15.0 V, above the ggNMOS / ggPMOS trigger, where the models cannot show snapback). The output pad's three:
the completed HBM worst-corner cases (6.04-6.68 V). The stopped CDM cases of the output pad exceed the ratings already
in their partial data (circuit oxide 10.1-13.8 V).

Open: CDM on the output pad (no complete case); the cases that stopped early; a clamp / snapback model that ngspice
can integrate (or another simulator) would be needed to close CDM. Not done (subset): the other corners, supplies
(the chip is unpowered in ESD, so the supply conditions of the V rules do not apply), pin-to-pin combinations.

## 6. Numerical notes

- ngspice-47 stops some cases early ("timestep too small"), always at the internal node of a level-3 diode (the pad's
  CDM diodes, the clamp's DVSS-DVDD diode, the output pad's 2 um2 diodes) or crawls at sub-fs steps; a watchdog in the
  run script (`scripts/esd/run_esd_deck.sh`, which only runs the deck) stopped a transient after 300 s, which the table shows as not
  complete with no values. Tried without success: trapezoidal integration, looser tolerances, gmin 1e-9, KLU, pivot
  tolerances, smaller maximum steps; starting from a DC operating point (supply-charged C_hbm / plate and switches)
  instead of `uic` made the MOS capacitors fail at t = 0. What helped: the linear MOS-capacitor stand-ins (section 4),
  the ring decoupling (keeps the rails below the diodes' breakdown in most HBM cases), and a CDM discharge with a
  realistic 0.1 ns rise instead of 0.025 ns.
- These stops are a limitation of the simulator with these models at ESD currents, not a statement about the
  silicon. A case that stopped early is not used for any conclusion beyond the values it had reached.
- First version checks: the 12 PMOS fingers' terminal currents add up to the zap current (1.213 A vs 1.218 A), so the
  per-device current evaluation has the right sign and covers the main path; schematic and extracted views agree
  where both completed.
