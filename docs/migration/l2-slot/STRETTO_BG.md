<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# `bg_core_pd` as a real stretto (l2-slot, 12 Dec 2026)

Owner, 12 Dec (via the coordinator): "Go with bg_core_pd." The task: redesign the block in the style settled for
`oa_core_pd` (`STRETTO_OA.md`). That means small transistors as ringless gate lines, one ring per well type where
latch-up allows, shared ring sides, wells and taps, and no free columns. The cells come from the revised l1 libraries
(nmos eb731a63, pmos 2fb8efe9, passives ecd95c71). Routing stays in Metal1 / Metal2, Metal3 only where it saves area,
with every piece listed. No circuit change; nf / m / dummy changes are back-annotated in `BACKANNOTATION.md` section 7.

`pad_ref_rb`, `bias_dist_pd` and `slot_16` are not part of this step.

## 1. Result

| | phase 3 / stretto R (`claude/l2-slot` 50901879) | **now** |
| --- | ---: | ---: |
| outline (um) | 112.20 x 49.23 | **106.60 x 41.87** |
| area (um2) | 5523.6 | **4463.3** (-19.2 %) |
| gate area 502.6 um2 / block | 9.1 % | **11.3 %** |
| guard rings | 8: NMOS pair + MS2, SKS, MS3; PMOS mirror, cascodes, start-up row, SPG | **NMOS 1 (pair); PMOS 1 (mirror + cascodes + start-up row, joined); single devices without any ring** |
| n-wells (besides pnp8's nine bases) | 4 | **1** |
| routed Metal2 / Metal3 (um2, drawn) | 268.7 / 47.7 (59 pieces) | **325.6 / 7.2** (10 pieces, section 4) |

Checks (`macros/bg_core_pd/verification/layout/RESULTS.json`):
- KLayout DRC (PDK deck): **0**.
- KLayout LVS against the sheet: **match**. The reference (`macros/bg_core_pd/netlist/lvs/bg_core_pd.cdl`) leaves out
  the two undrawn dummy resistors XDR2 / XDR3 (section 3).
- Negative test (XPB's W doubled in the reference): **fails as it must**.
- Magic DRC: **0**.
- Magic extraction + netgen: **match**.
- Rebuild: **XOR 0**.

| region | rule | max distance to its tap (MV <= 15 um) | LU.7 tap contacts / gate area (>= 3 %) |
| --- | --- | --- | --- |
| pnp8's nine bases (n-wells 1-6, 8-10, 6.8 x 6.8 um each) | LU.4 | 0.32 um (ok) | - |
| n-well 7 (34.3, 16.5; 64.0 x 23.1 um): mirror, cascodes, SPG, start-up row | LU.4 | 9.59 um (ok) | 7.0 % (ok) |
| substrate | LU.3 | 11.56 um (ok) | 20.1 % (ok) |

Renders: `macros/bg_core_pd/layout/render/bg_core_pd.png` and `bg_core_pd_detail.png`.

## 2. Floorplan

```
 y 41.87 +-------------+-----------------------------------------------------------------------+
         |             |  (routing)  | bgs_su: l2s_su_bg, unchanged |                         | free   |
         | bgs_pnp     |             | (MS1A / MS1B, 30 um gates)   |  bgs_mirror    | casc  | column:|
 y 33.91 | pnp8, 3 x 3 +-------------+------------------------------+  PA PB         | PAC   | eb,    |
         | units,      | bgs_npair: NA / NB      | (routing)          |  + dummies     | PBC   | vpg,   |
         | outside the | (bg_npair_slot_line,    +--------------------+  (22.67 x      +-------+ vdd,   |
         | Dualgate    |  closed ring; its north | bgs_n3: MS2, MS3,  |   23.84)       | SPG   | en     |
         |             |  side under the start-  | SKS, no ring       |                |       |        |
         |             |  up row's n-well)       |                    |                |       |        |
 y 16.59 +-------------+-------------------------+--------------------+----------------+-------+--------+
         |  bgs_res: bg_res (R1A 32, R1B 29, R0 3, RC 9 stripes + 2 dummies), tap strip on the bottom edge   |
 y 0     +-----------------------------------------------------------------------------------------------+
         x 0       25.48                     53.76                67.06            89.73  94.97  98.29  106.60
```

- **PMOS: one n-well, one ring.**
  - The mirror (outline trimmed to its n-well on the east side) abuts the cascodes (trimmed on both sides). The post
    step closes the gap between their ring bars.
  - The start-up row (trimmed south and east) sits on the pair's north ring side, with its east end on the mirror's
    west side. Its ring is bridged to the mirror's.
  - SPG is a ringless gate line in the cascodes' n-well.
- **NMOS: one ring.**
  - The pair keeps its closed ring. pnp8 is outside the Dualgate, so the pair's ring cannot share a side with pnp8's
    collector ring.
  - MS2 (g, L 1), MS3 (ks, L 2) and SKS (en_b, L 1) are three ringless gate lines in `bgs_n3`, beside the pair. Their
    bulk is the substrate, tapped by the pair's ring and by bg_res's strip (LU.3 11.56 um).
  - As in `oa_core_pd`, `split_pins()` labels every separate pin piece so that the router joins them.
- **pnp8** comes from l1-passives unchanged. Each of its nine units has its own base n-well and p+ collector ring, and
  it is a 3.3 V structure without Dualgate (as released, and as in the phase-3 block). The post step's tap / n-well
  closing and the block's Dualgate keep out of it (`stretto_bg.exclude()`). There is 0.20 um between pnp8 and the
  pair: pnp8's p+ implant ends 0.20 inside its outline, the pair's at its outline, and PP.2 needs 0.40.

**What sets the outline:**
- The width is bg_res (106.60 um: 75 stripes, a released l1-passives cell).
- The height is bg_res (16.59) plus pnp8 (25.28, square, so it cannot be turned to fit).
- The second row's cells are 98.29 um wide. The remaining 8.31 um at the east end is the only Metal2 path across
  bg_res: its Metal2 bus at y 12.4 runs from x 5.3 to 104.2, which leaves vertical Metal2 room only at x < 2.2
  (pnp8 stands there) and x > 104.4. So eb and vpg (bg_res's bottom-edge pins) and the vdd / en port routes use that
  column.
- Cells take 3909 um2 of the 4463 um2 (87.6 %).
- Smaller only with an l1-passives change: a narrower bg_res (stripes in two rows), which would then need the second
  row rearranged.

**Joints and ports:**
- `bg_core_pd` has no abutment joint with any neighbour: no shared ring or well with `bias_dist_pd`, only the port
  nets vpg / vpc. No slot constraint fixes its outline.
- The ports (`vdd vss vpg vpc en en_b`) are now on the **top** edge (the second row's side), on Metal2, x 66 to 98.
  The phase-3 block had them on the bottom edge, and the slot places it mirrored (`XBG ... "MX"`, ports facing up into
  the output corridor). With the new block, `XBG` becomes R0 to keep the ports facing the corridor. Ports on the bottom
  edge would have cost five crossings of bg_res instead of two. Slot-level work, not done here.

## 3. Cells

All pinned by commit (`scripts/l2_slot/stretto_bg.py`):

| Cell | From | Size (um) | Notes |
| --- | --- | --- | --- |
| `bgs_res` | l1-passives ecd95c71 `bg_res.gds` | 106.60 x 16.59 | geometry unchanged; one dummy stripe per end (the sheet has four: XDR2 / XDR3 are not drawn and are left out of the references, `p3block` `drop`) |
| `bgs_pnp` | l1-passives ecd95c71 `pnp8.gds` | 25.28 x 25.28 | geometry unchanged |
| `bgs_npair` | l1-nmos-arrays eb731a63 `bg_npair_slot_line()` | 28.28 x 17.32 | NA / NB two 5 um islands each, two 1 um end dummies (XDNP) |
| `bgs_n3` | eb731a63 `LineArray`, three lines, no ring | 13.30 x 12.08 | MS2, MS3, SKS; single devices, no dummies |
| `bgs_spg` | as `bgs_n3`, made PMOS (`stretto_oa.to_pmos`) | 3.32 x 4.48 | SPG |
| `bgs_mirror` | l1-pmos-arrays 2fb8efe9 `pmos_bg_mirror.gds` | 22.67 x 23.84 | geometry unchanged. One Metal2 label `vpg_bg` on the gate strap: the Metal1 head label has no via room, as in `oas_mirror`. Outline on the n-well at E |
| `bgs_casc` | 2fb8efe9 `pmos_bg_cascodes.gds` | 5.24 x 17.42 | geometry unchanged; outline on the n-well at W and E |
| `bgs_su` | l2-slot a5f9c000 `l2s_su_bg` | 33.57 x 6.07 | start-up, unchanged; outline on the n-well at S and E |

Generator changes:
- `stretto_oa.join()` takes an `exclude` argument (tap, n-well and Dualgate keep-outs). `oa_core_pd` passes none and
  rebuilds with XOR 0 against its committed GDS.
- Ringless cells get their implant gaps closed (`stretto_bg.close_implants`). In `bgs_n3`, MS3's 0.5 um island and
  SKS's 1 um island stand 0.22 um apart, below NP.2's 0.40.

## 4. Metal3

The router weighs Metal3 at 300 times Metal2 and offers Metal3 pin accesses only to pins with no Metal1 / Metal2
access. What remains is 10 short pieces, 7.2 um2 in all (drawn, via enclosures included; Metal2 325.6 um2; phase 3:
47.7 um2 in 59 pieces).

| Net | Metal3 (um2) | Why |
| --- | ---: | --- |
| `en_b`, `ks`, `vpg`, `g` | 0.55, 0.69, 0.55, 0.95 | pins of the three-line `bgs_n3` between its buses, with no Metal1 / Metal2 access (router `m3_access`) |
| `vpg` | 0.96 | SPG's drain pin, boxed in by the cell's own Metal2 (`m3_access`) |
| `g` | 0.72 | crossing between the cascodes and SPG, where Metal1 and Metal2 are both taken |
| `ca`, `cb` | 1.24 (two pieces), 0.62 | crossing the mirror's Metal2 buses: its ca / cb pins are on its west side, the cascodes on its east. Turned by 180 degrees (as `bias_dist_pd` does with its BG mirror), the block needed more Metal3: 7.8 um2 in 11 pieces |
| `eb` | 0.90 | crossing bg_res's Metal2 head straps (y 11.8 to 13.3) at x 14 to 16, on the way from its bottom-edge pin to the pair |

(The router's per-net report counts 6.9 um2, without the via enclosures.)

## 5. Commands (acceptance by rerun from a clean worktree)

```
git fetch origin claude/l2-slot claude/l1-nmos-arrays claude/l1-pmos-arrays claude/l1-passives
git worktree add <dir> <commit of this note>
cd <dir>
python3 scripts/l2_slot/p3prims.py fetch               # pinned cells -> scripts/l2_slot/.cache/p3 (+ check library)
git show HEAD:macros/bg_core_pd/layout/bg_core_pd.gds > /tmp/bg_core_pd_ref.gds
python3 scripts/l2_slot/p3block.py . bg_core_pd all    # generate (stretto_bg), place, route, join; then every check
python3 scripts/l2_slot/xor_gds.py /tmp/bg_core_pd_ref.gds macros/bg_core_pd/layout/bg_core_pd.gds bg_core_pd
```

`p3block.py . bg_core_pd all` prints one line, then the latch-up table:
`KLayout DRC 0 ; LVS match; negative fails as expected; Magic DRC 0; netgen match; 106.6 x 41.87 um; Metal3 shapes 10`.
The XOR prints `XOR 0`. Placement alone (no routing): `python3 scripts/l2_slot/stretto_bg.py <out.gds>`. Tools:
KLayout, Magic, netgen and `sak-drc.sh` with `gf180mcuD` (IIC-OSIC-TOOLS).

## 6. Not done here / open

- `slot_16` still places the phase-3 `bg_core_pd` (112.20 x 49.23, ports on the bottom edge, mirrored). The slot
  pass places the new outline as R0 (section 2). On hold until the coordinator says so.
- Back-annotation: `BACKANNOTATION.md` section 7 (two dummy resistors fewer; finger islands). The schematics are not
  edited.
- `p3block.block()` has a new `drop` list (sheet instances not drawn, left out of both references and named in the
  reference header). Only `bg_core_pd` uses it.
