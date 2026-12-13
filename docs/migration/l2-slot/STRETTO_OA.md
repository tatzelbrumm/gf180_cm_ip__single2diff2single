<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# `oa_core_pd` as a real stretto (l2-slot, 12 Dec 2026)

Owner, 12 Dec (via the coordinator): "leave the start-up circuits as they are for this tapeout, propagate up the
revised l1 primitives and have the l2 agents redesign the block layouts of oa_core_pd and bg_core_pd. No particular
geometric constraints except compactness. ... Try not to get above metal2, metal3 is acceptable if the layout would get
substantially larger otherwise. backannotate in due time." On the 8 Dec blocks: "The current layouts are not stretto
at all. Hardly modified primitives wired together with much space in between."

This is `oa_core_pd` only. `bg_core_pd` followed on the owner's go (`STRETTO_BG.md`); `pad_ref_rb`, `bias_dist_pd` and
`slot_16` are not part of this step.

Rework (owner, 12 Dec, after seeing 8a72c26b): "rework oa_core_pd further first, close the empty space". Then, after
a491129f, owner directly: "BREAK UP THE MIDDLE CELLS. THE SMALL TRANSISTORS DON'T BELONG INTO THE GUARD RING." and
"move them wherever they fit". This note describes the current block; 8a72c26b and a491129f are in the git history.

## 1. Result

| | 8 Dec (stretto R) | 8a72c26b | a491129f | **now** |
| --- | ---: | ---: | ---: | ---: |
| outline (um) | 61.60 x 56.46 | 56.92 x 48.10 | 56.92 x 45.55 | **56.92 x 45.55** |
| area (um2) | 3477.9 | 2737.9 | 2592.7 | **2592.7** (-25.5 % against 8 Dec) |
| gate area 679.0 um2 / block | 19.5 % | 24.8 % | 26.2 % | **26.2 %** |
| guard rings | 12 | NMOS 1 (+ singles' sides), PMOS 2 | NMOS 1, PMOS 1, the two singles cells with their own sides | **NMOS 1 (pair + triode), PMOS 1 (mirror + start-up row); single devices without any ring** |
| n-wells | 7 | 1 | 1 | **1** |
| routed Metal2 / Metal3 (um2) | | 221.3 / 9.0 | 265.4 / 11.2 | **201.9 / 10.8** (section 4) |

Checks (`macros/oa_core_pd/verification/layout/RESULTS.json`): KLayout DRC (PDK deck) **0**; KLayout LVS **match**
(against the back-annotated sheet, `macros/oa_core_pd/netlist/lvs/oa_core_pd.cdl`); negative test (MP0's W doubled in
the reference) **fails as it must**; Magic DRC **0**; Magic extraction + netgen **match**; rebuild **XOR 0**.

| region | rule | max distance to its tap (MV <= 15 um) | LU.7 tap contacts / gate area (>= 3 %) |
| --- | --- | --- | --- |
| n-well (3.4, 15.4; 53.6 x 29.3 um) | LU.4 | 9.80 um (ok) | 8.6 % (ok) |
| substrate | LU.3 | 7.25 um (ok) | 4.8 % (ok) |

Renders: `macros/oa_core_pd/layout/render/oa_core_pd.png`, `oa_core_pd_detail.png`.

## 2. Floorplan

```
 y 45.55 +-----------------------------------------------------------------+
         |  oas_su: l2s_su_oa (MS1A / MS1B, one 50 um gate), unchanged      |  PMOS: one n-well, one ring
 y 39.20 +------------+---------------------------------+------------------+  (start-up row + mirror,
         | oas_triode |   SVPG  P8C P8C P2C P0C (vpc)    |  oas_mirror      |   bridged); the PMOS single
         | MCS MCL    |   loose, under the start-up row, |  (pmos_oa_core_  |   devices loose in that well
         | (vbr line, |   in its n-well                  |   mirror: P0 P2  |
         |  L 17.5)   |                                 |   P8 + dummies)  |
         |            |   MS3 (ks), SKS (en_b)          |  east side open: |  NMOS: one substrate region,
         | ring E     |   MS2 (vbr), MC10 (vbr)         |  P1 joint        |  one ring (pair + triode);
         | side kept  |   loose, on the pair's tap      |                  |  the NMOS single devices loose
 y 15.44 +------------+---------------------------------+------------------+
         |  oas_npair: M10 / M11, three vnc gate lines (l1 cell, closed ring) |
 y 0     +-----------------------------------------------------------------+
         x 0      12.28                             35.66             56.92
```

- The single devices are gate lines with every ring side off (as l1-nmos-arrays' `nsw_s2d_pad` / `nen_s2d_pad`):
  `oas_nvbr` holds MS2 and MC10 (vbr, L 1), MS3 (ks, L 2) and SKS (en_b, L 1) on four lines; `oas_pvpc` holds P8C
  (2 x 4 um), P2C, P0C on one vpc line; `oas_svpg` is SVPG. Their bulk is the substrate tapped by the pair's and the
  triode's rings, or the n-well tapped by the mirror's ring and the start-up row's (LU.3 7.25 um, LU.4 9.80 um).
- A ringless cell does not join the buses of one net in different channels (the generator ties bulk buses to the ring
  bars, which are off). `stretto_oa.split_pins()` labels every separate pin piece (`vss`, `vss@1`, `vss@2`, `ks@1`,
  ...) so the router connects each one; a first build without it left SKS / MS3's `vss` and `ks` open (LVS caught it).
- Outlines trimmed where the neighbour is known: the mirror (N, S, W) and the start-up row (S) end on their n-well
  (DF.17_MV n-well to p+ tap 0.16 um, DF.16_MV n-well to n+ device COMP 0.60 um).

What sets the outline: the width is the l1 pair `oa_npair_slot` (56.92 um; 27 matched islands of 5 um on three lines),
with the start-up's 50 um gate next (54.42 um). The height is pair 15.44 + mirror n-well 23.76 + start-up row 6.35. The
middle row between the triode and the mirror (23.4 x 23.8 um) holds the loose devices and the routing between the
groups. Smaller only with an owner decision: a narrower pair from l1-nmos-arrays, the mirror turned (P1 joint lost),
or the start-up's 50 um gates folded (a circuit change).

## 3. Cells

All from the revised l1 libraries, unchanged generators, pinned by commit (`scripts/l2_slot/stretto_oa.py`):

| Cell | From | Size (um) | Notes |
| --- | --- | --- | --- |
| `oas_npair` | l1-nmos-arrays eb731a63 `oa_npair_slot_line()` | 56.92 x 15.44 | identical to the released `oa_npair_slot` |
| `oas_triode` | eb731a63 `oa_triode_slot_line(ring S off)` | 12.28 x 22.94 | |
| `oas_nvbr` | eb731a63 `LineArray`, four lines, no ring: MS2, MC10 (vbr), MS3 (ks), SKS (en_b) | 14.08 x 16.04 | single devices, no dummies |
| `oas_pvpc` | eb731a63 `LineArray`, one vpc line, no ring, made PMOS: P8C (2 x 4 um), P2C, P0C | 14.40 x 6.46 | the NMOS gate-line generator has no PMOS option (it ignores `polarity`); `to_pmos()` swaps the implants and puts an n-well 0.10 um beyond the outline (DF.4c_MV 0.60 to the devices), merged with the mirror's and the start-up row's. The PMOS library's `gate_lines()` always adds end dummies, which single devices do not have |
| `oas_svpg` | as `oas_pvpc`: SVPG (en) | 3.32 x 4.48 | |
| `oas_mirror` | l1-pmos-arrays 2fb8efe9 `pmos_oa_core_mirror.gds` | 21.26 x 23.76 | geometry unchanged; one Metal2 label `vpg_oa` on the gate strap beside the gate head (the Metal1 head label has no via room; owner: pins are suggestions); outline on the n-well at N, S, W |
| `oas_su` | l2-slot b7ad4fa8 `l2s_su_oa` | 54.42 x 6.35 | geometry unchanged; outline on the n-well at S |

The post step `stretto_oa.join()` closes the gaps between abutted cells' ring bars (tap COMP, implant, Metal1: the
triode on the pair, the start-up row on the mirror) and draws one Dualgate over the block; the router gets the bridges
as Metal1 keep-outs.

## 4. Metal3

Ports end on Metal2 at the west edge (`vdd vss vpg vpc en en_b`). The router weighs Metal3 at 300 times Metal2 and
offers Metal3 pin accesses only to pins that have no Metal1 / Metal2 access, so what remains is forced: 14 short
pieces, 10.8 um2 in all (Metal2: 201.9 um2).

| Net | Metal3 (um2) | Why |
| --- | ---: | --- |
| `d10`, `vnc`, `vres` | 0.68, 0.62, 1.87 | leaving `oas_npair` northwards across its full-width Metal2 bus stack (the cell's Metal1 stubs fill the gaps); `d10`'s pin has no Metal1 / Metal2 access at all |
| `en_b`, `ks`, `vpc`, `vss` | 0.45, 0.68, 1.03, 0.52 | pins of the four-line `oas_nvbr` between its buses (no Metal1 / Metal2 access: `en_b`, `ks@1`, `vpc@1`, `vss@1`) |
| `vbr`, `vpg` | 0.95, 1.05 | pins of `oas_pvpc` / `oas_svpg` boxed in by the cells' own Metal2 |
| `c2`, `c8`, `en` | 0.83, 1.04, 1.08 | crossings where Metal1 and Metal2 are both taken |

## 5. Commands (acceptance by rerun from a clean worktree)

```
git fetch origin claude/l2-slot claude/l1-nmos-arrays claude/l1-pmos-arrays claude/l1-passives
git worktree add <dir> <commit of this note>
cd <dir>
python3 scripts/l2_slot/p3prims.py fetch               # pinned cells -> scripts/l2_slot/.cache/p3 (+ check library)
git show HEAD:macros/oa_core_pd/layout/oa_core_pd.gds > /tmp/oa_core_pd_ref.gds
python3 scripts/l2_slot/p3block.py . oa_core_pd all    # generate (stretto_oa), place, route, join; then every check
python3 scripts/l2_slot/xor_gds.py /tmp/oa_core_pd_ref.gds macros/oa_core_pd/layout/oa_core_pd.gds oa_core_pd
```

`p3block.py . oa_core_pd all` prints one line (`KLayout DRC 0; LVS match; negative fails as expected; Magic DRC 0;
netgen match; 56.92 x 45.55 um`) and the latch-up table; the XOR prints `XOR 0`. Tools: KLayout, Magic, netgen and
`sak-drc.sh` with `gf180mcuD` (IIC-OSIC-TOOLS).

## 6. Not done here / open

- `slot_16` still places the 8 Dec `oa_core_pd` outline (on hold). The P1 offset changes: the mirror's n-well now
  starts 15.44 um above the block's bottom (8 Dec: 28.9 um to the mirror's outline), so the slot pass places
  `bias_dist_pd` against it anew.
- Back-annotation: `BACKANNOTATION.md` section 6 (finger islands; no device change). The schematics are not edited.
- Router changes, default off for every other block: `s16_core.PORT_LAYER` (ports on Metal2) and
  `s16_core.ACCESS_M3` (Metal3 pin access only as a fallback).
