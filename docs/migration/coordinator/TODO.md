# To-do after the design review

**Owner, 4 Dec, after the review:** passed; "quite a lot of rework" before the wafer.space submission deadline,
16 Dec 2026. Tim Edwards wants to freeze the design around 13 Dec 2026. The items below are now due; the owner's rework
list from the review is to be added.

**Owner, 4 Dec, evening:** Tim Edwards's instruction is not to widen but to **lengthen** the pads. The owner prepares
this bottom-up by hand, talking to the lower-level sessions directly, and works up the design hierarchy. The
coordinator does not start layout work on its own; before any re-layout, ask the l1 sessions for the current state.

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

## Owner's standing rule (8 Dec 23:35 UTC)

"don't proactively proceed with higher level layout as you did so far. I can't afford it." No layout work, rebuild or
new pass by any session unless the owner asks for it. The coordinator only checks and merges what is already pushed.

## Held by the owner

| Item | State | Owner's words |
| --- | --- | --- |
| (none) | `l2s_su_bg` released 8 Dec 17:15 UTC: accepted by rerun and merged into `migration` (a5f9c000); l2-slot places it in the task R floorplan | 8 Dec: "Release l2s_su_bg." |

**Owner's bottom-up layout review (4 Dec evening, via l1-pmos-arrays):** the owner reviews the layout from the l1
primitives up; the l1 sessions change their primitives on the owner's word, on their own branches, without detailed
reports, and the l2 sessions do not act on them now. Before any later re-layout of a block that uses l1 primitives, ask
the l1 layout sessions (PMOS: l1-pmos-arrays; NMOS: l1-nmos-arrays; passives: l1-passives) for the current state first.

## Queued by the owner (13 Dec)

| Item | Trigger | Who | Owner's words |
| --- | --- | --- | --- |
| Move the input pad deck's defaults (`macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/gf180mcu_IOPadSingle2Diff.yaml`: `v_ref` 1.2 V, `v_cm` 1.2 V, used by `dc_3v3_params` and `tran_params`) to the slot's operating point (`vcm` 1.12 V, `vref` in the slot's band, about 0.47..0.81 V) and rerun those groups | once the input pad (re-layout of `s2d_slot`, l2-slot) and the reference generators (replica `pad_ref_rb` and `bypass_cap`, g2-slot / l2-slot) are revised and on `migration` | g1-test-decks | 13 Dec: "have g1-test-decks move the deck defaults to the slot's operating point once the input pad and the reference generators have been revised ... which is in progress." |
