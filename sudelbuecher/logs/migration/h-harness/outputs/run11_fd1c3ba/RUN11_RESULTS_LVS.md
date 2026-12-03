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
| 8 | `drc-final` asks KLayout for top cell `${PROJECT}` = `gf180mcu_ocd_chipalooza_final`, but the fill step (`scripts/run_gen_filled_final_gds.sh`, `fill_all.rb`) keeps the top cell `gf180mcu_ocd_chipalooza` | `validate/run_klayout_drc_final.sh` (the klayout line: `-rd topcell=${PROJECT}`; `PROJECT` defaults to `gf180mcu_ocd_chipalooza_final`) | KLayout stops after 5 s ("Cell name gf180mcu_ocd_chipalooza_final not found in input layout"), the script still exits 0 |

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

## lvs-padframe (option A, "fork LVS fixes, scratch only"): `comp_gf180mcu_padframe.A.out.xz`, `lvs-padframe.log`

extract-padframe rc 0, 868 s; lvs-padframe rc 0, 13 s: **Netlists do not match**, 244 devices / 284 nets (layout) vs
187 / 250 (reference): the padframe level of lvs-top again. Our two pads exist on the layout side only (defect 6),
`gf180mcu_ocd_Split200` x 2 on the reference side only (defect 7); the PDK pad cells' `DVDD_uq*` / `DVSS_uq*` pins find
no partner while netgen flattens their subcells (`GF_NI_DVSS_BASE`, `comp018green_esd_clamp_v5p0_DVSS`, ...), consistent
with the PDK netlist standing in for Tim's missing custom one (defect 1).

## drc-final: "scratch only, top-cell name corrected" (RUN11_CHANGES item 9), running since 17:22 UTC (about 4.5 h)
