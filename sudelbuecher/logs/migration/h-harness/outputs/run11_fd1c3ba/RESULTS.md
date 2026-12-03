# Run 11: Tim's main fd1c3ba (detached), both slot 16 pads standard 75 um, package claude/h-harness eddfd8e0

Changes by hand: `RUN11_CHANGES.md`. Config lines as run (`config_s16.diff`):

    88:  s16_source:	file:///var/tmp/run11/gf180_cm_slot16
    169: s16_an[0]:	gf180mcu_IOPadSingle2Diff	s16_an_0
    170: s16_an[1]:	gf180mcu_IOPadDiff2Single	s16_an_1

| Step / check | rc, s | Result |
| --- | --- | --- |
| submodules / projects / projects-gds | 0, 2 / 2, 52 / 2, 9 | slot 8 URL typo in Tim's config.txt; no GDS for slots 5, 8, 11, 13 |
| setup-custom | 0, 3 | GDS, LEF, SPICE of both pads found; FIXED_BBOX 0 0 75 350 both |
| check, clean-config, config, padframe, wrappers, symbols, gds-slots, user-id | 0 | |
| gds-prefill / gds-final | 0, 260 / 0, 132 | |
| pad placement (`pad_placement.txt`) | | standard positions: s16_an[1] at y 378400, s16_an[0] at 412400 (pitch 34000 = 170 um as the neighbours), full spacer runs 9 x fill10 + fill5 between; chip bboxes x 26..376, y 1842.84..1918.16 / 2012.84..2088.16; no overlap |
| check_slot16 / check_chip (pre-fill and final) | 0 | slot_16 XOR 0, placed once at (375.76, 1755.65); both pads XOR 0 |
| pin_reach / short probe / strip probe (pre-fill and final) | | 14 / 14 pins reach slot metal; no shared nets; strips clear |

The package used (`eddfd8e0`) has the output pad spice with XPS w=8u (fixed in `3a78851c`); the harness reads that spice
only in `setup_custom.sh` (port order of the `.mag`, the same in both), not in LVS. Step 3 (extract / LVS) follows.
