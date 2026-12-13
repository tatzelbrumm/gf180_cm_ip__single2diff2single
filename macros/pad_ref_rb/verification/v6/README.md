# pad_ref_rb re-synced to the input pad floor redesign: verification (g2-slot, 13 Dec 2026)

Bench `scripts/g2slot/rb_v6.py`: oa_core_pd + bg_core_pd + bias_dist_pd feed pad_ref_rb as in slot_16, the slot-level
bypass caps (`macros/bypass_cap`) on vcm / vref, pad_ref_rb on its own supply source (its current without the
reference). MOS and resistor corners varied independently: 5 MOS x 3 R x 3 T x 4 supplies (3.0 / 3.3 / 5.0 / 5.5 V)
= 180 runs per reference (OA, the default; bandgap, refsel = 1).

Rerun (from the repository root):

```
python3 scripts/g2slot/rb_v6.py corners macros/pad_ref_rb/verification/v6/corners.json    > macros/pad_ref_rb/verification/v6/corners.txt
python3 scripts/g2slot/rb_v6.py corners macros/pad_ref_rb/verification/v6/corners_bg.json bg > macros/pad_ref_rb/verification/v6/corners_bg.txt
python3 scripts/g2slot/rb_v6.py startup macros/pad_ref_rb/verification/v6/startup.json   > macros/pad_ref_rb/verification/v6/startup.txt
```

(each grid about 5.5 min with 4 jobs; start-up seconds)

| Check | Limit | OA reference | Bandgap reference |
| --- | --- | --- | --- |
| vref, -40 C | 0.47 .. 0.81 V (g2-input-pad band at vcm 1.12 V) | 0.312 .. 0.336 V: **FAIL** 60 / 60 | 0.283 .. 0.392 V: **FAIL** 60 / 60 |
| vref, 27 C | same | 0.381 .. 0.411 V: **FAIL** 60 / 60 | 0.347 .. 0.484 V: **FAIL** 56 / 60 |
| vref, 125 C | same | 0.485 .. 0.523 V: pass | 0.433 .. 0.612 V: FAIL 11 / 60 |
| vcm | SPEC 1.03 .. 1.25 V (1.15 V at 3.0 V) | 1.088 .. 1.149 V: pass | 1.088 .. 1.150 V: pass |
| replica current, typical 27 C | SPEC <= 35 uA | <= 11.2 uA: pass | <= 12.0 uA: pass |
| replica current, all corners | SPEC <= 46 uA | <= 13.8 uA: pass | <= 16.3 uA: pass |
| start-up (1 % of final, after a 1 us ramp) | none | vcm <= 1.28 us, vref <= 0.63 us at 7 corners (ss/ss -40 C and 125 C 3.0 V, mixed, ff/ff 125 C 5.5 V, typical) | not run |

Totals: OA 60 / 180 pass, bandgap 53 / 180 pass; every failure is vref below 0.47 V.

**Why vref dropped** (typical, 27 C, 5.0 V, OA): before the re-sync 0.606 V; new F only 0.635 V; new BNC only
0.371 V; both (now) 0.399 V. The pad's floor redesign lowers vbnc on purpose (BNC L 15 -> 6 um, "lower the floor"), so
the pad's x node drops by the same amount, and the replica copies it. The vref band 0.47 .. 0.81 V comes from the
replica before the redesign. The replica now follows the lower floor: vref 0.28 .. 0.61 V over both references.

**Not decided here** (no design change beyond the copy): whether the pad's window holds at vref 0.28 .. 0.47 V
(g2-input-pad's window battery was run at vref 0.47 / 0.65 / 0.81 V; its INL scan is fine down to 0.14 V at 125 C and
below 0.10 V at -40 / 27 C; lowest pad voltage vref - 0.65 V = -0.37 V at vref 0.28 V), or whether the replica should
sit higher than the copy (e.g. keep BNC 1u/15u in the replica only: vref about +0.24 V, no longer a copy of vbnc).

Files: `corners.txt` / `.json` (OA), `corners_bg.txt` / `.json` (bandgap), `startup.txt` / `.json`.
