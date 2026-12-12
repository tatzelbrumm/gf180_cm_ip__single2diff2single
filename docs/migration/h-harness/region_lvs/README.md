# Region LVS: slot 16 and its two pads as placed, against the schematic top (task V, row 9; session h-harness)

```
PDK_ROOT=/foss/pdks PDK=gf180mcuD scripts/harness/region_lvs.sh <slot_16.gds> <package pads dir> <workdir>
REGION_LVS_SWAP=s16_an_0_x,s16_an_0_y scripts/harness/region_lvs.sh ...     # negative test
```

## Inputs

The delivered files of `tatzelbrumm/gf180_cm_slot16` `main` @ `914eea3`, as checked out by harness run 12
(`dependencies/slot_16`). md5 values are in `*/inputs_md5.txt`:

| File | md5 |
| --- | --- |
| `final/gds/slot_16.gds` | `05e0f3ab…` |
| input pad `gds.gz` | `b9f5a964…` |
| output pad `gds.gz` | `220df963…` |

## How it works

- **Layout:** `interface_drc_assemble.py` places `slot_16` and both pads where harness runs 11 and 12 put them, in chip
  coordinates, under a top cell `slot16_interface` without ports. Magic extracts it the same way as `view_lvs.sh`.
- **Schematic:** `region_lvs_ref.py` builds the reference from three sources:
  - the project top `netlist/source/gf180_cm_ip__single2diff2single.spice` (instances `XS`, `XP0`, `XP1`);
  - for `slot_16`, l2-slot's slot-level LVS reference `macros/slot_16/netlist/lvs/slot_16.spice`, which is g2-slot's
    sheet with the nets the layout joins. `XS` is connected by port name through that file's join map;
  - for the pads, the package spice.
- **Joins the reference states** (`ref.log`):
  - `vss_3v3` with `vss_5v0`, a slot join taken from the slot's LVS reference;
  - each pad's `VSS` with the slot ground: both sit on the p-substrate, which the extraction sees as one net.
- **Pad supplies:** each pad's `DVDD`, `DVSS` and `VDD` are its own nets here. The pads are not on the ring in this
  region; the harness pad-frame LVS checks the ring.
- **Comparison:** netgen with the PDK setup. The output pad's `gf180_cm_io__asig_out_gutted` is flattened on both
  sides (`lvs.tcl`), because as a subcell its internal nets carry different names.
- **Verdict:** `lvs_verdict.py` passes only with "Circuits match uniquely" and no property error. The one exception
  is an exact `d_sab` / `s_sab` exchange on `_dss` devices, and only when the orientation check passes (see the
  script's header).

## Results

| Run | Result |
| --- | --- |
| `delivered_914eea3/` | **PASS**: Circuits match uniquely. 3 instances, 49 = 49 nets at the top; every subcell matches, `slot_16` with 26 = 26 devices at its own level. Property reports: 3 exact `d_sab` / `s_sab` exchanges, with all 40 `_dss` devices oriented as in the reference. 115 s. Extracted netlist: `slot16_interface.ext.spice.xz` |
| `negative_swap_x_y/` | **FAIL** as intended: `s16_an_0_x` and `s16_an_0_y` swapped on the input pad in the reference; netgen reports the two nets crossed between `slot_16` and `gf180mcu_IOPadSingle2Diff` |
| `first_try_without_substrate_join/` | the first attempt, before the substrate join and the flattening: the pads' `VSS` and the slot ground formed one net (`VSUBS`), and the output-pad subcell gave `s_sab` / `d_sab` exchanges |

`slot_16`'s layout-only pins have no device (`dig_in[7..23]`, `clk`, `reset`, `vbias`, `ibias0/1`: the wrapper's
labels). netgen lists them as "no matching pin", and the `slot_16` level reports "match uniquely with port errors"
for them.
