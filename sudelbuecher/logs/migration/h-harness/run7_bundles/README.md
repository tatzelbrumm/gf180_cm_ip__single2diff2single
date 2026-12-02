# Run 7 of the Chipalooza harness (ABORTED 2026-12-02: wide-pad flow abandoned): git bundles for tatzelbrumm/gf180mcu_ocd_chipalooza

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
git push origin chipalooza_artifacts_run7 custom_padframe_run7_tree chipalooza_logs   # no force; no tag (run aborted)
```

Stages (fetch in this order; earlier stage1-gds sets were withdrawn as the pads and the slot changed during the run):
- `stage1-gds-lvs` (12:40 UTC): GDS packed (final and pre-fill), all steps but drc-final, results table vs run 6.
- `stage2-aborted` (14:32 UTC): last stage. drc-final killed at 14:31 UTC without a report on the owner's decision
  (wide-pad flow abandoned, pads back to 75 um); results, README and RUN7_CHANGES item 8 say so. No tag.
