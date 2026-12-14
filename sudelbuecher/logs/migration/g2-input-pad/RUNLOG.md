# RUNLOG g2-input-pad

Design branch: `claude/g2-input-pad` of `tatzelbrumm/gf180_cm_ip__single2diff2single`. Notes: this folder on `sudel_buecher`.

## 2026-12-01

- Branch `claude/g2-input-pad` created from `migration` (`b2d1429`). `docopt-ng` installed, `USER=root`.
- IHP sources read (`sg13cmos5l_cm_ip__single2diff2single`, branch `claude/c4-replica-bias`): `s2d_mpdda.spice`,
  `s2d_pd.spice`, top, `units.spice` (unit_r2), `bias_tree_noab_pd`.
- Device characterisation (`scripts/sim/char_devices.py`, output `char_devices.txt` here): pfet_06v0 W20/L1 nf2 at
  5 uA |Vgs| 0.99 V typ, 1.20 V ss -40 C; nfet_06v0 6/6 at 5 uA Vgs 1.01 V. pfet_06v0 W5/L6 at 5 uA vdsat 0.6 V:
  about a quarter of sg13_hv_pmos' current factor, so PMOS widths x4.
- First port, IHP sizes with PMOS x4: works. Loop gain measured 36 dB was a bench error (1 MH loop-break inductor,
  6 MOhm at 1 Hz); with 1 TH: 69 dB.
- Fold sinks at Vds 0.32 V (vdsat 0.28) -> near triode, gm/gds 20. BNC W1/L8 -> W1/L15, BPC W2/L4 -> W2/L6:
  sinks at 0.49 V, gm/gds 155; CM error 18-27 mV -> 1-6 mV; gain 1.995 -> 1.998.
- Area: first sizes about 5100 um2 of gate/resistor area against a 7500 um2 pad zone. Output branch 10 -> 5 uA
  (sinks 30 -> 25 uA, loads W48 -> W24, cascodes W20 -> W10): loop gain 69.6 -> 69.8 dB, MC offset sigma 7.4 -> 6.4 mV.
  Tails: W20/L6 nf2 sigma 6.4 mV, W20/L4 nf2 6.9 mV (window at 3.0 V wider), W16/L4 7.1, W10/L4 8.8, W10/L3 8.8.
  Chosen W20/L4 nf2.
- Corners (3.0, 3.3, 5.5 V; 5 corners; 3 temperatures): DC loop gain >= 60.8 dB, PM >= 88.9 deg (DM) /
  75.5 deg (CM) at 0.5 pF, 63.0 deg CM with no external load (`loopsweep.py`, output `loopsweep_v1.txt`).
- 3.0 V window limited by output floor (~0.75 V) and unit-gate ceiling (~1.45 V at ss -40 C): best vcm 1.1 V,
  window -0.34 .. +0.39 V worst case (`grid.py`, `grid_3v0.txt`).
- Milestone 1 pushed: netlists + `docs/migration/g2-input-pad/DEVICES.md` v1 (`claude/g2-input-pad`).
- Note: the PDK models no local mismatch for ppolyf_u_1k(_6p0) (only global sw_stat_global). MC gain sigma is
  FET-only and optimistic.
- MC seeds were not reproducible (`set rndseed` in `.spiceinit` is ignored for `agauss` in `.param`); fixed with
  `.options seed=N` in the deck. MC rerun: 200 seeds, offset sigma 7.2 mV, gain sigma 0.05 %, CM error sigma 12.6 mV
  (v1, tails L 4).
- First criteria on v1 (outputs in `v1_tails_L4/`): at 5.5 V, pad within the rails, every FET |Vgs|, |Vgd|, |Vds|
  <= 5.50 V. Pad driven above the ring behind 1 kOhm: ana follows to DVDD + 0.7 V, the A1/A2 input devices see up to
  6.23 V gate-drain (6.45 V with the ring floating). Ideal pad source made the shorted-ring case diverge (junction
  models without series resistance): all criterion-3 runs use a 1 kOhm source.
- Acceptance at 3.3 V (v1): all IHP limits pass over 45 joint corners (gain 1.997-1.999, INL <= 1.65 mV over +-0.5 V,
  BW >= 1.34 MHz, noise <= 466 uV, off current <= 2.1 nA, enable <= 1.31 us).
- Tracking (v1, 3.3 V): iref = 0.75 V / 150 kOhm spans 3.88-6.72 uA; the window shrinks to -0.35..+0.38 V and INL
  over +-0.5 V reaches 4.3 mV at res_ff 125 C (6.72 uA): the larger current eats the headroom.
- g2-output-pad's unit_r2 has tails L 6 um and 36.3 um segments; adopted (shared cell). g1-pad-devices published
  gf180_cm_io__asig_in; vendored and wrapped with the gate ties (s2d_pad_in). v1 runs stopped and moved to
  `v1_tails_L4/`; full rerun with `scripts/sim/run_all.sh` into `v2/`.
- Schematics delegated to a sub-agent (xschem sheets from the source netlists, round-trip check).
- 17:00 (after the usage-limit stop): merged migration; container repaired with scripts/env/repair_setup.sh (xschem
  starts now). Fail-safe enable s2d_en added (g2-slot INTERFACE.md): off on en_3v3 low alone, ratioed inverter for
  en_b on the ring, keeper pull-down KP on en_3v3 (<= 23 uA against the slot driver at 5.5 V ff -40 C).
- Coordinator decisions applied (v4): tails L 4 um in the shared cell, load caps 10 x 10 um. Sinks L 4 um tried and
  rejected: offset sigma 7.5 -> 10.4 mV, 100 seeds -30.4..+23.7 mV (IHP mismatch limit +-20 mV).
  Caps 10x10: CM PM 71.3 deg at 0.5 pF, 50.5 deg at 50 fF (loopsweep, 5.5 V ff 125 C).
- Pad cell now from macros/gf180_cm_io (migration), vendored copy removed.
- Schematic sub-agent: 8 sheets, scripts/gen_xschem.py + check_xschem.py, 8/8 round-trip equal (check_xschem.log).
  First run stopped on the usage limit; resumed. It removed a UTF-8 BOM from the old xschemrc (xschem failed silently).
- Assumed resistor mismatch (A_R 1 %um, the PDK has none): gain sigma 0.0018, offset sigma 6.9 mV
  (mc200_res_mismatch_assumed.txt).
- vcm for g2-slot (vcmscan_v4_quick.txt): 1.0..1.25 V at 3.0 V, 1.0..1.5 at 3.3, 1.0..3.2 at 5.0, 1.0..3.6 at 5.5.
- Area breakdown sent to the coordinator (must stay ~3190 um2 drawn; tree 381 and caps 200 could move).

## 2026-12-01 evening / 2026-12-02

- Coordinator: vcm 1.12 V (1.08..1.15); window at vcm 1.08..1.15, vref 0.48..0.82, 45 joint corners >= -0.37..+0.40 V at
  every supply (vcm108scan_v4.txt). Limit change agreed: INL <= 2 mV over +-0.35 V at every supply.
- Keeper KP back-annotated from l1-nmos-arrays (two 1u/25u in series); behaviour unchanged; sheets regenerated, 8/8.
- Acceptance deck of g1-test-decks on the design (deck_design/): 92 rows, 49 pass, 6 fail, 37 Error. My first SUMMARY
  entry said "49 of 55 pass", counting only rows with a verdict; corrected (commit 93558f0).
  - Deck bug 1: cload*1e-12 on a value CACE already gives in farads: loads 5e-25 F (ac) and 1e-27 / 5e-25 F (tran).
    The deck's CM "equivalent" margin 46.4 deg = my no-load value (45.4); at 0.5 pF 71.3 deg (loop break) and 70.6 deg
    (the deck's Hc method on my bench, sf / res_ff / 125 C).
  - Deck bug 2: 7 groups have no operating point under `.options abstol=1e-15 gmin=1e-15`. Test on the tran template
    (ss, -40 C, 3.0 V): gmin relaxed, abstol 1e-15 kept -> "Timestep too small ... vcm#branch" at t = 0 in 1 s.
    Both at defaults: timing run in progress. Reported to g1-test-decks.
- Plan change (coordinator): wide pads, the whole amplifier stays in the pad; s2d_core.spice marked unused.

## 2026-12-02

- Deck transient stall bisected on the deck's tran template (ss, -40 C, 3.0 V), xschem netlist: options (reltol,
  gear / trap, savecurrents, gmin, abstol at defaults) do not help (stall at ~0.2 ns); source netlist: 20 s; xschem
  netlist without the FET junction parameters: 19 s; xschem netlist with the two cap_nmos_06v0 loads linear 0.22 pF:
  7 s. A charge-based B-source form of the PDK's C(v) gets to 74 ns and stalls at outp. Conclusion (with l2-input-pad):
  simulate transients with linear loads (lincap model); the design keeps cap_nmos_06v0.
- g1-test-decks fixed the load unit (cload) and removed abstol / gmin from the templates (6b5a4d9, in migration).
- Back-annotation of l2-input-pad (BACKANNOTATION.md) applied, sheets 8/8; wiring 170 fF / 52 fF in the benches.
  Typical checks in v5_backannotated/.
- Deck rerun on design (full) and lincap (enable, tran) in progress.
- 5 V INL check (v5_backannotated/inl_5v_check.txt): 6.0 / 6.4 mV over +-0.758 V at vcm 1.2 V (5.0 / 5.5 V), 0.11 /
  0.13 mV over +-0.35 V; at vcm 1.6 V 0.2 mV. Limit question, sent to the coordinator.
- pexlincap model (03ff971): extracted netlist with linear load caps.
- Full design deck (--model design, all groups) stopped by the 2 h time limit inside enable_params (cap_nmos_06v0
  stall); run folder RUN_2026-12-02_03-28-21, flow log deck_v5/design_full_run_stopped_flow.log (if present).
- Deck rerun split (deck_v5/): design without enable/tran 447 s: 77 pass, 6 fail (INL 43.3 mV dc_3v3 at 3.0 V ss
  -40 C; INL 19.9 mV dc_5v0 ss 125 C; window_3v3 / window_5v0 ends), 0 error. CM phase margin now 70.9 .. 79.2 deg
  (cload fix). lincap enable+tran 69 s: 9 pass (t_on 0.96 .. 1.27 us, settle <= 328 ns, CM dev <= 46.2 mV of 50).
- pexlincap: first run 4 s, all error: "device already exists" (linear cap named C4, taken by the extraction) ->
  make_lincap.py names them Clin_*. Second run: tran 4 pass; enable 7 of 18 conditions without value (6 timestep
  too small at t = 1.0003 us, one names d.xdut.xpex.d2#internal = CDM diode; ff -40 C 5.5 V stopped by hand after 22
  min CPU). Finished ones: t_on 0.69 .. 1.16 us, Vc_min down to -16.9 V (not physical). deck_v5/pexlincap_enable.txt.
- Fault group, fault 2: 1.6 .. 3.9 kA pad current = ideal pad source into the forward pad diode, DVDD 1 mOhm to 0 V.
  Bench artifact, report-only row (deck_v5/fault_params_design.md).
- Committed c62b1e6 (results design / lincap / pexlincap, SUMMARY.md deck section, README).
- Coordinator: migration has g1-test-decks' iref compliance clamp and fault 2/3 through 1 kOhm. Merged migration
  (217993d, clean); pexlincap regenerated from l2-input-pad's new extraction. Rerun (deck_v5/after_clamp/):
  lincap enable+tran 9/9 (84 s); pexlincap enable+tran 9/9 (147 s; enable 1.06 .. 1.60 us, CM glitch -0.12 .. +0.52 V,
  the clamp removed the extracted enable stall); design without enable/tran 77 pass / 6 fail / 0 error (333 s, same 6
  window fails); fault 2 now 2.5 .. 4.7 mA. Design enable/tran with the clamp (--tag clampcheck, 15 min cap): enable
  18/18 abort in the first ns (Timestep too small, vcm#branch), tran 0/36 finished: cap_nmos_06v0 limit stands
  (deck_v5/clampcheck.txt). Committed a3435f9. Round trip 8/8 and dc.py 3.3 typical reproduce after the merge.
- Coordinator accepted g2-input-pad by rerun and merged it. Then: g1-test-decks' fallback fix on migration (145d268);
  merged (fast-forward to 460b72b), reran design (17 groups, 340 s), lincap and pexlincap enable+tran (82 / 151 s):
  counts unchanged (77/6/0, 9, 9); all per-condition tables identical except window_5v0 run_05 (ff, 5.5 V, -40 C)
  Vin_min 0.000 -> 0.758 V: template artifact, err crosses 1 mV inside the first sweep step (1.145 mV at u = -0.758,
  0.964 mV at -0.748), meas "out of interval", fallback sets the centre. deck_v5/fallback/. Committed b3fa81d.
- Coordinator: vref range for INL <= 2 mV over +-0.35 V at vcm 1.12 V (replica-bias limit proposal). vrefscan_inl.py
  (bbcf390), 669 s, vref_inl/. Ranges: lower edge < 0.10 V at -40 C, 0.12 .. 0.13 V at 27 C, 0.35 .. 0.37 V at 125 C;
  upper 1.15 / 1.20 / 1.28 V at 3.0 V, 1.43 .. 1.58 V at 3.3 V, > 1.60 V at 5 V. Slot bands: worst INL 0.87 mV.
- Owner (via coordinator): drawn xschem sheets. Skill xschem-analog-schematic loaded. IHP templates from
  sg13cmos5l_cm_ip__single2diff2single claude/c5-slot7-schematics 2c1903e (identical on c3/slot7-stage-a), rendered
  with gf180 stand-in symbols (same FET pin geometry). s2d_mpdda / s2d_mpdda_pd ported (port_ihp_sheet.py), other six
  drawn (draw_xschem.py). Fixes on the way: sa/sb need lab_wire; cap gates and vbn-to-dummy route; IHP dummy block and
  stubs removed; TPN/TNN D/S swapped in the IHP sheet (mirrored rot 2 flip 1). Round trip 8/8 (xschem_drawn/
  check_xschem.log), negative test n1 -> n9 fails with 2 differences. PNGs xschem_drawn/*.png. Committed d2d92dc.
  Not touched: testbenches/xschem/*_tb_dc.sch and verification/cace/templates/*_tb_input.sch (stale October files,
  already listed in SUMMARY open problem 6) place the top symbol, whose pins changed.

## 2026-12-03

- Coordinator (owner, migration e14b7995): split the input pad per l2-input-pad SPLIT_PROPOSAL.md (d5a19fc7). Merged
  migration (incl. the owner's hand edit e218eb73 of the top sheet; round trip still 8/8). Netlists: pad part
  gf180mcu_IOPadSingle2Diff.spice (Xp, XA1 XA2 XF1 XF2, Rsub: not in the proposal, kept in the pad part), s2d_slot.spice,
  s2d_sys.spice; unsplit moved to netlist/source/unsplit/. Sheets: pad part and s2d_sys drawn (draw_xschem.py),
  s2d_slot derived from the drawn s2d_mpdda (split_sheets.py; bugs on the way: a loop variable shadowing the element
  list; label-ended buses trimmed away; a bus piece ending on the new vss riser shorted x to vss -> buses merged).
  Owner's top sheet kept in schematic/xschem_unsplit/. Checks (xschem_split/): 10/10 sheets, unsplit 1/1,
  check_split.py --sheet: 89 devices, 59 nets, 0 mismatches (source and sheet); negative test 8 mismatches.
  dc.py with s2d_sys as DUT = unsplit (gain 1.99653, INL 0.5444 mV). Sim scripts now include the unsplit netlist.
  Deck --model design needs the DUT switch to s2d_sys (g1-test-decks). Committed 98cbd21c.
- Coordinator (owner: input range too small): cost estimate sent, no design work. From vcmscan_v4_quick / vcm108scan /
  SUMMARY 4: A (vcm rising with supply, amp unchanged) meets 3.3 V -0.53..+0.59 (vcm 1.3) and 5 V ~+-0.80 (vcm 1.6),
  0 h schematic, 2-3 h confirmation, needs vref >= ~0.8 V at 5 V; B (floor/ceiling) 7-8 h, s2d_slot layout, high risk,
  5 V still floor-limited at vcm 1.12; C1 vcm = 0.37 DVDD divider in s2d_slot 3-4 h, marginal. 3.0 V stays ~+-0.4
  at any vcm (0.7 V output span). Recommended A.
- Coordinator: input window with g2-slot's vcm law (range_vcmlaw/): 3.0 V +-0.39..0.43 (floor), 3.3 V -0.48..+0.50 (meets), 5 V +-0.758 needs vref ~1.0 V (pad >= 0.05 V; at vref 0.758 -0.71..+0.73).
- g2-slot: vref band at the vcm law (range_vcmlaw/vrefscan_law.txt): 0.48..0.66 inside at 3.0/3.3 V all temps (worst 0.96 mV); 5 V INL fine, but pad 0 V not reachable (0.05 V) and 1.515 V needs vref >= ~0.78 V.
- Owner, ~12:15 UTC: keep today's design (vcm ~1.12 V fixed, vref = fold-node replica); limit INL <= 2 mV over +-0.35 V at every supply (LIMIT_CHANGES, migration e9823d06). The vcm-law scans in range_vcmlaw/ stay as reference only.

## 2026-12-04

- Owner (via coordinator): running log and chat log exported through 2026-12-04 16:10 (Europe/Berlin). Chat log
  header names no model; model identifiers and the email fragment redacted; no reasoning trace. State: split
  (98cbd21c) accepted, merge into migration waits for the deck's DUT switch to s2d_sys; owner kept today's design
  for the input range (limit INL <= 2 mV over +-0.35 V). Nothing open.
- 12 Dec: the owner confirmed directly in this session that his e-mail address may be published; chat log re-exported with the address left in (model identifiers stay redacted).

## 2026-12-12

- Owner (via coordinator, then directly): why did the input pad's differential range shrink from IHP to gf180?
  Analysis only. IHP results read from tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single claude/c5-slot7-schematics
  (window_params.csv, README). One op-point check (diff_range/why_range.py, ~1 min): at 3.3 V tt 27 C vref = vcm =
  1.2 V gf180 u -0.62..+0.655 (1 mV) vs IHP -0.72..+0.74; same deck at 3.0 V ss: gf180 u -0.31..+0.34 vs IHP
  -0.48..+0.56. Cause: ceiling (outputs = gates of PMOS F units) about 0.25 V lower, 6 V PMOS |Vgs| 0.99 (tt) .. 1.20 V
  (ss -40) at 5 uA; floor 0.05..0.1 V higher (CX W/L 5 vs 10). DIFF_RANGE_ANALYSIS.md, commit 50ab1c75.
- 12 Dec, owner: stab at NMOS-input feedback units. diff_range/nmos_unit_headroom.py: an NMOS input (W20 L1 nf2, bulk vss, source 0.35 V) needs Vg 1.01 .. 1.44 V at 5 uA (ss -40 C worst), above vcm 1.12 V: incompatible with the fixed vcm and with the output pad's input-CM window; only the floor lever helps at fixed vcm. Estimate sent.
- 12 Dec ~22:00 UTC, owner: "Lower the floor. I need a finished design in 12h." Floor redesign at vcm 1.12 V (floor/).
  Variant harness floor/floor_sweep.py (regex subs on a copy of netlist/source; window 2 mV, 15 corners, vref 0.65):
  sweep1..3.txt. Doubling sinks without BN broke the currents (gain 0.36..2.08) -> sinks and BN scaled together.
  Chosen c30_n2_b6: CX/CY/CXC/CYC 30u/3u nf2, sinks + BN x2 in W, BNC L 15 -> 6. v6 battery started, then:
  accept 3.0 V CM error +27.3 mV (sf res_ss -40, limit 30). cm_sweep1.txt (variants on the pre-resize worktree):
  BNC alone +39 mV at every corner (sinks at lower Vds than BN). Fix: BN cascoded by BNK (gate vbnc);
  lvc_test.txt: BNK 6u/3u -52 mV, 12u -17, 20u -10, 30u (= one CX) -7.3 mV typ, spread -14.2..-0.6; BNC L5 on top
  +0.02 V window but gain 1.9914 (rejected). v6 battery stopped; v7 = c30_n2_b6 + BNK 30u/3u nf2 (run_v7.sh, v7/).
  Pushed af16c5f7 (netlists, sheets, lincap, models -> unsplit include, make_lincap pex guard), then SUMMARY sec. 9.
  v7: window 3.0 -0.43..+0.46, 3.3 -0.63..+0.65, 5.0 -0.63..+0.65, 5.5 -0.63..+0.64 (0 fails); accept all four
  supplies pass (gain >= 1.993, CM -16.6..+6.1 mV, BW >= 1.34 MHz, ten <= 1.67 us, INL05 <= 0.52 mV at >= 3.3 V,
  4.83 mV at 3.0 V); loop PM dm >= 86.2, cm >= 58.8 deg, DC >= 55.8 dB; MC200 offset sigma 6.8, -19.8..+14.4 mV
  (all inside +-20); stress <= 5.50 V; vref lower end at 125 C 0.14 V (was 0.35). checks 10/10, 1/1, split 90 dev 0 mism.
  Sheet picture floor/bias_diodes_bnk.png. Full deck on lincap: floor/v7/deck_lincap.log.
- v7 full deck (lincap, all 19 groups, models fixed to the unsplit amplifier): 90 pass, 2 fail: INL +-0.35 V at 3.0 V
  ss -40 (dc_3v3 at default v_ref 1.2 V, above the INL band 1.14 V; same in v5) and Vcm_dev 56.1 mV (3.0 V, no load,
  vcm = vref = 1.2 V; measured against vcm, includes the static CM error, v7 -24 mV there). tranop_cases.yaml: 47.6 mV
  at vcm 1.12 / vref 0.65. trim_test.txt: CM about 8 mV per 1 % sink current; BN 12.6u +42 mV; BN 12.15u centres it
  (-3.5..+10.7 mV at 1.12; -11 mV at 1.2/3.0 ss). Applied (v8, BN fingers 6.075u). Trim commit pushed before the v8 run.
- v8 battery (run_v8.sh, v8/, incl. deck): window 3.0 -0.42..+0.45, 3.3 -0.65..+0.67, 5.0/5.5 -0.65..+0.66; accept
  gain >= 1.992, CM -4.0..+19.6 mV, BW >= 1.34 MHz, ten <= 1.67 us; PM dm 86.0 cm 58.2; DC 56.6 dB; MC offset
  sigma 6.8 (-19.7..+14.3), CM mean +0.7 (-37.7..+41.2); stress 5.50 V; vref band low end 125 C 0.14 V.
  Deck lincap: 91 pass, 1 fail (the v_ref 1.2 INL row). tranop: Vcm_dev <= 38.0 (op) / <= 46.4 mV (1.2/1.2).
  Pushed 3510adf9 (SUMMARY sec. 9, DEVICES v6, deck results).

## 2026-12-13

- Coordinator (owner-approved run): vref 0.81 / 0.83 / 0.85 V at 125 C (g2-slot replica gives 0.787..0.841 V at 125 C).
  Branch fast-forwarded to migration merge 54a0d32e. scripts/sim/rangecheck.py (repo copy of the window check, CLI),
  accept.py optional temperatures; docs/migration/g2-input-pad/vref125/run.sh (398 s). Result: inside, 0 fails; window
  unchanged by vref (3.0 V -0.560..+0.595, 3.3 V -0.650..+0.660, 5.0 -0.650..+0.655, 5.5 -0.645..+0.650), gain >= 1.9965,
  BW >= 1.450 MHz, INL +-0.35 <= 0.30 mV (v8 vrefscan). JSON in vref125/. Commit 5428e9ef (+ header fix).
- Coordinator informed (send_message): vref 0.85 V at 125 C inside, commit 67dd4c07, table per supply. Branch
  claude/g2-input-pad last commit 67dd4c07 (2026-12-13 01:39 UTC); no further design work after it.
- Owner on 13 Dec (via coordinator): floor redesign 3510adf9 merged into migration as 54a0d32e; this branch fast-forwarded
  to it before the vref check. Open hand-offs as sent on 12/13 Dec: l2-slot re-lays s2d_slot (sinks, 5 cascodes,
  BN 12.15u / BNK / BNC, dummies MDS1 / MDS2, LVS netlists); g2-slot pad_ref_rb and s16_core keep the v5 cascode /
  BNC copies (owner: replica BNC back to 1u/15u, the pad keeps 1u/6u); g1-test-decks: dc_3v3 / tran at v_ref 1.2 V,
  --design-top s2d_sys.

## 2026-12-14

- Owner (via coordinator): handover to Tim has happened, harness frozen. State tagged at gf180_cm_slot16 d5da800:
  frozen at handover/slot16-d5da800/g2-input-pad (67dd4c07). This RUNLOG and the chat log re-exported (full session,
  plus the one subagent transcript, the 1 Dec fork "Draw xschem schematics for input pad"); no design work, no new runs.
- frozen at handover/slot16-d5da800/g2-input-pad
