# Retired primitives

Files of these cells stay here for reference. The generator no longer builds them (`nmos_arrays.PRIMITIVES`), and
`run_nmos.py all` no longer checks them.

| Cell | Retired | Replaced by | Why |
| --- | --- | --- | --- |
| `bd_rx_nmos` | 2026-12-13 (owner: "bd_rx_nmos MUST NOT BE A SEPARATE MACRO"; "absorb into an existing matched nmos array of bias_dist_pd") | `bd_nmos` (all three receivers' MN1 / MN2 in one array; owner OK relayed by the coordinator) | one receiver per cell, placed three times, was a separate macro per receiver. Built and checked once at 9556729f (19.68 x 10.60 um) |
| `bd_rx_nmos_sw` | 2026-12-13 (owner: "the switch transistor in bd_rx_nmos_sw has ABSOLUTELY NO BUSINESS TO BE IN THE GUARD RING") | MSN_x as single transistors outside any matched array (l2-slot) | a switch does not belong inside a matched array's guard ring. Built and checked once at 9556729f (19.68 x 14.04 um) |
| `oa_nsmall_slot` | 2026-12-09 (owner) | single transistors placed by l2-slot | l2-slot places MC10, MS2, SKS and MS3 as its own single transistors; no user left. Last checked state: d1847cd2, MC10 + MS2 on one `vbr` line, 24.24 x 6.64 um, all checks PASS |
| `nsw_rb_slot` | 2026-12-09 (owner) | single transistors placed by l2-slot | l2-slot places TGN, TDN and SPD as its own single transistors; no user left. Last checked state: d1847cd2, 7.60 x 10.36 um, all checks PASS |
| `nsink_s2d_el` | 2026-12-09 (owner) | `nsink_s2d_pad` | its 9 x 2 form served the 35 um side strip EL of the old wide input pad build, which is gone; the current input design (`s2d_slot`) uses only `nsink_s2d_pad` (l2-input-pad). Last checked state: d1847cd2, 22.96 x 82.20 um, all checks PASS |
| `nsink_s2d_narrow` | 2026-12-09 (owner) | `nsink_s2d_pad` | the same, for the old 37 um strip (6 x 3). Last checked state: d1847cd2, 29.32 x 56.44 um, all checks PASS |
| `bg_nsmall_slot` | 2026-12-09 (owner's second review: "lining up transistors of different width in an array makes no sense. Needs to be broken up") | single transistors placed by the l2 stage: MS2 (10 / 1), SKS (1 / 1), MS3 (0.5 / 2) | no two devices of the same size and gate are left to share a line |

Back in the build since 2026-12-09:

| Cell | Was retired | Now |
| --- | --- | --- |
| `nmirror_rb_slot` | 2026-12-03 (coordinator accepted `nmirror_tree_rb` at 6a567e6a; owner decision 3: SF separate from NI) | rebuilt after the owner's review of 9 Dec, which gave it layout instructions (SF at the array ends inside the dummies, dummies as narrow as SF, via strips over the full contact lines). Whether the slot uses it or `nmirror_tree_rb` (+ SF placed by l2) is the owner's call |
