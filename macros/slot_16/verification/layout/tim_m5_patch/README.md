# slot_16: Tim's vdd_5v0 Metal5 patch (2026-12-14)

Interim hand patch by the coordinator (owner's go, 14 Dec), until l2-slot's generator draws the same shape.
Script: `scripts/l2_slot/patch_vdd5_m5_tim.py`, applied to `tatzelbrumm/gf180_cm_slot16` main d5da800
`final/gds/slot_16.gds` (md5 7ca0de4a). Result: `macros/slot_16/layout/slot_16.gds`, md5 b4e548f2 (written without
timestamps; XOR 0 against the copy checked here). Change: Metal5 box x 1246..1274.25, y 251.145..332.985 um removed
(2311.98 um2), label vdd_5v0 moved to (1273.095, 342.985). Replaces the 3 um gap fix (l2-slot 35deb5ff, md5 1c2fb82b).

| Check | Result |
|---|---|
| KLayout DRC / LVS / ports / negative LVS | 0 / match / ok / fails, as it must |
| Pad rails, harness strips, strip probe | clean, clean, match |
| Art window / papst | placed, no other shapes |
| Magic DRC / netgen | 0 / match |
| In context, run-14 frame Metal5 (`mslot_context.py`) | no MSLOT item (d5da800 slot: MSLOT5.1 = 1, as found by Tim) |

`check.txt`: `p3slotroute.py . check` (frame gf180_cm_slot16 @ 0033b25). The other verification files in
`macros/slot_16/verification/layout/` are still those of the gap fix; l2-slot regenerates them with the generator change.
