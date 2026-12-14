# RUNLOG, session `l2-input-pad` (gf180mcuD migration)

Branch `claude/l2-input-pad` of `tatzelbrumm/gf180_cm_ip__single2diff2single`, started from `migration` @ `3936a5c`.

## 2026-12-01 17:50 UTC: start

- Read `docs/launch/COMMON_RULES.md`, `docs/launch/L2_integration_TASK.md`, `CLAUDE.md`.
- `/foss/setup.log` had `SRC_APT_FAILED`, `MAGIC_FAILED`, `NETGEN_FAILED`: ran `bash scripts/env/repair_setup.sh`
  (65 s, log `2026-12-01_repair.log` here): KLayout 0.30.12, magic 8.3.706, netgen 1.5.332, cace 2.11.0, `magic+PDK tech: ok`.
- `pip install --break-system-packages docopt-ng`, `export USER=root`.

## 2026-12-01 18:05 UTC: fit check, the amplifier does not fit the pad

- `python3 macros/gf180mcu_IOPadSingle2Diff/scripts/layout/fit_check.py` -> `fit_check.txt` (here and in
  `docs/migration/l2-input-pad/`). Sum of the primitive outlines 12805 um2 against 7960 (default pad) / 8043 um2
  (`cdm_right`); `pmos_unit_array6` fits no free rectangle; `nsink_s2d_pad` only D0 of the default pad.
- Wrote `docs/migration/l2-input-pad/FLOORPLAN.md`: proposal 1 = amplifier block `s2d_core` beside the pad (slot or core
  margin), pad keeps CDM block + clamp gate ties + `ana` pin at the core edge. Pushed `claude/l2-input-pad`.
- Assumption to keep moving: build `s2d_pad_in` (pad + ties, needed in every option) first, then `s2d_core` 70 um wide.

## 2026-12-01 18:00-18:25 UTC: s2d_pad_in, s2d_core started

- `s2d_pad_in` (`macros/gf180mcu_IOPadSingle2Diff/scripts/layout/build_pad_in.py`): pad + `rtie_pair`, ng/pg stub joins,
  ties to the DVDD/DVSS rails, `ana` riser. First Magic LVS failed: Magic keeps a subcell's rail labels as
  hierarchical non-port names, so the rail bands stayed apart; fixed by lifting the pad's labels into the top cell.
  Then KLayout DRC 743 rules 0 items, all decks only PL.8/DCF.1a; netgen "Circuits match uniquely"; negative tests
  open_pg / short fail; contact check (`check_pad_contacts.py`) PASS. Pushed `6e59537`.
- Contact check first failed on DVDD/DVSS because they are several rail bands each; rewritten to compare net by net.
- `gen_prims.py`: `pmos_unit_array6_g56` (56 um channel for the jogs to `deg_r6_ab`), `pmos_s2d_ip` (IP 1/50): DRC 0, LVS match.
- `build_core.py` (s2d_core beside the pad) written, not run: superseded at 22:32 (wide pads, below).

## 2026-12-01 22:32 UTC: resumed after the pause; plan changed by the coordinator

- Wide pads (155 x 350 um, COMMON_RULES section 2 "Wide pads"): the whole amplifier goes into the pad, `ana` pin and
  s2d_core split dropped. Merged `migration` @ 285e3be. Chat log exported (owner's request of 18:08).

## 2026-12-01 22:35-23:10 UTC: wide pad, whole amplifier in the pad

- Floorplan (FLOORPLAN.md section 0, pushed 705ee18): strips EL / EH 35.75 x 282 um and the pad part. Findings: D0 is
  split on Metal2 by the bond-pad strap (x 36.5-38.5), so no full-width sink array there; Metal1/Metal2 cross the
  pad's left edge only at y 325-350, the right edge not at all; 17 full-width Metal3 gaps between the rail bands
  plus a band at y 66-69.5 (gap scan: Metal3 region of the w4_4 pad, wire 0.38 um with 0.28 um space, x -39.5..114.5).
- Asked l1-nmos-arrays for a sink form <= 35 um; meanwhile generated `nsink_s2d_9x2` (35.26 x 91.73) with their
  generator (`nsink_s2d_pad(rows=9, cols=2)`): KLayout DRC/LVS, Magic DRC, netgen all PASS.
- gen_prims.py: `pmos_unit_array4_g53`, `pmos_unit_array2_g50` (jog channels), `deg_r2_ab` (l1-passives `deg_r.py
  --units 2 --ab --dummies 1`, all checks PASS), `pmos_s2d_ip`.
- build_pad_wide.py: placement DRC clean first; routing iterations: corridor allocation order (left-edge order works),
  IP abutted to the 2-unit array and turned so en_b is low (EH corridor 13 tracks beside IP), tree turned 90 degrees
  (8 -> 16 tracks), sink taps by search (bus, corridor position, gap per net).
- DRC rounds: 8 items (coincident vias in a resistor jog; strap ending at a ring notch; riser 0.25 um from the pad's
  DVDD strap) -> 0.
- LVS rounds: (1) pfet_03v3 extracted for the input tubs: subcells without Dualgate (coordinator's rule of 18:09)
  -> flatten the primitives into the top cell; (2) a strap over BPC's drain strip shorted DVDD and vbpc (found with
  check_conn.py: a text with the intended net on every wire, gut_pad extraction); (3) pd switches: pin lines stop
  0.9-1.7 um short of the cell edge and the ring's east side ends at 6.3 um -> stubs start at the label points,
  strap at 5 um. Then Magic+netgen "Circuits match uniquely", 97 devices, 40 nets.
- Final checks (`run_checks.sh`, copies in wide/): DRC 743 rules 0 items; all decks DCF.1a 5, PL.8 1, M1.4 1, M2.4 1
  (die coverage); LVS match; contact check PASS with `--internal ana`; check_conn 0 opens 0 shorts. Pushed 6cd311b.
- PEX: pex_magic.sh (Magic, C and coupling C, no R): 592 capacitors. Deck at typical corner (deck_typ.py) on the
  extracted netlist (--model pex) and on the source netlist (--model src) started 23:10.

## 2026-12-01 23:10-24:00 UTC: deck at the typical corner, extracted layout against source netlist

- `scripts/layout/deck_typ.py` -> `verification/acceptance/gf180mcu_IOPadSingle2Diff_typ.yaml` (g1-test-decks' deck,
  corners typical / 27 C, Monte Carlo parameters left out). Models `pex` (*@include of the extracted netlist) and
  `src` (*@include of the source netlists + pad). `run_deck.py ... --model pex|src --tag typ`.
- First PEX run: DC operating point did not converge: the pad's three Metal2 label pieces at the core edge are
  nodes with capacitors only. pex_magic.sh now gives every capacitor-only node 1 TOhm to ground (Rfloat*).
- Results (`results/{pex_typ,src_typ}/summary.md`, side by side in `docs/migration/l2-input-pad/deck_typ_pex_vs_src.md`,
  `scripts/sim_l2/compare_decks.py`): both 79 pass / 7 not passed. DC identical to 3-4 digits (gain 1.99935, INL,
  CM error, ring current 95.6-96.4 uA, input range). Closed-loop BW 7.5 MHz (src) -> 3.85 MHz (pex); PM CM 54.3 deg
  (src, fails 55) -> 62.0 deg (pex). Both fail INL at 5.0/5.5 V (6.0-6.4 mV > 2 mV) and the input range at 5 V
  (1.41 V < 1.515 V PROPOSED): design, not layout. src: step test simulation error; pex: enable test error.
- Enable test on the extracted netlist: ngspice "Timestep too small" at 51 ps (vcm#branch) in every enable row.
  Not fixed by: removing the caps on vcm, zeroing all caps, gmin, rshunt, hierarchical caps. The same testbench with
  the extracted netlist without any capacitor runs (scratch run d): enable at 1 us, t1 (output settled) 1.824 us
  -> 0.82 us, vd_end 0.5002 V, ring current 95.57 uA. Delta debugging over the 592 capacitors started 23:44.
- Pushed 35fb8a5 (deck results, comparison, SUMMARY.md deck section).

## 2026-12-02 00:00-01:05 UTC: the transient errors, first criteria, SUMMARY

- Enable test on the extracted netlist: `tran 1p 48p` with `save all` fails at 7.5e-17 s already; only the internal
  currents of the two load capacitors (`cap_nmos_06v0`, PDK model c='...tanh(v(1,2))...', ngspice-47 builds a 1 F
  auxiliary capacitor and a 1e9 controlled source) move: cc_moscap -1.1e-4 A next to gc_moscap -1.2e9 A.
- The source netlist's step test (deck run of 23:25) fails the same way ("Timestep too small", vcm#branch, at
  2.4-3.0 us). Linear 0.22 pF in place of the two MOS capacitors: both tests run (scratch logs in
  `wide/transient_diag/`). method=trap and cshunt do not help. Delta-debugging over the wiring capacitors stopped
  (cause found).
- Diagnostic deck run, models `pexlin` / `srclin` (`scripts/sim_l2/lincl.py`), `-p enable_params tran_params`:
  every row passes; enable 0.576-0.904 us (pex) / 0.577-0.597 us (src), limit 3 us; step rise 91 / 47 ns,
  settling 194-197 / 99-101 ns, CM deviation 31.8-41.2 / 23.6-33.8 mV (limit 50). Not an acceptance result.
- SUMMARY.md: first criteria 1 (headroom at 3.0 V: range 1.080-1.189 V, swing 0.976-1.284 V, passes) and 3 (fault
  cases: only the pad's diodes conduct; the 1752 / 3932 A of the "DVDD held at 0 V through 1 mOhm" case is the
  testbench's missing source resistance), open problems rewritten; BACKANNOTATION.md item 6 now nsink_s2d_el.
  Pushed d290e00.
- Chat log re-exported (the exporter follows the transcript across the compaction: all turns from 18:48).

## 2026-12-02 03:21-04:15 UTC: finalizing round (coordinator's message of 03:21)

- Merged `migration` @ ab703f3 (L2 task "Finalizing the layouts"; g1-test-decks' template fix 6b5a4d9).
- Module layouts moved to `layout/klayout/` (git mv), integration primitives to `layout/klayout/prims/`; pushed
  616fa52. Asked the coordinator about the rail cells' names (no answer yet; chose `*_wr<lo>_<hi>`).
- `make_pad_lohi.py`: pad with lo / hi rails-only stripes and the VSS tap ring (3LM_METAL_RAIL: COMP, p+, contacts,
  Metal1) moved to the cell edges, cells renamed. wr4_4 and wr4_3: rails one net each, plain Magic/netgen LVS match,
  DRC 0 (`verification/pad_wr4_*`).
- Compaction to 4 + 3 stripes (145 um), `build_pad_compact.py`:
  - Placement works: the 2-unit array straddles the right pad edge, its Metal2 gap 71.55..76.54 holding the
    DVDD/DVSS straps; IP beside it; tree and nen turned in D0 with gap-wire Via2 drops; EH cells left-aligned at
    75.9 with an east corridor.
  - Routing fails in the corridor beside the bias tails (22.5 um) and fold cascodes (22.8 um): 7 tracks for 9 nets
    in every stack order tried. Variant with the cascodes at the bottom dropping x / y / outputs onto the bottom
    band: the low strip's sink taps then have no solution (the sink buses would cross the long x / y segments).
  - Stopped there; FLOORPLAN.md 0.4 lists the ways out (two-row tails or cascodes, Metal1 corridor).
- Delivered layout rebuilt on the wr4_4 pad. The contact check found DVDD-VSS shorted: the tails' east DVDD tap
  touched the new ring's Metal1 at x 114.59. Also 4 x M1.2a at the sink / capl west taps (0.2 um from the ring).
  Fixed: tails tap on the west side, west taps 0.15 um further in. Then DRC 0 / 743, all decks only die coverage
  (DCF.1a 4, PL.8, M1.4, M2.4), LVS match 97 / 40, contacts PASS, check_conn 0 / 0. Pushed 019c90e.
- Re-extracted (592 C); typical deck rerun on pex and src with g1's fixed templates (loads 0.5 pF now really
  there), started about 03:45.
- 03:45-04:04 deck rerun (fixed templates, loads 0.5 pF): extracted 79 / 7, source 84 / 2. BW 2.37 -> 1.82 MHz,
  PM 88 / 75 deg, settling <= 313 / 409 ns; shared fails INL and range at 5 V (design); enable rows Error on pex only
  (cap_nmos_06v0). The step test on the source netlist runs now. Pushed 69d0c6e; coordinator told.
- 04:03 coordinator: symmetric absorption only (owner), keep 4 + 4 (155 um); 145 um stays unfinished; *_wr4_4
  names fine. 04:05-04:15: found 16 unreferenced primitive top cells in the layout GDS (since the first wide
  layout) -> pruned in flatten_primitives (XOR 0); DRC 0, LVS match, contacts PASS again. Free width at 4 + 4 and the
  sink size for 3 + 3 (<= 24.5 x 113 um) in SUMMARY.md.
- 04:30 coordinator / h-harness: 16 extra PR boundaries (0/0) in the top cell (the flattened primitives'). Fixed in
  flatten_primitives (one 0/0 box, -40,0;115,350); XOR 0 on every other layer against migration's layout; DRC 0,
  LVS match, contacts PASS; harness fork wide-custom-pads-cm @ fed8813 pad_edge_check.py --pins --absorb 4,4:
  EDGE_SUMMARY ok (2 EDGE_WARN: Metal2 VSS strips absent at the wide edges, as in the fill10_rails filler).
  Pushed 4163601 + merge of migration 5da1063.

## 2026-12-02 05:54-06:15 UTC: enable test on the extracted netlist (coordinator's task of 05:54, budget 1 h)

- Reproduced with the full deck (18 conditions, 0.5 pF loads) on pexlin: Vc_min down to -73.9 V, runs stopping at the
  edge. Extraction checked: CDM diodes as in the pad netlist (area 20p, pj 42u); some large AS/PS on supply-tied
  dummies and the pad's clamps (plausible, Magic lumps shared diffusion).
- `save all` on run_07: iref max 13546 V. `acc_iref` is ideal (no compliance), the disabled pad takes no current:
  iref sits at 13.5 kV in source and extracted netlist alike (meas at 0.9 us). The extracted iref has about 70 fF to
  its neighbours (25 fF, 17.3 fF, 8.5 fF, ...), so its collapse at the enable edge kicks nodes to tens of volts.
- Junction clamp iref -> vslot in the testbench (scripts/sim_l2/iref_clamp_diag.py): pexlin 18/18, pex with
  cap_nmos_06v0 17/18 (ss/-40C/5.5V stops at t = 0.44 ps: the MOS-capacitor stall), source 18/18. t_on 1.06-1.60 us
  (layout) vs 0.81-1.06 us (source). My earlier "cause = cap_nmos_06v0" held only for the unloaded testbench.
  Pushed bab0de9 (ENABLE_DIAG.md).

## 2026-12-02 09:08-09:12 UTC: LVS reference vs source netlist (coordinator's check)

- write_lvs_netlist.py writes the reference from the primitives' netlists with hand-transcribed connectivity; no
  check against the source existed. Added lvs_equiv.py: flatten both, same reductions both sides (D = S dummies,
  resistor dummy stripes, series segments, parallel fingers; each listed), source's Rsub DVSS-VSS dropped; netgen
  on the reduced flat netlists. Against migration's netlist/source (v5): 68 = 68 devices, Circuits match uniquely.
  Negative tests (unit x/y swap; nsw en_3v3_b on en_3v3): MISMATCH. Pushed 6d80219 (one push retry after a proxy 503).

## 2026-12-02 14:32-14:35 UTC: 75 um pad proposal (owner's change of course)

- No wide pads; standard 75 um gutted pad. Proposal only: docs/migration/l2-input-pad/PAD75_PROPOSAL.md (pushed
  20bc0f3). Block outlines 15692 um2 in all. Recommended: rtie_pair + 4-unit array (A1 A2 F1 F2) in the pad, which
  fits only the cdm_right variant (D0' 37.25 x 137); 7 core-side pins (x, y, vref, vcm, outp, outn, vbp). Fallback:
  only rtie_pair in the pad, ana leaves the pad (ESD review needed).

## 2026-12-03 02:10-02:12 UTC: rebuild with the re-laid-out NMOS cells (coordinator 02:10): groundwork

- Asked the coordinator which floorplan to rebuild (155 um wide / 75 um option B / option A / other); pad strategy
  is still an open owner decision in STATUS.md. Waiting.
- Merged migration @ cfa6a245 into claude/l2-input-pad (f9c856ae). The accepted cells are on claude/l1-nmos-arrays
  b38a9b66 only (not yet on migration): outlines old -> new: nsink_s2d_el 34.78 x 93.53 -> 33.86 x 98.49 (tap
  strips), ncasc_s2d_pad 23.24 x 22.83 -> 34.96 x 14.44 (gates abutted), nmirror_tree_s2d_pad 32.2 x 26.63 ->
  31.28 x 25.71, nsw_s2d_pad 29.18 x 13.93 -> 28.26 x 13.01, nen_s2d_pad 32.18 x 16.53 -> 31.26 x 15.61; ports
  unchanged.
- lu_check (claude/l2-slot bf1f9e2e) baseline: the gutted pad itself (75 um and wr4_4) LU.3 21.02 / LU.4 22.66 um
  (the PDK pad's own clamps); the 155 um amplifier without the pad cell: LU.3 15.00 (old sink), LU.4 9.64,
  LU.7 8.8 % / 5.5 %.

## 2026-12-03 02:18-04:12 UTC: split approved; pad part built and checked (worker restart in between)

- 02:18 owner (via coordinator): option B; 02:19 coordinator approved SPLIT_PROPOSAL.md (d5a19fc7): start the pad part.
- build_pad75.py (new): cdm_right pad, rtie_pair at (59.5, 214) right of the PAD riser (pg bar lengthened to 65.29),
  pmos_unit_array4_g53 at (2.5, 215.5) with deg_r4_ab; south nets up a Metal1 lane right of the array, ana into the
  block's stub from both channels; core pins outn 20 outp 25 vref 30 vbp 36.97 vcm 39.8 x 45 y 50.
  build_pad_in.build() takes rtie_at (default unchanged). Four cdm_right cells share default-pad names with other
  content -> renamed *_cdmr in this GDS.
- First build: DRC 743 rules 0 items, LVS match on the first run (scratchpad pad75_v1). Extraction showed one-sided
  fold-node coupling (x -> vref 17.3 fF, vcm 11.8 / 16.3, y -> ana 5.8). Rebuilt: vref on a left lane (x 2.0),
  x / vcm / y right at 0.9 pitch with vcm in the middle, empty south track beside ana, ana riser 41.75:
  vref sees no fold node, vcm 11.6 / 10.3, y -> ana 3.4 fF. Checks on the final layout: DRC 0; LVS match (48 dev,
  22 nets); lvs_equiv MATCH vs claude/g2-input-pad 98cbd21c (negative MISMATCH); contacts PASS; edge check ok
  (harness clone fast-forwarded to ba94c12, read only); lu_check: LU.4 ok, LU.7 2.9 % in the two tail wells.
- Mistake caught: merged origin/claude/g2-input-pad into my branch (to get the split sheets); undone locally before
  any push (git reset --keep to the migration merge). Others' work comes in only through migration; their netlists
  are read with git show (lvs_equiv --rev).
- Merged migration 6b5bf901 (l1-nmos-arrays 20604d0c merged channels, l1-pmos-arrays fddad169, g2-slot) as 260834b9.
- Pushed 09789c70. Docs: PAD_PART.md. Open: tail-well LU.7 (unit_array has no ring_rows option; asked).

## 2026-12-03 04:15-04:35 UTC: answers; s2d_slot reference; waiting for l2-slot's box

- Coordinator: unit_array belongs to l1-pmos-arrays (rule 0); it adds the ring-rows option and rebuilds
  pmos_unit_array4_g53 with a second tail-ring row; I place it when accepted (then the pad part is accepted).
  g1-pad-devices renames the cdm_right cells itself (*_cdmr); my rename goes then. h-harness: _cdmr names fine;
  Tim's frame does not strap custom pad pins (l2-slot owns the overlapping stubs).
- s2d_slot: write_lvs_netlist.py --slot-part (sink form nsink_s2d_pad), lvs_equiv.py --top s2d_slot against
  claude/g2-input-pad 98cbd21c: MATCH, 45 devices each side after reduction. Pushed cfa921fa.
- Box for s2d_slot: proposed about 190 x 95 um in l2-slot's O5 (x 10..232, y 312..412, slot coordinates); pad pins
  land at slot y 332.355 - pad x (outn 312.36 .. y 282.36). l2-slot answers with the box (size, origin, pin edge).
  Pins in the order outn outp vbp vcm x y on one edge; vref's lane stays free; pad-side routes on Metal2.

## 2026-12-03 04:24-04:35 UTC: pad part with the two-row array (l1-pmos-arrays af5c76d1)

- Coordinator 04:46 (its clock): two-row pmos_unit_array4_g53 accepted (migration a96d742c). Merged (05a4b831).
- build_pad75.py takes the array from macros/l1_pmos_primitives/layout/ (37.42 x 125.78), origin (2.0, 215.5): its
  Metal1 ends at 38.41, so lanes / ana riser / vbp pin stay; north tracks 340.75 + 0.66 k. LVS reference with l1's
  netlist. Rerun: DRC 0, LVS match, equiv MATCH, contacts PASS, edge ok, tails LU.7 6.0 %, extraction x 41.0 /
  y 39.1 / outp 5.7 / outn 5.5 fF. Pushed 6cffbf50; reported. The coordinator accepts the pad part on that commit.

## 2026-12-03 04:24-04:40 UTC: _cdmr pad file, own renames dropped; check_pdk_cells.py

- Coordinator: g1-pad-devices renamed the cdm_right cells itself (31a2a1c5); my renames go. Its acceptance commit
  8e6ad16d was docs only; 31a2a1c5 merged into migration after I pointed it out. Meanwhile: check_pdk_cells.py
  committed (c1417b0c; 6cffbf50 gave SAME for 14 cells), the builder switch parked as a patch in the scratchpad.
- My earlier "comp018green_esd_cdm / PMOS_GROUP differ" came from a shape-order-dependent hash: wrong; g1's
  comparison is right. The new check XORs merged regions.
- a3bb07f8: pad part on gf180_cm_io__asig_in_cdmr; flat XOR vs 6cffbf50 = 0; DRC 0, LVS match, equiv MATCH,
  contacts PASS, PDK CELLS SAME (16), edge ok, tails LU.7 6.0 %, extraction unchanged. Reported.

## 2026-12-03 05:00-06:10 UTC: s2d_slot built and checked; bandwidth with both parts; pad part on the cleaned pad

- Box from l2-slot (05:04): 150 x 140 at slot (4.2, 225.4); west pins at the pad pins' y (box y = 106.955 - pad x);
  south iref / en_3v3 / en_3v3_b on l2-slot's grid, vdd / vss 2 um at x >= 110; vref is l2-slot's lane, outside.
- build_slot.py: placement mine; routing by l2-slot's glue-mode router (s16_core.py / router.py / prims.py at
  eea9710f, git show into a git-ignored cache, not edited), Metal1 / Metal2 only (Metal3 kept out). Prefabs:
  s2d_m12 (arr2 + deg_r2_ab + jogs, resistor tie out on one Metal3 strap), s2d_cas (ncasc buses at 0.66 um pitch:
  the router's 0.40 um jogs leave 0.27 < 0.28; every other bus extended 2 um), s2d_ld (loads' lp stub +1.5 um: 0.70
  um pitch, 0.12 um off grid). Runs: ~170 s per attempt; all nets on attempt 2.
- One M2.2a notch (0.13 um, router pad beside a pin stub of the same net): notch fill in finish() (closing below
  0.27 um, a piece kept only if it touches one polygon). DRC 0, LVS match (51 devices). My first negative LVS
  (outp/outn swapped on the CMFB units) matched: the two units are identical, the swap tests nothing; replaced by
  u0's xc/yc swapped: MISMATCH. lu_check ok. Extraction: outp 71.8, outn 85.6, x 46.5, y 46.8 fF.
- split_pex_model.py: deck model pexsplit (both parts extracted, joined as s2d_sys, 20 fF per output for l2-slot's
  wiring): f3dB 2.008 MHz, PM 89.1 / 75.0 deg; 100 fF per output: 1.837 MHz. Pushed d062c2ed / ee02c918; reported to
  the coordinator and l2-slot (pins, the Metal3 strap box).
- Orphan 36/10 boxes: I first thought cdm_right still had them; my branch had not merged 60643a0c yet. Merged; pad
  part rebuilt: XOR = the 3 boxes; all checks rerun, no floating node any more. Pushed 76aaa1ec.

## 2026-12-03 06:00-07:20 UTC: s2d_slot compacted (112 x 133), confirmed by l2-slot, built and checked

- Coordinator: both parts accepted on rerun (migration 65722061: pad part 76aaa1ec, s2d_slot ee02c918 as fallback);
  compaction now, l2-slot to confirm the box first.
- build_slot.py --variant compact: the 2-unit array upright at the east side, the outputs' cells at its mid-height by
  the pad pins. Study (scratch): routed on attempt 3, DRC 0, LVS match, LU ok, f3dB 2.061 MHz. Proposed 112 x 133
  (same lower-left, west pins fixed; vdd / vss moved to x 74.55 / 81.55); l2-slot confirmed (06:55); final build =
  the study (XOR 0). Width and height are set by the top row and the west column; the outputs' floor is the 2-unit
  array (outp / outn gate pins 121 um apart).
- Before -> after: area 21000 -> 14896 um2; outp / outn routed about 352 / 426 -> 303 / 355 um; layout C 71.8 / 85.6 ->
  64.3 / 72.9 fF; coupling 21.2 -> 9.5 fF; f3dB 2.008 -> 2.061 MHz (both parts extracted, 20 fF per output).
- Pushed e28c3c62; reported to the coordinator and l2-slot.

## 2026-12-03 07:15-09:20 UTC: deck on the split extracted model (coordinator 07:15)

- Merged migration 51f1a34e (g1-test-decks f719affa: s2d_sys deck, sysbodytie model; my parts merged on migration).
- pexsplit = extracted pad part 76aaa1ec + extracted compacted s2d_slot e28c3c62 + 20 fF per output.
- Typical copy, 15 non-MC parameters: split 75 / 2 / 0, sysbodytie (same conditions) 70 / 2 / 5. MC (full yaml):
  split 5 / 1 (offset min -20.54 mV), sysbodytie 6 / 0; per-iteration data: offset sd 6.54 vs 7.45 mV (same spread,
  other draws). Full deck, g1's 17 parameters: split 76 / 7 / 0 vs sysbodytie 72 / 6 / 5; status differences: pd_3v3
  rows 46-50 (Error only in the schematic), row 61 MC offset (Fail only in split, sampling). Bandwidth -12.6 %
  (min 1.665 MHz), PSRR DVSS -5..-8 dB.
- The full run's start was delayed until 09:04 (usage-limit pause); it took 10 min. Pushed 4e2b7315, reported.
- compare_rows.py: row-by-row tables. SPLIT_DECK.md: the report.

## 2026-12-03 11:16-11:30 UTC: reference rerun commands to --model design (coordinator 11:16)

- Merged migration 9582a0be (g1-test-decks 0fd0d8cb: sysbodytie / presplitbodytie models deleted; the owner's R1..R4
  body fix makes --model design's netlist identical to sysbodytie's).
- results/sysbodytie_mc/COMMAND.txt, results/sysbodytie_typ17/COMMAND.txt: rerun command now --model design, with a
  one-line note; SPLIT_DECK.md: Reference paragraph, sections 2 and 3. split_deck_*_vs_sysbodytie.md name no command:
  unchanged. Result files and folder names kept. Pushed af1b6e48, reported. Standing by.

## 2026-12-03 11:19 UTC - 2026-12-04 15:20 UTC: merges, offset note, standby, export

- 11:19: coordinator merged af1b6e48 (rerun commands to --model design) into migration as ab80396f.
- 11:39: owner decided "tolerate the offset for now"; the MC input-offset row (-20.539 mV vs +-20 mV, results/pexsplit/,
  results/pexsplit_mc/) is a known deviation. One line under SPLIT_DECK.md's MC table pointing to
  docs/migration/coordinator/LIMIT_CHANGES.md (aa4f2061, checked on origin/migration); limit and deck unchanged.
  Pushed 42fefc66; coordinator merged it as 0eb59b52 (doc only, no rerun). Standby, nothing open.
- 4 Dec 15:09: owner's request (via the coordinator): export running log and chat log through now. Chat log re-exported
  with export_chatlog.py (whole session, 53 turns); header names no model, model identifiers replaced by [model]
  (18 command arguments, 67 commit trailers), no personal address found; README entry updated.

## 2026-12-04 15:44 UTC -: task V rows 1 and 2 (coordinator 15:43; brief docs/launch/V_gaps_TASK.md @ bbf79174)

- Merged migration bbf79174. Package gf180_cm_slot16 914eea3 cloned read-only; its pad and slot files are byte-identical
  to handoff/gf180_cm_slot16 on migration (pad gds.gz md5 b9f5a964, uncompressed fb252b74; slot_16.gds 05e0f3ab).
- rcx_magic.sh (CACE 2.11's rcx steps in Magic + extract unique notopports): pad part 2256 R / 781 C; s2d_slot cut out
  of slot_16.gds (cut_cell.py; Magic cannot rename a cell that has a parent) 717 R / 546 C. LVS of both delivered
  layouts vs the migration schematic: match uniquely (pad 48 devices, also NOTOPPORTS=0; s2d_slot 51; XOR 0 vs e28c3c62).
  Joined model split_rcx_model.py (wiring estimated 20 / 1 fF). Smoke run at typical: BW 2.066 MHz, PM 89.0 / 74.9 deg.
  Committed 69c410c5, note sent to the coordinator.
- Deck: verification/cace/gen_cace_deck.py writes gf180mcu_IOPadSingle2Diff.yaml from the acceptance deck with full
  joint corners (5665 cases per view, was 1327); the October proof-of-concept deck renamed to *_input_poc.yaml.
- 15:55: coordinator relayed l2-output-pad's finding (Magic's R extraction joins DVSS / VSS): the same in my pad rcx
  (65 resistors VSS.n<k> - DVSS, 0.014 .. 0.16 Ohm). C-only pad variant pexc_pad (7eb2bd88), passed to g1-pad-devices.
  Only the PSRR-DVSS rows drive DVSS alone; rcxpadc model for them.
- 16:06: owner via coordinator: "Hold off on the full deck, choose representative subsets (a few dozen, not 6000+)".
  Full-grid probe stopped (0 of 270 rcx transients finished in 16 min). Subset: 41 cases per view, one CACE block per
  case, worst corners from g1's schematic run (results/design, eec84be4), mixed ss/ff and ff/ss, sf / fs once,
  settling / enable by expectation. Sent to the coordinator, who agreed.
- The rcx stall is cap_nmos_06v0 (PDK capacitance form): the charge form cap_nmos_06v0_q (as l2-output-pad's _bq)
  runs an rcx enable case in 17 s (PDK form: no end in 40 min; schematic S30 aborts at 0.30 ns, S27 no end in 30 min).
  qcap_check: small-signal C identical at 75 points, ramp charge identical. Used in the 6 transient cases, both views.
- Results (run_subset.sh, all steps 16:17-16:21 except the evidence step): schematic 41 cases 233 / 2 fail (INL
  4.31 mV ss/ss/-40/3.0, 2.12 mV ss/ff/-40/3.0, as g1's run); rcx 41 cases 228 / 7 fail (the same INL rows; output CM
  error 5 of 10 DC rows, worst 57.5 mV sf/ss/-40/5.5). rcxpadc AC: PSRR DVSS within 0.3 dB of rcx, min 107.2 dB.
  Settling <= 438 ns, enable <= 1.27 us (rcx).
- rcx CM error cause [V]: s2d_slot's vdd routing (55 uA through about 62 Ohm of router-width Metal2, 3.42 mV less
  drive on the output loads, about +29 mV CM). Slot C-only: -2.46 mV; only the slot's vdd resistors shorted: -2.22 mV
  (short_nets.py). Reported as a failure; no change made (a wider vdd route would be a proposal).
- Commits on claude/l2-input-pad: 69c410c5 (netlists), ed765ec5, 7eb2bd88, c777f455, cab57c64, 8ccf3ff0, ea797ae4,
  4df0fa67, c9186524, 4e119472, eec6e79d.
- 16:53 follow-up (coordinator): the 10 DC cases with l2-slot's whole delivered slot_16 rcx (1cb9d2af) + my pad-part
  rcx (model rcx16, slot16_rcx_model.py): output CM error 41.5 .. 89.0 mV, all 10 fail (s2d_slot rcx alone 17.3 ..
  57.5 mV). Loads' sources 5.8 mV below DVDD at S01 (3.4 mV before). Commits 696af646, 84b31bf3; reported.
- 16:57 estimate (coordinator): what-ifs with vdd wiring at 1 mOhm (whatif_vdd.py, 10 DC cases): s2d_slot vdd share
  27 .. 48 mV, slot-level vdd_5v0 share 3 .. 45 mV per case; both ideal (simulated): -12.0 .. +10.0 mV; vss no part;
  no switch in the path. Neither part alone suffices. Options and hours sent (d4c9313f; a correction of the share
  ranges sent right after).
- 18:01 (coordinator): owner, about 18:20 UTC: output CM error "accept for now, on the To-do list if design review
  passes"; known deviation; widening both vdd_5v0 routes = item 1 of docs/migration/coordinator/TODO.md (a6e8cfc1).
  Not started. No pushes to claude/l2-input-pad until the coordinator has rerun and merged 696af646 / 84b31bf3 /
  d4c9313f (branch clean at d4c9313f). Standby.
- 18:04 (coordinator): follow-ups 696af646 / 84b31bf3 / d4c9313f accepted by clean rerun, merged into migration
  05818e2d (record f71ca325). Standby until after the review.
- 21:58 (l1-pmos-arrays, on the owner's instruction): during the owner's bottom-up layout review the PMOS primitives I
  use (macros/l1_pmos_primitives on claude/l1-pmos-arrays, e.g. pmos_unit_array4_g53, generator
  pmos_arrays.unit_array) may change without detailed notice. Not acted on now. BEFORE ANY RE-LAYOUT (e.g. TODO item
  1, the vdd widening): ask the l1 layout sessions (PMOS: l1-pmos-arrays; NMOS, passives likewise) for the current
  state of their primitives first.

## 2026-12-08 16:55 UTC -: task R (re-join, stretto), step 2 floorplan (coordinator; brief L2_REJOIN_STRETTO_TASK.md e269f33a)

- Merged migration e269f33a. Floorplan proposal from today's outlines: docs/migration/l2-input-pad/REJOIN_FLOORPLAN.md
  (63f5d48a). Cells sum 10052 um2; strip 210 x 75 um (dense 203; stretto 175 .. 190 [I]); two rows (PMOS north under
  vdd, NMOS south over vss), M12 rotated along the north row, loads at the east supply entry; west crossings fixed by
  the pad pins (strip y 25 .. 55); slot-side pins proposed at the east end.
- vdd_5v0: 3.5 um M1+M2 rail, entry -> loads about 0.3 Ohm (today about 62 Ohm); slot level l2-slot's. Linear scaling
  of the task V what-ifs: 4x in both parts +4.3 .. +29.1 mV (0.9 mV margin at S08), 6x -1.2 .. +22.7: aim 6x.
- Reported to the coordinator; three interface questions to l2-slot (pins edge, Metal3 in the strip, art over the band).
  Next: redo the floorplan from the l1 step-1 reports (9 Dec 10:00), due 9 Dec 20:00. No layout commits before the
  coordinator fixes the l1 state.
- 17:00 coordinator's answers: art (232.0, 187.7)..(687.25, 225.05) outside the band; aim 6x; pins / Metal3 by l2-slot.
- 17:10 l1 step-1 reports in (nmos a669b798, pmos 1c453f38, passives 4e570e0f, logic b7d405f5); base = today's cells.
  Floorplan section 7 (41bd3aac): case B tested sizes 203 um; case C ~175..185 [I]; P4 (one 6-unit array, the six
  units are the same device) takes M12 out of the strip -> ~140 um [I], wanted if the pad cell content may change.
  Correction sent: the delivered pad has the two-row pmos_unit_array4_g53 (6cffbf50 ancestor of 76aaa1ec).
- 17:18 owner GO (17:20): two cells per pad, pad cell unchanged (no P4), slot makes room; confirmed l1 changes only
  (brief "Decisions" 2ee0ed12). Final plan, floorplan section 8 (6d7e682a): north row limited by M12 (121 um);
  L 183 dense, 190 with Metal3 routing in the strip, about 200 with M1/M2 only. Requests: l1-nmos-arrays (ringless
  nsw / nen, tree next to sink), l1-pmos-arrays (P9 open sides LC/PD east, LD west), l2-slot (length, pin edge,
  Metal3). Reminder set for 9 Dec 18:00 UTC to finalize by 20:00.
- 17:25 owner (via coordinator a395f552): "Make it faster if you can, in particular for the next 90 minutes." Pace:
  settle strip length / pins / Metal3 with l2-slot by 18:15, then start the strip layout at once with today's cells.
- 17:25 l2-slot's answers: strip y = slot y - 257.355; L = 195; east pins (M2, 0.38 x 1.2) outp 58.0, outn 54.0,
  vcm 46.0, vref 42.0, iref 30.0, en_3v3 22.0, en_3v3_b 18.0; landings vdd y 67..75, vss y 0..8 (M2 + M3 exposed);
  the strip owns all layers; harness Metal3 strip x 0.24..4.24, y 15.34..59.66 (my M3 >= 0.30 away), Metal1 x >= 0.255.
  vref crosses the strip: layout-forced port. Confirmed to l2-slot and the coordinator.
- 17:40 builder scripts/layout/build_strip.py (9d8145bd): two rows, rails M1+M2+M3, the vss rail with a P+ tap, M12
  prefab rotated (s2d_m12r), l1 cells from migration 163a80d9. First full route: 6 open terminals (1.5 um channels
  shared by four W/E pins each; the vss rail's only access node at its west end, a dead end).
- 18:00 vref port (6a58a8c0): sheet + symbol + source + LVS netlists, s2d_sys; check_xschem 10/10, check_split 0;
  BACKANNOTATION items 13 (vref), 14 (narrow ncasc end dummies). l2-slot told to append s16_an_0_vref to XS2D; the
  coordinator to merge both together.
- 18:05 fixes: 4 um channels between the south-row cells; vss rail metal y 0.3..2.6 (centre line within the router's
  2-step jog reach of the free row y 3.15); loads' lp / dd / ln stubs north + an M2 keepout over the loads' east part
  (their pins leave north instead of being walled in). Route: vss solved, dd open on the first variant; second variant
  running.
- 8 Dec 18:15-23:35: strip routed and checked; claude/l2-input-pad 87e73f13 (L 195, DRC 0, LVS match, negative
  mismatch, LU ok, Metal1 rail straps: vdd wiring 0.05..0.45 Ohm vs 51..70 delivered; REJOIN_FLOORPLAN.md section 9
  as built). Reported to the coordinator; paths sent to l2-slot; P9 not used (told l1-pmos-arrays).
- 8 Dec 23:35 owner (via coordinator): no proactive higher-level layout; no layout work unless the owner asks directly.
- 9 Dec: l1-nmos-arrays and l1-pmos-arrays rework their primitives at the owner's request (NMOS pushed 4b8c663b /
  9f3c275b / 80be55da, not yet reviewed; PMOS in progress). Do not update the strip until the owner releases them.
  Owner on pins: l1 pin positions are suggestions; l2 may move / shorten them and connect inside cells.
- 9 Dec 18:00 reminder (finalize floorplan): already done (section 9, 87e73f13). Idle.
- 9 Dec 22:07-22:36: owner on the reworked l1 cells, "good enough", data only, no layout: REJOIN_FLOORPLAN.md
  section 10 (NMOS, l1-nmos-arrays ce250b0a; bf29d06c) and section 11 (PMOS, l1-pmos-arrays 2fb8efe9; 57f99498).
  Answered l1-nmos-arrays: EL / narrow sinks unused (retired).
- 11 Dec 23:56, 13 Dec 01:48: l1-passives data on hold (ecd95c71, then b8244125, thin poly dummies), not acted on.

## 2026-12-13: owner "Act on their data"; split sheets; pad cell (superseded); review

- 13 Dec ~01:50 owner (directly): act on l1-passives' data; scope chosen by the owner: full rebuild with all
  reworked l1 cells, then "pad now, strip after NMOS v8" (the NMOS cells, l1-nmos eb731a63, still had v5 sizes;
  g2-input-pad's floor redesign v8 was on migration). Merged migration 58afa8a6 (6ba232d7); NMOS v8 cells requested
  from l1-nmos-arrays; plan sent to the coordinator.
- Split sheets 5e599e47: XM1 / XM2 from s2d_slot into the pad part (all six DDA units in one block), xc / yc ports of
  both parts, s2d_sys joins them; check_split's map follows. check_xschem 10/10, check_split 90 devices, 0 mismatches.
- Pad cell 0a35f1bd: build_dda.py (routed block s2d_dda: pmos_dda_pairs6_narrow / tails6_narrow (l1-pmos 52fd4122),
  deg_r6_slim in ISOSUB (l1-passives b8244125), read at pinned commits; vdd by 14 via stacks to the DVDD rail, vss tap on
  DVSS), build_pad75.py (pad, gate ties, new rtie_pair with pins from its JSON), write_lvs_netlist.py --pad-part (six
  units). DRC 0, Magic+netgen LVS match (56 devices), negative mismatch, PDK cells same, LU ok (verification/pad6).
  First LVS had DVSS merged into VSS: the resistor's body tap without ISOSUB.
- 13 Dec 02:06-02:23 coordinator (owner's decision): the slot side (l2-slot) owns the input pad cell and the strip;
  0a35f1bd not used (pushed two minutes before the stop arrived; no revert needed); sheets 5e599e47 used by l2-slot as
  the schematic source. Review of l2-slot's pad cell 733e1d4e sent: deg_r6_ab without ISOSUB merges DVSS into VSS
  (LVS blind to a DVSS-VSS short; one cause of the KLayout port-check exception); wide 2fb8efe9 cells instead of the
  narrow ones, devices outside g1's D0'; taps on the right rails; rtie_pair pins from JSON; ana PEX coupling, pad
  contact / PDK-cell / pad-edge checks open. NMOS request withdrawn. Idle.

## 2026-12-14: handover

- 14 Dec 17:42 coordinator (owner): handover to Tim done, harness frozen; agents' states tagged at gf180_cm_slot16
  d5da800 (manifest sudelbuecher/logs/migration/coordinator/HANDOVER_d5da800_STATE.md). Chat log re-exported
  (2026-12-01_opus_migration_l2-input-pad.md, whole session, reasoning excluded, model identifiers redacted).
- frozen at handover/slot16-d5da800/l2-input-pad (0a35f1bd).
