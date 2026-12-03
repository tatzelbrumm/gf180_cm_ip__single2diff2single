# Run 8 of the Chipalooza harness: git bundles for tatzelbrumm/gf180mcu_ocd_chipalooza

Made by the session h-harness (it does not push to the fork). One stage; no tag in the bundles. `SHA256SUMS` here.

| Branch on the fork | Based on | Head |
| --- | --- | --- |
| `chipalooza_artifacts_run8` | orphan | `817b700` |
| `custom_padframe_run8_tree` | `cd187f2` (`absorb-fill10-example`) | `7d1b48a` |
| `chipalooza_logs` | `adffb42` (run 7 aborted) | `cadc70d` (folder `run-20261202T2249Z`) |

```
# in a clone of the fork that has absorb-fill10-example and chipalooza_logs:
for b in chipalooza_artifacts_run8 custom_padframe_run8_tree chipalooza_logs; do git fetch run8_bundles/$b.bundle "$b:$b"; done
git push origin chipalooza_artifacts_run8 custom_padframe_run8_tree chipalooza_logs     # no force
# suggested tag (owner): git tag -a -m "logs for the claude run 8 (absorb-fill10-example cd187f2, real slot 16 and pads, up to gds-final)" chipalooza_logs_run8_final_20261202T2310 cadc70d
```

Main finding: in Tim's 1 Dec flow slot 16 is not connected to its pads (all 13 pad core pins open); see
`outputs/RUN8_RESULTS.md`.
