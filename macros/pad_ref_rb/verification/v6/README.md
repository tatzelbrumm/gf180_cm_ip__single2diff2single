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

**vref band since 13 Dec (owner, via the coordinator):** 0.47 .. 0.81 V at -40 / 27 C, **0.47 .. 0.85 V at 125 C**
(g2-input-pad `claude/g2-input-pad` 67dd4c07, `docs/migration/g2-input-pad/vref125/README.md`: vref 0.81 / 0.83 / 0.85 V
at 125 C inside the verified window, no failure). Re-evaluated without new simulation
(`python3 scripts/g2slot/rb_v6.py recount macros/pad_ref_rb/verification/v6/corners.json`, `... corners_bg.json`):
**OA 180 / 180 pass; bandgap 149 / 180** (-40 C 52 / 60: vref down to 0.443 V; 27 C 60 / 60; 125 C 37 / 60: vref up to
0.994 V). The tables below use the band as it was when they were made (0.47 .. 0.81 V everywhere). The `pass` / `FAIL`
column of `corners*.txt` is that older band too; the recount is the current one. Deck:
`macros/pad_ref_rb/verification/cace/results/README.md` (same numbers).

**Current state: owner's option (b), 13 Dec** (replica BNC 1u/15u, deliberately not a copy of the pad's 1u/6u;
F = 4 x CX = 30u/3u nf 2 m 4). The tables below are this state. The re-sync with BNC copied (1u/6u) is kept further
down as the run that led to the decision.

| Check | Limit | OA reference | Bandgap reference |
| --- | --- | --- | --- |
| vref, -40 C | 0.47 .. 0.81 V (g2-input-pad band at vcm 1.12 V) | 0.492 .. 0.527 V: pass 60 / 60 | 0.443 .. 0.622 V: **FAIL** 8 / 60 (below 0.47 V, ff MOS / ss R, 3.0 .. 5.5 V) |
| vref, 27 C | same | 0.609 .. 0.652 V: pass 60 / 60 | 0.549 .. 0.778 V: pass 60 / 60 |
| vref, 125 C | same | 0.787 .. 0.841 V: **FAIL** 36 / 60 (above 0.81 V) | 0.693 .. 0.994 V: **FAIL** 31 / 60 (above 0.81 V) |
| vcm | SPEC 1.03 .. 1.25 V (1.15 V at 3.0 V) | 1.088 .. 1.149 V: pass | 1.088 .. 1.150 V: pass |
| replica current, typical 27 C | SPEC <= 35 uA | <= 11.1 uA: pass | <= 12.0 uA: pass |
| replica current, all corners | SPEC <= 46 uA | <= 13.7 uA: pass | <= 16.2 uA: pass |
| start-up (1 % of final, after a 1 us ramp) | none | vcm <= 1.28 us, vref <= 0.68 us at 7 corners | not run |

Totals: **OA 144 / 180 pass, bandgap 141 / 180 pass.** The failures are vref above 0.81 V at 125 C (both references;
OA by up to 31 mV, bandgap by up to 0.18 V with ss or typical MOS and ff R) and, with the bandgap, below 0.47 V at -40 C
(ff MOS with ss R, by up to 27 mV). The bandgap reference's iref follows 1 / R, so the resistor corner moves vref more
there. No further design change was made (owner: "No other design change").

### Before the decision: BNC copied (1u/6u), 06b82518

| Check | Limit | OA reference | Bandgap reference |
| --- | --- | --- | --- |
| vref, -40 C | 0.47 .. 0.81 V (g2-input-pad band at vcm 1.12 V) | 0.312 .. 0.336 V: **FAIL** 60 / 60 | 0.283 .. 0.392 V: **FAIL** 60 / 60 |
| vref, 27 C | same | 0.381 .. 0.411 V: **FAIL** 60 / 60 | 0.347 .. 0.484 V: **FAIL** 56 / 60 |
| vref, 125 C | same | 0.485 .. 0.523 V: pass | 0.433 .. 0.612 V: FAIL 11 / 60 |
| vcm | SPEC 1.03 .. 1.25 V (1.15 V at 3.0 V) | 1.088 .. 1.149 V: pass | 1.088 .. 1.150 V: pass |
| replica current, typical 27 C | SPEC <= 35 uA | <= 11.2 uA: pass | <= 12.0 uA: pass |
| replica current, all corners | SPEC <= 46 uA | <= 13.8 uA: pass | <= 16.3 uA: pass |
| start-up (1 % of final, after a 1 us ramp) | none | vcm <= 1.28 us, vref <= 0.63 us at 7 corners (ss/ss -40 C and 125 C 3.0 V, mixed, ff/ff 125 C 5.5 V, typical) | not run |

Totals then: OA 60 / 180 pass, bandgap 53 / 180 pass; every failure was vref below 0.47 V.

**Why vref dropped** (typical, 27 C, 5.0 V, OA): before the re-sync 0.606 V; new F only 0.635 V; new BNC only
0.371 V; both (now) 0.399 V. The pad's floor redesign lowers vbnc on purpose (BNC L 15 -> 6 um, "lower the floor"), so
the pad's x node drops by the same amount, and the replica copies it. The vref band 0.47 .. 0.81 V comes from the
replica before the redesign. The replica now follows the lower floor: vref 0.28 .. 0.61 V over both references.

**Decided 13 Dec (owner, option (b)):** the second alternative below. Before that, the question was: whether the pad's window holds at vref 0.28 .. 0.47 V
(g2-input-pad's window battery was run at vref 0.47 / 0.65 / 0.81 V; its INL scan is fine down to 0.14 V at 125 C and
below 0.10 V at -40 / 27 C; lowest pad voltage vref - 0.65 V = -0.37 V at vref 0.28 V), or whether the replica should
sit higher than the copy (e.g. keep BNC 1u/15u in the replica only: vref about +0.24 V, no longer a copy of vbnc).

Files (current state, option (b)): `corners.txt` / `.json` (OA), `corners_bg.txt` / `.json` (bandgap), `startup.txt` /
`.json`. The BNC-copied run's files are in git at 06b82518.
