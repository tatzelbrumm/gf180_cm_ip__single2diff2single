# Run 6 of the Chipalooza harness: git bundles for tatzelbrumm/gf180mcu_ocd_chipalooza

Made by the session h-harness (it does not push to the fork). Each stage folder holds the new commits of up to three
branches since the previous stage; fetch the stages in order. `SHA256SUMS` per folder; bundles over 90 MB are split
(`cat <name>.bundle.part-* > <name>.bundle`).

| Branch on the fork | Based on | First stage |
| --- | --- | --- |
| `chipalooza_artifacts_run6` | orphan (as run 5's) | stage1-gds: a commit with no parent |
| `custom_padframe_run6_tree` | `7019c7a` (`slot16-wide-gutted-pads`) | stage1-gds: part 1, part 2 |
| `chipalooza_logs` | `7faa5bb` (run 5 final) | stage1-gds: folder `run-20261201T2351Z` |

```
# in a clone of the fork, per stage folder <s>, in order:
for b in chipalooza_artifacts_run6 custom_padframe_run6_tree chipalooza_logs; do
  [ -f <s>/$b.bundle ] && git fetch <s>/$b.bundle "$b:$b"; done
git fetch --tags <final stage>/chipalooza_logs.bundle      # the final stage also carries the annotated tag
git push origin chipalooza_artifacts_run6 custom_padframe_run6_tree chipalooza_logs   # plus the tag, no force
```

Stages (fetch in this order):
lvs-verilog; extract-top (rerun), lvs-top and drc-final still running.
- `stage2-lvs` (00:40 UTC): extract-top (rerun), lvs-top, extract-padframe, lvs-padframe done; interim RUN6_RESULTS.md
  with the comparison to run 5. `stage2b-lvs-fix`: one line of RUN6_RESULTS.md corrected (run 5 drc-final numbers).
- `stage3-final` (02:00 UTC 2026-12-02): FINAL. Final RUN6_RESULTS.md (comparison with run 5), README.txt marked final,
  RUN6_CHANGES.md item 6: **drc-final not completed** (killed by a container restart in rule V4.1; not rerun on the
  owner's word). `chipalooza_logs.bundle` carries the annotated tag `chipalooza_logs_run6_final_20261202T0151`
  (fetch it with `git fetch stage3-final/chipalooza_logs.bundle 'refs/tags/*:refs/tags/*'`, push with `git push origin <tag>`).
