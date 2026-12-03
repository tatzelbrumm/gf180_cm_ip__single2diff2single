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
