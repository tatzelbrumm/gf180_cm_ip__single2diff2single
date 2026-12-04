# To-do after the design review

Items the owner put on the list, to do if the design review (4 Dec 2026, ~19:00 UTC) passes.

| # | Item | Owner's words | Work | Changes |
| --- | --- | --- | --- | --- |
| 1 | Input pad output CM error (41.5..89.0 mV against +-30 mV, extracted slot): widen the vdd_5v0 routing at least 4x, both inside s2d_slot (l2-input-pad) and on the slot-level path to it (l2-slot) | 4 Dec ~18:20 UTC: "accept for now, on the To-do list if design review passes." | s2d_slot strap 3-4 h; slot reimport and repackaging 2-3 h; slot-level route not yet estimated | new `slot_16.gds` and hand-off package; needs Tim's acceptance if the harness already holds the current slot |

## Other decisions taken "for now" (not on the list unless the owner adds them)

| Decision | Recorded in |
| --- | --- |
| 2 uA vdd_3v3 limit while vdd_3v3 > vdd_5v0 (enable control) | `LIMIT_CHANGES.md`, `docs/SPEC.md` |
| LU.7 guideline shortfall, n-wells 50 / 58 (2.94 % against > 3 %), no taps added | `STATUS.md`, `macros/slot_16/verification/lu7/README.md` |
| 300 pF peaking 4.041 dB against 4 dB (output pad) | `LIMIT_CHANGES.md` |
| Input and output pad offset under mismatch | `LIMIT_CHANGES.md` |
