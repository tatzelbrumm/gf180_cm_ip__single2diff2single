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

(filled in from `results/<pad>_esd/summary.md` when the runs are done)

## 6. Numerical notes

(filled in when the runs are done)
