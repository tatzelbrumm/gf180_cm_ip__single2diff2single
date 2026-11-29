# scripts/pad_gut: digital pads of `gf180mcu_ocd_io` with the logic removed

`gut_pad.py` takes a digital pad cell of the pad library `gf180mcu_ocd_io` (PDK `gf180mcuD`) and writes a copy that
keeps the pad frame and the ESD devices and has no logic. It was written on 2026-11-29 for the two placeholder pads of
slot 16 (`custom_pads/gf180_cm_io` on the branch `custom_padframe` of `tatzelbrumm/gf180mcu_ocd_chipalooza`), which
are still complete digital pads. The model is the IHP version of this project
(`tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single`, branch `claude/c3-s2d-pad-layout`), where the custom pads keep
IHP's clamp transistors and diodes and replace everything else.

| Result (in `layout/klayout/custom_pads/`) | Made from | Kept output transistor block |
| --- | --- | --- |
| `gf180_cm_io__asig_in.gds.gz` | `gf180mcu_ocd_io__in_c` | `comp018green_out_paddrv_16T`: 8 NMOS fingers of 38 um, 12 PMOS fingers of 40 um |
| `gf180_cm_io__asig_out.gds.gz` | `gf180mcu_ocd_io__bi_24t` | `comp018green_out_paddrv_24T`: 8 NMOS fingers of 37 um, 12 PMOS fingers of 60 um |

## What stays and what goes

| Stays | Why |
| --- | --- |
| `5LM_METAL_RAIL_PAD_60` (rails on Metal3 to Metal5, bond pad) | pad frame, abutment |
| `comp018green_out_paddrv_16T` / `_24T` | the output transistors (`nfet_06v0_dss`, `pfet_06v0_dss`, drain silicide block, guard rings, metal stacks): driver and primary ESD protection in one |
| `comp018green_esd_cdm` | 4 poly resistors from the pad to the protected node, and the small diodes from that node to both rails |
| base cell wiring on the pad net and on the supplies of the two blocks; the two VSS straps along the cell edges | connections of the kept blocks |

| Goes | What it was |
| --- | --- |
| 4 x `comp018green_out_predrv` | pre-drivers of the output transistors |
| `comp018green_out_sigbuf_a`, 3 x `comp018green_out_sigbuf_oe`, `comp018green_sigbuf_1` (each with `lvlshift_up`) | level shifters and buffers of the output path |
| `comp018green_inpath_cms_smt` | input receiver, its driver, pull-up and pull-down |
| 6 x `lv_inv`, 4 x `lv_nand`, `tie_poly_res` / `tie_poly_res2` | control gates, tie cell |
| base cell: 12 MOS capacitors (8 in a row at the core edge, 4 next to the resistor block), 8 small diodes, all wiring of the above | supply decoupling and antenna diodes of the logic |
| pad cell: the digital pin stubs and labels (`A CS IE OE PD PU SL Y`, as far as present) | pins of the removed logic |

The rule is stated in the head of `gut_pad.py`: the base cell's nets are extracted (connectivity only) and each net is
kept, removed or clipped according to whether it touches kept sub-cells, removed sub-cells, or both.

## What is left open in the gutted cells

17 nets end as Metal2 stubs, labelled in the base cell (`*_base`), positions in the `*.gut_report.json` files:

- `ng0` .. `ng7`: gates of the 8 NMOS fingers. `pg0` .. `pg7`: gate groups of the 12 PMOS fingers. The stubs end 2 um
  above the transistor block.
- `ana`: the protected node behind the four resistors.

**With open gates the cells are neither functional nor protective.** Each gate must be driven or tied off (in the IHP
pads: the output stage's gates by the class-AB driver, the input pad's through a resistor to its rail).

Free area in each base cell after gutting: x 2.6 to 72.7 um, y 149.4 to 287.6 um (base cell coordinates), about
7500 um2 with the resistor-and-diode block standing in it. Metal3 to Metal5 above it are the supply rails.

## Checks (2026-11-29)

| Check | Result |
| --- | --- |
| contacts of the kept blocks, net by net, before and after (`check_named_contacts` in the report) | identical: `asig_in` DVDD 9883, DVSS 7370, PAD 854, VSS 532; `asig_out` DVDD 7461, DVSS 6335, PAD 1094, VSS 1156 |
| KLayout DRC, PDK deck `gf180mcu.drc`, variant `gf180mcuD`, on each gutted pad | 2 violations each: `PL.8` (the original pads have the same one) and `DCF.1a`. Both are die coverage rules. No other rule fires |

Not done: LVS (the PDK's KLayout LVS deck passes no pad cell, see `docs/PAD_STRUCTURES.md` section 14), Magic views,
and the views the harness needs (`mag`, `lef`, `spice`, `verilog`). The harness fork still has the ungutted
placeholders; nothing was pushed there.

## Run

```
python3 -I scripts/pad_gut/gut_pad.py $PDK_ROOT/gf180mcuD/libs.ref/gf180mcu_ocd_io/gds/gf180mcu_ocd_io.gds \
    gf180mcu_ocd_io__in_c GF_NI_IN_C_BASE gf180_cm_io__asig_in asig_in.gds asig_in.json
python3 -I scripts/pad_gut/gut_pad.py $PDK_ROOT/gf180mcuD/libs.ref/gf180mcu_ocd_io/gds/gf180mcu_ocd_io.gds \
    gf180mcu_ocd_io__bi_24t GF_NI_BI_24T_BASE gf180_cm_io__asig_out asig_out.gds asig_out.json
```

Needs the Python module `klayout` (0.30.12 used). PDK: open_pdks `e7a6777`, `gf180mcu_ocd_io` `6e0e354`.
