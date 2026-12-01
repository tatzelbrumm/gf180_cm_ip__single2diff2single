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
| `capl_pair` | input pad CLP, CLN (g2-input-pad v2) | `cap_nmos_06v0` x 2 | 15 x 15 | 35.76 x 20.77 | 743 | voutp (10.12, top), voutn (25.64, top); S/D on `vss` (ring) |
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

## 5. Slot primitives under `papst_text`: `pnp8`, `bg_res` (and `capb_cb`)

The strip under the art is 37.35 um high (common rules, section 2); slot primitives are to be 33 um or less. All three
are Metal1 / Metal2 only.

| Cell | Height (um) | Width (um) | Fits 33 um |
| --- | --- | --- | --- |
| `pnp8` | 29.84 | 29.84 | yes, 3.2 um to spare |
| `bg_res` | 16.72 | 119.00 | yes |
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

Pins: `e2` Metal2 at (14.92, top = 29.84), `ea` Metal2 at (13.52, bottom = 0), `vss` ring (Metal1 label at (0.8,
14.92)). Emitter centres (um): row y 6.24 / 14.92 / 23.60, column x 6.24 / 14.92 / 23.60; Q1 at (14.92, 14.92).

If a 10 x 10 um emitter is wanted (`--device pnp_10p00x10p00`), the array grows to about 45 um and no longer fits the
strip; a 1 x 9 row (Q2 Q2 Q2 Q2 Q1 Q2 Q2 Q2 Q2) would then be the way, common centroid in x only. Not built.

### `bg_res`: bandgap resistors (provisional values)

Generator `bg_res.py`: resistor chains of one unit stripe, interleaved in one matched row. A chain is made of pairs
of adjacent stripes (Metal1 U-turn at the bottom); consecutive pairs of one resistor are joined by Metal2 tracks in
the top channel, so both ends of every resistor are pins on the top edge. Pairs are split evenly into a left half that
interleaves the resistors and a right half that mirrors it (an odd pair goes to the centre): every resistor has its
centroid at the centre of the row; R1A and R1B match.

**Provisional instance** (the GF180 bandgap is not designed yet; g2-slot DEVICES.md v1 says so): the October GF180
`ClassABBiasBG` values (`macros/ClassABBias/scripts/bg_reference.spice`: `ppolyf_u_3k` W 1 um, R1A 118.1 um, R0
32.8 um, R1B 107.4 um, about 354 / 98 / 322 kOhm) re-expressed in `ppolyf_u_1k_6p0` unit stripes of 1 x 9.53 um
(10.0 kOhm typ, 25 C):

| Resistor | Ends | Stripes | R (typ, 25 C) |
| --- | --- | --- | --- |
| R1A | ea - vssr | 36 | 359.9 kOhm |
| R0 | eb - e2 | 10 | 100.0 kOhm |
| R1B | eb - vssr | 32 | 319.9 kOhm |

Size 119.00 x 16.72 um, 2 dummies per end, 3 track rows. Pins (Metal2, top edge y 16.72): ea 5.6, eb 16.8, e2 102.2,
vssr 113.4; ring `sub` (Metal1 label at (0.8, 8.36)). `vssr` is the bottom end of R1A and R1B (`vss` in the core) and
`sub` the substrate ring: separate pins here, one net in the slot. New values: change the `--res` spec in
`run_all.sh` (name:start:end:pairs) and `--unit-l`, rerun.

### Checks of section 5

Both cells, `bash scripts/primitives/passives/run_all.sh pnp8 bg_res`: Magic DRC 0; netgen "Circuits match uniquely."
(`pnp8`: 9 -> 2 devices after merging the 8 parallel Q2); KLayout DRC only die-coverage rules; KLayout LVS "Netlists
match" (`pnp8`: nine `Q` devices, AE = 25 um2 each); shared flow of FLOW.md: DRC 743 rules no violation, LVS match,
sak-drc COUNT 0, sak-lvs OK. **[V]** (`macros/passives/verification/{pnp8,bg_res}/summary.json`)

![pnp8](img/pnp8.png)

![bg_res](img/bg_res.png)
