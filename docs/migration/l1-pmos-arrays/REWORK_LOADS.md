# Rework of the loads, load cascodes, BG cascodes and slot start-up devices (owner's review, 9 Dec)

Session l1-pmos-arrays. Generators: `scripts/primitives/pmos_rework.py` (new); entries in `pmos_build.py`
(the old entries stay in the table above the new ones, overridden). Rules: skill `gate-line-mos-primitives` of
l1-nmos-arrays (R1 gate lines, R2 2-4 vias, R3 one bus per net, R4 odd devices out, R5 bridges, R7 narrow strapped
end dummies, R8 single-row ring). **Not reviewed by the owner yet.**

Owner's correction relayed by the coordinator (9 Dec): "the vertical metal2 connection within the guard ring
between two horizontal abutted gates is okay. DO NOT REPLACE WITH ONLY POLY." In the gate-line cells each line keeps
its own gate head (contact column + Metal1); every head has up to 4 vias, and the heads of the lines are joined by a
vertical Metal2 line inside the ring (as `rot_mirror`). No Metal2 runs on over the ring to an edge.

## Cells

| cell | before | after | structure |
| --- | --- | --- | --- |
| `pmos_s2d_loads` | 42.83 x 24.12 (P9 W shared) | **45.12 x 15.50** | two gate lines (vcmfb, L 4), 6 islands of 6 um each, line 0 `LP LN D D LN LP`, line 1 `LN LP D D LP LN`; drains face each other, one channel with the lp / ln / dd buses; sources on the ring |
| `pmos_d2s_loads` | 34.28 x 22.88 | **32.40 x 14.84** | two gate lines (l2, L 4), 4 islands of 6 um, `PL PR PR PL` / `PR PL PL PR`; one channel pl / pr |
| `pmos_s2d_load_cascodes` | 14.19 x 15.62 (P9 E shared) | **39.12 x 9.98** | one gate line (vbpc, L 2), 6 islands of 5 um, `LPC LNC DC DC LNC LPC`; source buses (lp, ln, dd) below, drain buses (voutp, voutn, vcmfb) above |
| `pmos_d2s_load_cascodes` | 20.34 x 20.62 | **39.18 x 13.10** | two gate lines (vbpc, L 3), each `PCL 15 um | vbpc head | PCR 15 um`; vbpc in the vertical centre (heads joined by Metal2), PCR the mirror image of PCL about the vertical centre line; drains l2 / a face each other in the middle channel (one track); sources pl / pr below line 0 and above line 1, joined by a Metal1 strap at the west (pl) / east (pr) side |
| `pmos_bg_cascodes` | 6.94 x 18.20 | **6.94 x 17.42** | PAC (ca -> g) below, PBC (cb -> vpg_bg) above on 2 common vertical gate fingers (12/1/2, 6 um); the vpc_bg strap in the vertical middle; the two halves mirror images under a flip about the strap |
| `pmos_slot_misc` | 172.46 x 7.22 | **65.58 x 7.16** | MS1 (W 0.36 L 60, en_b_bg) at the bottom, strap below; MS1B / MS1A (W 0.5 L 50) on ONE en_b gate finger above, strap on top (long contact rows); ms1 bridged on Metal1 |

- **Dummies:** 1 um islands at both ends of every gate line (same L, the line's gate), D = S = vdd, one Metal1 plate
  over the island and on to the ring. Reference netlists: `DUM<i>` per line (W 2 um, nf 2).
- **Vias:** every island stub 4 vias (islands >= 1.94 um), every gate head 4, BG cascodes: drains 4 (via column on
  the strip), sources 2 + 2 (pads at both ends of the bar), strap 4; slot start-up: tabs 2, straps 4. No terminal
  on one via.
- **Pins** (owner: "the pins do not have to be on top"): labels on the buses / pads / straps where the nets are;
  no Metal2 line to an edge. `vdd` on the ring (Metal1).
  - s2d loads: vcmfb on the west gate line (Metal2), lp / ln / dd at the west end of their buses.
  - d2s loads: l2 on the west gate line; pl / pr on their buses.
  - s2d load cascodes: vbpc on the west head pad; lp, ln, dd (buses below), voutp, voutn, vcmfb (above).
  - d2s load cascodes: vbpc on the centre Metal2 line; l2 / a (middle channel), pl / pr (bottom buses; the tops are
    strapped).
  - BG cascodes: vpc_bg on the strap pad (middle); ca / cb on the west pads of the source bars; g / vpg_bg at the
    ends of the drain Metal2 lines at the ring's inner edge.
  - slot start-up: en_b / en_b_bg on the 4-via pads at the west ends of the straps; ks (west tab), ms1, ks_bg (east tabs).
- **Ports:** names and order unchanged, except `pmos_slot_misc`: TGP is out of the cell (owner: "move small
  transistor out of the array"), the l2 agent places it as a single transistor (W 1 L 1, iref -> ni, gate en_b_rb,
  bulk vdd); ports `en_b_rb`, `ni`, `iref` dropped (now `en_b ms1 en_b_bg ks_bg ks vdd`).
- **Task R P9 dropped:** the shared W side of `pmos_s2d_loads` and the shared E side of `pmos_s2d_load_cascodes`
  (8 Dec; l2-input-pad did not use them) do not fit the new structure; both cells have a closed single-row ring.
- **Back-annotation (sheet unchanged in W, L, finger W):** loads 4 x 6 um fingers as before; load cascodes s2d now 2
  islands of 5 um per device (was 1 finger of 10 um), d2s 2 x 15 um as the sheet; BG cascodes 2 x 6 um as before;
  start-up devices single fingers as before. End dummies are new in the s2d / d2s loads and load cascodes (narrow,
  vdd) and must be added to the sheets' dummy lists if the schematics carry dummies.

## Checks (each cell)

KLayout DRC 0, KLayout LVS match, negative LVS test fails, Magic DRC 0, netgen match (`pmos_build.py`,
`pmos_build.py --magic`). Latch-up, `scripts/l2_slot/lu_check.py --per-well` (claude/l2-slot), one n-well each:

| cell | LU.4 max (um) | LU.7 |
| --- | --- | --- |
| `pmos_s2d_loads` | 5.28 | 3.5 % |
| `pmos_d2s_loads` | 5.28 | 3.9 % |
| `pmos_s2d_load_cascodes` | 2.62 | 13.3 % |
| `pmos_d2s_load_cascodes` | 4.74 | 4.7 % |
| `pmos_bg_cascodes` | 2.01 | 15.7 % |
| `pmos_slot_misc` | 2.11 | 18.3 % |

Every other cell regenerates XOR-identical.

## Open points

- The load cascode cells are wider and flatter than before (one or two gate lines carry the whole W along x):
  s2d 39.12 x 9.98 (was 14.19 x 15.62), d2s 39.18 x 13.10 (was 20.34 x 20.62). Their width matches the loads they sit
  next to (45.12 / 32.40); a second line would halve the s2d cell's width at the cost of straps for lp / ln / dd.
- `pmos_slot_misc` is not placed by l2-slot's current frame list (its devices moved to l2-slot's own start-up cells);
  reworked as reviewed.
- The via-doubling post-pass of the main tree's finalize (coordinator, 9 Dec) was not in this worktree; these cells
  already land every terminal with 2 to 4 vias.
