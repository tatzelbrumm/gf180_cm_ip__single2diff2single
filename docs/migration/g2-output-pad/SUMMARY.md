# SUMMARY: g2-output-pad (differential-to-single-ended output pad in 6 V devices)

Session `g2-output-pad` of the gf180mcuD migration, task `docs/launch/G2_output_pad_TASK.md` on `migration`. Design on
branch `claude/g2-output-pad` of `tatzelbrumm/gf180_cm_ip__single2diff2single`, folder
`macros/gf180mcu_IOPadDiff2Single/`; notes and run log on `sudel_buecher`,
`sudelbuecher/logs/migration/g2-output-pad/RUNLOG.md`. Status 2026-12-01 evening, schematic level.

**Departure from the shared unit cell: none.** `unit_r2` is as the common rules give it (PMOS pair `pfet_06v0` 20/1 nf 2,
split tails, 150 kOhm `ppolyf_u_1k_6p0`), tails 20/4 nf 2 (L 4 um, coordinator decision of 2026-12-01).

## Assumptions (made to keep moving; each can change)

1. **vref = input common mode = 1.12 V** (the slot's vcm, coordinator, held within 1.08 .. 1.15 V). My earlier runs
   (corners, loads, drive, Monte Carlo, tracking) used vref 1.0 V; the window check shows both inside the window at
   every supply (section "vref window").
2. **Enable:** the PMOS disable switches need a ring-level enable `en_hv`; it comes from the **level shifter** the layout
   drew (l2-output-pad back-annotation item 1): two glue `std_inv_2` on VDD, then the circuit of glue `level_shift_5v`
   on the ring in 6 V devices (XI1, XI2, XM1 .. XM10; no static current; m1.py unchanged), its inputs swapped so that
   the state it powers up in with VDD off means disabled (POWERUP_LS.md; a VDD loss while enabled still latches the pad
   on, keeper held). The shifter's output is en_b; XIEP / XIEN (8 / 4 um) make en_hv. Its complement `en_b` is made in
   the pad (inverter on the ring). The pad is disabled when `en_3v3` is low or floating (weak pull-down), whatever
   `en_3v3_b` does (slot interface of g2-slot); the pin `en_3v3_b` stays and is not connected inside. The analog
   switches themselves are real 6 V MOS devices (as in the IHP pad), not glue cells.
3. **Reference current** in the simulations: 5 uA from a 3.3 V slot supply with a compliance limit ("ideal"), or
   0.75 V across a 150 kOhm `ppolyf_u_1k_6p0` of the same corner and temperature ("track"), standing in for the slot's
   reference until g2-slot delivers it.
4. **Output stage = the pad cell** `gf180_cm_io__asig_out` (g1-pad-devices), with the replica legs the layout chose
   (NMOS leg 1, PMOS leg 2); all gate stubs of the driven fingers on `a` / `b`; all 8 NMOS and 10 PMOS output fingers
   are driven (none left as a pure clamp): the class-AB control is sized for the 3 : 1 and 5 : 1 replica ratios and the
   largest output stage gives the short-circuit current with margin. `_dss` models per finger (g1-devices recommends
   them; saturation verified there).
5. **Mismatch:** MOS mismatch of the PDK only; the PDK has no mismatch model for `ppolyf_u_1k_6p0`.
6. **"Ring unpowered"**: two cases, DVDD held at 0 V (ring off, low impedance) and DVDD floating (1 MOhm to ground).
7. Resistor corners are applied jointly with MOS corners (5 x 3) where the group says so; the vref window, drive,
   PSRR and stress groups use typical resistors.

## Design (what changed from the IHP pad)

- Topology kept: MP-DDA front end from four `unit_r2`, folded cascode, cascoded PMOS mirror, floating class-AB control
  ABP / ABN with its copy FPL / FNL, Miller capacitors behind 2 kOhm stages, translinear replica stacks RP2 on RP1, RN2
  on RN1 (10 uA each), power-down switches, bias tree from one sourced reference current.
- **New: NMOS cascodes NCA / NCL** on the drains of ABN / FNL (gate `vcn2`, three stacked NMOS diodes at 2 uA, about
  3.3 V, saturating near DVDD at a low ring), and **ABP / FPL / RP2 in n-wells on their sources**. Without them the
  DC loop gain changed sign above DVDD 4.8 V: NMOS impact ionization of ABN (Vds 3.7 V at 5.5 V) is a negative
  conductance on the high-impedance node `a` / `b`, larger than the cascodes' output conductance. Confirmed with a
  diagnostic model copy with `alpha0 = alpha1 = 0` (RUNLOG). Longer L does not help (BSIM4 `alpha1` term).
- Class-AB quiescent current set by RP2 / RN2 narrower than ABP / ABN (6.5 / 8 and 3.25 / 4 um), so the 5 : 1 and 3 : 1
  replica legs give I_Q about 200 uA with 10 uA stacks.
- Miller capacitors `cap_nmos_06v0_b` 20 x 20 um (accumulation, n-well terminals free); feedback tap `vfb` = the pad's
  protected node `ana`.
- **New (2026-12-02): enable sequencing `en_delay` (XED).** A starved inverter on the tree's `vbp` (2 / 4 um PMOS,
  about 0.5 uA) charges a 10 x 10 um nfet gate capacitor; two inverters square it into `en_hvd` / `en_bd`. The
  output-gate clamps SA / SB **and** the class-AB clamps SABP / SABN are released on the delayed enable, after the
  bias tree has settled; disable acts at once. Without it the pad dipped by up to 450 mV on enable (b rose before a
  fell while the tree settled); releasing SA / SB alone made it jump by 1.8 V (ABN bridges `a` to the clamped `b`).
- **New: XTDI** pulls `iref` to DVSS when disabled, so a slot leg that is still on has a path (the deck's ideal
  5 uA drove the open node to 73 kV).
- Both are listed for the layout in `docs/migration/g2-output-pad/BACKANNOTATION.md`.
- Sizes: `docs/migration/g2-output-pad/DEVICES.md` (generated). Area: about 12900 um2 against about 7960 um2 free;
  decision basis in `docs/migration/g2-output-pad/AREA_OPTIONS.md`.

## The three first criteria

Numbers from `verification/sim/results/` (CSV per group, `scripts/accept.py <group>`; tables below generated by
`scripts/summarize.py`). [V] simulated, [I] inferred.

| criterion | result | source |
|---|---|---|
| **1. Headroom at 3.0 V** | Works at DVDD 3.0 V at every corner: gain 0.4963 .. 0.5000, INL <= 1.22 mV over +-1 V, I_Q 191 .. 205 uA, PM >= 68.7 deg, BW >= 1.41 MHz (vref 1.0 V) [V]. Binding limit: the PMOS input pairs. vref window at 3.0 V **0.6 .. 1.1 V** (INL <= 10 mV, all tested corners); vcm 1.08 V INL <= 3.1 mV, 1.15 V INL 10.6 mV at ss / res ss / -40 C [V]. Linear output range at 3.0 V and vref 1.0 V: pad 0.31 .. 1.69 V (every corner) [V]; IHP reached +-0.6 V at 3.0 V, this pad -0.69 .. +0.69 V around vref 1.0 V. Fold sinks at Vds 0.42 V vs Vdsat 0.28 V (tt 3.0 V). | corners.csv, vref.csv, vcm_3v0*.csv, drive.csv |
| **2. Device voltages at 5.5 V** | No device sees more than **5.50 V** on any terminal pair (Vgs, Vds, Vgd), enabled (vd -3 .. +3 V, tt / ff / ss, -40 / 125 C) and disabled (pad open, at 0 V, at 5.5 V) [V]. The 6 V devices at minimum length that see the full supply are the pad's own output fingers (L 0.7 / 0.8, the pad library's choice), the enable inverter XIEP / XIEN (L 0.7, gate swing = DVDD; lengthen to 1 um if the rule "no minimum length at full supply" is read strictly) and the switches SA / SB (gate-drain up to 5.5 V when disabled). | devvolt_5v5_enabled.csv, devvolt_5v5_disabled.csv |
| **3. Pad driven from outside / ring unpowered** | Enabled, pad forced: 27 .. 63 mA (3.3 V) and 70 .. 137 mA (5.5 V) out of / into the pad between the rails (the driver fights the source; short-circuit current). Beyond the rails the output fingers' drain diodes and the resistor-block diodes conduct: 46 .. 380 mA at 1 V outside the rails, the internal node `ana` stays within -0.93 V .. DVDD + 0.9 V. Disabled, pad inside the rails: leakage <= 19 nA. Ring at 0 V: the pad clamps at about 0.6 V above ground (72 .. 334 mA at 1 V; the diode models are unbounded beyond). Ring floating: the pad back-powers DVDD to pad - 0.5 V with uA (1 MOhm ring load); the pad stays disabled (`en_3v3` low). No gate oxide sees more than the pad voltage [I]. | stress.csv, off.csv, float.csv |

## Acceptance against the task (schematic level)

| # | check | limit | result | verdict | source |
|---|---|---|---|---|---|
| 1 | three first criteria | table | above | reported | above |
| 1 | pad driven to 0 V / to the supply, short-circuit current | report, >= 20 mA | source 22.0 .. 158.7 mA, sink 25.1 .. 136.8 mA over 3.0 .. 5.5 V | pass | drive.csv |
| 2 | gain at 3.3 V | 0.49 .. 0.51 | 0.4963 .. 0.5000 (45 joint corners) | pass | corners.csv |
| 2 | INL over +-1 V at 3.3 V | <= 10 mV | <= 1.17 mV | pass | corners.csv |
| 2 | bandwidth | >= 1 MHz | >= 1.41 MHz (100 pF, every corner and supply) | pass | corners.csv |
| 2 | phase margin at 100 pF | >= 60 deg | 68.7 .. 82.3 deg (corners, all supplies); 73.7 .. 78.8 deg (loads group, 3.3 V) | pass | corners.csv, loads.csv |
| 2 | phase margin at 10 / 300 pF / 1 nF | stated | 85.3 .. 87.5 / 55.9 .. 63.6 / 34.1 .. 40.5 deg (peaking up to 0.7 / 4.7 dB) | reported (1 nF weak) | loads.csv |
| 2 | quiescent current of the output stage | 150 .. 300 uA | 197 .. 212 uA at 3.3 V; 191 .. 249 uA over 3.0 .. 5.5 V | pass | corners.csv |
| 2 | ring current at 3.3 V | <= 400 uA | 293 .. 310 uA (reference current not included) | pass | corners.csv |
| 2 | short-circuit current | >= 20 mA | >= 27.6 mA at 3.3 V, >= 22.0 mA at 3.0 V | pass | drive.csv |
| 2 | off leakage | report | pad <= 19 nA, ring <= 3 nA | reported | off.csv |
| 2 | output range at 3.0 / 3.3 / 5.0 / 5.5 V | state | linear (vref 1.0 V): 0.31 .. 1.69 / 0.05 .. 2.01 / 0.03 .. 2.05 / 0.03 .. 2.09 V; full overdrive into 1 kOhm: 0.03 .. 2.90 / 0.03 .. 3.20 / 0.02 .. 2.36 / 0.02 .. 2.86 V (at 5 V the high end is limited by the input common mode at vref 1.0 V; with vref = DVDD / 2 the linear range is 1.55 .. 3.53 V at 5.0 V) | reported | drive.csv |
| 3 | all corners and temperatures | | 180 joint runs, 0 errors | done | corners.csv |
| 3 | mismatch Monte Carlo | gain, offset, I_Q | 60 + 60 runs: gain sigma 0.0003, **offset sigma 8.0 .. 8.2 mV** (IHP about 5), I_Q sigma 15 uA | reported | mc.csv |
| 4 | tracking comparison, three references | report | at 3.3 V over 45 joint corners: **slot OA reference (oa_core_pd + bias_dist_pd) I_Q 169 .. 252 uA, ring 252 .. 367 uA**; resistor stand-in 146 .. 302 / 219 .. 434 uA; ideal 5 uA 197 .. 212 / 293 .. 310 uA. Gain / BW the same with all three | **pass with the OA reference**; the stand-in exceeds at extreme corners (open problem 3) | track_oa.csv, track.csv |
| 5 | g1-test-decks deck | its limits | see "Acceptance deck" below: 113 / 114 rows pass; **mm Vos_out fails** (max 21.3 mV, limit 20 mV; known deviation, owner 3 Dec, open problem 2) since the level shifter went in: 30 mismatch samples, sigma 8.6 mV; the circuit's offset spread (sigma 8.2 mV over 120 runs, mc.csv, open problem 2) puts +-20 mV at about 2.4 sigma, so 30 samples pass or fail by chance | **fail** (1 row) | verification/acceptance/results/design/summary.md |
| - | enable transient (deck) | t_on <= 5 us, glitch within +-400 mV | t_on 1.04 .. 1.40 us, glitch -255 .. +150 mV with en_delay (was -450 mV without) | pass | results/linc_dly |
| - | Miller capacitance over the output swing | state | CMA 0.71 .. 0.86 pF; CMB 0.17 .. 0.85 pF (drops when the pad falls below `b` ~ 0.8 V); PM at 100 pF stays >= 77 deg over the swing (tt) | reported | cmiller.json |
| - | known weak points | numbers | 3.0 V range: above; 1 nF: PM 34 .. 41 deg; **PSRR at 100 kHz 24.7 .. 25.5 dB** (IHP 31 dB), 61 .. 65.5 dB at 1 kHz | reported | loads.csv, psrr.csv |
| - | sheets = source netlists | 0 mismatches | xschem netlist of every sheet compared device by device: MISMATCHES 0 | pass | `scripts/check_sheets.py` |

## Open problems

1. **Area:** about 12900 um2 against about 7960 um2 free (DEVICES.md, AREA_OPTIONS.md); owner decision pending.
2. **Offset: known deviation, owner 3 Dec; see docs/migration/coordinator/LIMIT_CHANGES.md (f34e774f).** Mismatch sigma
   8 mV at the output (the PMOS pairs 20/1 in 6 V oxide); the 30-sample deck row (mm Vos_out, limit +-20 mV, kept) passes
   or fails by the draw. No circuit or layout change.
3. **Tracking (resolved with the slot's reference):** with the slot's OA reference the I_Q and ring limits hold at
   every joint corner (169 .. 252 uA, ring <= 367 uA at 3.3 V; `track_oa.csv`). What follows is the stand-in case.
   With iref following the unit resistor, I_Q spreads 139 .. 302 uA (outside 150 .. 300 uA in 10 of 90
   joint cases: 139 .. 149 uA at res ss / -40 C, 302 uA at res ff / 125 C), with 5 uA ideal 191 .. 212 uA. The output stage's I_Q scales with iref; gain, BW and PM do not depend on
   it noticeably. The design principle (reference tracks the pad) holds for the loop, not for I_Q.
   **Ring current too:** with the tracking reference the ring current at 3.3 V is 219 .. 434 uA (limit 400 uA), with
   5 uA 293 .. 310 uA; the class-AB floor stays >= 53 uA (limit 30 uA) (`track.csv`, columns idd, imin_out).
   Two ways out, for the owner (recorded open in `docs/migration/coordinator/LIMIT_CHANGES.md`):
   - **(a) Widen the limits to the tracking spread:** I_Q 135 .. 310 uA and ring current <= 440 uA at 3.3 V
     (proposal). No circuit or area change; first criteria unchanged (short-circuit current and swing are set by the
     output fingers, not by I_Q; at I_Q 139 uA the class-AB floor is still 53 uA). Cost: up to 34 uA more ring current
     at the hot / ff / low-resistance corner.
   - **(b) Make I_Q follow a ratio of device parameters instead of iref's absolute value:** I_Q = (replica ratio) x
     (stack current), and the stack currents (NABP / PABN, 10 uA each) are mirrored from iref. Feeding the two stacks
     from a current set by the 6 V devices themselves (a beta-multiplier or specific-current cell of the
     Oguey-Aebischer kind inside the pad, no resistor) would make I_Q follow mobility and the device ratios only, as the
     gain / BW / PM already do. Schematic change: one small core (about 6 to 8 transistors, 300 .. 600 um2 [I], start-up
     included) replacing NABP / PABN's gate line; no new pin. Effect on the first criteria: none expected at 3.0 V if
     the core needs <= 2 V of headroom [I]; it adds one more circuit that must start and power down with `en_hv` / `en_b`.
     Not designed or simulated (coordinator: do not change the circuit for it now). The expected spread of such a
     core is mobility x U_T^2 (IHP OA core: 145 .. 276 uA I_Q over -40 .. 125 C, i.e. not narrower over temperature
     than the resistor case) [I]: (b) narrows the corner spread but not the temperature spread, so (a) is the
     realistic choice.
4. **PSRR at 100 kHz** about 25 dB (the loop gain at 100 kHz); Miller compensation ties `a` / `b` to the pad, so DVDD
   noise reaches the output stage. A cascode (Ahuja) compensation would help; not attempted.
5. **1 nF load:** PM 34 .. 41 deg, peaking up to 4.7 dB; larger Miller capacitors trade bandwidth (25 x 25 um: PM 48 deg
   at 1 nF, BW 1.19 MHz at 100 pF, earlier sizing).
6. **CMB** loses capacitance at low output levels: an antiparallel pair (half each way, as g1-devices measured) would
   keep it within a few per cent; not applied.
7. **Level shifter:** taken from the layout (item 1, 2026-12-02); the 2 kOhm resistor bodies are on DVSS (item 2).
8. **vref upper end at 3.0 V / -40 C** is 1.1 .. 1.15 V; the slot's 1.15 V edge is marginal (INL 10.6 mV).
9. **Layout integration:** the whole amplifier is going into the 155 um wide pad (session l2-output-pad); its
   back-annotation (`docs/migration/l2-output-pad/BACKANNOTATION.md` on claude/l2-output-pad) items 1 and 2 are in the
   schematic (2026-12-02); the other items need no schematic change. The area numbers of DEVICES.md / AREA_OPTIONS.md refer to the 75 um pad.
10. **Simulator limit:** the PDK's `cap_nmos_06v0_b` (an expression capacitor) stalls ngspice 47 in every transient
   of the deck ("timestep too small"); the transient parameters (enable, tran, thd) run on the model `linc` with
   linear Miller caps of the MOS caps' value at vd = 0 (`verification/acceptance/make_model_linc.py`,
   `verification/acceptance/results/README.md`). DC, AC and noise run with the MOS caps. The transient behaviour
   with the real voltage-dependent caps is therefore not simulated; the C variation over swing is stated
   (cmiller.json).
11. **Deck templates changed** (in this pad's copy, `verification/acceptance/templates/src/`): probe multipliers for
   the output fingers, tracking AC before its DC sweeps and sweeps outward from 0, drive sweeps outward from 0,
   abstol 1e-12 / rshunt 1e12 in drive / pd / fault, itl1 / itl2 500 in drive (the shorted-pad sink sweep at -40 C
   took over 25 min per run in gmin stepping; now seconds). No limit changed. Reason for each in the template comments;
   g1-test-decks to take them over for the other decks if it agrees.
12. **Sheets** (`schematic/xschem/`, PNGs in `schematic/png/`): drawn in analog style after the IHP output pad's sheets
   (`scripts/draw_sheets.py`, wires, same block structure and placement; 0 mismatches device by device and pin by pin,
   `scripts/check_sheets.py`). The label-only drafts of `gen_sheets.py` are in `schematic/xschem_draft/`. The October
   03v3 CACE templates in `verification/cace/` place the old symbol and are superseded.

## Rerun everything

```sh
cd macros/gf180mcu_IOPadDiff2Single/scripts      # gf180mcuD at $PDK_ROOT/gf180mcuD (/foss/pdks), ngspice 47
export PDK_ROOT=/foss/pdks PDK=gf180mcuD
python3 m1.py                                    # typical checks at 3.0 / 3.3 / 5.0 / 5.5 V
for g in corners loads off stress float psrr vref mc drive track; do python3 accept.py $g -j 4; done
python3 cmiller.py; python3 summarize.py         # results/summary.md
python3 gen_devices_md.py                        # docs/migration/g2-output-pad/DEVICES.md
python3 draw_sheets.py && python3 check_sheets.py && python3 render_sheets.py   # IHP sheets: git show of claude/c4-replica-bias to $IHP_SHEETS
python3 gen_sheets.py && python3 gen_tb.py                 # drafts (xschem_draft) and testbenches
cd ../verification/acceptance && python3 make_model_linc.py && cd ../../../..
D=macros/gf180mcu_IOPadDiff2Single/verification/acceptance/gf180mcu_IOPadDiff2Single.yaml
R="python3 scripts/acceptance/run_deck.py $D -j 2"
$R --model design --tag p1b -p dc_3v3_params dc_3v0_params dc_5v0_params dc_iref_params range_params mm_params
$R --model design --tag p1  -p ac_params ac_load_params ac_1nF_params   # (p1 also ran the DC groups, superseded by p1b)
$R --model linc   --tag p2l -p tran_params thd_params
$R --model design --tag p2  -p noise_params
$R --model design --tag p2c -p drive_3v3_params drive_5v0_params
$R --model design --tag p2d -p pd_3v3_params pd_5v0_params
$R --model linc   --tag dly -p enable_3v3_params enable_5v0_params
$R --model design --tag p3b -p fault_params
$R --model design --tag p3  -p track_ideal_3v3_params track_ref_3v3_params
$R --model design --tag p4  -p track_ideal_5v0_params track_ref_5v0_params
python3 macros/gf180mcu_IOPadDiff2Single/verification/acceptance/combine_summary.py   # results/design/summary.md
```
Each deck part fits in a 2-hour background job. Run times on 4 cores:
corners about 20 min, vref about 40 min, track about 30 min (background commands are stopped
after 30 min unless given a longer timeout).

## Acceptance deck (g1-test-decks), `--model design`

Combined CACE summary: `macros/gf180mcu_IOPadDiff2Single/verification/acceptance/results/design/summary.md`
(written by `verification/acceptance/combine_summary.py` from the deck parts; folders and their use in
`verification/acceptance/results/README.md`). **114 rows, 1 Fail (mm Vos_out, below), 0 Error**, rerun after merging migration (shared templates of g1-test-decks: iref compliance clamp,
faults 2 / 3 through 1 kOhm, default abstol / gmin). vref = vicm = vterm 1.12 V at 3.x V, except drive_3v3 at 1.65 V and
drive_5v0 at 2.5 V. Rows changed against the run before the merge: `results/README.md`.

How to read it:
- The deck probes ONE output finger; the conditions probe_kp = 10 / probe_kn = 6 scale IqP / IqN / Imin to the whole
  output stage (deck change, open problem 11).
- Transient groups (tran, thd, enable) run on the model `linc`: the design with CMA / CMB as linear 0.853 / 0.770 pF,
  because ngspice 47 stalls on cap_nmos_06v0_b in transients (open problem 10). DC, AC, noise, drive, pd, fault and
  tracking run on the design with the MOS caps.
- Several deck templates were changed in this pad's copy to remove spurious operating points and solver stalls (open
  problem 11). No limit was changed.

| group (folder) | result, worst case over the group's corners |
|---|---|
| dc_3v3 / 3v0 / 5v0 (design_p1b) | gain >= 0.4952, offset <= 1.78 mV, INL <= 2.56 mV (7.48 mV at 3.0 V, report), IqP / IqN 191 .. 251 uA, floor >= 75 uA, ring <= 311 uA (353 uA at 5 V) |
| dc_iref, range (design_p1b) | IqP 140 .. 314 uA over iref (120 .. 350); vref sweep: report |
| mm (design_p1b) | **offset -13.0 .. 21.3 mV: FAIL** (+-20 mV), 30 samples, mean -0.4 mV, sigma 8.6 mV; gain 0.4996 .. 0.5005, IqP 182 .. 229 uA. With the level shifter's devices added, every sample draws different mismatch numbers; the spread itself is the circuit's (sigma 8.2 mV, 120 runs, `verification/sim/results/mc.csv`, extremes -21.1 / +24.2 mV), so +-20 mV at about 2.4 sigma is decided by the draw |
| ac, ac_load (design_p1) | BW >= 1.50 MHz, PM >= 70.5 deg (>= 41.9 deg at 10 .. 300 pF, stated), peaking <= 2.9 dB, PSRR >= 65.8 dB at 1 kHz / >= 29.3 dB at 100 kHz, CMRR >= 88.9 dB, Zout <= 9.4 / 203 Ohm |
| ac_1nF (design_p1) | report: BW 1.38 .. 1.66 MHz, peaking 3.6 .. 6.6 dB, PM 27 .. 39 deg |
| tran, thd (linc_p2l) | SR >= 1.73 V/us, overshoot <= 9.9 %, settling <= 0.78 us, THD <= -69.4 dB |
| noise (design_p2) | 672 nV/rtHz at 1 kHz, 150 at 100 kHz, 234 uV integrated |
| drive_3v3 (design_p2c) | at vref = vterm 1.65 V: 0.654 .. 0.783 V (limit 0.9 V) to 3.23 .. 3.28 V into 1 kOhm; short circuit >= 25.0 mA source / >= 27.7 mA sink. The low end is set by the input pairs (vinn near DVDD at vd = -vdbig), not the output stage [inferred] |
| drive_5v0 (design_p2c) | high >= 4.93 V; low 1.28 .. 1.35 V against the PROPOSED 1.364 V (15 mV margin; the low end is not set by the output stage, which sinks >= 57.9 mA shorted; cause not investigated); short circuit >= 60.7 / 57.9 mA |
| pd (design_p2d) | ring off <= 2.9 / 3.9 nA, VDD 3 pA, pad leakage -1.3 .. 19.5 nA |
| enable (linc_dly) | t_on 1.04 .. 1.40 us, glitch -255 .. +150 mV (+-400), ring at the end 285 .. 353 uA |
| fault (design_p3b) | report, 48 / 48 runs (`results/design_p3b/parameters/fault_params.md`): faults 0 / 1 (pad 0.5 V beyond a rail, ring on) -138 .. +120 mA; faults 2 / 3 (ring off / floating, pad driven through 1 kOhm) at most 4.9 mA |
| track_* (design_p3, design_p4) | ideal 5 uA and slot reference: gain >= 0.4947, BW >= 1.43 MHz, PM >= 70.5 deg, swing 1.06 .. 2.52 V; slot reference I_Q 139 .. 343 uA, ring 212 .. 479 uA |

PSRR definitions differ: the deck reports -20 log |v(pad) / v(DVDD)| (`templates/src/tb_ac.tb`); `psrr.csv` divides by
the signal gain 0.5 as well (`scripts/accept.py` f_psrr), which is 6.02 dB less. The 24.7 dB of psrr.csv at 100 kHz
is 30.7 dB in the deck's definition, consistent with the deck's 29.3 .. 33.0 dB (different corners and vref).

The slot-reference stand-in of the deck spreads iref 3.88 .. 6.70 uA; with the OA reference of the slot itself
(`verification/sim/results/track_oa.csv`) I_Q stays 160 .. 278 uA and the ring 241 .. 397 uA (acceptance item 4).

## Result tables (generated by `scripts/summarize.py` from `verification/sim/results/*.csv`)

### Corners (5 MOS x 3 resistor corners x -40 / 27 / 125 C, ideal iref 5 uA, vref 1.0 V, 1 kOhm || 100 pF)

Source: `verification/sim/results/corners.csv` (`accept.py corners`), 180 runs, 0 with errors.

| DVDD | gain | offset (mV) | INL +-1 V (mV) | I_Q (uA) | ring (uA) | T0 (dB) | f_c (MHz) | PM (deg) | BW (MHz) | peaking (dB) |
|---|---|---|---|---|---|---|---|---|---|---|
| 3.0 | 0.4963 .. 0.5 | 0.018 .. 1.32 | 0.133 .. 1.22 | 191 .. 205 | 285 .. 301 | 40.2 .. 86.8 | 1.09 .. 1.92 | 68.7 .. 81.5 | 1.41 .. 2.99 | 0.00 .. 0.00 |
| 3.3 | 0.4963 .. 0.5 | 0.0179 .. 1.36 | 0.0872 .. 1.17 | 197 .. 212 | 293 .. 310 | 40.3 .. 87.1 | 1.09 .. 1.93 | 69.0 .. 81.6 | 1.41 .. 2.99 | 0.00 .. 0.00 |
| 5.0 | 0.4962 .. 0.5 | 0.0188 .. 1.68 | 0.0803 .. 1.13 | 215 .. 243 | 316 .. 344 | 40.4 .. 87.8 | 1.11 .. 1.98 | 69.5 .. 82.2 | 1.41 .. 2.99 | 0.00 .. 0.00 |
| 5.5 | 0.496 .. 0.5 | 0.0197 .. 1.83 | 0.072 .. 1.11 | 218 .. 249 | 321 .. 352 | 40.0 .. 87.8 | 1.12 .. 1.99 | 69.6 .. 82.3 | 1.41 .. 2.99 | 0.00 .. 0.00 |

Worst cases: INL 1.219 (ff / res ss, 125 C, 3 V) mV; PM 68.73 (ss / res ff, 125 C, 3 V) deg; BW 1.413 (typical / res ss, -40 C, 3 V) MHz; I_Q min 191.3 (ss / res ff, -40 C, 3 V) uA, max 249.2 (sf / res ss, -40 C, 5.5 V) uA; gain min 0.496 (ff / res ss, 125 C, 5.5 V).

### Load (3.3 V, 5 MOS corners x 3 temperatures, 1 kOhm to vref || C_L)

Source: `verification/sim/results/loads.csv`.

| C_L | PM (deg) | f_c (MHz) | gain margin (dB) | BW (MHz) | peaking (dB) |
|---|---|---|---|---|---|
| 10p | 85.3 .. 87.5 | 1.38 .. 1.51 | 36.4 .. 41.8 | 1.58 .. 1.68 | 0.00 .. 0.00 |
| 100p | 73.7 .. 78.8 | 1.34 .. 1.49 | 27.9 .. 32.6 | 1.88 .. 2.11 | 0.00 .. 0.00 |
| 300p | 55.9 .. 63.6 | 1.18 .. 1.36 | 27.0 .. 31.9 | 2.00 .. 2.24 | 0.05 .. 0.70 |
| 1n | 34.1 .. 40.5 | 0.81 .. 0.99 | 26.9 .. 31.9 | 1.33 .. 1.68 | 3.27 .. 4.70 |

### Drive and output range (5 MOS corners x 3 temperatures, typical resistors)

Source: `verification/sim/results/drive.csv`. Linear range: pad levels over which the output stays within 10 mV of 0.5 vd (vd swept to +-6 V, 1 kOhm to vref); "full swing": the extremes at full overdrive into 1 kOhm.

| DVDD | short-circuit source (mA) | sink (mA) | linear range, vref 1.0 V (V) | linear range, vref DVDD/2 (V) | full swing, vref 1.0 V (V) |
|---|---|---|---|---|---|
| 3.0 | 22.0 .. 52.1 | 25.1 .. 54.0 | 0.31 .. 1.69 | 1.37 .. 1.63 | 0.03 .. 2.90 |
| 3.3 | 27.6 .. 63.6 | 30.2 .. 63.6 | 0.05 .. 2.01 | 1.36 .. 1.94 | 0.03 .. 3.20 |
| 5.0 | 67.8 .. 136.0 | 60.9 .. 119.9 | 0.03 .. 2.05 | 1.55 .. 3.53 | 0.02 .. 2.36 |
| 5.5 | 81.7 .. 158.7 | 70.2 .. 136.8 | 0.03 .. 2.09 | 1.80 .. 3.80 | 0.02 .. 2.86 |

(ranges are the intersection over corners: every corner reaches at least this)

### Disabled (5 MOS corners x 3 temperatures x 4 supplies, pad held at 0, DVDD/2, DVDD)

Source: `verification/sim/results/off.csv`.

| DVDD | pad leakage at 0 V (nA) | at DVDD/2 (nA) | at DVDD (nA) | ring current, off (nA) |
|---|---|---|---|---|
| 3.0 | -1.04 .. -0.111 | -0.214 .. 7.51 | 0.048 .. 11.7 | 0.187 .. 2.25 |
| 3.3 | -1.08 .. -0.123 | -0.217 .. 7.83 | 0.0528 .. 12.3 | 0.21 .. 2.31 |
| 5.0 | -1.26 .. -0.187 | -0.234 .. 9.6 | 0.08 .. 17 | 0.338 .. 2.77 |
| 5.5 | -1.33 .. -0.205 | -0.239 .. 10.1 | 0.088 .. 19.3 | 0.376 .. 2.99 |

### Pad driven from outside (tt / ff / ss, -40 / 27 / 125 C)

Source: `verification/sim/results/stress.csv`. Current into the pad (mA; positive = into the pad).

- **on, DVDD 3.3 V**: pad -1.00 V: -299 .. -87.3; pad -0.50 V: -64.6 .. -28.1; pad 0.00 V: -63.2 .. -27.3; pad 1.00 V: -0.743 .. -0.145; pad 1.65 V: 27.1 .. 59.6; pad 3.30 V: 30 .. 63.5; pad 3.80 V: 30.6 .. 63.8; pad 4.30 V: 115 .. 380; `ana` -0.93 V .. 4.21
- **on, DVDD 5.5 V**: pad -1.00 V: -372 .. -164; pad -0.50 V: -160 .. -82.5; pad 0.00 V: -158 .. -81.3; pad 1.00 V: -1.04 .. -0.188; pad 2.75 V: 66.9 .. 133; pad 5.50 V: 70.1 .. 137; pad 6.00 V: 70.9 .. 138; pad 6.50 V: 178 .. 433; `ana` -0.93 V .. 6.41
- **off, DVDD 3.3 V**: pad -1.00 V: -254 .. -45.9; pad -0.50 V: -1.06 .. -0.00144; pad 0.00 V: -1.08e-06 .. -1.23e-07; pad 1.00 V: -7.28e-08 .. 6.3e-06; pad 1.65 V: -3.57e-08 .. 7.83e-06; pad 3.30 V: 5.28e-08 .. 1.23e-05; pad 3.80 V: 8.71e-06 .. 0.58; pad 4.30 V: 71.6 .. 334; `ana` -0.93 V .. 4.21
- **off, DVDD 5.5 V**: pad -1.00 V: -254 .. -45.9; pad -0.50 V: -1.06 .. -0.00144; pad 0.00 V: -1.33e-06 .. -2.05e-07; pad 1.00 V: -1.6e-07 .. 6.07e-06; pad 2.75 V: -6.28e-08 .. 1.01e-05; pad 5.50 V: 8.8e-08 .. 1.93e-05; pad 6.00 V: 8.75e-06 .. 0.58; pad 6.50 V: 71.6 .. 334; `ana` -0.93 V .. 6.41
- **unpowered, DVDD 0.0 V**: pad -1.00 V: -254 .. -45.9; pad -0.50 V: -1.06 .. -0.00144; pad 0.00 V: -6.29e-20 .. 4.04e-25; pad 1.00 V: 71.5 .. 334; pad 2.75 V: 1.32e+20 .. 1.3e+34; pad 5.50 V: 8.51e+54 .. 3.62e+93; pad 6.00 V: 1.82e+61 .. 2.33e+104; pad 6.50 V: 3.87e+67 .. 1.5e+115; `ana` -0.93 V .. 1.20

### Ring unpowered and floating (1 MOhm from DVDD to ground, DVSS = 0, pad driven through 1 kOhm; tt / ff / ss x 3 temperatures)

Source: `verification/sim/results/float.csv`. The pad back-powers the ring through the output PMOS drain diodes and the resistor-block diode:

| source (V) | pad (V) | DVDD (V) | source current (mA) |
|---|---|---|---|
| 1.0 | 1.00 .. 1.00 | 0.51 .. 0.76 | 0.000508 .. 0.00077 |
| 3.3 | 3.30 .. 3.30 | 2.67 .. 3.01 | 0.00267 .. 0.00302 |
| 5.5 | 5.49 .. 5.50 | 4.85 .. 5.19 | 0.00485 .. 0.00521 |
| 6.5 | 6.49 .. 6.49 | 5.84 .. 6.18 | 0.00584 .. 0.00621 |

### Device voltages at DVDD 5.5 V (enabled, vd = -3 / -1 / 0 / 1 / 3 V, tt / ff / ss, -40 / 125 C)

Source: `verification/sim/results/devvolt_5v5_enabled.csv`. The ten largest, by max(|Vgs|, |Vds|, |Vgd|):

| device | Vgs | Vds | Vgd | worst case |
|---|---|---|---|---|
| m.x1.xien.m0 | 5.50 | 0.00 | 5.50 | typical -40 en vd=-3 |
| m.x1.xiep.m0 | 0.00 | 5.50 | -5.50 | typical -40 en vd=-3 |
| m.x1.xpad.xmp11.m0 | 5.10 | 5.49 | -5.23 | ff -40 en vd=-3 |
| m.x1.xpad.xmp10.m0 | 5.10 | 5.49 | -5.23 | ff -40 en vd=-3 |
| m.x1.xpad.xmp9.m0 | 5.10 | 5.49 | -5.23 | ff -40 en vd=-3 |
| m.x1.xpad.xmp8.m0 | 5.10 | 5.49 | -5.23 | ff -40 en vd=-3 |
| m.x1.xpad.xmp7.m0 | 5.10 | 5.49 | -5.23 | ff -40 en vd=-3 |
| m.x1.xpad.xmp6.m0 | 5.10 | 5.49 | -5.23 | ff -40 en vd=-3 |
| m.x1.xpad.xmp3.m0 | 5.10 | 5.49 | -5.23 | ff -40 en vd=-3 |
| m.x1.xpad.xmp2.m0 | 5.10 | 5.49 | -5.23 | ff -40 en vd=-3 |

Largest terminal voltage of any device: 5.50 V (77 devices).

### Device voltages at DVDD 5.5 V (disabled, pad open (1 kOhm to vref), held at 0 V and at 5.5 V, tt 27 C)

Source: `verification/sim/results/devvolt_5v5_disabled.csv`. The ten largest, by max(|Vgs|, |Vds|, |Vgd|):

| device | Vgs | Vds | Vgd | worst case |
|---|---|---|---|---|
| m.x1.xd.xabp.m0 | -0.00 | 5.50 | -5.50 | disabled pad=0.0 |
| m.x1.xpad.xmn7.m0 | 0.00 | 5.50 | -5.50 | disabled pad=5.5 |
| m.x1.xpad.xmn6.m0 | 0.00 | 5.50 | -5.50 | disabled pad=5.5 |
| m.x1.xpad.xmn5.m0 | 0.00 | 5.50 | -5.50 | disabled pad=5.5 |
| m.x1.xpad.xmn4.m0 | 0.00 | 5.50 | -5.50 | disabled pad=5.5 |
| m.x1.xpad.xmn1.m0 | 0.00 | 5.50 | -5.50 | disabled pad=5.5 |
| m.x1.xpad.xmn0.m0 | 0.00 | 5.50 | -5.50 | disabled pad=5.5 |
| m.x1.xt.xnabp.m0 | 0.00 | 5.50 | -5.50 | disabled pad=0.0 |
| m.x1.xd.xsabn.m0 | 5.50 | 0.00 | 5.50 | disabled pad=0.0 |
| m.x1.xd.xsb.m0 | 5.50 | 0.00 | 5.50 | disabled pad=0.0 |

Largest terminal voltage of any device: 5.50 V (77 devices).

### Supply rejection from DVDD (5 MOS corners x 3 temperatures, 1 kOhm || 100 pF; PSRR = signal gain / DVDD gain)

Source: `verification/sim/results/psrr.csv`.

| DVDD | PSRR 1 kHz (dB) | 100 kHz (dB) | 1 MHz (dB) |
|---|---|---|---|
| 3.0 | 64.9 .. 65.5 | 24.9 .. 25.5 | 5.9 .. 6.3 |
| 3.3 | 64.2 .. 65.4 | 24.8 .. 25.4 | 5.8 .. 6.2 |
| 5.0 | 63.5 .. 65.3 | 24.7 .. 25.4 | 5.6 .. 6.2 |
| 5.5 | 61.0 .. 65.2 | 24.7 .. 25.4 | 5.6 .. 6.2 |

### vref window (= input common mode; tt 27 C, ss and ff at -40 and 125 C, typical resistors, vd +-1 V; grid 0.1 V at 3.x V, 0.25 V at 5.x V)

Source: `verification/sim/results/vref.csv`. vref values (grid as stated) at which every corner meets the limit.

| DVDD | INL <= 10 mV and gain 0.49 .. 0.51 | INL <= 2 mV |
|---|---|---|
| 3.0 | 0.6 .. 1.1 V | 0.6 .. 1.0 V |
| 3.3 | 0.6 .. 1.4 V | 0.6 .. 1.3 V |
| 5.0 | 0.7 .. 3.0 V | 0.7 .. 3.0 V |
| 5.5 | 0.7 .. 3.5 V | 0.7 .. 3.5 V |

### Mismatch Monte Carlo (tt, 27 C, MOS mismatch of the PDK; no resistor mismatch model for ppolyf_u_1k_6p0)

Source: `verification/sim/results/mc.csv`.

| DVDD | runs | gain mean / sigma / min..max | offset mean / sigma (mV) / min..max | I_Q mean / sigma / min..max (uA) |
|---|---|---|---|---|
| 3.3 | 60 | 0.5000 / 0.0003 / 0.4994..0.5008 | -1.70 / 8.19 / -21.1..15.9 | 202 / 15.1 / 174..241 |
| 3.0 | 60 | 0.5000 / 0.0003 / 0.4994..0.5005 | 0.98 / 7.99 / -18.4..24.2 | 198 / 14.7 / 153..243 |

### Tracking comparison (joint corners: 5 MOS x 3 resistor corners x 3 temperatures, per supply)

Source: `verification/sim/results/track.csv` (`accept.py track`). "track": iref = 0.75 V across a 150 kOhm ppolyf_u_1k_6p0 of the same corner and temperature; "ideal": 5 uA. Range over the 45 joint corners, and the spread (max - min) / mean.

| DVDD | iref | gain | BW (MHz) | PM (deg) | I_Q (uA) | linear range, vref 1.0 V (V) | spread BW / PM / I_Q |
|---|---|---|---|---|---|---|---|
| 3.0 | track | 0.4951 .. 0.5 | 1.33 .. 2.99 | 69.7 .. 80.4 | 139 .. 295 | 0.31 .. 1.69 | 78 % / 14 % / 75 % |
| 3.0 | ideal | 0.4963 .. 0.5 | 1.41 .. 2.99 | 68.7 .. 81.5 | 191 .. 205 | 0.35 .. 1.65 | 76 % / 17 % / 7 % |
| 3.3 | track | 0.4952 .. 0.5 | 1.33 .. 2.99 | 70.0 .. 80.6 | 146 .. 302 | 0.05 .. 1.89 | 78 % / 14 % / 73 % |
| 3.3 | ideal | 0.4963 .. 0.5 | 1.41 .. 2.99 | 69.0 .. 81.6 | 197 .. 212 | 0.17 .. 1.87 | 76 % / 17 % / 8 % |

### Tracking with three references (joint corners: 5 MOS x 3 resistor corners x 3 temperatures, vref 1.0 V)

Sources: `track_oa.csv` (oa: the slot's Oguey-Aebischer core + bias_dist_pd leg, g2-slot, its own supply current not counted), `track.csv` (stand-in: 0.75 V across a 150 kOhm unit resistor; ideal: 5 uA). Limits at 3.3 V: I_Q 150 .. 300 uA, ring <= 400 uA, gain 0.49 .. 0.51, BW >= 1 MHz, PM >= 60 deg.

| DVDD | iref | I_Q (uA) | ring (uA) | class-AB floor (uA) | gain | BW (MHz) | PM (deg) |
|---|---|---|---|---|---|---|---|
| 3.0 | oa | 160 .. 246 | 241 .. 360 | 59 .. 121 | 0.4948 .. 0.5 | 1.41 .. 2.99 | n/a |
| 3.0 | stand-in | 139 .. 295 | 212 .. 425 | 49 .. 157 | 0.4951 .. 0.5 | 1.33 .. 2.99 | 69.7 .. 80.4 |
| 3.0 | ideal | 191 .. 205 | 285 .. 301 | 77 .. 94 | 0.4963 .. 0.5 | 1.41 .. 2.99 | 68.7 .. 81.5 |
| 3.3 | oa | 169 .. 252 | 252 .. 367 | 65 .. 125 | 0.4949 .. 0.5 | 1.41 .. 2.99 | n/a |
| 3.3 | stand-in | 146 .. 302 | 219 .. 434 | 53 .. 163 | 0.4952 .. 0.5 | 1.33 .. 2.99 | 70.0 .. 80.6 |
| 3.3 | ideal | 197 .. 212 | 293 .. 310 | 83 .. 99 | 0.4963 .. 0.5 | 1.41 .. 2.99 | 69.0 .. 81.6 |
| 5.0 | oa | 197 .. 278 | 285 .. 397 | 82 .. 141 | 0.4948 .. 0.5 | 1.41 .. 2.99 | n/a |

### Miller capacitors over the linear output range (tt, 27 C, vref 1.0 V; `scripts/cmiller.py`, `results/cmiller.json`)

| DVDD | pad range (V) | CMA min / at vd = 0 / max (pF) | CMB min / at vd = 0 / max (pF) |
|---|---|---|---|
| 3.0 | 0.04 .. 1.97 | 0.707 / 0.845 / 0.860 | 0.263 / 0.771 / 0.851 |
| 3.3 | 0.02 .. 2.01 | 0.763 / 0.853 / 0.862 | 0.183 / 0.770 / 0.852 |
| 5.0 | 0.01 .. 2.00 | 0.859 / 0.862 / 0.862 | 0.173 / 0.769 / 0.852 |
| 5.5 | 0.01 .. 2.00 | 0.861 / 0.862 / 0.862 | 0.172 / 0.769 / 0.851 |

