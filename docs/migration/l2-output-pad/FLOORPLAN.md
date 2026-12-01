# Output pad floorplan on the wide pad (session l2-output-pad)

Repository `tatzelbrumm/gf180_cm_ip__single2diff2single`, branch `claude/l2-output-pad`. Updated 2026-12-01 22:50 UTC.

**Base:** `macros/gf180_cm_io/layout/gf180_cm_io__asig_out_w4_4.gds.gz` (155 x 350 um, pad-local x -40 .. 115), room map
`macros/gf180_cm_io/docs/ROOM_AND_LAYERS.md` section 8, as decided by the coordinator at 22:20 UTC (COMMON_RULES "Wide
pads"). The whole amplifier is in the pad; the pin list is that of the task file (`vinp vinn vref iref en_3v3
en_3v3_b`, at the harness view's positions x 20.19, 25.19, 30.19, 35.19, 40.19, 45.19 on the core edge). The earlier
assumption A1 (split at the fold nodes, `d2s_frontend` in the slot; history in git, `69a617e`) is **dropped**; its
split netlists stay in `macros/gf180mcu_IOPadDiff2Single/netlist/split/` only as a record (they reproduce the source
netlist: `docs/migration/l2-output-pad/results/sim_split_vs_source_tt.txt`).

## 1. Zones

| zone | x | y | usable for devices | holds |
| --- | --- | --- | --- | --- |
| EL | -39.0 .. -2.0 | 66 .. 348 | 37 x 282 um | signal chain: units, fold sinks, fold cascodes, mirror, mirror cascodes |
| D0-D3 | as section 1 of the room map | 209.75 .. 346.75 | about 7960 um2 (D0 cut on Metal2 by the PAD strap x 36.5-38.5) | output-stage control next to the gate stubs: class-AB, disable switches, Miller capacitors, 2 kOhm stages |
| EH | 77.0 .. 114.0 | 66 .. 348 | 37 x 282 um | bias tree, enable (level shift, pull-down), small NMOS |

Device margin used: 1 um from the cell edges x -40 / 115 (the neighbours are rails-only fill10 copies) and 2 um from
the pad's VSS tap ring (x 0-0.5, 74.5-75), so `pmos_unit_array4` (36.42 um) fits EL without a variant.

## 2. Area [V: outlines from the primitives' JSON on `migration` 017469b; estimates marked]

| zone | block | cell | W x H (um, as placed) | area (um2) |
|---|---|---|---|---:|
| EL | 4 units: PMOS pairs + tails, `deg_r4_ab` in the channel | `pmos_unit_array4` | 36.42 x 117.28 | 4271 |
| EL | fold sinks SX / SY (rotated 90) | `nsink_d2s_pad` | 27.83 x 59.38 | 1653 |
| EL | fold cascodes CX / CY, 2 rows | `d2s_ncasc2` (this session, l1 generator) | 31.90 x 30.38 | 969 |
| EL | PMOS mirror PL / PR | `pmos_d2s_loads` | 34.28 x 22.88 | 784 |
| EL | mirror cascodes PCL / PCR | `pmos_d2s_load_cascodes` | 20.34 x 20.62 | 419 |
| D | class-AB NMOS NCL FNL NCA ABN RN2 | `nab_d2s_pad` | 25.46 x 23.18 | 590 |
| D | class-AB PMOS FPL ABP RP2 (own n-wells) | `pmos_d2s_classab_tubs` | 16.26 x 12.26 | 199 |
| D | PMOS switches XIEP XSA XSABP, diode XBPC | `pmos_d2s_switches` | 17.56 x 8.22 | 144 |
| D | Miller capacitors CMA, CMB 20 x 20 | 2 x `d2s_cm*` (moscap, as `capm_pair`) | 2 x 26.44 x 26.37 | 1394 |
| D | 2 kOhm resistors and their diodes | `d2s_rsa`, `d2s_rsb`, `d2s_dio` | | 175 |
| EH | bias tree NMOS NI NBP NABP NBPC BN (rotated 90) | `nmirror_tree_pad` | 24.68 x 60.88 | 1503 |
| EH | small NMOS TGN TDN SABN IEN BNC DC1-3 PDE1/2 (rotated 90) | `nmisc_d2s_pad` | 26.33 x 60.30 | 1588 |
| EH | bias tree PMOS BP PBN PBNC | `pmos_d2s_bias_tails` | 26.48 x 22.52 | 596 |
| EH | bias tree PMOS PABN 40/4, PCN2 8/4 | tail row (this session) | estimate | 500 |
| EH | level shift en_3v3 -> en_hv, SB | glue `std_inv_2` + 4-transistor latch (this session) | estimate | 300 |
| | **total** | | | **about 15100** |

EL: 8100 um2, column height 250.5 of 282 um. D: 2500 of about 7960 um2. EH: 4500 um2, column height about 180 of 282 um.
**It fits**, with room for routing channels and for the stretto merges.

## 3. Nets between the zones

- EL -> D (across the pad's VSS tap ring on Metal2): `a` (PCR drain), `b` (CY drain), `l1` (CX drain), `l2` (mirror gate).
- EH -> EL across the pad (gate lines, no DC current): `vbp`, `vbn`, `vbnc`, `vbpc`; EH -> D: `vabp`, `vabn` (10 uA
  stack currents), `vcn2`, `en_hv`, `en_b`.
- D -> EL: `vfb` (the resistor block's `ana`, through the left lane D2).
- Pins on the core edge -> EL (`vinp`, `vinn`, `vref`) and -> EH (`iref`, `en_3v3`).

## 4. Level shifter (layout decision, to be back-annotated)

The source netlist has an ideal level shifter `ls_ideal`. The glue library's `level_shift_5v` uses Metal3, which is the
supply rail layer over the whole wide pad, so it cannot be placed. Used instead: the glue's `std_inv_2` (3.3 V, on the
pad's `VDD` / `VSS`) makes the complement of `en_3v3`, and a cross-coupled latch on the ring (NMOS W 2 / L 0.7 on
`en_3v3` and its complement, PMOS W 1 / L 2 cross-coupled) makes `en_hv`. Disabled when `en_3v3` is low or floating
(pull-down PDE1 / PDE2 kept), with `VDD` (always on) up.
