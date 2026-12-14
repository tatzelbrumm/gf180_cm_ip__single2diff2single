# RUNLOG h-harness (gf180mcuD migration)

Session `h-harness`, branch `claude/h-harness` of `tatzelbrumm/gf180_cm_ip__single2diff2single`. Task
`docs/launch/H_harness_TASK.md` on `migration`. Times UTC. Tool outputs cited in the SUMMARY are in `outputs/` here.

## 2026-12-01 17:33 start
- Read COMMON_RULES.md, H_harness_TASK.md (migration @ afa32f0). Branch claude/h-harness fast-forwarded to afa32f0.
- /foss/setup.log: SRC_APT_FAILED, MAGIC_FAILED, NETGEN_FAILED -> `bash scripts/env/repair_setup.sh`: KLayout 0.30.12,
  Magic 8.3.706, netgen 1.5.332, CACE 2.11.0, "magic+PDK tech: ok" (64 s).
- Cloned read only: tatzelbrumm/gf180_cm_slot16 (0033b25), tatzelbrumm/gf180mcu_ocd_chipalooza custom_padframe
  (c66d733) and its chipalooza_logs branch (runs 3, 4 as baselines), the GF180 project template.
- State found: no slot circuit layout on migration (l2-slot not started); pad harness views of g1-pad-devices in
  macros/gf180_cm_io/harness/gf180_cm_io (merged).

## 17:35 scratch harness, phase A, first try (failed, my error)
- Scratch clone /var/tmp/hh/harness, PDK overlay with gf180mcu_ocd_alpha 0597ebd (fork's MINESWEEPING_NOTES item 2),
  custom_pads/gf180_cm_io replaced by the g1-pad-devices views.
- Ran clean-config..gds-slots without `git submodule update --init` first: wrappers/gds-slots could not read the IP
  submodules (power_stage.mag etc.), "I/O error in writing ../gds/slotN_wrapper.gds". Logs kept in
  outputs/phaseA_try1/. Rerun with the submodules step.

## 17:39 phase A, second try: 13 slot 16 pins missing (defect in the pad views)
- All steps rc 0, logs clean, but padframe.log: 13 lines "Moving label s16_an_* from metal3 to space";
  slot16_wrapper 50 labels, the 13 s16_an_0_*/s16_an_1_* gone (verilog/gl/slot16_wrapper_lvs.v lost them too).
- Cause: the gutted pad .mag views have the core pins as point labels (rlabel ... X Y X Y), the placeholders had
  rectangle labels over the stub. label_left_signal paints m3 on the label box: zero height, nothing painted.
- Fix in macros/gf180_cm_io/scripts/make_harness_views.py (stub_labels): rectangle labels over the Metal2 stub.
  Views regenerated: only the two top .mag files change (13 label lines); GDS XOR 0 against the old (bytes differ
  in the header timestamp only, old bytes restored), round trip XOR 0, LEF identical. Commit aeab8ef.
- Logs of this try: outputs/phaseA_try2_pointlabels/.

## 17:42 phase A, third try (fresh clone, fixed views): clean
- submodules, check, clean-config, config, padframe, wrappers, symbols, gds-slots: rc 0; padframe no "Moving label";
  slot16_wrapper 63 labels = slot_16.gds labels (name, layer, position).
- `check` rc 0 here (the try-2 rc 2 "STALE netlist/schematic/chipalooza_frame.spice" came from the re-run in a dirty tree).

## 17:37-17:50 package builder
- scripts/harness/build_handoff.py + check_slot16.py; package handoff/gf180_cm_slot16 (slot_16.gds byte copy of
  0033b25; pads from the harness views). check_slot16: all PASS. Negative tests with synthetic blocks: as intended
  (outputs/negative_tests.txt).
- Commits 3cb3541, b288e39, 1249a40 (package rebuilt from b288e39, bytes reproducible).

## 17:42 phase B
- First try: `make projects SLOTS=16` with s16_source file:///var/tmp/hh/pkgrepo -> "fatal: transport 'file' not
  allowed" (git default for submodules); not a harness problem. Logs outputs/phaseB_try1_filetransport/.
- Second try with GIT_CONFIG protocol.file.allow=always for these steps only:
  projects rc 0; setup-custom rc 2: found GDS/LEF/SPICE of both pads in pads/<pad>/, wrote magic/custom_io/*.mag;
  its only ERROR is gf180mcu_ocd_io__asig_5p0 (known mine); "Port index N is already used ... port order was
  modified" for both pads: final port numbering = .spice order (checked in the .mag).
  projects-gds rc 0: slot_16 at 375.76 1755.65. gds-prefill rc 0 154 s (12 "Error while reading cell" = SRAM,
  known). gds-final rc 0 68 s.
- check_chip.py: prefill and final: slot_16 XOR 0 vs package, placed once; both pads XOR 0 vs package GDS; no fill
  in aloisius box; final: 5 COMP dummy (22/4) in the papst box, all in the NDMY gap x 492.275-512.325.
- Fork's pad checks: pad_edge_check EDGE_SUMMARY ok both; pad_abutment_check_custom CUSTOM_OK both, custom_bad 3
  (sub-cell views), as g1-pad-devices reported.

## 17:47 phase C: extract-padframe, lvs-padframe (running)
- Baseline: run 4 (placeholder pads) lvs-padframe "Netlists do not match", 264 vs 265 nets.
- 17:5x message to the coordinator about the label defect and the fix (aeab8ef).
- 18:01 extract-padframe rc 0 811 s; lvs-padframe rc 0 29 s: "Netlists do not match", 199 = 199 devices, 259 vs 260
  nets. Run 4 (placeholders, chipalooza_artifacts_run4 results/comp_gf180mcu_padframe.out): 264 vs 265, same
  unmatched top-level nets (vdd3v3; pad_clk/DVSS vs vss3v3). NEW: gf180_cm_io__asig_in / _out fail at cell level
  (12 vs 10 / 13 vs 11 nets): extracted pad has DVDD, DVDD_uq18/20/22, DVSS_uq16/18, VDD_uq2 as separate ports
  (rail bands no longer joined inside the gutted pad); placeholders matched with 26 symmetries. netgen flattens
  them; top level unchanged. outputs/padframe_lvs_vs_run4.txt.

## 18:10 wrap-up
- Outputs copied to outputs/ (phaseA, phaseB, phaseC, the failed tries, baseline_run4, check and comparison files).
- SUMMARY (docs/migration/h-harness/SUMMARY.md) and package README updated; branch claude/h-harness pushed.

## 18:05-18:25 pin-list variant "split" (coordinator's request 17:55), later superseded
- make_harness_views.py --pins <json> (default output byte-identical); variant views: in `ana`, out 10 pins
  (directions assumed); Magic round trip XOR identical.
- build_handoff.py --wrapper: re-pins the art slot from slot16_wrapper.gds by the rule of the fork's
  make_slot16_dummy.py. Regression: with the 63-pin wrapper the result is XOR identical to the delivered art slot.
- Variant test build (/var/tmp/hh_split, custom_padframe c66d733): phase A clean, 61 slot pins (out pad pins y 97.2 to
  142.2, ana y 312.2); package re-pinned, checks pass; phase B as the default; phase C: lvs-padframe the same split
  rail band failure (views before the straps). outputs/split_variant/. Commit c4f70cc.
- 22:32 the coordinator dropped the split (wide pads instead, pin lists unchanged): variant files removed from the
  branch (history keeps them).

## 22:32 wide pads (coordinator, migration 017469b; fork wide-custom-pads-cm dc0a6f0)
- Merged migration (rail straps 766e98a, wide pads _w4_4 views). test_build.sh: BRANCH, S16_AN0/1; build_handoff.py
  --pad cell:pos:absorb (LEF width = 75 + 20 n checked); check_chip.py takes the pads from the package.
- Phase A on wide-custom-pads-cm with absorb=4: config accepts, padframe places the _w4_4 cells, no label moved,
  slot16_wrapper 63 labels = slot_16.gds (no re-pin needed). Fork checks: WIDE absorbs 4, CUSTOM_OK both;
  pad_edge_check --absorb 4 ok both.
- My error: started phase B before the package dir was rebuilt (a failed `git rm` broke the && chain): it cloned the
  old 75 um package. Killed, `make projects-clean SLOTS=16 FORCE=1`, logs to outputs/wide/aborted_B_wrong_package/.
  Rerun: `make projects` rc 2 "commit 112cd4e not found" = the freeze hash written by the aborted run; the clone is on
  the new package (58fc860, _w4_4 pads), so the following steps use the right files.
- Main package now wide (_w4_4, absorb=4); 75 um fallback package in handoff/variants/fallback_75um/.
- 22:37-22:52 phase B/C (wide): gds-prefill 140 s, gds-final 74 s, check_chip: slot_16 and both _w4_4 pads XOR 0 in
  pre-fill and final; extract-padframe 751 s; lvs-padframe: both wide pads "match with 2 symmetries with property
  errors" (nets 10 = 10, 11 = 11; the merged *_dss fingers 12->5, 8->1); top level 189 = 189 devices, 264 vs 265 nets
  = run 4 (vdd3v3 / vss3v3). outputs/wide/.
- 23:0x commit e0c1cac (wide package, fallback_75um, split removed), SUMMARY section "wide pads"; coordinator told.

## 2026-12-02 run 6 (owner's request via coordinator), see run6_bundles/README.md
- 23:51 start (fresh clone slot16-wide-gutted-pads 7019c7a); stage 1 published 00:2x; extract-top first attempt
  aborted (Magic FD_SETSIZE, open-file limit), rerun with ulimit -n 1024; stage 2/2b 00:40; container restart 01:45
  killed drc-final; restart stopped on the owner's word; stage 3 final 02:00 with tag chipalooza_logs_run6_final_20261202T0151.

## 2026-12-02 04:06-04:35 real input pad (coordinator)
- Views by scripts/harness/make_pad_views.py (new): box and pin-label fixes found on the way (raw bbox -40.16..115.16
  rejected by the box rule; whole-wire pin labels would move the frame strap by 253 um). Round trip XOR identical,
  view LVS match. Commits d2e5b0f, 0f69882.
- wide-custom-pads-cm head 62f46b9 refuses all wide pads (code not changed by that commit); test on
  slot16-wide-gutted-pads: real pad CUSTOM_OK, pad-frame LVS cell match (7 symmetries), one net per bus.
  outputs/real_input_pad/.

## 2026-12-02 04:30-04:55 rerun on wide-custom-pads-cm fed8813 (real input pad): see SUMMARY; outputs/real_input_pad_fed8813/. Abutment check of that branch is 75 um only.
- 04:55 abutment check of wide-custom-pads-cm ba94c12: all 5 pads CUSTOM_OK (3 WIDE 4+4); with a pad-only dir (symlinks to the 5 pad .mag) custom_bad 0; with the full mag dir the 8 sub-cells are CUSTOM_BAD (not pads).

## 2026-12-02 run 7 (coordinator), see run7_bundles/README.md
- 10:54 start (fresh clone wide-custom-pads-cm ba94c12, both real pads absorb=4,4, real slot_16 = l2-slot f9fb151);
  reruns as the pads changed on migration (RUN7_CHANGES items 5, 7); extract-top needed Magic `locking disable`;
  stale final .gz (gzip -n does not overwrite) found and fixed by hand. Stage 1 (GDS + all LVS) 12:40.
- 14:31 drc-final killed on the coordinator's order (owner abandoned the wide-pad flow; pads back to 75 um).
  Archived as it was: stage2-aborted bundles, no tag. Logs commit adffb42, artifacts 016603c, tree 19f03e1.

## 2026-12-02 22:47-23:15 run 8 (coordinator: Tim's 1 Dec harness, absorb-fill10-example cd187f2), see run8_bundles/README.md
- Package rebuilt with slot_16 of migration 457c21d (claude/h-harness 9a3581e); local gf180_cm_slot16 bd2d90e.
- Pass 1: setup_custom.sh's LEF annotation set FIXED_BBOX (0,0,155,350) (LEF ORIGIN dropped): pads 40 um off. Pass 2 with
  the pad LEF left out (local 4c5daa6): pads at run 7's positions, slot and pads XOR 0 vs package, gds-final rc 0.
- Finding: Tim's gen_padframe.tcl does not wire custom pad core pins; wrapper 52 labels (run 7: 63); all 13 pad core pins
  open in the final GDS. make setup: scripts/setup.sh missing. Bundles: artifacts 817b700, tree 7d1b48a, logs cadc70d.

## 2026-12-03 run 9 (coordinator), see fork_bundles/chipalooza_artifacts_run9/README.md
- ~11:20 UTC quick test build (to gds-prefill) of the package with the slot of migration 912d235b (claude/h-harness 59ab5b4) on
  absorb-fill10-example cd187f2, without the output pad LEF; found the frame-strip short. outputs/testbuild_912d235b/.
- Same day: harness views and pins on migration 912d235b (outputs/harness_update_912d235b/, pins_wrapper_912d235b/),
  check_slot16.py / check_chip.py for absent art (outputs/art_absent_checks/), 75 um output pad views (outputs/outpad75_16c69ca0/).

## 2026-12-03/04 runs 10 and 11 (coordinator), see run11_bundles/README.md
- Run 10: absorb-fill10-example cd187f2, pre-fill chip GDS (chipalooza_artifacts_run10 e7c44a4).
- Run 11: Tim's main fd1c3ba, both slot 16 pads 75 um: final chip GDS, extraction, LVS options A / A+ and padframe
  (chipalooza_artifacts_run11 782e564); drc-final in 19 deck groups with restart-safe markers after container restarts
  (second commit 8b3aabb): M1.2a at the slot / input-pad edge. outputs/run11_fd1c3ba/.
- Interface DRC tool (docs/migration/h-harness/interface_drc/ on claude/h-harness); package rebuilt with the fixed slot
  05e0f3ab (package_05e0f3ab/); pad-view provenance fix handoff/pad_views.json, accepted as bb5b2cdf (README d1313a14).

## 2026-12-04 run 12 (task V row 9), see docs/migration/h-harness/run12/README.md on claude/h-harness (final ddef7bbd)
- 15:46 to ~18:00 UTC: Tim's main 76eea2f + gf180_cm_slot16 main 914eea3 (slot md5 05e0f3ab), full flow; slot and pads XOR 0.
- lvs-top as committed stops (missing gf180mcu_ocd_io.spice, then the SecondaryProtection flatten); options A / A+ do not
  match; region LVS (slot + both pads as placed vs the schematic top) PASS (docs/migration/h-harness/region_lvs/).
- drc-final 19/19 groups: 7599 items, nothing in slot 16. Bundles fork_bundles/chipalooza_artifacts_run12{,_drc}/.
  Closed by the coordinator (migration 0bd31f1d).

## 2026-12-13 run 13 (owner, directly): Tim's main cce0874 + gf180_cm_slot16 main a3e981e, see outputs/run13/README.md
- 07:40 UTC start, fresh clone; config.txt: only s16_version (pads already named by Tim). Other slots pulled at their
  pinned commits (= current tips); slots 5 and 13 have no slot GDS there, slots 9 and 10 no project.
- Hand changes (scratch, only where the committed flow stopped): PDK overlay with gf180mcu_ocd_io fead0c4's asig_3p3,
  asig_5p0_minesd, asig_noesd (open_pdks e7a6777 lacks them; setup-custom rc 2 without); KLayout $$$CONTEXT_INFO$$$
  cells of slots 1 and 12 stripped before gds-final (Magic 8.3.706 has no gds stripglob; gds-final rc 0 without a file
  otherwise). Tools: docs/migration/h-harness/run13/tools/ on claude/h-harness (38e4e42e).
- Final GDS pushed ~10:10 UTC; slot and pads XOR 0. "Fill in the art boxes": check_chip.py had old hard-coded art
  positions (fixed, c8b7a95b); real result aloisius_art 0 fill, papst_text 5 COMP fill cells in a 20.05 um gap of its own NDMY.
- extract-top rc 0 as committed (no locking patch); lvs-top runs to the end, no match (841/1905 vs 757/1848; biasgen,
  bias_generator_fe; slot 16 pads not connected in the reference); padframe LVS no match.
- drc-final: `rest` group OOM-killed 11:19 (run 14 in parallel, 13.7 GB cgroup), requeued after run 14's DRC; complete
  18:28 UTC, 19/19 rc 0: 4900 items in 26 rules, inside slot 16 only MSLOT5.1 (slot vdd_5v0 Metal5 edge plate,
  28.25 um, merged with the frame's Metal5 into 44.86 x 101.84 um). Pushed 5ee73ef8.
- Container restarts (07:38, ~12:45, ~13:37) while idle without a monitor; DRC pieces in flight relaunched with resume.sh.

## 2026-12-13 run 14 (owner): gf180_cm_slot16 main d5da800, same flow, see outputs/run14/README.md
- Final GDS pushed 11:18 UTC (slot md5 7ca0de4a, pads unchanged; XOR 0; papst_text 6 COMP fill cells, aloisius 0).
- LVS counts identical to run 13. drc-final complete 16:34 UTC: 4900 items in 26 rules (design 4558 in 25, DPF.1 342),
  identical per rule to run 13; inside slot 16 / pad boxes only MSLOT5.1. Pushed 15a43702.

## 2026-12-14 handover
- Owner, via the coordinator: handover to Tim done, harness frozen; no new runs, no fork pushes.
- Chat log re-exported in full (turns 1 to 227) to ../../../chatlog/2026-12-01_opus_migration_h-harness.md; model
  identifiers and the owner's address redacted (address: the owner's keep-address wish has not been confirmed in this
  session's own chat).
- frozen at handover/slot16-d5da800/h-harness (38e4e42e)
