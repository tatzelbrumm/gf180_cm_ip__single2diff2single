<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# Slot 16 control sheets (`macros/s16_ctrl/schematic/xschem`)

Open the sheets from this folder: `xschemrc` loads the PDK, this folder, its testbenches and the `slot_16` rc, which
brings in the glue cells.

| File | What it is |
| --- | --- |
| `s16_ctrl.sch` / `.sym` | Today's slot 16 control: enable, mode decode (`s16_mode`, vdd_3v3) and switch matrix (xgate, vdd_5v0). Drawn by g2-slot, redrawn by the owner on 12 Dec. |
| `s16_mode.sch` / `.sym` | Today's mode decoder: the 7-bit code, in Avalon gates. |
| `s16_ls5.sch` / `.sym` | One 3.3 V → 5 V crossing: `std_inv_2` → `level_shift_5v` → `hv_inv_1`. Retired as a layout primitive (owner, 12 Dec): the l2 layouters build arrays of the three cells instead (`macros/glue/README.md`, section 7). |
| `s16_switch_matrix.sch` | **Proposal, revision 2 (13 Dec)**: the redesigned switch matrix, functional level, for the owner's review. See below. |
| `s16_sm_decoder.sym` | Placeholder block of that proposal: the 3.3 V decode, the bus priority, the read-back and the level shifters, not drawn. |
| `s16_bias_rx.sym` | Placeholder block of that proposal: the bias-current receiver (an NMOS diode turned to PMOS gates). |
| `render/` | PNG renders of the sheets; `s16_switch_matrix.pdf` as a vector render. |

## `s16_switch_matrix.sch` in brief

**Source.** `docs/migration/coordinator/S16_SWITCH_MATRIX_MODES.md`, revision 2, on this branch: the coordinator's
draft, rewritten with the owner's decisions of 13 Dec.

**Status.** The circuit is not simulated as a whole. The bus resistors RB0 / RB1 were simulated in modes E / F
(`macros/s16_ctrl/verification/bus_resistors`). Only TO CONFIRM 3 is still marked in red: RB2 / RB3, which g2-slot
checks with its `pad_ref_rb` deck. The owner settled 1, 2, 4 and 5 on 13 Dec.

**Full explanation:** `docs/migration/l1-logic-macros/S16_SWITCH_MATRIX_SHEET.md`. It has:
- every instance with its control, source and destination;
- the decoder's pins, decode and read-back;
- why the bus resistors were 50 kΩ and why they are smaller now;
- the simplifications and the commands.

**How to read it:**

*Left to right:*
- the signal ports and `RB0` / `RB1`;
- the signal trunks;
- **group A**, the west switch column: the signal crossbar;
- the decoder block `XDEC`, with pins on both sides;
- **groups B1 / B2**, the east switch column: the bias voltages and currents;
- the bias trunks and `RB2` / `RB3`;
- the bias, control and read-back ports;
- the truth tables in a text column.

*The three groups:*
- **A, signals** (`ld`, `lx`, `sb`, `bd`): the input-pad outputs `outp` / `outn` go straight or crossed to the
  output-pad inputs `vinp` / `vinn`, or to analog bus 0 / 1. Modes E / F tap the bus with the same `sb` switches.
- **B1, voltages on bus 2:**
  - `vcm` from the replica (`vcm_rb`), the harness (`vbias`), bus 2, or off (pull-down `PDV`);
  - `vref` the same, also from bus 2, with `PDR`;
  - one monitor puts `vcm_rb` or `vref_rb` on bus 2.
- **B2, currents on bus 3,** drawn as a crossbar:
  - the sources: Oguey-Aebischer `i_oa`, bandgap `i_bg`, harness `ibias0` / `ibias1` through the receivers
    `XRX0` / `XRX1`, and an external current from bus 3 through `XEXT` and `XRXE`;
  - the consumers: `s2d_iref`, `d2s_iref`, `irb`;
  - OA or BG can put a reference current on bus 3 (`XIOA`, `XIBG`).

  In the real circuit the selection is by cascode gate; the xgates stand for it.

*Bus resistors:* `RB0` / `RB1` 5 kΩ (closed 13 Dec: stable in E / F), `RB2` / `RB3` 2 kΩ (TO CONFIRM 3); were 50 kΩ.

*Wiring conventions:*
- **Controls.** Every switch is controlled by `x` / `x_b` (xgate `ena` / `ena_b`). The decoder output sits at the
  switch's height, so the control is a straight wire. Pairs of switches with one control share two short taps.
- **Switch direction.** xgate `in` is the source side and `out` the destination. The west xgates are mirrored.
- **Connections.** A dot is a connection; lines crossing without a dot are not.
- **Supplies.** `vdd5` and `vss` run straight down each switch column, through every xgate's supply pins.

**Regenerate and check:**

```
python3 macros/glue/scripts/gen_s16_switch_matrix.py <work_dir>
python3 macros/glue/scripts/check_s16_switch_matrix.py <work_dir>
```

The generator wrote the sheet and both placeholder symbols. Once the owner edits the sheet by hand, his version is
the source: do not rerun the generator over it. Check it by netlist instead.

Results, revision 2:
- 0 "IS MISSING";
- every net named;
- all 41 instances connect as intended;
- `sch_lint`: no short.
