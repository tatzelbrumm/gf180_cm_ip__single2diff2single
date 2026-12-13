<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# `s2d_slot` (input pad, slot part) as a real stretto (l2-slot, 13 Dec 2026)

Owner, 13 Dec (via the coordinator):
- the input pad floor redesign is approved (claude/g2-input-pad 3510adf9, merged into migration as 54a0d32e);
- "Re-lay s2d_slot and pad_ref_rb (with separate bypass capacitors) together".

The style is the one of `oa_core_pd` / `bg_core_pd` / `pad_ref_rb` (`STRETTO_OA.md`, `STRETTO_BG.md`,
`STRETTO_RB.md`):
- small transistors as ringless gate lines;
- one ring per well type where latch-up allows;
- shared ring sides and wells;
- Metal1 / Metal2, Metal3 only where justified, listed.

Built on claude/l2-slot with origin/migration merged in, as the coordinator asked.

Assumptions (asked of the coordinator on 13 Dec, unanswered when this was built; defaults announced to it):
1. The strip of the task-R interface: 75 um high in the input band at slot x 0, abutting the unchanged pad cell
   `gf180mcu_IOPadSingle2Diff`, west pins at the pad cell's heights, length free, east pins for the slot pass.
2. The sheets' 4 + 2 split: M1 / M2 in `s2d_slot`, A1 / A2 / F1 / F2 in the pad cell.
3. `scripts/l2_slot/s16_core_ref.py` (the retired phase-1 s16_core reference) only marked as retired.
4. The pad75 LVS netlist (the pad cell, untouched by the redesign) is not this session's.

## 1. Result

| | previous strip (l2-input-pad 87e73f13, sizes v5) | **now** (sizes v8) |
| --- | ---: | ---: |
| outline (um) | 195.00 x 75.00 | **135.925 x 75.00** |
| area (um2) | 14625.0 | **10194.4** (-30.3 %) |
| cells / block | | **87.1 %** (8876 um2 of cells) |
| drawn gate area (um2, incl. CLP / CLN) | 2578.4 | **3303.1** (v8: sinks and cascodes larger) |
| n-wells | 11 | **6**: one vdd well (tails, IP, loads, load cascodes, PMOS singles), the bias tails' well, the four input tubs |
| NMOS rings | | **2**: sink; cascodes + tree (the tree on the cascodes' north side); single devices without any ring |
| Metal3 (um2, all levels) | 991.2 (rails) | **85.6** (87 pieces, section 4) |

Checks (`macros/gf180mcu_IOPadSingle2Diff/s2d_slot/verification/layout/RESULTS.json`):
- KLayout DRC (PDK deck): **0**.
- KLayout LVS against the sheets: **match**. The reference is
  `macros/gf180mcu_IOPadSingle2Diff/s2d_slot/netlist/lvs/s2d_slot.cdl`, written from `s2d_slot.spice`,
  `s2d_units.spice` and `s2d_pd.spice`, with the drawn dummies (section 3) and the vref port.
- Negative test: **fails as it must**.
- Magic DRC: **0**.
- Magic extraction + netgen: **match**.
- Rebuild: **XOR 0**.
- No shape outside the outline.

| region | rule | max distance to its tap (MV <= 15 um) | LU.7 tap contacts / gate area (>= 3 %) |
| --- | --- | --- | --- |
| n-well 1 (109.9, 1.4; 21.0 x 20.3 um): bias tails | LU.4 | 9.36 um (ok) | 3.4 % (ok) |
| n-wells 2-5 (5.2 x 12.6 um each): the input tubs | LU.4 | 1.84 um (ok) | 15.5 % (ok) |
| n-well 6 (70.8, 0.0; 64.3 x 74.2 um): tails, IP, loads, load cascodes, PMOS singles | LU.4 | 14.02 um (ok) | 3.8 % (ok) |
| substrate | LU.3 | 11.30 um (ok) | 3.2 % (ok) |

Renders: `macros/gf180mcu_IOPadSingle2Diff/s2d_slot/layout/render/s2d_slot.png` and `s2d_slot_detail.png`.

## 2. Floorplan

```
 y 75 +---------------------------------------------+----------+--+--------------------------------+
      | tree (NI NBP NBPC) | TDN TPN TNN | KP1/KP2   |          |  |  pmos_s2d_loads (LP LN D)      |
      | (cascodes' N side) | TGN IN      | BNC       | input    |  +--------------------------------+ 59.50
      +------------------------------------------------+ pairs  |IP| load cascodes (LPC LNC DC)    |
      |  cascodes: * CX CY CY CX * / * CXC CYC CYC CXC *| M1, M2 |  +------+-------------------------+ 49.52
      |  / * BNK BNK *  (vbnc, L 3, 15 um islands)      | (tubs) |  |      | TPP TNP / BPC (no ring) |
 y 40 +------------------------------------------------+--------+  | deg_ +-------------------------+ 35.58
      |  sink: SX 10, SY 10, SXC 6, SYC 6 fingers 6 / 6 um and BN 2 x |  | r2   | capl_pair (CLP CLN)     |
      |  6.075 um (one column, its dummies 6.075 too), 4 vbn lines,   |  |      +-------------------------+ 22.52
      |  common centroid (cc_grid), closed ring        | DDA tails|  |      | pmos_s2d_bias_tails     |
      |                                                | Ta Tb x2 |  |      | (PBN PBNC BP)           |
 y 0  +------------------------------------------------+----------+--+------+-------------------------+
      x 0  1.40                                     69.97      87.48 90.81 109.0                135.925
```

- **West edge:** the pad cell's pins at their heights, on Metal2: y 25.0, x 30.0, vcm 35.2, vbp 38.03, vref 45.0,
  outp 50.0, outn 55.0.
  - Each pin is a pin cell (`s2s_pin`, 1.00 x 0.38 um) at its exact height. The router routes to it and keeps every
    other net off it.
  - A 1.40 um west margin keeps the cells' bus ends (the cascodes' vss Metal2 reaches their outline at y 55.3) away
    from the pins.
  - vref is a feed-through to the east edge: no device in the strip, a port the layout adds.
- **East edge (positions for the slot pass):** vss 14.35, en_3v3_b 18.0 (unused port, a pin cell), vref 28.35,
  outn 40.25, vcm 40.95, iref 43.75, en_3v3 44.45, vdd 55.65, outp 56.35.
- **NMOS:**
  - The sink keeps its closed ring. The cascodes stand on its north side with their own south bar. With the sink's bar
    shared, the substrate's LU.7 was 2.93 %; with both bars it is 3.2 %.
  - The tree stands on the cascodes' north side (shared bar).
  - Switches, keeper and BNC are ringless, on the cascodes' ring.
  - The sink's end dummies are 1.115 um (l1: 1 um), so that the sink is as wide as the cascodes. With 1 um, the shared
    side left a 0.155 um sliver (DF.1a / M1.1).
- **PMOS:**
  - The 2-unit DDA cells come from l1-pmos-arrays' generator: the tails below, the pairs above in the same columns.
  - IP (1 / 50 um) stands upright between them and deg_r2, in the tails' n-well.
  - The pairs' four tubs stay apart from the vdd well (the join step's `nwell_keep`).
  - Loads, load cascodes and the bias tails come from the l1 cells unchanged. The loads and the load cascodes share the
    vdd well (the post step's n-well closing).
  - TPP / TNP / BPC are ringless.

**What sets the outline:**
- The height is the interface (75 um).
- The length is the NMOS column (68.56 um: the sink and the cascodes, 30 / 3 um x 5 as 15 um islands) + the DDA column
  (17.52) + IP (3.32) + the load column (45.12) + the west margin (1.40).
- The input band leaves the length free.

## 3. Cells

| Cell | From | Size (um) | Devices (sheet) |
| --- | --- | --- | --- |
| `s2s_sink` | l1-nmos-arrays eb731a63 `cc_grid` + `LineArray`, 4 x 9 | 68.57 x 40.31 | XSX, XSY, XSXC, XSYC, XBN; dummies (section 3 of BACKANNOTATION) |
| `s2s_casc` | eb731a63 `LineArray`, 3 vbnc lines | 68.56 x 22.40 | XCX, XCY, XCXC, XCYC, XBNK; end dummies |
| `s2s_tree` | eb731a63 `nmirror_tree_s2d_pad` (r2), ring S off | 24.64 x 10.96 | XNI, XNBP, XNBPC; end dummies |
| `s2s_nsw` | eb731a63 `LineArray`, two lines, no ring | 7.66 x 11.08 | XTDN, XTPN, XTNN (en_b); XTGN, XIN (en_3v3) |
| `s2s_nen` | eb731a63 `nen_s2d_pad` | 28.83 x 4.68 | XKP1, XKP2 |
| `s2s_bnc` | eb731a63 `LineArray`, no ring, turned | 8.82 x 3.32 | XBNC (1 / 6 um) |
| `s2s_psw` | eb731a63 `LineArray`, two lines, no ring, made PMOS | 4.68 x 13.44 | XTPP, XTNP (en_3v3); XBPC |
| `s2s_ip` | eb731a63 `LineArray`, no ring, made PMOS | 3.32 x 53.48 | XIP (1 / 50 um) |
| `s2s_pairs` | l1-pmos-arrays 2fb8efe9 `pmos_dda.dda_pairs(2)` + `finalize` | 13.88 x 28.52 | M1 / M2: XMa, XMb (u0 = M1, u1 = M2) |
| `s2s_tails` | 2fb8efe9 `pmos_dda.dda_tails(2)` + `finalize` | 17.52 x 41.58 | M1 / M2: XTa, XTb |
| `s2s_loads` | 2fb8efe9 `pmos_s2d_loads.gds` | 45.12 x 15.50 | XLP, XLN, XD |
| `s2s_lcas` | 2fb8efe9 `pmos_s2d_load_cascodes.gds` | 39.12 x 9.98 | XLPC, XLNC, XDC |
| `s2s_btail` | 2fb8efe9 `pmos_s2d_bias_tails.gds` | 22.72 x 22.52 | XPBN, XPBNC, XBP |
| `s2s_deg` | l1-passives ecd95c71 `deg_r2.gds` | 18.20 x 42.89 | M1 / M2: XR0..XR3 |
| `s2s_capl` | ecd95c71 `capl_pair.gds` | 23.76 x 13.06 | XCLP, XCLN |

Generator and flow changes:
- **Router** (`s16_core.py`): a port may have several windows (feed-throughs; nets with ports on two edges), and an
  empty port window is reported instead of crashing. Single-window ports are unchanged; `oa_core_pd`, `bg_core_pd`
  and `pad_ref_rb` rebuild with XOR 0.
- **`p3block.py`:**
  - a sheet in several files;
  - `add` (drawn devices that are not on the sheet, written into both references);
  - `extra_ports` (vref).

## 4. Metal3

87 pieces, 85.6 um2 drawn (router per-net total 84.4 um2; Metal2 routed 1346.0 um2), spread over 27 nets (the
largest: iref, bnx, vbpc, vbn, vref, yc, vcmfb at 6 to 7 um2 each).
- 28 are forced pin accesses (router `m3_access`): pins with no Metal1 / Metal2 access in the l1 arrays (sink,
  cascodes, loads, load cascodes: their bus pins are boxed in by their own Metal2) and in the ringless cells.
- The rest are crossings over the NMOS column. Seven pad pins enter its west side at fixed heights and run to the
  PMOS columns and the east edge, over 68 um of arrays whose Metal2 buses fill the channels. A Metal1 / Metal2 channel
  would need 3 to 4 um of the 75 um height, which the column uses fully (73.79 um).

The previous strip used 991 um2 of Metal3, for its supply rails.

## 5. Commands (acceptance by rerun from a clean worktree)

```
git fetch origin claude/l2-slot claude/l1-nmos-arrays claude/l1-pmos-arrays claude/l1-passives
git worktree add <dir> <commit of this note>
cd <dir>
python3 scripts/l2_slot/p3prims.py fetch
git show HEAD:macros/gf180mcu_IOPadSingle2Diff/s2d_slot/layout/s2d_slot.gds > /tmp/s2d_slot_ref.gds
python3 scripts/l2_slot/p3block.py . s2d_slot all
python3 scripts/l2_slot/xor_gds.py /tmp/s2d_slot_ref.gds macros/gf180mcu_IOPadSingle2Diff/s2d_slot/layout/s2d_slot.gds s2d_slot
```

`p3block.py . s2d_slot all` prints one line, then the latch-up table:
`KLayout DRC 0 ; LVS match; negative fails as expected; Magic DRC 0; netgen match; 135.925 x 75.0 um; Metal3 shapes 87`.
The XOR prints `XOR 0`. Placement alone: `python3 scripts/l2_slot/stretto_s2d.py <dir>/s2s_place.gds`.

## 6. Not done here / open

- **Supply rails.** The previous strip had vdd / vss rails along its north / south edges (Metal1 + Metal2 + Metal3,
  2.6 um) and a vdd wiring of 0.05 to 0.45 Ohm from the port to every PMOS terminal (l2-input-pad's target). This strip
  has vdd / vss as routed nets to east pins, and its supply resistance is not evaluated. If the target holds, rails
  cost about 2 x 2.6 um of height (the strip would grow in length, not in height) or Metal3 straps over the cells. To
  decide with the slot pass.
- `slot_16` still places the previous strip (on hold). The new one has the same west interface; its east pins and
  length are new (section 2).
- Back-annotation: `BACKANNOTATION.md` section 9. The sheets are not edited (they are g2-input-pad's).
- The four assumptions in the header.
