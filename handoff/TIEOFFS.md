# Options, test modes and tie-offs of slot 16: the last step, on the owner's word (prepared, not applied)

Session `h-harness`, 2026-12-01. Task H: "which options and test modes ship, and with them the tie-offs of unused
inputs. Prepare them as a small, separate step." Nothing in the package depends on this file yet.

## What has to be decided

Per mode input of the slot's mode block (provisional assignment of `g2-slot`, `docs/migration/g2-slot/INTERFACE.md`
section 4 on branch `claude/g2-slot`): ship it on its `dig_in` pin, or tie it to its default.

| Input | Pin today | Default if tied off | Tie to |
| --- | --- | --- | --- |
| key | `dig_in[3]` = 1, `dig_in[4]` = 0 | no key: every mode bit ignored | (drop the key gate) |
| swap (loop crossed) | `dig_in[0]` | 0: loop direct | `vss_3v3` |
| mon (input pad outputs to `analog_bus0/1`) | `dig_in[1]` | 0 | `vss_3v3` |
| feed (`analog_bus0/1` to the output pad, loop off) | `dig_in[2]` | 0 | `vss_3v3` |
| ext (pads take `vcm`/`vref` from `analog_bus2/3`) | `dig_in[5]` | 0: slot replica bias | `vss_3v3` |
| refsel | `dig_in[6]` | 0: Oguey-Aebischer reference | `vss_3v3` |
| `en_3v3_b` to both pads | slot output | driven as the complement (pads may ignore it) | keep |

Slot inputs the design does not use (`dig_in[7..23]`, `clk`, `reset`, `ibias0/1`, `vbias`) are driven or left by the
harness; they need no tie-off inside the slot. `dig_out[11:0]` stay held low by the slot.

## How a decision becomes layout

1. The owner names the inputs that ship. Inputs that do not ship are tied at the mode block's input inside the
   block layout of `l2-slot` (a Metal1/Metal2 strap to the block's `vss_3v3` or `vdd_3v3`; no new cell), and their
   `dig_in` route is left out. Keeping each mode input on its own short stub at the block edge keeps this a strap.
2. `l2-slot` delivers the changed slot block GDS; its entry in `handoff/slot_blocks.json` is updated (path, commit).
3. Rebuild and recheck the package (same commands as always):

   ```
   python3 -I scripts/harness/build_handoff.py --slot-src <gf180_cm_slot16>/final/gds/slot_16.gds \
       --pads-src macros/gf180_cm_io/harness/gf180_cm_io --blocks handoff/slot_blocks.json --out handoff/gf180_cm_slot16
   python3 -I scripts/harness/make_readme_table.py handoff/gf180_cm_slot16
   bash scripts/harness/test_build.sh <scratch dir>
   ```

4. Slot LVS against the schematic with the same tie-offs (the schematic's mode block gets the same straps), and
   the mode table of `docs/OPERATING_LIMITS.md` section 3 shrinks to what ships.
