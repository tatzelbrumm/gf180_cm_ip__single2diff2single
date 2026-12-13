# SUMMARY: session g2-input-pad (input pad `gf180mcu_IOPadSingle2Diff`, gf180mcuD, 6 V devices)

Repository `tatzelbrumm/gf180_cm_ip__single2diff2single`, branch `claude/g2-input-pad`. Design files in
`macros/gf180mcu_IOPadSingle2Diff/` (netlists `netlist/source/`, sheets `schematic/xschem/`, simulation scripts
`scripts/sim/`). Device table: `DEVICES.md` beside this file (v4). Tool outputs cited below: branch `sudel_buecher`,
folder `sudelbuecher/logs/migration/g2-input-pad/` (short name `LOG/`), results of the final netlist in `LOG/v4/`.

Status 2026-12-01: schematic level, verified by simulation with ngspice and the PDK models (`sm141064.ngspice`,
gf180mcuD). No layout; layout starts from `DEVICES.md`.

**2026-12-12: floor redesign (section 9)** at vcm fixed 1.12 V: window -0.65 .. +0.66 V at 3.3 .. 5.5 V (was about
-0.43 .. +0.45 V), -0.42 .. +0.45 V at 3.0 V; acceptance deck 91 of 92 pass. Sizes in `DEVICES.md` v6; the numbers in
sections 1 .. 4 are those of v4 / v5 unless section 9 says otherwise. Notes: `LOG/floor/` (final results `LOG/floor/v8/`).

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

Deck `gf180mcu_IOPadSingle2Diff.yaml` as merged from `migration` 74fedad (template fixes of 6b5a4d9: `cload` no longer
scaled twice, default `abstol`/`gmin`; iref compliance clamp; fault 2 / 3 through 1 kOhm). Netlist: v5 (back-annotated). The deck runs at its
own defaults vcm = vref = 1.2 V. Two runs, because the transient groups stall on `cap_nmos_06v0` (see below):

| Run | Groups | Command (from the repository root) | Result |
| --- | --- | --- | --- |
| design | all except `enable`, `tran` (17 groups) | `run_deck.py <deck> --model design -p dc_3v3_params ... track_ref_5v0_params -j 4`, 333 s | `results/design/summary.md`: 77 pass, 6 fail, 0 error (9 rows skipped = the two transient groups) |
| lincap | `enable`, `tran` | `run_deck.py <deck> --model lincap -p enable_params tran_params -j 4`, 84 s | `results/lincap/summary.md`: 9 pass |

(`results/` is `macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/results/`; exact commands in each `COMMAND.txt`,
per-condition tables in `parameters/`.) **Together: of 92 rows, 86 pass and 6 fail; no row is without a value.**

The six fails, all the input window at the fixed vcm = 1.2 V, none a circuit fault:

| Fail | Limit | Worst (corner) | Cause | Status |
| --- | --- | --- | --- | --- |
| INL, dc_3v3, over u = +-0.5 V | <= 2 mV | 43.3 mV (ss, res ss, 3.0 V, -40 C) | 3.0 V window at vcm 1.2 V is about +-0.29 V | limit changed (LIMIT_CHANGES): INL <= 2 mV over +-0.35 V at vcm ~1.12 V; holds over all joint corners (section 4). At 3.3 V the deck's INL passes |
| INL, dc_5v0, over u = +-0.758 V | <= 2 mV | 19.9 mV (ss, res ff, 5.5 V, 125 C) | u = 0.758 V drives one output to about 0.44 V at vcm 1.2 V, under the output floor (about 0.7 V) | limit question; over +-0.35 V: 0.11 / 0.13 mV (typical, 5.0 / 5.5 V); passes at vcm 1.6 V (0.2 mV over +-0.758 V); proposed: the same +-0.35 V limit as at 3.3 V |
| Input range low / high, window_3v3 | <= 0.1 V / >= 1.0 V (vref 0.5 V) | 0.186 / 0.840 V | same 3.0 V window | same limit change |
| Input range low / high, window_5v0 (proposed limits) | <= 0.152 / >= 1.515 V | 0.758 (template artifact, see below; otherwise 0.310) / 1.239 V | fixed vcm, window set by the output swing | replaced by +-0.35 V (coordinator) |

**Rerun after g1-test-decks' fallback fix** (migration 145d268, "a failed measure never reads as the best case"; same
three commands, design 340 s, lincap 82 s, pexlincap 151 s): counts unchanged (design 77 / 6 / 0, lincap 9, pexlincap
9); every per-condition table identical except one value: `window_5v0`, ff, 5.5 V, -40 C, Vin_min 0.000 -> 0.758 V.
That is an artifact of the new template: the error crosses 1 mV inside the first sweep step (err 1.145 mV at
u = -0.758 V, 0.964 mV at u = -0.748 V, printed by rerunning that run's `tb_range.spice` with a `print`, notes
`deck_v5/fallback/`), so the true edge is u = -0.750 V (Vin_min = 0.008 V); `meas dc ulo when err=1m fall=last to=0`
reports "out of interval" for a crossing in the first interval, and the fallback then sets the edge to the centre
(u = 0). The row fails either way. Reported to g1-test-decks: interpolate between the first two points (or start the
sweep one step lower) before falling back to the centre.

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
(l2-input-pad found the same). Rechecked after the iref clamp (`run_deck.py <deck> --model design -p enable_params
tran_params -j 4 --tag clampcheck`, stopped after 15 min, `/var/tmp/deck_design_clamp.log`, notes `deck_v5/clampcheck.txt`):
all 18 enable conditions now abort within the first nanosecond (`Timestep too small ... trouble with node "vcm#branch"`) instead of
hanging, and none of the 36 tran conditions finished (four ran 7.5 min of CPU each); `lincap` does both groups in 84 s.
So the clamp does not remove this limit on the design. The `lincap` model (`netlist/sim/s2d_mpdda_lincap.spice`, generated by
`scripts/sim/make_lincap.py`) replaces only those two capacitors by linear 0.2177 pF (2.177 fF/um2 x 100 um2, the
model's value above 1 V); the design and LVS keep `cap_nmos_06v0`. Simulation only.

**Extracted netlist (`pexlincap`): 9 of 9 pass** (`run_deck.py <deck> --model pexlincap -p enable_params tran_params
-j 4`, 147 s, `results/pexlincap/summary.md`; the same linear-cap substitution on l2-input-pad's Magic extraction, the
linear caps named `Clin_*` because the extraction's own `C<n>` names are taken). Enable time 1.06 .. 1.60 us (limit
3 us), output CM glitch -0.12 .. +0.52 V, end value 0.500 .. 0.501 V; settling to 1 % 184 .. 429 ns (1 us), overshoot
0 %, CM deviation during the step <= 45.2 mV (50 mV). Before g1-test-decks' iref compliance clamp
(`scripts/acceptance/iref_source.spice`, merged from `migration` 74fedad) 7 of the 18 enable conditions had no value
(`Timestep too small` at the enable edge) and others showed output CM dips to -16.9 V; the clamp removed both
(diagnosis: l2-input-pad `ENABLE_DIAG.md`). The earlier run is in the notes (`deck_v5/pexlincap_enable.txt`).

**Fault group.** With the pad source behind 1 kOhm (g1-test-decks, 74fedad) fault 2 (ring off, pad forced to vdd)
draws 2.5 .. 4.7 mA into the unpowered ring (before: 1.6 .. 3.9 kA from an ideal source); fault 3 (ring floating)
back-powers DVDD to 2.74 .. 5.07 V through the pad diodes at 2.7 .. 5.1 uA; both outputs stay below 1.1 uV in
faults 2 and 3 (`results/design/parameters/fault_params.md`). Report-only rows.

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

### vref range for INL <= 2 mV over +-0.35 V at vcm 1.12 V (coordinator, replica-bias limit proposal)

`cd scripts/sim; python3 vrefscan_inl.py 1.12 0.10 1.60 0.01` (669 s; INL as in the deck's `tb_dc`, MOS ss / typical
/ ff, resistors typical, ideal iref 5 uA, vref in 10 mV steps; notes `vref_inl/vrefscan_inl_vcm1p12.txt`, worst
INL in the slot's bands `vref_inl/slot_bands.txt`). Contiguous vref range with worst-corner INL <= 2 mV ("<" / ">":
the scan's end, 0.10 / 1.60 V, is still inside), and the worst INL inside the vref band the slot delivers
(g1-test-decks `pad_ref_rb`: -40 C 0.470 .. 0.548, 27 C 0.562 .. 0.655, 125 C 0.688 .. 0.803 V):

| Supply | -40 C | 27 C | 125 C | worst INL in the slot band, -40 / 27 / 125 C |
| --- | --- | --- | --- | --- |
| 3.0 V | < 0.10 .. 1.15 V | 0.12 .. 1.20 V | 0.35 .. 1.28 V | 0.87 / 0.55 / 0.73 mV |
| 3.3 V | < 0.10 .. 1.43 V | 0.12 .. 1.49 V | 0.36 .. 1.58 V | 0.27 / 0.26 / 0.63 mV |
| 5.0 V | < 0.10 .. > 1.60 V | 0.13 .. > 1.60 V | 0.37 .. > 1.60 V | 0.20 / 0.24 / 0.73 mV |
| 5.5 V | < 0.10 .. > 1.60 V | 0.13 .. > 1.60 V | 0.37 .. > 1.60 V | 0.13 / 0.19 / 0.76 mV |

The slot's bands lie well inside at every supply and temperature: the nearest edges are the lower end at 125 C
(0.35 .. 0.37 V against 0.688 V) and the upper end at 3.0 V, -40 C (1.15 V against 0.548 V).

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

`schematic/xschem/`: **drawn sheets** (wires, analog style; owner's request 2 Dec) and symbols for `unit_r2`,
`s2d_bias_diodes`, `s2d_en`, `s2d_pad_in`, `s2d_bias_tree`, `s2d_mpdda`, `s2d_mpdda_pd`, `gf180mcu_IOPadSingle2Diff`.
Layout after the IHP sheets of `tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single` (branch `claude/c5-slot7-schematics`,
2c1903e): `s2d_mpdda` and `s2d_mpdda_pd` carried over by `scripts/port_ihp_sheet.py` (same placement and wires,
gf180mcuD devices; the load caps are `cap_nmos_06v0`, the IHP dummies removed, the sink dummies MDS1 / MDS2 added;
TPN / TNN mirrored because the IHP sheet has their drain and source the other way round than its netlist), the others
drawn by `scripts/draw_xschem.py` in the same style (`unit_r2` after the IHP `unit_r2` of the output pad, the top
sheet in the arrangement of the IHP top sheet; `s2d_en`, `s2d_bias_tree`, `s2d_bias_diodes`, `s2d_pad_in` have no IHP
counterpart). The symbols of `unit_r2`, `s2d_mpdda`, `s2d_mpdda_pd` and the top cell have the IHP pin geometry.
Labels only where a wire would cross a whole signal bundle (block supplies in the top sheet, `en_b` at Xa, resistor
bodies in `s2d_pad_in`). Once edited by hand, a sheet is the source; do not rerun the generators over it.
Round trip: `python3 -I scripts/check_xschem.py` netlists each sheet with xschem and compares device by device with
`netlist/source`: **8 of 8 equal** (notes `xschem_drawn/check_xschem.log`, PNGs `xschem_drawn/<cell>.png` on
`sudel_buecher`); negative test: a renamed internal net (`n1` -> `n9` in `unit_r2`) fails with 2 differences. xschem
exits with status 10 on three correct sheets while writing complete netlists. The label-only drafts of
`scripts/gen_xschem.py` now go to `schematic/xschem_draft/` (not committed; 8 of 8 equal as well).

### Split into pad part and slot part (owner 2026-12-03, option B: input pair in the 75 um pad)

After l2-input-pad's `docs/migration/l2-input-pad/SPLIT_PROPOSAL.md` (claude/l2-input-pad d5a19fc7), merged `migration`
e14b7995 first:

| Cell = sheet | Content | Ports | Netlist / sheet |
| --- | --- | --- | --- |
| `gf180mcu_IOPadSingle2Diff` (pad part) | `Xp` (s2d_pad_in), the four signal units `XA1 XA2 XF1 XF2`, `Rsub` | `DVDD DVSS VDD VSS pad outn outp vref vbp vcm x y` | `netlist/source/gf180mcu_IOPadSingle2Diff.spice`; drawn by `scripts/draw_xschem.py` |
| `s2d_slot` (new) | rest of `s2d_mpdda` (M1 M2, sinks, cascodes, loads, CMFB diode, CLP CLN, MDS1 MDS2), the switches TPN TPP TNN TNP, `Xe` (s2d_en), `Xt` (s2d_bias_tree) | `vdd vss iref en_3v3 en_3v3_b vcm vbp x y outp outn` | `s2d_slot.spice`; sheet derived from the drawn `s2d_mpdda` by `scripts/split_sheets.py` |
| `s2d_sys` (sheet only) | `Xpad` + `Xslot`, vdd = DVDD, vss = DVSS | today's 12 deck pins | `s2d_sys.spice`; drawn by `scripts/draw_xschem.py` |

`Rsub` (VSS to DVSS) is not in the proposal's lists; it stays in the pad part, the only part with both rails.
`s2d_mpdda` / `s2d_mpdda_pd` (sheets and netlists) are unchanged and used only by the unsplit cell.
**Reversible:** the unsplit amplifier is `netlist/source/unsplit/gf180mcu_IOPadSingle2Diff.spice` and its sheet (the
owner's hand-edited top, e218eb73) `schematic/xschem_unsplit/` (README there: how to revert).
**Checks** (logs in the notes, `xschem_split/`): `python3 -I scripts/check_xschem.py`: 10 of 10 sheets equal to their
netlists (the three new ones included); `--unsplit`: the unsplit sheet equals its moved netlist;
`python3 -I scripts/check_split.py --sheet`: flattened `s2d_sys` equals the unsplit amplifier device by device, 89
devices, 59 nets, 0 mismatches, both from the source netlists and from xschem's netlist of the drawn `s2d_sys` sheet
(negative test: one device's nets reversed gives 8 mismatches). Simulation: `dc.py` at 3.3 V, typical, vcm 1.12,
vref 0.65 gives gain 1.99653, INL 0.5444 mV, CM error 2.529 mV for both `s2d_sys` and the unsplit amplifier.
**Consequences:** the simulation scripts (`scripts/sim/tb.py`, `devtable.py`) now include the unsplit netlist (same
numbers as before). The acceptance deck's `--model design` netlists `schematic/xschem/gf180mcu_IOPadSingle2Diff.sch`,
which is now the pad part: until g1-test-decks switches the DUT to `s2d_sys` (as the proposal says), do not run
`--model design`; the behavioural and extracted models (`models/`) are unaffected.

## 7. Open problems

1. Area: probably over the free zone until the owner decides on moving the bias tree (section 5).
2. Input gates at up to 6.27 V when the pad is driven above the ring (criterion 3).
3. INL at 3.0 V over +-0.5 V (4.9 mV; v8 5.8 mV at ss -40 C, the 3.0 V window is ceiling-limited at about +-0.43 V): limit change proposed (INL <= 2 mV over +-0.35 V at every supply, with vcm fixed at 1.12 V; section 4). At 3.3 .. 5.5 V v7 meets 2 mV over +-0.5 V (<= 0.52 mV).
4. Mismatch offset: extreme seeds slightly beyond +-20 mV (v4). **v8: all 200 seeds inside, -19.7 .. +14.3 mV** (section 9).
5. Resistor mismatch: assumed, not modelled by the PDK.
6. Stale files in the macro from October 2026: `testbenches/xschem/gf180mcu_IOPadSingle2Diff_tb_dc.sch` and
   `verification/cace/` (front end with `InputEnable`, old symbol). Not updated; the acceptance deck replaces them.
7. Sheets are drafts (labels, not wires). (Obsolete: the sheets are drawn, section 6.)
8. Floor redesign (section 9): layout of the resized sinks, cascodes and BN / BNK / BNC, the dummies MDS1 / MDS2 and
   the LVS netlists derived from `s2d_slot` are layout work (l2-slot); `pad_ref_rb` and `s16_core` still copy the v5
   cascode and BNC sizes.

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
  fault_params track_ideal_3v3_params track_ref_3v3_params track_ideal_5v0_params track_ref_5v0_params -j 4   # 6 min
python3 scripts/acceptance/run_deck.py $D --model lincap -p enable_params tran_params -j 4      # 1 min
python3 scripts/acceptance/run_deck.py $D --model pexlincap -p enable_params tran_params -j 4   # 2.5 min
```

`--model design` with `enable_params` does not finish (cap_nmos_06v0 in ngspice-47, section 2).

## 9. Floor redesign (owner 12 Dec: "Lower the floor"; vcm fixed at 1.12 V)

Why: at a fixed vcm of 1.12 V the window above 3.3 V was limited by the output floor (fold node + NMOS cascode CX;
`DIFF_RANGE_ANALYSIS.md`), about -0.43 .. +0.46 V. The ceiling (vdd - |Vgs| of the PMOS units - tail headroom) only
binds at 3.0 V. Final netlist **v8**; all numbers below are v8 unless marked. Notes and outputs: `LOG/floor/`
(`v8/` = the final battery, `run_v8.sh` reruns it; `v6/`, `v7/` = the intermediate steps).

**Changes** (netlists `s2d_mpdda.spice`, `s2d_slot.spice`, `s2d_pd.spice`; sheets `s2d_mpdda.sch`, `s2d_slot.sch`,
`s2d_bias_diodes.sch`; all in the slot part `s2d_slot`, nothing in the 75 um pad part):

| Device | v5 | v8 | Why |
| --- | --- | --- | --- |
| CX, CY, CXC, CYC | 10u / 2u nf 1 | 30u / 3u nf 2 | lower Vgs and Vdsat of the cascode: fold node and outputs can go lower |
| SX, SY | 30u / 6u nf 5 | 60u / 6u nf 10 | lower Vdsat of the sinks (same current) |
| SXC, SYC | 18u / 6u nf 3 | 36u / 6u nf 6 | same |
| BN | 6u / 6u nf 1 | 12.15u / 6u nf 2, drain on `bnx` | mirror ratio to the sinks; 1.25 % wide: CM trim (below) |
| BNC | 1u / 15u | 1u / 6u | lowers vbnc, the cascode gate |
| **BNK** (new) | - | 30u / 3u nf 2 (= one CX), vbn / vbnc / bnx | cascodes BN, so BN sees the sinks' drain voltage |

How the common mode was kept (variant scripts in `LOG/floor/`):
1. v6 = cascodes + sinks + BNC only (`floor_sweep.py`, `sweep1..3.txt`; doubling the sinks without BN broke the
   currents, so BN scales with them). The lower vbnc puts the sinks at a lower Vds than BN, and the output CM moved
   by about +11 mV at every corner (3.3 V: typical 2.5 -> 10.8 mV, sf -40 C 16.4 -> 28.1 mV against +-30 mV;
   `cm_sweep1.txt`: BNC alone +39 mV, cascodes and sinks alone -1 .. -3 mV).
2. v7 = v6 + BNK (`lvc_test.txt`): BN and the sinks now both at Vds 0.29 V (devtable); BNK as one CX gives -14.2 ..
   -0.6 mV (density-matched 6u / 3u over-corrects to -52 mV, CX carries 5 uA, not the sink's 25 uA). BNC L 5 um on top
   (+0.02 V window) rejected: gain 1.9914 at 3.0 V, ss -40 C. The full deck on v7 (`v7/deck_lincap.log`) then failed
   Vcm_dev (CM deviation during the step, no load, measured against vcm, so including the static error): 56.1 mV
   against 50 mV at 3.0 V, ss, vcm = vref = 1.2 V.
3. v8 = v7 + BN 12.15u (`trim_test.txt`): the systematic CM error is about 8 mV per 1 % sink current; +1.25 % centres
   it (vcm 1.12 V: -3.5 .. +10.7 mV over six corners; vcm 1.2 V, 3.0 V, ss: -11 mV instead of -24 mV). BN's fingers
   are 6.075 um against 6 um in the sinks: a deliberate ratio, keep it in layout.

**Window** (2 mV, worst over 15 MOS x temperature corners, vcm 1.12 V; `rangecheck_v6.py`, output
`v8/window_vcm1p12.txt`; "v5" = variant v0 of `sweep1.txt`, vref 0.65 V):

| Ring | v5 | v8, vref 0.47 / 0.65 / 0.81 V | lower output at the limiting corner |
| --- | --- | --- | --- |
| 3.0 V | -0.415 .. +0.445 V | -0.42 .. +0.45 / +0.45 / +0.46 V | ss -40 C, outputs 0.65 .. 1.57 V (the upper one at the ceiling) |
| 3.3 V | -0.430 .. +0.455 V | -0.65 .. +0.67 / +0.66 / +0.66 V | ss 125 C, 0.45 .. 0.48 V (v5: about 0.66 V) |
| 5.0 V | -0.420 .. +0.445 V | -0.64 .. +0.66 / -0.65 .. +0.66 / -0.65 .. +0.66 V | ss 125 C, 0.46 .. 0.49 V |
| 5.5 V | | -0.65 .. +0.66 / +0.65 / -0.64 .. +0.65 V | ss 125 C, 0.46 .. 0.49 V |

No corner fails. (The `limit` column of that file still uses the v4 floor of 0.75 V and says `out-floor` everywhere;
read the output voltages instead.) The lowest pad voltage is now vref - 0.65 V, i.e. -0.18 V (below DVSS) at vref 0.47 V.

**Acceptance** (`accept.py <vdd> 1.12 0.65`, 45 joint corners each, `v8/accept_*.txt`):

| | 3.0 V | 3.3 V | 5.0 V | 5.5 V | limit |
| --- | --- | --- | --- | --- | --- |
| gain | 1.992 .. 1.997 | 1.995 .. 1.997 | 1.996 .. 1.997 | 1.995 .. 1.997 | 1.99 .. 2.01 |
| INL over +-0.5 V | <= 5.78 mV | <= 0.52 mV | <= 0.42 mV | <= 0.31 mV | 2 mV over +-0.35 V (deck) |
| CM error (u = 0) | -4.0 .. +11.8 mV | -3.4 .. +12.6 mV | -1.5 .. +16.5 mV | -0.6 .. +19.6 mV | +-30 mV |
| window 2 mV | -0.420 .. +0.450 | -0.650 .. +0.665 | -0.650 .. +0.660 | -0.650 .. +0.655 | |
| ring current | <= 96.7 uA | <= 97.6 uA | <= 103.9 uA | <= 107.0 uA | 135 uA (3.3 V) |
| -3 dB bandwidth | >= 1.34 MHz | >= 1.34 MHz | >= 1.35 MHz | >= 1.35 MHz | 1 MHz |
| enable time | <= 1.61 us | <= 1.63 us | <= 1.67 us | <= 1.67 us | 3 us |
| off: ring / pad current | <= 2.7 / 5.4 nA | <= 2.8 / 5.3 nA | <= 3.2 / 5.2 nA | <= 3.5 / 5.1 nA | 1000 / +-100 nA |

INL over +-0.5 V at 3.0 V is beyond the 3.0 V window (+-0.42 .. 0.45 V); over the deck's +-0.35 V see the deck below.

**Loop** (`loopsweep.py 3.0,3.3,5.0,5.5 0.001p,0.5p,2p`, `v8/loopsweep.txt`): differential PM >= 86.0 deg, common-mode
PM >= 58.2 deg with no external load (v4: 45.4 deg), >= 74.0 deg at 0.5 pF; loop DC gain >= 56.6 dB (v5: 60.5 dB; the
sinks run at a lower Vds); crossover 1.34 .. 2.11 MHz at 0.5 pF, as v5 (1.38 .. 2.18 MHz).

**Mismatch Monte Carlo** (200 seeds, typical, 27 C, `mc.py 200 3.3` / `3.0`, vcm 1.2 V, vref 1.0 V as before;
`v8/mc200_3v3.txt`, `mc200_3v0.txt`):

| Supply | Offset | Gain | Output CM error |
| --- | --- | --- | --- |
| 3.3 V | sigma 6.8 mV, -19.7 .. +14.3 mV | 1.9956 .. 2.0005 | mean +0.7, sigma 13.7 mV, -37.7 .. +41.2 mV |
| 3.0 V | sigma 6.8 mV, -19.6 .. +14.2 mV | 1.9949 .. 1.9998 | mean -0.4, sigma 13.7 mV, -38.6 .. +40.0 mV |

The doubled sinks (the lever named in section 2) bring every seed inside the IHP offset limit +-20 mV (v4: sigma 7.5
mV, -23.5 .. +21.0 mV). CM error inside +-60 mV.

**vref range for INL <= 2 mV over +-0.35 V at vcm 1.12 V** (`vrefscan_inl.py 1.12 0.10 1.60 0.02`,
`v8/vrefscan_inl_vcm1p12.txt`; as section 4, step 20 mV): lower end at 125 C now 0.14 V at every supply (v5: 0.35 ..
0.37 V), at -40 / 27 C below the scan's 0.10 V; upper end unchanged (3.0 V: 1.14 / 1.20 / 1.26 V, 3.3 V: 1.42 / 1.48 /
1.56 V at -40 / 27 / 125 C, 5.0 and 5.5 V beyond 1.60 V). The slot's vref bands (0.47 .. 0.80 V) sit in the middle.

**Device voltages** (`stress.py 5.5`, `crit3_own.py`; `v8/stress_5v5.txt`, `crit3_own_devices.txt`): no FET above
5.50 V, as v4; criterion 3 unchanged (the pad side is not touched).

**Acceptance deck** (g1-test-decks' deck, `run_deck.py <deck> --model lincap -p <all 19 groups> -j 4`, 262 s;
`v8/deck_lincap.log`, `verification/acceptance/results/lincap/`): **91 pass, 1 fail.** The `lincap` model is the
source netlist with linear load capacitors, now on the unsplit amplifier (the models `lincap`, `src`, `srclin` had
included the pad part since the split; fixed). The one fail: INL over +-0.35 V, 4.31 mV at 3.0 V, ss, -40 C, in
`dc_3v3_params`, which runs at the deck's default v_ref = 1.2 V; at 3.0 V / -40 C the INL band ends at vref 1.14 V
(input-pair ceiling, as in v5: 1.15 V), and the slot delivers 0.47 .. 0.80 V. Not a floor problem; the condition is the
deck's (g1-test-decks). Transient cases at 3.0 V, no load (`--cases LOG/floor/tranop_cases.yaml --tag tranop`,
`v8/deck_tranop.log`, `results/lincap_tranop/`): Vcm_dev 28.9 .. 38.0 mV at vcm 1.12 / vref 0.65 V, 37.4 .. 46.4 mV at
the deck's vcm = vref = 1.2 V (limit 50 mV; v7: up to 56.1 mV).

**Checks:** `check_xschem.py` 10 of 10 sheets equal to their netlists, `--unsplit` 1 of 1, `check_split.py --sheet`
90 devices (v5: 89, + BNK), 60 nets, 0 mismatches. Sheet picture `LOG/floor/bias_diodes_bnk.png`.

**For other sessions:**
- **l2-slot (layout of `s2d_slot`):** resized sinks (32 fingers 6u x 6u in SX / SY / SXC / SYC, was 16), BN 2 fingers
  of 6.075u x 6u (a deliberate 1.25 % ratio), five identical cascodes 30u / 3u nf 2 (CX, CY, CXC, CYC, BNK), BNC
  1u / 6u, new net `bnx`; the dummies MDS1 / MDS2 model the v5 sink array and must be re-derived;
  `netlist/lvs/s2d_slot_lvs.spice` and the pad75 LVS netlist need regenerating. Drawn gate area of `s2d_slot` about
  +970 um2 (`DEVICES.md` section 7).
- **g2-slot (`pad_ref_rb`) and `s16_core`:** they copy CX 10u / 2u and BNC 1u / 15u of v5. vcm 1.12 V stays right for
  the new window (it is now symmetric about vcm at 3.3 .. 5.5 V); whether the replicas should follow is theirs.
- **g1-test-decks:** `--model design` still netlists the pad-part sheet (section 6; `run_deck.py --design-top s2d_sys`
  is the switch); `dc_3v3_params` and `tran_params` run at the default v_ref 1.2 V (tran also at v_cm 1.2 V), outside
  the slot's band.
