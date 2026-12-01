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
