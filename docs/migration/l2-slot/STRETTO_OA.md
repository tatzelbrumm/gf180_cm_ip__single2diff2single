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

This is `oa_core_pd` only. `bg_core_pd` waits for the coordinator's go; `pad_ref_rb`, `bias_dist_pd` and `slot_16` are
not part of this step.

Rework (owner, 12 Dec, after seeing 8a72c26b): "rework oa_core_pd further first, close the empty space". This note
describes the reworked block; 8a72c26b is the first version (git history).

## 1. Result

| | 8 Dec (stretto R) | 8a72c26b (first stretto) | **now (rework)** |
| --- | ---: | ---: | ---: |
| outline | 61.60 x 56.46 um | 56.92 x 48.10 um | **56.92 x 45.55 um** |
| area | 3477.9 um2 | 2737.9 um2 | **2592.7 um2** (-5.3 % against 8a72c26b, -25.5 % against 8 Dec) |
| gate area (21 devices incl. dummies, sum of W x L: 679.0 um2) / block area | 19.5 % | 24.8 % | **26.2 %** |
| tap rings | 12 | NMOS 1; PMOS 2 (mirror + singles, start-up) | **NMOS 1, PMOS 1** (one connected tap each) |
| n-wells | 7 | 1 | **1** |
| routed Metal2 / Metal3 | | 221.3 / 9.0 um2 | 265.4 / 11.2 um2 (section 4) |

Checks (`macros/oa_core_pd/verification/layout/RESULTS.json`): KLayout DRC (PDK deck) **0**; KLayout LVS **match**
(against the back-annotated sheet, `macros/oa_core_pd/netlist/lvs/oa_core_pd.cdl`); negative test (MP0's W doubled in
the reference) **fails as it must**; Magic DRC **0**; Magic extraction + netgen **match**; rebuild **XOR 0**.

| region | rule | max distance to its tap (MV <= 15 um) | LU.7 tap contacts / gate area (>= 3 %) |
| --- | --- | --- | --- |
| n-well (3.4, 15.4; 53.6 x 29.3 um) | LU.4 | 9.80 um (ok) | 9.8 % (ok) |
| substrate | LU.3 | 6.27 um (ok) | 5.4 % (ok) |

Renders: `macros/oa_core_pd/layout/render/oa_core_pd.png`, `oa_core_pd_detail.png`.

## 2. Floorplan

```
 y 45.55 +-----------------------------------------------------------------+
         |  oas_su: l2s_su_oa (MS1A / MS1B, one 50 um gate), unchanged      |  PMOS, one n-well,
 y 39.20 +------------+-----------------+---------+--------------------------+  one ring: the start-up's
         | oas_triode | oas_psing       | channel | oas_mirror               |  south side is shared by
         | MCS MCL    | P8C P2C P0C     |         | (pmos_oa_core_mirror:    |  the mirror and the singles
         | (vbr line, | (vpc line; SVPG |         |  P0 P2 P8 + dummies),    |
         |  L 17.5)   |  lying; N open) |         |  east side open: P1 joint|
         |            +-----------------+         |                          |
         | east side  | oas_nvbr: MS2,  |         |                          |  NMOS, one substrate
         | kept       | MC10 (two vbr   |         |                          |  region, one ring
         |            | lines), SKS MS3 |         |                          |
 y 15.44 +------------+-----------------+---------+--------------------------+
         |  oas_npair: M10 / M11, three vnc gate lines (l1 cell, closed ring) |
 y 0     +-----------------------------------------------------------------+
         x 0      12.28            28.24     35.66                      56.92
```

What changed against 8a72c26b:
- Outlines trimmed where the neighbour is known: the PMOS cells' outlines carried 0.85 um beyond their n-well (half of
  NW.2b_MV, for abutting any neighbour); the mirror (N, S, W) and the start-up row (S) now end on their n-well. The
  rules that matter at those edges are DF.17_MV (n-well to p+ tap, 0.16 um) and DF.16_MV (n-well to n+ device COMP,
  0.60 um); the NMOS neighbours' outlines are their p+ implant edges, 0.40 um beyond their tap bars.
- The start-up row sits directly on the mirror; its south ring side and the mirror's north side are bridged into one
  bar, and the PMOS singles (north side open) hang from it: one PMOS ring, one n-well.
- The triode pair keeps its east ring side; `oas_nvbr` (two vbr lines: MS2, MC10; SKS and MS3 lying) leans on it with
  its west side open, the PMOS singles (unrotated) above it. Middle row height = the mirror's n-well (23.76 um).

What sets the outline now: the width is the l1 pair `oa_npair_slot` (56.92 um; its 27 matched islands of 5 um on three
lines), with the start-up's 50 um gate next (54.42 um). The height is pair 15.44 + mirror 23.76 + start-up row 6.35
(n-well 5.50, 0.85 um margin at the block's top edge). The middle row's cells add up to 49.5 um, so 7.4 um of it are
left: they are the routing channel between the NMOS cells and the mirror (all of `c2 c8 vpg vnc vbr vpc` between the
groups run there on Metal1 / Metal2). Smaller only with an owner decision:
- a narrower pair from l1-nmos-arrays (another line count; the matched pattern changes): the start-up then limits the
  width to about 54 um, about 2460 um2;
- the mirror turned by 90 degrees: gives up the P1 joint with `bias_dist_pd`;
- the start-up's 50 um gates folded into series pieces: a circuit change ("leave the start-up circuits as they are").

## 3. Cells

All from the revised l1 libraries, unchanged generators, pinned by commit (`scripts/l2_slot/stretto_oa.py`):

| Cell | From | Size (um) | Notes |
| --- | --- | --- | --- |
| `oas_npair` | l1-nmos-arrays eb731a63 `oa_npair_slot_line()` | 56.92 x 15.44 | identical to the released `oa_npair_slot` |
| `oas_triode` | eb731a63 `oa_triode_slot_line(ring S off)` | 12.28 x 22.94 | |
| `oas_nvbr` | eb731a63 `LineArray`: two `vbr` lines (MS2; MC10), SKS and MS3 lying, ring S and W off | 14.76 x 12.59 | single devices, no dummies |
| `oas_psing` | eb731a63 `LineArray`: one `vpc` line (P8C 2 x 4 um, P2C, P0C), SVPG lying, ring N off, made PMOS | 15.96 x 9.95 | the NMOS gate-line generator has no PMOS option (it ignores `polarity`); `to_pmos()` swaps the implants and puts an n-well over the outline, the ring becoming the n+ well tap on `vdd`. The PMOS library's `gate_lines()` always adds end dummies, which singles do not have |
| `oas_mirror` | l1-pmos-arrays 2fb8efe9 `pmos_oa_core_mirror.gds` | 21.26 x 23.76 | geometry unchanged; one Metal2 label `vpg_oa` on the gate strap beside the gate head (the Metal1 head label has no via room; owner: pins are suggestions); outline on the n-well at N, S, W |
| `oas_su` | l2-slot b7ad4fa8 `l2s_su_oa` | 54.42 x 6.35 | geometry unchanged; outline on the n-well at S |

The post step `stretto_oa.join()` closes the gaps between abutted cells' ring bars (tap COMP, implant, Metal1: 4 NMOS
and 3 PMOS bridges, one of them the start-up / mirror bar) and draws one Dualgate over the block; the router gets the
bridges as Metal1 keep-outs.

## 4. Metal3

Ports end on Metal2 at the west edge (`vdd vss vpg vpc en en_b`). The router weighs Metal3 at 300 times Metal2 and
offers Metal3 pin accesses only to pins that have no Metal1 / Metal2 access, so what remains is forced: 12 short
pieces, 11.2 um2 in all (Metal2: 265.4 um2).

| Net | Metal3 (um2) | Why |
| --- | ---: | --- |
| `d10`, `vnc`, `vres` | 0.68, 1.46, 2.70 | leaving `oas_npair` northwards across its full-width Metal2 bus stack (the cell's Metal1 stubs fill the gaps); `d10`'s pin has no Metal1 / Metal2 access at all |
| `vbr`, `c2` | 0.70, 0.64 | `oas_psing`'s pins boxed in by the cell's own Metal2 (Metal3 access) |
| `vss` | 2.13 | along the east end of `oas_npair` and across its buses to the port |
| `c8`, `en`, `ks`, `vpc` | 0.62, 0.62, 1.04, 0.62 | crossings where Metal1 and Metal2 are both taken |

Staying on Metal2 would need channels across the pair's bus stack, i.e. a taller block.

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
