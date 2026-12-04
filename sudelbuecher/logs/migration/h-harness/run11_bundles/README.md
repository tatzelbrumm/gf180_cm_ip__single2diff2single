# Runs 10 and 11: git bundles for tatzelbrumm/gf180mcu_ocd_chipalooza (new branches only)

Made by the session h-harness, which does not push to the fork (task rule; this session's GitHub access covers only the
design repository). Both branches are orphans (no parent), like `chipalooza_artifacts_run8`. `SHA256SUMS` here.

| Branch | Head | Content |
| --- | --- | --- |
| `chipalooza_artifacts_run11` | `782e564` | Tim's `main` `fd1c3ba`, both slot 16 pads 75 um: final + pre-fill chip GDS, extracted netlists, LVS A / A+ / padframe, padframe verilog, config diff, workarounds; drc-final follows as a second commit |
| `chipalooza_artifacts_run11` (second commit) | `8b3aabb` | in `chipalooza_artifacts_run11_drc.bundle` (incremental, needs `782e564`): drc-final, "scratch only, top-cell name corrected, run in 19 deck groups (decks=...), same deck / topcell / deep / thr": merged lyrdb, summary, per-piece reports and logs, deck selection check, `RUN11_RESULTS_DRC.md` |
| `chipalooza_artifacts_run10` | `e7c44a4` | `absorb-fill10-example` `cd187f2`: pre-fill chip GDS, logs, config diff, results |

```
# in a clone of the fork:
git fetch run11_bundles/chipalooza_artifacts_run11.bundle chipalooza_artifacts_run11:chipalooza_artifacts_run11
git fetch run11_bundles/chipalooza_artifacts_run10.bundle chipalooza_artifacts_run10:chipalooza_artifacts_run10
git fetch run11_bundles/chipalooza_artifacts_run11_drc.bundle chipalooza_artifacts_run11:chipalooza_artifacts_run11   # fast-forward 782e564 -> 8b3aabb
git push origin chipalooza_artifacts_run11 chipalooza_artifacts_run10      # run11: fast-forward on the fork, no force
```
