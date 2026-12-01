# Output pad floorplan: the circuit does not fit the gutted pad; split at the fold nodes (session l2-output-pad)

Repository `tatzelbrumm/gf180_cm_ip__single2diff2single`, branch `claude/l2-output-pad`. Written 2026-12-01 18:15 UTC.

## 1. Numbers [V: outlines read from the l1 primitives' JSON files on `migration` @ 3936a5c; estimates marked]

Command: `python3 scripts/l2_output_pad/area_budget.py` (output below, verbatim).

| block | cell | W x H (um) | area (um2) | option C side |
|---|---|---|---:|---|
| 4 units: PMOS pairs + tails, deg. resistors in the channel | `pmos_unit_array4` | 35.72 x 116.58 | 4164 | front end (slot side) |
| fold sinks SX / SY | `nsink_d2s_pad` | 72.58 x 18.98 | 1378 | front end (slot side) |
| bias tree NMOS NI NBP NABP NBPC BN | `nmirror_tree_pad` | 73.36 x 22.43 | 1645 | front end (slot side) |
| bias tree PMOS BP PBN PBNC | `pmos_d2s_bias_tails` | 25.78 x 23.27 | 600 | front end (slot side) |
| bias tree PMOS PABN 40/4, PCN2 8/4, BPC 1/4 (not drawn) | `-` | - | 500 | front end (slot side) |
| bias tree small NMOS TGN TDN BNC DC1-3 (part of nmisc_d2s_pad) | `-` | - | 700 | front end (slot side) |
| fold cascodes CX / CY | `ncasc_d2s_pad` | 42.92 x 16.73 | 718 | pad |
| PMOS mirror PL / PR | `pmos_d2s_loads` | 33.58 x 22.62 | 760 | pad |
| mirror cascodes PCL / PCR | `pmos_d2s_load_cascodes` | 19.64 x 20.8 | 409 | pad |
| class-AB NMOS NCL FNL NCA ABN RN2 | `nab_d2s_pad` | 25.46 x 23.18 | 590 | pad |
| class-AB PMOS ABP FPL RP2, own n-wells (not drawn) | `-` | - | 300 | pad |
| disable switches SA SB SABP SABN (not drawn as a set) | `-` | - | 150 | pad |
| Miller capacitors CMA / CMB 20 x 20 | `capm_pair` | 50.68 x 26.37 | 1336 | pad |
| 2 kOhm stages: resistors | `rser_pair` | 13.8 x 9.4 | 130 | pad |
| 2 kOhm stages: 4 diodes 2 um2 (not drawn) | `-` | - | 80 | pad |
| enable: level shift, inverter IEP/IEN, pull-down PDE1/2 0.5/50 (not drawn as a set) | `-` | - | 450 | pad |

all in the pad: 13910 um2 of primitives (before routing)
free device zone, default pad: 7960 um2 (D0 70 x 54.75, D1 70 x 35, D2 17.75 x 47.25, D3 17.75 x 47.25)
free device zone, cdm_right variant: 8043 um2
ratio all-in / default zone: 1.75
option C: in the pad 4922 um2 (62 % of the default zone); front end 8987 um2

Routing, wells between neighbours and the fragmented zone (D0 is cut in two on Metal2 by the PAD strap x 36.5-38.5;
D2 / D3 are 17.75 um wide) are not counted: the whole circuit needs about **1.75 x** the free zone before routing.
**It cannot be placed in the pad**, in the default pad or in the `cdm_right` variant (8043 um2).

## 2. Assumption that keeps the work moving (A1; owner / coordinator may overrule)

**Option C, cut at the fold nodes x / y** (a refinement of `AREA_OPTIONS.md` 2.1 / 2.2 of `g2-output-pad`):

- **In the pad** (about 4900 um2 of primitives, 62 % of the zone): fold cascodes CX / CY, cascoded PMOS mirror PL / PR
  / PCL / PCR, class-AB control (NCL FNL NCA ABN RN2, ABP FPL RP2), disable switches SA SB SABP SABN, Miller capacitors
  CMA / CMB with the two 2 kOhm stages, the enable (level shift of `en_3v3`, complement, pull-down). The
  high-impedance nodes `a`, `b` (dominant pole, Miller loop, class-AB translinear loop with the replica legs) stay
  inside the pad.
- **On the slot side, a separate macro `d2s_frontend`** (about 9000 um2): the four units `unit_r2` with their
  resistors, the fold sinks SX / SY, the bias tree.
- **Nets across the pad's core edge** (10 instead of 6): `x`, `y` (current-summing nodes of the fold, low
  impedance, about 10 uA DC each), `vfb` (= `ana`, sense line to the units, no DC current), `vabp` / `vabn`
  (10 uA class-AB stack currents, current lines), `vbnc` / `vbpc` / `vcn2` (cascode gate lines, no DC current),
  `en_3v3`, `en_3v3_b` (kept, unused). `vinp`, `vinn`, `vref`, `iref` go to `d2s_frontend` instead of the pad.
- Why not 2.2 (front end and mirror out, `a` / `b` across): `a` and `b` are the high-impedance dominant-pole
  nodes; a route of several hundred um to the slot adds capacitance and coupling there. In option C every net that
  crosses is a current line, a sense line without current, or a cascode gate; no precision voltage-referred bias
  (`vbp`, `vbn`) crosses.
- Cost: the harness must carry 4 more core-side pins of this pad (slot wrapper pins are generated from the pad's
  Verilog; owner's decision, `h-harness`), and the slot must hold `d2s_frontend` outside the art (`l2-slot`).

## 3. Placement in the pad (default gutted pad, not `cdm_right`)

Zones of `macros/gf180_cm_io/docs/ROOM_AND_LAYERS.md`. To be filled in as the layout proceeds.
