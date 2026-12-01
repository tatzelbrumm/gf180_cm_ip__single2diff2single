# Pin-list variant "split" of the slot 16 package (prepared, not chosen)

Session `h-harness`, 2026-12-01, on the coordinator's request (17:55 UTC): neither pad amplifier fits its pad. Working
assumptions of `l2-input-pad` / `l2-output-pad`: the **input pad** keeps only its CDM block and gate ties and gets one
core-side pin `ana` (the amplifier `s2d_core` moves into the slot); the **output pad** keeps part of its amplifier and
gets 10 core-side nets (`d2s_frontend` in the slot). **The pin names are those relayed by the coordinator; the
directions (seen from the pad) are my assumptions** until the two sessions send their lists. Pending the owner's
decision; the present pin lists stay the default package (`handoff/gf180_cm_slot16/`).

| File | What |
| --- | --- |
| `macros/gf180_cm_io/harness/variants/split/pins.json` | the pin lists: `asig_in`: `ana`; `asig_out`: `x y vfb vabp vabn vbnc vbpc vcn2 en_3v3 en_3v3_b` |
| `macros/gf180_cm_io/harness/variants/split/gf180_cm_io/` | pad harness views made from it (`make_harness_views.py --pins ...`); same pad layouts as the default (pins open) |
| `handoff/variants/split/gf180_cm_slot16/` | the package: pads from those views, `slot_16.gds` = art slot re-pinned from the `slot16_wrapper.gds` the harness makes with those views |

To change the lists: edit `pins.json`, then

```
(cd macros/gf180_cm_io && PDK_ROOT=/foss/pdks PDK=gf180mcuD python3 -I scripts/make_harness_views.py \
    --pins harness/variants/split/pins.json harness/variants/split/gf180_cm_io <scratch>/rt)
VIEWS=macros/gf180_cm_io/harness/variants/split/gf180_cm_io PKG=handoff/variants/split/gf180_cm_slot16 \
    bash scripts/harness/test_build.sh <scratch> A          # makes the variant's slot16_wrapper.gds
python3 -I scripts/harness/build_handoff.py --slot-src <gf180_cm_slot16>/final/gds/slot_16.gds \
    --pads-src macros/gf180_cm_io/harness/variants/split/gf180_cm_io --blocks handoff/slot_blocks.json \
    --wrapper <scratch>/harness/gds/slot16_wrapper.gds --out handoff/variants/split/gf180_cm_slot16
python3 -I scripts/harness/make_readme_table.py handoff/variants/split/gf180_cm_slot16   # if it has a README
VIEWS=... PKG=... bash scripts/harness/test_build.sh <scratch> "B C"
```

## What the variant costs in the harness

- `config.txt`: no change (same pad cell names and positions).
- The fork's `custom_pads/gf180_cm_io/` must take the variant views (the owner pushes). `make config padframe
  wrappers` then derive the new slot pins by themselves: `slot16_wrapper` 61 pins instead of 63 (`s16_an_0_ana`;
  `s16_an_1_x` ... `s16_an_1_en_3v3_b`, y 97.2 to 142.2 um at 5 um pitch).
- `slot_16.gds` must carry exactly the wrapper's pins: the builder re-pins the art slot from the wrapper by the rule of
  the fork's `dummies/slot_16/make_slot16_dummy.py`; with the present wrapper that reproduces the delivered art slot
  exactly (XOR identical), so the rule is the one the delivered file was made with.
- The fork's own dummy `dummies/slot_16/gds/slot_16.gds` and its hand-maintained frame views listing the slot 16 pins
  (`custom_pads/README.md`, "Not yet updated") go stale; they are stale for the present pin lists already.
- Build time: unchanged. Results of the test build: `docs/migration/h-harness/SUMMARY.md`.
