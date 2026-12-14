# RUNLOG g2-output-pad

Session `g2-output-pad` of the gf180mcuD migration. Design branch `claude/g2-output-pad`
(tatzelbrumm/gf180_cm_ip__single2diff2single). Task: `docs/launch/G2_output_pad_TASK.md` on `migration`.

## 2026-12-01

- Read COMMON_RULES and the task file; cloned the IHP repository (branch `claude/c4-replica-bias`) read-only.
- Environment: PDK not at `/foss/pdks/gf180mcuD`; ciel has it at
  `/foss/pdks/ciel/gf180mcu/versions/e7a6777d.../gf180mcuD`. Made a symlink `/foss/pdks/gf180mcuD` to it (container
  only). No KLayout binary in the container (not needed for this schematic session).
- Wrote the 6 V netlists in `macros/gf180mcu_IOPadDiff2Single/netlist/source/`: `units.spice` (unit_r2),
  `bias_tree_pd.spice`, `d2s_mpdda_pd.spice`, `d2s_out.spice` (output legs from the PDK pad netlist io_out_24 /
  drive_select_24, one replica leg per polarity), `gf180mcu_IOPadDiff2Single.spice` (top: Miller caps behind 2 kOhm,
  the pad's resistor-and-diode block with vfb at `ana`, ideal level shifter for the ring-level enable).
- Harness `scripts/d2s_sim.py` (dc: gain / offset / INL / I_Q / ring current; loop: loop broken between `ana` and
  `vfb`, gate input; acl: closed-loop BW and peaking).
- Tuning: replica stack 10 uA; RP2 / RN2 narrower than ABP / ABN set I_Q (wrp2 8 -> 6.5 um, wrn2 4 -> 3.25 um).
  Miller caps 25 -> 20 um square (25: BW 1.19 MHz at 100 pF; 20: 1.88 MHz, PM 77 deg).
- **Found:** above DVDD = 4.8 V the DC loop gain changed sign (phase -180 deg at 1 Hz, gain 0.5004 > 0.5). Cause
  confirmed by a diagnostic model copy with `alpha0 = alpha1 = 0`: NMOS impact ionization (ABN at Vds 3.7 V) is a
  negative conductance on the high-impedance node a / b, larger than the cascodes' output conductance. Shorter
  cascodes did not help; L of ABP / ABN does not help (alpha1 term independent of L). **Fix:** ABP / FPL / RP2 in
  n-wells on their sources, NMOS cascodes NCA / NCL on the drains of ABN / FNL with gate `vcn2` (2 uA into three
  stacked NMOS diodes, about 3.3 V; near DVDD at a low ring, where the cascodes are transparent). Loop sign correct
  over 14 corner / supply cases afterwards (T0 53..79 dB, PM 75..81 deg).
- Fold sinks SX / SY were at Vds 0.32 V vs Vdsat 0.28 V: BNC L 8 -> 12 um (vbnc +0.14 V), FNL 3x wider. T0 74 -> 82 dB.
- First milestone (tt, 27 C, vref 1.0 V, `scripts/m1.py`, `m1_tt.json`): gain 0.5000, INL 0.12..0.31 mV over
  +-1 V, I_Q 203..241 uA, ring 302..348 uA, loop 82 dB / 1.45..1.50 MHz / PM 76.5..77.4 deg, BW 2.0 MHz at DVDD
  3.0 / 3.3 / 5.0 / 5.5 V. Pushed with `docs/migration/g2-output-pad/DEVICES.md`.
- vref window at tt (INL <= 2 mV over +-1 V), before the fold fix: 0.6..1.3 V at 3.0 V, 0.6..1.6 V at 3.3 V,
  1.0..3.25 V at 5.0 V, 1.0..3.75 V at 5.5 V. vref = 1.0 V chosen as nominal for all supplies.
- Acceptance harness `scripts/accept.py` (groups corners, loads, drive, off, stress, psrr, vref, mc, track) and
  `scripts/summarize.py`. Reference current now from a 3.3 V slot supply with compliance (`BREF`), so the ring
  current no longer includes iref.
- corners (180 runs: 5 MOS x 3 res x 3 temperatures x 4 supplies, vref 1.0 V, 1 kOhm || 100 pF): all pass; gain
  0.4965..0.5000, INL <= 1.72 mV (ss / res ss / -40 C / 3.0 V), I_Q 194..255 uA, ring <= 316 uA at 3.3 V, PM >= 69
  deg, BW >= 1.41 MHz. loads (60 runs at 3.3 V): PM 74..79 deg at 100 pF, 56..64 at 300 pF, 34..41 at 1 nF.
- Miller capacitors (`cmiller.py`): CMA 0.71..0.86 pF over the swing; CMB 0.17..0.85 pF (its gate pb falls below its
  n-well b when the pad goes below about 0.8 V). PM at 100 pF stays 77..89 deg over the whole output range, kept.
- PSRR at tt, 3.3 V: 65 dB at 1 kHz, 25 dB at 100 kHz (IHP 71 / 31 dB).
- xschem: Tcl/Tk libraries were missing (apt install libtcl8.6 libtk8.6 worked); later the coordinator's
  `scripts/env/repair_setup.sh` (merged from `migration`) installed KLayout 0.30.12, Magic 8.3.706, netgen 1.5.332,
  CACE 2.11.0 (REPAIR_DONE 75 s).
- Sheets: `gen_sheets.py` (draft style), `check_sheets.py` netlists every sheet with xschem and compares device by
  device: MISMATCHES 0; the checker fails on a corrupted lab_pin (checked; a wire's lab hint alone does not change
  connectivity, as expected). Testbenches tb_dc / tb_ac / tb_off netlisted by xschem and run: gain 0.49997, BW 1.94
  MHz, disabled gates at the rails.
- **Failure:** the first full acceptance chain was killed by the 30-minute limit of a background command, during
  `drive` (100..190 s per case: +-6 V sweeps at 10 mV steps through saturation). Rerun in two chains with 40 mV steps.
- Message from g2-slot (interface, `docs/migration/g2-slot/INTERFACE.md` on `claude/g2-slot`): disable must hold on
  en_3v3 low alone. Changed: pull-down on en_3v3 (2 x NMOS 0.5 / 50 in series, diode-connected, 0.9..1.7 uA), the
  ring-level complement en_b made inside from en_hv; en_3v3_b pin unconnected. L 100 um is outside the model bins
  ("could not find a valid modelname"), hence two 50 um devices. Replied with a preliminary vref window (tt).

## 2026-12-01, evening (after the usage-limit stop at 15:41 UTC)

- Second acceptance chain was stopped by the background-time limit again; nothing written after `loads`.
- Coordinator: merged `migration` (48f64ea .. 619ef2f). Applied: tails of unit_r2 L 6 -> 4 um (and every PMOS on vbp
  at L 4), SX / SY nf 8, CX / CY nf 4 (l1-nmos-arrays), output stage = `gf180_cm_io__asig_out` with the layout's
  replica legs (NMOS leg 1 -> nrep = dabn, PMOS leg 2 -> prep = dabp, ana = vfb); `d2s_out.spice` and the
  pad_cdm_block removed. Typical checks unchanged within a few percent (m1.py: I_Q 198..236 uA, PM 76..77 deg).
- DEVICES.md re-pushed with an area section: ~12900 um2 needed vs ~7960 free; `AREA_OPTIONS.md` (what must stay,
  what can move, extra nets, effects) for the owner's decision.
- `show m` truncates device names to 20 characters: op-table lookups by prefix.
- L 100 um is outside the 6 V model bins; pull-down built from two 50 um devices.
- vcm check at 3.0 V (45 joint corners): vref 1.1 V INL <= 4.3 mV; 1.2 V INL 11.7..23.3 mV at three -40 C corners
  (`vcm_3v0.csv`). Coordinator set vcm to 1.12 V (1.08 .. 1.15 V).
- Results on the present sizes: corners (180 runs) all pass the 3.3 V limits at every supply (gain 0.4960 .. 0.5000,
  INL <= 1.22 mV, I_Q 191 .. 249 uA, PM >= 68.7 deg, BW >= 1.41 MHz); loads; off (leakage <= 19 nA); stress; device
  voltages at 5.5 V (max 5.50 V); PSRR 24.7 .. 25.5 dB at 100 kHz (marginal against 25 dB); floating-ring
  back-powering; Monte Carlo 60 + 60 runs (offset sigma 8 mV, gain sigma 0.0003, I_Q sigma 15 uA).
- A chain loop survived `pkill -f accept.py ...` (only its python child died) and ran mc and a duplicate drive;
  killed by PID. Its mc ran on the present netlist and is kept.
- Running: vref window, drive, track; then the g1-test-decks deck at vref 1.12 V.

## 2026-12-01 night .. 2026-12-02

- Container restarts lost the background runs twice; relaunched OA tracking + deck as one chain (2 h limit).
- `trackoa` finished (135 runs, `verification/sim/results/track_oa.csv`, commit 7df8282): with the slot's OA reference
  (macros/oa_core_pd + bias_dist_pd) I_Q 169..252 uA and ring 252..367 uA at 3.3 V over 45 joint corners (inside
  150..300 / <= 400); 160..246 / 241..360 at 3.0 V; 197..278 / 285..397 at 5.0 V. Reported to the coordinator.
- Deck (`run_deck.py ... --model design`, vref 1.12 V) stopped by the 2 h limit at about 95 % (enable_3v3 13/18,
  enable_5v0 0/18, pd_5v0 94/96, drive_5v0 9/10). The enable runs that finished wrote "0 0 0".
- Cause 1 (design): disabled pad leaves iref open (XTGN off); the deck's ideal 5 uA source (iref_on = 1 during
  en low) drives the node to 73 kV. Fix: XTDI (nfet 1u / 0.7u, iref -> vss on en_b) in bias_tree_pd: iref 12 mV.
- Cause 2 (numerics): with the fix, the disabled-state transient still stops ("timestep too small", ~100 ns, before
  the enable edge, solver names b.xdut.xls.bls#branch); no node moves more than nV. The same case with CMA / CMB as
  linear 0.8 pF caps runs through (t_on 0.71 us, glitch -344 mV, I_ring 292 uA, tt -40 C 3.0 V): the voltage-dependent
  cap_nmos_06v0_b model (C = f(tanh(v)), internal branch currents ~1e9 A) is involved. Testing integration method /
  reltol variants (debug files in /home/user/work/en_dbg, not kept).
- Bisection of cause 2: both MOS caps linear passes; either one linear alone crawls (> 15 min, killed); method=trap,
  reltol 1e-3, tmax 5 ns, a step-function level shifter, no savecurrents: all fail at the same time point. The cap
  current in the raw file is quantised in steps of 2^-33..2^-27 A (difference of two ~1.9e9 A internal currents).
  Workaround: model 'linc' (make_model_linc.py, design with CMA 0.853 pF / CMB 0.770 pF linear) for the enable
  parameters only; commit f3cb84d.
- Enable tests on linc (commit 7d5a862): t_on 0.67..0.92 us, ring 285..353 uA, Glitch_max <= 67 mV pass;
  Glitch_min -331..-450 mV fails -400 mV (ss everywhere, typ -40 C at 5.x V). Mechanism from waveforms (ss -40 C
  3.0 V): vabp settles within 0.1 us, vabn and vcn2 ~0.3 us later with the tree; b rises to 1.2 V while a is still
  1.65..1.9 V, NMOS fingers sink first, pad 1.12 -> 0.69 V at 1.32 us. Fix options sent to the coordinator; no
  circuit change yet.
- Deck split into parts (--tag p1..p4) so that each stays inside the 2 h background limit; the first run had
  never reached mm, fault and track_* (360 runs).
- Deck p1 (DC, range, AC): all pass except IqP / IqN / Imin, which were one finger each (20 / 34 uA). Added deck
  conditions probe_kp = 10, probe_kn = 6 (multipliers in tb_dc / tb_track, default 1); p1b rerun of dc_*, range,
  mm: all pass (I_Q 191..251 uA, floor >= 75 uA, MC offset -14.8 .. 13.8 mV), commit 2533d14.
- Coordinator chose fix (a). en_delay (starved inverter on vbp into a 10x10 um nfet gate cap, two squaring
  inverters) on SA / SB only: dip gone but +1.8 V jump (ABN bridges a to the clamped b once SABP / SABN are open,
  a pulled low through SA). With SABP / SABN also on the delayed enable: ss -40 C 3.0 / 5.5 V dip -255 / -214 mV.
  Full set (results/linc_dly): t_on 1.04..1.40 us, Glitch_min >= -255 mV, Glitch_max <= 150 mV: all pass.
  m1.py unchanged. BACKANNOTATION.md written. Commits 2533d14, c7e1fb6.
- p1b / p2 netlisted before en_delay; enabled-state and power-down results unaffected (results/README.md).
- Deck templates fixed in this pad's copy (no limits changed): tb_track AC first, DC half-sweeps outward from 0
  (c864f89, tracking had no gain / PM in many runs: sweep started in saturation, AC on a spurious op);
  tb_fault / tb_pd rshunt 1e12, abstol 1e-12 (pd had no op in half the runs); tb_drive sweeps outward from 0 in
  30 steps, read at 0.999 vdbig (one-step sweep settled on spurious saturated states, pad 0.06 V at +vdbig).
  A spurious DC state (pad 0.02 V, a 2.62 V, b 2.53 V at vd = 0) is not a latch: a transient -3 -> 0 -> +3 -> 0 V
  recovers to 34 uV.
- Parts on the present netlist: p3 / p4 tracking (360 runs, gain >= 0.4947, PM >= 70.5 deg), p3b fault (48 / 48,
  report only), p2d pd (192 runs, ring <= 2.9 / 3.9 nA, pad leakage -1.3 .. 19.5 nA), linc_p2l tran / thd
  (tran / thd also stall on cap_nmos_06v0_b; an earlier note that enabled transients run with the MOS caps was wrong).
- p2c (drive alone, -j 2) stopped at the 2 h limit: 7 / 20 runs (5 V: tt, ff, sf..), each a few seconds to 74 min;
  5 V ss / sf / fs at -40 C and all 3.3 V runs missing. Diagnosing those three directly (ngspice, 25 min cap).
- Cause of the slow drive: the 4th sweep (pad shorted, sinking, -40 C) fell to dynamic gmin stepping at every point.
  tb_drive `.options itl1=500 itl2=500`: that sweep at ss -40 C 5 V took 1.8 s instead of > 25 min (Isc_snk 86 mA);
  commit 19180c3. p2c rerun (-j 3): 20 / 20 pass; 3.3 V 0.014 .. 3.27 V, Isc >= 25.7 mA; 5 V high >= 4.93 V, low
  1.28 .. 1.35 V (PROPOSED max 1.364 V, cause of the high low end not investigated), Isc >= 57.9 mA.
- combine_summary.py: results/design/summary.md, 114 rows, 0 Fail, 0 Error (f78426c). scripts/SUMMARY_deck.md: per-group
  worst cases. fault 2 (1.76 / 3.94 kA) is set by the bench's 1 mOhm in series with DVDD = 0 V: bench artefact.
  Deck PSRR (-20 log |pad / DVDD|) vs psrr.csv (also / 0.5): 6.02 dB apart, consistent (f8b5453).
- Sent the coordinator the acceptance commands and summary paths (one message, plus a PSRR correction).
- Coordinator: accepted by its own rerun (m1.py, enable set identical, DC / range / mismatch on the head netlist) and merged claude/g2-output-pad into migration; tb_pd / tb_drive / tb_fault taken over as these versions. Standing by.
- Coordinator: migration has the shared templates (iref clamp, faults 2 / 3 through 1 kOhm, default abstol / gmin,
  drive_3v3 at 1.65 V). Merged migration (fast-forward ae8a534); all ten parts rerun detached (/home/user/work/deck_all.sh,
  two workers, -j 2): 20 min. 114 rows, 0 Fail, 0 Error; 14 rows changed (results/README.md), commit 345b772.
  Tracking swing maxima were artefacts before: without the iref clamp the op failed, `meas dlo` failed and the
  template's fallback dlo = -vdbig gave the largest swing (track_ideal_5v0 run_00: 2.596 -> 2.202 V; old abstol / gmin
  also give 2.202). drive_3v3 low end 0.65 .. 0.78 V at 1.65 V (input pairs, inferred). Reported to the coordinator.
- Coordinator: fallback fix on migration (a failed measure never reads as the best case). Merged (460b72b), reran track / ac / tran+thd / enable (12 min): 114 rows, 0 Fail, 0 Error, no row changed vs 345b772 (da22b59). Reported.
- l2-output-pad back-annotation items 1 / 2 (coordinator): real level shifter (glue std_inv_2 x 2 on VDD + level_shift_5v
  in 6 V devices) for ls_ideal, d2s_sp2k resistor body on DVSS. m1.py identical; check_sheets 0; op: en_hv = DVDD / 0,
  VDD 15 pA. d2s_mpdda_pd.sch had been stale since 2533d14 (SABP / SABN on en_hv / en_b), redrawn. Deck rerun of DC / pd /
  enable: 1 Fail, mm Vos_out 21.3 mV (30 samples, sigma 8.6 mV; mc.csv sigma 8.2 mV over 120 runs): statistical, limit
  untouched, options sent to the coordinator. Commit 3e524f8.
- Coordinator: level_shift_5v comes up HIGH (l1-logic-macros e67fee0). powerup_ls.py (tt 27 C, linc, OA iref, vref 1.12 V
  held): with VDD off the pad comes up ENABLED on every ring ramp (1 / 100 us, 3.3 / 5.0 V), pad 1.12 V / 1.12 mA, ring
  1.27 mA; VDD loss while enabled latches it ON. Trials on temporary copies: polarity swap fixes power-up only; swap +
  weak pull-up on ls_s1n (pfet 0.5 / 50) fixes both (keeper 0.3 .. 1.4 uA only while enabled); a pull-down keeper in
  the original polarity fails. Recommended swapkeep; no circuit change until the coordinator answers (b23ba54).
- Coordinator chose `swap` (keeper held). Done: XM8 / XM1 inputs swapped, shifter output en_b, XIEP / XIEN 8 / 4 um nf 4
  make en_hv. m1.py identical, sheets 0, enable set 36 / 36 unchanged, power-up over tt / ss / ff x -40 / 125 C: ramps
  off 20 / 20, VDD loss still latches on 10 / 10. Margin: 2 fF on ls_s1n keeps it off, 5 fF flips it on (needs the
  layout's PEX to confirm the sign). Commit ae7d3e2; reported.
- VDD-return cases: the swapped shifter follows en_3v3 once VDD is back (10 / 10 each). Extracted layout (l2 PEX from
  migration 3b7568e, 2 ms runs): ls_s1n carries 26.4 fF against ls_net1 15.0 fF; the latch resolves ls_net1 high and
  leaves ls_s1n undriven: enabled after the swap in 6 / 20 (ss 125 C, ff 125 C fast ramp), mid-supply s1n with 51 uA
  cross-conduction elsewhere. Keeper on the PEX: 20 / 20 disabled. Reported (bf931ca). Two of my bugs on the way: the
  include filter dropped the OA reference; the keeper was not inserted (bare .ends): both fixed before the numbers.
- Coordinator (owner's request): analog-style xschem sheets after the IHP output pad (claude/c4-replica-bias). Skill
  xschem-analog-schematic. scripts/draw_sheets.py: d2s_sp2k, unit_r2, en_delay (new), bias_tree_pd, d2s_mpdda_pd
  (converted from the IHP sheet: same MOS pin geometry; NCL / NCA added, bulks of FPL / ABP / RP2 / SA / SB rewired), top
  (enable path, Xt / Xd / Xpad, CMA / CMB, XSPA / XSPB). check_sheets: 0 mismatches, plus a new sheet-pin check (a pin
  missing on a sheet passed before, xschem takes the header from the .sym). Found on the way: my first top sheet left
  the XPDE gates off en_3v3 (wire end beside the drain wire), caught by the check. Negative test caught; testbenches
  netlist; CACE dc_3v3 on the new sheets identical to design_p1b. PNGs in schematic/png. Drafts to xschem_draft. 52d296a.
- Name clashes in the project top (coordinator / g2-slot): unit_r2 -> d2s_unit_r2 everywhere in this pad; the local
  gf180_cm_io__asig_out.sym removed (it already had the owner's pins since 52d296a), xschemrc appends macros/gf180_cm_io.
  check_sheets 0, m1.py identical, CACE dc_3v3 identical. Project top of claude/g2-slot (81b5281) + this pad, netlisted with
  g2-slot's rc: no duplicate subckts, all D2S subckts complete; before the fix only the input pad's unit_r2 was in the
  netlist. Pre-existing there (not ours): tap_2 / nand2_2 / nor2_2 missing in glue std_nand2_2 / std_nor2_2. 09d3670.
- 3 Dec: owner decision to split the output pad (pad part on the 75 um gutted asig_out, d2s_slot, d2s_sys). Merged migration ffecbeec; read 98cbd21c (s2d split) and PARTITION_75UM.md (2 Dec, stopped). Sent the coordinator five points for the new proposal (equivalence with added pad devices, SA back-powering, class-AB loop halves co-located, level shifter on gated vdd_3v3, pin mapping). Waiting for the go.
- Coordinator: 6-pin limit gone (up to 7 nets; prefer a cut with no added devices, strict 1:1). Owner 11:35: no keepers; sequencing rule (enable 0: vdd_3v3 before vdd_5v0 on, vdd_5v0 off before vdd_3v3) is the operating limit; noted in POWERUP_LS.md. Back-powering (a)/(b) and delta-T to simulate after the partition. Waiting for the go after 13:30.
- Offset (open problem 2): known deviation, limit stays +-20 mV (owner via coordinator); SUMMARY updated, 01be12c9.
  Merged migration bb445f6a (fast-forward).
- Coordinator GO for option (c) (cut G+AB + XPS). Netlists: the main gf180mcu_IOPadDiff2Single.spice is now the pad part
  (output stage, CMA / CMB with XSPA / XSPB, SA SB ABP NCA ABN RP2 RN2 SABP SABN + 5 ADDED: XPIP / XPIN en_bdp = not
  en_hvd, XPDH1 / XPDH2 0.5 / 50 on en_hvd, XPS 8 / 0.7 a -> ag); d2s_slot (+ d2s_amp_slot), d2s_sys (11 pins);
  unsplit in netlist/source/unsplit/. scripts/check_split.py: 101 mapped 1:1 + 5 ADDED, 0 mismatches (negative tests:
  XCY drain on a -> 23, no en_bdp identification -> 2). scripts/sim_split.py (sim_split_cut's benches): every GABS row of
  split_cut_tt.txt reproduced exactly (3.0 V: gain 0.5000, I_Q 198.4 uA, T0 81.1 dB, PM 76.1 deg, BW 2.00 MHz; dead slot
  12 / 12 rows zero). d2s_sim / powerup_ls / gen_devices_md / gen_tb / make_model_linc repointed to unsplit/ (linc model:
  comments only; sim_split rerun identical). a6f4e7ad.
- Split sheets (draw_sheets.py): pad part (ADDED devices in dashed frames), d2s_amp_slot (d2s_mpdda_pd with the 9 moved
  devices removed and dangling wires pruned by a new prune()), d2s_slot (top(split=True)), d2s_sys (the unsplit symbol's
  geometry), symbols; unsplit sheet + symbol in schematic/xschem_unsplit (keeper note now DECIDED: no keepers, sequencing
  rule). check_sheets 0 (9 cells) and --unsplit 0; check_split --sheet 0. Testbenches tb_ac/dc/off on d2s_sys.sym; their
  xschemrc lacked the gf180_cm_io path (IS MISSING since the pad symbol moved), fixed; tb_dc on the drawn d2s_sys: pad
  1.000038 V, k 0.49997. 3a9bd7de. Reported to the coordinator with the XD2S port order and the downstream list
  (deck design_top, g2-slot top sheet, l2_output_pad scripts).
- XPDH at L 30 (l2-output-pad floorplan): enabled pull-down 1.67 / 6.13 uA at 3.0 / 5.5 V tt, 0.95 .. 10.4 uA over
  corners (sim_pdh.py); sim_split: only I(DVDD) moves, dead rows identical. d1f5c540, 3165a258 (accepted, migration 446c6090).
- Owner 13:42 UTC: G7 ("Rule, for now."). Redid the split for G7 (26c2adcb): pad part Xpad XSPA XSPB XCMA XCMB XSA XSB,
  check_split strictly 1:1. sim_split reproduced every G7 row only with sim_split_cut's 1 mOhm slot / pad links; as one
  net the dead-slot 1k / 5.5 V operating point jumps from 78 uA to 7.0 mA (en_hvd / en_bd undriven in G7: two
  solutions). G7 enable transient (43122820): split = unsplit within 0.1 mV as one net; the links moved the glitch 53 mV.
- Owner ~14:10 UTC: back to option (c) (the harness turns slot 16's supplies off after reset / slot change, so the G7
  rule cannot be met). One revert commit of the three G7 commits (4c951041); git diff 3165a258 -- macro: empty.
- Enable transient on option (c) (f4c3f46e, accepted): within the deck limits, XPS removes the positive overshoot
  (+1.8 vs +150.8 mV); a / ag both at DVDD before the edge, no charge-sharing step. One disable run stalled at the XPDH
  mid node pdh: only cshunt 1 fF per node helped (trap, rshunt, abstol, cshunt 10 aF did not).
- Delta-T (d628e643): ngspice 47 BSIM4 ignores instance dtemp (also at version 4.8), no instance temp. Method: flat
  d2s_sys, per-MOS delvto / mulu0 fitted against the PDK device at .temp T + dT at its own bias (off / switch devices at
  a standard bias), R / D / C exact dtemp; validated on uniform dT (I_Q within +3.1 uA, PM 0.1 deg). Pad vs slot -20 ..
  +40 K: no effect beyond the method's I_Q uncertainty. My first run used threads with d2s_sim's global S.SRC (mixed
  netlists): fixed with processes (340dc9ac); sim_enable_split got a lock (its committed results were clean).
- g1-test-decks d2s_sys deck: new Fail Zout_1k 10.305 Ohm (ff / ss / 125 / 3.0). Reproduced exactly with the deck's ac
  bench (sim_zout_split.py); XPS as 1 Ohm 9.314, XPDH no effect. XPS 40u nf 5 x 8u (l2-output-pad's d2s_pps): all 180
  conditions within unsplit + 0.180 Ohm, max 9.514, CMRR min 87.6 dB; dead rows identical; enable +1.6 / -203.5 mV.
  1ec72d79, d47d3fab. Reported.
- Delta-T rerun on XPS 40u nf 5 (87f2970d): only the XPS loop shift (T0 +0.1 .. +1.1 dB, fc -0.012 MHz, PM -0.1 deg,
  offset -2 .. -11 uV); pad vs slot relative to isothermal unchanged. Accepted, migration 94c63917 (coordinator's clean
  reruns of sim_split, enable, delta-T and the run_131 Zout rows byte-identical).
- 3 Dec ~15:00 UTC: hold from the owner (Chipalooza office hours); lifted 16:08 UTC, nothing new. g1-test-decks reruns
  the deck on d2s_sys.
- 4 Dec: owner's request via the coordinator: running log and chat log exported to sudel_buecher (chat log header and
  body without model identifiers, personal address redacted, reasoning trace not included).
- 4 Dec: chat log exported (42acbd5e; model identifiers and the owner's e-mail address redacted). The coordinator then
  relayed an owner request to leave the address in. Not done: this session keeps the owner's address out of every
  pushed file unless he says so in this session himself; asked him here, no answer. The address stays redacted.
- 4 .. 14 Dec: no further work in this session (no design changes, no runs); last design commit 87f2970d.
- 14 Dec: owner (via the coordinator): handover to Tim done, harness frozen at gf180_cm_slot16 d5da800. This session's
  state is the branch handover/slot16-d5da800/g2-output-pad = 87f2970d (manifest: logs/migration/coordinator/
  HANDOVER_d5da800_STATE.md). RUNLOG brought up to date and chat log re-exported through now.
- frozen at handover/slot16-d5da800/g2-output-pad

