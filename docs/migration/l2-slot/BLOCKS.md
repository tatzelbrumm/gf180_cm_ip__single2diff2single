# Phase 3 blocks (session l2-slot): layout follows sheets

The owner (2026-12-03): every layout cell above the primitives has a sheet of the same name and lives in
`macros/<block>/layout/`. Blocks are built only from accepted primitives plus routing, by
`scripts/l2_slot/p3block.py` with the router of `s16_core.py` (Metal1 to Metal3, 0.70 um grid). Rules:
`PRIMITIVE_RELAYOUT.md` section 5 (stretto rules 1-9). The LVS reference is the block's sheet netlist at claude/g2-slot
11839d6e, accepted with the dummies, written to `macros/<block>/netlist/lvs/<block>.cdl` / `.spice`.

Rerun (repository root, IIC-OSIC-TOOLS, `source .designinit`):

    python3 scripts/l2_slot/p3prims.py fetch                  # primitives at their accepted commits
    python3 scripts/l2_slot/p3block.py <checkout of claude/g2-slot 11839d6e> <block> all

## bias_dist_pd

| item | value |
| --- | --- |
| cell | `macros/bias_dist_pd/layout/bias_dist_pd.gds`, 180.24 x 32.1 um (5786 um2) |
| LVS reference | `macros/bias_dist_pd/netlist/lvs/bias_dist_pd.cdl` (sheet at 11839d6e: 20 devices + DPOL / DPOR / DPBL / DPBR) |
| KLayout DRC (PDK deck) | 0 |
| KLayout LVS | match |
| negative LVS (MPO0 W doubled in the reference) | fails as expected |
| Magic DRC / netgen | 0 / match |
| primitives | `l2s_p_w12l1nf2` (b7ad4fa8), `l2s_p_w1l1` (b7ad4fa8), `l2s_p_w4l1` (b7ad4fa8), `l2s_tsn` (b7ad4fa8), `pmos_dist_bg_cascodes` (f1a75251), `pmos_dist_bg_mirror` (f1a75251), `pmos_dist_oa_mirror` (f1a75251), `pmos_oa_cascodes` (f1a75251) |
| routing metal | Metal1 29 um2, Metal2 227 um2, Metal3 53 um2 |
| renders | `macros/bias_dist_pd/layout/render/bias_dist_pd.png` (whole, block ports labelled), `bias_dist_pd_detail.png` (switches and select, 140..180 um) |

Floorplan: one row of 25.1 um cells: OA mirror, OA cascodes, BG cascodes, BG mirror (mirrored so that its cb pins
face the cascodes), then the single transistors in two abutted columns (PBCV, PS0, PS1 | PS2, TSP, SPU, TSN). The
cells are 2.1 um (three tracks) apart, with 3.5 um margins; the ports are on the bottom edge.

Metal3 (owner: bias routing in Metal1 / Metal2, Metal3 only where needed). The router prefers Metal2 (cost 1 / 1.6)
over Metal3 (4 / 4); Metal2 pins are reached on Metal2 where the cells' own Metal2 leaves room. Metal3 is used for
the port stubs on the bottom edge (one per port, 15) and for short crossings and pin jogs where a cell's Metal2
blocks the pin. Per net, in um2: vpcl 4.67, d1 3.93, d2 3.28, cbv 3.25, selbg 3.24, d0 3.04, cb1 2.96, vdd 2.85, cb2 2.76, vpc_bg 2.34, co1 2.24, ivcm 1.91, cb0 1.85, iout0 1.83, co2 1.65, en1_b 1.59, en2_b 1.59, selbg_b 1.38, co0 1.26, vpg_bg 1.15, en0_b 0.75, iout1 0.71, vpg_oa 0.71, vpc_oa 0.69, iout2 0.65, vss 0.41.

Latch-up (`lu_check.py --per-well`, design manual 14.3.1, MV limits):

| region | rule | max distance to its tap (um; MV <= 15) | LU.7 tap contacts / gate area (>= 3 %) |
| --- | --- | --- | --- |
| n-well 1 (174.2, 4.4; 3.1 x 5.6 um) | LU.4 | 4.52 (ok) | 4.8 % (ok) |
| n-well 2 (165.8, 4.4; 4.6 x 7.6 um) | LU.4 | 6.52 (ok) | 2.8 % (< 3 %) |
| n-well 3 (174.2, 11.8; 3.1 x 2.6 um) | LU.4 | 1.52 (ok) | 19.4 % (ok) |
| n-well 4 (174.2, 16.3; 3.1 x 2.6 um) | LU.4 | 1.52 (ok) | 19.4 % (ok) |
| n-well 5 (165.8, 13.8; 3.1 x 5.6 um) | LU.4 | 4.52 (ok) | 4.8 % (ok) |
| n-well 6 (99.5, 4.4; 9.8 x 17.4 um) | LU.4 | 3.88 (ok) | 8.2 % (ok) |
| n-well 7 (165.8, 21.3; 3.1 x 5.6 um) | LU.4 | 4.52 (ok) | 4.8 % (ok) |
| n-well 8 (3.0, 4.4; 92.8 x 22.8 um) | LU.4 | 9.80 (ok) | 2.2 % (< 3 %) |
| n-well 9 (122.2, 4.4; 39.9 x 23.4 um) | LU.4 | 9.80 (ok) | 2.9 % (< 3 %) |
| n-well 10 (113.1, 4.4; 5.2 x 23.4 um) | LU.4 | 2.01 (ok) | 14.5 % (ok) |
| substrate | LU.3 | 1.52 (ok) | 19.4 % (ok) |

LU.3 / LU.4 hold everywhere. LU.7 (guideline, not coded) is under 3 % in the two mirror wells (OA 2.2 %, BG 2.9 %)
and PBCV's well (2.8 %). Each of these wells has its cell's single-row ring (owner: "double guard ring may be
excessive"). Reaching 3 % would need a second contact row or extra tap strips inside the arrays; I have not added
them. For the coordinator / owner.
