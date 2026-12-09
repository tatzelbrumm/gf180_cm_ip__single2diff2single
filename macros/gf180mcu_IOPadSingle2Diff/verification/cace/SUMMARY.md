# Input pad, task V rows 1 and 2: results (representative subset, owner 4 Dec)

Session l2-input-pad, 4 Dec 2026. Deck `gf180mcu_IOPadSingle2Diff.yaml`: 41 cases, the same on every view. The cases
and why are in `README.md`. Numbers [V], from `results/*/summary.md` and `results/*/parameters/*.md`. Tables by
`scripts/sim_l2/subset_report.py` (`results/subset_report.md`: worst case per figure, then every case on every view).
Conditions are written MOS / R / temperature / DVDD.

**Full-grid results: none.** The full joint-corner grid (`gf180mcu_IOPadSingle2Diff_fullgrid.yaml`, 5665 cases per
view) was not run. A probe of its rcx transients was stopped at the owner's instruction with 0 cases finished.

## Result rows

| Deck | View | Cases | Rows pass / fail / not run | Worst case, with its conditions |
| --- | --- | ---: | --- | --- |
| subset | schematic: `s2d_sys` of `migration`; transients with the charge-form load capacitors (`schq`) | 41 | 233 / **2** / 0 | **Fail:** INL 4.31 mV (limit 2) at S02 ss/ss/-40/3.0; INL 2.12 mV at S04 ss/ff/-40/3.0 |
| subset | rcx: delivered pad part + delivered `s2d_slot`, R + C; transients with charge-form load capacitors (`rcxq`) | 41 | 228 / **7** / 0 | **Fail:** output CM error 57.5 mV (limit +-30) at S08 sf/ss/-40/5.5, also S09 47.4, S10 37.7, S02 36.1, S06 32.2 mV; INL 4.38 mV at S02, 2.23 mV at S04 |
| subset, AC only | rcxpadc: C-only pad part (DVSS and VSS apart), R + C `s2d_slot` | 8 | 80 / 0 / 155 | PSRR DVSS at 1 kHz 107.2 dB (limit 60) at S23 ff/ss/-40/5.5 |
| subset, S27 + S30 | schematic with the PDK capacitor form (evidence for the substitution) | 2 | no result: S30 aborted ("Timestep too small" at 0.30 ns), S27 no end in 30 min (`results/pdk_cap_transients.md`) | - |
| full grid | - | 0 of 5665 | none | not run (owner, 4 Dec) |

## The figures, worst case per view

| Figure | Limit | Schematic | rcx |
| --- | --- | --- | --- |
| INL over u = +-0.35 V, 3.3 V group | <= 2 mV | **4.31 mV Fail** (S02 ss/ss/-40/3.0); 2.12 mV Fail (S04 ss/ff/-40/3.0) | **4.38 mV Fail** (S02); 2.23 mV Fail (S04) |
| INL, 5 V group | <= 2 mV | 0.75 mV (S07 ss/ss/125/5.5) | 0.35 mV (S07) |
| Output CM error, 3.3 V group | +-30 mV | -17.1 mV (S03 fs/ss/125/3.0) | **36.1 mV Fail** (S02 ss/ss/-40/3.0) |
| Output CM error, 5 V group | +-30 mV | 15.5 mV (S08 sf/ss/-40/5.5) | **57.5 mV Fail** (S08); 47.4 (S09 ff/tt/-40/5.5), 32.2 (S06 nominal 5.0 V) |
| Output CM error vs iref | +-30 mV | -14.6 mV (S10 ss/tt/27/3.3, 7 uA) | **37.7 mV Fail** (S10) |
| Input range, 3.3 V group (low / high end) | <= 0.15 / >= 0.85 V | 0.122 / 0.922 V (S13 ss/tt/125/3.0) | 0.096 / 0.953 V (S13) |
| Input range, 5 V group | <= 0.408 / >= 1.108 V | 0.383 / 1.156 V (S15 ss/tt/125/5.5) | 0.343 / 1.200 V (S15) |
| Closed-loop bandwidth | >= 1 MHz | 1.91 MHz (S18 ss/ss/-40/3.3) | 1.67 MHz (S18) |
| Phase margin, differential / CM | >= 60 / 55 deg | 88.3 (S19 ss/ff/125/5.0) / 70.9 deg (S20 sf/ff/125/3.0) | 87.5 / 69.4 deg (same cases) |
| PSRR DVSS at 1 kHz | >= 60 dB | 123.4 dB (S21) | 106.9 dB (S23 ff/ss/-40/5.5), DVSS / VSS joined; **valid: rcxpadc 107.2 dB** |
| Input noise at 1 kHz / 100 kHz | <= 1000 / 250 nV/rtHz | 630 / 138 (S25 ss/tt/-40) | 629 / 139 (S25) |
| Settling time to 1 % | <= 1000 ns | 384 ns (S28 ss/ss/-40/3.0) | 438 ns (S28) |
| Overshoot / output CM deviation in the step | <= 5 % / 50 mV | 0 % / 32.5 mV (S29 ff/ff/125/5.5) | 0 % / 38.0 mV (S28) |
| Enable time | <= 3 us | 1.16 us (S32 ff/ff/125/5.5) | 1.27 us (S32) |
| Pad leakage, off | +-100 nA | 10.2 nA (S35 ff/tt/125/5.5) | 10.2 nA (S35) |

Gain (1.998 .. 2.002), systematic offset (rcx -0.05 .. -0.09 mV), ring currents, off currents, fault rows and the
tracking report: all within limits or reported without one; every number is in `results/subset_report.md`.

## Failures and their causes

1. **INL, 3.3 V group, at -40 C / 3.0 V with ss MOS** (S02 with ss R, S04 with ff R): schematic and rcx alike, so
   the layout does not cause it. The schematic already failed here in g1-test-decks' run of the acceptance deck
   (`../acceptance/results/design/`, 4.31 mV). A design limit; not a layout defect.
2. **Output common-mode error, rcx only** (+28 .. +52 mV shift against the schematic in all 10 DC cases; 5 of them
   beyond +-30 mV). Cause, found by elimination [V]:
   - delivered `s2d_slot` C-only, pad part R + C: S01 -2.46 mV, S06 +0.55 mV (`results/rcxslotc_diag/`);
   - pad part C-only, `s2d_slot` R + C: unchanged, +27.7 / +33.2 mV (`results/rcxpadc_diag/`);
   - `scripts/sim_l2/short_nets.py` (`results/short_nets_S01.txt`): with only the slot part's 251 `vdd` resistors set to
     1 mOhm the error is -2.22 mV; with all slot resistors, -2.46 mV; every other net leaves it at +26.7 mV.
   - The output loads (`pfet_06v0` 6 / 4 um, gates on the CM feedback node) have their sources 3.42 mV below the
     DVDD port: 55 uA flow through about 62 Ohm of `s2d_slot`'s `vdd` routing (the router's 0.30 um Metal2 from
     the south pin up to the loads). The CM feedback turns that loss of load drive into about +29 mV of output CM.
   So it is the delivered layout of `s2d_slot` (my routing of `vdd`) together with the CM loop's sensitivity, and it
   is a real effect: the schematic and C-only extraction cannot show it. In the chip, the slot's `vdd` also comes
   through l2-slot's routing and the enable switch, so the drop there can only be larger [I]. A fix would be a
   wider `vdd` route in `s2d_slot` (a separate proposal; nothing was changed).
3. DVSS / VSS: Magic's R extraction joins the pad part's two grounds (`../delivered/README.md`). It changes only
   the PSRR-DVSS rows (all benches tie DVSS and VSS to 0 V): rcx vs rcxpadc within 0.3 dB in all 8 AC cases. The
   valid numbers are rcxpadc's.

## Transients: the load capacitors

The six transient cases use `cap_nmos_06v0` in its charge form (`README.md`, "The load capacitors in the
transients"); `results/qcap_check.txt`: identical small-signal C at 75 bias / corner points, identical ramp charge.
With the PDK form, no transient result exists on either view: on rcx it does not finish (16 min), on the schematic
S30 aborts at 0.30 ns ("Timestep too small") and S27 does not end in 30 min (`results/pdk_cap_transients.md`).

## Follow-up: the whole delivered slot extracted (coordinator 16:53) [V]

The 10 DC cases S01-S10 with l2-slot's extracted delivered `slot_16` (`macros/slot_16/netlist/rcx/slot_16.spice`,
`claude/l2-slot` `1cb9d2af`, R + C; it contains `s2d_slot`, its real `vdd` path and the routing from the slot edge)
in place of the `s2d_slot` rcx and the 20 fF estimate, with the delivered pad part rcx: model `rcx16`
(`scripts/sim_l2/slot16_rcx_model.py`, pin mapping in its docstring), `results/rcx16_dc/`.

| Case (MOS/R/T/DVDD) | Output CM error, rcx (`s2d_slot` + 20 fF) | Output CM error, whole slot |
| --- | ---: | ---: |
| S01 tt/tt/27/3.3 | 26.7 mV | **53.3 mV Fail** |
| S02 ss/ss/-40/3.0 | 36.1 mV Fail | **57.3 mV Fail** |
| S03 fs/ss/125/3.0 | 17.3 mV | **53.1 mV Fail** |
| S04 ss/ff/-40/3.0 | 25.8 mV | **41.5 mV Fail** |
| S05 ff/ss/125/3.3 | 23.3 mV | **65.9 mV Fail** |
| S06 tt/tt/27/5.0 | 32.2 mV Fail | **61.1 mV Fail** |
| S07 ss/ss/125/5.5 | 27.6 mV | **56.1 mV Fail** |
| S08 sf/ss/-40/5.5 | 57.5 mV Fail | **86.5 mV Fail** |
| S09 ff/tt/-40/5.5 | 47.4 mV Fail | **89.0 mV Fail** |
| S10 ss/tt/27/3.3 | 37.7 mV Fail | **45.6 mV Fail** |

The chip figure is larger: all 10 fail, worst 89.0 mV. The mechanism is the same with a larger drop: at S01 the output
loads' sources sit 5.8 mV below DVDD in the whole slot (3.4 mV in `s2d_slot` alone). Differences of this DUT: the
slot makes its own iref (default mode, Oguey-Aebischer reference), so INL and offset move (S02 INL 1.90 mV, S04 0.98 mV;
S10's i_ref condition does not apply); the ring-current rows include the whole slot's DVDD current (not comparable);
the deck still forces vcm and vref at the pad edge, so the CM error keeps its definition.

## What-if: what brings the output CM error inside +-30 mV (coordinator 16:57; estimate, nothing changed)

`scripts/sim_l2/whatif_vdd.py`: the extracted resistors of a supply net set to 1 mOhm (an upper bound for a wider route),
the 10 DC cases on each (`results/whatif_*_dc/`). "s2d_slot vdd ideal" = the whole-slot value minus the share of
`s2d_slot`'s own vdd wiring (rcx minus `whatif_s2dvdd`); "slot level vdd ideal" = `whatif_16vdd` plus that share
[I: additive estimate; S10 less sure, since its iref differs between the two models]. "Both ideal" is simulated
(`whatif_16vdd`: all 1569 `vdd_5v0` resistors of slot_16 shorted; with `vss_5v0` too, `whatif_16vddvss`, the same to
0.02 mV, so vss plays no part). Output CM error in mV, limit +-30:

| Case | whole slot now | s2d_slot vdd ideal (est.) | slot level vdd ideal (est.) | both ideal (sim.) |
| --- | ---: | ---: | ---: | ---: |
| S01 | 53.3 | 24.3 | 26.9 | -2.0 |
| S02 | 57.3 | 19.4 | 38.5 | 0.6 |
| S03 | 53.1 | 26.3 | 14.8 | -12.0 |
| S04 | 41.5 | 14.4 | 27.5 | 0.4 |
| S05 | 65.9 | 36.4 | 21.2 | -8.3 |
| S06 | 61.0 | 29.7 | 32.3 | 0.9 |
| S07 | 56.1 | 27.1 | 27.6 | -1.5 |
| S08 | 86.5 | 38.5 | 58.0 | 10.0 |
| S09 | 89.0 | 46.4 | 47.4 | 4.8 |
| S10 | 45.6 | 2.2 | 42.3 | -1.0 |

The slot has no switch in this path: the loads' sources are on `vdd_5v0` itself (the power gate is the harness's).
Neither part alone is enough; both together leave -12 .. +10 mV.

## Open
- Monte Carlo not rerun (results exist; the offset row is a known deviation, owner 3 Dec).
