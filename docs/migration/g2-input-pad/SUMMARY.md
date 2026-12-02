# SUMMARY: session g2-input-pad (input pad `gf180mcu_IOPadSingle2Diff`, gf180mcuD, 6 V devices)

Repository `tatzelbrumm/gf180_cm_ip__single2diff2single`, branch `claude/g2-input-pad`. Design files in
`macros/gf180mcu_IOPadSingle2Diff/` (netlists `netlist/source/`, sheets `schematic/xschem/`, simulation scripts
`scripts/sim/`). Device table: `DEVICES.md` beside this file (v4). Tool outputs cited below: branch `sudel_buecher`,
folder `sudelbuecher/logs/migration/g2-input-pad/` (short name `LOG/`), results of the final netlist in `LOG/v4/`.

Status 2026-12-01: schematic level, verified by simulation with ngspice and the PDK models (`sm141064.ngspice`,
gf180mcuD). No layout; layout starts from `DEVICES.md`.

## Departures and assumptions (read first)

1. **Unit cell:** the shared `unit_r2` as the common rules give it, with the tails fixed at `pfet_06v0` 20u/4u nf 2 by
   coordinator decision (area) and the 150 kOhm as 4 x `ppolyf_u_1k_6p0` 1u x 36.3u, identical to the output pad's.
   Not departed from.
2. **Fold sinks kept at L 6 um** against the coordinator's proposed L 4 um: L 4 um raised the mismatch offset sigma
   from 7.5 to 10.4 mV (100 seeds -30.4 .. +23.7 mV, beyond the IHP mismatch limit +-20 mV). Accepted by the coordinator.
3. **Enable:** off whenever `en_3v3` is low (g2-slot `INTERFACE.md`, fail-safe). The complement is made inside on the
   ring (`s2d_en`); **the port `en_3v3_b` is kept but not used.** All switches are single 6 V transistors drawn in the
   cells (as in the IHP pad), not glue-library cells; no level shifter is needed (section "Enable" below).
4. **Pad:** `gf180_cm_io__asig_in` of session g1-pad-devices (`macros/gf180_cm_io/netlist/schematic/`), all eight
   `ng*` stubs joined to one tie resistor RN (5.3 kOhm to DVSS), all `pg*` stubs to RP (5.3 kOhm to DVDD).
5. **Resistor mismatch is not modelled in the PDK** (`ppolyf_u_1k` has no mismatch term; confirmed by g1-devices).
   The FET-only Monte Carlo is therefore optimistic for the gain; one extra run with an **assumed** A_R = 1 %um is
   reported separately.
6. **Operating points used:** vcm 1.1 V / vref 1.0 V at 3.0 V, vcm 1.2 / vref 1.0 at 3.3 V, vcm = vref = 1.6 V at
   5.0 and 5.5 V (`scripts/sim/run_all.sh`). The slot now builds vcm = 1.15 V constant and vref from a replica,
   0.48 .. 0.82 V (g2-slot); the windows at those values are in section 4.
7. **Load:** 0.5 pF per output external, plus the built-in 2 x `cap_nmos_06v0` 10 x 10 um (0.22 pF each).
8. **Pad drive for criterion 3:** a source behind 1 kOhm. With an ideal source the shorted-ring case diverges
   numerically (junction models without series resistance).

## 1. The three first criteria

| Criterion | Result | Evidence |
| --- | --- | --- |
| **1. Headroom at 3.0 V** | Works at every corner. Worst-case input window (deviation <= 2 mV, input referred, 15 MOS x resistor x temperature corners) **-0.41 .. +0.44 V at vcm 1.1 V**; at the slot's vcm 1.15 V and vref 0.45 .. 1.0 V about +-0.38 .. +-0.41 V. Limits: output floor about 0.75 V (fold node + NMOS cascode), unit-gate ceiling about vdd - 1.55 V at ss -40 C (|Vgs| of the input pair 1.2 V + tail Vds). At 3.3 V: -0.515 .. +0.54 V. | `LOG/v4/accept_3v0.txt`, `accept_3v3.txt` (`dc.win2mV`), `LOG/vcmscan_v4_quick.txt`, `LOG/vrefscan_v4_vcm1p15.txt` |
| **2. Device voltages at 5.5 V** | Pad within the rails, states enabled / disabled / slot off, typical / ff / ss, -40 / 27 / 125 C: **no FET sees more than 5.50 V** between any two of gate, source, drain (largest: the pad's clamps and our devices at 5.50 V = the ring). All our devices have L >= 1 um, none is at minimum length. | `LOG/v4/stress_5v5.txt` (verified) |
| **3. Pad outside the rails / ring unpowered** | Source behind 1 kOhm, -1 V .. DVDD + 1 V: the pad clamps and diodes take -0.43 mA (pad -0.57 V) and +0.34 mA (pad DVDD + 0.66 V), typical, 27 C. **ana follows the pad to DVDD + 0.7 V, so the input devices of A1 / A2 see up to 6.27 V gate-to-drain** (ring 5.5 V, ss, -40 C) and 6.49 V with the ring floating. Ring shorted to 0 V: pad held at 0.77 V, 4.7 mA from a 5.5 V source, our devices <= 0.87 V. Ring floating (1 MOhm, 1 nF): the pad back-powers DVDD through the clamp diodes, to 4.99 V at a 5.5 V pad and 5.8 .. 6.2 V at 6.5 V. Pad leakage while off <= 5.4 nA (125 C). | `LOG/v4/crit3.txt`, `crit3_own_devices.txt`, `accept_*.txt` (`off.ipad_nA`) |

Criterion 3, the 6.27 V on the input gates, is beyond the nominal 6 V of the device and is inherent to the IHP
topology (no secondary protection beyond the pad's own 110 Ohm and diodes). It needs the pad drive limited to the
ring, or a stronger diode on `ana`; not changed here.

## 2. Acceptance checks

### IHP limits at 3.3 V (task item 2), 45 joint corners (5 MOS x 3 resistor x -40 / 27 / 125 C), v4 netlist

| Quantity | Limit | Worst case | Verdict | Command / output |
| --- | --- | --- | --- | --- |
| Gain (u = +-0.1 V) | 1.99 .. 2.01 | 1.997 .. 1.999 | pass | `accept.py 3.3 1.2 1.0`, `LOG/v4/accept_3v3.txt` |
| INL, u = +-0.5 V | <= 2 mV | 1.65 mV (ss, ss, 125 C) | pass | same |
| Closed-loop -3 dB bandwidth, 0.5 pF per output | >= 1 MHz | 1.87 MHz | pass | same |
| Phase margin differential, 0.5 pF | >= 60 deg | 88.5 deg (3.0 .. 5.5 V) | pass | `loopsweep.py`, `LOG/v4/loopsweep.txt` |
| Phase margin common mode, 0.5 pF | >= 55 deg | 71.3 deg (3.0 V, ff, 125 C) | pass | same |
| Integrated output noise, 10 Hz .. 10 MHz | <= 1 mV | 528 uV | pass | `accept_3v3.txt` |
| Off current (ring), disabled and slot off | <= 1 uA | 2.3 nA | pass | same |
| Enable time (vd within 1 mV) | <= 3 us | 1.10 us | pass | same |
| Output CM error (u = 0) | +-30 mV | -5.3 .. +7.6 mV | pass | same |
| Ring current, enabled | <= 135 uA | 97.4 uA | pass | same |

Also: systematic offset < 10 uV; input noise density 735 nV/rtHz at 1 kHz, 165 nV/rtHz at 100 kHz (IHP limits 1000 /
250); DC loop gain >= 60.8 dB (DM) / 61.0 dB (CM) everywhere.

### Other supplies (same suite)

| Supply, vcm / vref | Gain | INL u = +-0.5 V | Window (2 mV) | BW | Noise | Off | Enable | Output |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 3.0 V, 1.1 / 1.0 | 1.997 .. 1.999 | **4.94 mV (fails 2 mV)** | -0.41 .. +0.44 V | 1.87 MHz | 527 uV | 2.3 nA | 1.10 us | `accept_3v0.txt` |
| 5.0 V, 1.6 / 1.6 | 1.999 .. 2.000 | 0.18 mV | -0.80 .. +0.80 V | 1.88 MHz | 532 uV | 2.8 nA | 1.13 us | `accept_5v0.txt` |
| 5.5 V, 1.6 / 1.6 | 1.999 .. 2.000 | 0.20 mV | -0.80 .. +0.80 V | 1.88 MHz | 534 uV | 3.0 nA | 1.13 us | `accept_5v5.txt` |

At 3.0 V the INL limit holds over the window of criterion 1 (+-0.41 V), not over +-0.5 V. **Proposed limit change:**
at a 3.0 V ring, INL <= 2 mV over u = +-0.40 V (pad range 0.6 .. 1.4 V at vref 1.0 V).

### Corners and Monte Carlo (task item 3)

All corners and temperatures of the common rules ran (tables above). Mismatch Monte Carlo, 200 seeds, typical, 27 C
(`mc.py 200 3.3` / `3.0`, `LOG/v4/mc200_3v3.txt`, `mc200_3v0.txt`; seeds reproducible via `.options seed`):

| Supply | Offset | Gain | Output CM error |
| --- | --- | --- | --- |
| 3.3 V | sigma 7.5 mV, -23.5 .. +21.0 mV | sigma 0.0010, 1.9950 .. 2.0005 | sigma 13.8 mV, -35.2 .. +35.2 mV |
| 3.0 V | sigma 7.5 mV, -23.4 .. +20.9 mV | sigma 0.0010, 1.9942 .. 2.0000 | sigma 13.8 mV, -36.0 .. +34.2 mV |
| 3.3 V + assumed R mismatch 1 %um | sigma 6.9 mV, -17.5 .. +21.2 mV | sigma 0.0018, 1.9934 .. 2.0039 | |

IHP mismatch limits: offset +-20 mV (**exceeded by the extreme seeds**, sigma 7.5 mV; IHP had 6.2 mV), gain 1.93 ..
2.07 (pass), CM error +-60 mV (pass). The offset is dominated by the fold sinks (SX vs SY, 25 uA against a unit
transconductance of 5.5 uS); larger sinks are the lever, at area cost.

### Tracking comparison (task item 4)

`iref` following the unit resistor (0.75 V across 150 kOhm of `ppolyf_u_1k_6p0`, same corner and temperature) against
a constant 5 uA, 45 joint corners each (`track.py`, `LOG/v4/track_3v0.txt`, `track_3v3.txt`, `track_5v5.txt`):

| Quantity (3.3 V) | iref follows R | constant 5 uA |
| --- | --- | --- |
| iref | 3.88 .. 6.72 uA | 5 uA |
| gain | 1.998 | 1.997 .. 1.999 |
| INL, u = +-0.5 V | 0.24 .. 4.34 mV | 0.20 .. 1.65 mV |
| window (1 mV) | -0.35 .. +0.38 V worst | -0.46 .. +0.50 V worst |
| bandwidth | 1.82 .. 3.15 MHz | 1.87 .. 3.01 MHz |
| ring current | 74 .. 130 uA | 95 .. 97 uA |
| output CM error | -6.3 .. +8.2 mV | -5.3 .. +7.6 mV |

At 3.0 V: INL 9.3 against 4.9 mV, window -0.26 .. +0.28 against -0.36 .. +0.40 V. At 5.5 V both are fine
(INL <= 0.27 mV). **Finding:** gain and bandwidth do not care where `iref` comes from (they are set by unit matching
and the unit resistor); the window at 3.0 / 3.3 V does, and a resistor-tracking `iref` makes it worse, because the
worst corner (resistor ff, 125 C: 6.7 uA, +34 %) raises every Vgs and Vdsat while the headroom is fixed. A reference
that follows the transistors (Oguey-Aebischer, the primary) is the better match for this pad's headroom; the bandgap
fallback costs about 0.1 V of window at 3.0 / 3.3 V.

### Acceptance deck of g1-test-decks (task item 5)

Deck `gf180mcu_IOPadSingle2Diff.yaml` as merged from `migration` (last deck commit d38d53c, with the template fixes of
6b5a4d9: `cload` no longer scaled twice, default `abstol`/`gmin`). Netlist: v5 (back-annotated). The deck runs at its
own defaults vcm = vref = 1.2 V. Two runs, because the transient groups stall on `cap_nmos_06v0` (see below):

| Run | Groups | Command (from the repository root) | Result |
| --- | --- | --- | --- |
| design | all except `enable`, `tran` (17 groups) | `run_deck.py <deck> --model design -p dc_3v3_params ... track_ref_5v0_params -j 3`, 447 s | `results/design/summary.md`: 77 pass, 6 fail, 0 error (9 rows skipped = the two transient groups) |
| lincap | `enable`, `tran` | `run_deck.py <deck> --model lincap -p enable_params tran_params -j 4`, 69 s | `results/lincap/summary.md`: 9 pass |

(`results/` is `macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/results/`; exact commands in each `COMMAND.txt`,
per-condition tables in `parameters/`.) **Together: of 92 rows, 86 pass and 6 fail; no row is without a value.**

The six fails, all the input window at the fixed vcm = 1.2 V, none a circuit fault:

| Fail | Limit | Worst (corner) | Cause | Status |
| --- | --- | --- | --- | --- |
| INL, dc_3v3, over u = +-0.5 V | <= 2 mV | 43.3 mV (ss, res ss, 3.0 V, -40 C) | 3.0 V window at vcm 1.2 V is about +-0.29 V | limit changed (LIMIT_CHANGES): INL <= 2 mV over +-0.35 V at vcm ~1.12 V; holds over all joint corners (section 4). At 3.3 V the deck's INL passes |
| INL, dc_5v0, over u = +-0.758 V | <= 2 mV | 19.9 mV (ss, res ff, 5.5 V, 125 C) | u = 0.758 V drives one output to about 0.44 V at vcm 1.2 V, under the output floor (about 0.7 V) | limit question; over +-0.35 V: 0.11 / 0.13 mV (typical, 5.0 / 5.5 V); passes at vcm 1.6 V (0.2 mV over +-0.758 V); proposed: the same +-0.35 V limit as at 3.3 V |
| Input range low / high, window_3v3 | <= 0.1 V / >= 1.0 V (vref 0.5 V) | 0.186 / 0.840 V | same 3.0 V window | same limit change |
| Input range low / high, window_5v0 (proposed limits) | <= 0.152 / >= 1.515 V | 0.310 / 1.239 V | fixed vcm, window set by the output swing | replaced by +-0.35 V (coordinator) |

The common-mode phase margin fail of the first run is gone with the `cload` fix: 70.9 .. 79.2 deg (limit 55 deg),
differential 88.2 .. 89.5 deg, bandwidth 1.91 .. 2.93 MHz, all at 0.5 pF. Other numbers from `results/design/summary.md`:
gain 1.9978 .. 1.9996, PSRR >= 122.9 dB at 1 kHz, CMRR >= 117.1 dB, output noise 453 .. 474 uV (10 Hz .. 10 MHz),
off ring current <= 2.5 nA (3.3 V) / 3.1 nA (5.5 V), mismatch (30 seeds) offset -10.7 .. +17.6 mV, gain 1.9974 .. 2.0011,
CM error -36.3 .. +21.5 mV. Transient (lincap): enable time 0.96 .. 1.27 us (limit 3 us), settling to 1 % <= 328 ns
(limit 1 us), overshoot 0 %, CM deviation during the step <= 46.2 mV (limit 50 mV: the closest margin of the deck).

**Simulator limit, `cap_nmos_06v0` in transients (ngspice-47).** With the two MOS load capacitors as the PDK model, the
`enable` group did not finish in two hours (the first full run, `--model design`, was stopped by the time limit with
17 enable conditions done; `/var/tmp/deck_design2.log`, run folder `_work/design/runs/RUN_2026-12-02_03-28-21`). The
model's capacitance `A*(cvar1 + cvar2*tanh(...))` becomes a 1 F auxiliary capacitor and the step size collapses
(l2-input-pad found the same). The `lincap` model (`netlist/sim/s2d_mpdda_lincap.spice`, generated by
`scripts/sim/make_lincap.py`) replaces only those two capacitors by linear 0.2177 pF (2.177 fF/um2 x 100 um2, the
model's value above 1 V); the design and LVS keep `cap_nmos_06v0`. Simulation only.

**Extracted netlist (`pexlincap`): linear caps are not enough for `enable`.** `run_deck.py <deck> --model pexlincap
-p enable_params tran_params -j 4` (the same substitution on l2-input-pad's Magic extraction; the linear caps are named
`Clin_*` because the extraction's own `C<n>` names are taken), `results/pexlincap/summary.md`:

- `tran`: 4 of 4 rows pass: settling to 1 % 184 .. 429 ns (limit 1 us), overshoot 0 %, CM deviation <= 45.2 mV (50 mV).
- `enable`: all 5 rows Error, because 7 of 18 conditions have no value. Six abort at the enable edge with
  `Timestep too small; time = 1.0003e-06` (ss -40 C 3.0 / 5.5 V, typical -40 C 3.0 / 5.5 V, ss 27 C 3.0 / 5.5 V; one
  names `d.xdut.xpex.d2#internal`, the series node of a CDM diode of the pad); one (ff, -40 C, 5.5 V) ran 22 min of CPU
  without finishing and was stopped by hand. The 11 finished conditions give enable time 0.69 .. 1.16 us (limit 3 us)
  and the right end value (vd 0.4997 .. 0.5003 V), but output CM dips of -0.05 .. -2.1 V, and -16.9 V in one (ff, -40 C,
  3.0 V), which is not physical; the source netlist (lincap) dips at most -0.057 V.
  Per-condition values: run folder `_work/pexlincap/runs/RUN_2026-12-02_05-30-11/parameters/enable_params/run_*/`
  (not committed), table in the notes (`deck_v5/pexlincap_enable.txt`).

Recorded as an open simulator problem of the extracted netlist at the enable edge (inferred, not proven: the aborts
sit on a pad diode node, not on the load caps). Enable time is covered by the source netlist (lincap, above) and by my
own benches (section 3).

**Fault group, test-bench artifact (report-only row).** In fault 2 (ring off, DVDD held at 0 V through 1 mOhm, pad
forced to vdd by an ideal source) the deck reports 1.6 .. 3.9 kA pad current: an ideal source into the forward pad
diode, limited only by its series resistance (Vdvdd 1.752 V = 1752 A x 1 mOhm). The row has no limit; a source
resistance in the bench (1 kOhm in my own benches `crit3.py` / `crit3_own.py`, through `stress.py`) would make it meaningful. Reported to g1-test-decks.

## 3. Enable and power down

- `s2d_en`: ratioed inverter on the ring (NMOS 2u/1u on `en_3v3` against an always-on PMOS 1u/50u) makes `en_b`;
  keeper NMOS 1u/50u on `en_3v3`, gate `en_b`, on only while disabled. Enabled: `en_b` <= 6 mV at `en_3v3` = 3.0 V,
  1 to 4 uA through the PMOS load; disabled: no static current, `en_b` = ring. The keeper fights the slot's driver
  with at most 23 uA during the switch (5.5 V, ff, -40 C). Output of `scripts/sim` check printed in `RUNLOG.md`.
- Disabled or slot off: `iref` cut (NMOS TGN), `ni` pulled to DVSS (TDN), every mirror off, outputs tied to `vcm`
  (TPN/TPP, TNN/TNP). Slot off (`en_3v3` = `vcm` = `vref` = `iref` = 0): ring current <= 3.0 nA, outputs at 0 V
  within 1 uV (`accept_*.txt`, `slotoff.*`).
- No switch needs a level shifter: NMOS switches have 3.3 V gates referred to DVSS; the PMOS output ties have their
  gate on `en_3v3` and switch nodes at vcm +- 0.5 V, below 3.3 V.

## 4. Input window per supply (task item 2, last sentence)

| Ring | vcm | vref | Window u (worst case, 2 mV) | Pad range |
| --- | --- | --- | --- | --- |
| 3.0 V | 1.15 | 0.45 .. 1.0 | about -0.38 .. +0.40 V | 0.07 .. 0.85 V at vref 0.45 |
| 3.3 V | 1.15 | 0.6 .. 1.2 | -0.46 .. +0.49 V | 0.14 .. 1.10 V at vref 0.6 |
| 5.0 V | 1.15 | 0.6 .. 2.8 | -0.45 .. +0.47 V | |
| 5.5 V | 1.15 | 0.6 .. 3.2 | -0.45 .. +0.47 V | |
| 5.0 / 5.5 V | 1.6 | 1.6 | -0.80 .. +0.80 V | 0.80 .. 2.40 V |

**Coordinator's vcm 1.12 V (1.08 .. 1.15 V) with g2-slot's replica vref 0.48 .. 0.82 V**, 45 joint corners
(`LOG/vcm108scan_v4.txt`): window >= -0.37 .. +0.40 V at every supply and every combination (vcm 1.12 V: -0.39 .. +0.44
at 3.0 V, -0.40 .. +0.46 at 3.3 V); gain 1.9908 .. 1.9984; CM error -4.0 .. +17.5 mV. **Proposed limit:** INL <= 2 mV
over u = +-0.35 V at every supply (pad 0.13 .. 0.83 V at vref 0.48 V). The deck's 5 V window limits (u to 0.758 V)
assume a vcm that rises with the supply; at vcm 1.6 V the pad reaches +-0.80 V, at a fixed 1.12 V it cannot.

At a constant vcm of 1.15 V the window above 3.3 V is limited by the output swing around vcm, not by the supply
(`LOG/vrefscan_v4_vcm1p15.txt`, `vcmscan_v4_quick.txt`). vcm usable range: 1.0 .. 1.25 V at 3.0 V, 1.0 .. 1.5 V at
3.3 V, 1.0 .. 3.2 V at 5.0 V, 1.0 .. 3.6 V at 5.5 V.

## 5. Area (task: estimate against the free zone)

Drawn gate and resistor area, v4: about 3780 um2 (`DEVICES.md` section 7); must stay in the pad about 3190 um2
(units 2070, sinks 576, loads and cascodes 428, switches and enable 120); could move to the slot: bias tree 381 um2
(+3 pad pins vbp vbn vbpc vbnc instead of iref) and load capacitors 200 um2 (the slot then loads each output with
>= 0.2 pF more). Layout estimate with the first array of the layout sessions (6 units with L 6 tails: 2550 um2 drawn,
6111 um2 laid out): about 8500 um2, about 7300 um2 with tree and capacitors moved. Free zone of `gf180_cm_io__asig_in`
(g1-pad-devices `free_zone_asig_in.md`): about 7960 um2 gross in four rectangles, the largest 70 x 54.75 um; a variant
with the resistor-and-diode block moved (70 x 95 um contiguous) is in preparation. **Tight; the decision on moving the
tree is the owner's.**

## 6. Schematics

`schematic/xschem/`: sheets and symbols for `unit_r2`, `s2d_mpdda`, `s2d_mpdda_pd`, `s2d_bias_diodes`,
`s2d_bias_tree`, `s2d_en`, `s2d_pad_in`, `gf180mcu_IOPadSingle2Diff`, generated from the netlists by
`scripts/gen_xschem.py`. **Draft style** (devices in rows, nets joined by labels, not wires). Round trip:
`python3 -I scripts/check_xschem.py` netlists each sheet with xschem and compares device by device with
`netlist/source`: **8 of 8 equal** (`LOG/check_xschem.log`); the checker was shown to fail on a renamed port, a wrong
internal label and a wrong W. The PDK transistor symbols add ad/as/pd/ps, which the source netlists do not have; the
checker ignores them.

## 7. Open problems

1. Area: probably over the free zone until the owner decides on moving the bias tree (section 5).
2. Input gates at up to 6.27 V when the pad is driven above the ring (criterion 3).
3. INL at 3.0 V over +-0.5 V (4.9 mV): limit change proposed (INL <= 2 mV over +-0.35 V at every supply, with vcm fixed at 1.12 V; section 4).
4. Mismatch offset: extreme seeds slightly beyond +-20 mV.
5. Resistor mismatch: assumed, not modelled by the PDK.
6. Stale files in the macro from October 2026: `testbenches/xschem/gf180mcu_IOPadSingle2Diff_tb_dc.sch` and
   `verification/cace/` (front end with `InputEnable`, old symbol). Not updated; the acceptance deck replaces them.
7. Sheets are drafts (labels, not wires).

## 8. Rerun everything

```
cd macros/gf180mcu_IOPadSingle2Diff/scripts/sim
pip install --break-system-packages docopt-ng; export USER=root PDK_ROOT=/foss/pdks PDK=gf180mcuD
./run_all.sh <output folder>        # all outputs of LOG/v4/ (about 30 minutes on 4 cores; the last step,
                                    # vcmscan.py, takes another 20 minutes)
python3 mc.py 200 3.3               # mismatch Monte Carlo alone
cd ../.. && python3 -I scripts/gen_xschem.py && python3 -I scripts/check_xschem.py   # sheets and round trip
python3 scripts/sim/make_lincap.py                  # lincap / pexlincap netlists (after any change of s2d_mpdda.spice)
cd ../.. ; D=macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/gf180mcu_IOPadSingle2Diff.yaml
python3 scripts/acceptance/run_deck.py $D --model design -p dc_3v3_params dc_5v0_params dc_iref_params range_params \
  window_3v3_params window_5v0_params ac_params ac_mm_params noise_params pd_3v3_params pd_5v0_params mm_params \
  fault_params track_ideal_3v3_params track_ref_3v3_params track_ideal_5v0_params track_ref_5v0_params -j 3   # 8 min
python3 scripts/acceptance/run_deck.py $D --model lincap -p enable_params tran_params -j 4      # 1 min
python3 scripts/acceptance/run_deck.py $D --model pexlincap -p enable_params tran_params -j 4   # stops on one condition
```

`--model design` with `enable_params` does not finish (cap_nmos_06v0 in ngspice-47, section 2).
