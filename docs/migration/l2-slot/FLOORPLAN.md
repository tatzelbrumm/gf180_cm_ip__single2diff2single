# Slot 16 floorplan (session l2-slot)

Repository `tatzelbrumm/gf180_cm_ip__single2diff2single`, branch `claude/l2-slot`. State 2026-12-01 23:25 UTC.
Coordinates in um. Slot frame: `slot_16` of `tatzelbrumm/gf180_cm_slot16` @ `0033b25`, 1274.27 x 412.71; the art box
of `papst_text` is (232.0, 187.7) to (687.25, 225.05), 455.25 x 37.35 = 17004 um2.

## 1. Fit (measured from the primitives' outlines, `scripts/l2_slot/prims.py pins`)

All slot cells that were meant for the box (OA core 6372, bandgap with `bg_res` and `pnp8` 6591, switches and start-up
1475, replica cores 2794 um2) sum to **17232 um2 against 17004 um2**: they do not fit, even before routing. Split
(coordinator, 18:08, from `g2-slot`'s proposal; `g2-slot` DEVICES.md v4 @ `cd9e1fb`): the bandgap group moves out.

## 2. Under the art: block `s16_core` (built, `macros/s16_core/layout/klayout/s16_core.gds`)

16 cells, **10473 um2 = 61.6 % of the box**, routed; KLayout DRC (PDK deck, 743 rules) 0, KLayout LVS match against
g2-slot v4 (`docs/migration/l2-slot/SUMMARY.md` for the commands and outputs).

| Inst | Cell | Origin in the box | Size | Area |
| --- | --- | --- | --- | --- |
| R1 | `nmirror_rb_slot` (NI, NBP, SF) | 1.00, 0.60 | 79.78 x 8.63 | 689 |
| R2 | `nmirror_bd_slot` (BD, BM) | 83.00, 0.60 | 71.02 x 8.03 | 570 |
| R5 | `pmos_rb_tails` (BP, BT, PBNC) | 1.00, 14.20 | 23.48 x 22.52 | 529 |
| R6 | `pmos_rb_tubs` (BA, BB) | 27.00, 22.40 | 13.88 x 14.26 | 198 |
| R3 | `nfold_rb_slot` (F, BNC) | 43.50, 19.40 | 36.94 x 17.43 | 644 |
| R7 | `capb_cb` (CB) | 83.00, 19.00 | 18.44 x 17.77 | 328 |
| R4 | `nsw_rb_slot` (TGN, TDN, SPD x 2) | 104.00, 22.00 | 11.16 x 10.23 | 114 |
| R8 | `l2s_tgp` (TGP) | 118.00, 24.00 | 6.22 x 5.94 | 37 |
| A | `pmos_oa_mirror` (P0, P2, P8, PO0..2) | 157.72, 0.40 | 126.78 x 29.00 | 3677 |
| M | `l2s_su_oa` (MS1A, MS1B) | 160.00, 30.40 | 107.30 x 6.72 | 721 |
| B | `oa_triode_slot` (MCS, MCL) | 290.00, 0.60 | 113.62 x 7.53 | 856 |
| G | `l2s_tsn` (TSN) | 406.00, 0.60 | 5.64 x 7.53 | 42 |
| C | `oa_npair_slot` (M10, M11) | 290.00, 10.40 | 93.38 x 12.43 | 1161 |
| D | `oa_nsmall_slot` (MC10, MS2, MS3, SKS) | 386.00, 10.40 | 14.58 x 19.23 | 280 |
| E | `pmos_oa_cascodes` (P0C, P2C, P8C, POC0..2) | 290.00, 27.20 | 41.38 x 9.62 | 398 |
| F | `pmos_slot_switches` (PS0..2, SVPG, SPG, TSP, SPU) | 334.04, 27.50 | 24.70 x 9.32 | 230 |

Departures from the coordinator's split, both because they fit: `capb_cb` (CB, the OTA's output capacitor) and the
OA start-up `l2s_su_oa` sit under the art (the owner's rule: everything that fits goes there).

Layers: the primitives use Metal1 / Metal2; the integration's wiring is **Metal3** (992 um2, 132 shapes; Metal2 only as
via pads, no Metal1). Reason: 62 % of the box is primitive, every pin is a Metal2 line inside its primitive and the
gaps are fragmented, so a Metal1 / Metal2 route has no channels to run in (a common rule says "if possible no Metal3";
here it is not). Metal4: the shield, two strips (0 to 18.375 and 18.975 to 37.35 um high, full width), because the
deck's MSLOT4.1 limits unslotted metal to 30 um width; tied to `vss` by 47 Via1 / Via2 / Via3 stacks on the NMOS
substrate rings (23 and 24 per strip). No Via4, no Metal5.

Ports: Metal3 stubs on the bottom edge (y = 0 of the box = slot y 187.7), box x: `ivcm` 29.75, `vref_rb` 59.85,
`vcm_rb` 98.35, `en5` 115.15, `en5_b` 116.55, `d0` 337.75, `d1` 338.45, `d2` 340.55, `iout1` 341.25, `iout2` 344.75,
`selbg_b` 380.45, `vpg_bg` 381.15, `bg5` 381.85, `oa5` 382.55, `oa5_b` 385.35, `vpc_bg` 405.65, `vpcl` 406.35, `vdd`
420.35, `selbg` 421.05; `vss` = the shield (Metal4). (`s16_core_route.json` is the machine-readable list.)

## 3. Outside the box (proposed, not built yet)

| Block | Cells | Cell area (um2) | Place (slot frame) | Why there |
| --- | --- | --- | --- | --- |
| `s16_bg` | `pnp8`, `bg_res`, `bg_npair_slot`, `bg_nsmall_slot`, `pmos_bg_mirror` (PA, PB, PBV, PB0..2), `pmos_bg_cascodes`, `pmos_bg_leg_cascodes`, start-up MS1 (2 x 0.36 / 30, g2-slot v4), `rvcm` | about 7500 | below the box, x about 540 to 690, y about 120 to 185 | 7 of its nets end at `s16_core` ports x 569 to 653 (d0..d2, vpcl, vpc_bg, vpg_bg) or join `ivcm`; `rvcm` next to `bg_res` (same stripe; the ratio sets vcm) |
| `s16_byp` | `capb_vref` (42.44 x 41.77), `capb_vcm` (30.44 x 29.77) | 2680 | below the box, x about 250 to 340, y about 140 to 185 | on `vref_rb` / `vcm_rb` (ports at slot x 292 / 330) |
| bus resistors | RB0..RB3, `ppolyf_u_1k_6p0` 1 x 50 (g2-slot v4) | about 600 | near the `analog_bus0..3` pins, x about 1200 to 1265, y 190 to 210 | criterion 3: in series with the bus pins |
| control | `s16_ctrl` from `macros/glue` (switches, shifters, gates) | about 8000 (g2-slot estimate) | x about 700 to 1200, y about 140 to 215 | between the harness pins (x 1274, y 150 to 206) and the core's control ports |
| pad-net trunks | `iout1`, `iout2`, `vcm`, `vref`, `en_3v3`, `en_3v3_b`, `outp`, `outn`, `vinp`, `vinn` | wiring | channel x 207 to 232 and column x 0 to 70, around `aloisius_art` | pad pins at x = 0, y 117 to 142 (input pad) and 282 to 312 (output pad) |

Not used: x 0 to 70 for the bandgap (g2-slot's proposal): it would put the 7 bandgap-to-core nets on about 500 um of
wire around `aloisius_art`; the column is better kept for the pad nets that end there.

Supplies (proposal): `vdd_5v0` (Metal5 pin, x 1274, y 251 to 353) and `vss_5v0` (y 369 to 399) as Metal5 / Metal4 straps
above the box (y > 225.05), dropping outside the box to the blocks; the shield reaches `vss_5v0` through a Metal4 tab
outside the box (no Via4 inside it).
