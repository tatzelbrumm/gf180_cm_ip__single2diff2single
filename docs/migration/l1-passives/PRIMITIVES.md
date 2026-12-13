# Passive primitives (session `l1-passives`)

Repository `tatzelbrumm/gf180_cm_ip__single2diff2single`, branch `claude/l1-passives`. Generators in
`scripts/primitives/passives/` (README there), outputs in `macros/passives/`:

| What | Where |
| --- | --- |
| layout | `macros/passives/layout/gds/<cell>.gds` (one flat cell, origin at the lower-left corner of the outline) |
| geometry and pins, machine-readable | `macros/passives/layout/gds/<cell>.json` |
| reference netlist (LVS source) | `macros/passives/netlist/source/<cell>.spice` |
| check outputs | `macros/passives/verification/<cell>/` (`summary.json`, `magic_drc.txt`, `netgen_lvs.out`, `klayout_drc.lyrdb`, `klayout_lvs/<cell>.lvsdb`); the tools' `*.log` files are git-ignored and copied to `sudelbuecher/logs/migration/l1-passives/` on `sudel_buecher` |
| picture | `docs/migration/l1-passives/img/<cell>.png` |

Rerun everything: `source .designinit && bash scripts/primitives/passives/run_all.sh` (repository root; about 10 s per
cell). One cell: `bash scripts/primitives/passives/run_all.sh deg_r6`.

Checks per cell, all in `summary.json`: Magic 8.3.706 DRC (style `drc(full)`), Magic extraction + netgen 1.5.332 LVS
with the PDK setup file, the PDK's KLayout DRC deck (`gf180mcu.drc`, variant gf180mcuD, flat), the PDK's KLayout LVS
runner (`run_lvs.py --variant=D`). The KLayout DRC deck reports seven whole-die coverage rules on any single cell
(`DCF.1b`, `M1.4` to `M5.4`, `MT.3`; `docs/PAD_STRUCTURES.md` section 14.2); they are listed in `summary.json` and not
counted.

Conventions common to all cells:

- Origin (0, 0) at the lower-left corner of the PR boundary (layer 0/0), which is the outer edge of the Dualgate and of
  the guard ring's PPlus. Cells can be abutted on that boundary: their Dualgate and PPlus then merge.
- Metal1 and Metal2 only. No routing over a resistor body.
- Guard ring: p+ substrate ring (COMP 0.6 um, one row of contacts at 0.47 um pitch, Metal1 over it), net `vss`, label
  on its left side. The ring may be opened per side (`ring_sides`) when a neighbour supplies the substrate contact.
- 6 V variant by default (Dualgate over the cell, device `ppolyf_u_1k_6p0`); `--lv` gives `ppolyf_u_1k` without Dualgate.

---


> **Task R step 1 (8 Dec 2026):** `deg_r4_ab`, `rtie_pair`, `capl_pair`, `bg_res`, `capb_cb`, `capb_vcm`, `capb_vref`
> now have one p+ tap strip on the bottom edge instead of the ring, and `pnp8` has no outer ring. Their current
> outlines and pins are in `STEP1_REPORT.md` section 5 and `macros/passives/layout/gds/<cell>.json`; where the
> sections below give other sizes for these cells, they describe the ring versions. The other cells are unchanged.

> **Owner review (9 Dec 2026):** every resistor array has one dummy per end (was two), every channel-track and pin
> connection has two Via1 side by side (was one), `deg_r6_ab` / `deg_r4_ab` have their b pins on the top edge like
> the a pins, and `pnp8`'s collector rings are 0.34 um apart (pitch 8.30 um, was 8.68). Shared collector rings were
> tried and are not legal under the PDK KLayout deck. Current outlines, pins and checks: `STEP1_REPORT.md` section 6
> and `macros/passives/layout/gds/<cell>.json`. Sizes, pin positions and dummy counts in the sections below are
> those of the earlier versions. The capacitors are unchanged.

> **Thin poly dummies (13 Dec 2026):** every resistor array's dummies are floating 0.2 um Poly2 lines 0.7 um from the
> outer stripe (not devices, not tied); strip cells lost their tie bars. Widths -1.0 um (ring cells) or -2.0 um (strip
> cells), heights unchanged. Current outlines and pins: `STEP1_REPORT.md` section 8.

## 1. `deg_r6`, `deg_r4`: degeneration resistors of the unit cell

The 150 kOhm resistor between the split-tail sources of the unit cell (IHP `unit_r2`, `units.spice` of
`sg13cmos5l_IOPadDiff2Single`: `XR[3:0] sa n1 n2 n3 sb`, four segments), for six units (`deg_r6`, input pad: A1, A2,
F1, F2, M1, M2 of `s2d_mpdda`) and four units (`deg_r4`, output pad). The pad side assigns its units to `u0` ...
`u5`; the array treats all units alike.

| Cell | Size (um) | Area (um2) | Stripes | Per unit | Per stripe |
| --- | --- | --- | --- | --- | --- |
| `deg_r6` | 43.40 x 45.29 | 1966 | 24 + 4 dummies | 150.3 kOhm, 4 stripes | `ppolyf_u_1k_6p0` W 1.00 um, L 36.30 um, 37.58 kOhm |
| `deg_r4` | 32.20 x 44.09 | 1420 | 16 + 4 dummies | 150.3 kOhm, 4 stripes | same |

L 36.30 um is the value of both pad device tables (`docs/migration/g2-input-pad/DEVICES.md` v2, branch
`claude/g2-input-pad`; `docs/migration/g2-output-pad/DEVICES.md`, branch `claude/g2-output-pad`), so that the
integration's LVS compares like with like; the model formula gives 36.22 um for exactly 37.5 kOhm
(`deg_r.py --l` empty).

Resistance: typical, 25 C, from the model's own formula (`sm141064.ngspice:38844-38874`: 1000 ohm/sq body, 85.45 ohm/sq
over 1 um at each end, width reduction 2 x 0.0148 um), computed by `rstripes.r_seg`. **[V]** by formula, not simulated.

**Pattern** (stripe pitch 1.40 um: W 1.00 + 0.40 space, HRES.3), left to right, `d` = dummy:

```
deg_r6:  d d | u0 u0 u1 u1 u2 u2 u3 u3 u4 u4 u5 u5 | u5 u5 u4 u4 u3 u3 u2 u2 u1 u1 u0 u0 | d d
              s0 s1 ...                              s3 s2 ...
deg_r4:  d d | u0 u0 u1 u1 u2 u2 u3 u3 | u3 u3 u2 u2 u1 u1 u0 u0 | d d
```

- Common centroid in x: every unit's four stripes have their centroid at the centre of the row.
- Each unit has two stripes with current down (s0, s2) and two up (s1, s3); the second block is the mirror image of
  the first, including the current direction of each stripe.
- Dummies: two at each end, both heads tied to the ring (`vss`), drawn and contacted like the active stripes.
- All stripes see the same heads, implants (merged PPlus and SAB) and RESISTOR marker.

**Connections:** a_u -> s0 -> (Metal1 U-turn at the bottom) -> s1 -> (Metal2 track at the top, net `u<k>_n2`) -> s2
-> (U-turn at the bottom) -> s3 -> b_u. The six (four) tracks are nested in the top channel, centres at y 40.00 + 0.6 k um
(k = 0 for u0), 0.30 um wide.

**Pins** (all on the top edge, Metal2 stubs 0.38 um wide reaching the boundary, labels 0.2 um inside it; coordinates of
the pin centre in um):

| Cell | Pin x (y = top edge) | `vss` |
| --- | --- | --- |
| `deg_r6` (top y 45.29) | a0 5.6, a1 8.4, a2 11.2, a3 14.0, a4 16.8, a5 19.6, b5 22.4, b4 25.2, b3 28.0, b2 30.8, b1 33.6, b0 36.4 | ring, Metal1, label at (0.8, 22.65) |
| `deg_r4` (top y 44.09) | a0 5.6, a1 8.4, a2 11.2, a3 14.0, b3 16.8, b2 19.6, b1 22.4, b0 25.2 | ring, Metal1, label at (0.8, 22.0) |

Resistor bodies span y 2.70 to 39.00 um, stripe k at x = 2.3 + 1.4 k um (k = 0 is the left dummy).

**Checks** (`bash scripts/primitives/passives/run_all.sh`, outputs `macros/passives/verification/deg_r6/` and
`.../deg_r4/`): **[V]**

| Check | `deg_r6` | `deg_r4` | File |
| --- | --- | --- | --- |
| Magic DRC `drc(full)` | 0 | 0 | `magic_drc.txt` (empty = no error), `summary.json` |
| Magic + netgen LVS | Circuits match uniquely | Circuits match uniquely | `netgen_lvs.out` |
| KLayout DRC, PDK deck | only the 7 die-coverage rules | only the 7 die-coverage rules | `klayout_drc.lyrdb` |
| KLayout LVS, PDK runner | Netlists match | Netlists match | `summary.json`, `klayout_lvs/<cell>.lvsdb` |

Negative test (both comparisons must fail; scratch outputs, logged in the run log on `sudel_buecher`): `deg_r4` with one
Via1 removed: netgen "Top level cell failed pin matching.", KLayout "Netlists don't match"; `deg_r4` with the pin
labels a0 and a1 swapped: netgen "Netlists do not match.", KLayout "Netlists don't match". **[V]**

**Head geometry note.** The contacts in the resistor heads sit 0.32 to 0.54 um from the body (the PDK PCell puts them at
0.35 to 0.57 um). Magic's DRC demands contacts exactly SAB + 0.22 um from the body and no farther than 0.54 um
(`gf180mcuD-cifout.tech:861-884`); the PCell position fails it with 80 errors on `deg_r4`. The KLayout deck accepts
both. **[V]**

### `deg_r6_ab`, `deg_r4_ab`: the tap-strip versions (since 9 Dec: all pins on the top edge)

> **Owner review, 9 Dec:** the b lines down the stripe gaps are removed. a and b pins are both on the top edge, as in
> `deg_r6` / `deg_r4`, and l2 decides the routing from there. The names stay, so the blocks' build scripts need no
> rename. Each is now `deg_r6` / `deg_r4` with the bottom tap strip instead of the ring (`--strip`), one dummy per end
> and via pairs. Current outlines and pins: `STEP1_REPORT.md` section 6. The text and table below describe the
> version of 1 to 8 Dec (`deg_r.py --ab`, still available, not used).

For the channel that `l1-pmos-arrays` leaves between the two halves of `pmos_unit_array6` / `pmos_unit_array4`
(45.46 / 31.58 um wide, 46.5 um high with 0.6 um to its n-wells on both sides): same stripes, pattern and resistance
as `deg_r6` / `deg_r4`, but each unit's b end (top of its last stripe) drops to the bottom edge on a 0.28 um Metal2
line in the 0.40 um gap between that stripe and its pair partner (0.06 um clear of both poly edges, over no resistor
body), reached by a Metal1 jog and a Via1 at the lowest row of the top channel. Compact ring: COMP 0.5 um, 0.9 um from
the stripes, 1.45 um below the bottom heads, boundary 0.3 um beyond the ring COMP (keep about 0.4 um between this
boundary and another cell's p+ implant, PP.2).

| Cell | Size (um) | Top edge pins (x) | Bottom edge pins (x) |
| --- | --- | --- | --- |
| `deg_r6_ab` | 42.20 x 45.29 | a0 5.0, a1 7.8, a2 10.6, a3 13.4, a4 16.2, a5 19.0 | b5 22.5, b4 25.3, b3 28.1, b2 30.9, b1 33.7, b0 36.5 |
| `deg_r4_ab` | 31.00 x 44.09 | a0 5.0, a1 7.8, a2 10.6, a3 13.4 | b3 16.9, b2 19.7, b1 22.5, b0 25.3 |

`vss`: ring, Metal1 label at (0.55, mid-height). Resistor bodies on y 2.25 to 38.55 um. Checks as for all cells
(section 4 and `summary.json`): Magic DRC 0, netgen and KLayout LVS match, shared flow pass. **[V]**

![deg_r6_ab](img/deg_r6_ab.png)

### `deg_r6_slim`: `deg_r6_ab` narrowed to 37.0 um (13 Dec)

> **Later on 13 Dec:** with the thin poly dummies (`STEP1_REPORT.md` section 8) `deg_r6_slim` is 36.00 x 43.65 um,
> pins 0.5 um further left (a0 1.9 ... b0 32.7), and identical to `deg_r6_ab`. The text below is the 37.00 um version.

For the input pad's free left column (x 2.5 to 39.75 in pad coordinates, 37.25 um device keep-out, about 131 um high
for `pmos_dda_pairs6` + `pmos_dda_tails6` + this cell; coordinator for the owner, 13 Dec). A new cell beside the
released `deg_r6_ab`, which is unchanged. Same circuit, stripes (24 + 1 dummy per end, `ppolyf_u_1k_6p0` 1 x 36.30 um,
150.3 kOhm per unit), pattern, channel tracks, via pairs and pins (all on the top edge) as `deg_r6_ab`.
`deg_r.py --narrow` (`rstripes.build(..., strip=True, narrow=True)`):

- the two dummies are tied to the tap strip by a 0.6 um Metal1 bar straight over their own stripe, from the strip to
  the top head (`deg_r6_ab` has 0.4 um tie bars 0.5 um beside the row);
- the tap strip COMP ends 0.3 um beyond the outer poly edges, its PPlus at the outline;
- the open sides end 0.1 um beyond the RESISTOR layer, i.e. 0.5 um beyond the poly. A neighbour's COMP must keep
  0.2 um from this outline (HRES.6: 0.3 um to RESISTOR); the Dualgate covers the whole outline.

Size **37.00 x 43.65 um** (1615 um2; `deg_r6_ab` 38.00 x 43.65). Resistor bodies on y 2.35 to 38.65 um, stripe k at
x = 0.5 + 1.4 k um (k = 0 is the left dummy). Pins (Metal2 stubs on the top edge, labels at y 43.45): a0 2.4, a1 5.2, a2
8.0, a3 10.8, a4 13.6, a5 16.4, b5 19.2, b4 22.0, b3 24.8, b2 27.6, b1 30.4, b0 33.2. `vss`: tap strip, Metal1 label
at (18.5, 0.6). Checks (`run_all.sh deg_r6_slim`): Magic DRC 0, netgen "Circuits match uniquely.", KLayout DRC nothing
beyond the die-coverage rules, KLayout LVS "Netlists match", shared flow pass; negative test PASS (RES_MK of the
stripe at x 17.3 deleted: netgen property errors, KLayout "Netlists don't match"). All layers inside the outline.
**[V]**

![deg_r6_slim](img/deg_r6_slim.png)

### `deg_r3`, `deg_r2`: one-sided blocks of 3 and 2 units

For l1-pmos-arrays' compact stacks `pmos_unit_stack6` / `pmos_unit_stack4` (their PRIMITIVES.md section 1b): one block
above and one below the stack, pins facing it (the block above is the cell mirrored in y). Same stripes and pattern as
`deg_r6`: d d | u0 u1 u2 | u2 u1 u0 | d d (common centroid within the block; units in different blocks match only as
well as two blocks some 40 um apart do).

| Cell | Size (um) | Pins on the top edge (x) |
| --- | --- | --- |
| `deg_r3` | 26.60 x 43.49 | a0 5.6, a1 8.4, a2 11.2, b2 14.0, b1 16.8, b0 19.6 |
| `deg_r2` | 21.00 x 42.89 | a0 5.6, a1 8.4, b1 11.2, b0 14.0 |

`vss`: ring, Metal1 label at (0.8, mid-height). Bodies on y 2.70 to 39.00. Checks: all pass (`summary.json`). **[V]**

![deg_r6](img/deg_r6.png)

`deg_r4`: [img/deg_r4.png](img/deg_r4.png)

---

## 2. MOS capacitors: `capl_pair`, `capm_pair`, `capb_vref`, `capb_vcm`, `capb_cb`

Generator `moscap.py`. One capacitor = gate W (y) x L (x) over COMP, S/D strips 0.52 um wide on both sides with one
contact column each (0.15 um to the gate, CO.7), Poly2 end caps 0.46 um, gate contacted along the top end cap (Metal1
and Metal2 bars with contact and Via1 rows), S/D strips joined by a Metal1 bar under the bottom end cap. MOS_CAP_MK
over the COMP, Dualgate over the cell. No metal over the gate except its head.

- `cap_nmos_06v0` (inversion, kind `n`): the capacitors share one COMP strip and its S/D strips; **LVPWELL (204/0)
  over the COMP**, as the PDK PCell draws it outside DNWELL too: without it the KLayout deck extracts no device at all
  (it takes LVPWELL as the second plate, `moscap_extraction.lvs:59`). **[V]** both ways on `capl_pair`.
- `cap_nmos_06v0_b` (accumulation, kind `nb`): one n-well per capacitor (0.60 um around the COMP), wells 2.0 um apart
  (NW.2b_MV 1.7 um); the n-well is the bottom plate, contacted by the S/D strips.

| Cell | Use (device table) | Device | Gate W x L (um) | Size (um) | Area (um2) | Pins (x, y) |
| --- | --- | --- | --- | --- | --- | --- |
| `capl_pair` | input pad CLP, CLN (g2-input-pad v4; 15 x 15 until v3) | `cap_nmos_06v0` x 2 | 10 x 10 | 25.76 x 15.77 | 406 | voutp (7.62, top), voutn (18.14, top); S/D on `vss` (ring) |
| `capm_pair` | output pad Miller CMA (gate a, well pa), CMB (gate pb, well b) (g2-output-pad) | `cap_nmos_06v0_b` x 2 | 20 x 20 | 50.68 x 26.37 | 1336 | a (13.22, top), pb (37.46, top), pa (13.22, bottom), b (37.46, bottom) |
| `capb_vref` | slot bypass XCBR, outside the art (g2-slot v1) | `cap_nmos_06v0_b` | 36 x 36 | 42.44 x 41.77 | 1773 | vref (21.22, top); well on `vss` |
| `capb_vcm` | slot bypass XCBM, outside the art (g2-slot v1) | `cap_nmos_06v0_b` | 24 x 24 | 30.44 x 29.77 | 906 | vcm (15.22, top); well on `vss` |
| `capb_cb` | slot `vcm_rb` XCB, under the art (g2-slot v1) | `cap_nmos_06v0_b` | 12 x 12 | 18.44 x 17.77 | 328 | vcm (9.22, top); well on `vss` |

Pins are Metal2 stubs 0.38 um wide reaching the edge; "top" and "bottom" mean the top (y = height) and bottom (y = 0)
edge; labels 0.2 um inside. `vss`: the p+ ring, Metal1 label on its left side. `capb_cb` is 17.77 um high, inside the
33 um budget of the strip under `papst_text`.

## 3. Resistor pairs: `rser_pair`, `rtie_pair`

Generator `rpair.py` (on the `rstripes` engine): single-stripe resistors side by side, one dummy at each end, bottom
end pins on the bottom edge, top end pins on the top edge.

| Cell | Use (device table) | Resistors (bottom -> top) | Stripe W x L (um) | R (typ, 25 C) | Size (um) | Pins x (bottom / top) |
| --- | --- | --- | --- | --- | --- | --- |
| `rser_pair` | output pad: 2 kOhm from the Miller wells pa, pb to the pad (g2-output-pad) | pa -> pad_a, pb -> pad_b | 2 x 4 | 2117 ohm | 13.80 x 9.40 | pa 5.7 / pad_a 5.7, pb 8.1 / pad_b 8.1 |
| `rtie_pair` | input pad clamp gate ties RN (ng to DVSS), RP (pg to DVDD) (g2-input-pad v2) | ng -> dvss, pg -> dvdd | 1 x 5 | 5329 ohm | 9.80 x 10.40 | ng 4.2 / dvss 4.2, pg 5.6 / dvdd 5.6 |

`pad_a` and `pad_b` are one net in the output pad (both reach the pad); they are separate pins here so that the cell
checks alone. The two small diodes of the IHP `d2s_sp2k` are not in this cell. In `rtie_pair`, `dvss` is a pin of
its own, apart from the ring net `vss`; in the pad both are DVSS.

## 4. Checks of sections 2 and 3

`bash scripts/primitives/passives/run_all.sh` (all cells, about 3 minutes), outputs in
`macros/passives/verification/<cell>/summary.json`. Every cell: Magic DRC 0; netgen "Circuits match uniquely.";
KLayout DRC (full deck) only die-coverage rules (`DCF.1d`, the 70 % global COMP density, also fires on the dense
capacitor cells); KLayout LVS "Netlists match"; shared flow of FLOW.md (`gf180prim.checks`): DRC 743 rules no
violation, LVS (combine=true) match, sak-drc COUNT 0, sak-lvs OK. **[V]**

Pictures: [capl_pair](img/capl_pair.png), [capm_pair](img/capm_pair.png), [capb_vref](img/capb_vref.png),
[capb_vcm](img/capb_vcm.png), [capb_cb](img/capb_cb.png), [rser_pair](img/rser_pair.png),
[rtie_pair](img/rtie_pair.png).

![capm_pair](img/capm_pair.png)

---

## 5. Slot primitives: `pnp8`, `bg_res`, `rvcm` (and `capb_cb`)

The strip under the art is 37.35 um high (common rules, section 2); slot primitives are to be 33 um or less. All three
are Metal1 / Metal2 only.

| Cell | Height (um) | Width (um) | Fits 33 um |
| --- | --- | --- | --- |
| `pnp8` | 29.84 | 29.84 | yes, 3.2 um to spare |
| `bg_res` | 18.08 | 112.00 | yes |
| `rvcm` (outside the box) | 14.49 | 47.60 | yes |
| `capb_cb` | 17.77 | 18.44 | yes |

### `pnp8`: bandgap PNP array 1 : 8

Generator `pnp_array.py`. The device is the PDK's own fixed layout of `pnp_05p00x05p00` (emitter 5 x 5 um, n-well base
ring, p+ collector ring, DRC_BJT and LVS_BJT markers; `libs.tech/klayout/tech/pymacros/klayout_api_cells/bjt/`),
copied without its text labels, 3 x 3 at a pitch of 8.68 um: Q1 (net `ea`) in the centre, 8 x Q2 (net `e2`) around it,
as the IHP `bg_pnp_c` and the October GF180 `ClassABBiasBG` (Q1 m=1, Q2 m=8). Base = collector = substrate, as in the
Banba core: each base ring is joined to its collector ring by Metal1 at the four corners, all collector rings form one
Metal1 grid, tied to an outer p+ ring.

Metal2: `e2` as a "C" through the eight outer emitters, open between the bottom-left and bottom-centre devices; `ea`
leaves the centre emitter downwards through that opening (over the bottom-centre emitter, no via there).
**Since 11 Dec (owner): no `ea` line.** `ea` is a 2.4 x 2.4 um Metal2 pad with 4 x 4 Via1 on the centre emitter, its pin
a Metal2 label at the emitter centre, (12.64, 12.64) in the 25.28 x 25.28 um cell. l2 routes to it: in Metal2 through
the opening of the C (free channel x 10.64 to 11.84 um, where the line ran; `ea_channel_x_um` in `pnp8.json`), or
from above.

Pins: `e2` Metal2 at (14.92, top = 29.84), `ea` Metal2 at (13.52, bottom = 0), `vss` ring (Metal1 label at (0.8,
14.92)). Emitter centres (um): row y 6.24 / 14.92 / 23.60, column x 6.24 / 14.92 / 23.60; Q1 at (14.92, 14.92).

If a 10 x 10 um emitter is wanted (`--device pnp_10p00x10p00`), the array grows to about 45 um and no longer fits the
strip; a 1 x 9 row (Q2 Q2 Q2 Q2 Q1 Q2 Q2 Q2 Q2) would then be the way, common centroid in x only. Not built.

**Packing (owner, 9 Dec: share the p+ guard rings if legal).** Two layouts were built and checked:

- *Shared collector rings* (`--share`, pitch 7.54 um, 23.76 x 23.76 um, one ring segment between neighbours, its
  contacts drawn once). Magic DRC 0 and netgen match, but the PDK KLayout deck rejects it whichever way DRC_BJT is
  drawn. One marker over the array: the LVS deck takes each collector terminal from the extents of the p+ COMP inside
  DRC_BJT (`bjt_derivations.lvs`), so all nine collectors become one box and `ea`, `e2` and `vss` short. One marker
  per device, cut on the shared segment with a 0.02 um gap: KLayout LVS matches, but BJT.2 fires 9 times (each
  DRC_BJT must cover all the p+ COMP in psub it touches, `drc_bjt.rb:41`, i.e. the whole shared grid) and DF.3c_LV
  28 times (0.32 um COMP space inside DRC_BJT, broken at the cut). **Not legal under the KLayout deck; not used.** **[V]**
- *Separate rings, closer* (default since 9 Dec): collector-ring COMP 0.34 um apart (DF.3c_LV 0.32; the PDK's DRC_BJT
  is 0.16 um beyond the COMP, so the markers stay 0.02 um apart and 0.18 um from the other device's COMP, BJT.3 0.1),
  p+ implant filled across the gaps (else PP.2 0.40), pitch 8.30 um (was 8.68). All checks pass. **[V]**

### `bg_res`: bandgap resistors of `bg_core_pd`

Generator `bg_res.py`: resistor chains of one unit stripe, interleaved in one matched row. A chain is made of pairs
of adjacent stripes (Metal1 U-turn at the bottom); consecutive pairs of one resistor are joined by Metal2 tracks in
the top channel. With an even stripe count both ends are pins on the top edge; with an odd count the chain ends in a
single stripe whose far end is a pin on the bottom edge. Pairs are split evenly into a left half that interleaves the
resistors and a right half that mirrors it; odd pairs and the single stripes go to the centre: every resistor has
its centroid at the centre of the row; R1A and R1B are interdigitated.

**Values:** g2-slot DEVICES.md v3 (branch `claude/g2-slot`, 19:00 UTC; `macros/bg_core_pd/netlist/source/bg_core_pd.spice`
there: `r1a=259u r0=24u r1b=235u rc=75u`, W 1 um), and the vcm resistor RVCM of `vcm_rb` (1 x 216 um, `ivcm` to vss),
which must use the same segment. All five are built from one unit stripe of 1 x 7.90 um (8.32 kOhm typ, 25 C); the
counts are the integer set with the smallest ratio error over R1A, R1B, R0 and RVCM among unit lengths 5 to 25 um
(search in the run log; the 5.86 um set is 0.36 % at worst but needs 134 stripes instead of 100).

| Resistor | Cell | Ends (top / bottom edge) | Stripes | R drawn (typ, 25 C) | Schematic | Difference |
| --- | --- | --- | --- | --- | --- | --- |
| R1A | `bg_res` | ea / vssr, both top | 32 | 266.1 kOhm | 267.1 kOhm | -0.35 % |
| R1B | `bg_res` | vssr (top) / eb (bottom) | 29 | 241.2 kOhm | 242.3 kOhm | -0.47 % |
| R0 | `bg_res` | e2 (top) / eb (bottom) | 3 | 24.95 kOhm | 24.91 kOhm | +0.17 % |
| RC | `bg_res` | vpc (top) / vpg (bottom) | 9 | 74.85 kOhm | 77.46 kOhm | -3.37 % (compensation only) |
| RVCM | `rvcm` | ivcm (top) / vssv (bottom) | 27 | 224.6 kOhm | 222.8 kOhm | +0.81 % |

Ratios: R1A / R1B +0.13 %, RVCM / R1A +1.16 %. Schematic values by the model formula (`rstripes.r_seg`) for one stripe
of the schematic's length. **[V]** by formula. The schematic should be back-annotated to these segments.

Note for the bandgap: a 7.90 um stripe carries 2.1 % of its resistance in the two heads, whose temperature coefficient
in the model is -7.92e-3 / K against -0.94e-3 / K of the body (`sm141064.ngspice:38861-38866`), so the chains' first-
order TC is about -1.09e-3 / K instead of -0.97e-3 / K of the pads' 36.3 um stripes. **[I]** The back-annotated
simulation shows its effect.

`bg_res`: 112.00 x 18.08 um (2025 um2), under the art; pins (Metal2) top edge (y 18.08): ea 5.6, vpc 16.8, e2 57.4,
vssr 106.4; bottom edge (y 0): eb 54.6, vpg 56.0; ring `sub` (Metal1 label at (0.8, 9.04)).
`rvcm`: 47.60 x 14.49 um (690 um2), outside the art box with the bypass (DEVICES.md v3); pins ivcm (5.6, top edge
y 14.49), vssv (22.4, bottom edge); ring `sub`. Same stripe, orientation and pitch as `bg_res`; it matches `bg_res` as
well as two separate rows can (the slot places them apart).
`vssr`, `vssv` (to ground, `vss` in the slot) and `sub` (the rings) are separate pins, one net in the slot.
New values: change the `--res` spec (name:a:b:stripes) and `--unit-l` in `run_all.sh`, rerun.

### Checks of section 5

Both cells, `bash scripts/primitives/passives/run_all.sh pnp8 bg_res`: Magic DRC 0; netgen "Circuits match uniquely."
(`pnp8`: 9 -> 2 devices after merging the 8 parallel Q2); KLayout DRC only die-coverage rules; KLayout LVS "Netlists
match" (`pnp8`: nine `Q` devices, AE = 25 um2 each); shared flow of FLOW.md: DRC 743 rules no violation, LVS match,
sak-drc COUNT 0, sak-lvs OK. **[V]** (`macros/passives/verification/{pnp8,bg_res}/summary.json`)

![pnp8](img/pnp8.png)

![bg_res](img/bg_res.png)

---

## 6. Fit in the pads' free zone

Zones of `macros/gf180_cm_io/docs/ROOM_AND_LAYERS.md` (branch `migration`, `48f64ea`): D0 70 x 54.75, D1 70 x 35,
D2 / D3 17.75 x 47.25 um; variant `cdm_right`: D0' 37.25 x 137, D1' 32.75 x 54.75, D2' 32.75 x 35 um. Sizes as drawn
(x by y), rotation by 90 degrees allowed. **[V]** by comparison of the numbers, not placed.

| Cell (pad) | Size (um) | Fits |
| --- | --- | --- |
| `deg_r6_ab` / `deg_r6` (in) | 42.20 x 45.29 / 43.40 x 45.29 | D0; not D0' (wider than 37.25 either way) |
| `deg_r4_ab` / `deg_r4` (out) | 31.00 x 44.09 / 32.20 x 44.09 | D0, D0', D1' |
| `deg_r3` (in, x 2) / `deg_r2` (out, x 2) | 26.60 x 43.49 / 21.00 x 42.89 | D0, D0', D1', D2 / D3 rotated: no (17.75 um) |
| `capl_pair` (in) | 25.76 x 15.77 | every zone (D2 / D3 rotated) |
| `capm_pair` (out) | 50.68 x 26.37 | D0, D1; rotated D0' |
| `rser_pair` (out) | 13.80 x 9.40 | every zone |
| `rtie_pair` (in) | 9.80 x 10.40 | every zone |
