# Hand-off branch for tatzelbrumm/gf180_cm_slot16 (not pushed there)

`gf180_cm_slot16_run7-real-pads.bundle`: branch `run7-real-pads` (one commit `f0f5895` on that repository's `main`
`0033b25`): the content of `handoff/gf180_cm_slot16` of `tatzelbrumm/gf180_cm_ip__single2diff2single`, branch
`claude/h-harness` @ `2e00521` (real slot_16 of l2-slot; real pads gf180mcu_IOPadSingle2Diff, gf180mcu_IOPadDiff2Single,
absorb=4,4; README with provenance, what the harness needs, the harness run 7 results). LICENSE unchanged.

```
git clone https://github.com/tatzelbrumm/gf180_cm_slot16 && cd gf180_cm_slot16
git fetch <path>/gf180_cm_slot16_run7-real-pads.bundle run7-real-pads:run7-real-pads
git push origin run7-real-pads            # or merge it into main (fast-forward) and push main
```
