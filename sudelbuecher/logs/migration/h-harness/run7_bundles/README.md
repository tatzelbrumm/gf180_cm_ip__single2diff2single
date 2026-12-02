# Run 7 of the Chipalooza harness: git bundles for tatzelbrumm/gf180mcu_ocd_chipalooza

Made by the session h-harness (it does not push to the fork). Each stage folder holds the new commits of up to three
branches since the previous stage; fetch the stages in order. `SHA256SUMS` per folder; bundles over 90 MB are split
(`cat <name>.bundle.part-* > <name>.bundle`).

| Branch on the fork | Based on | First stage |
| --- | --- | --- |
| `chipalooza_artifacts_run7` | orphan (as run 5's) | stage1-gds: a commit with no parent |
| `custom_padframe_run7_tree` | `ba94c12` (`wide-custom-pads-cm`) | stage1-gds: part 1, part 2 |
| `chipalooza_logs` | `af5b81f` (run 6 final) | stage1-gds: folder `run-20261202T1054Z` |

```
# in a clone of the fork, per stage folder <s>, in order:
for b in chipalooza_artifacts_run7 custom_padframe_run7_tree chipalooza_logs; do
  [ -f <s>/$b.bundle ] && git fetch <s>/$b.bundle "$b:$b"; done
git fetch --tags <final stage>/chipalooza_logs.bundle      # the final stage also carries the annotated tag
git push origin chipalooza_artifacts_run7 custom_padframe_run7_tree chipalooza_logs   # plus the tag, no force
```

Stages (fetch in this order; two earlier stage1-gds were withdrawn):
- `stage1-gds` (11:25 UTC; run reran from config at 11:06 UTC with migration's output pad): GDS packed, config to gds-final, custom pad checks, chip and slot checked; extract-top, lvs-top, pad-frame and frame LVS, drc-final running.
