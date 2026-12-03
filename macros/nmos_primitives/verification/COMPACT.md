# Compact form of five re-laid-out cells (coordinator / owner, 2026-12-03)

**Adopted.** Owner decisions, relayed by the coordinator: the compact forms are the cells, under their original names
(same ports); the `_c` / `_c0` names and the first re-layout of these five are retired. DFLD is removed (the `_c0`
form of `nfold_rb_slot`). Dummies on a gate line take the line's gate net, whichever is more compact, so
`oa_npair_slot` has D = S = `vss` (one bus fewer than `vres`): **59.17 x 17.02 um, 1007 um2**. Final sizes and
checks: `RELAYOUT.md`, `summary.txt`. The table below is the record of the alternatives as proposed.

The coordinator did not accept `nfold_rb_slot`, `ncasc_d2s_pad`, `ncasc_s2d_pad`, `nab_d2s_pad` and `oa_npair_slot`
as pushed: their area grew. The owner: "ncasc_s2d_pad ncasc_d2s_pad: unnecessary duplication of center routes".
The pushed cells stay as they are; the alternatives below have their own names (`_c`), the same devices, ports and
gate lines. The owner decides between them.

What the compact form changes (`scripts/primitives/nmos/line_array.py`, options `share`, `orient`, `tb`, `ring_gap`,
`lying`; with the options off the builder reproduces the pushed cells exactly, XOR 0 on all nine):

- **Shared centre buses.** Two lines whose sides face each other get ONE set of Metal2 buses between them, instead
  of one set per line.
- **Tighter buses.** Metal2 buses are 0.38 um wide at 0.28 um space (Via1 land 0.38, M2 0.28 / 0.28), not
  0.50 / 0.40. COMP to the first bus is 0.15 um, the islands are 0.36 um apart (DF.3a_MV), and the outermost bus
  is 0.30 um from the ring.
- **BNC lying** (`nfold_rb_slot_c`): gate length along the line, in a band above the F line's buses. Its source goes
  straight into the ring; gate and drain go to the `vbnc` bus.
- **End dummies:** their D / S nets and total W are as before the re-layout. Their gate is the line's gate net
  wherever a dummy sits on a gate line, and that is still an owner decision.

Checks per cell, from `python3 scripts/primitives/nmos/run_nmos.py <cell>`: PDK KLayout DRC, PDK KLayout LVS
(combine, check_ports), Magic DRC, netgen, and the negative test (first device W x 0.75 must not match). All six
pass all five. Renders: `render/<cell>_legible.png`, `render/<cell>_abutment.png`.

| Cell | Before re-layout (um, um2) | Pushed re-layout (um, um2) | Compact alternative | Compact (um, um2) | vs before | What changes |
| --- | --- | --- | --- | --- | --- | --- |
| `oa_npair_slot` | 93.38 x 12.43, 1161 | 66.74 x 25.46, 1699 | `oa_npair_slot_c` | 59.17 x 17.68, **1046** | -10 % | 3 lines up/down/up, shared buses in both gaps; dummies D = S = `vres` (as before), 9.99 um in total |
| `nfold_rb_slot` | 36.94 x 17.43, 644 | 47.38 x 27.02, 1280 | `nfold_rb_slot_c` | 67.48 x 10.57, **713** | +11 % | F line with DFLD back as end dummies (D = S = `vdd`, G = `vbnc`, W 20: as before); BNC lying above the buses |
| `nfold_rb_slot` | 36.94 x 17.43, 644 | 47.38 x 27.02, 1280 | `nfold_rb_slot_c0` | 45.88 x 9.91, **455** | -29 % | as `_c`, without DFLD (as in the pushed cell) |
| `ncasc_d2s_pad` | 42.92 x 16.73, 718 | 56.30 x 23.00, 1295 | `ncasc_d2s_pad_c` | 45.76 x 16.04, **734** | +2 % | drain sides facing, ONE set of centre buses (`vss`, `l1`, `b`, `vbnc`); dummies D = S = `vss`, 15 um in total (as before) |
| `ncasc_s2d_pad` | 23.24 x 22.83, 531 | 47.38 x 21.00, 995 | `ncasc_s2d_pad_c` | 35.88 x 15.36, **551** | +4 % | drain sides facing, ONE set of centre buses (6 instead of 8); no straps; dummies D = S = `vss`, 20 um in total (as before) |
| `nab_d2s_pad` | 25.46 x 23.18, 590 | 35.86 x 19.90, 714 | `nab_d2s_pad_c` | 33.46 x 13.36, **447** | -24 % | both lines turned down: `ndl`, `nda` (sources of line `vcn2`, drains of line `vabn`) share the centre buses; no straps |

Not built: opening or sharing ring sides with neighbouring cells. Each open side would save the ring
(0.84 um) and its margin to the outline (0.40 um), but the block must then provide the tie-down there.
