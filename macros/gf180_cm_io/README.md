# macros/gf180_cm_io: the gutted pads as schematic devices

The two custom pads of slot 16, `gf180_cm_io__asig_in` (made from `gf180mcu_ocd_io__in_c`) and `gf180_cm_io__asig_out`
(made from `gf180mcu_ocd_io__bi_24t`), with their logic removed by `scripts/pad_gut/gut_pad.py`
(`layout/klayout/custom_pads/`). What is left in each: the output transistor block (`nfet_06v0_dss`,
`pfet_06v0_dss`), the resistor-and-diode block, the pad frame. This folder makes them usable in schematics and
checkable against them. Session `g1-pad-devices` of the gf180mcuD migration, 2026-12-01.

## Files

| File | What |
| --- | --- |
| `netlist/schematic/<cell>.spice` | reference subcircuit: one line per gate finger, sizes from the PDK pad netlist, as/ad/ps/pd from the drawn geometry |
| `schematic/xschem/<cell>.sch`, `.sym` | device-level sheet (label draft) and symbol; symbol pin order = `.subckt` port order |
| `testbenches/spice/tb_op_gutted_pads.spice` | operating point with gates tied off and 100 uA into each replica (loads the PDK models) |
| `scripts/make_pad_views.py` | writes the three views above from one device table |
| `scripts/check_sch.py` | round trip `.sch` -> netlist -> compare with the `.spice`, without xschem |
| `scripts/kl_extract_pad.py` | device extraction of a pad GDS with the KLayout Python module (hand-written recogniser, not the PDK deck) |
| `scripts/compare_kl_extraction.py` | reference `.spice` against that extraction, device by device |
| `verification/lvs/*.kl_python.txt` | results of that comparison (interim, before Magic/netgen ran; not acceptance) |
| `layout/gf180_cm_io__asig_in.gds.gz`, `layout/gf180_cm_io__asig_out.gds.gz` | delivered pad layouts: the gutted pads with the stub labels moved to the pad's top cell and the cells left over from gutting removed; the output pad with the replica block (item 3) |
| `scripts/make_pad_layouts.py` | builds those two files from `layout/klayout/custom_pads/*.gds.gz` (and the PCell `esd_outdrv`) |
| `scripts/lvs_magic.sh`, `scripts/netgen_setup_pads.tcl` | Magic + netgen LVS of a pad (item 2); differences from `sak-lvs.sh` in the script head; `NOTOPPORTS=0` runs the plain extraction of the harness |
| `scripts/rail_groups.py` | which supply bands of a pad are one net (the rail straps of `make_pad_layouts.py` step 4 join them; `docs/ROOM_AND_LAYERS.md` section 7) |
| `verification/lvs/<cell>.plain.magic.lvs/`, `verification/variants/cdm_right/<cell>_cdmr.plain.magic.lvs/` | LVS with plain extraction (no `notopports`): one port per supply |
| `verification/lvs/<cell>[.sch].magic.lvs/` | netgen reports (`*.lvs.out`), extracted netlists (`*.ext.spc`); `.sch` = against the xschem netlist of the sheet |
| `netlist/schematic/<cell>_magic.spice` | xschem netlists of the sheets (template recipe `magic-lvs-netlist`) |
| `verification/drc/<cell>.klayout.lyrdb`, `scripts/drc_summary.py` | KLayout DRC, PDK deck `gf180mcu.drc`, variant `gf180mcuD`, deep |
| `harness/gf180_cm_io/{gds,mag,lef,spice,verilog}`, `harness/README.md` | item 5: views of the two pads in the form of the harness fork's `custom_pads/gf180_cm_io`, with their checks |
| `layout/variants/cdm_right/<cell>_cdmr.gds.gz`, `scripts/move_cdm.py`, `scripts/rename_variant_cells.py`, `verification/variants/cdm_right/`, `docs/variants/cdm_right/` | variant (not the default): the resistor-and-diode block moved 19.6 um to the right, PAD strap rerouted; frees one 37.25 x 137 um device rectangle; the cells that differ from the default pad (top and base cell) carry the suffix `_cdmr`, so both forms can share one GDS; `docs/ROOM_AND_LAYERS.md` section 6 |
| `layout/<pad>_w4_4.gds.gz`, `verification/wide/`, `docs/wide/` | wide pads (`make_pad_layouts.py --wide 4`: 4 rails-only fill10 stripes on each side, 155 x 350 um, abutment -40 0 115 350), checks, room map; `docs/ROOM_AND_LAYERS.md` section 8 |
| `scripts/make_harness_views.py`, `scripts/xor_gds.py` | writes the harness views; flat XOR of two GDS (round-trip check; optional fourth argument: top cell name in the second file) |
| `docs/ROOM_AND_LAYERS.md`, `docs/free_zone_*.{md,json,png}` | item 4: free zone per layer, Metal3 rails and tap windows, core-side pin edge, the 17 stubs |
| `scripts/free_zone.py` | writes the `docs/free_zone_*` files from a pad GDS and its gut report |

Cells:

| Cell | Layout it describes | Block |
| --- | --- | --- |
| `gf180_cm_io__asig_in` | `layout/klayout/custom_pads/gf180_cm_io__asig_in.gds.gz` | `comp018green_out_paddrv_16T` |
| `gf180_cm_io__asig_out_norep` | `layout/klayout/custom_pads/gf180_cm_io__asig_out.gds.gz` (cell `gf180_cm_io__asig_out`, before replica legs) | `comp018green_out_paddrv_24T` |
| `gf180_cm_io__asig_out` | `layout/gf180_cm_io__asig_out.gds.gz` of this folder: the output pad with replica legs (item 3) | `esd_outdrv` 24T, NMOS leg 1 and PMOS leg 2 replicas, static cell `gf180_cm_io__asig_out_outdrv_24T_n1_p2_diode` at the PDK block's placement (3.98, 7.325) in the base cell |

## Ports

`PAD ana <gate stubs> DVDD DVSS VDD VSS`

- `PAD`: the bond pad net (drains of the output fingers, one end of the four resistors).
- `ana`: the protected node behind the four `ppolyf_u` resistors (2.5 x 2.8 um each, in parallel, about 110 Ohm),
  with 2 x `diode_nd2ps_06v0` (20 x 1 um) to DVSS and 2 x `diode_pd2nw_06v0` (20 x 1 um) to DVDD.
  The library's own label on that node is `IP_IN`.
- `DVDD`, `DVSS`: the 5 V pad ring. NMOS sources and bulks on DVSS (substrate), PMOS sources and n-wells on DVDD,
  resistor bodies on the n-well (DVDD).
- `VDD`, `VSS`: the 3.3 V core rails that run across the cell. No device of the cell is on them. VSS taps the
  substrate (the two VSS straps along the cell edges), so any extraction joins VSS to DVSS through the substrate.

## Gate stubs: which fingers each one controls

A leg is two fingers around one drain on PAD; legs are numbered from the left, NMOS 0..3, PMOS 0..5. Finger x is
the left edge of the gate in pad coordinates (from `scripts/kl_extract_pad.py`).

| Stub | Fingers | Width (`asig_in`, 16T) | Width (`asig_out`, 24T) | Leg | Finger x, 16T / 24T (um) |
| --- | --- | --- | --- | --- | --- |
| `ng0` | 1 NMOS | 38 um, L 1.15 | 37 um, L 0.8 | N0 | 14.52 / 15.88 |
| `ng1` | 1 NMOS | 38 | 37 | N0 | 23.89 / 24.90 |
| `ng2` | 1 NMOS | 38 | 37 | N1 | 26.26 / 26.92 |
| `ng3` | 1 NMOS | 38 | 37 | N1 | 35.63 / 35.94 |
| `ng4` | 1 NMOS | 38 | 37 | N2 | 38.00 / 37.96 |
| `ng5` | 1 NMOS | 38 | 37 | N2 | 47.37 / 46.98 |
| `ng6` | 1 NMOS | 38 | 37 | N3 | 49.74 / 49.00 |
| `ng7` | 1 NMOS | 38 | 37 | N3 | 59.11 / 58.02 |
| `pg0` | 2 PMOS | 2 x 40 = 80 um, L 0.7 | 2 x 60 = 120 um, L 0.7 | P0 | 11.60, 18.52 (both) |
| `pg1` | 1 PMOS | 40 | 60 | P1 | 20.44 |
| `pg2` | 1 PMOS | 40 | 60 | P1 | 27.36 |
| `pg3` | 2 PMOS | 80 | 120 | P2 | 29.28, 36.20 |
| `pg4` | 2 PMOS | 80 | 120 | P3 | 38.12, 45.04 |
| `pg5` | 1 PMOS | 40 | 60 | P4 | 46.96 |
| `pg6` | 1 PMOS | 40 | 60 | P4 | 53.88 |
| `pg7` | 2 PMOS | 80 | 120 | P5 | 55.80, 62.72 |
| total | 8 + 12 | NMOS 304, PMOS 480 | NMOS 296, PMOS 720 | | |

No gate stub is shared between two legs: `pg0`, `pg3`, `pg4`, `pg7` are both fingers of one leg each, and `pg1`+`pg2`,
`pg5`+`pg6` are the two single-finger stubs of one leg each. This matches the PDK netlist: each of the four
`drive_select` / `drive_select_24` instances drives two NMOS fingers on gates of their own, one PMOS of two fingers
(`W=80u nf=1` resp. `W=120u nf=2`) and one PMOS of one finger.

## Replica legs (`gf180_cm_io__asig_out`)

NMOS leg 1 (the fingers of `ng2`, `ng3`) and PMOS leg 2 (the fingers of `pg3`) are replicas: drain off PAD and joined
to their own gates on Metal1 (`esd_outdrv`, `n_replica=1`, `p_replica=2`, `diode` on). The stubs are relabelled:
`ng2` and `ng3` -> `nrep` (both stubs carry the same node), `pg3` -> `prep`. The output stage is then 6 NMOS fingers
(222 um) on `ng0 ng1 ng4 ng5 ng6 ng7` and 10 PMOS fingers (600 um) on `pg0 pg1 pg2 pg4 pg5 pg6 pg7`; the replicas are
74 um and 120 um, ratios 3 : 1 and 5 : 1. Side effect: each replica's Metal1 drain plate lies under the pad's Metal2,
so the replica node sees PAD through that overlap capacitance.

## Checks

| Check | Command | Result |
| --- | --- | --- |
| sheets against reference netlists | `python3 -I scripts/check_sch.py schematic/xschem/<cell>.sch schematic/xschem/<cell>.sym netlist/schematic/<cell>.spice` | identical for all three; a planted label error is reported |
| reference netlists against the gutted GDS (KLayout Python) | `python3 -I scripts/compare_kl_extraction.py <gds.gz> <top> netlist/schematic/<cell>.spice` | match, 28 of 28 devices, for `asig_in` and `asig_out_norep` (`verification/lvs/*.kl_python.txt`) |
| models load, replicas bias | `cd testbenches/spice && ngspice -b tb_op_gutted_pads.spice` | V_GS(nrep) 0.842 V, V_SG(prep) 1.048 V at 100 uA, typical, 27 C |
| Magic + netgen LVS, layout vs reference netlist | `scripts/lvs_magic.sh layout/<cell>.gds.gz <cell> netlist/schematic/<cell>.spice <cell> verification/lvs/<cell>.magic.lvs` | "Circuits match uniquely", no property errors, for `asig_in`, `asig_out` (replicas) and `asig_out_norep` (plain gutted output pad, layout made by `make_pad_layouts.py` without replica arguments); 20 FET fingers, 4 resistors, 4 diodes each |
| the same against the xschem netlists of the sheets | `... netlist/schematic/<cell>_magic.spice ... verification/lvs/<cell>.sch.magic.lvs` | match for all three |
| negative test | replica layout against `asig_out_norep.spice` | mismatch, as it must |
| xschem netlist vs reference netlist | xschem batch netlisting (template recipe), then device-by-device | identical except that xschem omits `m=1` on the resistors and diodes |
| KLayout DRC, PDK deck | `klayout -b -r $PDK_ROOT/gf180mcuD/libs.tech/klayout/tech/drc/gf180mcu.drc -rd input=<cell>.gds -rd topcell=<cell> -rd report=<cell>.klayout.lyrdb -rd variant=gf180mcuD -rd run_mode=deep` | `PL.8` 1 and `DCF.1a` 1 on both pads, the die coverage rules; the unmodified gutted output pad shows the same two; no other rule |

The first `check_sch.py` and `compare_kl_extraction.py` results were made while Magic, netgen and xschem could not start
in this container (no `libtcl8.6`; fixed by `scripts/env/repair_setup.sh`). They are kept as cross-checks; the
acceptance results are the Magic/netgen and xschem rows above.
