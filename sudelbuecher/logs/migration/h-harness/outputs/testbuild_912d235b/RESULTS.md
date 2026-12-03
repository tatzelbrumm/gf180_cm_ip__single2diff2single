# Quick harness test build of the package (claude/h-harness 59ab5b4, migration 912d235b views), 2026-12-03 11:21 UTC

Fork branch `absorb-fill10-example` `cd187f2` (Tim's main fd1c3ba + absorb in parse_config.py), fresh clone `/var/tmp/run9`.
`config.txt` (config_s16.diff): `s16_source` = local `gf180_cm_slot16` `c34a90e` (the package without the output pad's LEF,
run 8 ORIGIN bug); `s16_an[0]` `gf180mcu_IOPadSingle2Diff` (75 um, no absorb); `s16_an[1]` `gf180mcu_IOPadDiff2Single absorb=4,4`.

| Step | rc, s | Result |
| --- | --- | --- |
| submodules | 0, 1 | |
| projects | 2, 44 | slot 8 not cloned (URL typo in Tim's config.txt), as run 8 |
| setup-custom | 0, 5 | both pads found in `dependencies/slot_16/pads/<pad>/`; FIXED_BBOX input 0 0 75 350 (with its LEF, ORIGIN 0 0), output -40 0 115 350 (no LEF) |
| check, clean-config, config | 0 | |
| padframe | 0, 9 | input pad at y 2012.84..2088.16, output pad 1802.84..1958.16 (chip, padframe), no overlap with frame cells (`pad_place_prefill.log`) |
| wrappers, symbols, gds-slots, user-id | 0 | slot16_wrapper 52 labels, single pins `s16_an[0]`, `s16_an[1]` (as run 8) |
| projects-gds | 2, 8 | slot_16 found; no GDS for 5, 8, 11, 13 |
| gds-prefill | 0, 278 | `check_chip.py`: slot_16 XOR 0, placed once at (375.76, 1755.65); both pads XOR 0; art absent, fill not checked |
| pad pins -> slot metal (`pin_reach.py`) | | input pad: all 7 reach slot metal; output pad: all 6 open (no strap, as run 8) |
| **short** | | **all 7 input-pad nets share one net**; slot alone: no shared metal (`slot_alone_net_probe_clip.txt`). Cause: the frame's Metal3 strips for the analog pins, in `chipalooza_frame` and `slot16_wrapper`, at slot (0.24, 272.695)-(4.24, 317.015) for `s16_an[0]` and (0.24, 102.695)-(4.24, 147.015) for `s16_an[1]`, touch the slot's Metal3 on each pad net: 7 polygons (input pad nets), 6 polygons labelled `s16_an_1_*` (output pad nets) (`strip_short.txt`, `short_owner.txt`) |

Not run (quick steps only): gds-final, extraction, LVS, DRC.
