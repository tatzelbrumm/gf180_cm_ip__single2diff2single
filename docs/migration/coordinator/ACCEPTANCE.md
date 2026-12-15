# Acceptance record (coordinator)

Every milestone merged into `migration` is accepted by rerunning the acceptance commands of its task file here.
Summaries and exit codes are not evidence.

| Date (UTC) | Session | Branch @ commit | Command | Output file | Result | Merged as |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-01 15:40 | `g1-klayout-flow` | `claude/g1-klayout-flow` @ `4aec2da` | `FLOW.md` section 7: `pmos_pair_res.py --out macros/g1_pmos_pair_res --check` | `1_good.log`, `g1_pmos_pair_res.lvs.log`, `g1_pmos_pair_res.lvs.out` | PASS: KLayout DRC 743 rules, 0 items in the lyrdb; KLayout LVS "Congratulations! Netlists match"; kpex 2.5D netlist written; Magic DRC count 0; netgen "Circuits match uniquely" | merge after `34c322d` |
| | | | same, `--defect short` and `--defect gate` | `2_short.log`, `3_gate.log`, `*_bad_*.lvs.log`, `*_bad_*.lvs.out` | PASS (both caught): DRC 0 items, KLayout "Netlists don't match", netgen "Netlists do not match" | |
| | | | `sim_pmos_pair_res.py macros/g1_pmos_pair_res` | `4_sim.log`, `compare.md` | PASS: extracted netlist simulates, DC identical to reference (I(D) -10 uA, V(S) 3.958 V); gm at 1 GHz differs (parasitics), as expected | |

Output files of these rows: `sudelbuecher/logs/migration/coordinator/acceptance/g1-klayout-flow_4aec2da/` on `sudel_buecher`.
Tools: KLayout 0.30.12, Magic 8.3.706, netgen 1.5.332, kpex 0.6.8, after `scripts/env/repair_setup.sh`.
| 2026-12-01 17:09 | `g1-devices` | `claude/g1-devices` @ `770d714` | `testbenches/devices/run_all.sh` (SUMMARY section 10) | `acc_dev_run.log` | PASS: exit 0 in 1 min 30 s; all 16 `docs/migration/g1-devices/data/*.csv` rewritten and byte-identical to the committed ones (`git status` clean). Not rerun: the manual excerpt of item 2 (literature) | `d2ea8d3` |
| 2026-12-01 17:09 | `g1-pad-devices` | `claude/g1-pad-devices` @ `260830a` | `macros/gf180_cm_io/scripts/lvs_magic.sh` for `asig_in`, `asig_out` (replica legs) against `netlist/schematic/*.spice` | `*.magic.lvs/*.lvs.out` | PASS: netgen "Final result: Circuits match uniquely." for both | `121f434` |
| | | | the same for the plain output pad (layout regenerated with `make_pad_layouts.py` without replica arguments, not committed) against `asig_out_norep.spice` | `norep.magic.lvs/*.lvs.out` | PASS: "Circuits match uniquely." | |
| | | | negative test: replica layout against `asig_out_norep.spice` | `neg.magic.lvs/*.lvs.out` | PASS (caught): "Final result: Netlists do not match." | |
| | | | KLayout PDK DRC (`gf180mcu.drc`, variant D, deep) on both pads | `*.klayout.lyrdb`, `*.drc.log` | PASS: only `PL.8` 1 and `DCF.1a` 1 per pad (the coverage rules the session names; same on the unmodified gutted pad: taken from the session, not rerun) | |
| | | | room map `docs/ROOM_AND_LAYERS.md` against `layout/klayout/custom_pads/*.gut_report.json` | (inspection) | PASS: `ana` and `ng0` checked by hand; the room map's frame is gut report + (-0.16, 62.00) um, as stated on its line 4 | |

Output files of the 17:09 rows: `sudelbuecher/logs/migration/coordinator/acceptance/{g1-devices_770d714,g1-pad-devices_260830a}/`.
| 2026-12-01 17:11 | `g1-klayout-flow` | `claude/g1-klayout-flow` @ `42e4e76` (wrap-up) | `python3 scripts/primitives/cells/nmos_pair.py --out /var/tmp/acc_nmos --check` | `acc_nmos.log` | PASS: DRC 743 rules none, KLayout LVS match, PEX written, Magic DRC 0, netgen pass | merge after `48f64ea` |
| 2026-12-01 17:11 | `l1-pmos-arrays` | `claude/l1-pmos-arrays` @ `15d88f3` | `export USER=root; python3 -I scripts/primitives/pmos_build.py` | `acc_pmos.log`, `verification/drc/*/*.lyrdb`, `verification/lvs/*/*.lvs.log` | PASS: `pmos_unit_array6`, `pmos_unit_array4`: 0 lyrdb items; "Congratulations! Netlists match"; negative tests (swapped pin labels) "Netlists don't match" | |
| 2026-12-01 17:11 | `l1-passives` | `claude/l1-passives` @ `9bb475d` | `source .designinit && bash scripts/primitives/passives/run_all.sh` | `acc_pass.log`, `verification/<cell>/klayout_drc.lyrdb`, `klayout_lvs.log` | PASS: `deg_r6` (43.40 x 45.21 um), `deg_r4` (32.20 x 44.01 um), 150.003 kOhm per unit; KLayout DRC full deck only density/coverage rules (M1.4 to M5.4, MT.3, DCF.1b, 1 each), flow wrapper DRC none; KLayout LVS "Netlists match"; netgen "Circuits match uniquely". Negative tests not rerun (manual in the session's log) | |

Output files of the 17:11 rows: `sudelbuecher/logs/migration/coordinator/acceptance/{g1-klayout-flow_42e4e76,l1-pmos-arrays_15d88f3,l1-passives_9bb475d}/`.
| 2026-12-01 17:14 | `l1-nmos-arrays` | `claude/l1-nmos-arrays` @ `f6ebf43` | `export USER=root PDK=gf180mcuD PDKPATH=/foss/pdks/gf180mcuD; python3 scripts/primitives/nmos/run_nmos.py all` | `acc_nmos_arr.log`, `verification/<cell>/{drc,lvs,magic}/` | PASS: `oa_npair_slot` 93.4 x 12.4, `oa_triode_slot` 113.6 x 7.5, `nmirror_tree_slot` 137.7 x 9.8, `nmirror_tree_pad` 86.5 x 15.7 (too wide for a pad), `nsink_d2s_pad` 72.6 x 19.0, `ncasc_d2s_pad` 41.5 x 15.8 um: 0 lyrdb items each, "Congratulations! Netlists match" and netgen "Circuits match uniquely" each. Negative tests not rerun (`negative_pdk_lvs.txt`) | merge after `36de556` |
| 2026-12-01 17:14 | `l1-logic-macros` | `claude/l1-logic-macros` @ `eb83fc1` | `cd macros/glue/<c>; make magic-drc magic-lvs klayout-drc klayout-lvs` for `xgate`, `level_shift_5v`, `hv_inv_1` | `acc_glue_<c>.log`, `verification/{drc,lvs}/` | PASS: each Magic DRC "COUNT: 0", netgen "Circuits match uniquely", KLayout DRC 0 items, KLayout LVS "Netlists match". Testbenches not rerun; `level_shift_5v` latches with the slot supply off (session's finding, confirmed independently by `g2-slot` with `sw_lvl_shift`): not fail-safe | |
| 2026-12-01 17:16 | `l1-pmos-arrays` | `claude/l1-pmos-arrays` @ `18558cb` | `export USER=root; python3 -I scripts/primitives/pmos_build.py pmos_oa_mirror` | `acc_pmos_oa.log`, `verification/drc/pmos_oa_mirror.klayout.drc/*.lyrdb`, `verification/lvs/pmos_oa_mirror*/` | PASS: 126.08 x 28.74 um (fits the 37.35 um strip under the art); 0 lyrdb items; "Congratulations! Netlists match"; c2/c8 label swap "Netlists don't match" | merge after `0affd34` |
| 2026-12-01 17:26 | `g1-test-decks` | `claude/g1-test-decks` @ `f88a433` | `source .designinit; bash scripts/acceptance/run_all_models.sh` (13 min) | `acc_decks.log`, `<deck>/results/{ideal,wrong}/summary.md` | PASS: pass/fail ideal / wrong: input pad 92/0, 89/3; output pad 114/0, 108/6; replica bias 45/0, 42/3; enable control 15/0, 12/3; round trip 39/0, 37/2; summary files byte-identical to the committed ones (only COMMAND.txt start times differ). Item 5 deck (`acceptance/matched/`) not rerun (no gate) | merge after `104e899` |
| 2026-12-01 17:26 | `l1-passives` | `claude/l1-passives` @ `fe5bcd3` | `source .designinit && bash scripts/primitives/passives/run_all.sh` (3 min) | `acc_pass2.log`, `macros/passives/verification/<cell>/` | PASS for all nine: `deg_r6`, `deg_r4`, `capl_pair`, `capm_pair`, `capb_vref`, `capb_vcm`, `capb_cb`, `rser_pair`, `rtie_pair`: Magic DRC 0, netgen "Circuits match uniquely", KLayout DRC nothing beyond the coverage rules, KLayout LVS match | |
| 2026-12-01 17:33 | `l1-nmos-arrays` | `claude/l1-nmos-arrays` @ `cef528b` | `python3 scripts/primitives/nmos/run_nmos.py all` | `acc_b3_nmos.log` | PASS for all 11 (new: `nmirror_rb_slot` 139.2 x 10.4, `nmirror_bd_slot` 71.0 x 8.0, `nfold_rb_slot` 40.3 x 18.3, `oa_nsmall_slot` 14.3 x 19.2, `nsw_rb_slot` 10.0 x 10.2 um): KLayout DRC/LVS, Magic DRC, netgen | merge after `619ef2f` |
| 2026-12-01 17:33 | `l1-pmos-arrays` | `claude/l1-pmos-arrays` @ `b2e3e55` | `export USER=root; python3 -I scripts/primitives/pmos_build.py` | `acc_b3_pmos.log` | PASS for all cells built: "DRC clean; LVS match; negative LVS test fails as expected" (new: `pmos_oa_cascodes`, `pmos_s2d_loads`, `pmos_s2d_load_cascodes`, `pmos_d2s_loads`, `pmos_d2s_load_cascodes`, `pmos_s2d_bias_tails`, `pmos_d2s_bias_tails`, `pmos_rb_tails`) | |
| 2026-12-01 17:33 | `l1-logic-macros` | `claude/l1-logic-macros` @ `5b01a50` | per cell `make magic-drc magic-lvs klayout-drc klayout-lvs`; `row_placer.py demo_row.json && check_cell.sh demo_row` | `acc_b3_glue_<c>.log`, `acc_b3_row.log` | PASS with one open item. All 8 cells: Magic DRC 0, KLayout DRC 0. netgen "Circuits match uniquely" for 7; **`sw_lvl_shift`: "Top level cell failed pin matching"** (source layout labels vdd/vss vs schematic avdd/avss; session's diagnosis, not rerun): not cleared for use until fixed. KLayout LVS fails on the four cells with Avalon standard cells (netgen is the record there). Demo row (xgate + level_shift_5v + hv_inv_1, 25.6 x 22.3 um): Magic DRC 0, KLayout DRC 0, netgen match, KLayout LVS match | |
| 2026-12-01 17:40 | `g1-pad-devices` | `claude/g1-pad-devices` @ `c36e949` | `scripts/lvs_magic.sh` on `harness/gf180_cm_io/gds/<cell>.gds` against `harness/gf180_cm_io/spice/gf180_cm_io.spice`; the same on `layout/variants/cdm_right/<cell>.gds.gz` against `netlist/schematic/<cell>.spice`; KLayout PDK DRC on the variants | `h_<cell>.magic.lvs`, `v_<cell>.magic.lvs`, `v_<cell>.lyrdb` | PASS: netgen "Circuits match uniquely" for both pads, harness views and moved-block variant; variant DRC only `PL.8` 1 and `DCF.1a` 1. Not rerun: Magic round trip XOR, fork's edge and abutment checks (fork scripts) | merge after `39e8076` |
| 2026-12-01 17:40 | `g2-slot` | `claude/g2-slot` @ `fde9cd5` | `cd scripts/g2slot; python3 dist_sweep.py ... oa; python3 tracking.py; python3 slot_modes.py 3.0 ss / 5.5 ff` | `slot/dist_corners_oa.txt`, `tracking.log`, `slot_modes_*.txt` | PASS (reproduced): OA distribution 4.334 to 5.907 uA over the joint corners, supply 3.0 to 5.5 V relative change 0.29 to 1.43 %, output identical to the committed file; tracking V = I x R_unit: OA -12.8 / +19.6 %, BG -5.5 / +11.4 %, ideal 5 uA -23.2 / +32.7 %; slot modes rerun at 3.0 V ss and 5.5 V ff agree with the committed `slot_modes_3v0_ss.txt` / `slot_modes_5v5_ff.txt` to the last digit (-0.00 vs 0.00, 42.27 vs 42.26 uA), except the last line of each, `both_off` (all supplies off), where the two files differ; it reads 0 everywhere in the rerun. Note in both: `v3_off_en1` (vdd_3v3 off, vdd_5v0 on) shows bus0 = bus1 = 1.314 V and 54 uA: the known shifter latch, open. This is a device-table milestone, not the schematic acceptance (replica v3 and decks pending) | |
| 2026-12-01 17:50 | `l1-pmos-arrays` | `claude/l1-pmos-arrays` @ `359ab65` | `export USER=root; python3 -I scripts/primitives/pmos_build.py` | `b5/pmos.log` | PASS: 19 cells "DRC clean; LVS match; negative LVS test fails as expected", incl. `pmos_unit_array4` 35.72 x 116.58 um (fits the moved-block strip), `pmos_unit_stack4/2/6` | merge after `a0c02c2` |
| 2026-12-01 17:50 | `l1-nmos-arrays` | `claude/l1-nmos-arrays` @ `b0002f3` | `python3 scripts/primitives/nmos/run_nmos.py all` | `b5/nmos.log` | PASS: 19 cells, KLayout DRC/LVS, Magic DRC, netgen each PASS | |
| 2026-12-01 17:50 | `l1-passives` | `claude/l1-passives` @ `8518768` | `source .designinit && bash scripts/primitives/passives/run_all.sh` | `b5/pass.log` | PASS: 11 cells "magic_drc 0, netgen Circuits match uniquely, klayout_drc beyond die rules 0, klayout lvs Netlists match", incl. `pnp8`, `bg_res` (v2 values) | |
| 2026-12-01 17:50 | `g2-output-pad` | `claude/g2-output-pad` @ `b3a6510` | `cd macros/gf180mcu_IOPadDiff2Single/scripts; python3 m1.py` (typical, 27 C, vref 1.0 V, 1k // 100p) | `b5/d2s_m1.log` | PASS, reproduces the session's numbers: gain 0.5000; INL 0.29 / 0.18 / 0.13 / 0.11 mV; I_Q 198 / 205 / 231 / 236 uA; ring 293 / 301 / 332 / 339 uA; PM 76.2 to 77.1 deg; BW 2.00 MHz at 3.0 / 3.3 / 5.0 / 5.5 V. Device-table milestone; corners and deck pending | |
| 2026-12-01 17:50 | `g2-input-pad` | `claude/g2-input-pad` @ `3d85f7d` | `cd macros/gf180mcu_IOPadSingle2Diff/scripts/sim; python3 devtable.py; python3 accept.py 3.3 1.2 1.0 ...; python3 accept.py 3.0 1.1 1.0 ...` (45 runs each: 5 MOS x 3 R corners x 3 T) | `b5/s2d_devtable.txt`, `b5/s2d_accept_3v3.txt`, `b5/s2d_accept_3v0.txt` | PASS at 3.3 V: gain 1.997 to 1.999, INL (0.5 V) <= 1.652 mV, BW >= 1.87 MHz, enable 0.86 to 1.10 us, slot-off pad current <= 5.3 nA. **At 3.0 V INL up to 4.939 mV (ss, res_ss, 125 C)** against the 3.3 V limit of 2 mV: open point. Device-table milestone | |
| 2026-12-01 17:55 | `h-harness` | `claude/h-harness` @ `aeab8ef` (fix only; the package commits after it are not merged yet) | `git diff` of `macros/gf180_cm_io/harness/gf180_cm_io/mag/*.mag`; label boxes read from the files | (inspection) | PASS: the 13 core-side pins change from zero-size point labels to 76 x 320 unit rectangles over the Metal2 stubs; nothing else in the views changes (diff: two `.mag` files and the generator script). The effect in the harness (padframe paints the straps, slot16_wrapper has 63 labels) is the session's result in a scratch fork clone, not rerun | merge after `38f0272` |
| 2026-12-01 18:03 | `g2-slot` | `claude/g2-slot` @ `ac06585` | `cd scripts/g2slot; python3 dist_sweep.py ... bg; python3 rb_sweep.py oa ...; python3 slot_modes.py 3.3 typical ...` | `b6/slot/*.txt` | PASS (reproduced byte for byte): BG distribution corners, replica bias over 60 joint corners (vcm 1.1184 to 1.1825 V, vref 0.4755 to 0.8203 V; before the 1.12 V recentring, which is on a later commit), slot modes at 3.3 V. Device-table milestone v3; the decks' design runs are the session's (not rerun) | merge after `8150f4f` |
| 2026-12-01 18:03 | `l1-nmos-arrays` | `claude/l1-nmos-arrays` @ `dd3dc88` | `python3 scripts/primitives/nmos/run_nmos.py all` | `b6/nmos.log` | PASS: 20 cells, KLayout DRC/LVS, Magic DRC, netgen | |
| 2026-12-01 18:03 | `l1-pmos-arrays` | `claude/l1-pmos-arrays` @ `e8f15e0` | `export USER=root; python3 -I scripts/primitives/pmos_build.py` | `b6/pmos.log` | PASS: 19 cells, DRC clean, LVS match, negative tests fail | |
| 2026-12-01 18:03 | `l1-passives` | `claude/l1-passives` @ `a242703` | `source .designinit && bash scripts/primitives/passives/run_all.sh` | `b6/pass.log` | PASS: 16 cells, Magic DRC 0, netgen and KLayout LVS match, no DRC beyond the coverage rules | |
| 2026-12-01 18:12 | `l1-logic-macros` | `claude/l1-logic-macros` @ `3e782f6` | per cell in `macros/glue/*/`: `make magic-drc magic-lvs klayout-drc klayout-lvs` | `b7/glue_<c>.log` | PASS for 12 of 13 cells (8 harness cells less `sw_lvl_shift`, 5 Avalon gates): Magic DRC 0, netgen "Circuits match uniquely", KLayout DRC 0, KLayout LVS "Netlists match". `sw_lvl_shift`: netgen "Top level cell failed pin matching" (source pin names): still not cleared | merge after `97a2943` |
| 2026-12-01 18:12 | `l1-nmos-arrays` | `claude/l1-nmos-arrays` @ `2686c53` | `run_nmos.py all` | `b7/nmos.log` | PASS: 21 cells, all four checks | |
| 2026-12-01 18:12 | `l1-pmos-arrays` | `claude/l1-pmos-arrays` @ `b801e2d` | `pmos_build.py` | `b7/pmos.log` | PASS: 23 cells, DRC clean, LVS match, negative tests fail | |
| 2026-12-01 18:12 | `g2-slot` | `claude/g2-slot` @ `32d8ea1` | `python3 rb_sweep.py oa ...` | `b7/slot/rb_corners_oa.txt` | PASS (byte-identical to the committed file): vcm 1.0824 to 1.1443 V, vref 0.4755 to 0.8203 V over 60 joint corners; inside the per-supply window (LIMIT_CHANGES) | |
| 2026-12-01 18:12 | `g2-output-pad` | `claude/g2-output-pad` @ `7b4716a` | `python3 m1.py` | `b7/d2s_m1.log` | PASS: identical to the 17:50 run | |
| 2026-12-01 18:12 | `g2-input-pad` | `claude/g2-input-pad` @ `5cb3d1d` | `python3 accept.py 3.3 1.12 0.6 ...` (vcm 1.12 V, vref 0.6 V, 45 runs) | `b7/s2d_accept_3v3.txt` | PASS: gain 1.995 to 1.997, BW >= 1.871 MHz; INL over +-0.5 V up to 4.017 mV (sf, res_ss, 125 C), consistent with the input window of about +-0.4 V at constant vcm (LIMIT_CHANGES 18:00) | |
| 2026-12-01 18:20 | `g1-pad-devices` | `claude/g1-pad-devices` @ `0615202` (rail straps) | `NOTOPPORTS=0 scripts/lvs_magic.sh` (plain extraction as in the harness) on `layout/<cell>.gds.gz` and `harness/gf180_cm_io/gds/<cell>.gds` for both pads; KLayout PDK DRC | `b8/plain_*`, `b8/hplain_*`, `b8/<cell>.lyrdb` | PASS: netgen "Circuits match uniquely" in all four runs; top-cell ports DVDD, DVSS, VDD, VSS once each, no `_uq` ports (asig_in 22 ports, harness view of asig_out 11 ports); DRC only `PL.8` 1 and `DCF.1a` 1 per pad. cdm_right variant not rerun | merge after `f5e41bb` |
| 2026-12-01 22:40 | `g1-pad-devices` | `claude/g1-pad-devices` @ `f007ef2` (symmetric wide pads, n = 4) | `NOTOPPORTS=0 scripts/lvs_magic.sh layout/<cell>_w4_4.gds.gz ... netlist/schematic/<cell>.spice`; KLayout PDK DRC | `b9/<cell>_w4_4.*` | PASS: netgen "Circuits match uniquely" for both 155 um pads; top ports DVDD, DVSS, VDD, VSS once each; DRC only coverage rules (DCF.1a 3, DCF.1b, PL.8, M1.4, M2.4; the empty extension strips lower the density). Harness views and the fork's checks (session's runs) not rerun | merge after `82cfd31` |
| 2026-12-01 22:50 | `l1-nmos-arrays` | `claude/l1-nmos-arrays` @ `5378770` | `run_nmos.py all` (3 min 36 s) | `acc_n10.log` | PASS: 22 cells, all four checks; new `nsink_s2d_el` 34.78 x 93.53 um (fits the wide pad's 35.75 um strip) | merge after `07ccf7b` |
| 2026-12-01 23:20 | `l2-input-pad` | `claude/l2-input-pad` @ `6cd311b` (first integrated pad) | `macros/gf180mcu_IOPadSingle2Diff/scripts/layout/run_checks.sh <gds> gf180mcu_IOPadSingle2Diff netlist/lvs/gf180mcu_IOPadSingle2Diff_lvs.spice <out>`; separately the full PDK KLayout DRC | `acc_l2in_checks.log`, `acc_l2in_full.lyrdb`, `magic_lvs/*.lvs.out` | PASS: DRC 743 rules 0 items without density; full deck only coverage rules (DCF.1a 5, PL.8, M1.4, M2.4); netgen "Circuits match uniquely" (97 devices). Not rerun: the contact check of the kept ESD blocks (session's RESULTS.txt: PASS). Open: the sink array is a stand-in until nsink_s2d_el is swapped in; extraction and the deck on the extracted netlist pending | merge after `fd3b708` |
| 2026-12-02 00:40 | `g1-test-decks` | `claude/g1-test-decks` @ `6b5a4d9` (deck fixes found by `g2-input-pad`) | `bash scripts/acceptance/run_all_models.sh` (5 min) | `acc_td2.log` | PASS: all ten ideal / wrong counts unchanged (input pad 92/0, 89/3; output pad 114/0, 108/6; replica bias 45/0, 42/3; enable control 15/0, 12/3; round trip 39/0, 37/2) | merge after `677d663` |

## 2026-12-02 04:25 UTC: l2-input-pad finalizing round (`claude/l2-input-pad`, 2 Dec 04:04) — ACCEPTED, merged

Rerun by the coordinator in a clean worktree of the branch (commands from `docs/migration/l2-input-pad/SUMMARY.md`):
`make_pad_lohi.py 4 4`, `build_pad_wide.py`, `write_lvs_netlist.py`, `run_checks.sh` on
`macros/gf180mcu_IOPadSingle2Diff/layout/klayout/gf180mcu_IOPadSingle2Diff.gds.gz`, `check_pad_contacts.py ... --internal ana`.

| Check | Rerun result |
| --- | --- |
| Rebuilt layout vs committed | identical geometry (KLayout LayoutDiff) |
| KLayout DRC, PDK deck without density/antenna | 0 items |
| KLayout DRC, all decks | 7: DCF.1a 4, PL.8 1, M1.4 1, M2.4 1 (die coverage only, as reported) |
| Magic/netgen LVS | "Circuits match uniquely", 97 devices / 40 nets |
| Pad contact check | PASS |

Typical deck (not rerun; session's numbers, fixed templates): see STATUS 04:10. Open: INL at 5.0/5.5 V and the 5 V
input range fail in source and layout (g2-input-pad); enable test on the extracted netlist stalls (simulator).

## 2026-12-02 04:35 UTC: l2-input-pad, one top cell (`claude/l2-input-pad`, 2 Dec 04:07) — ACCEPTED, merged

The pad GDS had 16 unreferenced flattened primitives as extra top cells; now one top cell `gf180mcu_IOPadSingle2Diff`.
Coordinator check: XOR of the top cell against the layout accepted at 04:25 is empty on every layer, so the 04:25 DRC /
LVS / contact results carry over. Core-side pins (Metal2, 36/10 labels at y 349.75, pad-local um; cell -40..115):
vref -2.96, en_3v3_b 75.69, outn 76.35, outp 77.01, en_3v3 78.33, vcm 79.65, iref 80.97.

## 2026-12-02 04:45 UTC: l2-slot steps 1-3 (`claude/l2-slot`, 2 Dec 04:16) — ACCEPTED, merged

Block under the art `s16_core` (`macros/s16_core/layout/klayout/s16_core.gds`). Coordinator rerun in a clean worktree,
commands from the session's message (prims.py fetch needs the `claude/l1-*` branches fetched first).

| Check | Rerun result |
| --- | --- |
| Rebuild (`scripts/l2_slot/s16_core.py`) | "failed": [], XOR 0 against the committed GDS on every layer, one top cell |
| KLayout DRC (`scripts/l2_slot/drc.sh`) | 743 rules, violations {} |
| KLayout LVS (`scripts/l2_slot/lvs.sh`) | "Congratulations! Netlists match." |
| Magic DRC (`sak-drc.sh -m`) | no DRC errors |
| Magic/netgen LVS (`sak-lvs.sh`) | "Circuits match uniquely." |
| kpex 2.5D + `tb_s16_core.py` on the extracted netlist | iout1 = iout2 4.876 / 4.879 / 4.891 / 4.898 uA (OA) and 5.095 / 5.120 / 5.243 / 5.281 uA (BG) at 3.0 / 3.3 / 5.0 / 5.5 V; vcm_rb 1.099..1.139 V; vref_rb 0.589..0.636 V; I(vdd) 41.8..46.1 uA; start-up t90 iout1 1.48 us (OA, 3.0 V) — same as the session's numbers |

Open in l2-slot: bandgap block `s16_bg` outside the box, merge with the art in `slot_16`, SUMMARY.md.

## 2026-12-02 05:10 UTC: l2-slot steps 4-6 (`claude/l2-slot`, 2 Dec 04:29) — ACCEPTED, merged

Rerun in a clean worktree; slot art from `tatzelbrumm/gf180_cm_slot16` (`final/gds/slot_16.gds`, first delivery version).

| Check | Rerun result |
| --- | --- |
| `s16_bg.py` rebuild | "failed": []; XOR 0 against the committed `macros/s16_bg/layout/klayout/s16_bg.gds` |
| s16_bg KLayout DRC / LVS | 743 rules, violations {} / "Netlists match" |
| s16_bg Magic DRC / netgen LVS | no errors / "Circuits match uniquely" |
| `slot16_top.py` rebuild | "failed": []; XOR 0 for `slot_16.gds` and `s16_analog.gds` |
| slot_16 KLayout DRC (no density/antenna) | 743 rules, violations {} |
| slot_16 KLayout DRC, all decks | 777 rules: DCF.1a 5, DCF.1b, PL.8, M1.4..M5.4, MT.3 1 each (die coverage only, as reported) |
| `check_box.py` (art box) | PASS: Via4 0 in box, Metal4 16730 um2 shield, 47 Via3 all under Metal4 |
| s16_analog KLayout LVS | "Netlists match" |
| `extra_prims.py` | **not reproducible from the documented commands**: needs `scripts/l2_slot/.cache/src_pmos/`, which `prims.py fetch` does not create (its outputs are committed and pass); session asked to fix |

Open (session's list): s16_bg vss tie to the shield (substrate only today), supply straps, pad nets + RB0..RB3,
control row, bypass caps, s16_bg extraction, corners.

## 2026-12-02 05:15 UTC: l2-input-pad, one PR boundary (`claude/l2-input-pad`, 2 Dec 04:32) — ACCEPTED, merged

Coordinator check: no geometry change against the 04:25-accepted layout (XOR empty on every layer; the 16 removed
boundaries lay inside the kept one), one top cell; the fork's edge check (`wide-custom-pads-cm`,
`custom_pads/tools/pad_edge_check.py --pins --absorb 4,4`) gives EDGE_SUMMARY ok with 2 warnings (Metal2 tap straps
absent at the wide edges, as in the frame's rails-only stripe).

## 2026-12-02 05:58 UTC: l1-logic-macros, fail-safe shifter `ls_up_fs` (`claude/l1-logic-macros`, 2 Dec 05:39) — ACCEPTED, merged

Rerun in a clean worktree: `python3 macros/glue/scripts/ls_up_fs_layout.py` (XOR 0 against the committed GDS);
`make magic-drc magic-lvs klayout-drc klayout-lvs` in `macros/glue/ls_up_fs`: Magic DRC COUNT 0, KLayout DRC 0 items,
netgen "Circuits match uniquely", KLayout "Netlists match"; `testbenches/spice/run_lsfs.py`: results file identical
to the committed `testbenches/spice/results/ls_up_fs.md` (power-up peak <= 0.28 V, disable delay <= 5.6 ns, enabled
vddh current <= 581 nA at 5.5 V, disabled <= 116 pA). Earlier version (single input) rejected by the coordinator's
rerun at 04:55: 2.2 V power-up glitch, 1.39 us disable delay. Enabled-state current: limit proposal in LIMIT_CHANGES.

## 2026-12-02 06:10 UTC: g2-slot gate-level control (`claude/g2-slot`, 2 Dec 05:47) — ACCEPTED, merged

Rerun in a clean worktree with the session's commands:

| Check | Rerun result |
| --- | --- |
| `run_deck.py .../en_ctrl/en_ctrl.yaml --model g2slot` | summary rows identical to the committed ones: all functional rows pass; td_off <= 3.03 ns (limit 410 ns); I_vdd3 1.16 uA and I_vdd5 2.32 uA fail against 240 / 364 nA (limit proposals in LIMIT_CHANGES, owner) |
| `slot_modes.py` 3.0 / 3.3 / 5.0 / 5.5 V | outputs identical to the committed `gate_<v>.txt` |
| `ramp_glitch.py` | identical to `ramp_glitch_19fbd78.txt` (100 us ramp <= 0.026 V, en_3v3 0 V) |
| `check_ctrl_sheets.py` | "instances 47 MISMATCHES 0" (needs the `ls_up_fs` symbol from migration in `/var/tmp/claude-0/lsfs_sym/` until the session drops that path) |

## 2026-12-02 06:50 UTC: g2-output-pad full deck (`claude/g2-output-pad`, 2 Dec 06:20) — ACCEPTED, merged

Combined deck `macros/gf180mcu_IOPadDiff2Single/verification/acceptance/results/design/summary.md`: 114 rows, 0 fail,
0 error. Coordinator rerun (clean worktree): `m1.py` (gain 0.5000, I_Q 198..236 uA, PM 76.2..77.1 deg, BW 2.00 MHz);
`make_model_linc.py`; enable set `--model linc --tag dly`: summary identical; DC/range/mismatch `--model design --tag
p1b` on the head netlist (the committed one predates en_delay): every row passes, only the Monte Carlo rows move
(offset -8.7..13.2 mV vs -14.8..13.8 mV, limit 20) because the added devices change the random draws. Not rerun
(2 h jobs each): tran/thd, noise, drive, pd, fault, tracking. Known limits: all transient groups use linear
compensation caps (cap_nmos_06v0_b stalls ngspice); PSRR definitions reconciled (deck 29.3 dB min, limit 25).
Correction (06:55): the merge commit above was created with `commit -a` while 6 deck templates of the output pad were in
conflict, so it carried conflict markers in `templates/{tb_pd,tb_drive,tb_fault}.sch` and `templates/src/*.tb`.
Fixed in the next commit ("Fix the merge of claude/g2-output-pad ..."): the session's versions, byte-identical to
`claude/g2-output-pad`. No other file was affected (`git grep` for markers is empty).

## 2026-12-02 08:40 UTC: g1-test-decks template fixes (`claude/g1-test-decks`, 2 Dec 08:09) — ACCEPTED, merged

Iref compliance clamp in `scripts/acceptance/iref_source.spice` (diagnosis: l2-input-pad `ENABLE_DIAG.md`), fault
states 2/3 through 1 kOhm in both pad decks, shared templates from g2-output-pad (probe multipliers, tb_drive outward
sweeps + itl1/itl2 500, tb_track AC first, rshunt 1e12). Output pad operating point vref = vicm = vterm = 1.12 V
(slot vcm); drive group keeps 1.65 V. Coordinator rerun: output pad deck `--model ideal`: 114 pass / 0 fail (as
reported). Merge checked conflict-free before committing. Both pad decks to be rerun on their designs.

## 2026-12-02 09:05 UTC: g2-input-pad back-annotation + deck (`claude/g2-input-pad`, 2 Dec 08:37) — ACCEPTED, merged

Coordinator rerun of the session's commands A1-A3, B5-B8 in a clean worktree: `check_xschem.py` "8 of 8 sheets
match"; typical at 3.3 V gain 1.9965, INL(+-0.5) 0.544 mV, CM error 2.53 mV, ring 96.4 uA; at 3.0 V gain 1.9958, INL
0.770 mV; PM 89.4 / 79.9 deg (0.5 pF), BW 1.717 MHz, output noise 406 uV; loop sweep 45 corners per row: dm PM min
89.0 / 87.9 deg, cm PM min 75.0 / 59.7 deg (0.5 pF / unloaded), err 0; `make_lincap.py` no diff; deck design 77 pass
/ 6 fail (the vcm / window owner item), lincap 9/0, pexlincap 9/0 (enable on the extracted netlist fixed by the iref
clamp). Not rerun: mc.py (optional, long).

## 2026-12-02 09:30 UTC: g1-test-decks fallback fix (`claude/g1-test-decks`, 2 Dec 08:42) — ACCEPTED, merged

A failed measure never reads as the best case (swing/window edges, bandwidth/crossover, phase margin, t_on, settling,
enable delays; all templates). Coordinator rerun: input pad deck `--model ideal` 92 pass / 0 fail, `--model wrong`
89 / 3 (as reported). Design decks to rerun: input pad range/track/ac/enable, output pad track/ac/tran/enable,
round trip ac/track/tran, enable control tran.

## 2026-12-02 09:15 UTC: note on the l2-slot LVS acceptances (05:10 and later)

l2-slot reported that its `slot_16` layout (`claude/l2-slot` b6599cd) does not match g2-slot's top netlist
(`macros/slot_16/netlist/source/slot_16.spice`): s16_an_1_vref joined to vref instead of vcm, and the slot-level
nfets XPDV / XPDR / XDO0..11 missing. Its LVS still said "match" because the LVS reference was written by the layout
builder (`slot16_top.py`), not derived from g2-slot's netlist. So the 05:10 acceptance of `slot_16` / `s16_analog`
LVS proved layout = builder reference only, not layout = design. Ordered: references generated mechanically from
migration's netlists, script in the acceptance commands; coordinator reruns then. b6599cd not merged.

## 2026-12-02 09:25 UTC: l2-input-pad LVS reference equivalence (`claude/l2-input-pad`, 2 Dec 09:11) — ACCEPTED, merged

The pad's LVS reference (`write_lvs_netlist.py`) was hand-transcribed; now proven equal to the design:
`lvs_equiv.py --rev origin/migration` flattens the LVS reference and migration's source netlist, removes the same
dummies / series / parallel reductions on both sides (all listed), netgen: 68 = 68 devices, "Circuits match uniquely",
EQUIV: MATCH (coordinator rerun, identical). Negative tests (x/y swap, en_3v3_b tied to en_3v3) report MISMATCH.
With the 04:25 layout LVS this closes layout = design for the input pad.

## 2026-12-02 09:45 UTC: l2-slot complete slot_16 (`claude/l2-slot`, 2 Dec 09:26) — ACCEPTED, merged

Control row (50 glue cells, final s16_ctrl, ls_up_fs in/in_b), pad nets, RB0..RB3, XPDV/XPDR (l2s_pd), XDO0..11
(l2s_do), supply straps. Coordinator rerun on the committed GDS (no rebuild; the last three rebuilds were XOR 0):
slot_16 KLayout DRC 743 rules, violations {}; check_box PASS; slot_16 LVS `lvs_compare.py`: COMPARISON MATCH with the
four intended joined pins (en_3v3 pair, en_3v3_b pair, s16_an_0_vcm + s16_an_1_vref, vss_3v3 + vss_5v0 via
substrate); s16_ctrl DRC {} and "Netlists match"; `lvs_equiv_all.sh` against migration's netlists: slot and ctrl
EQUIV MATCH, negatives N1..N5 all MISMATCH. This replaces the 05:10 slot LVS acceptance (builder-written reference).
Open: control row not extracted / simulated at layout level.
Correction (09:50): the entry above is NOT merged. The merge stopped on a conflict in
`macros/slot_16/netlist/source/slot_16.spice`: l2-slot's `slot16_top.py` (`write_ref`) writes its LVS reference to
that path, which is g2-slot's design netlist; merging would replace the design by the layout reference. The checks
above passed (the equivalence reads migration's netlist with `git show`); merge after l2-slot moves its references to
`macros/slot_16/netlist/lvs/` and restores `netlist/source/slot_16.spice` to migration's version.
Update (10:00): merged now. l2-slot moved its references to `macros/slot_16/netlist/lvs/` and restored the design
netlist path (`claude/l2-slot`, 2 Dec 09:29). Coordinator rerun with the new path: slot_16 LVS COMPARISON MATCH (4
joined pins), `lvs_equiv_all.sh`: slot / ctrl MATCH, N1..N5 MISMATCH. Slot GDS unchanged since the 09:45 checks;
`macros/slot_16/netlist/source/slot_16.spice` unchanged by the merge.

## 2026-12-02 10:10 UTC: g1-test-decks vcm window, round-trip design models, edge interpolation (`claude/g1-test-decks`, 2 Dec 09:20) — ACCEPTED, merged

Coordinator rerun: pad_ref_rb on g2slot 39 pass / 6 fail (Ib 31.8-32.0 uA vs 25 uA: owner; four vref rows with IHP
bands: input pad window analysis requested); round trip designsrc (ac + tracking) 13 / 0, designlinc (tran) 2 / 0,
tracking swing 0.822..1.269 V; input pad deck ideal 92 / 0. Merge conflict only in the pad_ref_rb g2slot result files
(g2-slot's run vs g1's rerun with the new limits): g1's version taken. Note: the committed round-trip summary still
shows the first run's swing (-1.368 V) for the tracking rows; g1-test-decks to recommit.

## 2026-12-02 10:30 UTC: g1-test-decks vref window + round-trip recommit (`claude/g1-test-decks`, 2 Dec 09:44) — ACCEPTED, merged

Coordinator rerun: pad_ref_rb ideal 45/0, wrong 41/4 (now 10 % low; vcm below 1.03 V), g2slot 43/2 (Ib only, owner);
round trip designsrc ac + tracking (ideal and slot reference) 23/0. Merge conflict-free.

## 2026-12-02 11:00 UTC: l2-output-pad final pad (`claude/l2-output-pad`, 2 Dec 10:30) + l1-nmos-arrays BN fix — ACCEPTED, merged

Coordinator rerun in a clean worktree: `make_pad_wr.py 4 4`, `cells.py`, `check_all.sh` (rebuild, routing complete):
DRC only DCF.1a 5, PL.8, M1.4, M2.4; connectivity no open / short (49 nets); Magic/netgen LVS MATCH; `lvs_equiv.py`
(structural reference vs back-annotated schematic): "Circuits match uniquely"; `esd_contacts.py` PASS (16500, XOR 0);
fork edge check (`wide-custom-pads-cm`, `--pins --absorb 4,4`) EDGE_SUMMARY ok (2 Metal2 warnings as for the input
pad); rebuild XOR 0 against the committed GDS, one top cell; `iq_trace.py`: layout devices 198.9 / 205.9 / 237.0 uA
vs schematic 198.4 / 205.4 / 236.5 uA (3.0 / 3.3 / 5.5 V). Not rerun: extraction + sims, fail-safe, stress.
l1-nmos-arrays `nmirror_tree_pad` (BN one 6 um finger) merged with it. Open for g2-output-pad: BACKANNOTATION 1, 2.

## 2026-12-02 11:10 UTC: g2-output-pad layout back-annotation 1/2 (`claude/g2-output-pad`, 2 Dec 10:43) — ACCEPTED, merged

Coordinator rerun: `m1.py` identical to before (gain 0.5000, I_Q 198..236 uA, PM 76.2..77.1 deg); `check_sheets.py`
MISMATCHES 0. Deck: 114 rows, 1 fail = mm offset 21.3 mV (statistical; LIMIT_CHANGES 11:10, owner).

## 2026-12-02 11:25 UTC: l2-output-pad PDK-cell fix (`claude/l2-output-pad`, 2 Dec 10:52) — ACCEPTED, merged

Coordinator rerun: `pdk_cells_check.py` PDK_CELLS SAME for the output pad and the input pad GDS; drawn-layer XOR
against migration's output pad empty (only restored 36/10 texts in comp018green_esd_cdm differ); `lvs_equiv.py`
"Circuits match uniquely".

## 2026-12-02 11:30 UTC: l2-slot pin fix (`claude/l2-slot`, 2 Dec 10:52) — ACCEPTED, merged

Coordinator rerun on the committed GDS: DRC 743 rules {}; check_box PASS; lvs_compare MATCH; lvs_equiv_all slot/ctrl
MATCH, N1..N5 MISMATCH; `check_pad_pins.py` against h-harness's package slot_16.gds (claude/h-harness): PAD PINS PASS.

## 2026-12-02 11:50 UTC: l2-output-pad DVSS / VSS separation (`claude/l2-output-pad`, 2 Dec 11:00) — ACCEPTED, merged

Coordinator rerun (clean worktree, full rebuild): rebuild XOR 0 vs committed; vs migration only layer 23/5 (ISOSUB)
differs; DRC coverage only; connectivity no open / short; Magic/netgen LVS against the reference with separate DVSS
and VSS: "Circuits match uniquely", extracted subckt ports DVDD DVSS PAD VDD VSS + signals; lvs_equiv match; ESD
contacts PASS; pdk_cells_check SAME; edge check ok. Fixes the cell-level LVS failure in h-harness's pad frame.

## 2026-12-02 11:40 UTC: l2-output-pad ISOSUB into a sub-cell (`claude/l2-output-pad`, 2 Dec 11:20) — ACCEPTED, merged

Coordinator check: flattened XOR of the top cell against migration's (11:50 entry) empty on every layer; no 23/5
shape directly in the top cell; children = pad cell + gf180mcu_IOPadDiff2Single_isosub. Session's DRC/LVS/equiv/ESD/
edge/pdk-cell checks pass (geometry unchanged, so the 11:50 rerun results carry over).

## 2026-12-02 18:25 UTC: l1-nmos-arrays bg_npair_slot stacked (`claude/l1-nmos-arrays`, 2 Dec 18:12) — ACCEPTED, merged

Owner's request (common-gate devices side by side, abutted gates). Coordinator rerun:
`run_nmos.py bg_npair_slot`: 39.04 x 33.31 um, KLayout DRC / LVS, Magic DRC, netgen all PASS. s16_bg re-integration
by l2-slot pending.

## 2026-12-02 19:30 UTC: g2-slot drawn schematics + level_shift_5v control (`claude/g2-slot`, 2 Dec 19:04) — ACCEPTED, merged

Coordinator rerun: `scripts/g2slot/check_sheets.py` 12 sheets, TOTAL MISMATCHES 0; `check_ctrl_sheets.py` 48 / 0.
Owner (19:25): for the slot, the schematic is master; the layout follows it (s16_ctrl with level_shift_5v x8, inputs
inverted, hv_inv_1 output buffers; keeper an open owner decision, not drawn). Until l2-slot relays out the control
row, migration's slot_16 layout still has the ls_up_fs control row (layout behind schematic).

## 2026-12-02 19:40 UTC: g2-output-pad drawn schematics (`claude/g2-output-pad`, 2 Dec 19:10) — ACCEPTED, merged

Coordinator rerun: `check_sheets.py` 6 sheets (unit_r2, bias_tree_pd, d2s_mpdda_pd, d2s_sp2k, en_delay, top),
MISMATCHES 0 (now also checks sheet pins against .subckt ports). Netlist includes the swapped level-shifter inputs
(ae7d3e2); the output pad layout (archived wide pad) predates the swap: layout behind schematic until the pad
strategy is decided. Keeper: open owner decision.

## 2026-12-02 19:45 UTC: g2-input-pad drawn schematics (`claude/g2-input-pad`, 2 Dec 19:10) — ACCEPTED, merged

Coordinator rerun: `scripts/check_xschem.py` 8 of 8 sheets match the source netlist device by device. Templates from
the IHP repository (claude/c5-slot7-schematics). PNGs on sudel_buecher `sudelbuecher/logs/migration/g2-input-pad/
xschem_drawn/`. The owner will hand-edit unit_r2; afterwards hand-edited sheets are the source (generators not rerun).

## 2026-12-02 19:55 UTC: l2-slot control row from the schematic (`claude/l2-slot`, 2 Dec 19:33) — ACCEPTED, merged

Schematic master (owner): s16_ctrl with level_shift_5v x8 (inverted inputs) + hv_inv_1, no keeper (58 x 8 um strip
reserved per shifter). Coordinator rerun on the committed GDS: s16_ctrl DRC 743 rules {} and "Netlists match";
slot_16 DRC 743 rules {}; check_box PASS; lvs_compare MATCH; lvs_equiv_all slot/ctrl MATCH, N1..N5 MISMATCH;
check_pad_pins PASS. slot_16 layout now matches migration's schematic. s16_bg unchanged (hold).

## 2026-12-02 20:45 UTC: project top sheet and testbenches (`claude/g2-slot`, 2 Dec 20:29) — ACCEPTED, merged

`schematic/xschem/gf180_cm_ip__single2diff2single.sch` (slot_16 + both pads) and `testbenches/xschem/` (_tb_tran,
_tb_mode, _tb_powerup). Coordinator rerun: check_sheets 13 sheets TOTAL MISMATCHES 0; `tb_sheets.py tran mode` from
the sheets' own netlists (21/21 instances, 0 mismatches each): round-trip gain 0.997011, offset to vcm -0.345 mV,
I(vdd_5v0) 43.75 uA; modes out-vcm default +0.0991, mon +0.0994 (bus 1.204 / 1.006 V), swap -0.0994, bg_select
+0.0856, disabled en_3v3 0, 0.197 uA. Not rerun: powerup (85 s; session: 3.3 V off 0.014 uA, after 3.3 V drop
38.87 uA held on: keeper open). Also fixed: slot xschemrc PDK defaults (as_sc symbols found).

## l2-slot: s16_core repartition, phase 1 (claude/l2-slot f92fa16a), 2026-12-03 00:40 UTC

Rerun: `python3 scripts/l2_slot/prims.py fetch; python3 scripts/l2_slot/s16_core_partition.py <migration 847e50f6 worktree>`
(PDK=gf180mcuD, PDK_ROOT=/foss/pdks), rc 0. All 152 generated lines appear verbatim in section 2 of
`docs/migration/l2-slot/S16_CORE_PARTITION.md`; only the headings differ (the document numbers them 2.1 to 2.9).
48 sheet devices in s16_core, all with the sheet's model, W/L/nf and nets. **ACCEPTED** (report; no layout changed).
Phase 2 waits for the owner: decision 1 (bandgap legs), decision 2 (OA mirror split), dummies; and the owner's request
of 00:35: primitives annotated by dashed frames on the transistor-level sheets, as in the IHP project.

## l2-slot: s16_core repartition, phase 1 complete (claude/l2-slot d4fb62f9), 2026-12-03 00:30 UTC

Rerun of `s16_core_partition.py` against migration eec51b5e (with the owner's hand edits e218eb73): rc 0, all 117
generated table lines appear verbatim in `S16_CORE_PARTITION.md`. Primitive-to-schematic map (section 6,
`PRIM_SHEET_MAP.md`, `render/*_prims.png`, 95f2e4e9): sheets re-netlisted, 13 sheets, 0 mismatches (l2-slot's run;
images inspected by the coordinator). Section 7 (primitive inventory: 15 new cells, 8 retired) is a proposal, not
generated. **ACCEPTED** as the phase 1 report. Phase 2 waits for the owner's decisions 1 to 4 (section 4).

## Primitive re-layout (PRIMITIVE_RELAYOUT_TASK.md), l2-slot and l1-pmos-arrays cells, 2026-12-03 01:30 UTC

Reruns (USER=root, PDK=gf180mcuD, PDK_ROOT=/foss/pdks), each in a clean worktree of the branch head:

| Branch @ commit | Command | Result |
| --- | --- | --- |
| `claude/l2-slot` @ 833c8481 | `python3 scripts/l2_slot/relayout_prims.py fetch; python3 scripts/l2_slot/relayout_prims.py l2s_su_oa nsw_rb_slot l2s_tgp l2s_tsn bg_nsmall_slot l2s_n_w10l1 l2s_n_w1l1 l2s_n_w0p5l2 l2s_p_w4l1 l2s_p_w1l1 capb_cb_w12l12 capb_cb_w8l18 capb_cb_w6l24` | rc 0; every cell KLayout DRC 0 (capb_cb_*: lone-cell density rules only), KLayout LVS match, Magic DRC 0, netgen match; negative test fails as expected (capb_cb_w8l18 / w6l24 fail against the 12 x 12 netlist, as reported) |
| `claude/l1-pmos-arrays` @ 6b6bf081 | `python3 -I scripts/primitives/pmos_build.py pmos_oa_mirror pmos_oa_cascodes; ... --magic ...` | rc 0; both DRC clean, LVS match, negative test fails, Magic DRC 0, netgen match |

Rebuilt GDS vs committed GDS, KLayout XOR per layer: 0 for all 15 cells (l2s_su_oa, nsw_rb_slot, l2s_tgp, l2s_tsn,
bg_nsmall_slot, 5 generic l2s_n/p cells, 3 capb_cb variants, pmos_oa_mirror, pmos_oa_cascodes).
**ACCEPTED** as layouts. Owner decisions still open: capb_cb variant (l2-slot recommends 12 x 12). Back-annotation
for g2-slot: P8C 2 x 4 um -> 5 x 1.6 um (W 8 unchanged); P0C, P2C leave pmos_oa_cascodes. l1-nmos-arrays' 9 cells:
not yet accepted (owner: dummy gate net in 7 cells, DFLD removed in nfold_rb_slot, five cells larger than before).

Addendum 01:35 UTC: `claude/l2-slot` @ 826d5eb6 (renders redone, cropped, sizes in the image). KLayout XOR of all
15 changed GDS files against 833c8481 (the accepted state): 0 each. Acceptance carries over; only renders and docs
changed. Owner (in l2-slot's session): bg_nsmall_slot, oa_nsmall_slot, pmos_slot_switches (and P0C / P2C) are the
starting point for the block (stretto) stage, not final.

## Primitive re-layout, l1-nmos-arrays: nine gate-line cells, 2026-12-03 01:50 UTC

Branch `claude/l1-nmos-arrays` @ 6e33ad80 (BNC out of nfold_rb_slot; one-row guard ring on all nine cells). The next
commit 2b1982e1 changes only `macros/nmos_primitives/verification/RING.md` (latch-up table).

| Check | Command | Result |
| --- | --- | --- |
| Rebuild | `export USER=root PDK=gf180mcuD PDKPATH=/foss/pdks/gf180mcuD; python3 scripts/primitives/nmos/run_nmos.py bg_npair_slot oa_npair_slot oa_triode_slot nmirror_rb_slot nmirror_bd_slot nfold_rb_slot ncasc_d2s_pad ncasc_s2d_pad nab_d2s_pad --out <tmp>` | rc 0; all nine: KLayout DRC, KLayout LVS, Magic DRC, netgen PASS; negative LVS test does not match (PASS) |
| XOR | KLayout per-layer XOR, rebuilt vs `macros/nmos_primitives/layout/gds/<cell>.gds` | 0 for all nine |
| Latch-up | `scripts/l2_slot/lu_check.py` (claude/l2-slot bf1f9e2e) on the rebuilt GDS | all ok; values below, identical to RING.md |

| Cell | W x H um | Area um2 (before) | LU.3 um (<= 15) | LU.7 (>= 3 %) |
| --- | --- | --- | --- | --- |
| bg_npair_slot | 36.28 x 17.32 | 628 (679) | 2.88 | 3.5 % |
| oa_npair_slot | 58.25 x 16.10 | 938 (1007) | 6.27 | 4.9 % |
| oa_triode_slot | 12.28 x 23.24 | 285 (319) | 2.88 | 6.4 % |
| nmirror_rb_slot | 21.08 x 12.64 | 266 (298) | 3.78 | 8.2 % |
| nmirror_bd_slot | 22.88 x 11.74 | 269 (301) | 2.88 | 7.2 % |
| nfold_rb_slot | 44.96 x 6.84 | 308 (455) | 1.97 | 12.6 % |
| ncasc_d2s_pad | 44.84 x 15.12 | 678 (734) | 5.45 | 5.1 % |
| ncasc_s2d_pad | 34.96 x 14.44 | 505 (551) | 4.45 | 7.7 % |
| nab_d2s_pad | 32.54 x 12.44 | 405 (447) | 4.11 | 18.1 % |

**ACCEPTED** as layouts. nfold_rb_slot has no end dummies (DFLD removed by the owner); BNC is now a single transistor
placed by l2-slot at the block stage. The 13 other l1-nmos cells keep the double ring (RING.md lists the saving);
not in this task.

## Primitive re-layout, l2-slot: four single-transistor cells, 2026-12-03 02:00 UTC

`claude/l2-slot` @ 411fee12 (l2s_p_w2l1, l2s_n_w1l15, l2s_p_w8l1nf2; generic cells take nf) and @ b7ad4fa8
(l2s_p_w12l1nf2; the script change is one table entry).

| Check | Command | Result |
| --- | --- | --- |
| Rebuild, new cells plus the 10 accepted l2-slot cells built by the same code (nf change) | `python3 scripts/l2_slot/relayout_prims.py fetch; python3 scripts/l2_slot/relayout_prims.py l2s_p_w2l1 l2s_n_w1l15 l2s_p_w8l1nf2 l2s_su_oa nsw_rb_slot l2s_tgp l2s_tsn bg_nsmall_slot l2s_n_w10l1 l2s_n_w1l1 l2s_n_w0p5l2 l2s_p_w4l1 l2s_p_w1l1`; at b7ad4fa8 `... l2s_p_w12l1nf2` | rc 0; all 14: KLayout DRC 0, LVS match, negative test fails as expected, Magic DRC 0, netgen match |
| XOR, rebuilt vs committed | KLayout per layer | 0 for all 14 (so the nf change leaves the 10 accepted cells unchanged) |
| Latch-up | `lu_check.py` (bf1f9e2e) | see table |

| Cell | Device | W x H um | LU.3 / LU.4 um | LU.7 |
| --- | --- | --- | --- | --- |
| l2s_p_w2l1 | P2C | 4.78 x 5.48 | 2.52 | 9.7 % |
| l2s_n_w1l15 | BNC | 17.50 x 3.68 | 1.52 | 10.3 % |
| l2s_p_w8l1nf2 | P8C | 6.30 x 7.48 | 4.52 | 4.2 % |
| l2s_p_w12l1nf2 | PBCV | 6.30 x 9.48 | 6.52 | 2.8 % (< 3 %; block-level check decides, 7d7948c7 item 3) |

**ACCEPTED** as layouts.

Correction to the 01:30 entry: the back-annotation "P8C 2 x 4 um -> 5 x 1.6 um" is void. P8C is now the single
transistor l2s_p_w8l1nf2 (W 8, L 1, nf 2, fingers 4 um), as on the sheet; the sheet does not change.

## Repartition, l1-pmos-arrays: per-sheet PMOS cells, 2026-12-03 02:10 UTC

`claude/l1-pmos-arrays` @ c33b0ab6 (owner decisions 1 and 2, migration 717ddc1a).

| Check | Command | Result |
| --- | --- | --- |
| Rebuild | `export USER=root; C="pmos_oa_core_mirror pmos_dist_oa_mirror pmos_oa_cascodes pmos_dist_bg_mirror pmos_dist_bg_cascodes pmos_dist_bgv_cascode pmos_bg_mirror pmos_bg_cascodes"; python3 -I scripts/primitives/pmos_build.py $C; python3 -I scripts/primitives/pmos_build.py --magic $C; python3 -I scripts/primitives/ring_check.py $C` | rc 0; all 8: KLayout DRC clean, LVS match, negative test fails as expected, Magic DRC 0, netgen match; one n+ ring, COMP 0.36 um, one contact row |
| XOR | KLayout per layer, rebuilt vs committed | 0 for all 8 |
| Latch-up | `lu_check.py` (claude/l2-slot bf1f9e2e) | LU.4 <= 9.80 um everywhere; LU.7 below 3 % in pmos_dist_oa_mirror (2.2 %) and pmos_dist_bg_mirror (2.9 %): block-level check decides (7d7948c7 item 3) |

| Cell | Sheet | W x H um | LU.7 |
| --- | --- | --- | --- |
| pmos_oa_core_mirror | oa_core_pd | 26.56 x 24.46 | 4.0 % |
| pmos_dist_oa_mirror | bias_dist_pd | 94.46 x 24.46 | 2.2 % |
| pmos_oa_cascodes | bias_dist_pd | 11.50 x 19.10 | 8.2 % |
| pmos_dist_bg_mirror | bias_dist_pd | 41.56 x 25.08 | 2.9 % |
| pmos_dist_bg_cascodes | bias_dist_pd | 6.94 x 25.10 | 14.5 % |
| pmos_bg_mirror | bg_core_pd | 24.96 x 23.84 | 3.8 % |
| pmos_bg_cascodes | bg_core_pd | 6.94 x 18.20 | 16.1 % |

**ACCEPTED**: the 7 cells above. `pmos_dist_bgv_cascode` passes too but is not used (PBCV is l2-slot's single
transistor l2s_p_w12l1nf2); to be marked retired. Retired: pmos_oa_mirror, pmos_bg_leg_cascodes. Not yet built:
pmos_tree_mirror, pmos_vcm_tail (requested). The sheets' PMOS end dummies must be copied from these cells' reference
netlists (2 x W 4 L 4 nf 4 per mirror); sent to g2-slot.

## l1-nmos-arrays: single-contact-row ring on the other 13 cells, 2026-12-03 02:15 UTC

`claude/l1-nmos-arrays` @ 89ed17e7 (owner: "yes").

| Check | Command | Result |
| --- | --- | --- |
| Rebuild | `export USER=root PDK=gf180mcuD PDKPATH=/foss/pdks/gf180mcuD; python3 scripts/primitives/nmos/run_nmos.py all --out <tmp>` | rc 0; all 22 cells: KLayout DRC, KLayout LVS, Magic DRC, netgen PASS; negative LVS test PASS |
| XOR | rebuilt vs `macros/nmos_primitives/layout/gds/<cell>.gds` | 0 for all 22 (so the nine cells accepted at 6e33ad80 are unchanged) |
| Latch-up | `lu_check.py` (bf1f9e2e) | all ok except the four sink cells below |

| Cell | LU.3 um (<= 15) | LU.7 (>= 3 %) |
| --- | --- | --- |
| nsink_s2d_pad | **18.47** | 2.3 % |
| nsink_s2d_narrow | **19.82** | 1.9 % |
| nsink_s2d_el | 15.00 | 1.8 % |
| nsink_d2s_pad | 12.63 | 2.6 % |

**ACCEPTED**: the other 18 cells, i.e. the nine accepted at 6e33ad80 plus nmirror_tree_slot, nmirror_tree_pad,
nmirror_tree_s2d_pad, nmisc_d2s_pad, nen_s2d_pad, nsw_s2d_pad, oa_nsmall_slot, nsw_rb_slot, bg_nsmall_slot (the last
three are not used in the rebuild; l2-slot has its own versions). **NOT ACCEPTED**: the four sink cells,
until the internal tap strip (owner "tap strip", migration cbca8372) is in.

## g2-slot: layout dummies on the sheets (owner decision 4), 2026-12-03 02:20 UTC

`claude/g2-slot` @ 11839d6e (b62b57d9, c628af29, dab9aed8, 11839d6e). Rerun in a clean worktree:
`python3 scripts/g2slot/check_sheets.py` gives 13 sheets plus the top, TOTAL MISMATCHES 0. The added source lines
(`docs/migration/g2-slot/results/dummies/*_after.spice`) were read: the PMOS end dummies are 2 x W 4 L 4 nf 4 per
mirror with G on the gate net, D = S = B = vdd, as in l1-pmos-arrays' reference netlists (c33b0ab6, accepted);
DP0 = vpg vpg vpg vdd; DN0/1, DT0/1, DNP0/1 and the resistor stripes DR0..3 / DRV0..3 as listed in g2-slot's SUMMARY
section 11. No DFLD. **ACCEPTED**. Next: l2-slot reruns `frame_list.py` on this commit; g2-slot draws the frames.

## l1-pmos-arrays: pmos_tree_mirror, pmos_vcm_tail (owner decision 3), 2026-12-03 02:25 UTC

`claude/l1-pmos-arrays` @ f1a75251. Rerun of the 9-cell set (`pmos_build.py`, `--magic`, `ring_check.py`): rc 0;
pmos_tree_mirror (bias_tree_rb: BP, PBNC, MDPBN; 13.72 x 22.52 um) and pmos_vcm_tail (vcm_rb: BT, MDT0, MDT1;
16.72 x 22.52 um): KLayout DRC clean, LVS match, negative test fails, Magic DRC 0, netgen match, one ring, one contact
row. XOR 0 for all 9 against the commit, and the 7 cells accepted at c33b0ab6 are XOR 0 against that commit.
lu_check: LU.4 4.99 / 6.99 um, LU.7 6.2 % / 4.1 %. **ACCEPTED**. Retired (files kept): pmos_rb_tails,
pmos_dist_bgv_cascode, pmos_oa_mirror, pmos_bg_leg_cascodes. Side by side the pair is 686 um2 against 529 um2 for
pmos_rb_tails (second ring); merging the facing ring sides is a block-stage step (stretto rule: shared rings).

## l1-nmos-arrays: tap strips in the four pad sink cells (owner "tap strip"), 2026-12-03 02:20 UTC

`claude/l1-nmos-arrays` @ b38a9b66. Rerun `python3 scripts/primitives/nmos/run_nmos.py all --out <tmp>` (USER=root,
PDK=gf180mcuD): rc 0, all 22 cells PASS (KLayout DRC, KLayout LVS, Magic DRC, netgen, negative test). XOR against the
commit: 0 for all 22; against the 89ed17e7 rebuild: 0 for the 18 other cells, so only the four sink cells changed.

| Cell | W x H um | LU.3 um (<= 15) | LU.7 (>= 3 %) |
| --- | --- | --- | --- |
| nsink_d2s_pad | 58.46 x 27.89 | 5.93 | 3.4 % |
| nsink_s2d_pad | 62.18 x 40.57 | 6.32 | 3.7 % |
| nsink_s2d_narrow | 41.66 x 68.18 | 9.52 | 3.3 % |
| nsink_s2d_el | 33.86 x 98.49 | 9.52 | 3.3 % |

**ACCEPTED**. All 22 l1-nmos-arrays cells are now accepted at b38a9b66. Pins moved (port names unchanged); the pad
sessions re-place the sink cells (pin coordinates in `macros/nmos_primitives/layout/<cell>.json`).

## nmirror_tree_rb (l1-nmos-arrays 6a567e6a) and SF single transistor (l2-slot 75230c7b), 2026-12-03 02:30 UTC

| Cell | Command | Result |
| --- | --- | --- |
| nmirror_tree_rb (bias_tree_rb: NI, NBP, MDTN6, MDTN7; 20.28 x 10.53 um) | `run_nmos.py nmirror_tree_rb --out <tmp>` | all PASS (KLayout DRC / LVS, Magic DRC, netgen, negative test); XOR 0 vs commit; LU.3 1.97 um, LU.7 7.4 % |
| l2s_n_w2l6nf2 (SF, W 2 L 6 nf 2, source = bulk; 15.02 x 3.68 um) | `relayout_prims.py fetch; relayout_prims.py l2s_n_w2l6nf2 ...` | KLayout DRC 0, LVS match, negative fails, Magic DRC 0, netgen match; XOR 0 vs commit; LU.3 1.52 um, LU.7 10.9 % |
| l2-slot's 14 accepted cells, rebuilt with the s=bulk code change | same, 14 cells | all pass; XOR 0 vs 75230c7b and vs the accepted state (411fee12 / b7ad4fa8) |

**ACCEPTED**: nmirror_tree_rb, l2s_n_w2l6nf2. nmirror_rb_slot is retired (l1-nmos-arrays removes it from the generator).
Back-annotation for g2-slot: MDTN6 and MDTN7 are drawn as nf 2 each (LVS merges them; sheet W unchanged).

## l1-pmos-arrays: second contact row where LU.7 < 3 % (owner), 2026-12-03 02:35 UTC

`claude/l1-pmos-arrays` @ fddad169. Rerun of the 9-cell set (`pmos_build.py`, `--magic`, `ring_check.py`): rc 0, 9/9
KLayout DRC clean, LVS match, negative test fails, Magic DRC 0, netgen match. XOR 0 for all 9 against the commit;
against f1a75251 only the three mirrors changed.

| Cell | W x H um | LU.7 before | LU.7 now |
| --- | --- | --- | --- |
| pmos_oa_core_mirror | 27.56 x 25.46 | below 3 % | 8.1 % |
| pmos_dist_oa_mirror | 95.46 x 25.46 | 2.2 % | 4.5 % |
| pmos_dist_bg_mirror | 42.56 x 26.08 | 2.9 % | 5.8 % |

**ACCEPTED**. Pins moved by +0.5 um x / +1.0 um y; l2-slot re-places the mirrors.

## l2-slot: block bg_core_pd, 2026-12-03 02:35 UTC

`claude/l2-slot` @ 6b3e9b1b, sheets from `claude/g2-slot` @ 11839d6e. Rerun in a clean worktree:
`relayout_prims.py fetch; p3prims.py fetch; p3block.py <g2-slot checkout> bg_core_pd all`. bg_core_pd 116.2 x 59.7 um:
KLayout DRC 0, LVS match, negative test fails, Magic DRC 0, netgen match; XOR 0 against the commit; lu_check all wells
ok (lowest LU.7 3.8 %, the mirror well). **ACCEPTED**.

Not accepted: bias_dist_pd at eea9710f / 6b3e9b1b. Checks pass and XOR is 0, but three wells have LU.7 2.2 / 2.9 / 2.8 %.
It is rebuilt with the fddad169 mirrors and the second-row PBCV cell (l2s_p_w12l1nf2, 797633ce).

Rerun note: in a clean worktree `p3block.py` fails with `ModuleNotFoundError: l1_checks` unless
`relayout_prims.py fetch` runs first.

## l2-slot: PBCV second contact row and blocks bias_tree_rb, vref_s2d_rb, bypass_rb, 2026-12-03 02:45 UTC

`claude/l2-slot` @ 797633ce / 0b14d29f / b8d0bd3d, sheets from `claude/g2-slot` @ 11839d6e. Rerun in a clean
worktree: `relayout_prims.py fetch; relayout_prims.py l2s_p_w12l1nf2; p3prims.py fetch; p3block.py <g2-slot checkout> <block> all`.
Every row: KLayout DRC 0, LVS match, negative test fails, Magic DRC 0, netgen match, XOR 0 against the commit.

| Cell / block | W x H um | Latch-up (lu_check) | Metal3 (owner: Metal1/2, Metal3 only where needed) |
| --- | --- | --- | --- |
| l2s_p_w12l1nf2 (PBCV, two tap contact rows) | 6.30 x 9.98 | LU.4 6.52 um, LU.7 5.6 % (was 2.8 %) | none |
| bias_tree_rb | 40.3 x 29.52 | n-wells 19.4 % / 6.2 %, substrate 8.2 % | 24 um2 vs Metal2 74 um2: port stubs, crossings, pin jogs (per net in BLOCKS.md) |
| vref_s2d_rb | 49.16 x 18.92 | substrate LU.3 1.97 um, LU.7 12.4 % | 19 um2 vs Metal2 24 um2: same reasons |
| bypass_rb (capb_vref + capb_vcm, a242703) | 79.18 x 46.27 | no MOS, nothing to check | 7 shapes |

**ACCEPTED**. bias_dist_pd is rebuilt next with the fddad169 mirrors and this PBCV.

## l1-nmos-arrays: one S/D channel for facing rows (owner remark on nsink_s2d_pad), 2026-12-03 04:10 UTC

`claude/l1-nmos-arrays` @ 20604d0c. Rerun `run_nmos.py all --out <tmp>` (USER=root, PDK=gf180mcuD): rc 0, all 22 cells
PASS (KLayout DRC, KLayout LVS, Magic DRC, netgen, negative test). XOR 0 against the commit for the 8 changed cells.

| Cell | W x H um before | after | LU.3 um | LU.7 |
| --- | --- | --- | --- | --- |
| nsink_d2s_pad | 58.46 x 27.89 | 58.46 x 24.91 | 7.12 | 3.2 % |
| nsink_s2d_pad | 62.18 x 40.57 | 62.18 x 35.79 | 6.32 | 3.4 % |
| nsink_s2d_narrow | 41.66 x 68.18 | 41.66 x 64.10 | 5.43 | 3.5 % |
| nsink_s2d_el | 33.86 x 98.49 | 33.86 x 88.45 | 8.48 | 3.2 % |
| nmirror_tree_pad | 59.24 x 28.26 | 59.24 x 27.16 | 12.78 | 6.4 % |
| nmirror_tree_s2d_pad | 31.28 x 25.71 | 30.50 x 22.61 | 10.43 | 6.3 % |
| nen_s2d_pad | 31.26 x 15.61 | 30.48 x 14.51 | 2.84 | 16.2 % |
| nmisc_d2s_pad | 59.38 x 25.41 | 58.60 x 24.31 | 10.02 | 20.6 % |

**ACCEPTED**. nmirror_rb_slot retired (files kept, `macros/nmos_primitives/RETIRED.md`). Pins per net before / after:
`macros/nmos_primitives/verification/MERGED_PINS.txt`; users l2-input-pad and l2-output-pad re-place the cells.

## g2-slot: NMOS sheet dummies, block testbench limits, pad_ref_rb deck 35 / 46 uA, 2026-12-03 04:10 UTC

`claude/g2-slot` @ fd5d2c48. Rerun: `scripts/g2slot/check_sheets.py` (13 sheets, 0 mismatches); all 11
`macros/<block>/testbenches/xschem/run_<block>_tb.py --corners all`: rc 0, no FAIL row (CT-P1 <= 10 kOhm: 0.67 .. 5.98
kOhm; LS-P1 0.2 .. 0.8: 0.283 .. 0.483; PRB-R1 9.6 .. 12.7 uA: 10.68 .. 11.56 uA);
`scripts/acceptance/run_deck.py macros/slot_16/verification/acceptance/pad_ref_rb/pad_ref_rb.yaml --model g2slot -j 4`:
49 pass, 0 fail. **ACCEPTED**. Layout blocks are LVS-checked against these sheets from now on (l2-slot told).

## g2-input-pad: split into pad part, s2d_slot, s2d_sys (owner: input pair in the 75 um pad), 2026-12-03 04:10 UTC

`claude/g2-input-pad` @ 98cbd21c, in `macros/gf180mcu_IOPadSingle2Diff/`: `python3 -I scripts/check_split.py` and
`--sheet`: PASS, 89 devices, 59 nets, 0 mismatches against the unsplit amplifier; `check_xschem.py` 10 of 10 sheets
match; `--unsplit` 1 of 1. Negative test (XTPN drain and source swapped in `s2d_slot.spice`): mismatches reported.
**ACCEPTED**. Not merged yet: the acceptance deck's `--model design` still netlists `gf180mcu_IOPadSingle2Diff.sch`,
now the pad part alone; merge after g1-test-decks switches that DUT to `s2d_sys`.

## h-harness: absent art reported "absent, not checked" (owner: art out for now), 2026-12-03 04:25 UTC

`claude/h-harness` @ f113a30. Rerun `python3 -I scripts/harness/check_slot16.py macros/slot_16/layout/klayout/slot_16.gds
handoff/gf180_cm_slot16/final/gds/slot_16.gds handoff/slot_blocks.json`: art present: CHECK_SLOT16 ok, new line
"shield PASS 16730.44 um2". papst_text and aloisius_art pruned from both files: CHECK_SLOT16 ok with SKIP lines for art,
shield, papst_m45, papst_m3, aloisius. Pruned slot against the source with art: CHECK_SLOT16 FAIL (art, source), as it
must. `check_chip.py` not rerun here (the run 8 chip GDS is not in this container). **ACCEPTED** (check scripts only;
the branch's other commits are not part of this acceptance and are not merged).

## l2-slot: bias_dist_pd rebuilt, vcm_rb, oa_core_pd, s16_ls5; re-LVS of four blocks; frame list, 2026-12-03 04:35 UTC

`claude/l2-slot` @ b11069af, sheets from `claude/g2-slot` @ fd5d2c48. Rerun in a clean worktree (the rerun bug is fixed:
`p3prims.py fetch` now fetches the check library): `python3 scripts/l2_slot/p3prims.py fetch;
python3 scripts/l2_slot/p3block.py <g2-slot fd5d2c48 checkout> <block> all`. Every row: KLayout DRC 0, LVS match,
negative test fails, Magic DRC 0, netgen match, XOR 0 against the commit.

| Block | W x H um | Latch-up (lu_check --per-well) | Metal3 shapes |
| --- | --- | --- | --- |
| bias_dist_pd (fddad169 mirrors, two-row PBCV) | 182.24 x 33.08 | 10 n-wells: LU.4 <= 9.80 um, LU.7 4.5 .. 19.4 % (was 2.2 / 2.9 / 2.8 %) | 70 |
| vcm_rb | 80.98 x 44.92 | n-wells 15.5 / 15.5 / 4.1 %, substrate 27.1 % | 26 |
| oa_core_pd | 66.74 x 59.96 | n-wells 4.2 .. 21.9 %, substrate LU.3 10.52 um, 5.2 % | 49 |
| s16_ls5 | 27.13 x 23.3 | n-wells 18.8 .. 32.7 %, substrate 22.6 % | 19 |
| bg_core_pd (re-LVS, layout unchanged) | 116.2 x 59.7 | lowest LU.7 3.8 % | 55 |
| bias_tree_rb (re-LVS) | 40.3 x 29.52 | lowest 6.2 % | 32 |
| vref_s2d_rb (re-LVS) | 49.16 x 18.92 | 12.4 % | 18 |
| bypass_rb (re-LVS) | 79.18 x 46.27 | no MOS | 7 |

Metal3: short port stubs, crossings and pin jogs, a few um2 per net, listed per net in `docs/migration/l2-slot/BLOCKS.md`.
**ACCEPTED**: all eight. s16_ls5 has no keeper room (owner decision still open, l2-slot asks the owner).

Frame list `claude/l2-slot` @ 7c94103e (supersedes 56ed83e6): `python3 scripts/l2_slot/frame_list.py <g2-slot fd5d2c48
checkout> docs/migration/l2-slot/render docs/migration/l2-slot/frames` reproduces `frames/` exactly (renders differ in
the timestamp only); 74 rectangles, none enclosing another instance. **ACCEPTED**; g2-slot draws the frames.

## l1-pmos-arrays: pmos_unit_array4_g53 with two contact rows on the tail-well rings (owner: LU.7 < 3 %), 2026-12-03 04:45 UTC

`claude/l1-pmos-arrays` @ af5c76d1. Rerun: `python3 -I scripts/primitives/pmos_build.py` (all cells) and
`--magic pmos_unit_array4_g53`: rc 0, every cell DRC clean, LVS match, negative test fails; Magic DRC 0, netgen match.
XOR 0 for all 31 GDS in `macros/l1_pmos_primitives/layout/` against the commit. pmos_unit_array4_g53 37.42 x 125.78 um
(was 36.42 x 123.78); lu_check --per-well: tail wells LU.4 9.53 um, LU.7 6.0 % (was 2.9 %); 8 tub wells 15.5 %.
New generator option `tail_ring_rows` (default 1). Pins +0.50 x; top-edge pins +2.00 y, channel-edge and vbp +1.00 y
(OUTLINES.md, pmos_unit_array4_g53.json). **ACCEPTED**. l2-input-pad places it in the pad part.

## g1-pad-devices: cdm_right variant cells renamed *_cdmr (name clash with the default pad), 2026-12-03 04:50 UTC

`claude/g1-pad-devices` @ 31a2a1c5. Renamed: gf180_cm_io__asig_{in,out} and gf180_cm_io__asig_{in,out}_base -> *_cdmr;
PDK cells (comp018green_*) keep their names, their content equals the PDK cells. My rerun (KLayout, flat per-layer XOR):
renamed pad vs the 0615202e variant: 0 for both pads. Default pad and _cdmr pad read into one layout and each top
written out again: XOR 0 against its own file, both pads (no cell merged across the two forms). Magic/netgen LVS and
KLayout DRC as reported by g1-pad-devices (not rerun: XOR 0 to the checked 0615202e variant). **ACCEPTED**.
l2-input-pad drops its own rename and uses these files.

## l2-input-pad: pad part of the split input pad (75 um, cdm_right _cdmr, two-row array), 2026-12-03 05:05 UTC

`claude/l2-input-pad` @ a3bb07f8, in `macros/gf180mcu_IOPadSingle2Diff/`. Rerun in a clean worktree:
`scripts/layout/build_pad75.py <out>` regenerates the committed GDS (flat XOR 0); `scripts/layout/run_checks.sh`:
KLayout DRC 743 rules 0 items (all decks: PL.8 1, DCF.1a 2, die-level fill), Magic/netgen match uniquely;
`lvs_equiv.py --rev origin/claude/g2-input-pad` (98cbd21c pad-part sheet): MATCH, negative (F1/F2 gates swapped):
MISMATCH; `check_pad_contacts.py` against the _cdmr pad: PASS; `check_pdk_cells.py`: SAME, 16 cells equal to
gf180mcu_ocd_io.gds; lu_check --per-well: tail wells LU.4 9.53 um / LU.7 6.0 %, tubs 15.5 %; the pad's own clamp well
and substrate (22.66 / 21.02 um) are pad devices under Latchup_MK (IO.1-IO.4, LATCHUP_PADS.md). Cell 75 x 350 um;
core-edge pins outn 20.0, outp 25.0, vref 30.0, vbp 36.97, vcm 39.8, x 45.0, y 50.0 (pad-local x, Metal2 to y 350).
**ACCEPTED**. Merge into migration together with g2-input-pad's split (held for the deck's DUT switch).

## g2-slot: s2d_slot in slot_16 (input pad split, coordinator's net plan 04:35), 2026-12-03 05:15 UTC

`claude/g2-slot` @ 0c4561a9 (merges claude/g2-input-pad 98cbd21c unedited). Rerun:
`python3 -I scripts/g2slot/check_slot_split.py docs/migration/g2-slot/results/split/gf180_cm_ip__single2diff2single_before_split.spice docs/migration/g2-slot/results/split/slot_16_before_split.spice`:
PASS, 362 devices, 274 nets, 0 mismatches; one declared difference, s2d_slot's 49 devices on the slot's vdd_5v0 /
vss_5v0 instead of the ring vdd5v0 / vss5v0 (net plan). Negative test (x / y swapped at XS2D): FAIL, 8 mismatches, rc 1.
`check_sheets.py`: TOTAL MISMATCHES 0; `check_split.py --sheet`: PASS. `tb_sheets.py tran mode`: 21 instances, 0
mismatches each; tran gain 0.997001, offset -0.36 mV, vcm 1.1037 V; mode out-vcm 0.0989 / 0.0994 / -0.0994 / 0.0856 V,
disabled I(vdd_5v0) 0.25 uA. I(vdd_5v0) 98.2 uA (was 43.75 uA: the S2D core moved from the ring to the slot supply;
g2-slot's slot + ring total 434.021 vs 434.022 uA). Pad pins of slot_16 for the input pad: outn outp vref vbp vcm x y.
powerup testbench: not yet reported. **ACCEPTED** (powerup to follow). Merge into migration together with the
g2-input-pad split (held for g1-test-decks' DUT switch).

Addendum 05:25 UTC, `claude/g2-slot` @ e6ac9bcf: `python3 scripts/g2slot/tb_sheets.py powerup` (21 instances, 0
mismatches) reproduces g2-slot's numbers: vdd_5v0 on / vdd_3v3 off 0.033 uA (before the split 0.014 uA); all on
98.20 uA, vcm 1.1037 V, s16_an_1 1.20317 V; after the vdd_3v3 drop 38.89 uA (38.87); peak I(vdd_5v0) while vdd_3v3
is off 8.48 uA (0.91 uA), the charging of s2d_slot's capacitors (now on vdd_5v0) during the 5 V ramp. The powerup
deck now runs without KLU (`.option method=gear`, same tolerances): with KLU it stopped at 6.6 us ("timestep too
small"). **ACCEPTED**; e6ac9bcf joins the held merge.

## g2-slot: primitive frames drawn on the sheets (l2-slot's list 7c94103e), 2026-12-03 05:40 UTC

`claude/g2-slot` @ 9e23fa0c. Rerun `python3 scripts/g2slot/draw_frames.py` in a clean worktree: 74 frames, 0 errors;
every sheet's xschem netlist identical before / after the frames; the rerun leaves every .sch unchanged (only renders
rewritten); instance counts per sheet unchanged against 0c4561a9; `check_sheets.py` TOTAL MISMATCHES 0.
**ACCEPTED**; joins the held merge (g2-input-pad split, s2d_slot in slot_16).

## l2-slot: pad_ref_rb, s16_mode, s16_ctrl (all blocks of the slot sheet), 2026-12-03 05:30 UTC

`claude/l2-slot` @ 1e76e21b, sheets `claude/g2-slot` @ fd5d2c48. Rerun in a clean worktree, `p3prims.py fetch;
p3block.py <g2-slot checkout> <block> all` for all 11 blocks: each KLayout DRC 0, LVS match, negative test fails, Magic
DRC 0, netgen match, no LU violation, XOR 0 against the commit.

| Block | W x H um | Metal3 shapes |
| --- | --- | --- |
| pad_ref_rb (bias_tree_rb, vcm_rb, vref_s2d_rb, bypass_rb) | 136.44 x 98.79 | 31 |
| s16_mode (22 std cells) | 29.4 x 20.58 | 87 |
| s16_ctrl (s16_mode, 8 x s16_ls5, 10 xgate, 2 hv_inv_1) | 157.5 x 62.1 | 153 |
| s16_ls5 (moved to macros/s16_ctrl/s16_ls5/) | 27.13 x 23.3 | 19 |
| bias_dist_pd, vcm_rb, oa_core_pd, bg_core_pd, bias_tree_rb, vref_s2d_rb, bypass_rb | unchanged | unchanged |

**ACCEPTED**. Open: keeper room in s16_ls5 (owner decision asked by l2-slot); slot_16 floorplan (placement only) not
yet accepted, routing waits for the s2d_slot box confirmation. Also in this commit: lu_check leaves Latchup_MK
diffusion out of LU.3/LU.4/LU.7 (reported separately, IO rules), router Metal2 width patch (no change to earlier
blocks: all XOR 0 above).

## l2-slot 4daea819 (bypass_rb true MX, pad_ref_rb, slot cells, frame list 0ac80fac) and g2-slot b3769791 (RR dummies, frames), 2026-12-03 05:40 UTC

l2-slot, clean worktree: `p3block.py <g2-slot fd5d2c48> bypass_rb all` and `pad_ref_rb all`: all checks pass, sizes
unchanged (79.18 x 46.27, 136.44 x 98.79 um), XOR 0 against the commit. `p3slotcells.py <g2-slot 6d458b1e checkout>`:
l2s_pd 7.24 x 7.53, l2s_do 14.26 x 19.18, l2s_rbus 15.4 x 55.4 um (b7ad4fa8): KLayout DRC 0, LVS match, negative fails,
Magic DRC 0, netgen match, no dummy missing from the sheet (references differ from the committed ones in the header
comment only, sheet commit fd5d2c48 vs 6d458b1e). `frame_list.py <g2-slot 6d458b1e>` reproduces frames/ exactly.
g2-slot, clean worktree: `check_sheets.py` 0 mismatches; `draw_frames.py` (list 0ac80fac) 74 frames 0 errors, sheets
unchanged; `check_slot_split.py` PASS 362 / 274 / 0 with XRR0/1/6/7 declared as later dummies; `tb_sheets.py tran mode`
identical to 0c4561a9. **ACCEPTED** both. l2-slot merged now; g2-slot b3769791 joins the held merge.

## l2-output-pad dd26b72b (output pad rebuilt: accepted NMOS cells, level-shifter polarity ae7d3e20), 2026-12-03 05:50 UTC

Clean worktree of `claude/l2-output-pad` @ dd26b72b, `bash scripts/l2_output_pad/check_all.sh` (rebuild from scratch):

| Check | Result |
| --- | --- |
| Routing | 49 nets, pass 0 after rip-up, none failed |
| XOR rebuilt vs committed GDS | 0 |
| KLayout DRC (all but antenna, deep) | only DCF.1a 5, PL.8 1, M1.4 1, M2.4 1 (coverage / fill) |
| KLayout DRC antenna deck | 0 |
| conn_check | 49 nets, 333 terminals, no open, no short |
| Magic + netgen LVS vs structural reference | MATCH |
| `lvs_equiv.py` (structural reference vs schematic, same as migration) | Circuits match uniquely |
| `lu_block.py` amplifier part | LU.3 12.78, LU.4 9.53 um, LU.7 9.1 % / 5.9 % |
| `lu_block.py` block maxima | LU.3 20.55, LU.4 28.09 um, both inside the pad cell's output driver (x 21 ... 54) |
| `esd_contacts.py` | 16500 before / after, XOR 0, PASS |
| `pdk_cells_check.py` | PDK_CELLS SAME |

**ACCEPTED** (layout). **Merge held:** `scripts/l2_slot/lu_check.py` (l2-slot's file) was copied onto the branch at
bf1f9e2e's content by 2784e7d0; `git merge-tree` gives an add/add conflict with migration's 1e76e21b copy. l2-output-pad
told to merge migration taking migration's copy unchanged, rerun `lu_block.py` (the block maxima above are pad-driver
diffusion, expected to drop out as Latchup_MK under the 1e76e21b rules), then the merge follows.

### l2-output-pad ec2bfa47 (merge of migration, lu_check.py fix), 2026-12-03 06:00 UTC

`scripts/l2_slot/lu_check.py` on ec2bfa47 is identical to migration's (diff empty); GDS blob unchanged since dd26b72b;
`git merge-tree origin/migration ec2bfa47`: no conflict. Rerun `lu_block.py` at ec2bfa47 reproduces the committed
`lu_block.txt` exactly: block LU.3 12.78, LU.4 9.53 um, LU.7 40.6 % / 23.3 %; pad cell 0.84 / 0.84 um; 4851 um2 COMP
under Latchup_MK (pad driver, IO.1-IO.4, not checked by lu_check). **ACCEPTED, merged.** PEX (05143835) and fail-safe
deck (bd14eb6c) come along as results files; their acceptance follows with the typical / stress report.

Note 06:10 UTC: the fail-safe results file of bd14eb6c (on migration via 6bc0bb6a) came from a singular operating point:
8 floating Metal2 islands (36/10 pin boxes of the pad cell, core edge y 348.8..349.8). Its case C I(DVDD) 462.8 uA is
**superseded**. With l2-output-pad d709fde2 (floating nodes tied through 1 TOhm in the wrapper), case C gives 534.63 uA,
the same as the 2 Dec extraction. The rerun of fail-safe, typical, stress and I_Q is pending.

## g1-pad-devices 36276de7 (orphaned 36/10 pin boxes removed), 2026-12-03 06:25 UTC

Clean worktree @ 36276de7, `make_pad_layouts.py` rerun for asig_in, asig_out (plain and `--wide 4`): XOR 0 against
the commit. Flat per-layer XOR, migration vs 36276de7, for all six committed forms: only 36/10 differs; asig_in, _w4_4,
_cdmr 3 boxes at x 5.965, 10.330, 70.860, y 348.705; asig_out, _w4_4, _cdmr 8 boxes at x 3.360, 5.965, 10.330, 11.385,
68.670, 69.400, 70.130, 70.860, y 348.795. All other layers 0. Its LVS (16 runs) reported MATCH with byte-identical
outputs (not rerun: only unconnected pin-datatype boxes removed). **ACCEPTED, merged.** Consumers rebuild at their next
build: `*_wr4_4` (l2-input-pad `make_pad_lohi.py`, l2-output-pad `make_pad_wr.py`), harness view (h-harness).

## l2-input-pad: s2d_slot ee02c918 (layout d062c2ed) and pad part 76aaa1ec, 2026-12-03 06:45 UTC

s2d_slot, clean worktree @ ee02c918, in `macros/gf180mcu_IOPadSingle2Diff/`: `scripts/layout/build_slot.py` rebuilds
the committed GDS (flat per-layer XOR: none); `run_checks.sh ... s2d_slot netlist/lvs/s2d_slot_lvs.spice`: DRC 743 rules
0 items (all decks: density / fill only), Magic/netgen MATCH; negative (`s2d_slot_wrong_u0_xy.spice`): MISMATCH;
`lvs_equiv.py --top s2d_slot --rev 98cbd21c`: EQUIV MATCH; `lu_check.py --per-well` (1e76e21b): 11 n-wells LU.4 <= 9.64
um, LU.7 >= 3.2 %, substrate LU.3 10.43 um, 6.0 %. Box 150 x 140, pins as l2-slot 0ac80fac. **ACCEPTED as fallback**;
compaction (about 110 x 120) requested (owner: compactness first), new box to be confirmed by l2-slot first.

Pad part, clean worktree @ 76aaa1ec: `build_pad75.py <out>` = committed GDS (XOR none); vs a3bb07f8 only 36/10, 3
boxes (orphan pins removed, g1-pad-devices 36276de7). `run_checks.sh`: DRC 0 (all decks PL.8 1, DCF.1a 2), Magic/netgen
MATCH; `lvs_equiv.py --rev origin/claude/g2-input-pad` (98cbd21c): MATCH; contacts vs cleaned asig_in_cdmr: PASS;
PDK cells SAME (16); lu_check --per-well: amplifier wells ok (LU.4 <= 9.53 um, LU.7 6.0 % / 15.5 %), substrate LU.3
0.84 um, Latchup_MK diffusion reported separately (IO.1-IO.4). **ACCEPTED**. Merge held with g2-input-pad (g1-test-decks
s2d_sys deck).

## l2-output-pad 82d06f94 (extracted-pad decks of dd26b72b), 2026-12-03 06:55 UTC

Clean worktree @ 82d06f94: `sim_failsafe.py`, `sim_extracted.py`, `sim_stress.py` rerun; all three results files
byte-identical to the commit; no "singular matrix" in any log. Case C I(DVDD) 534.63 uA = 2 Dec extraction (schematic
534.04 uA); typical gain 0.5000, I(DVDD) 294 / 302 / 333 / 339 uA, BW 1.78 MHz at all four supplies; stress values
identical to 2 Dec, including the known disabled-pad overstress (6.07 / 6.15 V at -1 / +6.5 V on the pin). Supersedes
the bd14eb6c fail-safe file. **ACCEPTED, merged.** I_Q trace (`iq_trace.py`) not rerun (identical to 2 Dec as reported).

## l2-output-pad cfefa3e2 (output pad on the cleaned asig_out_w4_4), 2026-12-03 07:05 UTC

Clean worktree @ cfefa3e2: `make_pad_wr.py 4 4` = committed asig_out_wr4_4 (XOR none); vs migration: 36/10 only, 8
boxes (x 3.360 ... 70.860, y 348.795). `check_all.sh` rebuild: block = committed (XOR none); vs migration 36/10 only,
the same 8 boxes; DRC coverage only (DCF.1a 5, PL.8, M1.4, M2.4); conn 49 / 333 no open, no short; Magic/netgen MATCH.
Everything else as accepted for dd26b72b (only unconnected pin-datatype boxes removed). **ACCEPTED, merged.**

## l2-slot slot_16 5657c983 (assembled, routed; docs b97ef54d), 2026-12-03 07:20 UTC

Clean worktree @ 5657c983, `SLOT16_GDS=<gf180_cm_slot16 0033b25>/final/gds/slot_16.gds`, `p3prims.py fetch;
p3slotroute.py <g2-slot 6d458b1e> route / supplies / check / report`: routing succeeds on attempt 1; rebuilt
`macros/slot_16/layout/slot_16.gds` = committed (flat per-layer XOR none). KLayout DRC 0; KLayout LVS match, 39 ports
(joined: s16_an_0_vcm = s16_an_1_vref by the sheet's 0 V source, vss_3v3 = vss_5v0 by the substrate; deck run with
check_ports=false plus port_check, documented in SLOT_16.md); negative fails; Magic DRC 0; netgen match; lu_check
--per-well ok in every well, substrate LU.3 10.52 um; the seven Metal2 stubs overlap the input pad pins; Metal5 trunks
vdd_5v0 / vss_5v0 / vdd_3v3, short vss_3v3. 10a65e41 / b97ef54d: docs and docstrings only; retired
klayout/slot_16.gds removed (one slot_16.gds outside handoff/). **ACCEPTED as baseline.** Contains s2d_slot 150 x 140
(l2-input-pad d062c2ed); re-route follows the compacted s2d_slot (112 x 133, confirmed by l2-slot). Merge held with
the s2d group (g2-input-pad, g2-slot, l2-input-pad).

## g1-test-decks f719affa (input-pad deck on s2d_sys) and the held s2d merges, 2026-12-03 07:35 UTC

`--model design` hangs: the R1..R4 bodies of `gf180_cm_io__asig_in.sch` float since the owner's hand edit e218eb73
(confirmed by xschem netlist: `XR1 ana PAD net1 ...`; layout LVS reference has DVDD). Owner asked. Workaround models
with only that tie: presplitbodytie 72 / 6 / 5 error, sysbodytie 72 / 6 / 5 (pre-split b3fa81da: 77 / 6 / 0). Split
alone: 86 of 92 rows identical to the printed digit, the other 6 are mismatch Monte Carlo (sampling, all pass); the 5
errors (pd_3v3, 2 of 96 operating points) occur identically unsplit and split. Rerun in a clean worktree @ f719affa:
`run_deck.py ... --model sysbodytie -p dc_3v3_params pd_3v3_params ac_params -j 4`: dc_3v3 and ac parameter files
identical to the commit, pd_3v3 errors reproduced. **ACCEPTED**; the split changes no deterministic result.

Merged in order: g2-input-pad 98cbd21c (4594f724), l2-input-pad 76aaa1ec (ca85fc73, pad part + s2d_slot 150 x 140),
g1-test-decks f719affa (ca2fadce). g2-slot held until it applies the slot_modes patch (3802dea2). Open: R1..R4 body
fix (owner), then `--model design` rerun and removal of the *bodytie models; tb_pd op aid (g1-test-decks 60aa58e0).

## l2-input-pad e28c3c62 (s2d_slot compacted), g1-test-decks a2f967c2 (tb_pd op aid), l2-slot 3f5dbfdc (slot_16 re-routed), 2026-12-03 09:10 UTC

l2-input-pad, clean worktree @ e28c3c62, `build_slot.py` (variant compact, default): rebuild = commit (flat XOR none),
box 0 0 112 133; `run_checks.sh`: DRC 743 rules 0 items (all decks: density / fill only), Magic/netgen MATCH;
negative `s2d_slot_wrong_u0_xy.spice`: MISMATCH; `lvs_equiv.py --top s2d_slot --rev 98cbd21c`: MATCH; lu_check
--per-well: every well and the substrate ok. Reported: outp / outn layout C 71.8 / 85.6 -> 64.3 / 72.9 fF, coupling
21.2 -> 9.5 fF, f3dB 2.053..2.072 MHz, PM 89.1 / 75.5 deg. **ACCEPTED, merged** (bc87c28a = e28c3c62 + migration).

g1-test-decks, clean worktree @ a2f967c2: `run_deck.py ... --model sysbodytie --tag opaid -p pd_3v3_params -j 3`:
parameter file identical to the commit; rows 45-49 Pass (ring current off 0.468 / 0.689 / 2.864 nA). The retry runs only
when the first op fails (the unconditional 60aa58e0 moved 58 of 94 points and was replaced). Reported: all previously
converged points bit-identical; both tie models 77 / 6 / 0. **ACCEPTED, merged.**

l2-slot, clean worktree @ 3f5dbfdc, `SLOT16_GDS=<gf180_cm_slot16 0033b25>`, `p3slotroute.py <g2-slot 6d458b1e> route /
supplies / check / report`: routed on attempt 1; rebuild = commit (XOR none); KLayout DRC 0; LVS match, 39 ports
(joined pins as documented); negative fails; Magic DRC 0; netgen match; LU ok in every well (substrate LU.3 10.52 um);
the seven pad stubs overlap the pad pins. **ACCEPTED.** Merge after g2-slot (its sheets 6d458b1e are the LVS reference).

## l2-input-pad 4e2b7315 (deck on the split extracted model), 2026-12-03 09:20 UTC

Model pexsplit = extracted pad part 76aaa1ec + extracted s2d_slot e28c3c62 as s2d_sys, plus 20 fF per output [I].
Reported: full deck 76 pass / 7 fail / 0 error (sysbodytie 72 / 6 / 5). Differences: pd_3v3 rows Pass (converge in
the extracted netlist); input offset under mismatch Fail (min -20.539 mV vs +-20 mV; MC draws, sd 6.54 mV vs 7.45 mV
on sysbodytie, limit about 3 sd); bandwidth -12.6..-12.9 % (min 1.665 MHz, limit 1 MHz); other rows same status.
Rerun in a clean worktree @ 4e2b7315: `split_pex_model.py 20 1` regenerates the committed model unchanged;
`run_deck.py ... --model pexsplit -p ac_params pd_3v3_params -j 3`: both parameter files identical. **ACCEPTED, merged.**
Open: input offset limit vs mismatch spread (owner question 4).

## g2-slot 2289080c (slot benches on the split input pad), l2-slot 3f5dbfdc merged, 2026-12-03 09:35 UTC

g2-slot, clean worktree @ 2289080c, `cd scripts/g2slot; G2_TIMEOUT=3000 G2_JOBS=4 python3 slot_modes.py 3.3 typical`
(29 min): output identical to `docs/migration/g2-slot/results/slot_modes_split/slot_modes_3v3_split.txt` (14 / 14).
**ACCEPTED, merged** (4a5fdd84). Not covered: crit3, ramp_glitch, devv (separate g2-slot report, accepted separately).

l2-slot 3f5dbfdc (accepted 09:10, held for g2-slot): `git merge-tree` clean, **merged** (df8a385c).
slot_16 on migration: `macros/slot_16/layout/slot_16.gds`, top cell slot_16.

## h-harness d20c6d6 (harness update on migration 912d235b), 2026-12-03 10:05 UTC

Clean worktree @ d20c6d6, rerun of steps 1-4 (`make_pad_views.py` for both pads with the commands of the report,
`build_handoff.py ... --out <scratch>`):

| Check | Result |
| --- | --- |
| Input pad views (75 x 350, cdmr) | rebuilt gds vs committed: flat XOR 0; other view files identical |
| Output pad views (155 um, cfefa3e2) | rebuilt gds vs committed: flat XOR 0; other view files identical |
| Package `handoff/gf180_cm_slot16` | BUILD_HANDOFF ok; CHECK top / pins (63 = 63) / source XOR 0 / upper PASS; art checks SKIP (absent); pad gds.gz XOR 0; PROVENANCE differs only in commit ids and the sha256 of the regenerated (time-stamped) pad GDS; slot_16 sha256 same |

Not rerun: view LVS, pin-name comparison (step 5), no harness test build. **ACCEPTED (package).** Merge held:
1. `macros/gf180_cm_io/scripts/make_harness_views.py` is g1-pad-devices' file (70fe67a3); h-harness added `--pins`
   (c4f70cc8, rule 0). To be moved into h-harness's own script, the file restored to migration's content.
2. `docs/OPERATING_LIMITS.md` on the branch is the 1 Dec text ("slot circuits exist as schematics, not as layout"); to be
   brought to the state of migration 912d235b or left out of the merge.
Open (owner): the output pad is still 155 um (absorb 4); the 15:30 rule of 2 Dec (standard 75 um pads, no harness
changes) means the harness cannot take it as is.

h-harness 541b1ee (10:15 UTC): the two held items fixed. `git diff migration 541b1ee` outside h-harness's own folders
(docs/migration/h-harness, scripts/harness, handoff, macros/*/harness): only this file (older copy, not edited there);
`make_harness_views.py` and `docs/OPERATING_LIMITS.md` identical to migration; d20c6d6..541b1ee changes no package or
view file. `--pins` now in `scripts/harness/make_harness_views_pins.py`. **Merged** (24c0d14b). Open: OPERATING_LIMITS
update (listed [O] in docs/migration/h-harness/SUMMARY.md); g1-pad-devices' committed views in
macros/gf180_cm_io/harness/gf180_cm_io still carry the orphan 36/10 boxes (not regenerated after 36276de7).

## g1-pad-devices aaab30c9 (gutted-pad harness views regenerated), 2026-12-03 10:25 UTC

Clean worktree @ aaab30c9, `cd macros/gf180_cm_io; python3 -I scripts/make_harness_views.py <scratch copy of harness/gf180_cm_io> <rt>`:
exit 0; lef, mag, spice, verilog identical to the commit; the four top-cell gds flat XOR 0 against the commit. Old
(a1e5727e) vs new: 36/10 only, asig_in / _w4_4 3 boxes at y 348.705, asig_out / _w4_4 8 boxes at y 348.795 (the
orphan boxes of 36276de7); all other layers 0. Only macros/gf180_cm_io/harness/ changed. **ACCEPTED, merged** (4fab7e04).

## g2-slot 4ddc8bfa / b05fcece (crit3 after the input pad split), 2026-12-03 11:00 UTC

Clean worktree @ 4ddc8bfa, my own parallel driver over `crit3.deck()` / `simlib.run_deck()` in crit3's loop order
(G2_TIMEOUT=3000, G2_JOBS=4, 31.5 min): text and json identical to `results/slot_modes_split/crit3_split.txt` / `.json`
(72 / 72). b05fcece adds g2-slot's driver `scripts/g2slot/crit3_par.py` (no result change). Reported: new core-edge nets
vbp0 / x0 / y0 draw about 0 mA with the slot unpowered (old pins 0.4-4.6 mA); vbp0 forced to -0.5 V with the slot
powered pulls 2.9 mA from vdd_5v0 (fault case only, no change proposed); worst case unchanged, about 4.6 mA (slot
unpowered, pad net at 5.5 V). **ACCEPTED, merged** (c32b4f8a). ramp_glitch d38f5862 and devv b9433f86 pending.

## g2-slot d38f5862 (ramp_glitch after the input pad split), 2026-12-03 11:05 UTC

Clean worktree @ d38f5862, `cd scripts/g2slot; G2_TIMEOUT=3000 G2_JOBS=4 python3 ramp_glitch.py <json>` (12 s; no
cache in the script, 20 fresh decks; the 9 min per case of the lsv run came from latch chatter): text and json identical
to `results/slot_modes_split/ramp_glitch_split.txt` / `.json`. All 20 end off (vcm 0.000 V, I5 <= 146 nA); the two lsv
latch-ups are gone, not counted as a fix (only the en_3v3 load changed; keeper question open). New coupling during the
1 us ramp from s2d_slot's PMOS capacitances: en_3v3 0.24-0.33 V, vcm 0.13-0.32 V, outp up to 0.63 V, peak I5 39-87 uA.
**ACCEPTED, merged** (fdc8552d). devv b9433f86 (blind spot fix) pending its rerun.

## R1..R4 body fix (owner 5d7b49dd) and g1-test-decks 0fd0d8cb (deck on the drawn sheets), 2026-12-03 11:30 UTC

Owner decision 11:10: R1..R4 (ppolyf_u, PAD - ana) bodies on DVDD; sheet fixed by the owner (5d7b49dd, merged with
c82b18e0). xschem netlist of gf180_cm_io__asig_in.sch: only XR1..XR4 change, net1..net4 -> DVDD (vs e218eb73); equal to
macros/gf180_cm_io/netlist/schematic/gf180_cm_io__asig_in.spice and _magic.spice. The owner's oa_core_pd.sch hand edits
(ca61c82d) were lost in c82b18e0 and are worked in by dba1ba5d (three-way merge; netlist identical to migration).

g1-test-decks, clean worktree @ 0fd0d8cb: `run_deck.py ... --model design --tag cocheck -j 4 -p <17 parameter sets>`
(3 min 51 s): all 17 parameter tables identical to results/design/, summary table identical: 77 pass / 6 fail / 0 error.
Removed (g1-test-decks' files): models *_sysbodytie.spice, *_presplitbodytie.spice and their results (last at dba1ba5d).
Changes only in g1-test-decks' folders. **ACCEPTED, merged** (a3508bbd). l2-input-pad to switch its rerun commands
(results/sysbodytie_mc, sysbodytie_typ17, SPLIT_DECK.md) to --model design.

## l2-slot 1da17851 / 618f9d01 (no keepers; retired flat s16_ctrl build), 2026-12-03 11:35 UTC

Owner 11:35: no keepers. The accepted s16_ls5 / s16_ctrl / slot_16 never had keeper room; the 58 x 8 um strips existed
only in the retired flat build. Checked in a clean worktree @ 618f9d01: only l2-slot's files; the only GDS change is the
deletion of the retired macros/s16_ctrl/layout/klayout/s16_ctrl.gds; slot_16.gds, s16_ctrl.gds, s16_ls5.gds identical;
`import p3slot, p3slotroute, p3block, p3prims, p3report, p3slotcells` ok without loading slot16_top;
`python3 slot16_top.py` exits 1 with the retirement message. **ACCEPTED, merged** (7370af22).

## l1-logic-macros e67fee05 (lvlshift_up, level_shift_5v fail-safe rerun; delivered 2 Dec 13:15), 2026-12-03 11:45 UTC

Delivered 2 Dec 13:15 and not reviewed by the coordinator until now (missed). Clean worktree @ e67fee05:
`run_levelshift.py` (lvlshift_up, 7.5 min) and `level_shift_5v/.../run_levelshift.py failsafe` (6.8 min): all result files
(md, csv) identical to the commit. `make magic-drc klayout-drc magic-lvs klayout-lvs CELL=lvlshift_up_glue`: Magic DRC
COUNT 0, KLayout DRC no errors, Magic/netgen LVS OK, KLayout LVS "Netlists match"; regenerated netlists differ only in
paths / net numbering. Reported: lvlshift_up powers up low with slot 3.3 V off, latches high if switched off while high
(30/30); level_shift_5v powers up high (30/30). Not used in slot_16 (s16_ls5 uses level_shift_5v; no keepers, owner 3 Dec).
Changes only in macros/glue and docs/migration/l1-logic-macros. **ACCEPTED, merged** (0678f878).

## l2-slot 775ceee1 (slot_16 off the harness analog-pin strips), 2026-12-03 12:05 UTC

Finding: h-harness test build (sudel_buecher `sudelbuecher/logs/migration/h-harness/outputs/testbuild_912d235b/`):
Tim's `slot16_wrapper.gds` (harness `main`) has Metal3 strips at slot x 0.24..4.24, y 272.695..317.015 (`s16_an[0]`)
and y 102.695..147.015 (`s16_an[1]`); on the previous slot_16 they touched 7 / 6 slot Metal3 polygons (coordinator's
own check, `m3short.py` against the wrapper at harness main and at cd187f2).

Rerun in a clean worktree @ 775ceee1, `SLOT16_GDS=<gf180_cm_slot16 0033b25>/final/gds/slot_16.gds`,
`p3prims.py fetch; p3slotroute.py <g2-slot 6d458b1e> route / supplies / check / report`: routing attempt 1, no failed
nets; rebuilt `macros/slot_16/layout/slot_16.gds` = committed (flat per-layer XOR 0); `RESULTS.json` equal to the
committed one as data: KLayout DRC 0, LVS match, Magic DRC 0, netgen match, LU ok; harness_strips: Metal3 / Via2 within
0.28 and 0.30 um of the strips none; strip probe (strips inserted) LVS match, 7 + 6 pad labels on separate nets.
Independent coordinator check on the rebuilt GDS: wrapper Metal3 strips touch 0 slot Metal3 polygons; Metal3 and Via2
within strip + 0.28 um: 0. **ACCEPTED**, merged a519931d. The hand-off copy in `handoff/gf180_cm_slot16/` is
h-harness's to regenerate.

## h-harness 1c4eea28 (package with strip-fixed slot_16, test build rerun, OPERATING_LIMITS), 2026-12-03 12:15 UTC

Rerun in a clean worktree @ 1c4eea28 (`hh4_rerun.sh`: make_pad_views for both pads, build_handoff with
`macros/slot_16/layout/slot_16.gds`): BUILD_HANDOFF ok, CHECK top / pins (63 labels) / source PASS, art SKIP (absent).
Flat XOR 0: package slot_16 vs committed and vs `macros/slot_16/layout/slot_16.gds`; both package pad GDS vs committed;
output pad view GDS vs committed. PROVENANCE differs only in build paths, gzip hashes and the commit field. Test build
(scratch clone of harness absorb-fill10-example cd187f2, nothing pushed) not rerun by the coordinator: h-harness's
RESULTS on sudel_buecher f34af63 (`sudelbuecher/logs/migration/h-harness/outputs/testbuild_ec6bbe15/RESULTS.md`): 13/13
pad pins reach slot metal, no shared nets, strips touch 0 slot Metal3. OPERATING_LIMITS.md (8cfe993 / 3e6ad8f /
1c4eea28) read: written for migration ffecbeec; still to add today's owner decisions (offsets tolerated, input range
known limit +-0.35 V, output pad split). **ACCEPTED**, merged 085c9753. Fallback variant `handoff/variants/fallback_75um/`
kept frozen (option a).

## g2-slot 281261bb (devv fix and rerun, sequencing rule, frame crossings), 2026-12-03 12:20 UTC

- devv (b9433f86 / 4e994ed0 fix: every node and every cell read): clean worktree @ 0f11a3da,
  `cd scripts/g2slot; G2_TIMEOUT=3000 python3 devv.py 5.5 ff -40 default,bg_select,disabled` (47 min):
  output identical to `docs/migration/g2-slot/results/slot_modes_split/devv_5v5_ff_m40_split.txt` (diff: SAME).
  555 devices, 0 without node data, worst 5.50 V = the ring. devv.py unchanged up to 281261bb.
- devv ss 125 C (281261bb): same script, other corner; not rerun at merge time; spot rerun of the `default` case
  started 12:19 UTC: `G2_TIMEOUT=3000 python3 devv.py 5.5 ss 125 default` @ 281261bb, output identical to the `default` section
  of `devv_5v5_ss_125_split.txt` (555 devices, 0 without node data, same 12 lines). bg_select / disabled not rerun.
- Frame crossings (1f80aa66, owner: the [P] frames win): checked earlier in a clean worktree @ 1f80aa66: 0 crossings left,
  drop_crossing_frames.py idempotent, check_sheets 0 mismatches. Later commits: docs and results only.
- Sequencing rule (2ef727b4, 6fe2325d): documentation of the owner's decision; matches OPERATING_LIMITS (h-harness).
**ACCEPTED**, merged 140ff016.

## l2-output-pad f256b36f (output pad split proposal, revision 2), 2026-12-03 12:21 UTC

Clean worktree @ f256b36f, `python3 scripts/l2_output_pad/sim_split_cut.py` (one sequential run, 20 min): every table
row identical to `docs/migration/l2-output-pad/results/split_cut_tt.txt` (all sections, cuts source / G7 / G / GAB /
GABS). Differences only in text: the title line (the script still prints "cuts G, G+AB ..." without G7), section 5's
title ("in 0.05 V steps") and the committed file's closing note on the parallel parts. Simulation **reproduced**.
Proposal (PARTITION_75UM.md) read: default cut G7 (7 nets, no added devices) is fail-safe only with the rule "slot
vdd_5v0 on whenever the ring is up"; option (c) G+AB + pass switch XPS (5 added devices) is fail-safe without it.
**Option is the owner's; go pending.** Pin box: l2-slot's room check (12:10) needs the pins 6 um lower (pad x 26..56)
to fit 155 x 135 at slot (4.2, 2) without moving l2s_pd.

## g1-test-decks eec84be4 (input-pad deck at the known limit and v_cm 1.12 V), 2026-12-03 12:35 UTC

Clean worktree @ eec84be4, `run_deck.py macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/gf180mcu_IOPadSingle2Diff.yaml
--model design --tag cocheck -j 4 -p dc_3v3_params dc_5v0_params dc_iref_params window_3v3_params window_5v0_params`:
the INL and input-range rows in `results/design_cocheck/summary.md` are identical to the committed `results/design/`.
Changed rows (412fea35, 427359e4): INL <= 2 mV over u = +-0.35 V (3.3 V and 5 V groups); window limits vref -+ 0.35 V;
v_cm = 1.12 V in dc / window rows (interface value). Result on the design: 82 pass / 1 fail / 0 error (committed
eec84be4; ideal 92 / 0, wrong 89 / 3 gain rows only, not rerun). **Remaining fail:** INL over +-0.35 V, 3.3 V group,
max 4.313 mV, 4 of 90 runs, all 3.0 V / -40 C: ss MOS with res ss 4.31, res typical 3.20, res ff 2.12 mV; fs MOS with
res ss 2.23 mV (independent resistor corners; g2-input-pad's ">= -0.37..+0.40 V" was over 15 joint corners with the
resistor tied to the MOS corner). Left failing; recorded with the known limit (LIMIT_CHANGES). 2a1a92c3 (run_deck
pre-run check, output-pad deck prepared for d2s_sys) merged with it; its output-pad part is verified with the d2s_sys run.
**ACCEPTED**, merged eb286d50.

## g2-output-pad 3a9bd7de (output pad split sheets, option (c)), 2026-12-03 13:45 UTC

Clean worktree @ 3a9bd7de, in `macros/gf180mcu_IOPadDiff2Single`:
- `cd scripts; python3 check_sheets.py`: 9 cells ok, MISMATCHES 0; `--unsplit`: 22 devices ok, MISMATCHES 0.
- `python3 -I scripts/check_split.py --sheet`: source and drawn d2s_sys (xschem netlist) vs the unsplit pad: 101
  devices mapped 1:1 + 5 ADDED (Xpad.XPDH1 XPDH2 XPIN XPIP XPS), 68 nets mapped, TOTAL MISMATCHES 0.
- `python3 scripts/sim_split.py` (70 s): `verification/sim/results/split_gabs.md` identical to the committed file;
  values equal the GABS rows of l2-output-pad's split_cut_tt.txt (enabled gain 0.5000, PM 76.1 / 77.1 deg, BW 2.00 MHz;
  dead slot: 0 pad current, 0 back-power in all 12 rows).
- Reference: `netlist/source/unsplit/gf180mcu_IOPadDiff2Single.spice` = migration's pre-split pad netlist (diff: two
  comment lines only).
**ACCEPTED**, merged 7b459279. Open: XPDH1 / XPDH2 drawn 0.5 / 50 um; l2-output-pad's floorplan fits only L 30 (enabled
pull-down about 1.7 / 6.2 uA instead of 1.0 / 3.7, inferred): g2-output-pad settles it in the pad part sheet.
Downstream: g2-slot redraws the project top (XP1 is now the 12-pin pad part) and places XD2S; l2-output-pad repoints
scripts/l2_output_pad to netlist/source/unsplit/; g1-test-decks writes design_top = d2s_sys.

## g2-output-pad 3165a258 (option (c), XPDH1 / XPDH2 at L 30 um), 2026-12-03 14:20 UTC

Context: the owner chose cut G7 at 13:42 and returned to option (c) at about 14:10 (STATUS 1b8f9b01, harness RTL).
3165a258 is the last option (c) commit on claude/g2-output-pad; the later G7 commits 26c2adcb / d4d46a8d are not merged
and are being reverted on the branch.
Clean worktree @ 3165a258, in `macros/gf180mcu_IOPadDiff2Single`:
- Change against the accepted 3a9bd7de: XPDH1 / XPDH2 `l=50u` -> `l=30u` (netlist, sheet, draw_sheets), new
  `scripts/sim_pdh.py` and `verification/sim/results/pdh_l30.md`, split_gabs.md enabled I(DVDD) +0.7 / +2.4 uA.
- `cd scripts; python3 check_sheets.py`: MISMATCHES 0; `--unsplit`: MISMATCHES 0.
- `python3 -I scripts/check_split.py --sheet`: 101 mapped 1:1 + 5 ADDED (Xpad.XPDH1 XPDH2 XPIN XPIP XPS), 68 nets,
  TOTAL MISMATCHES 0.
- `python3 scripts/sim_split.py` and `python3 scripts/sim_pdh.py`: split_gabs.md and pdh_l30.md byte-identical to the
  committed files. Dead slot: 0 pad current, 0 back-power in all 12 rows (en_hvd reads disabled).
- Enabled pull-down at L 30: 1.67 / 6.13 uA at 3.0 / 5.5 V (tt 27 C); 0.95 .. 10.36 uA over tt/ff/ss/fs/sf x
  -40/27/125 C; en_hvd at most 36.3 mV below DVDD; gain, PM, BW unchanged.
**ACCEPTED**, merged 446c6090.

## g2-slot eeca35f8 (XD2S = d2s_slot in slot_16, output pad split option (c)), 2026-12-03 14:45 UTC

Clean worktree @ eeca35f8 and @ eeca35f8 merged with migration 578b493d (XPDH at L 30):
- `python3 -I scripts/g2slot/check_slot_split_d2s.py <before top> <before slot_16>` (files in
  `docs/migration/g2-slot/results/split_d2s/`): PASS 466 devices, 331 nets, 0 mismatches; declared ADDED XP1.{XPDH1,
  XPDH2,XPIN,XPIP,XPS}, identifications xp1.ag = s16_an_1_a, xp1.en_bdp = xs.xd2s.en_bd, supply move on XS.XD2S. The
  two "before" netlists are byte-identical to migration's at 7b459279 and 446c6090.
- `python3 scripts/g2slot/check_d2s_sheet.py`: PASS (5 subcircuits in 3 contexts); `--negative`: XI1 / XI2 lose
  their nets (std_inv_2 hazard caught).
- `check_sheets.py` TOTAL MISMATCHES 0; `draw_frames.py` 74 frames, 0 errors, netlist identical, tree unchanged;
  `drop_crossing_frames.py --check` 0 crossings; input-split `check_slot_split.py` (4 args) PASS 362 / 274 / 0.
- `tb_sheets.py tran mode powerup`: on eeca35f8 tran identical (gain 0.997001, I_vdd_5v0 183.298 uA). Merged with
  migration: all instances 0 mismatches, every voltage row identical, I(vdd_5v0) +0.82 uA in every enabled row
  (183.298 -> 184.12 uA, after_v3_drop 123.978 -> 124.8 uA) = the XPDH L 50 -> 30 change (3165a258).
  results/split_d2s/tb_sheets.txt still carries the L 50 currents; g2-slot refreshes it.
- Noted for the owner: after a vdd_3v3 drop with vdd_5v0 on, d2s_slot's latch holds the output pad enabled
  (vout 1.103 V = vcm, I(vdd_5v0) 124 uA); the sequencing rule excludes this state.
**ACCEPTED**, merged 0d3c2188.

## g2-output-pad f4c3f46e (enable / disable transients, option (c)), 2026-12-03 14:55 UTC

Branch since 3165a258: G7 commits 26c2adcb / d4d46a8d / 43122820 (pushed 14:09-14:20, before the owner's reversal
reached the session), reverted in 4c951041; `git diff 3165a258 4c951041 -- macros/gf180mcu_IOPadDiff2Single` empty.
Net change against migration: `scripts/sim_enable_split.py` and `verification/sim/results/enable_split.md` only.
Clean worktree @ f4c3f46e: `python3 scripts/sim_enable_split.py -j 4` -> enable_split.md byte-identical, 72 runs,
0 without result. Split (one net per core-edge signal) vs unsplit, tt/ff/ss x -40/27/125 C x 3.0/5.5 V:
enable t_settle <= 1.36 / 1.40 us (limit 5), pad - vref +1.8 / -201.1 vs +150.8 / -253.6 mV (limit +-400; XPS removes the
positive overshoot); disable t_settle <= 0.19 us, +3.2 / -2.9 mV. XPS charge sharing: a and ag both at DVDD before the
edge, no step. Solver: retries with itl1 = itl2 = 500, and one run (split, ff 125 C 5.5 V, disable) with 1 fF per node
(floating XPDH mid node pdh), marked in the table.
**ACCEPTED**, merged 6325b3d8.

## g1-test-decks 9a1f520c (output-pad deck on d2s_sys, option (c), vs unsplit), 2026-12-03 15:00 UTC

Report `docs/migration/g1-test-decks/D2S_SYS_DECK.md`. 19 groups (not tran / thd / enable_*, run on linc by g2-output-pad):
d2s_sys 97 pass / 2 fail / 0 error / 15 skip; unsplit reference 98 / 1 / 0 / 15. Clean worktree @ 9a1f520c,
`run_deck.py ...IOPadDiff2Single.yaml --model design --tag cocheck -j 4 -p ac_params`: all 10 ac rows identical to the
committed `results/design_d2ssys/summary.md`, including the **new Fail** Zout_1k 10.305 Ohm (limit 10; unsplit 9.313) at
ff MOS / ss R / 125 C / 3.0 V. Other Fail: mm offset (known deviation, both models). Accepted as a correct run of the
deck; the Zout_1k Fail is **open**: g2-output-pad proves the cause (XPS / XPDH) and sizes XPS; no limit change.
**ACCEPTED (deck and results)**, merged df6c8650.

## g2-output-pad 87f2970d (XPS 40u / 0.7u nf 5; Zout investigation; delta-T), 2026-12-03 15:25 UTC

Cause of g1-test-decks' Zout_1k Fail (10.305 Ohm at ff / ss R / 125 C / 3.0 V): XPS on-resistance (XPS -> 1 Ohm gives
9.314 = unsplit 9.313; XPDH removed: no effect). XPS widened to 40u nf 5 (smallest width within unsplit + 0.2 Ohm at all
180 ac conditions: max 9.514, worst +0.180 Ohm vs unsplit; l2-output-pad: fits in d2s_pps up to 64 um, nothing moved).
Clean worktree @ d47d3fab / 87f2970d, in `macros/gf180mcu_IOPadDiff2Single`:
- `check_sheets.py` 0 / `--unsplit` 0; `check_split.py --sheet` 101 1:1 + 5 ADDED, TOTAL MISMATCHES 0.
- `sim_split.py`, `sim_enable_split.py -j 4` (72 runs, 0 without result) and `sim_deltat.py -j 4`: split_gabs.md,
  enable_split.md and deltat_split.md byte-identical to the committed files.
- `sim_zout_split.py run131 unsplit split xps_r1`: 9.313 / 9.493 / 9.314 Ohm, rows identical to zout_xps.md. The 180-
  condition sweep was not rerun here; g1-test-decks' d2s_sys deck rerun is the independent check.
- Delta-T (pad - slot -20 .. +40 K, 3.0 / 5.5 V): gain unchanged, offset within 0.02 mV of isothermal, PM -0.4 .. +0.2 deg,
  BW 2.00 MHz, I_Q shifts within the method's uncertainty.
**ACCEPTED**, merged 94c63917.

## g1-test-decks d5973f80 (d2s_sys deck rerun with XPS 40u nf 5), 2026-12-03 16:25 UTC

Same 19 groups as 9a1f520c, netlist with XPS w=40u nf=5: d2s_sys 98 pass / 1 fail / 0 error / 15 skip = unsplit's counts.
Zout_1k Pass, max 9.514 Ohm (unsplit 9.419; XPS 8u 10.305). Only Fail: mm offset (known deviation), -24.222 / +21.148 mV.
Largest moves vs unsplit, all Pass: peaking 10..300 pF max 2.885 -> 3.039 dB (limit 4), Zout_1M max 201.8 -> 210.7 Ohm
(limit 300), PSRR 100 kHz min 29.35 -> 28.69 dB (limit 25), CMRR 1 kHz min 88.86 -> 87.59 dB, ring current 5 V max
353.2 -> 363.5 uA. Clean worktree @ d5973f80, `run_deck.py ...IOPadDiff2Single.yaml --model design --tag cocheck -j 4
-p ac_params ac_load_params`: all 13 rows identical to the committed results/design_d2ssys/summary.md.
Closes the Zout_1k Fail of 9a1f520c. **ACCEPTED**, merged 22400431.

## l2-output-pad 087b23cf (output pad split option (c): 75 um pad part + d2s_slot layouts), 2026-12-03 16:30 UTC

Layouts in `macros/gf180mcu_IOPadDiff2Single/layout/klayout/`: `gf180mcu_IOPadDiff2Single.gds.gz` (pad part on the 75 um
asig_out, XPS in d2s_pps 5 x 8 um, pins en_hvd vfb vabp a vcn2 b vabn at pad x 26..56) and `d2s_slot.gds.gz` (155 x 135,
flat, Metal1-3; same file since 61ae4656). The 155 um layout stays in history (cfefa3e2).
- Clean worktree @ 61ae4656, `L2SLOT=<l2-slot 28626503> bash scripts/l2_output_pad/check_split.sh` (with rebuild): all
  checks as below; rebuilt GDS vs committed: XOR 0 for both (bytes differ only in the GDS / gzip timestamps).
- Clean worktree @ 087b23cf, same command with `--no-build` (40u sheet): KLayout DRC pad DCF.1a / PL.8 only, d2s_slot fill /
  density only (DCF.1a/b, M1.4, M2.4, M4.4, M5.4, MT.3); antenna 0 / 0; Magic DRC only the pre-existing CO.4 x16 (PDK diode
  PCell in d2s_dio) and CO.1 x15 (l1 cell pmos_d2s_loads), both also in the accepted 155 um layout; LVS structural MATCH;
  LVS vs g2-output-pad's netlists pad / slot / d2s_sys "Circuits match uniquely"; LU pad LU.3 7.16 / LU.4 3.68 um, slot
  12.78 / 9.53 um, LU.7 ok; p3d2s PASS. Working tree after the run: only absolute paths in two magic_drc.tcl and p3d2s.json.
**ACCEPTED**, merged 4d4a3708. Next: l2-slot places d2s_slot and reroutes slot_16; h-harness views (c8ec260) and package.

## l2-slot 5140a7ee / 0759671b (d2s_slot placed, slot_16 rerouted, output pad split option (c)), 2026-12-03 16:45 UTC

Inputs: sheets migration a315b53d (= 5a268019 for slot_16 / s2d_slot / d2s_slot spice), d2s_slot LOCK 16c69ca0 (GDS = the
accepted 087b23cf file), slot frame gf180_cm_slot16 @ 0033b25. 0759671b = migration 5a268019 merged + final check record;
slot_16.gds unchanged since 5140a7ee (md5 e6867f65).
Clean worktree @ 5140a7ee, sheets worktree @ a315b53d, `p3prims.py fetch`, `p3d2s.py` (PASS), `p3slotroute.py <mig> all`
(rebuild) and `check`: KLayout DRC 0; LVS match, 41 ports (joined only vss_3v3 / vss_5v0); negative LVS fails as expected;
frame strips clear (no Metal3 / Via2 within 0.28 um); strip probe LVS match, pads 7 labels on 7 nets each, no shared nets;
Magic DRC 0, netgen match; LU 103 n-wells + substrate ok. Rebuilt slot_16.gds XOR 0 against the committed file (bytes
differ: GDS timestamps); RESULTS.json identical except key order.
**ACCEPTED**, merged cefd497e. Next: h-harness package with the 75 um output pad views (c8ec260) and the harness run.

## g2-slot 6553b4a1 (slot benches with the real output pad part, option (c)), 2026-12-03 16:50 UTC

Includes eb371418 (docs, bench scripts). Clean worktree @ 6553b4a1 merged with migration 952ac95c (merge-tree clean; the
migration side changes only `macros/slot_16/netlist/lvs/`, no sheet).
- `check_slot_split_d2s.py` (before-split netlists in `results/split_d2s/`): PASS 466 devices, 331 nets, 0 mismatches,
  declared 5 added devices, 2 identifications, the supply move of XS.XD2S.
- `check_d2s_sheet.py`: PASS (5 subcircuits, 3 contexts).
- `slot_modes.py 3.3 typical` (no KLU): 14 / 14, identical to `slot_modes_3v3_d2s.txt`.
- `crit3_par.py` (76 decks): identical to `crit3_d2s.txt`. `devv.py 5.5 ff -40 default`: identical (644 devices, worst 5.50 V).
- `tb_sheets.py tran mode powerup`: 0 mismatches in 3 sheets; RESULT values within 4 uV and 0.03 % of `tb_sheets.txt`
  (gain 0.997011 vs 0.997001, offset -0.357 vs -0.353 mV, peak I(vdd_5v0) with vdd_3v3 off 8.592 vs 8.590 uA): solver level.
Known (owner report): after a vdd_3v3 drop with vdd_5v0 on, d2s_slot's latch holds the output pad on (I5 124.8 uA);
excluded by the sequencing rule. devv uses rshunt 1e9 because s2d_en's keeper midpoint kpm has no junction areas.
**ACCEPTED**, merged 64d82d26.

## h-harness eddfd8e0 -> 3a78851c (hand-off package, two 75 um pads, harness run 11), 2026-12-03 17:00 UTC

eddfd8e0 held (16:40): Magic/netgen LVS of the output pad view against its package spice (`NOTOPPORTS=0 lvs_magic.sh`)
matched uniquely but with property errors: the view spice had `XPS ... w=8u l=0.7u nf=1` (made from the lvs_src netlist at
16c69ca0), the layout 40u (5 x 8u). Fixed in 3a78851c (on migration 984115a7); `scripts/harness/view_lvs.sh` now fails on
property errors. Clean worktree @ 3a78851c:
- `final/gds/slot_16.gds` md5 e6867f65 = `macros/slot_16/layout/slot_16.gds`; `check_slot16.py` ok (art absent, not checked).
- Both pad GDS XOR 0 against `macros/<pad>/layout/klayout/<pad>.gds.gz`; LEF 75 x 350, LEF pins = spice ports.
- `lvs_magic.sh` (NOTOPPORTS=0) of each pad view against its package spice: MATCH, no property errors (input 48 / 48,
  output 46 / 46 devices with dummies). Output spice line 145: `XPS a en_bdp ag DVDD pfet_06v0 w=40u l=0.7u nf=5`.
Harness run 11 (h-harness, Tim's main fd1c3ba, scratch clone, no absorb; evidence on sudel_buecher): both pads at standard
positions (pitch 170 um), gds-prefill and gds-final rc 0, slot and both pads XOR 0 in the final chip GDS, pin_reach 14 / 14,
no shared nets, frame strips clear. The harness LVS (lvs-top, lvs-padframe) reads no custom pad spice: the pads are black
boxes on the reference side, so the XPS error did not affect run 11. extract-top / lvs-top results pending.
**ACCEPTED**, merged (this commit's parent). The owner pushes the package to tatzelbrumm/gf180_cm_slot16.

## l2-slot b9d36ede (M1.2a of harness run 11: slot Metal1 vs the pads' core-edge rails; deterministic GDS), 2026-12-04 03:40 UTC

Finding (run 11 drc-final, the only one in our boxes): slot Metal1 at slot x 0.15..0.55, y 280.85..288.25 (a Via1 jumper)
0.125 um from the input pad's 3LM_METAL_RAIL Metal1 (ends at slot x 0.025); M1.2a needs 0.23 um.
Fix: `p3slotroute.RAILS` puts both pads' core-edge rails (slot x up to 0.025, y 257.195..332.515 and 87.195..162.515)
into the router's KEEPOUT as fixed Metal1; new `rail_check` in `check`. GDS written without timestamps.
Clean detached worktree @ b9d36ede, frame = tatzelbrumm/gf180_cm_slot16 @ 0033b25 (md5 eefbf8e7), sheets = migration
f1699549, `p3prims.py fetch`, `p3d2s.py` precheck PASS, `p3slotroute.py <sheets> all` then `check`, RC 0:
- slot_16.gds md5 05e0f3ab = committed file; XOR 0. RESULTS.json equal as data (key order only).
  Extraction files differ in timestamp and internal net numbering only.
- Reroute closed at attempt 2 (no failed nets). Pad stubs 14 / 14.
- KLayout DRC 0; LVS match, ports ok (joined vss_3v3,vss_5v0); negative LVS fails as expected.
- Pad rails: no slot Metal1 within 0.23 um; negative test fails as expected.
- Harness strips: no Metal3 / Via2 within 0.28 um; strip probe LVS match, label nets unchanged, 7 / 7 nets per pad.
- Magic DRC 0; netgen match; LU: 106 n-wells and the substrate ok.
Coordinator's own checks (klayout, flat):
- Slot Metal1 at x < 0.255 along y 256.8..332.9 and 86.8..162.9: none.
  Separation < 0.23 um to the rail strips: none.
  The same check on e6867f65 reports the run 11 shape and 3 edge pairs (positive control).
- XOR against e6867f65: only Metal1 25.71, Via1 2.03, Metal2 184.71, Via2 0.27, Metal3 4.17 um2.
  Changed area x 0.15..12.45, y 159.05..321.15 (the west lane); all other layers identical.
**ACCEPTED**, merged d3be946f. Next: h-harness rebuilds the package (slot_16.gds 05e0f3ab) and runs the interface DRC.

## h-harness e300d2f2 (hand-off package with slot_16 05e0f3ab; interface DRC tool 023fd5c7), 2026-12-04 03:55 UTC

Clean detached worktree @ e300d2f2 (on migration 8d6ae8eb):
- handoff/gf180_cm_slot16/final/gds/slot_16.gds md5 05e0f3ab = macros/slot_16/layout/slot_16.gds. Package
  check_slot16: top, pins (64 = source), source XOR 0 PASS; art and shield absent, not checked.
- All seven pad files (gds.gz, lef, spice of both pads; pads.txt) byte-identical (cmp) to gf180_cm_slot16 main 3c0aabb.
- view_lvs.sh: both pads PASS, "Circuits match uniquely", no property errors (S2D 26 / 26, D2S 24 / 24 devices).
- Interface DRC (`scripts/harness/interface_drc.sh`, PDK KLayout deck, all decks, deep, thr 16, 5LM / 11K / MIM B).
  Slot at chip (375.76, 1755.65); pads r270 at (26, 2088) and (26, 1918), as in run 11.
  - Slot 05e0f3ab: 0 design-rule items. Fill / density: 30 items in 9 rules (unfilled cut-out by construction).
  - Slot e6867f65 (negative): M1.2a 6 items (the run 11 finding), plus the same 30 fill / density items.
  - 52 s per run.
PROVENANCE.json records the build commit 596f93af (h-harness's merge of 8d6ae8eb); same slot blob 97fbf6a1.
**ACCEPTED**, merged 75fb1ed7. Next: push the package to tatzelbrumm/gf180_cm_slot16 main (fast-forward).

## l2-output-pad 7d37b47f (deterministic GDS writing), 2026-12-04 14:50 UTC

Held since 3 Dec 16:15 as a freeze of the deliverable's inputs before the review; merged at the owner's request (4 Dec).
The commit has `scripts/l2_output_pad/gdsio.py` (KLayout gds2_write_timestamps off; gzip mtime 0, no file name),
used by build_pad.py, build_d2s_slot.py and cells.py, and the 12 output pad GDS files rewritten once with it.
Clean detached worktree @ 7d37b47f:
- Ran `split_cells.py`, `build_split_pad.py` and `build_d2s_slot.py` (rc 0, 36 s); both routers closed.
  Afterwards `git status` is empty: all 12 files byte-identical to the commit.
- XOR (every layer) against migration (087b23cf bytes):
  - pad part: no difference;
  - d2s_slot: no difference.
- Deliverable unaffected:
  - slot_16 reads d2s_slot pinned to 16c69ca0 (scripts/l2_slot/p3prims.py:40);
  - the package's pad files are fixed copies.
- merge-tree clean.
**ACCEPTED**, merged 14768991.

## h-harness bb5b2cdf (pad view provenance; reproducible package), 2026-12-04 15:10 UTC

Requested by the owner (4 Dec). Before: PROVENANCE.json named the pad views "(no git)" in a lost scratchpad.
Now:
- `handoff/pad_views.json` is the recipe. `build_pad_views.py` writes the views into the tracked folders
  `macros/<pad>/harness/gf180_cm_io/`; the views are committed at 97e60046.
- `make_pad_views.py` writes GDS without dates.
- `build_handoff.py` records the commit, path, blob and sha256 of every input, and the build command.
- `scripts/harness/make_package.sh` rebuilds and checks everything from a clean checkout.

Clean detached worktree @ bb5b2cdf, `make_package.sh`: rc 0, 152 s, MAKE_PACKAGE ok.
- `git status --porcelain` empty afterwards: every package file, PROVENANCE.json and README included, reproduced.
- check_slot16: top, pins (64 = source), source XOR 0 PASS.
- view LVS: both pads match uniquely, no property errors (26 / 26, 24 / 24).
- Interface DRC: 0 design-rule items.

Against gf180_cm_slot16 main 21c15da:
- slot_16.gds 05e0f3ab, both LEFs, both spice and pads.txt are byte-identical.
- Both pad gds.gz differ in bytes.
- Coordinator's check: XOR per layer empty, same cell lists (19 / 11), same labels with layer and position (142 / 201).
- h-harness's record-by-record compare: only BGNLIB / BGNSTR dates differ.
- PROVENANCE.json has no scratch path.

**ACCEPTED**, merged d6f2dcdd. Pushed to tatzelbrumm/gf180_cm_slot16 main.

## d-docs 82bf1c4b: docs/OPERATING_LIMITS.md brought up to date (accepted 4 Dec 15:55 UTC)

- Owner, 4 Dec: "bring docs/OPERATING_LIMITS.md up to date". One commit, only that file; section 1.1 unchanged.
- Check: diff read in full; spot-checked against the committed results on migration: 124.79 uA (`split_d2s/slot_modes_3v3_d2s.txt`), 145.6 nA / 87.11 uA (`slot_modes_split/ramp_glitch_split.txt`), vcm 1.0882 to 1.1071 V (`rb_corners_oa.txt`): all present. New section 7 lists each change with its source.
- Merged with the d-docs document set (`docs/chipalooza3_as_delivered/`) up to that commit.

## l2-slot 5116ec1a: task V row 5 (extracted delivered slot_16) and row 4 (LU.7 report) (accepted 4 Dec 16:10 UTC)

- Row 5 rerun from a clean detached worktree of 5116ec1a: `python3 scripts/l2_slot/rcx_slot16.py` (md5 check of the delivered GDS 05e0f3ab… passes): rcx 1227 X / 4809 R / 4491 C, pex 1227 X / 2395 C, files identical to the committed ones except the PEX timestamp line.
- Row 4: report `macros/slot_16/verification/lu7/README.md`. LU.7* is a guideline (Design Manual 14.3.1), not coded in the deck; n-wells 50 / 58 in d2s_slot at 2.94 %, all others >= 3.18 %. Earlier "LU ok" summaries were wrong for LU.7 (corrected in the report). Fix or acceptance: owner's decision, asked 4 Dec 16:10.

## l2-slot 799ce305: lu_check.py verdict line (accepted 4 Dec 16:20 UTC)

- Rerun in a clean worktree: `python3 scripts/l2_slot/lu_check.py --per-well handoff/gf180_cm_slot16/final/gds/slot_16.gds` ends with the committed verdict (LU.3 / LU.4 0 over the limit, 0 without a tap; LU.7* 2 below 3 %: n-wells 50, 58 at 2.94 %). Nit: `-h` is taken as a GDS path and crashes; not blocking.
- The tap fix (item 1) waits for the owner.

## h-harness d1313a14: LVS verdict fix, package README correction (accepted 4 Dec 16:35 UTC)

**Correction of earlier records.** The records for h-harness e300d2f2 (faee9111) and bb5b2cdf (ae4ace7f) repeated
"view LVS match, no property errors" for both pads. That was wrong for `gf180mcu_IOPadDiff2Single`: `view_lvs.sh` missed
netgen's wording "match ... with property errors". The output pad's view LVS reports 5 `d_sab` / `s_sab` exchanges on
`_dss` devices, a netgen pairing artifact; the layout is unchanged and correct (orientation check, below).

- Rerun from a clean detached worktree of d1313a14: `PDK_ROOT=/foss/pdks PDK=gf180mcuD scripts/harness/make_package.sh`
  (2 min 26 s): MAKE_PACKAGE ok; VIEW_LVS PASS input pad (26 devices, no property errors); VIEW_LVS PASS output pad
  (24 devices, 5 exact d_sab / s_sab exchanges, orientation 20 / 20 PASS). All slot and pad files byte-identical to
  914eea3; only README.md differs.
- Pushed the README to `tatzelbrumm/gf180_cm_slot16` `main`: 914eea3 -> 25f1f51 (README md5 ac13984e).
- Region LVS (slot + both pads as placed against the schematic top) PASS, negative test FAILS: reported by h-harness;
  part of the row 9 report, accepted with it.

## l2-output-pad 3c8f6457: task V row 3, output pad as delivered (accepted 4 Dec 16:45 UTC)

- Scope: representative subset (owner, 4 Dec), 62 cases per view, same cases on schematic and rcx of the delivered pad
  part + d2s_slot (extracted from gf180_cm_slot16 914eea3 bytes); list and reasons `verification/cace/SUBSET.md`.
  Transients with the real Miller capacitors via the charge-form `cap_nmos_06v0_bq` (equivalence `results/qcap_check/`).
- Rerun from a clean detached worktree: `bash scripts/l2_output_pad/run_v_subset.sh; python3 scripts/l2_output_pad/v_subset_summary.py`
  (7 min 24 s): `results/SUBSET_RESULTS.md` identical to the committed one; only the six COMMAND.txt files differ (worktree path).
- Result: 492 values, 1 outside its limit: ac_load Peak_dB 4.041 dB > 4 dB, rcx, 300 pF open, ss / ff R / 125 C / 3.0 V:
  known deviation, owner 4 Dec ~16:20 (LIMIT_CHANGES.md). Closest passes: Zout_1k 9.71 of 10 Ohm, drive_5v0 Vout_min
  1.353 of 1.364 V. Not in the subset: mm, fault, track (schematic results exist). Full grid defined, not run.

## g2-slot 30d66df9 (results e37ccae3): task V row 6, slot_16 references, vcm / vref, currents (accepted 4 Dec 16:55 UTC)

- Deck `macros/slot_16/verification/cace/slot_16.yaml`, testbench `templates/slot_16_tb_modes.sch` (slot_16 + both pad
  parts as loads); representative subset (owner, 4 Dec), 39 cases, same on schematic and rcx (l2-slot 1cb9d2af, delivered
  GDS md5 05e0f3ab…); cases and reasons in the deck's README.
- Rerun from a clean detached worktree of e37ccae3: `cace slot_16.yaml -s schematic -j 4 --no-plot`, then rcx, then
  `cace_slot16_table.py`: both `results/*/cases.md` identical except the CACE run name. (CACE prints a KLayout layer-
  properties error for an sg13g2 .lyp; no effect on the results.)
- Result: 39 / 39 pass on both views; rcx - schematic <= 3.4 mV vcm, 2.5 mV vref. vcm 1.087..1.151 V, vref 0.420..0.959 V
  (mixed MOS x R corners widen vref from 0.461..0.852 V). Whole slot disabled, ff/ff 125 C, vdd_3v3 3.6 V: 66 nA.
- Not covered: start-up and en_ctrl transients (DC operating point only; cap_nmos_06v0_b stall), cases outside the subset.
- Found with it: the 1.16 uA vdd_3v3 case is enabled with bandgap selected (en_ctrl case 2); labels corrected (e022fe14).

## l2-input-pad eec6e79d: task V rows 1-2, input pad as delivered (accepted 4 Dec 17:00 UTC)

- Deck `macros/gf180mcu_IOPadSingle2Diff/verification/cace/gf180mcu_IOPadSingle2Diff.yaml`, representative subset
  (owner, 4 Dec), 41 cases on schematic and rcx (delivered pad part + delivered s2d_slot, R+C), 8 AC cases on the C-only
  pad (DVSS / VSS separate). Transients with the charge-form `cap_nmos_06v0_q` (qcap_check in results/).
- Rerun from a clean detached worktree: `gen_cace_deck.py; run_subset.sh "1 2 3 4 5" 3` (3 min 17 s): all result
  tables identical; only the five COMMAND.txt files differ.
- Result: schematic 233 / 2 fail, rcx 228 / 7 fail, rcxpadc 80 / 0.
  - INL at ss MOS / -40 C / 3.0 V: 4.31 / 4.38 mV (ss R, known deviation) and 2.12 / 2.23 mV (ff R, new: beyond the
    accepted case's resistor corner) against 2 mV.
  - **New, rcx only: output CM error up to 57.5 mV against +-30 mV** (S08 sf / ss R / -40 C / 5.5 V; S09 47.4, S10 37.7,
    S02 36.1, S06 32.2 mV). Cause: s2d_slot vdd routing, about 62 Ohm Metal2 at 55 uA (diagnosis runs in results/).
    Owner's decision pending; a rerun with the extracted slot_16 (real vdd path and wiring) is requested.
- Closes, as subsets: extracted input pad with the current INL / range definitions; settling and enable time of the
  delivered input pad.

## g1-pad-devices a92a9cc5: task V row 8, ESD of the delivered pads (accepted 4 Dec 18:05 UTC)

- Decks `macros/<pad>/verification/cace/<pad>_esd.yaml` with xschem sheets `templates_esd/<pad>_tb_esd_{hbm,cdm}.sch`;
  report `docs/migration/g1-pad-devices/ESD_V8.md`. Representative subset (owner, 4 Dec): 24 cases per pad, HBM +-2 kV
  pad to DVSS / DVDD / VSS, field-induced CDM +-500 V; typical on schematic and the C-only pexc view, the rail clamp's
  worst corner (ss / res_ff / 125 C) on schematic. PDK dvss pad clamp, 35 pF ring decoupling.
- Rerun from a clean detached worktree of a92a9cc5: `scripts/esd/run_esd_deck.sh <pad>` for both pads in parallel
  (watchdog 300 s): every `.data`, `_devices.csv` and `summary.md` identical; only path lines in `conditions.yaml`
  and the netlist headers differ.
- Result (limit: the 6 V DC gate-oxide rating, DRM 14.1.4.2; the PDK has none for ns pulses):
  - input pad 12 pass / 6 fail / 6 stopped; worst CDM -500 V, ss / res_ff / 125 C: input pair oxide 11.78 V.
  - output pad 12 pass / 3 fail / 9 stopped; worst HBM +2 kV pad-VSS, same corner: 6.05 V oxide, 6.07 V Miller C,
    6.68 V output fingers.
  - HBM at typical: within every rating on both pads and both views. CDM: the RC-triggered clamp is too slow for
    1 ns; DVDD-DVSS reaches the models' junction breakdown (10-13 V).
- Not shown: output pad CDM (no case completed), snapback, thermal failure, oxide breakdown (model limits, section 4).

## d-docs 47e92b16 (text c4c13722): documentation set with task V results through row 8 (accepted 4 Dec 18:10 UTC)

- `docs/chipalooza3_as_delivered/`: data sheet (13 pages), data book (80), digests 2 / 3 / 5-page (2 / 3 / 4 pages),
  vector schematic renders, typical curves; ESD (row 8) added as source E1.
- Rebuild from a clean detached worktree of 47e92b16: `python3 docs/chipalooza3_as_delivered/book/build_book.py`
  (needs weasyprint): 0 problems, digests checked against DIGEST.md, page limits met; `pdftotext` of all five PDFs
  identical to the committed ones except the embedded source commit reference.
- Shows the open fails as fails: output CM error 41.5-89 mV (owner's decision pending), ESD worst corner and CDM.

## l2-input-pad 696af646 / 84b31bf3 / d4c9313f: rows 1-2 follow-up, whole delivered slot (accepted 4 Dec 18:35 UTC)

- `rcx16`: the 10 DC cases with l2-slot's extracted delivered slot_16 (1cb9d2af, R + C) and the delivered pad part;
  model from `scripts/sim_l2/slot16_rcx_model.py`. What-if models from `scripts/sim_l2/whatif_vdd.py` (git-ignored,
  generated): s2d_slot vdd shorted; all slot_16 vdd_5v0 shorted; plus vss_5v0.
- Rerun from a clean detached worktree of d4c9313f: `scripts/acceptance/run_deck.py ... --model <m> --tag dc -p S01..S10`
  for the four models: every `summary.md` and parameter table identical; only the COMMAND.txt start times differ.
- Result: output CM error 41.5..89.0 mV in all 10 cases against +-30 mV; with all slot vdd_5v0 wiring ideal -12.0..+10.0
  mV; each part alone not enough. **Owner 4 Dec ~18:20 UTC: accepted for now, known deviation; widening in TODO.md.**

## d-docs 4d21065b (text c6b92554): owner decision on the output CM error folded in (accepted 4 Dec 18:45 UTC)

- Output CM error shown as a known deviation (owner 4 Dec ~18:20 UTC) with the fix planned (TODO.md item 1); INL at
  ss MOS / ff R under the 3 Dec input-window known limit; "Open fails" holds only the ESD items.
- Rebuild from a clean detached worktree: 0 problems, 80 / 13 / 2 / 3 / 4 pages, `pdftotext` identical except the
  embedded source commit reference.

## d-docs a3556dca (text 8afd25fc): source I6 on migration (accepted 4 Dec 18:55 UTC)

- Supersedes 4d21065b: same content, the output CM error now cites `migration` (05818e2d); no reference to the session
  branch remains. Rebuild: 0 problems, 80 / 13 / 2 / 3 / 4 pages; `pdftotext` identical except the commit reference and
  the extraction order of three lines of one figure caption in the data book (same text).

## h-harness 7da45f30: task V row 9, harness run 12 and top-level LVS (accepted in part, 4 Dec 18:30 UTC)

- Records `docs/migration/h-harness/run12/`, `region_lvs/`, `view_lvs_recheck_914eea3/`. Run 12: Tim's main 76eea2f with
  the delivered package (gf180_cm_slot16 914eea3), workarounds as run 11 (scratch only). Artifacts: fork branch
  `chipalooza_artifacts_run12` @ 9a28a3f (pushed by the coordinator from the bundle on sudel_buecher 5f6c9632, part
  checksums and `git bundle verify` OK).
- Checked by the coordinator (the full harness run was not rerun; it takes hours):
  - region LVS rerun on the delivered files (`scripts/harness/region_lvs.sh`, 1 min 51 s): PASS, circuits match uniquely,
    d_sab/s_sab exchange exact, orientation check 40 / 40.
  - `slot_16` in the run's final chip GDS (`gds/gf180mcu_ocd_chipalooza_final.gds.gz` of the artifact branch), placed
    at r0 (375.76, 1755.65): XOR 0 on every layer against the delivered `slot_16.gds` (md5 05e0f3ab...).
- Reported, not rerun: gds-final / extract-top / extract-padframe rc 0; projects rc 2 from Tim's config (s8 URL typo,
  slots 5 / 13 without GDS); pads XOR 0 at r270 (26, 2088) / (26, 1918); drc-final 17 of 19 deck groups, nothing in slot
  16's or the pads' boxes, M1.2a now 0 (2486 items elsewhere in 10 rules).
- Top-level LVS: Tim's flow stops (missing gf180mcu_ocd_io.spice; IHP leftover class gf180mcu_SecondaryProtection; SRAM
  cdl). With the fork fixes the chip does not match (720 / 1892 vs 663 / 1987, as run 11; harness blocks). Slot 16's
  pads cannot be compared at chip level without fixes in Tim's flow: parse_config.py custom-pad signals and power
  names, a slot wrapper / abstract that exports the 14 core-edge nets, LVS reading the custom pads' spice.
- Open: drc-final via4 and the density / FEOL decks (expected 19:00-19:30 UTC).

## d-docs bffc07e3 (text 3321de21): harness run 12, row 9 in part (accepted 4 Dec 18:25 UTC)

- Harness run 12 and the chip-level LVS limits in the data sheet (14 pages), data book (81) and digests (2 / 3 / 4).
- Rebuild from a clean detached worktree: 0 problems; `pdftotext` identical except the commit reference and one blank
  line in the data book.

## h-harness ddef7bbd: run 12 drc-final complete, task V row 9 closed (accepted 4 Dec 19:20 UTC)

- drc-final, 19 of 19 deck groups rc 0 (scratch only, top-cell name corrected). 7599 items in 28 rules (run 11: 7690 in
  29); M1.2a 0 (run 11: 6, the slot 16 / input-pad edge, fixed in 05e0f3ab); density checks clean.
- Checked by the coordinator in the merged `run12/drc/gf180mcu_ocd_chipalooza_final.lyrdb.xz`: 7599 items, 28
  categories; 0 items in any of the 106 cells of the delivered `slot_16.gds` and both pad GDS; the 20 items in the top
  cell lie outside slot 16's box (375.76, 1755.65)-(1650.03, 2168.36) and the pad region.
- Fork branch `chipalooza_artifacts_run12` fast-forwarded to fd5e104 from the incremental bundle (sudel_buecher
  135ffe08; checksum and `git bundle verify` OK).
- Row 9 closed: harness run with the delivered package, region LVS PASS, chip DRC clean for slot 16 and pads. Chip-level
  LVS of slot 16's pads needs fixes in Tim's flow (parse_config custom pads, wrapper ports for the 14 core-edge nets,
  LVS reading the pads' spice).

## d-docs abcb6a24 (text 18b9d8c2): final DRC of run 12 (accepted 4 Dec 19:20 UTC)

- Row 9 complete in the data sheet (14 pages), book (81) and digests (2 / 3 / 4). Rebuild from a clean detached
  worktree: 0 problems; `pdftotext` identical except the commit reference.

## g1-test-decks 70fafef4 / 4d722198: task V row 7, round trip, schematic view (accepted 4 Dec 19:40 UTC)

- Deck `macros/gf180_cm_ip__single2diff2single/verification/cace/gf180_cm_ip__single2diff2single.yaml`, templates
  `tb_dc.sch` / `tb_ac.sch` around the top schematic (slot_16 + both pad parts; the slot makes vcm / vref itself).
  Report `docs/migration/g1-test-decks/ROUNDTRIP_DELIVERED.md`. Schematic: the full joint grid, 360 runs (15 min).
- Rerun from a clean detached worktree of 70fafef4 (`run_deck.py`, then `worst_cases.py`): `results/design` identical,
  only COMMAND.txt differs. 4d722198 corrects a comment and the report (the PDK's MOS corners do vary the 6 V FETs
  through the 06v0 corner parameters; the runs always used them).
- Result on the working operating point: gain 0.996..0.999 (0.975..1.025), offset <= 3.2 mV (+-6), f3dB >= 1.37 MHz
  (0.64), no peaking, INL over +-0.35 V <= 0.71 mV (no limit). Fails: error max 35..44 mV at 125 C / 3.3 V and all 90
  at 5 V, from the SPEC input window (IHP's 0..1.0 V; 5 V proposed 0..1.515 V) against the slot's vref 0.47..0.78 V
  (owner's decision asked). Slot reference zero-current state in 7 DC + 11 AC runs at cold / slow-NMOS / low-supply
  corners, 2 runs without an operating point; start-up needs a power-up transient (row 6 does not cover it).
- Open: rcx view on the representative subset (`subset.yaml`, 24 cases, same on both views), running.

## d-docs ad57f75d (text 849e3707): round trip, row 7 schematic (accepted 4 Dec 19:45 UTC)

- Round trip in the data sheet (15 pages), book (81) and digests (2 / 3 / 5): characteristics on the working operating
  point, the window fails as open fails pending the owner, slot reference start-up as a gap. Rebuild from a clean
  detached worktree: 0 problems; `pdftotext` identical except the commit reference.

## g1-test-decks 460b9cea: task V row 7 closed, round trip schematic + rcx on the subset (accepted 4 Dec 20:20 UTC)

- Representative subset `subset.yaml` (24 cases, reasons per case), the same on both views. rcx model = delivered
  slot_16 rcx (l2-slot) + input pad part rcx + output pad part full-RC pex; no block doubled, no wiring estimated.
  Solver per view (stated in the deck): schematic KLU, transient-op fallback off; rcx Sparse, fallback on.
- Rerun from a clean detached worktree: `run_deck.py ... --model design|rcx --cases subset.yaml --tag subset`
  (89 s / 397 s): result tables identical, only COMMAND.txt differs.
- Result (pass / fail / no op / zero-current): schematic DC 3 V 4/4/1/1, DC 5 V 0/6/0/0, AC 7/0/0/1; rcx 6/4/0/0,
  0/6/0/0, 8/0/0/0. Every fail is error max over the SPEC window (owner's decision pending); gain 0.996..0.999 both
  views, offset <= 3.32 mV, INL <= 0.65 mV (rcx), f3dB rcx about 16 % below schematic (typical 1.50 MHz, worst 1.14 MHz
  against 0.64), no peaking.
- Revised finding: every subset case has a working operating point under one of the two solver settings; the
  zero-current state is a DC solution the solver can land on, so start-up still needs a power-up transient (open).

## d-docs 1d80ccf6 (text d99e4e83): round trip rcx, all nine gap rows closed (accepted 4 Dec 20:30 UTC)

- Round trip on both views of the 24-case subset; the gap lists say the nine rows of 4 Dec are closed and state
  what remains of each; a stray "no" in the digests' not-done line fixed. Rebuild from a clean detached worktree:
  0 problems, 81 / 15 / 2 / 3 / 5 pages; `pdftotext` identical except the commit reference and one blank line.

## l1-pmos-arrays 1c453f38: l2s_su_bg released by the owner (accepted 8 Dec 17:15 UTC)

- Owner, 8 Dec: "Release l2s_su_bg." (held since 4 Dec, see `TODO.md`).
- Cell: bandgap start-up switch MS1A / MS1B (W 0.36 L 30) under one 30 um gate, 34.42 x 6.92 um (was 67.30 x 6.58).
- Rerun from a clean detached worktree at 1c453f38:
  - `export USER=root; python3 -I scripts/primitives/pmos_build.py l2s_su_bg`: "DRC clean; LVS match; negative LVS
    test fails as expected" (labels ks <-> ms1m); lyrdb 0 items;
  - `python3 -I scripts/primitives/pmos_build.py --magic l2s_su_bg`: "Magic DRC 0; netgen match";
  - rebuilt GDS against the committed one: KLayout XOR over 13 layers, 0 shapes; outline 34.42 x 6.92 um.
- The branch tip also carries the task R step 1 report (`docs/migration/l1-pmos-arrays/TASK_R_STEP1.md`) and the
  trial script `scripts/primitives/taskR_trials.py`; no other cell changed.
- Not yet in the slot or the package: l2-slot places it in the task R floorplan.
- Merged as a5f9c000.

## l1-passives 1387a28a: task R step 1, P1 and P3 (accepted 8 Dec 17:40 UTC)

- Rerun from a clean detached worktree: `source .designinit; bash scripts/primitives/passives/run_all.sh`, exit 0.
- All 16 cells: Magic DRC 0, netgen "Circuits match uniquely", KLayout DRC beyond the die rules 0, KLayout LVS match;
  shared flow 743 rules, no violations.
- Rebuilt GDS against the pushed ones: KLayout XOR 0 shapes for all 16.
- New outlines (um): deg_r4_ab 29.60 x 43.10, rtie_pair 7.20 x 8.73, capl_pair 23.76 x 13.06, pnp8 26.04 x 26.04,
  bg_res 109.40 x 16.59, capb_cb 16.44 x 15.06, capb_vcm 28.44 x 27.06, capb_vref 40.44 x 39.06.
- Negative tests: 7 PASS. pnp8's negative test is not yet effective: netgen still matches after the marker deletion,
  while KLayout catches it. The session says so and is replacing it with a device change.
- Merged as c49b2ca7.

## l1-logic-macros 2117c819: s16_ls5 repacked, task R logic P1 (accepted 8 Dec 17:50 UTC)

- Rerun from a clean detached worktree, sheets at fd5d2c48:
  `p3prims.py fetch`, then `p3block.py <sheets> s16_ls5 all`: "KLayout DRC 0; LVS match; negative fails as
  expected; Magic DRC 0; netgen match; 18.9 x 17.0 um". lu_check: LU.3 / LU.4 at most 3.12 um, LU.7 at least 18.8 %.
- Rebuilt GDS against the pushed one: XOR 0.
- Abutment, `s16_ls5_abut.py`: r0/r0, r0/MY, MY/r0, r0 under MX, KLayout DRC 0 each.
- 632.1 -> 321.3 um2 per instance (-49 %), eight instances. Cell name, ports and the glue cells inside are unchanged.
  s16_ctrl still carries the old outline; l2-slot re-places it.
- Merged as 6f7a8d4a.

## l1-passives 4423668d: pnp8 negative test, docs (accepted 8 Dec 17:40 UTC)

- Rerun from a clean detached worktree: `run_all.sh deg_r4_ab rtie_pair capl_pair pnp8 bg_res capb_cb capb_vcm
  capb_vref`, exit 0. All eight cells clean in both flows.
- Negative tests: 8/8 PASS.
  - pnp8: both markers of the centre PNP deleted; netgen and KLayout both mismatch.
  - In several cells only KLayout catches the defect while netgen still matches: the capacitor cells (gate L
    shortened) and the resistor cells (marker deleted). The script counts that as a pass. One tool catching it is
    accepted for this round.
- No cell changed after 1387a28a.
- Merged as 3aea2bca.

## l1-pmos-arrays 8fc69261: task R P8b, P1, P2, P5, P7 (accepted 8 Dec 17:55 UTC)

- Rerun from a clean detached worktree: `pmos_build.py` and `pmos_build.py --magic` on the nine changed cells:
  d2s_ptails2, d2s_units4, pmos_d2s_bias_tails, pmos_dist_oa_mirror, pmos_oa_core_mirror, pmos_rb_tubs,
  pmos_s2d_bias_tails, pmos_tree_mirror, pmos_vcm_tail.
  - Each: "DRC clean; LVS match; negative LVS test fails as expected"; "Magic DRC 0; netgen match".
  - Rebuilt GDS against the pushed ones: XOR 0 for all nine.
- Abutted pairs, `pair_check.py`:
  - pmos_oa_core_mirror + pmos_dist_oa_mirror: 114.15 x 25.46 um, DRC 0, LVS match.
  - pmos_tree_mirror + pmos_vcm_tail: 26.92 x 22.52 um, DRC 0, LVS match.
  - The open-sided cells are for abutted use only.
- P8b: d2s_units4 tail wells LU.7 4.0 %, +1.00 um across the strip.
- Port change: pmos_rb_tubs BA_s and BB_s merged into one port, bt (the sheet already ties both to bt).
- P9 not yet included.
- Merged as aa9c34d2.

## l1-nmos-arrays a2e2233c: task R step 1 (accepted 8 Dec 18:00 UTC)

- Rerun from a clean detached worktree: `run_nmos.py all --out <dir>`, exit 0.
  - All 22 cells: KLayout DRC, KLayout LVS, Magic DRC, netgen and the negative test PASS.
  - Rebuilt GDS against the committed ones: XOR 0 for all 25 files, including the two fixtures.
- Changed cells:

  | Cell | Before (um) | After (um) | Change |
  | --- | --- | --- | --- |
  | oa_npair_slot | 58.25 x 16.10 | 56.92 x 16.10 | narrow end dummies |
  | nmirror_bd_slot | 22.88 x 11.74 | 21.88 x 11.74 | narrow end dummies |
  | ncasc_d2s_pad | 44.84 x 15.12 | 39.34 x 15.12 | narrow end dummies |
  | ncasc_s2d_pad | 34.96 x 14.44 | 26.96 x 14.44 | narrow end dummies |
  | bg_npair_slot | 36.28 x 17.32 | 28.28 x 17.32 | narrow end dummies |
  | nab_d2s_pad | 32.54 x 12.44 | 27.29 x 12.44 | narrow end dummies |
  | nfold_rb_slot | 44.96 x 6.84 | 43.88 x 6.84 | F as one island, nf 4 -> 1 |
  | nsw_s2d_pad | 28.26 x 13.01 | 26.73 x 12.15 | no ring, checked on a fixture |
  | nen_s2d_pad | 30.48 x 14.51 | 28.95 x 13.65 | no ring, checked on a fixture |
  | nmirror_tree_s2d_pad | 30.50 x 22.61 | 29.85 x 22.61 | west ring side open |

- Back-annotation, listed in `BACKANNOTATION.md` (netlist edits only; no simulation this round):
  - nfold F nf 4 -> 1;
  - dummy widths, where a sheet carries the dummies.
- Merged as 0ef1b7aa.

## l1-pmos-arrays 58d7c86c and 2cb13549: task R P9 (accepted 8 Dec 18:05 UTC)

- 58d7c86c: P9 `shared=` option in the generator.
  - Rerun at 58d7c86c: full `pmos_build.py`, exit 0. All 33 cells "DRC clean; LVS match; negative LVS test
    fails as expected".
  - XOR 0 against the committed GDS for all 33: the option changes no existing cell.
- 2cb13549: P9 applied for l2-input-pad.

  | Cell | Before (um) | After (um) | Shared side |
  | --- | --- | --- | --- |
  | pmos_s2d_load_cascodes | 15.38 x 15.62 | 14.19 x 15.62 | E |
  | pmos_s2d_pd_switches | 17.38 x 8.60 | 16.19 x 9.00 | E |
  | pmos_s2d_loads | 44.02 x 24.12 | 42.83 x 24.12 | W |

  - pmos_s2d_pd_switches is 0.40 um taller: pad_ns fixes the M2.2a flaw at its N/S edges.
  - Rerun of the three cells: KLayout DRC/LVS, negative test, Magic DRC, netgen all pass; XOR 0.
- Latent flaw, not fixed: the other switch_row cells (pmos_d2s_switches, pmos_slot_switches, pmos_slot_misc,
  d2s_psw_pad, d2s_pbpc) need 0.20 um to an N/S neighbour. l2-slot and l2-output-pad are told.
- Merged as 0606d060.

## l2-output-pad 0a6e1678: task R output strip d2s_slot, 240 x 75 um (accepted 8 Dec 18:15 UTC)

- Rerun from a clean detached worktree: `bash scripts/l2_output_pad/check_strip.sh` (build and check), exit 0.
  - Build: 20 instances, every net routed after rip-up.
  - Rebuilt GDS against the pushed one: XOR 0. Outline (0,0;240,75).
- KLayout DRC: only the die-coverage rules M1.4 / M2.4 / M4.4 / M5.4 / MT.3, one each. Antenna: none.
- Magic DRC: 11 "MV Diffusion contact width (CO.1 + 2 CO.6)". This is the known class at the corners of the
  unchanged l1 cell pmos_d2s_loads; KLayout is clean there. The accepted split layout had 15.
- LVS, all three "Circuits match uniquely":
  - structural, strip against itself;
  - strip against the design netlist d2s_slot;
  - pad part (unchanged) plus strip against d2s_sys.
- Negative test: a Metal2 bar shorting vinp / vinn gives MISMATCH.
- Latch-up: LU.3 12.78 um, LU.4 9.53 um; LU.7 NMOS 6.5 %, PMOS 5.5 %.
- Cells: P8b units, P5 tails, passives P1, NMOS ncasc_d2s_pad with narrow dummies (in BACKANNOTATION.md).
- Not yet in slot_16: l2-slot places it.
- Merged as 69782342.

## l2-output-pad e3e58f48: ring-tap fix in the shared builder (accepted 8 Dec 18:20 UTC)

- Rerun: `check_strip.sh` from a clean detached worktree, exit 0.
- Rebuilt strip byte-identical to the accepted one (md5 28198c2f). DRC, LVS and the negative test as in the 0a6e1678 record.
- The delivered split d2s_slot is not rebuilt. With the fix, a rebuild would differ only in its supply taps:
  6 off-ring tap Via2 dropped, 2 others placed on the rings.
- Merged as 1eba8e35.

## l2-slot fe562ace: reference stretto, blocks only (checked 8 Dec 18:40 UTC; NOT merged)

- Rerun from a clean detached worktree: `p3prims.py fetch`, then `p3block.py <worktree> <block> all` for
  bias_tree_rb, vcm_rb, vref_s2d_rb, bypass_rb, pad_ref_rb, bg_core_pd, oa_core_pd and bias_dist_pd.
  - Each block: KLayout DRC 0, KLayout LVS match, negative test fails as expected, Magic DRC 0, netgen match.
  - LU.3 / LU.4 clean. LU.7 above 3 % in every well of the top blocks. vcm_rb alone has 2.78 %; the P2 joint inside
    pad_ref_rb closes it.
  - Rebuilt GDS against the pushed ones: XOR 0 for all eight.
- Area of the four top blocks: 30446 -> 27715 um2 (-9 %).
- Not merged: the branch also replaces `macros/slot_16/layout/slot_16.gds` with the interim, strip-less
  re-placement. The owner holds the global placement (8 Dec 18:20).

## l2-input-pad 87e73f13: task R input strip s2d_slot, 195 x 75 um (checked 8 Dec 23:45 UTC; NOT merged)

- Rerun from a clean detached worktree:
  - `build_strip.py layout/klayout/s2d_slot_strip.gds.gz --length 195`: every net routed, box 195 x 75.
  - `run_checks.sh`: KLayout DRC, all decks except density / antenna, 743 rules, 0 items. With all decks, only the
    chip-level density rules (M1.4 .. M5.4, MT.3), one each.
  - Magic + netgen LVS: MATCH.
  - Rebuilt GDS against the pushed one: XOR 0. Outline (0,0;195,75).
- Negative test and LU: the session's results (swapped drains -> MISMATCH; LU.7 >= 3.2 %), not rerun.
- Not merged: the branch adds the layout-forced port vref to `s2d_slot` (6a58a8c0). It must land together with
  slot_16's XS2D edit, otherwise the slot netlist has 11 nodes for 12 ports. It waits for the slot step, which the
  owner holds.

## Owner's 12 Dec schematic hand edits, from claude/l1-logic-macros 4f7b3489 + 40d7537e (checked 12 Dec; merged by file)

- Owner's request (12 Dec): propagate 4f7b3489 plus 40d7537e to migration. Nine files, taken together from 40d7537e:
  - symbols `xgate.sym`, `std_inv_2.sym`, `std_nand2_2.sym`, `std_nor2_2.sym`, `s16_mode.sym`;
  - sheets `level_shift_5v.sch`, `s16_ls5.sch`, `s16_mode.sch`, `s16_ctrl.sch`.
- 40d7537e only deletes the duplicate label l51 (rc5_b, on top of l49) from `s16_ctrl.sch`, on the owner's request.
- Rerun in two scratch worktrees of migration 2f44e8b7, without and with the set. xschem netlists of 14 sheets:
  - level_shift_5v, s16_ls5, s16_ctrl, s16_ctrl_tb, slot_16, project top: same circuit. The only new lines are the
    comments `*.iopin vss` and `*.iopin vdd` inside `.subckt level_shift_5v`; the `.subckt` lines are unchanged.
  - s16_mode, d2s_slot and the six output-pad sheets in `xschem_draft`: identical.
  - 0 missing symbols in all of them.
  - Deleting l51 left the s16_ctrl netlist identical.
- xschem messages:
  - Gone: "Net shorted: en - bd" and "ld - oa" in `s16_ctrl.sch`; "overlapped instance l51 -> l49".
  - New: `level_shift_5v.sym` "schematic pin vdd / vss not in symbol". The sheet draws the supplies as pins, while
    the symbol passes them through `extra="vdd vss"`. Netlist not affected.
- Applied with `git checkout 40d7537e -- <9 files>`, not as a merge. The rest of claude/l1-logic-macros is not on
  migration.

## Revised l1 primitives: claude/l1-nmos-arrays, claude/l1-pmos-arrays, claude/l1-passives (accepted and merged 12 Dec)

- Owner's request (12 Dec): "propagate up the revised l1 primitives". This also releases the passives that
  claude/l1-passives ecd95c71 held back ("nobody acts on it until the owner says so").
- Rerun in detached scratch worktrees, one per branch, run in parallel:

| Branch @ commit | Command | Result |
| --- | --- | --- |
| `claude/l1-nmos-arrays` @ eb731a63 | `python3 scripts/primitives/nmos/run_nmos.py all --out <tmp>` | rc 0; 18 cells: KLayout DRC, KLayout LVS, Magic DRC, netgen, negative test PASS |
| `claude/l1-pmos-arrays` @ 2fb8efe9 | `python3 scripts/primitives/pmos_build.py`, then `... --magic` | rc 0; 24 cells: DRC clean, LVS match, negative test fails as expected; Magic DRC 0, netgen match |
| `claude/l1-passives` @ ecd95c71 | `bash scripts/primitives/passives/run_all.sh` | rc 0; 16 cells: KLayout DRC (743 rules) and LVS PASS, Magic DRC 0, netgen match; negative tests PASS for 14 (`capm_pair`, `rser_pair` have none) |

- Rebuilt GDS against the committed GDS, every layer, merged shapes: XOR 0 for all cells of the three branches.
- Passives negative tests: where a marker layer is deleted, netgen still matches and only KLayout LVS catches it
  (known: netgen does not see the marker). Accepted as before.
- `git merge-tree` against migration: clean for each, checked again before each of the three merges.
- Merged with `--no-ff` onto migration a73e21f5: nmos 67c060f4, pmos da85b71b, passives d0dc8e23.
- Not included: the other commits of claude/l1-logic-macros. The l2 layout sessions still use their own copies
  of these cells; claude/l2-slot is told.

## bias_dist_pd and pad_ref_rb sheets from claude/l2-slot ff9ae96d (owner's request, 12 Dec; merged by file)

- Owner (12 Dec): "merge claude/l2-slot's bias_dist_pd and pad_ref_rb sheets into migration".
- ff9ae96d is the only l2-slot commit that touches these sheets and their source netlists. Taken with
  `git checkout ff9ae96d -- <5 files>`, sheet and source netlist together, so that they agree on migration:
  `bias_dist_pd.sch`, `bias_dist_pd.spice`, `vcm_rb.sch`, `vref_s2d_rb.sch`, `pad_ref_rb.spice`.
- Changes: XDPOL removed; XMDM W 3 -> 2 um; XF nf 4 -> 1 (W 40 um, L 2 um unchanged).
- Rerun on migration: `scripts/g2slot/check_sheets.py`, 13 sheets, TOTAL MISMATCHES 0. `sch_lint`: bias_dist_pd and
  vref_s2d_rb clean; vcm_rb reports label `gh` on the node `rvcm_18` (two names, one node), as before on migration.
- Commit 5158271c. Layouts not taken: migration's bias_dist_pd / pad_ref_rb layouts (3 Dec) still carry the old
  dummies, so their LVS against these netlists is expected to report them (not run).

## oa_core_pd and bg_core_pd stretto layouts from claude/l2-slot 560aa272 (owner, 12 Dec; merged by path)

- Owner (12 Dec): "merge oa_core_pd and bg_core_pd into migration first".
- Taken by path from claude/l2-slot 560aa272 (its tip): `macros/oa_core_pd`, `macros/bg_core_pd`, `scripts/l2_slot`,
  `docs/migration/l2-slot/{BACKANNOTATION,STRETTO_OA,STRETTO_BG,NMOS_REWORK_9DEC,PMOS_REWORK_9DEC}.md`.
  The rest of claude/l2-slot (pad_ref_rb, bias_dist_pd, slot-level layout, task R notes) is not taken.
- Accepted earlier on claude/l2-slot by clean reruns: oa_core_pd 8a72c26b, a491129f, b64a59f5; bg_core_pd 560aa272.
- Rerun on migration fa89fda1, clean worktree, `p3prims.py fetch; p3block.py . <block> all; xor_gds.py`:

| Block | Size | Result |
| --- | --- | --- |
| oa_core_pd | 56.92 x 45.55 um (was 61.60 x 56.46) | KLayout DRC 0, LVS match, negative fails, Magic DRC 0, netgen match, LU.3 / LU.4 / LU.7 ok, XOR 0 |
| bg_core_pd | 106.60 x 41.87 um (was 112.20 x 49.23) | same, XOR 0 |

- `scripts/g2slot/check_sheets.py`: TOTAL MISMATCHES 0.
- Open: slot_16's layout on migration still holds the old blocks; in the slot pass XBG goes MX -> R0 (bg_core_pd
  ports now on the top edge); sheet dummies XDR2 / XDR3 of bg_core_pd listed for removal (BACKANNOTATION section 7).

## Input pad floor redesign, claude/g2-input-pad 3510adf9 (owner approved 13 Dec; merged 54a0d32e)

- Owner (12 Dec, to g2-input-pad): "Lower the floor. I need a finished design in 12h." Owner (13 Dec): approved.
- Rerun in a clean worktree of 3510adf9 (13 Dec):

| Check | Command | Result |
| --- | --- | --- |
| Sheets | `check_xschem.py`, `--unsplit` | 10 of 10, 1 of 1 match |
| Split | `check_split.py --sheet` | 90 devices, 60 nets, 0 mismatches |
| Acceptance | `scripts/sim/accept.py <vdd> 1.12 0.65`, 3.0 / 3.3 / 5.0 / 5.5 V, 45 joint corners | dc gain 1.992..1.997, BW >= 1.343 MHz, enable 1.27..1.67 us; same as the session's v8 |
| Window | `rangecheck_v6.py` (pointed at the worktree) | 3.0 V u -0.42..+0.45; 3.3 V -0.65..+0.66; 5.0 / 5.5 V -0.64..+0.66 (2 mV, 15 corners, vref 0.47..0.81 V); 0 fails |

- Not rerun: MC200, loopsweep, stress, the full lincap deck (the session's v8 results on sudel_buecher
  `sudelbuecher/logs/migration/g2-input-pad/floor/v8/`).
- Open: s2d_slot layout (l2-slot), replica copies in pad_ref_rb (g2-slot), deck v_ref 1.2 V cases (g1-test-decks).

## Replica, bypass_cap and three CACE decks: claude/g2-slot a5b63c9c (merged 0dafbc36) and pad_ref_rb / bypass_cap layouts from claude/l2-slot 32af3ed7 (by path, 04eea35b)

- Owner (13 Dec): replica BNC 1u/15u in the replica only (pad keeps 1u/6u); bypass caps split off as macro
  `bypass_cap`; thin-dummy resistor cells in pad_ref_rb; vref band 0.47..0.85 V at 125 C (LIMIT_CHANGES 58afa8a6);
  deck limits option (b); bg_core_pd corners MOS x R independent.
- Reruns in clean worktrees (13 Dec):

| Item | Commit | Result |
| --- | --- | --- |
| Replica verification `rb_v6.py` (corners OA, corners bg, startup) | g2-slot 09c62bc3 | result files byte-identical |
| Input window at 125 C, vref 0.81 / 0.83 / 0.85 V | g2-input-pad 67dd4c07 | 14 result files byte-identical; inside, no failure |
| CACE `pad_ref_rb.yaml` (375 runs) | g2-slot a5b63c9c | same table as reported: OA 180/180; bandgap 149/180 (vref above 0.85 V at 125 C, below 0.47 V at -40 C: known, no design change) |
| CACE `oa_core_pd.yaml`, `bg_core_pd.yaml` | g2-slot a5b63c9c | all pass (60 resp. 180 runs per case) |
| `check_sheets.py` | merged 04eea35b | TOTAL MISMATCHES 0 |
| pad_ref_rb layout (71.10 x 46.41 um) | l2-slot 32af3ed7 and merged 04eea35b | KLayout DRC 0, LVS match, negative fails, Magic DRC 0, netgen match, LU ok, XOR 0 |
| oa_core_pd, bg_core_pd rebuild with the new p3block | merged 04eea35b | all checks pass, XOR 0 |
| bypass_cap_1296 (39.76 x 39.06), bypass_cap_576 (27.76 x 27.06) | merged 04eea35b | all checks pass |

- Not taken: the input pad cell (pad75) and the strip s2d_slot from claude/l2-slot (rebuild in progress, owner
  13 Dec: the slot side owns them). docs/migration/l2-slot/STRETTO_PAD.md and STRETTO_S2D.md describe those
  unmerged blocks.
- Open: bandgap-reference vref band at both ends; RB2 / RB3 bus loading on the replica (switch matrix TO CONFIRM 3);
  slot pass (slot_16 still holds the old blocks).

## Input pad cell and strip with all six DDA units: claude/g2-slot 443e1353 (merged 5e0fcb4f) and claude/l2-slot 8f87b826 (by path, dc058d3c)

- Owner (13 Dec): all DDA input transistors in ONE block, the pad cell; narrow PMOS cells and deg_r6_slim; thin-dummy
  resistor cells; the slot side (l2-slot) owns pad cell and strip; sheets of record l2-input-pad 5e599e47; g2-slot
  wires xc / yc / vref in slot_16 and the top sheet.
- Reruns in clean worktrees (13 Dec):

| Item | Commit | Result |
| --- | --- | --- |
| Sheets | g2-slot 443e1353 | check_sheets 0 (13 sheets); check_xschem 10 of 10; check_split 90 devices / 60 nets / 0 mismatches; slot_16 and top sheet: 0 IS MISSING, no net<N> in the top cells |
| Pad cell 75 x 350 um, no Metal3 | l2-slot 8f87b826 and merged dc058d3c | KLayout DRC 0, LVS match (port check on, VDD exempt), negative fails, Magic DRC 0, netgen match (DVSS / VSS separate), LU ok, XOR 0; CONTACT CHECK PASS, PDK CELLS SAME (16), EDGE_SUMMARY ok |
| Strip s2d_slot 119.585 x 75 um | l2-slot 8f87b826 and merged dc058d3c | all checks, LU ok, XOR 0 |
| pad_ref_rb, oa_core_pd, bg_core_pd | merged dc058d3c | all checks, XOR 0 |

- Not taken: l2-input-pad's own pad cell 0a35f1bd.
- Open: the slot CACE deck (template has xc / yc, not rerun since the split); the delivered rcx slot_16 has no xc / yc
  until re-extracted; pad testbench sheets (ESD templates, tb_input, tb_dc) leave xc / yc open; PEX coupling of ana;
  slot pass.

## Switch-matrix decoder, gate level: claude/l1-logic-macros 2f429bf4 (rerun 13 Dec; only the MODES doc taken onto migration)

Branch `claude/l1-logic-macros`, commit 2f429bf4: `macros/s16_ctrl/schematic/xschem/s16_sm_decoder.sch` (122 gates: 30 std_inv_2, 44 std_nand2_2,
48 std_nor2_2; 12 std_mux4_2; tieh/tiel; 37 level-shifter rows), new glue cell `macros/glue/std_mux4_2`, checks under
`macros/s16_ctrl/verification/sm_decoder/`. Read-back check pattern 0xBAD (owner, in that session).

Clean rerun in a detached worktree of 2f429bf4:

| Check | Result |
| --- | --- |
| `python3 macros/glue/scripts/gen_s16_sm_decoder.py` | sheet regenerated byte-identical; 122 gates, 37 level shifters |
| `verify_logic.py results` | PASS, all 2^25 combinations of `enable`, `dig_in[23:0]`, 81 outputs, 0 mismatches; result file identical |
| `spice_spot.py results 3.0 3.0 ss 125` | PASS, 38 vectors × 81 outputs, 0 wrong samples; result file identical |

Taken onto `migration`: `docs/migration/coordinator/S16_SWITCH_MATRIX_MODES.md` (section 4 lists the added 5 V outputs en_oa_b, en_bg_b,
en_rb/en_rb_b, bch_s2d_b, bch_d2s_b). The decoder sheet, `std_mux4_2` and the check scripts stay on `claude/l1-logic-macros` until the owner
says to merge them.

Reported by l1-logic-macros, not re-checked here: the PDK xschem symbols `mux4_2.sym` (and mux4_1, and3/4, or3/4, nor3b/bb, oa21, oa22,
oai21, oai22) netlist their pins in a different order than the subcircuit; `std_mux4_2` uses a corrected copy.

## Slot CACE deck, schematic view, rerun on migration 1f1d9539 (owner asked, 13 Dec; no new result files)

`cd macros/slot_16/verification/cace && cace slot_16.yaml -s schematic -j 4 --no-plot` in a detached worktree of `migration` 1f1d9539
(this state has the replica re-sync, the input pad with all six DDA units, and xc/yc/vref wired in `slot_16.sch`). Run time 31 s.
Result: 176 of 176 parameter rows pass, as on 4 Dec. The stored files under `results/schematic/` (4 Dec) are not replaced.

| Measurement | 4 Dec, min..max | 13 Dec, min..max |
| --- | --- | --- |
| Vcm | 0..1.25 V | 0..1.25 V |
| Vref | 0..0.958 V | 0..0.994 V |
| Ivdd5 (slot vdd_5v0) | 0.007..273.4 µA | 0.013..243.5 µA |
| Ivdd3 (slot vdd_3v3) | 0.385..2647 nA | −922.7..2846 nA |
| Iring (pad ring) | 0.001..1462 µA | 0.001..1483 µA |
| Ven_hvd, Vpadout, Ivddd | unchanged | unchanged |

To look at: Ivdd3 goes negative (−0.92 µA, was +1.32 µA) in one case, `B_ss_ff_m40C_3v3_3v0_mode01` mode 0 (OA reference; MOS ss,
resistor ff, −40 °C, vdd_3v3 3.3 V, vdd_5v0 3.0 V, i.e. 5 V rail below the 3.3 V rail). The deck sets no limit on Ivdd3, so it passes.
The docs step at the end of the run fails (KLayout looks for `sg13g2.lyp` in the gf180mcuD tech directory); it does not affect the results.
The rcx view waits for a re-extraction of `slot_16`.

## Switch-matrix decoder layout: claude/l1-logic-macros 9f3acbe4 (rerun 13 Dec; not merged, l2-slot takes it by path)

`macros/s16_ctrl/layout/s16_sm_decoder.gds`, top cell s16_sm_decoder, 469.0 × 90.64 µm, Metal1 to Metal3 only, 109 Metal3 edge pins
(top: 41 pins, 3.3 V side; bottom: 68 pins, 5 V side; list in `macros/s16_ctrl/layout/README_s16_sm_decoder.md`).
247 cells: 136 logic cells in 4 rows, 37 level-shifter slices (std_inv_2, level_shift_5v, hv_inv_1) at 12.6 µm pitch.

Clean rerun in a detached worktree: `python3 scripts/l2_slot/p3prims.py fetch` (the check library is needed; without it
the script stops at `import l1_checks`), then `python3 macros/glue/scripts/layout_s16_sm_decoder.py all` (1 min 20 s).

| Check | Result |
| --- | --- |
| KLayout DRC | 0 |
| KLayout LVS against the sheet | match |
| Negative LVS | fails, as it must |
| Magic DRC / netgen LVS | 0 / match |
| Latch-up LU.3 / LU.4 (≤ 15 µm) / LU.7 (> 3 %) | 0 over / 0 without tap / 0 below |
| Rebuild vs committed GDS | XOR 0 (route JSON differs only in run time; lvsdb in ordering) |

## Slot CACE deck as a power-up transient: claude/g2-slot 050096f8 (owner's go in g2-slot's session, 13 Dec; merged)

The DC operating point was ill-conditioned at some corners (several DC states; tight tolerances gave 6 non-converging
cases, a negative Ivdd3 and a factor-2 spread in Ivdd5). Now: vdd_3v3 / vdd_5v0 ramp 0 → V in 5 µs, enable 5 → 10 µs,
120 µs, averages over 96..120 µs. MOS capacitors linear at 2.0 / 2.1 fF/µm² (`templates/caps_lin.spice`): the PDK's
expression form stalls transients, and l2-output-pad's charge form left four corners crawling for over 10 min.

Clean rerun of 050096f8: `cd macros/slot_16/verification/cace && cace slot_16.yaml -s schematic -j 4 --no-plot` (66 s), then
`python3 scripts/g2slot/cace_slot16_table.py <RUN> schematic macros/slot_16/verification/cace/results/schematic`:
39/39 pass; `cases.csv` byte-identical, `cases.md` differs only in the run name. Ivdd3 ≥ 0 in every case
(+1319.3 nA at OA ss/ff −40 °C 3.3/3.0 V, where the op gave −922.7 nA).

## Switch-matrix block, 17 xgates: claude/l1-logic-macros dba6c16b (rerun 13 Dec; not merged, l2-slot integrates it)

`macros/s16_ctrl/layout/s16_switch_matrix.gds`, 578.2 × 210.14 µm: decoder s16_sm_decoder (check pattern 0xBAD) as a sub-block,
17 xgates, 2 pull-downs, RB0..RB3; built against g2-slot's `s16_switch_matrix.sch` / `.sym` at claude/g2-slot 169c15ca
(owner, 13 Dec: "17 gates with the new bias_dist_pd"). Receivers s16_bias_rx outside the block.

Clean rerun in a detached worktree: `python3 scripts/l2_slot/p3prims.py fetch`, then
`python3 macros/glue/scripts/layout_s16_switch_matrix.py all`.

| Check | Result |
| --- | --- |
| KLayout DRC / LVS / negative LVS | 0 / match / fails, as it must |
| Magic DRC / netgen | 0 / match |
| Latch-up LU.3 / LU.4 / LU.7 | 0 over / 0 without tap / 0 below 3 % |
| Rebuild vs committed GDS | XOR 0 |

Note: the build deletes the tracked file `macros/s16_ctrl/verification/switch_matrix_layout/.gitignore` (harmless, to fix later).

## 13 Dec: slot_16 with the switch matrix and handoff package (`claude/l2-slot` 29a7e536)

Clean rerun in a detached worktree at 29a7e536, with the frame from `tatzelbrumm/gf180_cm_slot16` (commit 0033b25,
`final/gds/slot_16.gds`) given as `SLOT16_GDS`: `python3 scripts/l2_slot/p3prims.py fetch`,
`python3 scripts/l2_slot/bd_prims.py fetch`, `p3slotroute.py . route`, `supplies`, `check`;
`bash scripts/harness/make_package.sh <workdir>`.

| Check | Result |
| --- | --- |
| KLayout DRC / LVS / ports / negative LVS | 0 / match / ok / fails, as it must |
| Pad rails, harness strips, strip probe | clean, clean, match |
| Magic DRC / netgen | 0 / match |
| Latch-up LU.3 / LU.4 / LU.7 | 0 over / 0 without tap / 0 below 3 % |
| Rebuild vs committed `macros/slot_16/layout/slot_16.gds` | XOR 0, md5 7ea98b9942f856ca79a39aacfc39f8c2 |
| Package (`handoff/gf180_cm_slot16/`) | MAKE_PACKAGE ok, view LVS PASS both pads, interface DRC 0 design-rule items |

Merged into `migration` with `--no-ff`, together with `claude/g2-slot` bdadd2a1 (sheets and smoke checks) and
`claude/l1-logic-macros` dba6c16b. One conflict, `macros/s16_ctrl/schematic/xschem/README.md`: l1-logic-macros' row
for `s16_switch_matrix.sch` taken (it describes g2-slot's sheet, which is the one now on `migration`).

## 13 Dec: slot_16 with aloisius_art and papst_text, handed over (`claude/coordinator-aloisius` 15336b31)

Owner 13 Dec: "Add Aloisius"; "add papst_text in band A with the vss_5v0 plate". Both are placed by
`scripts/l2_slot/p3slotroute.py` (`ART_*`, `PAPST_*`): `aloisius_art` at (1003.9, 164.1) in `ART_WINDOW`;
`papst_text` at (340, 29.8) in band A (x 326..1268, y 23..73, no Metal4 / Metal5 / Via3 / Via4 there), over a Metal4
plate (two strips with a 1 um gap and a west bar, because MSLOT4.1 allows 30 um without slots) tied to `vss_5v0`
by a Metal4 strap and Via4 under the `vss_5v0` spine. Both art cells are copied from the slot frame
(`tatzelbrumm/gf180_cm_slot16` @ 0033b25), identical to `art/aloisius_art.gds` of branch `art/aloisius-qsl`.

Clean rerun in a detached worktree at 15336b31 (`p3prims.py fetch`, `bd_prims.py fetch`, `p3slotroute.py . route`,
`supplies`, `check`, `make_package.sh`), frame from `tatzelbrumm/gf180_cm_slot16` @ 0033b25 as `SLOT16_GDS`:

| Check | Result |
| --- | --- |
| KLayout DRC / LVS / ports / negative LVS | 0 / match / ok / fails, as it must |
| Pad rails, harness strips, strip probe | clean, clean, match |
| Art window / papst check | art placed, no other shapes / text placed, plate with Via4, no foreign shapes |
| Magic DRC / netgen | 0 / match |
| Latch-up LU.3 / LU.4 / LU.7 | 0 over / 0 without tap / 0 below 3 % |
| Rebuild vs committed `macros/slot_16/layout/slot_16.gds` | XOR 0, md5 ab2b286b0e5321d226328e9eb2acd8ab (byte-identical) |
| Package | MAKE_PACKAGE ok, view LVS PASS both pads, design rules 0 items |

`PROVENANCE.json` and `README.md` of `handoff/gf180_cm_slot16/` taken from the rerun (they record 15336b3 without
uncommitted changes).

**Handed over:** `tatzelbrumm/gf180_cm_slot16` main @ a3e981e0a7794307a14b239b655cecf02bee4001, `final/gds/slot_16.gds`
(top cell `slot_16`, md5 ab2b286b...). Frozen in this repository as branch `handoff/slot16-2026-12-13` (this commit).

## 2026-12-13 11:00 UTC: slot_16 final pass (band S, bias_dist_pd with receivers, cleaned matrix), accepted

**Accepted:** `claude/l2-slot` @ 1a812330 (checked slot 912c4d91), `macros/slot_16/layout/slot_16.gds` =
`handoff/gf180_cm_slot16/final/gds/slot_16.gds`, md5 7ca0de4ab8ed755a7909422f9c0f8d12. Owner decisions of 13 Dec in it:
band S option (a); combined receiver NMOS array `bd_nmos` (l1-nmos-arrays d7110607); disabled-slot 656 nA on `vdd_3v3`
accepted. Contents: bias_dist_pd f6df593a (l1-pmos-arrays 537fa1d4, bd_nmos d7110607, sheet g2-slot 2ccae785),
s16_switch_matrix / s16_sm_decoder l1-logic-macros 3c636399 (en_bg = valid, g2-slot 5957df7b).

**Coordinator clean rerun 1** (detached worktree at 1a812330, frame `tatzelbrumm/gf180_cm_slot16` @ 0033b25
`final/gds/slot_16.gds`; `p3prims.py fetch`, `bd_prims.py fetch`, `p3slotroute.py . route / supplies / check`,
`scripts/harness/make_package.sh`):

| Check | Result |
| --- | --- |
| Rebuild against the committed GDS | md5 7ca0de4a identical, XOR 0 |
| KLayout DRC / LVS / ports | 0 / match / ok, joined none |
| Negative LVS (`MXIS_x1__M0`) | fails, as it must |
| Magic DRC / netgen | 0 / match |
| Latch-up LU.3 / LU.4 / LU.7 | 0 over 15 um (LU.3 12.78 um); 0 below 3 % |
| Art window (aloisius_art) / papst_text with vss_5v0 plate | ok / ok, PMNDMY over the plate |
| Harness strips / strip probe / pad rails | clean / LVS match / clean |
| Package | MAKE_PACKAGE ok; view LVS PASS on both pads; interface DRC 0 design-rule items (27 fill / density) |

**Merged into `migration`:** 96fc1f8e (l2-slot 1a812330; handoff `PROVENANCE.json` / `README.md` taken from l2-slot),
9325bfee (`claude/coordinator-powerdown` e05baaab on g2-slot e52bb2ad), db9c1c0d (l1-logic-macros 3c636399), 358d917b
(l1-pmos-arrays 537fa1d4), 93a5ae09 (l1-nmos-arrays d7110607).

**Coordinator clean rerun 2** (detached worktree at the merged 93a5ae09, `p3slotroute.py . check` on the committed
GDS, so LVS runs against the merged sheets): KLayout DRC 0, LVS match, negative fails, Magic DRC 0, netgen match, ports
ok, latch-up 0 over, art and papst ok, strip probe match; GDS unchanged (7ca0de4a).

**Power-down (g2-slot e52bb2ad, reproduced by the coordinator):** pads fail-safe with slot 16 unpowered; vbias by firmware
rule (open 0x52 bit 2 before slot `vdd_5v0` off), 559 nA on `vdd_5v0` with `vdd_3v3` off accepted (owner, 13 Dec).
Recipe: `macros/slot_16/verification/power_down/README.md`, section "Reproduce".

**Not handed over:** `tatzelbrumm/gf180_cm_slot16` main stays at a3e981e until the owner's go.
Open, not a defect (l2-slot): the last ~20 um from band S to the matrix's vbias / bus pins and the ~10 um ibias hop into
bias_dist_pd are unshielded.

**Handed over (owner's go, 13 Dec 2026):** `tatzelbrumm/gf180_cm_slot16` main @ d5da80011c455b9f32a1eb98b2c14fc85a1ab24c,
`final/gds/slot_16.gds` (top cell `slot_16`, md5 7ca0de4ab8ed755a7909422f9c0f8d12; previous main a3e981e). Frozen in this
repository as branch `handoff/slot16-2026-12-13-final` (= `migration` 60a0245f).

## 2026-12-13 17:40 UTC: slot_16 MSLOT5.1 fix (harness run 14), accepted

**Finding:** harness run 14 (Tim's main cce0874 with `gf180_cm_slot16` d5da800; h-harness, outputs on `sudel_buecher`
15a43702): one chip-DRC item inside slot 16, MSLOT5.1: the slot's `vdd_5v0` Metal5 riser and pin pad (28.25 um) merged
with the frame's solid Metal5 into a 44.86 x 101.84 um plate without slots. Owner: fix it (13 Dec).

**Accepted:** `claude/l2-slot` @ 35deb5ff (fix 24c56c7b, checked 8d67bc97): a 3 um gap in the riser at x 1263 .. 1266,
y 262 .. 342, bridges below and above; Metal5 only. `slot_16.gds` md5 1c2fb82b05c582f259e5098158d187f5.

**Coordinator clean rerun** (detached worktree at 35deb5ff, frame `gf180_cm_slot16` @ 0033b25): rebuild byte-identical
(1c2fb82b, XOR 0); KLayout DRC 0, LVS match, negative fails, Magic DRC 0, netgen match, ports ok, latch-up 0 over, art
and papst ok; package MAKE_PACKAGE ok, view LVS PASS on both pads, interface DRC 0 design-rule items (27 fill / density).
In context (`scripts/l2_slot/mslot_context.py`, frame Metal5 / Via4 / Metal4 cut from the run-14 chip GDS): new slot
no MSLOT item; the previous slot 7ca0de4a still shows MSLOT5.1 = 1 at (1246, 251.145; 1290.86, 352.985).
The merge changed only l2-slot's files (connectivity unchanged, Metal5 only), so the LVS of the merged sheets from the
previous acceptance (rerun 2 at 93a5ae09) stands.

**Not handed over yet:** `gf180_cm_slot16` main stays at d5da800 until the owner's go.

## 2026-12-14: slot_16 vdd_5v0 Metal5 connection, Tim's way (interim patch), accepted and pushed

**Request** (Tim Edwards, forwarded by the owner): the slot's Metal5 connection to the power supply, merged with the frame's
Metal5, exceeds 30 x 30 um without slots (MSLOT5.1); move its bottom edge up so all of the wire is 20 um wide. Owner: "Redo
Tim's way", then "yes, patch it and push".

**Patch:** `scripts/l2_slot/patch_vdd5_m5_tim.py` on `gf180_cm_slot16` d5da800's slot (md5 7ca0de4a): Metal5 box x 1246..1274.25,
y 251.145..332.985 um removed (2311.98 um2), label vdd_5v0 moved to (1273.095, 342.985). XOR against d5da800: Metal5 and that
label only. Result md5 b4e548f2 (`claude/coordinator-tim-m5` 2b830790; package 30109593; merged as bf7432b9).

**Checks** (`macros/slot_16/verification/layout/tim_m5_patch/`): KLayout DRC 0, LVS match, ports ok, negative LVS fails, pad
rails / strips / strip probe clean, art and papst ok, Magic DRC 0, netgen match; in context with the run-14 frame Metal5: no
MSLOT item (d5da800's slot: MSLOT5.1 = 1, the item Tim found). Package: MAKE_PACKAGE ok, view LVS PASS on both pads,
interface DRC 0 design-rule items (27 fill / density).

**Pushed:** `tatzelbrumm/gf180_cm_slot16` main 197fb68 (fast-forward from d5da800; only `final/gds/slot_16.gds`,
`PROVENANCE.json`, `README.md` changed). Open: l2-slot draws the same shape in its generator; its rebuild must be XOR 0
against b4e548f2. The verification outputs in `macros/slot_16/verification/layout/` other than `tim_m5_patch/` are still
those of the 3 um gap fix until then.

## 2026-12-15: l2-slot generator draws Tim's vdd_5v0 shape, accepted (closes the interim patch)

`claude/l2-slot` @ 4e79dbd5 (fix 8e24d450: `plan_r.py`, `p3slotroute.supplies`; wrapper pin drawn only where the 20 um bar
is). Coordinator rebuild in a detached worktree (prims fetch, route, supplies; frame `gf180_cm_slot16` @ 0033b25):
`slot_16.gds` md5 9b79433c, byte-identical to the branch; XOR 0 on every layer and labels equal against b4e548f2, the
patched slot checked and pushed on 14 Dec (`gf180_cm_slot16` main 197fb68), so those checks carry over. l2-slot's own
checks and package pass (see its report in SLOT_16.md). Merged with `--theirs` for the slot and the package files:
`migration` now holds the generator's bytes (9b79433c); `gf180_cm_slot16` keeps b4e548f2, the same geometry (not re-pushed).
`scripts/l2_slot/patch_vdd5_m5_tim.py` is no longer needed for a rebuild; kept as the record of 197fb68.
