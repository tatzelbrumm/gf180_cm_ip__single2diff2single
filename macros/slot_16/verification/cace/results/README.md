# Results of the `slot_16` deck (task V row 6, g2-slot), 4 Dec 2026

**Representative subset, owner 4 Dec**: 39 cases, the same on both views (list and the reason for each case:
`../README.md`). **No full-grid results exist.** The full grid (5 MOS x 3 R x 3 T x supplies x 7 modes, about 3200
cases) was designed but never run: its transient stalled in a 5-case smoke test, and then the owner asked for a subset.

| View | DUT netlist | Cases | Pass | Fail | Runtime (4 jobs) | Tables |
| --- | --- | ---: | ---: | ---: | --- | --- |
| schematic (13 Dec: power-up transient) | `slot_16.sch` netlisted by CACE (xschem) | 39 | 39 | 0 | 71 s | `schematic/cases.md`, `cases.csv`, `cace_summary.md` |
| rcx | `../netlist/rcx/slot_16.spice` = claude/l2-slot 1cb9d2af `macros/slot_16/netlist/rcx/slot_16.spice` (md5 `5761e5a0…`), extracted by l2-slot from the delivered `slot_16.gds` md5 `05e0f3abe5aaf78d2e55e12c875e044e` (= `handoff/gf180_cm_slot16/final/gds/slot_16.gds` here) | 39 | 39 | 0 | 2 min 29 s | `rcx/cases.md`, `cases.csv`, `cace_summary.md` |

Case-by-case difference: `compare_schematic_rcx.md` (largest: vcm 3.4 mV, vref 2.5 mV, I(vdd_5v0) 3.8 uA,
I(vdd_3v3) 10 nA).

## Rerun 13 Dec ~09:15 UTC: bandgap on whenever the word is valid (owner decision)

The decoder now sets en_bg = valid. In bias_dist_pd, ivcm is one bandgap leg.

| Mode | Pass | Note |
| --- | ---: | --- |
| 0 OA | **17 / 17** | vcm 1.088 .. 1.149 V (was 3 / 17) |
| 1 bandgap | 14 / 14 | |
| 2 .. 5 | 4 / 4 (no limits) | typical vcm 1.131 V, vref 0.636 V; ext vcm 1.250 V |
| 6 disabled | 3 / 4 | vdd_3v3 656 nA at ff 125 C 3.6 / 5.5 V (limit 240 nA): the decoder's static current, still open |

The OA mode now carries the bandgap core: typical I(vdd_5v0) is 176.5 uA (was 164.8 uA).

## Rerun 13 Dec 07:20 UTC: slot with the switch matrix and the redesigned bias_dist_pd (schematic view)

Template rebuilt for the 13 Dec slot. It drives all 24 dig_in bits with the switch-matrix code word; the mode table is in
`../templates/slot_16_tb_modes.sch` and `scripts/g2slot/cace_slot16.py`. `ibias0` / `ibias1` get 0 A and `vbias` 1.0 V.
- Mode mapping: 0 OA straight; 1 bandgap (BIN = BOUT = BRB = 01); 2 swap (SIG 001); 3 mon (SIG 100);
  4 feed (SIG 011, input pad off); 5 ext (VCM 10 from bus 2; vref stays on the replica because VCM has priority); 6 disabled.
- The supply parameters are renamed pv3 / pv5. A parameter named vdd3 replaced the switch matrix's net vdd3 in ngspice,
  so the decoder ran unpowered and every code read as "not valid". The CACE condition names stay vdd3 / vdd5.

| Mode | Pass | Note |
| --- | ---: | --- |
| 0 OA | 3 / 17 | vcm 0.774 .. 1.444 V outside 1.03 .. 1.15 / 1.25 V: ivcm now follows BRB (OA leg), as in the pad_ref_rb deck |
| 1 bandgap | 14 / 14 | |
| 2 swap, 3 mon, 4 feed, 5 ext | 4 / 4 (no limits) | typical: vcm 1.056 V, vref 0.636 V; ext: vcm 1.250 V |
| 6 disabled | 3 / 4 | vdd_3v3 675 nA at ff 125 C 3.6 / 5.5 V (limit 240 nA): the decoder's static current on vdd_3v3 |

Per case: `schematic/cases.md`. The rcx view and the comparison below are from before the switch matrix.


## 13 Dec rerun of the schematic view: power-up transient (owner 13 Dec)

The deck's DC operating point was ill-conditioned at some corners: at default tolerances one case gave Ivdd3
-922.7 nA (a loose solution); with reltol 1e-5 / abstol 1e-14 / vntol 1e-8, 6 of 39 cases did not converge, and
relaxed sets gave a negative or a doubled supply current at one corner. The template now runs a power-up transient:
vdd_3v3 and vdd_5v0 ramp 0 -> V in 5 us, enable 5 -> 10 us, 120 us, values averaged over 96 .. 120 us. The MOS
capacitors are linear there (2.0 / 2.1 fF/um2, `../templates/caps_lin.spice`, as `scripts/g2slot/slot_modes.py`): the
PDK's expression form stalls transients, and l2-output-pad's charge form left some corners crawling for > 10 min. The
averaged end values do not depend on C(V). Rerun: `cace slot_16.yaml -s schematic -j 4 --no-plot` (in
`macros/slot_16/verification/cace/`), table `python3 scripts/g2slot/cace_slot16_table.py <RUN> schematic
macros/slot_16/verification/cace/results/schematic`.

**39 / 39 pass; Ivdd3 >= 0 in every case** (the questioned corner, OA ss / ff -40 C 3.3 / 3.0 V: +1319.3 nA).

| Output | 4 Dec (op, the circuit then) | 13 Dec (transient, the current circuit) | largest change (case) |
| --- | --- | --- | --- |
| Vcm | 0 .. 1.250 V | 0 .. 1.250 V | 0.09 mV |
| Vref | 0 .. 0.958 V | 0 .. 0.994 V | 36.6 mV (B ss / ff 125 C 5.5 V, bandgap) |
| Ivdd5 | 0.007 .. 273.4 uA | 0.024 .. 243.5 uA | 29.9 uA (same case) |
| Ivdd3 | 0.39 .. 2647 nA | 0.39 .. 2647 nA | 4.0 nA |
| Iring | 0.0008 .. 1462 uA | 0.006 .. 1483 uA | 29.5 uA (same case) |

The changes include the design changes since 4 Dec (replica re-sync, BNC 1u/15u, the input pad split with six units in
the pad cell), not only the analysis. The rcx view below is the 4 Dec run (it waits for l2-slot's re-extraction).

## Ranges on 4 Dec (schematic / rcx), modes 0 OA and 1 bandgap unless stated

| Quantity | schematic min .. max (worst case) | rcx min .. max | SPEC limit |
| --- | --- | --- | --- |
| vcm, all supplies | 1.0882 (ss/ss 125 C, 3.0/3.0 V, bandgap) .. 1.1495 (ff/ff 125 C, 3.6/5.5 V, OA) | 1.087 .. 1.151 | 1.03 .. 1.25 (1.15 at vdd_5v0 3.0 V) |
| vcm at vdd_5v0 3.0 V | 1.0882 .. 1.0998 (ff/ss 27 C) | 1.087 .. 1.099 | 1.03 .. 1.15 |
| vref at -40 C | 0.4198 (ff/ss, 3.0 V, bandgap) .. 0.5972 (ss/ff, 5.5 V, bandgap) | 0.4207 .. 0.5985 | 0.10 .. 1.15 |
| vref at 27 C | 0.5214 (ff/ss, 3.0 V, bandgap) .. 0.7084 (ss/ff, 3.0 V, bandgap) | 0.5224 .. 0.7094 | 0.13 .. 1.20 |
| vref at 125 C | 0.6593 (ff/ss, 3.0 V, bandgap) .. 0.9577 (ss/ff, 5.5 V, bandgap) | 0.6602 .. 0.9588 | 0.37 .. 1.28 |
| I(vdd_5v0), on (modes 0-5) | 146.9 uA (ff/ss -40 C, 3.0 V, bandgap) .. 273.4 uA (ss/ff 125 C, 5.5 V, bandgap) | 145.2 .. 269.7 uA | none (reported) |
| I(vdd_3v3), on (modes 0-5) | 572.6 nA (ss/ss 125 C, 3.0/3.0 V) .. 2647 nA (ff/ff -40 C, 3.6/5.5 V) | 571.2 .. 2638 nA | none (reported) |
| I(vdd_5v0), disabled | 0.007 .. 0.091 uA (ff/ff 125 C, 3.6/5.5 V) | 0.017 .. 0.105 uA | none (reported) |
| I(vdd_3v3), disabled, vdd_3v3 <= vdd_5v0 | 0.39 nA (typ, 3.3/5.0 V); 65.8 nA (ff/ff 125 C, 3.6/5.5 V) | 1.04; 66.5 nA | 240 nA (en_ctrl, owner 4 Dec) |
| I(vdd_3v3), disabled, vdd_3v3 > vdd_5v0 | 65.8 nA (ff/ff 125 C, 3.6/3.0 V and 3.6/3.3 V) | 66.5 nA | 2 uA (en_ctrl, owner 4 Dec) |

The mixed MOS x R corners (group B) widen vref against the resistor-tied corners of
`docs/migration/g2-slot/results/dist_corners_*` / `macros/slot_16/verification/sim/corners_reference.txt`
(vref_rb 0.461 .. 0.852 V there; 0.420 .. 0.958 V here). vcm stays where it was (1.088 .. 1.150 V there). All cases
are inside the SPEC bands.

## What this deck does not show

- **Start-up timing and the en_ctrl transients** (enable delays, supply-drop behaviour). Since 13 Dec the deck powers up
  in a transient, but it reports only the settled values, with linear MOS capacitors (timing with them is approximate).
- **The reference currents themselves.** They are internal to `slot_16` (no port, no ammeter).
- **Cases outside the subset.**

## Observations, not fixes

- CACE netlists the slot sheet with xschem's ERC on. The ERC reports pin-direction mismatches between symbols and sheets
  (`slot_16.sym` analog_bus0..3 `in` vs `iopin` on the sheet; `s16_ctrl.sym`, `s2d_bias_tree.sym`, `bypass_rb.sym`), "shorted output node" (outp/outn,
  vcm_rb/vref_rb, x/y) and "open net" (en_3v3_b, en_bd, VDD, VSS in sub-sheets); see `*/cace_console.txt`. They
  are labels, not connections: the netlists are the ones the identity proofs of
  `docs/migration/g2-slot/SUMMARY.md` sections 12 and 14 cover. Left as they are.
- For `-s rcx` CACE also extracts a Magic "layout" netlist (`netlist/layout/`, ignored, not used by the simulations:
  every rcx run's DUT_path is `netlist/rcx/slot_16.spice`).
- `../netlist/rcx/slot_16.spice` is committed with `git add -f` (the repository ignores `verification/cace/netlist`;
  this one file is a deck input, the copy of l2-slot's extracted netlist, unchanged).
