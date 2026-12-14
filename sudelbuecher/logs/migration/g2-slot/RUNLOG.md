# RUNLOG of the session g2-slot (gf180mcuD migration)

Design repository `tatzelbrumm/gf180_cm_ip__single2diff2single`, branch `claude/g2-slot` (from `migration` at
`18a380e`). Task: `docs/launch/G2_slot_TASK.md` on `migration`. Tool outputs cited here are copied next to this file
(`outputs/`) at each milestone; the design branch keeps them in `docs/migration/g2-slot/results/`.

## 2026-12-01

**15:00 Setup.** Branch `claude/g2-slot` fast-forwarded to `migration` `18a380e`. `pip install --break-system-packages
docopt-ng`, `export USER=root`. Read only, cloned anonymously to `/home/user/ref`: IHP design (`claude/c4-replica-bias`),
`sg13cmos5l_cm_slot7`, harness fork (`custom_padframe`), `gf180_cm_slot16`, harness IP `gf180mcu_ocd_ip__analog_switches`
(`c21d8c0`) and `gf180mcu_ocd_ip__biasgen` (`96a93f8`).

**15:05 Interface facts (verified).** slot_16 pins read from `gf180_cm_slot16` `final/gds/slot_16.gds` with KLayout (63
labels; the 13 pad nets on 42/10 at x = 2.24 um). Pads' supplies from the harness padframe template
(`scripts/gf180mcu_padframe_template.v` lines 112-131): DVDD = vdd5v0, DVSS = vss5v0, VDD = vddd, VSS = vss3v3. Harness
document (`doc/gf180mcu_chipalooza_harness.pdf`, via pdftotext): per-slot power gates on vdd5v0 and vdd3v3 (< 1 Ohm),
one continuous 5 V domain, grounds not separate.

**15:10 INTERFACE.md pushed** (`docs/migration/g2-slot/INTERFACE.md`); coordinator and both pad sessions messaged.
Decision: all slot analog on vdd_5v0 (= the ring behind the gate); en_3v3 made from the 5 V domain; pads must switch off
on en_3v3 low alone (both enables ~0 V when the slot is unpowered).

**15:15 OA core.** IHP `oa_core_pd` (from `bias_tree_pd/netlist/source/bias_ref_pd.spice`) ported to nfet/pfet_06v0.
Failures and fixes: param name `ln` collides with the function ln() (renamed); M10 at 180 um exceeds the 100 um bin (unit
finger 10 -> 5 um). First OP 2.69 uA: triode pair MCS/MCL L 30 -> 17.5 um gives 4.96 uA. Corner sweep (60 points)
showed headroom failure at 3.0 V in ss / fs: 1.74 uA at ss / -40 C / 3.0 V (stacked PMOS diodes need 2 V_SG). PMOS unit
2u/8u -> 4u/4u, cascodes 0.5u/2u -> 1u/1u: ss / -40 / 3.0 V within 1.4 % of its 5.5 V value.

**15:25 Distribution.** First version as IHP (NMOS input diode, NMOS -> PMOS remirror, PMOS outputs, PMOS series
switch): outputs rose 5 % from 3.0 to 5.5 V (channel-length modulation of NM and PO with V_DS following vdd).
Restructured: outputs are cascoded legs of the selected core's own PMOS mirror (one OA leg + one BG leg per output,
drains joined); selection = which core is enabled. Supply dependence 0.3 .. 1.4 %. Spare output dropped for area.

**15:30 Replica bias.** IHP `pad_ref_rb` (tree, vcm_rb, vref_s2d_rb, bypass) ported 1:1 to 6 V devices (provisional
until the pads publish). `cap_nmos_06v0` has 0.26 fF/um2 at 0.5 V (model formula) -> bypass as `cap_nmos_06v0_b`.

**15:35 DEVICES.md v1 pushed**, area estimate: about 28k um2 for 17k um2 under the art; proposal (bypass capacitors
and switches outside the box) sent to the coordinator.

**15:40 Simulation driver bug.** `simlib.header()` started the deck with `.include design.ngspice`, which ngspice
takes as the title line, so design.ngspice was not read. Fixed (title line added); spot checks identical to 4 digits
(its parameters equal the library defaults), all sweeps rerun anyway.

**15:45 Control and top.** `s16_ctrl` (behavioural mode decoder, harness `analog_switch_small` / `sw_lvl_shift` as
stand-ins, 6 V inverters for en_3v3), `slot_16`, behavioural pads. Convergence: (1) behavioural `.func` with node
arguments is not allowed in ngspice; (2) a loop of 0 V same-net sources between testbench and slot; (3) discontinuous
B-sources (smoothed); (4) nonlinear MOS-capacitor model at the enable edge: `.option rshunt` needed. rshunt = 1e10
moved vcm by 160 mV at ss / 3.0 V: the replica's averaging node m (three PMOS diodes in series) sits in deep
subthreshold with 6 V devices at a 3.0 V ring, picoamps move it. rshunt = 1e12 gives 0.950 V (block alone 0.945 V).
Recorded as a design weakness (junction leakage at 125 C).

**15:50 Bandgap.** ClassABBiasBG ported to 6 V devices, ppolyf_u_1k, branch current 5 uA (resistors halved). First
try: 5.26 uA but -9 % over temperature; R0 49.2 -> 34 um, R1 x 1.22: 4.88 .. 5.03 uA over -40 .. 125 C (typical, 3.3 V).

**15:41 - 17:00 stopped** (account usage limit, all sessions; coordinator message of 17:06).

**17:10 Resumed.** Merged `migration` (160eb85). Interim runs had finished: modes correct at 3.0 ss / 3.3 / 5.0 / 5.5 ff
except `ext`, which aborted. Output pad (message 15:39) gave a preliminary vref window; input pad DEVICES.md v1 read.

**17:20 Replica v2.** `pad_ref_rb` re-synced to the input pad's DEVICES.md v1 (tails 20u/4u nf2, CX 10u/2u, BP density,
BNC 1u/15u). Resistors to `ppolyf_u_1k_6p0` (model identical to `ppolyf_u_1k`). `ext` case: nonlinear
`cap_nmos_06v0_b` model stops the transient (timestep too small at the enable edge), max step and shunt values did not
help; slot-level decks now inline the bypass as linear 2.0 fF/um2 capacitors (default case equal to 5 digits).

**17:40 DEVICES.md v2** (0c6abd5): bandgap estimate 6.8k um2 pushed the under-art total to 18.5k; NA / NB 20u/20u ->
10u/10u (DC unchanged to 0.1 %): 16980 um2 for 17000.

**17:50 Checks.** Replica corners: vcm 1.10 .. 2.18 V, vref 0.48 .. 0.82 V; at 3.0 V vcm max 1.320 V is 20 mV above the
output pad's preliminary edge (sf / ff, 125 C). Criterion 2 (`devv.py`): no device above 5.5 V; near-minimum-length
switches saw the full supply -> all 6 V switches L = 1 um, rerun unchanged. Criterion 3 (`crit3.py`): unpowered slot,
pad net at 5.5 V through 1 kOhm: 4.6 mA into the dead vdd_5v0 via switch diodes. Monte Carlo: OA sigma 9.9 % absolute,
leg-to-leg 0.7 %; BG 1.5 %; replica vref sigma 30 mV OA-fed but 5.2 mV ideal-fed (it is the OA current's spread;
enlarging the replica's BNC / SF / PBNC did not change it, 28.7 .. 29.8 mV).

**18:10 SUMMARY.md** (44e64ff) with the first criteria, the acceptance table, open problems and the rerun commands.

**18:20 Glue cells.** `macros/glue` on `migration` (xgate, level_shift_5v, hv_inv_1, no README): `hv_inv_1` replaces my
en_3v3 inverter stand-in (slot results unchanged); `level_shift_5v` is the same latch as `sw_lvl_shift`, so the
fail-safe gap stays; `l1-logic-macros` told what the slot needs.

**18:30 Start-up / PSRR, well leakage.** `startup_psrr.py` written. n-well junction leakage on the averaging node (old
vcm design) at 125 C: -20.5 mV worst (`rb_well_leakage.txt`).

**18:40 vcm redesign.** Coordinator's LIMIT_CHANGES (17:25): vcm constant 1.15 V, 1.1 .. 1.2 V over corners and
3.0 .. 5.5 V. IHP band-centre replica gave 1.10 .. 2.18 V. New: vcm = I_BG x RVCM (216 um ppolyf_u_1k_6p0) via the
unit OTA. Bandgap retuned for flat I x R_unit (R0 34 -> 24 um, R1 x 1.2: span 0.42 % over -40 .. 125 C). BG core always
on; BG distribution legs switched by TSN / TSP / SPU; mode block gets `bs`. Result: vcm 1.118 .. 1.182 V over all 60
joint corners (constant ideal 5 uA: 0.829 .. 1.432 V); BG tracking I x R_unit +-2.9 %. MC: vcm sigma 19.4 mV.

**19:00 DEVICES.md v3** (c3268af): under-art 17.9k um2 -> RVCM and CB moved outside with the bypass: 16.6k um2.

**19:15 SUMMARY.md rewritten** (ac06585). Not run: g1-test-decks' CACE decks (no CACE in this container; the
pad_ref_rb deck's pin list lacks ivcm).

**19:30 Environment repair.** `bash scripts/env/repair_setup.sh` (coordinator's script, read first): APT_OK, MAGIC_OK,
NETGEN_OK, CACE_OK (2.11.0), REPAIR_DONE 62 s.

**19:35 g1-test-decks decks on the design.** `pad_ref_rb`: first run all "Error" (the deck header loads no bipolar
models; the bandgap in my wrapper needs them) -> `.lib ... bjt_typical` in the generated model; rerun: vcm passes all
IHP bands; fails: Ib 32 uA vs 25 uA (wrapper includes the bandgap core), vref IHP temperature bands, mismatch rows (IHP
vcm band). `en_ctrl`: sel_bg failed in case 3 (deck: selection independent of enable) -> `bs` no longer gated by
enable (harmless); rerun: all functional rows pass; static current in case 4 (vdd_3v3 off, vdd_5v0 on) 66 uA: the
shifter latch, open problem 1. Limits not changed.

**19:55 vcm recentred.** LIMIT_CHANGES revised 17:57: vcm 1.12 V within 1.08 .. 1.15 V. RVCM 216 -> 209 um:
1.082 .. 1.144 V over all joint corners (bbf8984).

**20:20 Slot modes rerun** with vcm 1.12 V (default vcm 1.085 / 1.098 / 1.124 / 1.141 V at 3.0 ss / 3.3 / 5.0 / 5.5 ff;
all modes as before; c68d11d).

**20:35 Top sheet.** `scripts/g2slot/gen_slot16_sheet.py` writes block symbols and `macros/slot_16/schematic/xschem/
slot_16.sch` from the netlist (labels on every pin, PDK nfet_06v0, 0 V same-net sources); `check_slot16_sheet.py`
netlists it with xschem and compares: 28 instances, MISMATCHES 0 (32d8ea1). Headless SVG export gave an empty file (no
display); not pursued.

Open at this point: input pad's vref (asked), the shifter fail-safe (l1-logic-macros), vcm margin 2.4 / 5.7 mV, the
round-trip deck with the real pads.

**20:40 Area with the drawn cells** (three L1 PRIMITIVES.md): my blocks ~15700 um2 of bare cells for the 17004 um2 strip
(92 % before routing): does not fit; the x2.2 estimate was optimistic for long thin cells (oa_triode 113.6 x 7.5 um).
Proposed, accepted by the coordinator (18:07 message): the bandgap group goes outside the box.

**20:45 Back-annotation and bus protection.** MCS / MCL nf 2; replica NI nf 5, NBP nf 2, SF nf 2, BD / BM nf 4; bandgap
R1A / R1B / R0 / RC and RVCM as chains of 1 x 7.90 um stripes (32 / 29 / 3 / 9 / 26): vcm 1.088 .. 1.149 V over joint
corners, flat over temperature (same stripe); BG tracking against the pads' 4 x 36.3 um unit +-3.1 %. Bus resistors
RB0..RB3 50 kOhm: unpowered slot, bus at 3.3 / 5.5 V: 49 / 90 uA (crit3.py extended to the bus pins). Testbench meter on
the buses 100 MOhm (1 MOhm reads 5 % low). devices_table.py: empty-line parse bug fixed.

**23:03 Worker restart**, then (coordinator's queued messages): bandgap MS1 drawn 0.36 / 60 um has no model bin
(`could not find a valid modelname` for L 60 um) -> 2 x 0.36 / 30 um in series; start-up -0.29 .. +0.57 us. Sheet
generator now places the bus resistors (ppolyf_u_1k_6p0 symbol, pin order M P B): 30 instances, MISMATCHES 0.
v4 pushed (cd9e1fb); l2-slot and coordinator told.

## 2026-12-02

**04:53 Resumed** (coordinator: l2-slot blocked on the control row). Merged `migration` (fc64ff5).

**05:00 Gate-level control.** `s16_mode` from 22 glue gates (std_inv_2 / nand2 / nor2); `ls_up_fs` (claude/l1-logic-macros
f0f2940, not yet on migration; 108.4 x 27.5 um, static <= 38 nA, rise 5.3 us at in = 3.3 V) for every 3.3 -> 5 V crossing;
`xgate` replaces `analog_switch_small` (its sw_lvl_shift latch is not fail-safe). First draft fed the master shifter from
the `enable` pin directly (high with vdd_3v3 off) -> through two std_inv_2 on vdd_3v3. Glue include
`standins/glue_cells.spice` cut from each cell's netlist (each carries the whole Avalon library).

**05:30 Checks.** Mode comparison gate vs B-source, 12 cases x 4 supplies typical: functional values equal within 2 mV;
vdd_3v3-off case now fully off (< 10 nA). Sheets s16_ctrl / s16_mode / s16_ls5 generated (`gen_ctrl_sheets.py`):
46 instances, 0 mismatches. en_ctrl deck: vdd_5v0 static passes; fails: vdd_3v3 static 1.14 uA (ff 125 C, vdd_3v3 3.6 >
vdd_5v0 3.0, hv_inv_1 crowbar) and disable delay 1.39 us (ls_up_fs fall). Netlist + pin list sent to l2-slot and the
coordinator (d3d0896, d50e488).

**06:30 Ramp glitch.** `scripts/g2slot/ramp_glitch.py` (vdd_3v3 off, enable high, vdd_5v0 ramped in 1 / 100 us, 5 corners,
3.3 / 5.5 V): baseline (f0f2940) fs 100 us case vcm / bus 0.60 V, vdd_5v0 peak 44 uA; with ls_up_fs 51ae119 <= 0.026 V,
0.23 uA (18096f2, 6ef9445). The 1 us ramp leaves 0.53 / 0.84 V on bus0: capacitive coupling onto the floating test pin.

**07:30 Final ls_up_fs (19fbd78, pins vddh vss in in_b out out_b).** s16_ls5 = std_inv_2 + ls_up_fs; sheets 47 instances,
0 mismatches (a93a092). Reruns (90e3e9b): modes unchanged functionally, vdd_3v3-off 2 .. 9 nA; glitch as 51ae119; en_ctrl:
disable delay 3 ns (passes, was 1.39 us); vdd_3v3 static 1.16 uA fail unchanged (hv_inv_1, case 2); **new fail vdd_5v0
static 2.32 uA (limit 364 nA)**: one ls_up_fs with in high draws 0.37 uA typ / 0.58 uA ff -40 C at 5.5 V (XN1 against the
leaker chain), 4 shifters high when enabled. Cell bench agrees (476 nA at 5.0 V). Reported, limit not changed.

**08:00 Accepted, cleanup.** Coordinator accepted the control by rerun (494bbee on migration) and moved both en_ctrl static
rows to LIMIT_CHANGES (3 uA proposed for the enabled vdd_5v0 current); SUMMARY marks them "limit proposed, owner" (2808e20).
l1-logic-macros offered a weaker leaker (options a/b); I recommended keeping the cell (3 % of the slot's enabled current,
full fail-safe margin), coordinator: no circuit change. Merged migration (ls_up_fs now in macros/glue/ls_up_fs); glue include
from there (sha 0cc6df19910921e1 unchanged), /var/tmp symbol path dropped; sheets 47 / 0 with the temp dir moved away (c01c63b).
Standing by.

**08:50 Deck fallback fix.** Merged migration (460b72b, g1-test-decks fallback fix). Reran en_ctrl and pad_ref_rb on the
g2slot model: en_ctrl 12 / 3, rows identical; pad_ref_rb 38 / 7, same rows, values moved because the committed summary was
stale (a8a66e1, before the vcm recentring and v4): vcm 1.088 .. 1.149 V. Round trip: no g2slot model (DUT = both pads).
SUMMARY 4a and 7.2 (db161f0).

**12:54 Owner decision: no ls_up_fs; infrastructure shifters only.** s16_ls5 = std_inv_2 + level_shift_5v wired inverted
(power-up high = off) + hv_inv_1 on vdd_5v0 (038cc26a; sheets 48 / 0). Slot decks now ~9 min each (Newton chatter on the
latch node inside the slot; the cell alone converges), so slot_modes / ramp_glitch got G2_JOBS / G2_TIMEOUT.
Results (SUMMARY section 8): modes unchanged at all four supplies; 3.3 V loss while enabled holds ON (34..36 uA, vcm /
vref driven, buses driven in mon); ramp_glitch 18/20 off, but typical 3.3 V 1 us ends with all latches mid-supply
(1.08 mA, probe deck) and ff 5.5 V 1 us comes up on; en_ctrl 13 / 2 with a new 4.12 mA fail (vdd_3v3 off, -40 C: the
floating latch node sits at the leakage balance). Keeper study (keeper_cost.py): 4 x 0.5/50 um fixes it at 50..578 nA
per on-bit. Reported to the coordinator: options A (keeper) / B (ls_up_fs) / C (rule only). Waiting for the decision.

**18:45 Drawn xschem sheets (owner's request via the coordinator).** Skill xschem-analog-schematic: netlist first, IHP sheets
(sg13cmos5l_cm_ip__single2diff2single, claude/c4-replica-bias, read-only clone) as templates. port_sheets.py swaps IHP devices
for gf180 ones at the same positions (same MOS pin geometry), trims what deleted devices leave, edits per block (sheet_specs.py);
draw_logic.py for the logic and top sheets (columns, neighbour nets wired, long nets labelled, xschem round trip until clean).
Pitfalls found: trimming every dangling wire cuts rails (now only from deleted pins); xschemrc lacked xschem's devices library
(labels silently missing); another macro's std_inv_2.sym shadowed the glue one in my lookup (now in rc order); leftover IHP wires
under new devices (vcm_rb chain shorted to vss) - all caught by the compare. Result: 12 sheets, 0 mismatches (check_sheets.py),
renders in render/; symbols in IHP style (outline, no filled box, owner's remark). Owner: "reasonable starting point".

### 2026-12-02 ~19:15-20:00 — project top sheet and testbenches (coordinator)
Top sheet gf180_cm_ip__single2diff2single (slot_16 + both pads) drawn with draw_logic.py from a new source netlist
(netlist/source/), 0 mismatches at top level; slot_16.sym at 40-unit pin pitch. Testbenches tb_tran / tb_mode / tb_powerup drawn
by tb_sheets.py (sources in one bottom row, staircase wires, rails across the top, load right, code bottom left), each checked
instance by instance (0 mismatches, mutation-tested) and simulated from the xschem netlist.
Findings:
- The sm141064 moscap (voltage-dependent C) stops the transient at t=0: linear stand-ins 2.1 fF/um2, as in the slot decks.
- The pad symbol name clashes unit_r2 / gf180_cm_io__asig_out break the D2S pad in the combined hierarchy. Each pad's own
  checks miss it. Reported to the coordinator; scratch --padfix gives the round trip gain 0.997.
- With the D2S pad correct, enable edges give "timestep too small" in the D2S pad cell, so the round trip holds enable DC on.
Results: docs/migration/g2-slot/results/testbenches.txt (claude/g2-slot c0fe0141).

### 2026-12-02 ~20:40-21:40 — testbenches on the fixed pads (coordinator)
Merged migration (g2-output-pad: d2s_unit_r2, pad-cell symbol from macros/gf180_cm_io). The top now netlists with 34 subckts,
no duplicates, nothing missing, and both pads are identical to each pad netlisted alone. The merged S2D symbol moved its pins
(same order), so the top sheet was redrawn (0 mismatches).
slot_16 xschemrc: env(PDK)/PDK_ROOT defaults, and the caller's path proc is no longer overridden (the glue rc's $env(PDK)
failed when the rc was used alone, which was the source of the IS MISSING tap_2 / nand2_2 / nor2_2 reports).
Reruns from the sheet netlists, without patching:
- tran: gain 0.997, offset -0.35 mV.
- mode: +0.099 / +0.099 / -0.099 / +0.086 V; disabled 0.20 uA. It needed 1 us bit edges: with 1 ns edges the transient stops
  in the S2D ESD diode.
- powerup: off 0.014 uA, on 43.75 uA, latches hold 38.87 uA. At the default tolerances the enable after the 3.3 V ramp crawls
  (> 25 min), so reltol 3e-3 is used (85 s).
The output pad's Miller caps were already linear in these decks (2.1 fF/um2 stand-ins), so they do not explain the crawl.
--padfix removed. claude/g2-slot 3ce54ec3.

**~22:10** Power-up cross-check at default tolerances (60 min) agrees with the relaxed run to 4 digits (claude/g2-slot 6cdfdc7d).
Coordinator merged claude/g2-slot into migration. Standing by.

### 2026-12-03 ~01:45-03:00 — layout dummies on the sheets, per-block testbenches (coordinator, owner decisions)
Dummies (owner decision 4): added as a [D] frame to oa_core_pd, bias_dist_pd, bg_core_pd, vcm_rb and to their source
netlists (add_dummies.py). PMOS mirror ends copied from l1-pmos-arrays' committed cells (c33b0ab6: two W 4 L 4 nf 4 per
mirror, gate on the gate net; P0's partner D = G = S = vpg); NMOS pair / triode ends; resistor dummy stripes. 23 lines
added, none changed; 13 sheets 0 mismatches; testbenches unchanged (b62b57d9, c628af29, dab9aed8, 11839d6e).
Per-block testbenches (plan 7352f3dc approved): 11 sheets + run scripts + results + renders (454f3bd9). Lessons: a
regression window must come from the source run's full corner set (the bandgap's temperature window did not); a stand-in
must match today's neighbour (the 0.788 V bandgap value was stale); supply current in a transient is not static current
(DC sweep instead); a least-squares switch solve over loops mixes operating points (black-box residual instead).
Two proposed limits fail at one corner (LS-P1, CT-P1): kept, proposals sent.

### 2026-12-03 — s2d_slot in slot_16 (coordinator: "go for s2d_slot in slot_16")
Merged claude/g2-input-pad @ 98cbd21c (merge 9755f0bf). slot_16 gets XS2D (s2d_slot) on vdd_5v0 / vss_5v0 with iref = the
existing iout1 leg (now internal s2d_iref), en / vcm = slot nets, outp / outn = s16_an_0_outp / outn; new pins s16_an_0_vbp / x /
y; s16_an_0_iref / en_3v3 / en_3v3_b dropped (Vse0 / Vseb0 removed). Top, slot_16.sym, both sheets regenerated (0 mismatches).
Proof check_slot_split.py (imports g2-input-pad's check_split, unedited): PASS, 362 devices, 274 nets, 0 mismatches, supply move
declared on 49 devices; negative x/y swap FAIL 8. Two pitfalls on the way: ngspice-style 0 V joins are dropped by gen_xschem's
parser (made them JOIN leaves in temp copies, merged by union-find); a --sheet variant on xschem's flattened top failed on
naming (vector instances, the D2S pad flattened on one side only), so the sheets are covered by check_sheets + g2-input-pad's
check_split --sheet instead.
Testbenches: all signal numbers as before; I(vdd_5v0) 43.75 -> 98.2 uA (core moved), slot 5 V + ring 434.021 vs 434.022 uA
before. Slot 5 V off, ring 5.5 V: vbp undriven (0 V), x / y rise to the ring, 1.8 nA (2.1 nA before). INTERFACE.md section 2
rewritten for the 7 input-pad nets (+ N6).
Commits claude/g2-slot 0c4561a9 (integration, proof, INTERFACE) and e6ac9bcf (power-up). Power-up: with KLU the deck stopped
at 6.6 us in the vdd_5v0 ramp and the 140 us run timed out after 30 min; bisecting stop times (2 / 5.5 / 7 / 12 us) put it in
the ramp, and of five option variants (rshunt 1e9, trap, default tolerances, gmin, no KLU) only "no KLU" ran (12 us in 2 s,
the whole deck in 6 s). Off 0.033 uA, on 98.20 uA, after the 3.3 V drop 38.89 uA; ramp peak 8.48 uA = 23 pC of charging.
Reported to the coordinator (two messages).

### 2026-12-03 ~05:00 — primitive frames from l2-slot 7c94103e (coordinator: accepted list, draw now)
Coordinator accepted 0c4561a9 and e6ac9bcf by rerun; merge to migration waits for g1-test-decks' DUT switch. Frames drawn by
draw_frames.py: per frame the enclosed instance set on fd5d2c48 must equal the set on the current sheet; slot_16's l2s_do /
l2s_rbus move with their instances (s2d_slot column), the other 7 sheets take l2-slot's lines verbatim. 74 frames, 0 errors;
netlists before / after identical (8 of 8); check_sheets 0. Edge crossings and title overlaps sent to l2-slot (cc
coordinator). claude/g2-slot 9e23fa0c. SUMMARY: behavioural slot decks listed as out of date (g1-test-decks).

### 2026-12-03 ~05:10 — l2s_rbus dummies (coordinator 05:45, owner decision 4)
XRR0 / 1 / 6 / 7 (ppolyf_u_1k_6p0 1 x 50 um, all on vss_5v0, from l2-slot a6b25a33 l2s_rbus.spice) in slot_16 source and sheet,
stripe order around XRB0..3. check_sheets 0, tran / mode identical, split proof PASS with the four declared as later additions,
frames 74 / 0. l2s_rbus frame (7c94103e) holds RB only: new rectangle x 3117.5..3187.5, y -202.5..742.5 requested from
l2-slot. claude/g2-slot 6d458b1e.
**~05:25** l2-slot reran its frame list on 6d458b1e (0ac80fac): l2s_rbus now around RR0..RR7. draw_frames reads 0ac80fac:
74 / 0, nothing moved, netlists identical, check_sheets 0. claude/g2-slot b3769791. Standing by for the held merge.

### 2026-12-03 ~06:45-11:30 — slot benches after the split, devv blind spots, keeper decided
- g1-test-decks' patch (3802dea2) applied: 1e44b227. migration merged: 809e28ac, later 6a434ff7 (owner's oa_core_pd edit).
- slot_modes 3.3 typical: 14 / 14, identical to g1-test-decks' slot_modes_3v3_split.txt (2289080c; coordinator merged it).
- crit3 (72 decks, 41 min, crit3_par.py b05fcece): new pins x / y / vbp ~0 mA unpowered; vbp forced to -0.5 V powered draws
  2.9 mA (fault only, recorded). ramp_glitch: lsv latch-ups gone (not a fix), new s2d_slot coupling en_3v3 0.33 V / outp
  0.63 V on 1 us ramps. Both into the owner report.
- devv: three pre-existing blind spots found and fixed (meas names = node names; quoted parameter expressions hid the
  glue cells; standard cells not opened): 555 devices instead of 271 (96 / 103 in the old files). Worst 5.50 V = ring,
  3.3 V cells 3.30 V. SUMMARY criterion 2 corrected; ss 125 not rerun.
- Container restart mid-run: the bench chain restarted by itself; the usage-limit pause stopped nothing.
- Owner: no keepers; the power-sequencing rule is the protection (SUMMARY 8, INTERFACE 3), 2ef727b4.
- Heads-up: output pad split (owner 11:45); d2s_slot into slot_16 after g2-output-pad's sheets are accepted.
Lesson: a checker that reports a count must also say what it could not read; max() over NaN hid two of the three gaps.

### 2026-12-03 ~13:40-17:30 — XD2S (output pad split, option (c)), with two reversals and a hold
- Owner went G7 (13:42) and back to option (c) (~14:10; h-harness: 0x51 power bits only for the slot selected in 0x50,
  reset off). The option (c) work was saved as a patch during the G7 hold and re-applied unchanged.
- XD2S in slot_16, XP1 = 12-pin pad part. Proof check_slot_split_d2s.py PASS 466 / 331 / 0 (a / b swap FAIL 4).
  Found: two std_inv_2.sym with different pins (glue vs output pad); slot_16 rc must list the pad folder first.
  check_d2s_sheet.py compares d2s_slot's netlist in the slot / top / testbench hierarchies to the pad's own (glue-first:
  XI1 / XI2 silently unconnected).
- New behaviour: after a vdd_3v3 drop the output pad stays on (d2s_slot's shifter inputs now on the slot's vdd_3v3).
- KLU again: slot decks crawl after the output stage's enable delay (one deck > 3000 s, a 2 h run lost); no KLU: 14 cases
  in 23 s. devv: s2d_en's keeper midpoint without junction areas floats to 139 V without KLU; rshunt 1e9 in devv.
- Sequencing text: rule for vdd_5v0-always-on written, then removed; firmware requirements cited from OPERATING_LIMITS 1.1.
claude/g2-slot 6553b4a1.
Lessons: a chained background job outlives a hold unless the chain itself checks; a solver option (KLU) can turn a
2-hour bench into a lost run, so time one deck at a few stop times before launching all of them.

### 2026-12-03 ~17:30 to 2026-12-04 — accepted, merged, export
- claude/g2-slot 6553b4a1 accepted and merged into migration (64d82d26): the coordinator's reruns reproduced
  check_slot_split_d2s, check_d2s_sheet, slot_modes, crit3 and devv, and tb_sheets within 4 uV / 0.03 %.
- migration merged back into claude/g2-slot (fast forward, 984115a7). No further work assigned since.
- The kpm junction-area note for g2-input-pad is held by the coordinator for later.
- 2026-12-04 (owner's request through the coordinator): chat log re-exported through now (87 turns), header without a
  model name, the owner's e-mail address and model identifiers redacted, including the split string pieces that earlier
  redaction commands had used to build the address; README entry updated.

## 2026-12-04 (afternoon) — task V row 6: CACE deck slot_16

- Brief `docs/launch/V_gaps_TASK.md` (migration bbf79174). First design: full grid (about 3200 transient cases). Smoke
  test of 5 cases: the transient stalls at 20-25 us ("timestep too small", bpad#branch / vd3#branch; cap_nmos_06v0_b).
  Generator bug found on the way: pin offsets of the input pad part typed already mirrored (vbp on the pad net);
  fixed by reading the offsets from the .sym files; pin-by-pin connection check added.
- Switched to a DC operating point: equals the slot_modes transient at typical within 0.1 mV / 0.07 uA, 2 s per case.
- Owner (16:10 UTC, via coordinator): representative subset, a few dozen cases. Sent the subset (39 cases) before running.
  Owner limit split for en_ctrl (240 nA / 2 uA by vdd_3v3 vs vdd_5v0) applied in mode 6.
- Render of the sheet showed the bus drives sitting on their resistors after a pitch change; the connection check
  only covered x1/XP0/XP1. Extended it to all 26 sources / resistors (negative test FAILs on the old layout); fixed.
- CACE unit scaling: data must be SI (CACE scales to the display unit); first run had doubled scaling (false fails).
- Results: schematic 39/39 pass (51 s), rcx (l2-slot 1cb9d2af) 39/39 pass (2 min 29 s); clean-worktree rerun of e37ccae3
  reproduces both exactly. Commit e37ccae3 on claude/g2-slot.

## 2026-12-13 — replica re-sync and bypass-cap macro (owner decisions of 13 Dec, via the coordinator)

- Merged origin/migration (d612a14b). Pad sizes from claude/g2-input-pad 3510adf9 (DEVICES v6).
- pad_ref_rb: F = 4 x CX (30u/3u nf 2 m 4; a single 120u device has no model bin), BNC 1u/6u; BNK / bnx: no counterpart.
  bypass_rb removed; new macros/bypass_cap (area in um2), XCBM / XCBR in slot_16. check_sheets 0 mismatches.
  Device list sent to the coordinator at 88f27345 (F later corrected to m 4).
- Sheet placement: first spot overlapped XPDV / XPDR labels (free-space search ignored label text); moved to a free
  area found with text extents; render checked.
- rb_v6.py: 180 runs per reference (MOS x R independent). vref 0.28..0.61 V fails the 0.47..0.81 V band at -40 / 27 C;
  cause BNC L 15 -> 6 (vbnc down about 0.24 V, as in the pad). vcm, current (<= 16.3 uA), start-up (<= 1.28 us) pass.
  Bench bug found: bandgap mode must power down the OA core (both summed: iref 10 uA); fixed in the bench.
- Commits 88f27345, 06b82518 on claude/g2-slot. Open: window at low vref (g2-input-pad) or a replica above the copy.

## 2026-12-13 (night) — option (b), dummies, three macros as CACE decks

- Owner option (b): replica BNC back to 1u/15u (deliberately not a copy). 09c62bc3: OA 144/180, BG 141/180 vs 0.47..0.81 V.
- Owner: vref band 0.85 V at 125 C (g2-input-pad 67dd4c07). rb_v6 recount: OA 180/180, BG 149/180.
- Owner: resistor dummies out of pad_ref_rb (6bfd2a92); typical unchanged.
- pad_ref_rb testbench = rb_v6 drawn (cace_rb.py), deck (op + start-up), 375 runs. Trouble on the way: transient stalls
  (ad/pd expressions -> rshunt; cap_nmos_06v0_b -> op for DC values), a parser that matched lines inside subckts,
  a dropped variable in a generator edit. Stray label gh in vcm_rb removed.
- oa_core_pd / bg_core_pd decks from the block testbenches (cace_cores.py): all pass (OA 180, BG 540 runs).
- Commits 45d90660, 6bfd2a92, 7a03e694, a5b63c9c. Reported to the coordinator.

## 2026-12-13 04:10 UTC: switch matrix into slot_16 (owner: "go for the new block. cut corners with the layout.")

- Took `macros/s16_ctrl/` and `macros/glue/std_mux4_2` by path from claude/l1-logic-macros 9f3acbe4.
- `s16_bias_rx` drawn as six devices behind the existing symbol (pins en iin iout vdd vss):
  - NMOS diode MN1 6u/6u, mirror MN2, series switch MSN 1u/1u;
  - PMOS mirror MP1/MP2 20u/4u nf 2, pull-up MSP 1u/1u;
  - en is 5 V (from s16_ls5).
- New `s16_switch_matrix.sym`.
- slot_16:
  - XC is now the matrix;
  - removed: RB0..3, the RR dummies, XPDV/XPDR, XDO0..11;
  - XIS/XID added (std_inv_2 for en_3v3_b);
  - bias_dist_pd pins unchanged: selbg = 0, iout1 → i_oa, ivcm → i_bg, iout0 → the replica's ivcm, iout2 off.
- Ports dig_in7..23, ibias0, ibias1, vbias appended in the slot and top sheet, symbol and netlist.
- check_sheets: 14 sheets, 0 mismatches. Slot and top: 0 IS MISSING, no net<N>. Commit 899dbfd8.
- Smoke check (typical, 27 / 125 °C, commit 32b4bae2):
  - xgates fine: 5 mV drop, < 0.4 % change over temperature;
  - receiver +5.2 %;
  - a shared source net splits one leg: 2.56 µA each (−49 %). Reported; no redesign without the owner.
- Open:
  - 5 testbenches place the top symbol and now have 20 open pins (not touched);
  - the slot CACE template drives only dig_in0..6, so the deck needs reworking for the matrix.

## 2026-12-13 04:30 UTC: bias_dist_pd redesign, per-channel sources (owner: "DO NOT WASTE TIME WITH bias_dist_pd LEFT AS IT IS")

- bias_dist_pd (81 devices):
  - irb, ivcm, s2d_iref and d2s_iref each get four cascoded legs: OA, BG, harness receiver, external receiver;
  - iref (bus 3) gets OA and BG legs;
  - selection is one-hot by cascode gate (TN / TP / PU) from the decoder's 28 select lines;
  - ivcm follows BRB.
- s16_bias_rx outputs the gate lines vpg / vpc (MPR 24u/4u nf 4 + MPRC 12u/1u nf 2).
- s16_switch_matrix.sch: the 14 bias xgates are gone; the select lines, gate lines and bus3 are now ports. The decoder is unchanged.
- check_sheets 0. Commit 169c15ca.
- Smoke check (bdadd2a1): each channel gets its own leg.
  - Currents at 27 / 125 °C: OA 4.89 / 5.47 µA, BG 5.24 / 5.65 µA, harness and external 5.08 µA.
  - OA off keeps irb and ivcm.
- Open: the testbenches and CACE templates of pad_ref_rb and bias_dist_pd still place the old bias_dist_pd symbol.

## 2026-12-13 06:15–06:50 UTC: s16_bias_rx absorbed into bias_dist_pd; wired sheets (owner: "Wires, not labels")

- bias_dist_pd now holds the receivers H0, H1 and E (99 devices). The ports iin_h0 en_h0 iin_h1 en_h1 iin_e en_e replace vpg_*/vpc_* in the same position.
- Matrix: receivers removed; new ports en_rxe, en_rxh0, en_rxh1, rx_ext_in, in l2-slot's order.
- Slot rewired. s16_bias_rx deleted. Commit 1c3f2489.
- Wired sheets:
  - bias_dist_pd: a58356d4.
  - s16_sm_decoder: 235 nets, 0 labels; 132c903d.
  - s16_switch_matrix: 90 nets, 0 labels; 0a9febc5.
- Each sheet: 0 mismatches against the netlist from before its redraw. sel_smoke results unchanged.
- Tools: scripts/g2slot/wiresheet (grid router that follows xschem's connection rules, plus level-column placement) and scripts/g2slot/bias_dist.
- Open:
  - l2-slot's layout folder macros/s16_ctrl/s16_bias_rx;
  - the decoder sheet is dense around the cells;
  - the matrix section titles are stale;
  - the pad_ref_rb and bias_dist_pd testbenches use old symbols.

## 2026-12-13 07:00–07:35 UTC: testbenches and CACE templates on the new symbols

- pad_ref_rb (9a46751b):
  - testbench and templates on bias_dist_pd 1c3f2489;
  - fixed a select stub that sat on the ground wire (the symbol is taller now);
  - netcheck now fails on any "shorted" message;
  - deck: BG 149/180, OA 53/180 (vcm, because ivcm follows BRB).
- bias_dist_pd testbench (d166062d): new spec; typical results all pass, except the supply regression row (4.7 %, receiver legs).
- slot_16 deck (de6dc195):
  - 24-bit code word;
  - supply params renamed pv3/pv5: ngspice substituted the .param vdd3 for the matrix's net vdd3, so the decoder ran unpowered;
  - BG 14/14, OA 3/17, disabled 3/4 (vdd_3v3 675 nA at ff 125 C).
- Top testbenches and top symbol (cdc086ba):
  - dig_in8 overlapped s16_an_0 (my 899dbfd8): fixed;
  - key d20 set; mode sequence on the code word; results as expected.
- Reported to the coordinator. Not mine, left for g1-test-decks: top CACE tb_ac / tb_dc.

## 2026-12-13 07:20–07:35 UTC: l2-slot back-annotations into bias_dist_pd

- 037c271b: the receiver NMOS line (l2-slot BACKANNOTATION section 11).
  - MN1 / MN2 are now nf 2.
  - Gate dummies MDA_r / MDB_r added (nfet 1u/6u, D = S = B = vss, G = iin_r).
- d86fbc7b: PMOS end dummies (l2-slot fabf2cc5), all with D = S = B = vdd:
  - DM_r, DCW_r and DCE_r per receiver;
  - DOA_l/r and DBG_l/r at the leg ends.
- Netlist regenerated from bd_def.py, now 112 devices. Sheet and symbol regenerated; check_sheets reports 0 mismatches.
- l2-slot pinned its layout to d86fbc7b and reported LVS/DRC passing (its 7dc101cc).

## 2026-12-13 07:55–09:10 UTC: owner decision "bandgap on whenever the replica runs"; bias_dist_pd redraw

- **Owner question** (relayed): with ivcm following BRB, vcm_rb is off whenever the bandgap is off.
  - In the pad_ref_rb deck, OA scored 53/180, with vcm 0.773..1.442 V.
  - I showed that resizing cannot fix this.
- **Owner decision**: "Yes, bandgap on whenever the replica runs. change the logic accordingly."
- 2ccae785:
  - ivcm is now one bandgap leg in bias_dist_pd, with its PC gate on vpc_bg.
  - pad_ref_rb deck: OA 180/180 (vcm 1.088..1.149 V), BG 149/180 (vref corners unchanged).
  - ib_typ 8/8, start-up 7/7.
  - bias_dist_pd testbench: DI-S3 (ivcm = BG) holds to 0.015..0.099 %. DI-R1 still fails at 4.7 % against the ±2 % limit, as reported before.
- 5957df7b: decoder en_bg = valid.
  - XC4 / XC5 / XC6 removed; XLS_en_bg and XRB4 now take valid as input.
  - Sheet rewired; s16_sm_decoder_before.spice is now the reference.
  - sel_smoke: en_bg is 5 V and ivcm 5.244 uA in every valid code. Channel currents are unchanged. OA I5 rises from 18.8 to 30.2 uA.
  - l1-logic-macros: its layouts pass with en_bg (3c636399).
- slot_16 CACE deck, 39 cases:
  - OA 17/17, BG 14/14, modes 2–5 OK (ext vcm 1.250 V);
  - disabled 3/4: vdd_3v3 656 nA at ff 125 C 3.6/5.5 V against 240 nA. This is finding 2, open.
- Top testbenches (tran, mode, power-up) behave as before.
- 03497088: owner's skill-style redraw of bias_dist_pd.sch (gen_bd_wired.py).
  - Receivers sit above their blocks; the select / enable bundle runs at the bottom; labels are on the wires.
  - check_sheets: 13 sheets, 0 mismatches.

## 2026-12-13 09:20–10:00 UTC: power-down cases 1–3 (coordinator, owner go; one deck, no design change)

- Deck: scripts/g2slot/pd_cases.py, 112 transients, 4.5 min on 4 cores.
- Results: macros/slot_16/verification/power_down/README.md and cases.csv. Commit e52bb2ad.
- **Supply-off model.** Each slot rail sits behind a switch (ron 1 Ohm):
  - "0V": switch closed onto 0 V;
  - "float": switch open, 100 MOhm to ground.
- **Other conditions.**
  - The harness stays powered: enable and dig_in at 3.3 V with the OA code.
  - vbias 1 V through 1 Ohm, or open (case 1 only).
  - Buses each have 100 MOhm to ground.
- **Case 1: both rails off.**
  - Pad leakage is at most 19.5 nA (ff 125 C), so it passes ±100 nA.
  - en_hvd stays at 3.75 mV or below. The pads do not back-power the slot.
  - **vbias does.** It forward-biases the PMOS p+/n-well junctions of the matrix xgates XVC2 / XVR2:
    - rail at 0 V: 48.6 mA from an ideal 1 V source (ff 125 C), an upper bound;
    - rail floating: vdd_5v0 lifted to 0.63 V and the buses to 0.9 V.
    - With vbias open: 0.6 nA and 7.5 mV.
- **Case 2: vdd_3v3 off, vdd_5v0 5.5 V.**
  - I(vdd_5v0) is 559 nA at ff 125 C. Both-on disabled is 91 nA; the PROPOSED limit is 364 nA.
  - enable has no effect, and the pad enables stay off.
  - A floating vdd_3v3 reaches 0.12 V.
- **Case 3: 5 V ramped first (1 us / 100 us), then 3.3 V.**
  - Peak I(vdd_5v0) is 110 uA / 2.6 uA. There is no enable glitch (en_hvd at most 44 mV).
  - After 3.3 V comes up, the slot starts normally in OA mode.
  - The enable-0 end value of vdd_3v3, 0.52 uA, is finding 2.
- Reported to the coordinator.
- **Open for the owner:**
  - (a) how the harness drives vbias while slot 16 is off;
  - (b) whether 559 nA on vdd_5v0 is acceptable while vdd_3v3 is off.
- RUNLOG entries before this one were caught up at the handover.

## 2026-12-14 17:45 UTC: handover

- Owner: "Handover to Tim has happened, harness is frozen."
- My state is frozen at handover/slot16-d5da800/g2-slot = e52bb2ad. That branch was set by the coordinator; manifest: sudelbuecher/logs/migration/coordinator/HANDOVER_d5da800_STATE.md.
- Open at the freeze:
  - finding 2 (decoder static current on vdd_3v3);
  - power-down (a) vbias back-powering through XVC2 / XVR2;
  - power-down (b) 559 nA on vdd_5v0 with vdd_3v3 off;
  - DI-R1 regression row (4.7 %);
  - the NMOS shared array from l2-slot, waiting for the owner's OK;
  - top CACE tb_ac / tb_dc, which belong to g1-test-decks.
- Chat log re-exported in full: sudelbuecher/chatlog/2026-12-01_opus_migration_g2-slot.md.
- frozen at handover/slot16-d5da800/g2-slot
