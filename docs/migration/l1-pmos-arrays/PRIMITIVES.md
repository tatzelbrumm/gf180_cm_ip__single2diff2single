# PMOS primitives (session l1-pmos-arrays)

Repository `tatzelbrumm/gf180_cm_ip__single2diff2single`, branch `claude/l1-pmos-arrays`. Generators in
`scripts/primitives/`: `pmos_draw.py` (this session's drawing core), `pmos_slot.py` (mirrors, tail rows, cascode
stacks, tubs, switch rows), `pmos_rework.py` (loads, load cascodes, BG cascodes, slot start-up; 9 Dec),
`pmos_dda.py` (DDA input pairs and tail sources; 9 Dec), `pmos_arrays.py` (the retired unit arrays),
`multivia.py` (via-doubling post-pass), `pmos_build.py` (builds and checks every cell). Outputs in
`macros/l1_pmos_primitives/`: **the delivered GDS files are `macros/l1_pmos_primitives/layout/<cell>.gds`**, the
reference netlists `macros/l1_pmos_primitives/netlist/schematic/<cell>.cdl` / `.spice`; retired cells in
`layout/retired/`.

```
export USER=root
python3 -I scripts/primitives/pmos_build.py                     # every delivered cell (not the retired ones)
python3 -I scripts/primitives/pmos_build.py pmos_dda_tails4      # one cell
python3 -I scripts/primitives/pmos_build.py --magic              # Magic DRC + netgen on the built cells
```

Per cell (one flat cell): `layout/<cell>.gds`, `layout/<cell>.json` (outline, pins, parameters, placement),
`netlist/schematic/<cell>.cdl` (KLayout LVS reference) and `.spice` (netgen), `verification/drc/`,
`verification/lvs/<cell>/`, `verification/lvs/<cell>_negative/`, `render/img/<cell>.png`.
**Outlines and every pin coordinate: `macros/l1_pmos_primitives/layout/OUTLINES.md`** (generated; the numbers
below are rounded from it). Check results: `macros/l1_pmos_primitives/verification/RESULTS.md`.

## Owner's review of 9 Dec 2026: what was done per item

The owner reviewed every GDS in `macros/l1_pmos_primitives/layout/` ("need massive revisions") and asked for shared
rules with the other l1 agents. **Not yet reviewed again by the owner.** Rules: skill
`.claude/skills/gate-line-mos-primitives/` (`SKILL.md` R1-R14 of `l1-nmos-arrays`, `pmos_gf180mcuD.md` of this
session). Details of the two restructurings: `REWORK_DDA.md` (unit arrays), `REWORK_LOADS.md` (loads, cascodes,
start-up).

**General items**
- *"more than just 1 via per connection where possible"*: every cell. `scripts/primitives/multivia.py` grows every lone
  Via1 into a row of up to 4 cuts or a 2 x 2 block where the spacing allows (post-pass in `finalize`); the new cells
  are drawn with 2-4 vias per terminal. Lone vias left per cell: `info["vias"]["left_single"]` in `layout/<cell>.json`.
- *"the pins do not have to be on top"* and (to the l2 agents) *"feel free to move the pins freely, even away from the
  boundaries"*: no Metal2 pin lines to the edges any more in the mirrors, tubs, loads, cascodes and DDA cells; a pin is
  a label on the pad / bus / gate line where the net is. The l2 agents were told (9 Dec) that pins are suggestions.
- *"the vertical metal2 connection within the guard ring between two horizontal abutted gates is okay. DO NOT REPLACE
  WITH ONLY POLY"*: kept in every gate-line cell (a poly-only trial on the mirrors was reverted the same hour).
- Owner (9 Dec, on the retired unit arrays): "Break up into separate-well input transistors, and transistor array in a
  common well, which is good in itself, but COMPLETELY MISPLACED if it adds distance to the input transistors of the
  DDA." So: all input transistors of one DDA in ONE pair block, nothing between them (`pmos_dda_pairs6` for the input
  pad's 6 units A1 A2 F1 F2 M1 M2, `pmos_dda_pairs4` for the output pad's 4); the tail array (`pmos_dda_tails6` / `4`)
  goes beside that block, never between input transistors. `pmos_dda_pairs2` / `tails2` retired (they served only a
  4 + 2 split of the input pad's units, which would separate M1 / M2 from the others).
- Latch-up decides the DDA tail cells' rings: with one-row rings and no tap strip their wells measured LU.7 1.4 to
  2.6 % and `pmos_dda_tails6` LU.4 18.1 um (> 15 um); hence the n+ tap strip between the stacks and two contact rows
  (tails6 9.53 um / 3.2 %, tails4 9.53 um / 3.9 %, tails2 one row 7.32 um / 3.1 %). Their gates are contacted at the west
  end only (DC bias `vbp`).
- Retired cells moved out of the review set: `layout/retired/` (`pmos_unit_array6`, `_array4`, `_array4_g53`,
  `d2s_units4`, `pmos_unit_stack6` / `4` / `2`, `pmos_oa_mirror`, `pmos_rb_tails`, `pmos_dist_bgv_cascode`,
  `pmos_bg_leg_cascodes`). They stay buildable by name.

**Second pass (owner, 9 Dec evening)**
- Rotated mirrors (`pmos_oa_core_mirror`, `pmos_dist_oa_mirror`, `pmos_dist_bg_mirror`, `pmos_bg_mirror`, retired
  `pmos_oa_mirror`): "get rid of the staggered ... vias", "get rid of the area to the right that was reserved for the
  vertical metal2 lines", "Make the horizontal metal1 lines go from end to end. make the pins (labels) metal1 and let
  the l2 layout agent figure out how to contact them with their metal2 routing." Done: every channel track runs from
  ring side to ring side (on an open side to the edge's margin), no Metal2 pads or vias at the track ends, the cells
  lose the 0.70 um-per-net pin area beside the gate line; pins are Metal1 labels (34/10) on the tracks (drains) and on
  the top gate head (gate). The Metal2 gate line over the heads inside the ring stays.
- `pmos_dist_oa_mirror`'s open west side (task R P1): the owner asked why it looks "sawed off" and, after the
  answer (it continues `pmos_oa_core_mirror`'s gate line; the narrow devices at its east end are the end dummies DER,
  4 x 1 um, D = S = B = vdd, gate vpg_oa): "keep it open, it's fine as a pair".
- `pmos_s2d_loads`: "make the horizontal dd, ln, lp metal1 lines equal length (for symmetry)": the three channel
  buses (Metal2) span the same x range (`gate_lines(equal_buses=True)`).
- `pmos_d2s_switches`, `pmos_s2d_pd_switches`, `pmos_slot_switches`: "need to get broken up": retired
  (`layout/retired/`); the l2 agents place their devices as single transistors (all `pfet_06v0`, bulk `vdd`):

  | cell | device: W / L um, source -> drain, gate |
  | --- | --- |
  | `pmos_s2d_pd_switches` | **retired** (`layout/retired/`, owner 9 Dec: broken up by the l2 agents): TPP 1 / 1, vcm -> voutp, en_3v3; TNP 1 / 1, vcm -> voutn, en_3v3; BPC 2 / 6, vdd -> vbpc, gate vbpc (diode) |
  | `pmos_d2s_switches` | **retired** (`layout/retired/`, owner 9 Dec: broken up by the l2 agents): XIEP 2 / 0.7, vdd -> en_b, en_hv; XSA 2 / 0.7, vdd -> a, en_hv; XSABP 1 / 0.7, vdd -> vabp, en_hv; XBPC 1 / 4, vdd -> vbpc, gate vbpc (diode) |
  | `pmos_slot_switches` | **retired** (`layout/retired/`, owner 9 Dec: broken up by the l2 agents): PS0..2 4 / 1, d<j> -> iout<j>, en<j>_b; SVPG 1 / 1, vdd -> vpg, en; SPG 1 / 1, vdd -> vpg_bg, en_bg; TSP 1 / 1, vpc_bg -> vpcl, selbg_b; SPU 1 / 1, vdd -> vpcl, selbg |

- `pmos_slot_misc`: "series connected transistors are good, l2 needs to break off the long single transistor": the
  cell keeps MS1B / MS1A in series on one L 50 gate; MS1 (vdd -> ks_bg, gate en_b_bg; drawn W 0.36 L 60 for the
  table's W 0.3 L 50) and TGP (W 1 L 1, iref -> ni, gate en_b_rb) are placed by the l2 agent. Ports now
  `en_b ms1 ks vdd`.
- `pmos_dda_pairs2` / `tails2` were retired because they only served a 4 + 2 split of the input pad's six units
  (A1, A2, F1, F2 | M1, M2), which would put distance between M1 / M2 and the other input transistors; restored at
  once if a 2-unit DDA is wanted.

**Receiver PMOS arrays of `bias_dist_pd` (13 Dec)**

Owner, 13 Dec 07:00 (via the coordinator): "The s16_bias_rx must get absorbed into matched transistor arrays on l1
level"; specs from `l2-slot` (sheet g2-slot `bias_dist_pd` 1c3f2489). One cell per receiver x: the legs PM_* of gate
line vpg_x plus the receiver's reference MPR_x (diode), W 24 L 4 as 4 islands of 6 um each; the legs' cascodes PC_*
(W 12 L 1 as 2 islands of 6 um) plus the receiver's cascode diode MPRC_x (D = G = vpc_x, S = vpg_x); the series nodes
c_* inside the cell. Generator `scripts/primitives/pmos_rx.py` (`rx_stack`).

Bottom to top: bus channel C0 (cascode drains, vpc_x); the cascode line (L 1), one poly segment per cascode gate net,
each with one 2 x 2-via gate head (the first at the west end, the middle ones in their segment's west gap, MPRC's at
the east end); channel C1 (c_*, vpg_x); mirror line A (L 4, drains down); an n+ tap strip with both mirror lines'
source rows on one Metal1 plate; mirror line B (drains up); channel C2 (c_*, vpg_x). The mirror islands stand in
the cascode islands' columns, line A with each column's cascode leg above it (template rule G18: mirror drain and
cascode source one node per column, the stubs merge), line B = line A turned by 180 degrees (every device's centroid at
the array centre). Gate heads of the mirror lines at both ends, joined by Metal2 inside the ring; the east line runs
on to the vpg_x buses of C1 and C2 (MPR's diode join; vpg_x pin). MPRC's drain bus vpc_x goes up to its gate head
(diode join; vpc_x pin). The c_* buses of C1 and C2 are tied by one Metal1 strap each at the west side (R3). Every
island stub is a full-width via strip (11 vias), gate heads 7 (mirror) / 4 (cascode) vias.

| cell | outline um | mirror lines A / B | cascode line (segments) | LU.4 / LU.7 |
| --- | --- | --- | --- | --- |
| `bd_rxh0_pmos` | 50.28 x 22.10 | X X Y Y R R / R R Y Y X X (X = PM_s2d, Y = PM_d2s, R = MPR_h0) | PC_s2d x2 (vpcl_s2d_hb) / PC_d2s x2 (vpcl_d2s_hb) / MPRC_h0 x2 (vpc_h0) | 5.28 um / 5.0 % |
| `bd_rxh1_pmos` | 35.26 x 20.12 | I I R R / R R I I (I = PM_irb_hb) | PC_irb_hb x2 (vpcl_irb_hb) / MPRC_h1 x2 (vpc_h1) | 5.06 um / 5.3 % |
| `bd_rxe_pmos` | 65.30 x 24.08 | I I S S D D R R / R R D D S S I I | PC_irb x2 (vpcl_irb_ext) / PC_s2d x2 / PC_d2s x2 / MPRC_e x2 (vpc_e) | 5.28 um / 4.8 % |

- Update the same day (g2-slot 2ccae785, owner: vcm from the bandgap only): H1 and E lose their ivcm leg
  (PM_ivcm_*, PC_ivcm_*, port ivcm); `bd_rxh0_pmos` unchanged.
- Dummies (for the sheets and the LVS reference), per cell: DM, D = S = B = vdd, G = vpg_x, W 4u L 4u nf 4 (four 1 um
  islands, one at each end of both mirror lines); DCW, D = S = B = vdd, G = the first cascode segment's gate (vpcl_s2d_hb
  / vpcl_irb_hb / vpcl_irb_ext), W 1u L 1u nf 1; DCE, D = S = B = vdd, G = vpc_x, W 1u L 1u nf 1.
- Pins (R10): vdd on the ring (Metal1); vpg_x on the east Metal2 gate line; vpc_x on its bus at the east end; the cascode
  drains on their C0 buses (Metal2 labels at the west ends); the vpcl_* on the cascode gate heads' Metal2 pads (just
  above C0). Coordinates: `layout/OUTLINES.md`.
- Checks: KLayout DRC 0, LVS match, negative test fails, Magic DRC 0, netgen match, for each; single-row ring.

**Narrow DDA variants for the input pad (13 Dec)**

Coordinator, owner's decision of 13 Dec: all six DDA input units (M1 M2 A1 A2 F1 F2) go into the input pad cell's free
left column, x 2.5..39.75 (37.25 um device keep-out) by about 131 um, together with `l1-passives`' narrow `deg_r6_ab`
(43.65 um). Limits: outline <= 37.0 um wide each, pairs + tails <= about 85 um high; same circuit, same quad grid. The
released `pmos_dda_pairs6` (41.64 x 28.52) and `pmos_dda_tails6` (40.12 x 42.58) stay as they are.

| cell | outline | how it is narrower | latch-up (`lu_check.py --per-well`) |
| --- | --- | --- | --- |
| `bd_rxh0_pmos` | `bias_dist_pd`, receiver H0 (13 Dec): PM_s2d / PM_d2s_iref_hb + MPR_h0 (common centroid), cascodes PC_* + MPRC_h0, c_* local | 50.28 x 22.10 | review, 13 Dec |
| `bd_rxh1_pmos` | `bias_dist_pd`, receiver H1: PM_irb_hb + MPR_h1, PC_irb_hb + MPRC_h1 (ivcm leg gone, g2-slot 2ccae785) | 35.26 x 20.12 | review, 13 Dec |
| `bd_rxe_pmos` | `bias_dist_pd`, receiver E: legs irb, s2d, d2s + MPR_e, cascodes + MPRC_e (ivcm leg gone, 2ccae785) | 65.30 x 24.08 | review, 13 Dec |
| `pmos_dda_pairs6_narrow` | 37.00 x 27.68 | each tub without a closed ring: one n+ tap strip (2 contact rows) on the side facing the other row, the outer source strips on Metal1 down onto it; the n-well 0.60 around the p+ COMP on the other sides; column pitch 6.30 (was 6.94); W / E margin 0.45 | each of the 12 tubs: LU.4 10.52 um, LU.7 3.9 % |
| `pmos_dda_tails6_narrow` | 36.72 x 45.08 | no ring sides on W / E (the n-well 0.60 beyond the end dummies); taps: N / S ring sides (3 contact rows) and the middle strip (4 rows); the middle source strips reach vdd through the end dummies' plates; column gap 0.36 (was 0.40); W / E margin 0.50 (Dualgate 0.40 beyond the gate heads, DV.8) | one well: LU.4 9.53 um, LU.7 3.3 % (2.0 % with two rows) |
| stacked, tails below pairs | 37.00 x 72.76 | `row_check.py --ns` | DRC 0, LVS match (nets kept apart) |

- Same devices, fingers and quad grid as the released cells: pairs W 20 L 1 as 2 x 10 um per tub, tails W 20 L 4 as
  4 x 5 um; column order (top / upper stack) u2 u3 u0 u1 u4 u5, (bottom / lower stack) u3 u2 u1 u0 u5 u4.
- W / E margins below the 0.85 um convention: the n-wells are 0.45 (pairs) / 0.50 um (tails) inside the outline on
  those sides, so a neighbour's n-well on another potential must keep 1.70 um from them (1.25 / 1.20 um from the
  outline); N / S keep 0.85, so the two cells stack at their outlines.
- Ports as the released cells; pins (Metal2 labels on 4-via pads, `vdd` Metal1 on the ring): `layout/OUTLINES.md`.
- Checks: KLayout DRC 0, LVS match, negative test fails, Magic DRC 0, netgen match, for each.

**Per cell**

| cell (owner's note) | done |
| --- | --- |
| `d2s_ptails2` ("looks okay") | vias only |
| `d2s_units4` ("what is this for?!?") | `l2-output-pad`'s 4-unit DDA input array of the output pad (units XA, XB, XC1, XC2) with a 54 um resistor channel, built here on its call. Retired; replaced by `pmos_dda_pairs4` + `pmos_dda_tails4` |
| `l2s_su_bg` ("looks okay") | vias only |
| `pmos_bg_cascodes` (vpc_bg in the middle, ca/g and cb/vpg_bg halves mirror symmetric under a vertical flip, vias) | redrawn: PAC below, PBC above on 2 common gate fingers, the vpc_bg strap in the middle, the halves mirror images |
| `pmos_bg_leg_cascodes` (vias) | retired since 3 Dec (-> `pmos_dist_bg_cascodes`); moved to `layout/retired/` |
| `pmos_d2s_bias_tails`, `pmos_s2d_bias_tails` (vias) | vias |
| `pmos_d2s_classab_tubs` (shorten RP2_d metal2 n shape) | RP2's diode joined in Metal1; no pin lines; all pins on pads |
| `pmos_d2s_load_cascodes` (rotate 90, vbpc in the vertical centre, mirror symmetric about the vertical centre line, vias) | redrawn: two gate lines, each PCL / vbpc head / PCR, vbpc down the centre, PCR the mirror image of PCL |
| `pmos_d2s_loads` (rotate 90, poly by abutment, vias) | redrawn: two gate lines `PL PR PR PL` / `PR PL PL PR` |
| `pmos_d2s_switches` (l2 breaks up the array, vias) | vias; the cell stays until the l2 agents place single transistors |
| `pmos_dist_bg_mirror` (no vertical cbv, cb0..2 wires, vias) | pin lines removed (pads at the track ends), vias |
| `pmos_dist_bgv_cascode` (vias) | retired since 3 Dec (l2-slot's single transistor); moved to `layout/retired/` |
| `pmos_dist_oa_mirror` (no vertical vpg_oa, co0..2 wires, vias) | pin lines removed, vias; the Metal2 gate line over the heads inside the ring stays |
| `pmos_oa_core_mirror` (no vertical vpg_oa, c2, c8 lines, vias) | same |
| `pmos_oa_mirror` (no vertical c2, c8, co0..2 lines, vias) | retired since 3 Dec; rebuilt the same way, moved to `layout/retired/` |
| `pmos_rb_tails` (vias) | retired since 3 Dec (-> `pmos_tree_mirror` + `pmos_vcm_tail`); moved to `layout/retired/` |
| `pmos_s2d_load_cascodes` (rotate for gate abutment, vias) | redrawn: one gate line `LPC LNC DC DC LNC LPC` |
| `pmos_s2d_loads` (rotate 90, poly by abutment, vias, no vertical vcmfb / dd / lp / ln wires, narrower end dummies, no duplicate horizontal Metal1) | redrawn: two gate lines of 6 um islands, common centroid, one shared drain channel, 1 um end dummies |
| `pmos_s2d_pd_switches`, `pmos_slot_switches` (l2 breaks up the array) | vias; the cells stay until the l2 agents place single transistors |
| `pmos_slot_misc` (rotate 90, stack long transistors vertically, gate abutment, vias, small transistor out) | redrawn: MS1 below, MS1B / MS1A on one L 50 gate above; TGP out (l2 places it; ports `iref`, `ni`, `en_b_rb` dropped) |
| `pmos_dist_bg_switches` | no such cell on any branch (asked) |
| `pmos_oa_cascodes` (vias; "l2 agent should be allowed to remove the vertical metal2 interconnect stubs") | vias; the stubs may be removed by l2 |
| `pmos_rb_tubs`, `pmos_tree_mirror`, `pmos_vcm_tail` (vias) | vias |
| input pairs / unit arrays ("the degraded differential input pairs must be close together and match. the stacks combining input transistors and cascoded sources must be broken up into separate primitives"; "the large gap makes absolutely no sense"; unit stacks: no long vertical Metal2 lines at the sides) | new `pmos_dda_pairs6` / `4` / `2` (one tub per input device, each unit's a and b on a diagonal of a 2 x 2 quad with its partner unit, no gap) and `pmos_dda_tails6` / `4` / `2` (one n-well, gate lines on vbp, tap strip between the stacks, same column order); the seven old unit cells retired |

## 0. Conventions (common with `l1-nmos-arrays`, agreed by reading their `PRIMITIVES.md` on `migration`)

- **Outline** = a box on `PR_bndry` (0/0), the same box on Dualgate (55/0), origin at its lower-left corner. Every
  n-well is at least **0.85 um inside** the outline (half of NW.2b_MV 1.70 um): any two of these cells can abut on
  their outlines without a well-spacing violation, and an abutted NMOS cell of `l1-nmos-arrays` (p+ ring 0.40 um
  inside its outline) keeps DF.16/DF.17 to these n-wells.
- **Layers:** COMP, Poly2, Pplus, Nplus, Nwell, Dualgate, Contact, Metal1, Via1, Metal2, PR_bndry. **No Via2 and no
  Metal3 to Metal5.** No deep n-well, no V5_XTOR. Device `pfet_06v0` everywhere.
- **Pins (since the owner's review of 9 Dec):** a label (Metal2 36/10, Metal1 34/10) on the pad, bus or gate line
  where the net is, inside the cell; no Metal2 line to an edge just to offer a pin. The pins are suggestions: the l2
  agents move them freely. Cells built before (the switch rows, tails, cascode stacks) still have some Metal2 pin lines
  ending 0.14 um inside the N / S edge; the l2 agents may shorten or remove them. The n-well rings (`vdd`) are Metal1,
  label on 34/10.
- **Guard rings:** every n-well has a closed n+ ring (COMP 0.36 um, contacts at 0.5 um pitch, Metal1 over it),
  0.40 um from the device COMP. The ring of an input tub is the device's source (bulk = source); all other rings
  are `vdd`. Rings are inside the outline, not on it; neighbours share wells by placing cells so that their `vdd`
  wells overlap (equal potential), not by opening ring sides (not offered here; the NMOS cells offer it).
- **LVS:** the PDK's KLayout deck with `check_ports=true` and `combine=true` (fingers combine into one device on
  both sides). Dummies are real devices in the reference netlist.

| Cell | Use | Size um | Section |
| --- | --- | --- | --- |
| `pmos_unit_array6` | **retired** (`layout/retired/`): input pad, 6 units with resistor channel | 50.30 x 117.28 | 1 |
| `pmos_unit_array4` | **retired** (`layout/retired/`): output pad, 4 units with resistor channel | 36.42 x 117.28 | 1 |
| `pmos_unit_array4_g53` | **retired** (`layout/retired/`): input pad (`l2-input-pad`'s integration form, 53 um channel for `deg_r4_ab`), tail rings with two contact rows | 37.42 x 125.78 | 1 |
| `pmos_unit_stack6` | **retired** (`layout/retired/`): 6 units, compact (no channel) | 50.30 x 68.58 | 1b |
| `pmos_unit_stack4` | **retired** (`layout/retired/`): 4 units, compact | 36.42 x 68.58 | 1b |
| `pmos_unit_stack2` | **retired** (`layout/retired/`): 2 units, compact | 22.54 x 68.58 | 1b |
| `pmos_dda_pairs6` | DDA input pairs, one tub per device, units as 2 x 2 quads, no gap (9 Dec), 6 units | 41.64 x 28.52 | review, `REWORK_DDA.md` |
| `pmos_dda_tails6` | DDA tail sources Ta / Tb, one n-well, gate lines on vbp (9 Dec), 6 units | 40.12 x 42.58 | review, `REWORK_DDA.md` |
| `pmos_dda_pairs6_narrow` | input pad (13 Dec, owner: all six DDA units in the pad's free left column): `pmos_dda_pairs6` narrowed, tubs with one inner tap strip, W / E margin 0.45 | 37.0 x 27.68 | review, 13 Dec |
| `pmos_dda_tails6_narrow` | input pad (13 Dec): `pmos_dda_tails6` narrowed, no W / E ring sides, gap 0.36, taps N / S (3 rows) + strip (4 rows), W / E margin 0.50 | 36.72 x 45.08 | review, 13 Dec |
| `pmos_dda_pairs4` | DDA input pairs, one tub per device, units as 2 x 2 quads, no gap (9 Dec), 4 units | 27.76 x 28.52 | review, `REWORK_DDA.md` |
| `pmos_dda_tails4` | DDA tail sources Ta / Tb, one n-well, gate lines on vbp (9 Dec), 4 units | 29.32 x 42.58 | review, `REWORK_DDA.md` |
| `pmos_dda_pairs2` | **retired** (`layout/retired/`, owner 9 Dec: one pair block per DDA): DDA input pairs, one tub per device, units as 2 x 2 quads, no gap (9 Dec), 2 units | 13.88 x 28.52 | review, `REWORK_DDA.md` |
| `pmos_dda_tails2` | **retired** (`layout/retired/`, owner 9 Dec: one pair block per DDA): DDA tail sources Ta / Tb, one n-well, gate lines on vbp (9 Dec), 2 units | 17.52 x 41.58 | review, `REWORK_DDA.md` |
| `pmos_oa_mirror` | **retired** (`layout/retired/`): slot: OA mirror + distribution legs | 125.06 x 26.32 | 2 |
| `pmos_oa_core_mirror` | `oa_core_pd`: P0, P2, P8 (rotated, abutted gates; two-row ring; E side open, task R P1) | 23.55 x 25.46 | 9, 10 |
| `pmos_dist_oa_mirror` | `bias_dist_pd`: PO0..2 (rotated, abutted gates; two-row ring; W side open, continues `pmos_oa_core_mirror`'s gate line, task R P1; E side shared with `pmos_oa_cascodes`, P9) | 89.16 x 25.46 | 9, 10 |
| `pmos_oa_cascodes` | `bias_dist_pd`: POC0..2 (3 rows on 5 common vertical gate fingers; P8C, P0C, P2C single transistors, l2-slot; pins N / S, W and E sides shared, P9) | 9.62 x 20.2 | 3, 9, 10 |
| `pmos_dist_bg_mirror` | `bias_dist_pd`: BG legs PB0..2, PBV (rotated, abutted gates; two-row ring; E side shared, placed R180, P9) | 41.12 x 26.08 | 9, 10 |
| `pmos_dist_bg_cascodes` | `bias_dist_pd`: PBC0..2 (gate `vpcl`, common gate fingers; pins N / S, W and E sides shared without contacts, P9) | 5.06 x 26.2 | 9, 10 |
| `pmos_dist_bgv_cascode` | **retired** (`layout/retired/`): `bias_dist_pd`: PBCV | 6.94 x 11.30 | 9 |
| `pmos_s2d_loads` | input pad: LP, D, LN; two gate lines (owner's review 9 Dec) | 45.12 x 15.5 | 4, review |
| `pmos_s2d_load_cascodes` | input pad: LPC, DC, LNC; one gate line (9 Dec) | 39.12 x 9.98 | 4, review |
| `pmos_d2s_loads` | output pad: PL, PR; two gate lines (9 Dec) | 32.4 x 14.84 | 4, review |
| `pmos_d2s_load_cascodes` | output pad: PCL, PCR; vbpc in the vertical centre, halves mirrored (9 Dec) | 39.18 x 13.1 | 4, review |
| `pmos_s2d_bias_tails` | input pad: BP, PBN, PBNC (gap 1.0, task R P5) | 22.72 x 22.52 | 5, 10 |
| `pmos_d2s_bias_tails` | output pad: BP, PBN, PBNC (gap 1.0, task R P5) | 22.72 x 22.52 | 5, 10 |
| `d2s_ptails2` | output pad (`l2-output-pad`'s call, built here): PABN, PCN2 (gap 1.0, task R P5) | 21.72 x 22.52 | 10 |
| `d2s_units4` | **retired** (`layout/retired/`): output pad (`l2-output-pad`'s call, built here): 4 units, r_gap 54, tail rings two rows on the left / right sides (task R P8b) | 37.42 x 124.78 | 10 |
| `pmos_rb_tails` | **retired** (`layout/retired/`): slot replica: BP, BT, PBNC (v3) | 23.48 x 22.52 | 5 |
| `pmos_tree_mirror` | `bias_tree_rb`: BP, PBNC, dummy MDPBN (E side open, task R P2) | 11.96 x 22.52 | 9, 10 |
| `pmos_vcm_tail` | `vcm_rb`: BT, dummies MDT0, MDT1 (W side open, continues `pmos_tree_mirror`'s gate line, task R P2) | 14.96 x 22.52 | 9, 10 |
| `pmos_rb_tubs` | `vcm_rb`: BA, BB in one n-well on `bt`, fingers A B B A (task R P7) | 9.98 x 14.74 | 6, 10 |
| `pmos_bg_mirror` | `s16_bg` (`bg_core_pd`): PA, PB (rotated, abutted gates) | 24.96 x 23.84 | 7, 9 |
| `pmos_bg_cascodes` | `s16_bg` (`bg_core_pd`): PBC, PAC (gate `vpc_bg`, common gate fingers); vpc_bg strap in the middle, halves mirrored (9 Dec) | 6.94 x 17.42 | 7, 9, review |
| `l2s_su_bg` | `bg_core_pd`: start-up MS1A, MS1B (W 0.36 L 30 each) under one 30 um gate; `l2-slot`'s cell, relaid here | 34.42 x 6.92 | 9 |
| `pmos_bg_leg_cascodes` | **retired** (`layout/retired/`): files of `ff6264e` kept | 16.94 x 11.62 | 7 |
| `pmos_s2d_pd_switches` | input pad: TPP, TNP, BPC; **to be broken up by the l2 agents** (owner, 9 Dec): a staging cell, not a primitive | 16.19 x 9.0 | 8 |
| `pmos_d2s_switches` | output pad: XIEP, XSA, XSABP, XBPC; **to be broken up by the l2 agents** (owner, 9 Dec): a staging cell, not a primitive | 17.56 x 8.22 | 8 |
| `pmos_d2s_classab_tubs` | output pad class-AB: FPL, ABP, RP2 (own n-wells) | 16.26 x 12.26 | 6 |
| `pmos_slot_switches` | slot: PS0..2, SVPG, SPG, TSP, SPU; **to be broken up by the l2 agents** (owner, 9 Dec): a staging cell, not a primitive | 24.7 x 9.32 | 8 |
| `pmos_slot_misc` | slot: start-up MS1A, MS1B, MS1 (L 50 / 60), TGP; long devices stacked, TGP out (9 Dec) | 65.58 x 7.16 | 8, review |

All slot cells are below 33 um high (strip under `papst_text`).

## 1. `pmos_unit_array6` / `pmos_unit_array4`: unit arrays with the resistor channel

The PMOS devices of N units `unit_r2` (`s2d_units.spice` of `claude/g2-input-pad`, `units.spice` of
`claude/g2-output-pad`): input pair Ma (gate `gp`, drain `y`, source = bulk = `sa`) and Mb (`gn`, `x`, `sb`),
W 20 L 1, 2 fingers, **each in an n-well of its own on its source** (tub, n+ ring = source); split tails Ta (drain
`sa`) and Tb (drain `sb`), gate `vbp`, source = bulk = `vdd`, W 20 **L 4 in both pads** (coordinator, 2026-12-01
17:12). Pins per unit: `u<i>_gp`, `_gn`, `_x`, `_y`, `_sa`, `_sb`; shared `vdd`, `vbp`.

![pmos_unit_array6](../../../macros/l1_pmos_primitives/render/img/pmos_unit_array6.png)

One column per unit, pitch 6.94 um (tub n-well 5.24 + 1.70); all columns drawn alike, the lower half the mirror
image of the upper. Top to bottom: tub row (2 fingers 10 x 1 um, gate strap and drain exit on the outer side),
1.70 um, tail row (one n-well `vdd`, 4 horizontal fingers of 5 x 4 um per tail, continuous `vbp` gate bars, a 1 um
dummy at each end), **free channel 46.5 um** (parameter `r_gap`, fits `deg_r6` / `deg_r4` of `l1-passives`), and
the mirror image. The upper sources end on the channel's top edge, the lower ones on its bottom edge (inside pins,
see `OUTLINES.md`); `vdd` / `vbp` lines cross the channel at both ends.

Common centroid: a unit's a and b are in the same column, one in each half (no a/b mismatch from an x gradient);
units in pairs `(u0, u1)`, `(u2, u3)`, `(u4, u5)` on mirror columns with opposite halves (a y gradient cancels in
each pair's sum, every pair's centroid is the array centre); pair (u0, u1) innermost. Column order 6 units
`u4 u2 u0 | u1 u3 u5`, left half a up, right half b up. Suggested roles: input pad `A1, A2` = `u0, u1`, `F1, F2` =
`u2, u3`, `M1, M2` = `u4, u5`; output pad `XA, XB` = `u0, u1`, `XC1, XC2` = `u2, u3`.

**Resistors:** `l1-passives` made `deg_r6_ab` (42.20 x 45.29 um) and `deg_r4_ab` (31.00 x 44.09 um) for this
channel (branch `claude/l1-passives` c80d8d2): one end of each resistor (`a_u`) on their top edge, the other (`b_u`)
on their bottom edge, units interchangeable. They fit the channel (45.46 / 31.58 um wide between the `vdd` / `vbp`
lines, 46.5 um high, no p+ implant of these cells inside it); the integration routes the upper source pins to the
`a` pins and the lower ones to the `b` pins (a resistor has no orientation, so `sa` / `sb` may go to either end).

Differences from the tables (layout decides): tails as 4 fingers of 5 um (tables: 2 of 10 um, which do not fit the
column); no BP / PBN in the tail rows (they are in section 5, drawn identically).

### `pmos_unit_array4_g53`: second contact row on the tail rings (2026-12-03)

`l2-input-pad` generates `pmos_unit_array4_g53` with `unit_array(n_units=4, l_tail=4.0, r_gap=53.0, sub_ring=False)`
(its `gen_prims.py`, pinned 616fa52a; 36.42 x 123.78 um). Its per-well latch-up check gave LU.7 2.9 % in the two tail
wells (`lu_check.py --per-well`, `claude/l2-slot` eea9710f). Owner (migration 1e1e840c): "second contact row" where
LU.7 < 3 %. `unit_array` has a `tail_ring_rows` option (default 1, every other cell XOR-identical); this build uses
2 on the two tail-well rings only (COMP 0.86 um, two contact rows); the eight tub rings keep one row.

| | before (616fa52a; reproduced here XOR-identical with one row) | now |
| --- | --- | --- |
| size | 36.42 x 123.78 um | **37.42 x 125.78 um** |
| tail wells, LU.4 / LU.7 | 9.53 um / 2.9 % | 9.53 um / **6.0 %** |
| tub wells (8), LU.4 / LU.7 | 1.84 um / 15.5 % | unchanged |
| resistor channel | (2.42, 35.39) - (34.00, 88.39) | (2.92, 36.39) - (34.50, 89.39), same 31.58 x 53.00 um |

Pin moves (origin at the outline's lower-left corner, as before): every pin +0.50 um in x; the bottom-edge g / d pins
(8) keep their y, the top-edge g / d pins (8) move +2.00 um in y, the channel-edge `s` pins (8) and `vbp` (2) +1.00
um; the `vdd` lines sit on the wider ring sides: x +0.25 (left) and +0.75 (right), y +1.00. Coordinates in
`OUTLINES.md`. Checks: KLayout DRC 0, KLayout LVS match, negative test (`u1_x` / `u1_y`) fails, Magic DRC 0, netgen
match.

## 1b. `pmos_unit_stack6` / `4` / `2`: the compact unit arrays (no channel)

For the pads' free zone (coordinator, 17:12 to 17:29: strip 37.25 x 137 um plus bands 32.75 um wide). Same devices
as section 1. Per column: an upper tub, a **tail stack** of 8 horizontal fingers in one n-well for the whole row
(lower tail fingers 1 to 4, upper tail 5 to 8, sharing the middle source strip), a mirrored lower tub. **Every
tub's gate, drain and source pins are on its outer edge** (N for the upper, S for the lower tubs; the source line
runs over the tub's own ring); `vdd` / `vbp` lines at both row ends reach both edges.

A unit's a and b are in the **same half** on mirror columns; its pair partner has a and b in the other half,
swapped (cross-coupled quad). Order (upper / lower per column): stack6 `u4a u2a u0a u0b u2b u4b` /
`u5b u3b u1b u1a u3a u5a`; stack4 `u2a u0a u0b u2b` / `u3b u1b u1a u3a`; stack2 `u0a u0b` / `u1b u1a`.
**Matching given up against section 1:** a unit's own a and b now see an x gradient (one column step apart per
position), which cancels in each pair's sum, not per unit; pair centroids stay at the array centre. **Gained:**
each unit's `sa` and `sb` are on one edge, as `l1-passives`' one-sided resistor arrays need (one block above for
u0, u2, u4, one below for u1, u3, u5).

![pmos_unit_stack4](../../../macros/l1_pmos_primitives/render/img/pmos_unit_stack4.png)

**Expected effect on offset** (for a mismatch / gradient back-annotation by `g2-input-pad`): random mismatch is
unchanged (same devices, same surroundings). A linear gradient of a device parameter, e.g. dVth/dx = g, gives each
unit a systematic input offset eps_u = g * dx_u, with dx_u the distance between its a and b columns: 6.94 um for
the innermost pair (u0, u1), 20.82 um for (u2, u3), 34.70 um for (u4, u5); the partner unit has -eps_u, so the sum
over a pair is 0 to first order. The DDA balances on the sum of all signal units' offsets (2u = 2(vin - vref) +
sum of eps over A1, A2, F1, F2; M1 + M2 set the common mode), so with A1/A2 and F1/F2 assigned as pairs the
output offset from a linear gradient is 0, as in section 1; what remains is the second order (a quadratic gradient
over the pair distance) and a tail-current difference between a and b of one unit (its two tails are also dx_u
apart), which skews that unit's transfer slightly. Neither is quantified here (inferred, not simulated); a
gradient or mismatch Monte Carlo by `g2-input-pad` with these dx_u would settle it. In section 1 the per-unit term was 0 in x and cancelled pairwise in y; here it cancels pairwise
in x and is 0 in y.

**Resistors:** one-sided blocks of `l1-passives` (branch `claude/l1-passives` a2d5dd9) fit above and below:
`deg_r3` (3 units, 26.60 x 43.49 um, all pins on its top edge; mirrored in y for the block above) and `deg_r2`
(2 units, 21.00 x 42.89 um). Units u0, u2, u4 (pins on the N edge) to the block above, u1, u3, u5 to the block below.
`l1-passives` notes that the two blocks are about 40 um apart, so resistor matching across them is only that of
two blocks (common centroid holds inside each).

In the input pad's strip (37.25 x 137): stack4 (A1, A2, F1, F2) 36.42 x 68.58 fits; stack2 (M1, M2) 22.54 x 68.58
does not fit below it with routing room, nor in the 32.75 x 54.75 / 32.75 x 35 bands.

## 2. `pmos_oa_mirror`: Oguey-Aebischer mirror with the distribution legs (slot)

**Retired by the repartition of 2026-12-03 (section 9):** split into `pmos_oa_core_mirror` and `pmos_dist_oa_mirror`,
same style. The cell stays buildable, and its files stay, until `l2-slot`'s blocks are accepted.

**Re-laid out 2026-12-03, in two steps** (owner: "rotate transistors so gates are connected by abutment",
`docs/launch/PRIMITIVE_RELAYOUT_TASK.md`; then "maybe put source contacts on the outside, if connected to well tap,
and wiring in the middle of the array to avoid duplication"). Generator `rot_mirror` in `pmos_slot.py`. Same
devices, nets, cell name and ports as before. Sizes `claude/g2-slot` DEVICES.md v1: unit W 4 L 4, 1 finger; gate
`vpg`, source = bulk `vdd`. P0 1 unit (diode, drain `vpg`), P2 2 (`c2`), P8 8 (`c8`), PO0, PO1, PO2 20 each
(`co0..2`).

The transistors are rotated: gates horizontal. 19 columns (COMP 4 um wide) in two rows; per column and row one slot
of 2 fingers, S G D G S stacked in y. **Each of the 4 gate fingers is one poly bar through all 19 columns and the two
end dummies**, contacted only at the two row ends (no gate metal between the transistors).

- **Sources on the outside, on the well tap:** the outer source strip of each row (bottom of the lower row, top of
  the upper row) is joined in Metal1 to the n+ ring along the whole row; the inner source strips are Metal1 buses to
  the ring's sides.
- **Wiring in the middle:** one channel between the two rows holds one Metal1 track per drain net (`vpg`, `c2`,
  `c8`, `co0..2`, 6 tracks). Each drain goes right into the gap between columns and on Metal2 up (lower row) or down
  (upper row) to its track; the pin lines start on the tracks at the right end. Before, each row of slots had its own
  channel (below / above the array, 5 + 5 tracks) and net lines at the right end joined the two.

Placement (upper row on top; point-symmetric about the centre column):

```
  PO2   PO1   PO2   PO0   PO2   PO0   PO1    P8   PO1  P0+d   PO0   PO2   PO0   PO2   PO1    P8   PO1   PO0   DUM
  DUM   PO0   PO1    P8   PO1   PO2   PO0   PO2   PO0    P2   PO1    P8   PO1   PO0   PO2   PO0   PO2   PO1   PO2
```

Centre column: lower slot P2; upper slot P0 on the outer finger (source on the ring) and on the inner finger a dummy
with drain, gate and source on `vpg` (its inner source strip is cut from the `vdd` bus and goes onto P0's drain line)
because the gate bar is continuous. `DUM`: one dummy slot pair (drain tied to `vdd`) at the outermost positions,
filling the 2 x 18 grid. End dummies 1 um wide at both row ends, as in the tail rows.

| | Size |
| --- | --- |
| Before (3 rows of vertical fingers, gates joined per row in Metal1) | 126.78 x 29.00 um (3677 um2) |
| Rotated, 4 fingers per column, drain channels below and above | 125.06 x 28.50 um (3564 um2) |
| **Now: 2 rows of 2 fingers, sources on the ring, one drain channel in the middle** | **125.06 x 26.32 um (3292 um2)** |

Pins N: `vpg` at the left end (x 1.95), `c2`, `co0`, `co1`, `c8`, `co2` at the right end (x 120.27 to 123.07, pitch
0.70), all at y 25.98; `vdd` on the ring. Checks: KLayout DRC 0, KLayout LVS match, negative test (`c2` / `c8`
swapped) fails, Magic DRC 0, netgen "Circuits match uniquely".

![pmos_oa_mirror](../../../macros/l1_pmos_primitives/render/img/pmos_oa_mirror.png)

Zoom on the left end (the four gate bars running through the columns, their heads with contacts, the outer source
strips on the ring, the drain channel between the rows with the `vpg` track reaching the gate line):

![pmos_oa_mirror detail](../../../macros/l1_pmos_primitives/render/img/pmos_oa_mirror_detail.png)

## 3. `pmos_oa_cascodes` (slot)

**Repartition of 2026-12-03 (section 9):** P8C left the cell too (a single transistor placed by `l2-slot`, like
P0C / P2C); the cell holds POC0..2 only, gate port `vpc_oa`, 11.50 x 19.10 um. The text below is the version with P8C.

**Re-laid out 2026-12-03, in two steps** (owner: "abut gates, maybe rotate transistors, break out small
transistors"; then "should actually be rotated back 90 degrees for better aspect ratio"). Generator `gate_stack` in
`pmos_slot.py`. Gate `vpc`, bulk `vdd`, L 1.

- **Broken out (leave the cell):** P0C (W 1 L 1, diode: drain = gate `vpc`, source `vpg`) and P2C (W 2 L 1, source
  `c2`, drain `vbr`), to be placed by the integration at stretto level as single transistors. With them the ports
  `vpg`, `c2` and `vbr` leave the cell; all other ports are unchanged.
- **Gates vertical again, abutted by stacking:** the four devices are rows, bottom to top POC0, POC1, P8C, POC2, on
  **5 common vertical gate fingers: each finger is one poly line through all four rows**, joined by one poly strap
  with contacts above the top row (no gate metal between the transistors). POC0..2: 5 fingers of 4 um (as before);
  **P8C: 5 fingers of 1.6 um (W 8, was 2 fingers of 4 um)**, so that it shares the 5 gate fingers; to be noted in the
  schematic. Sources leave on the W edge (Metal1 bar below the row, Via1, Metal2), drains on the E edge (Metal2 in the
  gap above the row), the gate on the N edge.

| | Devices | Size |
| --- | --- | --- |
| Before (`device_row`, 6 devices, gate straps joined in Metal1) | POC0..2, P8C, P0C, P2C | 41.38 x 9.62 um (398 um2) |
| Rotated (`rot_row`, 17 single-finger transistors on one horizontal gate bar) | POC0..2, P8C | 79.12 x 5.42 um (429 um2) |
| **Now (`gate_stack`, 4 rows on 5 vertical gate fingers)** | POC0..2, P8C | **11.50 x 21.60 um (248 um2)** |

Pins: W edge (x 0.34): `co0` (y 1.86), `co1` (6.76), `c8` (11.66), `co2` (14.16); E edge (x 11.16): `d0` (6.70),
`d1` (11.60), `vnc` (14.10), `d2` (19.00); N edge: `vpc` (x 1.95); `vdd` on the ring. Checks: KLayout DRC 0, KLayout
LVS match (POC0..2 W 20, P8C W 8), negative test (`d0` / `vnc` swapped) fails, Magic DRC 0, netgen "Circuits match
uniquely".

![pmos_oa_cascodes](../../../macros/l1_pmos_primitives/render/img/pmos_oa_cascodes.png)

Zoom on the top two rows (the five gate fingers running from the P8C row through POC2 into the strap, the `vpc` pin):

![pmos_oa_cascodes detail](../../../macros/l1_pmos_primitives/render/img/pmos_oa_cascodes_detail.png)

## 4. Pad loads and load cascodes

| Cell | Devices | Layout |
| --- | --- | --- |
| `pmos_s2d_loads` | LP, LN, D (CMFB diode): W 24 L 4, gate `vcmfb`, drains `lp`, `ln`, `dd` | `mirror_array`, 4 fingers of 6 um, 2 x 3 slots `LN D LP` / `LP D LN` (D in the middle, LP / LN on the diagonals) |
| `pmos_s2d_load_cascodes` | LPC, DC, LNC: W 10 L 2, gate `vbpc`, sources `lp`, `dd`, `ln`, drains `voutp`, `vcmfb`, `voutn` | `device_row` |
| `pmos_d2s_loads` | PL, PR: W 24 L 4, gate `l2`, drains `pl`, `pr` | `mirror_array`, 2 x 2 cross-coupled |
| `pmos_d2s_load_cascodes` | PCL (drain `l2`), PCR (drain `a`): W 30 L 3, 2 x 15 um, gate `vbpc` | `device_row` |

Input loads drawn as 4 fingers of 6 um (table: 2 of 12), so both pads use the same load fingers.

![pmos_s2d_loads](../../../macros/l1_pmos_primitives/render/img/pmos_s2d_loads.png)

## 5. Tail rows: pad bias trees, slot replica tails

`tail_row`: current sources drawn **exactly like the unit tails** (horizontal gates, 4 fingers, continuous `vbp`
bars, source buses to the n+ ring, 1 um end dummies at the regular distance), so BP and PBN match the unit tails
in finger width, length, orientation and current direction (match group T). `pmos_s2d_bias_tails` and
`pmos_d2s_bias_tails`: BP (5 um fingers, diode on `vbp`), PBN (5, `vbn`), PBNC (2, `vbnc`), L 4. `pmos_rb_tails`
(slot, `g2-slot` DEVICES.md v3, `pad_ref_rb.spice`): BP (2, diode), BT (5, `bt`, the pad's unit tail), PBNC (2);
TR of v1/v2 dropped. Drains on the S edge, `vbp` on the N edge.

## 6. Tub rows: `pmos_rb_tubs` (slot replica OTA pair, v3), `pmos_d2s_classab_tubs` (output pad)

`tub_row`: devices with bulk = source, each in its own n-well with an n+ ring = source, drawn like the unit's input
tubs: BA (gate `ivcm`, drain `bd`) and BB (diode on `vcm`), both sources `bt` (pins `BA_s`, `BB_s`, joined by the
integration). Pins per device terminal (`<dev>_g`, `_d`, `_s`). v1/v2 also had MR, SU, SL1, SL2 (dropped in v3).
`pmos_d2s_classab_tubs`: the output pad's class-AB PMOS with bulk = source (match group G8: ABP ~ RP2, FPL a copy):
FPL (W 8 L 1, gate `vabp`, drain `l1`, source `l2`), ABP (W 8 L 1, `vabp`, `b`, `a`), RP2 (W 6.5 L 1, diode on
`vabp`, source `dabp`), one finger each, same tub style and orientation.

## 7. Bandgap PMOS (slot): `pmos_bg_mirror`, `pmos_bg_cascodes`

**Repartition of 2026-12-03 (section 9):** `pmos_bg_mirror` holds PA / PB only, `pmos_bg_cascodes` PBC / PAC only;
the legs PB0..2 / PBV and their cascodes moved to `bias_dist_pd`'s cells; `pmos_bg_leg_cascodes` is retired. The
text below is the earlier version.

From `claude/g2-slot` DEVICES.md v3, `bg_core_pd.spice` and `bias_dist_pd.spice`. Mirror: PA, PB (core), PBV (the
vcm leg, drain `cbv`) and the distribution's BG legs PB0..2, all W 24 L 4 as 4 fingers of 6 um on `vpg_bg`,
2 x 6 slots `PB2 PB0 PB PA PBV PB1` / `PB1 PBV PA PB PB0 PB2` (PA and PB cross-coupled in the centre, every device
point-symmetric). Cascodes on `vpc_bg`: PAC, PBC (diode closure, drain `vpg_bg`), PBCV (drain `ivcm`); the legs'
cascodes PBC0..2 are on the switched gate `vpcl` (v3), hence a second row `pmos_bg_leg_cascodes`. All W 12 L 1 as
2 x 6 um.

## 8. Switches: `pmos_s2d_pd_switches`, `pmos_slot_switches`

`switch_row`: single-finger switches with their own gates in one n-well; a source on `vdd` is tied to the ring;
pins of one net on one edge are joined beyond the edge. Input pad TPP, TNP (W 1 L 1, gate `en_3v3`, source `vcm`).
Slot PS0..2 (W 4 L 1, gates `en<j>_b`, sources `d<j>`, drains `iout<j>`), SVPG (`en`, drain `vpg`), SPG (`en_bg`,
drain `vpg_bg`), and v3's TSP (`vpc_bg` to `vpcl`, gate `selbg_b`; drawn with source and drain swapped so that
both `vpcl` pins are on the N edge and joined) and SPU (`vpcl` to `vdd`, gate `selbg`), all W 1 L 1 except PS.
A diode is a switch whose gate net is its drain net (pins joined on the N edge): the input pad's BPC (W 2 L 6) is in
`pmos_s2d_pd_switches`, the output pad's XBPC (W 1 L 4) in `pmos_d2s_switches` with XIEP (drain `en_b`), XSA
(`a`), XSABP (`vabp`), gate `en_hv`, W 2 / 2 / 1 L 0.7 as the table (in the output pad `vdd`, `vddo` and `DVDD` are
one net, so one well). `pmos_slot_misc`: OA start-up MS1A, MS1B (W 0.5 L 50 in series, `vdd` - `ms1` - `ks`, gate
`en_b`; MS1B drawn with source and drain swapped so that both `ms1` pins are on the N edge), BG start-up MS1 (table
W 0.3 L 50; **drawn W 0.36 L 60**, the same W/L, because a 0.3 um COMP takes no contact without a dogbone; gate
`en_b_bg`, drain `ks_bg`), replica TGP (W 1 L 1, `iref` to `ni`, gate `en_b_rb`); net names with `_bg` / `_rb`
are this cell's, to keep the three blocks' local names apart. 172 um long because of the L 50 / 60 gates: better
placed outside the art box (the control area) or in an L-shaped gap.

## 9. Repartition of 2026-12-03: one cell per sheet

Owner's answers to the partition questions (`docs/launch/l2_s16_core_REPARTITION_TASK.md`, migration 717ddc1a;
`docs/migration/l2-slot/S16_CORE_PARTITION.md` section 4, `claude/l2-slot` e8299413): every primitive holds the
devices of one sheet only. Mirrors in the style of the accepted `pmos_oa_mirror` v2 (`rot_mirror`: horizontal gate
fingers, each one poly bar through all columns and the end dummies; outer sources on the n+ ring; one drain channel
between the two rows; column gap 1.60 um), cascodes as `gate_stack` (rows on common vertical gate fingers, one poly
strap). Port names are the s16-level nets (S16_CORE_PARTITION.md section 2); the sheet's name in brackets.

| cell | sheet | devices (W / L / nf) | placement (upper row / lower row) | ports | size um |
| --- | --- | --- | --- | --- | --- |
| `pmos_oa_core_mirror` | `oa_core_pd` | P0 4/4/1 (diode), P2 8/4/2, P8 32/4/8; P0 partner; end dummies | `P8 P0+d P8` / `P8 P2 P8` | `vpg_oa` (`vpg`), `c2`, `c8`, `vdd` | 27.56 x 25.46 |
| `pmos_dist_oa_mirror` | `bias_dist_pd` | PO0, PO1, PO2 80/4/20 each; end dummies | 15 columns, point-symmetric (`OUTLINES`) | `vpg_oa`, `co0..2` (`net1/3/5`), `vdd` | 95.46 x 25.46 |
| `pmos_oa_cascodes` | `bias_dist_pd` | POC0..2 20/1/5 each, 3 rows on 5 fingers | | `vpc_oa`, `co0..2`, `d0..2`, `vdd` | 11.50 x 19.10 |
| `pmos_dist_bg_mirror` | `bias_dist_pd` | PB0, PB1, PB2, PBV 24/4/4 each (6 um fingers); end dummies | `PBV PB1 PB0 PB2` / `PB2 PB0 PB1 PBV` | `vpg_bg`, `cb0..2`, `cbv` (`net2/4/6/7`), `vdd` | 42.56 x 26.08 |
| `pmos_dist_bg_cascodes` | `bias_dist_pd` | PBC0..2 12/1/2 each, 3 rows on 2 fingers | | `vpcl`, `cb0..2`, `d0..2`, `vdd` | 6.94 x 25.10 |
| ~~`pmos_dist_bgv_cascode`~~ (retired) | `bias_dist_pd` | PBCV 12/1/2; now `l2-slot`'s single transistor `l2s_p_w12l1nf2` | | `vpc_bg`, `cbv`, `ivcm`, `vdd` | 6.94 x 11.30 |
| `pmos_tree_mirror` | `bias_tree_rb` | BP 8/4 (diode), PBNC 8/4, each 4 fingers of 2 um; MDPBN 8/4 = the two end dummies (4 x 1 um each) | `MDPBN BP PBNC MDPBN` | `vbp`, `vbnc`, `vdd` | 13.72 x 22.52 |
| `pmos_vcm_tail` | `vcm_rb` | BT 20/4 as 4 fingers of 5 um; MDT0, MDT1 10/4 each = the end dummies (4 x 2.5 um) | `MDT0 BT MDT1` | `vbp`, `bt`, `vdd` | 16.72 x 22.52 |
| `pmos_bg_mirror` | `bg_core_pd` (`s16_bg`) | PA, PB 24/4/4 each (6 um fingers); end dummies | `PB PA` / `PA PB` (cross-coupled) | `vpg_bg` (`vpg`), `ca`, `cb`, `vdd` | 24.96 x 23.84 |
| `pmos_bg_cascodes` | `bg_core_pd` (`s16_bg`) | PBC (`cb` -> `vpg_bg`), PAC (`ca` -> `g`) 12/1/2, 2 rows on 2 fingers | | `vpc_bg` (`vpc`), `ca`, `cb`, `g`, `vpg_bg`, `vdd` | 6.94 x 18.20 |

Note on placement: the JSON files hold the exact grid (`placement`, lower row first); every device of a mirror is a
point-symmetric set of 2-finger slots about the array centre.

- **Abutment of the OA mirrors:** `pmos_oa_core_mirror` and `pmos_dist_oa_mirror` have the same height (25.46 um)
  and the same row and track positions (3 channel tracks each, the same two-row ring), so placed side by side on
  their outlines their rows line up; P0 / P2 / P8 and PO0..2 then sit a few um apart. Together 123.02 x 25.46 um
  (3132 um2) against 125.06 x 26.32 um (3292 um2) for the retired `pmos_oa_mirror`.
- **Second contact row (owner, migration 1e1e840c, "Second contact row" where LU.7 < 3 %):** the n+ rings of
  `pmos_dist_oa_mirror` (LU.7 was 2.2 %) and `pmos_dist_bg_mirror` (2.9 %) have two contact rows (COMP 0.86 um
  instead of 0.36: 2 x 0.22 contacts at 0.50 pitch + 2 x 0.07); `pmos_oa_core_mirror` (4.0 %) got the same ring to
  stay aligned with `pmos_dist_oa_mirror`. Each cell grew by 0.50 um on every side; all pins moved by +0.50 um in x
  and +1.00 um in y (N-edge pins), the `vdd` label by +0.25 um in y. Before: 26.56 x 24.46, 94.46 x 24.46,
  41.56 x 25.08 um.
- **Dummies (for `g2-slot`'s sheets, owner: "go on the sheets"; gate-line end dummies on the gate net):** each
  mirror has end dummies at both ends of both rows, 2 fingers of W 1 L 4 per row end, D = S = B = `vdd`, G = the
  mirror's gate net; in KLayout's combined netlist W 8 per cell. P0's partner finger (W 4 L 4) in
  `pmos_oa_core_mirror`: **D = G = S = `vpg_oa`, B = `vdd`** (the gate bar is continuous, so it cannot have its gate
  on `vdd` as section 4's table proposed). The cascode cells have no dummies.
- **Moved out:** P8C (with P0C, P2C) and PBCV (`l2s_p_w12l1nf2`) are single transistors of `l2-slot`;
  `pmos_dist_bgv_cascode` was built first and is retired (coordinator, 2026-12-03).
- **Replica tails (owner decision 3, "separate cells side by side"):** `pmos_tree_mirror` and `pmos_vcm_tail` are
  `tail_row`s (horizontal gates, 4 fingers stacked in y, each finger one poly bar across the row, outer sources on the
  ring), column gap 1.0 um. Both are 22.52 um high with their gate bars at the same y (the outline always reserves
  the diode jumper level below the ring), so placed side by side their rows line up; together 30.44 x 22.52 um
  (686 um2) against 23.48 x 22.52 (529 um2) for the retired `pmos_rb_tails` (two rings instead of one). The end
  dummies are the sheets' own dummies (MDPBN, MDT0 / MDT1, D = S = B = `vdd`, G = `vbp`), so no dummies need adding
  for these two sheets. BP / PBNC are side by side, not common-centroid (as in `pmos_rb_tails`).
- **Retired:** `pmos_oa_mirror` (-> `pmos_oa_core_mirror` + `pmos_dist_oa_mirror`), `pmos_bg_leg_cascodes` (->
  `pmos_dist_bg_cascodes`), `pmos_rb_tails` (-> `pmos_tree_mirror` + `pmos_vcm_tail`), `pmos_dist_bgv_cascode`; their
  files stay until `l2-slot`'s blocks are accepted. `pmos_bg_startup` (unfinished,
  never built) is dropped from the build.

- **`l2s_su_bg` (owner, 2026-12-04: "l2s_su_bg needs to be relaid out like l2s_su_oa"):** the bandgap start-up of
  `bg_core_pd`, MS1A (`vdd` - `ms1m`) and MS1B (`ms1m` - `ks`), W 0.36 L 30 each, gate `en_b`, drawn like `l2-slot`'s
  relaid `l2s_su_oa` (1e83197d): `gate_stack`, the two devices as rows under one 30 um gate (gates connected by
  abutment, poly strap with the `en_b` pin on the N edge), `ks` on the W edge, `ms1m` on the E edge (both drains joined
  outside the ring), source `vdd` on the ring. 34.42 x 6.92 um, was 67.30 x 6.58 (`switch_row`, two 30 um gates end
  to end). Cell name and ports (`en_b`, `ms1m`, `ks`, `vdd`) as `l2-slot`'s block expects; the cell belongs to
  `l2-slot`, which takes it over from `macros/l1_pmos_primitives/`. LU.4 0.84 um, LU.7 32.7 %.

Checks, every cell: KLayout DRC 0, KLayout LVS match, negative test fails (equal-device arrays swap a drain label
with the gate label, because two equal drains swapped give an equivalent circuit), Magic DRC 0, netgen "Circuits
match uniquely", `ring_check.py`: one n+ ring (COMP 0.36 um, one contact row; 0.86 um, two rows in the three mirrors above), no
COMP outside the n-well; Metal1 and
Metal2 only. Latch-up (`l2-slot`'s `scripts/l2_slot/lu_check.py`, design manual 14.3.1):

| cell | LU.4 (MV <= 15 um) | LU.7 (guideline >= 3 %) |
| --- | --- | --- |
| `pmos_oa_core_mirror` | 9.80 ok | 8.1 % ok (two-row ring; 4.0 % with one row) |
| `pmos_dist_oa_mirror` | 9.80 ok | 4.5 % ok (two-row ring; was 2.2 %) |
| `pmos_oa_cascodes` | 3.88 ok | 8.2 % ok |
| `pmos_dist_bg_mirror` | 9.80 ok | 5.8 % ok (two-row ring; was 2.9 %) |
| `pmos_dist_bg_cascodes` | 2.01 ok | 14.5 % ok |
| `pmos_dist_bgv_cascode` | 1.84 ok | 21.0 % ok |
| `pmos_bg_mirror` | 9.80 ok | 3.8 % ok |
| `pmos_bg_cascodes` | 2.01 ok | 16.1 % ok |
| `pmos_tree_mirror` | 4.99 ok | 6.2 % ok |
| `pmos_vcm_tail` | 6.99 ok | 4.1 % ok |

The two LU.7 shortfalls of the first version (2.2 %, 2.9 %) are fixed by the second ring row (owner, migration
1e1e840c); every cell is now at or above 3 %.

```
export USER=root
C="pmos_oa_core_mirror pmos_dist_oa_mirror pmos_oa_cascodes pmos_dist_bg_mirror pmos_dist_bg_cascodes pmos_bg_mirror pmos_bg_cascodes pmos_tree_mirror pmos_vcm_tail"
python3 -I scripts/primitives/pmos_build.py $C
python3 -I scripts/primitives/pmos_build.py --magic $C
python3 -I scripts/primitives/ring_check.py $C
python3 -I scripts/l2_slot/lu_check.py $(for c in $C; do echo macros/l1_pmos_primitives/layout/$c.gds; done)   # claude/l2-slot
```

Renders (whole cell; zoom on the gate abutment), `macros/l1_pmos_primitives/render/img/`:

![pmos_oa_core_mirror](../../../macros/l1_pmos_primitives/render/img/pmos_oa_core_mirror.png)

`pmos_oa_core_mirror` zoom (left end: gate bars through the columns, their heads, the channel):

![pmos_oa_core_mirror detail](../../../macros/l1_pmos_primitives/render/img/pmos_oa_core_mirror_detail.png)

![pmos_dist_oa_mirror](../../../macros/l1_pmos_primitives/render/img/pmos_dist_oa_mirror.png)

`pmos_dist_oa_mirror` zoom (left end):

![pmos_dist_oa_mirror detail](../../../macros/l1_pmos_primitives/render/img/pmos_dist_oa_mirror_detail.png)

![pmos_oa_cascodes](../../../macros/l1_pmos_primitives/render/img/pmos_oa_cascodes.png)

`pmos_oa_cascodes` zoom (top rows and the gate strap):

![pmos_oa_cascodes detail](../../../macros/l1_pmos_primitives/render/img/pmos_oa_cascodes_detail.png)

![pmos_dist_bg_mirror](../../../macros/l1_pmos_primitives/render/img/pmos_dist_bg_mirror.png)

`pmos_dist_bg_mirror` zoom (left end):

![pmos_dist_bg_mirror detail](../../../macros/l1_pmos_primitives/render/img/pmos_dist_bg_mirror_detail.png)

![pmos_dist_bg_cascodes](../../../macros/l1_pmos_primitives/render/img/pmos_dist_bg_cascodes.png)

`pmos_dist_bg_cascodes` zoom (top rows and the gate strap):

![pmos_dist_bg_cascodes detail](../../../macros/l1_pmos_primitives/render/img/pmos_dist_bg_cascodes_detail.png)

![pmos_dist_bgv_cascode](../../../macros/l1_pmos_primitives/render/img/pmos_dist_bgv_cascode.png)

`pmos_dist_bgv_cascode` zoom (whole cell):

![pmos_dist_bgv_cascode detail](../../../macros/l1_pmos_primitives/render/img/pmos_dist_bgv_cascode_detail.png)

![pmos_bg_mirror](../../../macros/l1_pmos_primitives/render/img/pmos_bg_mirror.png)

`pmos_bg_mirror` zoom (left end):

![pmos_bg_mirror detail](../../../macros/l1_pmos_primitives/render/img/pmos_bg_mirror_detail.png)

![pmos_bg_cascodes](../../../macros/l1_pmos_primitives/render/img/pmos_bg_cascodes.png)

`pmos_bg_cascodes` zoom (top row and the gate strap):

![pmos_bg_cascodes detail](../../../macros/l1_pmos_primitives/render/img/pmos_bg_cascodes_detail.png)

![pmos_tree_mirror](../../../macros/l1_pmos_primitives/render/img/pmos_tree_mirror.png)

`pmos_tree_mirror` zoom (left end: the four gate bars and their heads):

![pmos_tree_mirror detail](../../../macros/l1_pmos_primitives/render/img/pmos_tree_mirror_detail.png)

![pmos_vcm_tail](../../../macros/l1_pmos_primitives/render/img/pmos_vcm_tail.png)

`pmos_vcm_tail` zoom (left end: the four gate bars and their heads):

![pmos_vcm_tail detail](../../../macros/l1_pmos_primitives/render/img/pmos_vcm_tail_detail.png)

## 10. Task R (owner, 8 Dec): compact primitives for the re-joined pads and the slot

Brief `docs/launch/L2_REJOIN_STRETTO_TASK.md` on `migration` (a395f552), "Decisions": build P1, P2, P5, P7, P8b, P9;
not P3, P4, P6. Proposals and their reasons: `TASK_R_STEP1.md`. Cell names kept; ports kept except `pmos_rb_tubs` (P7).

| # | cell | before | after | what changed |
| --- | --- | --- | --- | --- |
| P8b | `d2s_units4` (`l2-output-pad`'s call) | 36.42 x 124.78 (35.72 x 124.08 raw) | 37.42 x 124.78 (36.72 x 124.08 raw) | tail rings: second contact row on the left / right sides only; tail wells LU.7 2.9 -> 4.0 % |
| P1 | `pmos_oa_core_mirror` | 27.56 x 25.46 | 23.55 x 25.46 | E side open; drain pins moved to the west end |
| P1 | `pmos_dist_oa_mirror` | 95.46 x 25.46 | 90.60 x 25.46 | W side open; gate pin on the east gate line |
| P1 | the pair, abutted | 123.02 x 25.46 | 114.15 x 25.46 | one gate line, one n-well (LU.4 9.80 um, LU.7 4.4 %) |
| P2 | `pmos_tree_mirror` | 13.72 x 22.52 | 11.96 x 22.52 | E side open |
| P2 | `pmos_vcm_tail` | 16.72 x 22.52 | 14.96 x 22.52 | W side open; gate pin on the east gate line |
| P2 | the pair, abutted | 30.44 x 22.52 | 26.92 x 22.52 | one gate line, one n-well (LU.4 9.53 um, LU.7 3.3 %) |
| P5 | `pmos_s2d_bias_tails`, `pmos_d2s_bias_tails` | 26.48 x 22.52 | 22.72 x 22.52 | column gap 1.0 um |
| P5 | `d2s_ptails2` (`l2-output-pad`'s call) | 23.84 x 23.27 | 21.72 x 22.52 | column gap 1.0 um |
| P7 | `pmos_rb_tubs` | 13.88 x 14.26 | 9.98 x 14.74 | one n-well on `bt`, A B B A; ports `BA_s`, `BB_s` -> `bt` |

**Abutting P1 / P2:** the west cell (core mirror, tree mirror) and the east cell (distribution mirror, vcm tail) are
placed edge to edge at the same y (the pair may be mirrored as a whole). On the open side a cell has no ring side,
no gate head and no gate line; its gate bars, n-well, source buses and ring top / bottom run to the outline and are
continued by the partner. There the ring COMP stops 0.18 um short of the edge (0.36 um between the two, DF.3a) and
the Dualgate reaches 0.40 um past it (DV.8 for the gate bars running to the edge). Each cell alone is DRC / LVS
clean; it is meant to be used only with its partner. `scripts/primitives/pair_check.py <west> <east> <outdir>` checks
the pair: DRC, LVS against both netlists merged (one gate net through the abutted poly).

**P9, shared ring sides:** `finalize(..., shared=("N", "E", ...))`, or `shared=` in a cell's `pmos_build.py` entry.
- On those sides the outline runs through the middle of the outermost n+ ring side, so that a neighbour on the same
  well potential overlaps it: one ring segment, merged n-wells. Saves 2.38 um per shared edge (one-row rings).
- The Dualgate reaches half the ring plus 0.24 um past the outline (DV.6 / DV.7).
- Metal2 pin lines are clipped 0.14 um inside the new edge.
- Contacts on a shared S / W side are left out, so that the partner's N / E side alone sets the contact grid. The
  partner must therefore have that side as N / E.
- Demonstrated with the cells of that time, not committed as a cell change: `pmos_dist_bg_cascodes` (shared N; the
  cell before the bias_dist_pd change below) under `pmos_bg_cascodes` (shared S).
  Each alone DRC 0 / LVS match; the stack is 6.94 x 40.92 um (43.30 separately), DRC 0, LVS match, one n-well LU.4
  2.01 um, LU.7 14.4 %.
- Cells get `shared=` only when an l2 session asks for the sides.
- **Applied (l2-input-pad's request, 8 Dec, REJOIN_FLOORPLAN.md section 8):** `pmos_s2d_load_cascodes` (E shared)
  15.38 -> 14.19 x 15.62, `pmos_s2d_pd_switches` (E shared) 17.38 x 8.60 -> 16.19 x 9.00, `pmos_s2d_loads` (W shared)
  44.02 -> 42.83 x 24.12. Pins move with the outline (W shared: all x -1.19).
  - Checked as planned: load cascodes under the switches in one column, right-aligned, loads on the column's E edge.
    The assembly is 59.02 x 24.62, DRC 0, LVS match (nets kept apart per cell), one n-well LU.4 9.64 um, LU.7 4.1 %.
  - `pmos_s2d_pd_switches` is 0.40 um taller (`pad_ns=0.20`). `switch_row` joins two pin lines of one net beyond the
    ring by a Metal1 bar with Via1, and these set the bounding box, so they sat on the N / S outline itself. A cell
    abutting that edge gave M2.2a at the corners.
  - The same holds, unchanged, for the other `switch_row` cells with such joins (`pmos_d2s_switches`,
    `pmos_slot_switches`, `pmos_slot_misc`, and `l2-output-pad`'s `d2s_psw_pad`, `d2s_pbpc`): a neighbour on their N / S
    edge needs 0.20 um, or the cell gets `pad_ns`.
- **Applied (l2-slot's request, 8 Dec, owner 18:20 "do stretto on the references to compactify layouts"):**
  `bias_dist_pd`'s row, west to east: `pmos_dist_oa_mirror` | `pmos_oa_cascodes` | `pmos_dist_bg_cascodes` |
  `pmos_dist_bg_mirror` (placed R180), every n-well on `vdd`. Port names and order unchanged.

  | cell | before | after | sides | pins |
  | --- | --- | --- | --- | --- |
  | `pmos_dist_oa_mirror` | 90.60 x 25.46 | 89.16 x 25.46 | W open (P1), E shared, keeps contacts | N, unchanged x / y (the outline lost 1.44 um on the E side only) |
  | `pmos_oa_cascodes` | 11.50 x 19.10 | 9.62 x 20.20 | W shared (no contacts), E shared (keeps) | N: `vpc_oa`, `co0..2`; S: `d0..2` |
  | `pmos_dist_bg_cascodes` | 6.94 x 25.10 | 5.06 x 26.20 | W and E shared, both without contacts | S: `cb0..2`; N: `d0..2`, `vpcl` |
  | `pmos_dist_bg_mirror` | 42.56 x 26.08 | 41.12 x 26.08 | E shared (faces west at R180), keeps contacts | N, unchanged x / y (S at R180) |
  | the row, abutted | 151.60 + 3 x 2.1 gaps = 157.90 | 144.96 x 26.20 | one n-well, one ring | |

  - The cascodes had their sources on the W edge and their drains on the E edge, so no side could be shared.
    `gate_stack(..., ns_pins=True, src_edge=...)` puts every pin on N / S: each row has a Metal1 bar below it and one
    above it (row gap 0.90 -> 1.45 um, two bars at 0.23 um Metal1 spacing), and one Metal2 track per row, from the
    lower bar down to the S edge and from the upper bar up to the N edge. The two pieces do not overlap, so one x
    serves both nets of the row. The tracks run over S / D strips, not over channels. `src_edge="N"` (OA cascodes:
    the sources next to the OA mirror's `co` pins) uses the upper bar for the sources, `"S"` (BG cascodes: next to the
    BG mirror's `cb` pins, which face down at R180) the lower one. The gate leaves on N (OA cascodes: strip 0; BG
    cascodes: the centre of finger 0, over the strap only, its Via1 over the strap contacts).
  - Shared sides must be equally wide, or the wider ring reaches into the narrower cell's ring gap. The mirrors have
    two-row rings (0.86 um), so both cascode cells get two-row W / E sides (`ring_rows_lr=2`).
  - Contacts: `finalize(..., nocontact=("E",))` drops them on a shared N / E side too. It is needed where both
    facing sides are E in their own frames: `pmos_dist_bg_cascodes`' E side against the BG mirror's E side at R180.
    The contacts that remain: OA mirror E, OA cascodes E, BG mirror E.
  - Checks: each cell KLayout DRC 0, LVS match, negative test fails, Magic DRC 0, netgen match. The row, assembled flat
    by `scripts/primitives/row_check.py <outdir> pmos_dist_oa_mirror pmos_oa_cascodes pmos_dist_bg_cascodes
    pmos_dist_bg_mirror:R180` (each cell's nets get a suffix, only `vdd` is joined, so the two cells' `d0..2` stay
    apart): 144.96 x 26.20, DRC 0, LVS match. l2-slot's `lu_check.py --per-well` on it: one n-well, LU.4 9.80 um,
    LU.7 4.6 %. `pmos_dist_bg_cascodes` alone reads LU.7 2.15 % (no contacts on either side ring); the figure only
    holds in the row with both partners.
  - Keep-outs: on a shared side the ring (COMP, Metal1) reaches 0.43 um past the outline, the n-well 0.59, the
    Dualgate 0.67, along that cell's full height. Where the partner is shorter, that strip stands above the
    partner's outline: above `pmos_oa_cascodes` (20.20 tall) x 0..0.59 up to 25.46 (the OA mirror) and its last
    0.59 um up to 26.20 (the BG cascodes), in the cascode cell's frame.

Checks, every changed cell: KLayout DRC 0, KLayout LVS match, negative test fails, Magic DRC 0, netgen match,
render in `macros/l1_pmos_primitives/render/img/`. Every other cell regenerates XOR-identical.

## Checks (all cells)

KLayout DRC with the PDK deck (`sak-drc.sh -k -l macro`: all rules but density and antenna): 0 violations.
KLayout LVS with the PDK deck (`check_ports=true combine=true`): match. Negative test per cell: a pair of pin
labels of different devices swapped, LVS must fail; it does for every cell. A swap of two interchangeable devices'
labels (e.g. `co1` / `co2`) would still match, correctly, so the pairs are chosen asymmetric. Why
`check_ports=true`: with `false` (as `sak-lvs.sh` runs it) a swapped label pair still matches.

Cross-check by the secondary path (FLOW.md section 4, `pmos_build.py --magic`, results in
`verification/RESULTS_MAGIC.md`, reports in `verification/magic/<cell>/`): Magic DRC (`sak-drc.sh -m`) 0 on all 23
cells; Magic extraction + netgen (`sak-lvs.sh`) "Circuits match uniquely" on all 23. The first Magic run found the
five unit arrays extracted partly as `pfet_03v3`: their tub / half subcells had no Dualgate of their own (Magic
extracts each cell alone; KLayout's deep extraction had used the parent's Dualgate). Since then every primitive
is written as one flat cell.
