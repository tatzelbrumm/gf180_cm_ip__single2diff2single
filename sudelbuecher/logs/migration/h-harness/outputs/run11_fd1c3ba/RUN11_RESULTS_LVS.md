# Run 11 LVS (extract-top rc 0, 1717 s, with the locking workaround; every LVS result depends on RUN11_CHANGES items 5 to 7/8)

## Tim's fd1c3ba LVS defects (for the owner to pass to Tim; we do not contact Tim)

| # | Defect | File, line | Effect |
| --- | --- | --- | --- |
| 1 | reference netlist `netlist/schematic/gf180mcu_ocd_io.spice` ("custom version" of the foundry I/O netlist) is read but not in the repository (no commit has it; the line dates from `b8d5ede`) | `validate/run_lvs_ocd_chipalooza.sh:23`, `validate/run_lvs_padframe.sh:23`, `validate/run_lvs_chipalooza_frame.sh` | netgen stops at the read |
| 2 | SRAM read from `libs.ref/gf180mcu_ocd_ip_sram/cdl/...cdl`, which the PDK (open_pdks `e7a6777`) does not have; Tim's own frame script reads `spice/` | `validate/run_lvs_ocd_chipalooza.sh` (line after "SRAM read from CDL"); cf. `validate/run_lvs_chipalooza_frame.sh:31` | netgen stops at the read |
| 3 | padframe verilog (from `scripts/gf180mcu_padframe_template.v`) uses the IHP pad pin names `iovdd iovss vdd vss`; the GF cells have `DVDD DVSS VDD VSS` (PDK `gf180mcu_ocd_io.spice:592`) | `verilog/gl/gf180mcu_padframe.v` (89 x `iovdd`) | 448 "pin ... not in the cell definition" errors (4 cor, 38 asig_5p0, 12 bi_24t, 7 vdd, 7 vss, 3 dvdd, 6 dvss, 3 in_c instances) |
| 4 | `flatten class ... gf180mcu_SecondaryProtection`: an IHP cell that the GF layout does not have | `validate/run_lvs_ocd_chipalooza.sh` (netgen.tcl line 52), `validate/run_lvs_padframe.sh:37-38` | netgen aborts ("No such cell"), no comparison |
| 5 | the scripts end with `exit 0` | both LVS scripts | `make lvs-top` returns rc 0 although netgen failed (3 times in this run) |
| 6 | custom pads in the generated padframe verilog: the core-signal placeholders `PAD_16_0_SIGNALS` / `PAD_16_1_SIGNALS` are left unexpanded, and `.PAD(...)` is shifted by one (`pad_s16_an_0` gets `s15_an_1`, `pad_s16_an_1` gets `s16_an_0`) | `verilog/gl/gf180mcu_padframe.v:1024-1043`, from `scripts/parse_config.py` | netgen ignores the placeholders; the reference has no usable instance of either custom pad (netgen: "Flattening unmatched subcell gf180mcu_IOPadSingle2Diff in circuit gf180mcu_padframe (0)" = layout side only) |
| 7 | `gf180mcu_ocd_Split200 splitter[1:0]` (IHP) in the padframe verilog; no such cell in GF | `verilog/gl/gf180mcu_padframe.v:180` | 2 reference-only placeholder instances |

## Option A ("fork LVS fixes, scratch only"): `comp_gf180mcu_ocd_chipalooza.A.out`, `lvs-top.A.log`

Final result: **Netlists do not match.** Top level `gf180mcu_ocd_chipalooza`: layout 720 devices / 1892 nets, reference
663 / 1987. Black boxes: `constant_block`, `gf180mcu_ocd_io__fill5` (reference), the SRAM (layout).

| Cell | Result | Cause group |
| --- | --- | --- |
| `housekeeping_top` | match, 5020 = 5020 devices, 4872 = 4872 nets | Tim's |
| `gf180mcu_ocd_ip__biasgen` | do not match: 97 = 97 devices, 79 vs 80 nets | Tim's IP |
| `slot16_wrapper` and the other slot wrappers | device classes equivalent; slot contents abstract (LEFview) by design, so `slot_16` itself is not compared | frame (by design) |
| `chipalooza_frame` | 391 / 1691 vs 410 / 1728: `fillcap_4` merges (43 -> 1 vs 43 -> 19), one `r` only in the reference | Tim's frame |
| `gf180mcu_padframe` | 244 / 284 vs 187 / 250: the layout has our two pads (extracted as subcells, flattened as unmatched: `nfet/pfet_06v0_dss`, `ppolyf_u_1k_6p0`, `diode_pd2nw_06v0`, `cap_nmos_06v0_b`, extra `nfet/pfet_06v0`, `ppolyf_u`), the reference has none of them (defect 6); `gf180mcu_ocd_Split200` x 2 reference only (defect 7) | **our pads (not comparable: no reference instance)**; PDK frame (Split200) |
| `gf180mcu_ocd_chipalooza` | the padframe and frame differences above | — |

Our pads: **not comparable** in this flow. Also noted: the extracted pad subcircuits have ports `DVSS VDD VSS pad ...`
without `DVDD` (`netlist/layout/gf180mcu_ocd_chipalooza.spice:1611, 1730`) [O, not investigated].

## Option A+ ("fork LVS fixes + pad spice, scratch only"): `comp_gf180mcu_ocd_chipalooza.Aplus.out`, `lvs-top.Aplus.log`

Same result and the same counts at every level as A (top 720 / 1892 vs 663 / 1987, padframe 244 / 284 vs 187 / 250):
reading the pads' spice adds definitions that no reference instance uses (defect 6). **Not comparable either.**

## The missing DVDD port of our extracted pads (coordinator's question, 30 min time box)

1. Ports. Extracted chip netlist (`netlist/layout/gf180mcu_ocd_chipalooza.spice`): `gf180mcu_ocd_io__asig_5p0 DVSS DVDD
   ASIG5V VDD VSS` (line 320); ours `gf180mcu_IOPadSingle2Diff DVSS VDD VSS pad outn outp vref vbp vcm x y` (1611),
   `gf180mcu_IOPadDiff2Single DVSS VDD VSS pad en_hvd vfb vabp a vcn2 b vabn` (1730): no DVDD. Inside them the PMOS
   n-wells and the output PMOS sources sit on the net named `VSS` (input pad: 60 of 76 PMOS bulks), i.e. in this
   extraction DVDD and VSS are one net.
2. Chip top. Every pad rail, ours and the PDK pads' alike, is extracted as `VSUBS` at the padframe level (e.g. line 1935
   `Xpad_s15_an_1 VSUBS VSUBS s15_an[1] VSUBS VSUBS`), so names cannot separate the rails there. Geometry instead
   (`rail_abutment_probe.txt`, final chip GDS): every rail label of both pads (DVDD 12, DVSS 10, VDD 2, VSS 2) sits on
   Metal5 that is one polygon with the Metal5 just outside both pad edges (pad-local x -1 and 76), i.e. continuous into
   the neighbouring cells; and DVDD, DVSS, VDD, VSS are four separate Metal5 polygons. **DVDD is not floating and not
   merged with a neighbour or VSS in the layout.**
3. Where the merge comes from: the flattened views `magic/custom_io/<pad>.mag` that the harness's `setup_custom.sh`
   writes (flatten + `lef read` + `readspice`). Extracted on their own they already lack DVDD (`dvdd_probe/flat_*.spice`),
   while the hierarchical view GDS of the same pad extracts with all four (`... VDD VSS DVSS DVDD`, view LVS). The
   flattened views carry the LEF pins as labels; some are 72 um wide Metal5 strips (e.g. `VSS` at y 321.265..321.695,
   x 0..72.085, from our LEF), which can attach a rail name to the wrong net [I: the exact label not isolated in the time
   box]. Not a layout fault; it affects only extraction / LVS in this flow.
4. Bond pads: the extracted pad nets are `s16_an[0]` at `pad_s16_an_0` and `s16_an[1]` at `pad_s16_an_1` (lines 2536,
   2567): the layout is right; only the reference verilog's `.PAD()` is shifted (defect 6).
