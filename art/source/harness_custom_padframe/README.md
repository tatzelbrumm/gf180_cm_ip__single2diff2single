# Copies from the harness fork (read only there)

From `tatzelbrumm/gf180mcu_ocd_chipalooza`, branch `custom_padframe` at `222528f` (2026-11-29):

- `slot16_wrapper.gds` = `gds/slot16_wrapper.gds`: the slot 16 wrapper with the pad-side pins of the two custom analog pads (63 labelled pins).
- `slot_16_dummy.gds` = `dummies/slot_16/gds/slot_16.gds` (commit `ff1a718`): the dummy slot, top cell `slot_16`: every pin of the wrapper with a 2 um stub, no devices.

`art/merge_slot16.py --base ... --top slot_16` puts the art cells into the dummy and writes `gds/slot_16.gds`, the file the harness reads.
When the wrapper changes in the fork, replace both copies and run `art/make_slot16.sh` again.
