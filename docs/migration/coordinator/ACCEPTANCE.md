# Acceptance record (coordinator)

Every milestone merged into `migration` is accepted by rerunning the acceptance commands of its task file here.
Summaries and exit codes are not evidence.

| Date (UTC) | Session | Branch @ commit | Command | Output file | Result | Merged as |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-12-01 15:45 | `g1-klayout-flow` | `claude/g1-klayout-flow` @ `4aec2da` | `FLOW.md` section 7: `pmos_pair_res.py --out macros/g1_pmos_pair_res --check` | `1_good.log`, `g1_pmos_pair_res.lvs.log`, `g1_pmos_pair_res.lvs.out` | PASS: KLayout DRC 743 rules, 0 items in the lyrdb; KLayout LVS "Congratulations! Netlists match"; kpex 2.5D netlist written; Magic DRC count 0; netgen "Circuits match uniquely" | merge after `34c322d` |
| | | | same, `--defect short` and `--defect gate` | `2_short.log`, `3_gate.log`, `*_bad_*.lvs.log`, `*_bad_*.lvs.out` | PASS (both caught): DRC 0 items, KLayout "Netlists don't match", netgen "Netlists do not match" | |
| | | | `sim_pmos_pair_res.py macros/g1_pmos_pair_res` | `4_sim.log`, `compare.md` | PASS: extracted netlist simulates, DC identical to reference (I(D) -10 uA, V(S) 3.958 V); gm at 1 GHz differs (parasitics), as expected | |

Output files of these rows: `sudelbuecher/logs/migration/coordinator/acceptance/g1-klayout-flow_4aec2da/` on `sudel_buecher`.
Tools: KLayout 0.30.12, Magic 8.3.706, netgen 1.5.332, kpex 0.6.8, after `scripts/env/repair_setup.sh`.
| 2026-12-01 17:20 | `g1-devices` | `claude/g1-devices` @ `770d714` | `testbenches/devices/run_all.sh` (SUMMARY section 10) | `acc_dev_run.log` | PASS: exit 0 in 1 min 30 s; all 16 `docs/migration/g1-devices/data/*.csv` rewritten and byte-identical to the committed ones (`git status` clean). Not rerun: the manual excerpt of item 2 (literature) | `d2ea8d3` |
| 2026-12-01 17:20 | `g1-pad-devices` | `claude/g1-pad-devices` @ `260830a` | `macros/gf180_cm_io/scripts/lvs_magic.sh` for `asig_in`, `asig_out` (replica legs) against `netlist/schematic/*.spice` | `*.magic.lvs/*.lvs.out` | PASS: netgen "Final result: Circuits match uniquely." for both | `121f434` |
| | | | the same for the plain output pad (layout regenerated with `make_pad_layouts.py` without replica arguments, not committed) against `asig_out_norep.spice` | `norep.magic.lvs/*.lvs.out` | PASS: "Circuits match uniquely." | |
| | | | negative test: replica layout against `asig_out_norep.spice` | `neg.magic.lvs/*.lvs.out` | PASS (caught): "Final result: Netlists do not match." | |
| | | | KLayout PDK DRC (`gf180mcu.drc`, variant D, deep) on both pads | `*.klayout.lyrdb`, `*.drc.log` | PASS: only `PL.8` 1 and `DCF.1a` 1 per pad (the coverage rules the session names; same on the unmodified gutted pad: taken from the session, not rerun) | |
| | | | room map `docs/ROOM_AND_LAYERS.md` against `layout/klayout/custom_pads/*.gut_report.json` | (inspection) | PASS: `ana` and `ng0` checked by hand; the room map's frame is gut report + (-0.16, 62.00) um, as stated on its line 4 | |

Output files of the 17:20 rows: `sudelbuecher/logs/migration/coordinator/acceptance/{g1-devices_770d714,g1-pad-devices_260830a}/`.
