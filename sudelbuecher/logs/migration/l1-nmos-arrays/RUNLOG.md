# RUNLOG of session `l1-nmos-arrays` (gf180mcuD migration)

Design repository `tatzelbrumm/gf180_cm_ip__single2diff2single`, design branch `claude/l1-nmos-arrays`; this
folder on `sudel_buecher`. Times UTC.

## 2026-12-01, about 15:00 to 17:00

**Start.** Read `docs/launch/COMMON_RULES.md` and `docs/launch/L1_primitives_TASK.md` (branch `migration`) and
created `claude/l1-nmos-arrays` from `migration`. Merged `migration` again at 03254e5: the art constraint is a strip
of 455.25 x 37.35 um, Metal1/Metal2 preferred, Metal4/Metal5 forbidden under the art.
`pip install --break-system-packages docopt-ng` and `export USER=root` done.

**Tools: broken container.**
- `which klayout`: nothing. Only the pip module `klayout` 0.30.12 is installed, which has no Ruby, so the PDK's DRC
  and LVS decks cannot run.
- magic, netgen and xschem: `libtcl8.6.so: cannot open shared object file` (`outputs/tools_broken.txt`).
- `/foss/setup.log` (`outputs/foss_setup.log`): `503 Service Unavailable` from archive.ubuntu.com and
  security.ubuntu.com, `E: Unable to locate package tcl`, `SRC_APT_FAILED`, `MAGIC_FAILED`.
- `apt-get update` still answered 503 at 15:10 (`outputs/apt_update_2026-12-01.log`). HTTPS to the Ubuntu mirrors
  did not handshake through the proxy.
- KLayout's `.deb` 0.30.5 did download from www.klayout.org (65 MB). apt could not install it: libruby3.2,
  libgit2-1.7 and Qt5 are missing (`outputs/apt_install_klayout_deb.log`).
- I tried to fetch micromamba from conda-forge to get those libraries; the session's permission check refused it.
- Later, `g1-klayout-flow` pushed `scripts/primitives/env/install_klayout_noapt.sh` (branch
  `claude/g1-klayout-flow`, b9296a2): the `.deb` plus Qt and libgit2 from PyPI wheels, and the image's
  `/opt/ruby-3.2.6`. I tried to run it; the permission check refused that too. I did not try again.
- I told the coordinator (message) and `l1-pmos-arrays` (message).

**Decision.** Generate layouts with `klayout.db`. Check with KLayout's engine from Python:
- DRC: a port of the deck's rules for the layers drawn (`scripts/primitives/checks/drc_port.py`).
- LVS: `LayoutVsSchematic` with the deck's derivations for `nfet_06v0`, plus a port check
  (`scripts/primitives/checks/lvs_port.py`).
- Both are tested against broken layouts: `test_drc_port.py` (nine mutations) and `test_lvs_port.py`.

**Generator.** `scripts/primitives/mos_array.py`, polarity as a parameter. One or more rows of fingers, rows
alternating up and down, Metal2 buses on both sides of each row, Metal1 straps for nets with several buses, and a
guard ring whose sides can be opened. NMOS part: `scripts/primitives/nmos_arrays.py`. One command:
`scripts/primitives/run_nmos.py`.

**Mistakes found and fixed on the way:**
1. KLayout `Region.select_*` methods work in place. In the DRC port they shrank `comp`, `contact` and `via1`, so
   two mutations went unnoticed. Replaced by the non-mutating forms (`interacting`, `inside`, ...).
2. The end-terminal contacts were centred, which put them 0.13 um from the poly (CO.7 needs 0.15). Found by the
   DRC port once fix 1 was in; the contacts now sit 0.19 um from the poly, as the inner ones do.
3. LVS: `LayoutToNetlist.connect(a, b)` in Python does not make a layer conductive within itself. Gates and
   sources came out unconnected until `connect(a)` was added for every conducting layer.
4. LVS accepted a dangling drain in place of a pin net: the topology is the same. Added a port check: every
   reference pin must land on the layout net with the same label, as the deck's `flag_missing_ports`.

**DRC port on the PDK's own nfet PCell** (`draw_nfet`, 6 V, guard ring; `outputs/drc_port_on_pdk_nfet_pcell.txt`):
everything clean except `GRID 5 nm`, 24 times. The PDK PCell puts contacts at x = 1.724 um, off the 5 nm grid.
That is an observation about the PDK PCell, not about the primitives.

**Milestone 1** (design branch c603232 and 560a8c9): `nmirror_tree_slot` (110.6 x 9.8 um) and `nmirror_tree_pad`
(72.6 x 15.7 um). DRC port 0 violations, mutation test PASS, LVS port MATCH, negative test PASS
(`outputs/summary_milestone1.txt`). Docs: `docs/migration/l1-nmos-arrays/PRIMITIVES.md`, `SUMMARY.md`.

**Device tables appeared** on `claude/g2-slot` (`docs/migration/g2-slot/DEVICES.md`) and `claude/g2-output-pad`
(`docs/migration/g2-output-pad/DEVICES.md`). Next: regenerate the tree from the GF180 sizes; Oguey-Aebischer
NMOS pair M10/M11 and triode pair MCS/MCL (slot); output-pad sinks SX/SY and cascodes CX/CY.

## 2026-12-01, 17:05 to about 18:00

**Session stopped about 15:40 at the account's usage limit, resumed 17:05.** Coordinator messages read:
- `scripts/env/repair_setup.sh` on `migration` (d20e6fe) repairs the container.
- The Python re-implementations do not count as acceptance.
- `gf180prim` is accepted on `migration` (3823e0e, then 160eb85).

**Pushed what I had (a1d6036)**, merged `migration` (160eb85) and ran `bash scripts/env/repair_setup.sh`: 65 s,
KLayout 0.30.12, magic 8.3.706, netgen 1.5.332, "magic+PDK tech: ok" (`outputs/repair_setup_tail.txt`). The
permission check did not refuse it.

**PDK decks.** Moved this session's files into `scripts/primitives/nmos/` to avoid colliding with `gf180prim` and with
an `l1-pmos-arrays` file of the same name; `gf180prim` itself is untouched. `run_nmos.py` now writes both netlist
dialects with `gf180prim.netlist` and calls `gf180prim.checks.run_all` (`FLOW.md`). Result for the six primitives:
PDK KLayout DRC 743 rules, 0 violations; PDK KLayout LVS (`combine=true`, `check_ports=true`) "Netlists match";
Magic DRC COUNT 0; netgen "Circuits match uniquely". I read each from its log (f6ebf43). The PDK LVS deck also
rejects a Metal2 short, a cut gate and a missing via in `oa_npair_slot`
(`macros/nmos_primitives/verification/negative_pdk_lvs.txt`).

**Five more slot primitives** from `g2-slot` `DEVICES.md` v2 (0c6abd5): `nmirror_rb_slot`, `nmirror_bd_slot`,
`nfold_rb_slot`, `oa_nsmall_slot`, `nsw_rb_slot`. All pass (cef528b; `outputs/summary_pdk_decks.txt`).
`nmirror_rb_slot` was 243 um long with legs of 0.6 um fingers. I redrew it with 1.2 um fingers, with legs where the
count allows and a diffusion break next to each odd finger: 139 um. For that, `finger_row` now looks one finger
ahead when it chooses the orientation.

Coordinator told (message): the primitives are ready for acceptance. Open question to them: should the geometry be
moved onto `gf180prim.mos`?

## 2026-12-01, about 18:00 to 18:40

**Input pad** (`claude/g2-input-pad`, `docs/migration/g2-input-pad/DEVICES.md`):
- `nsink_s2d_pad`: group S, 17 fingers 6/6 um, SX 5, SY 5, SXC 3, SYC 3, BN 1. All counts are odd, so no
  symmetric pattern centres them. Added `cc_grid`, an annealing search on a 3 x 6 grid that minimises the
  centroid error (SX and SY weighted 10) and then the number of diffusion breaks.
- `ncasc_s2d_pad`, `nmirror_tree_s2d_pad`, `nsw_s2d_pad`.

**Output pad tree.** `nmirror_tree_pad` went from 86.5 to 72.6 um wide: NBPC is now in its own short row.

**End dummies.** They had inherited the row's outer terminal, so in the input sinks they sat on `x` and `y`: D = S on
a high-impedance fold node, about 90 fF from a 6 x 6 um gate. `finger_row` now turns the outer finger so that `vss`
or `vdd` faces outward, even at the cost of a diffusion break. The fold cascodes have neither, so their end dummies
are separate off strips (D = S = G = `vss`). Left as they are, on bias nodes: `oa_npair_slot` on `vres`,
`oa_triode_slot` on `vbr`.

**Result:** fifteen primitives, all pass the PDK KLayout DRC, the PDK KLayout LVS, Magic DRC and netgen (design
branch ef34a7d; `outputs/summary_pdk_decks.txt`). Coordinator told.

## 2026-12-01, about 18:40 to 19:20

**Output pad** (`claude/g2-output-pad` 5336c22): its `DEVICES.md` has taken over this session's finger counts
(SX / SY nf 8, CX / CY nf 4). Group G13 now includes BN, so BN, the `vbn` diode with its own gate, is in both
tree primitives. `nmirror` takes a gate per device (`gates`) and devices in an extra row (`side`).

**New primitives:**
- `nab_d2s_pad`: G10 NCL / NCA common centroid; G9 FNL / ABN / RN2 as strips.
- `nmisc_d2s_pad`: the 50 um-long PDE1 / PDE2 in rows of their own, which cut the width from 110 to 60 um.
- `bg_npair_slot`, `bg_nsmall_slot`: the bandgap's NMOS (`claude/g2-slot` fde9cd5).

**Result:** nineteen primitives, all pass the four checks (design branch b0002f3; `outputs/summary_pdk_decks.txt`).
Not drawn: SB (bulk `vsso`) and the input pad's `s2d_en` IN / KP.

## 2026-12-01, about 19:20 to 19:50

**Coordinator.** The first six primitives were accepted into `migration` (0affd34). No port onto `gf180prim.mos`.
The pad primitives must be narrower than 70 um and fit zones 35 to 55 um high (`macros/gf180_cm_io/docs/
ROOM_AND_LAYERS.md`); the input pad's cells as narrow as matching allows, for a 37 um strip. Replica rows are on
hold for `g2-slot` `DEVICES.md` v3. Agree on outline, pin and ring conventions with `l1-pmos-arrays`.

**Changes:**
- `nmirror` takes a `grid=(rows, cols)` that places legs with `cc_grid`; `cc_grid` got a y scale.
- `nmirror_tree_pad`: 3 x 3 grid of legs, BN and NBPC in a fourth row; 60.9 x 24.7 um (was 73.4 wide).
- `nsink_d2s_pad`: 3 x 3 grid of legs with a dummy leg in the centre, SX and SY exactly centred; 59.4 x 27.8 um
  (was 72.6 wide).
- `nmirror_tree_s2d_pad`: A B B A, one leg per row; 32.2 x 26.6 um.
- Input sinks: `nsink_s2d_pad` 3 x 6 (63.1 x 39.5 um, zone D0) and `nsink_s2d_narrow` 6 x 3 (42.6 x 64.3 um). The
  narrow form does not fit the 37 um strip at L 6 um with end dummies; reported.

**Result:** twenty primitives, all pass the four checks (13cf952; `outputs/summary_pdk_decks.txt`). Conventions
written into `PRIMITIVES.md` and proposed to `l1-pmos-arrays`.

## 2026-12-01, about 19:50 to 20:10

**`g2-slot` `DEVICES.md` v3** (c3268af): vcm is now bandgap current x RVCM; SH1/SH2, SY and CY are dropped.
- `nmirror_rb_slot`: NI 5 and NBP 2 fingers of 1.2 um in the order `IIPIPII`, which centres both exactly with two
  diffusion breaks; plus the SF strip. 79.8 x 8.6 um.
- `nfold_rb_slot`: F only, end dummies on `vdd`, plus the BNC strip.
- Switches and SKS at L 1 um.

All twenty primitives pass the four checks (dd3dc88). On the first push of `sudel_buecher` this evening, my retry
loop stopped after a rejected push: `git push | tail && break` tests tail's exit code, not push's. Fixed by testing
push itself; both branches checked against their remotes.

## 2026-12-01, about 20:10 to 20:25

`nen_s2d_pad`: the input pad's `s2d_en`, IN 2/1 um and keeper KP 1/50 um. KP is drawn as two fingers of 1/25 um in
series (node `kpm`), one per row, to fit the 37 um strip; this is a layout decision, passed on for
back-annotation. Twenty-one primitives pass the four checks (145751a). Every NMOS of the three device tables now
has a primitive, except SB (bulk `vsso`).

## 2026-12-01, about 20:30: conventions agreed, session idle

`l1-pmos-arrays` adopted this session's outline and pin conventions (944e980). Their PMOS cells have no substrate
ring; their n-wells are at least 0.85 um inside the outline, which keeps 1.25 um to this session's p+ ring on
abutment. Written into `PRIMITIVES.md` (2686c53). The coordinator asked this session to stay available for size
changes and for the integration sessions, and otherwise to stop to save the shared budget.

## 2026-12-01, about 22:40 to 23:10: request of l2-input-pad

`l2-input-pad` asked for the input sink group S at most 35.0 um wide, including the ring, for the side strip EL of
the wide input pad; height free up to about 110 um.
- A 9 x 2 grid came out at 35.26 um wide.
- Metal1 strap space as a parameter (`strap_sp`, default 0.40 um, 0.28 here) brought it to 34.78 x 93.53 um.
- With two columns and odd counts, each device sits about 0.65 um off centre in x. So `cc_grid` now also weighs the
  difference of the SX and SY centroids: 0.14 um in the EL form, 0 in `nsink_s2d_pad`.

Twenty-two primitives pass the four checks (design branch 5378770). `l2-input-pad` and the coordinator told.

## 2026-12-02, about 06:05 to 06:20: BN as one 6 um finger

Coordinator, from `l2-output-pad` `BACKANNOTATION.md` item 10: in `nmirror_tree_pad`, BN was 4 fingers of 1.5 um. The
narrow-width effect raised the output stage's I_Q by 15 %; one 6 um finger brings it back within 0.5 uA. BN is now
one strip `[vss, vbn]`, W 6 / L 6 um, in the fourth row (new `strips` argument of `nmirror`).
- Outline 60.88 x 24.68 -> 60.16 x 29.18 um.
- Pins of rows 0-2 unchanged; the row-3 buses 4.5 um higher.
- All four checks pass (2fb5dac).
- `nmirror_tree_slot` unchanged (BN in legs there).

Coordinator and `l2-output-pad` told.

## 2026-12-02, about 18:10 to 18:45: bandgap pair as a vertical stack with abutted gates

Owner, relayed by `l2-slot` ("rearrange the transistors so that they're side by side, with abutted gates") and
then directly in this session ("stack the transistors vertically so that the gates connect by abutment").
`s16_bg.gds` is `l2-slot`'s assembly; its NMOS pair is this session's `bg_npair_slot`.

New builder `scripts/primitives/nmos/stack_array.py`: one poly finger runs straight through a column of COMP
islands.
- `bg_npair_slot`: L 10 um, four 5 um islands from the bottom NA, NB, NB, NA, all with the source on the left; the
  two NB islands joined by Metal1 across their gap.
- Each lower level's terminals hang down into a gap holding its buses.
- Dummy columns: one finger through four `vss` islands each.
- First build: 39.04 x 31.51 um, all four checks pass (e7ee03a). NA and NB were 0.9 um apart in y because the inner
  gaps differed in height. Inner gaps made mirror-symmetric: centroids exact, 39.04 x 33.31 um, all four checks
  pass (69808bb).

`l2-slot` and the coordinator told; the dummies are now W 40 in total, all `vss`.

## 2026-12-02 18:21 to 2026-12-03 01:10: transistors rotated, gates connected by abutment (nine cells)

Owner, 18:21: "rotate the transistors to allow abutment of the gates. use bg_npair_slot.gds as example", then
"rotate bg_npair_slot.gds and show me the results before you work on other blocks."
- 18:23: `bg_npair_slot_r90`, the vertical stack turned by 90 degrees, shown next to the stack.
- Owner's question, answered: abutted gates (one poly line through several COMP islands, islands at least 0.36 um
  apart, `DF.3a_MV`) are legal in gf180mcuD.

Coordinator, 00:52: `docs/launch/PRIMITIVE_RELAYOUT_TASK.md` (migration 46ba5808, owner remarks per cell). This
session re-lays out nine cells. Device content stays (devices, W, L, total nf, nets); each cell must pass the four
checks and one negative test (the reference with one device W x 0.75 must not match). Per cell: size before and
after, a picture. Rule 0 (c9dde1c4): only these nine cells; `bg_nsmall_slot`, `nsw_rb_slot`, `oa_nsmall_slot` go
to `l2-slot`.

New builder `scripts/primitives/nmos/line_array.py`:
- Devices that share a gate net sit on ONE horizontal poly line through their COMP islands, 0.40 um apart.
- Gate contacts at both ends of the line.
- Sources below and drains above go to Metal2 buses; alternate lines are flipped.
- `vss` ring and east straps as before.
`run_nmos.py` additions:
- the negative test;
- legible renders: few layers, Poly2 red, COMP green, Metal1 blue, Metal2 pink, contacts white, vias yellow;
  the whole cell plus a zoom on the first gate abutment.
The `r90` trial is removed.

| Cell | Before (um) | After (um) | Commit |
| --- | --- | --- | --- |
| `bg_npair_slot` | 39.04 x 33.31 | 37.20 x 18.24 | 878fa926 |
| `oa_triode_slot` | 113.62 x 7.53 | 13.20 x 24.16 | 49df2047 |
| `oa_npair_slot` | 93.38 x 12.43 | 66.74 x 25.46 | 6d6f83b7 |
| `nmirror_rb_slot` | 79.78 x 8.63 | 22.00 x 13.56 | 3356ac1e |
| `nmirror_bd_slot` | 71.02 x 8.03 | 23.80 x 12.66 | e7527dc5 |
| `nfold_rb_slot` | 36.94 x 17.43 | 47.38 x 27.02 | 034c28db |
| `ncasc_d2s_pad` | 42.92 x 16.73 | 56.30 x 23.00 | bdacf5f1 |
| `ncasc_s2d_pad` | 23.24 x 22.83 | 47.38 x 21.00 | 687f73b0 |
| `nab_d2s_pad` | 25.46 x 23.18 | 35.86 x 19.90 | 8d0785d9 |

All nine pass. Read from the logs:
- PDK KLayout DRC: `DRC RESULT: SUCCESS (0 violations)`, 743 rules.
- PDK KLayout LVS: `Congratulations! Netlists match.`
- Magic DRC: `COUNT: 0`.
- netgen: `Circuits match uniquely.`
- Every negative test fails to match, as it should.

Departures, reported to the coordinator:
- **End dummies:** a dummy on a gate line takes the line's gate net (D = S = `vss`), so in seven cells its gate is
  no longer `vss` (or `vres` / `vbr`), and its W follows the island width. The alternative, a dummy on its own
  poly segment with G = `vss`, is offered.
- **`nfold_rb_slot`, rearranged** as the owner asked:
  - F (40/2, nf 4) as four 10 um islands on one `vbnc` line;
  - BNC (1/15) on a second `vbnc` line;
  - the end dummies DFLD (on no sheet) removed.

Owner, 01:00, after the `bg_npair_slot` picture: "Much better."
Docs: PRIMITIVES.md regenerated, SUMMARY.md and `macros/nmos_primitives/verification/RELAYOUT.md` updated (389ce580).
The pad blocks (`l2-input-pad`, `l2-output-pad`) rebuild once the coordinator accepts.

## 2026-12-03, about 01:06 to 02:10: compact alternatives, shared centre buses

Coordinator, 01:06: cells 6-9 received but not accepted. All four grew in area, and so did `oa_npair_slot`;
`nfold_rb_slot`'s upper half was empty. It asked for compact alternatives, without replacing the pushed cells, with
an area for each; the owner decides. Owner, in this session: "ncasc_s2d_pad ncasc_d2s_pad: unnecessary duplication
of center routes."

`line_array.py` got new options:
- `share`: one set of buses between facing lines;
- `orient`: the orientation of each line;
- `tb`: COMP to the first bus;
- `ring_gap`;
- `lying`: devices with the gate length along the line, in a band beyond the buses of a ring side.

Metal1 stubs that meet in a shared gap are checked for collisions and moved within their island if needed. Two
first-run DRC errors on `nab_d2s_pad_c` were fixed by that check: V1.2a (two same-net vias 0.03 um apart) and
M1.2a (same-net stubs 0.14 um apart).

With the options off the builder gives the pushed cells: XOR 0 on all nine.

| Compact cell | um | um2 (before / pushed) |
| --- | --- | --- |
| `oa_npair_slot_c` | 59.17 x 17.68 | 1046 (1161 / 1699) |
| `nfold_rb_slot_c` (BNC lying, DFLD back as end dummies) | 67.48 x 10.57 | 713 (644 / 1280) |
| `nfold_rb_slot_c0` (without DFLD) | 45.88 x 9.91 | 455 |
| `ncasc_d2s_pad_c` | 45.76 x 16.04 | 734 (718 / 1295) |
| `ncasc_s2d_pad_c` | 35.88 x 15.36 | 551 (531 / 995) |
| `nab_d2s_pad_c` | 33.46 x 13.36 | 447 (590 / 714) |

Compact settings:
- Metal2 buses 0.38 / 0.28 um;
- COMP to bus 0.15 um;
- islands 0.36 um apart;
- outermost bus to ring 0.30 um;
- end dummies back to their old D / S nets and total W; the gate stays the line's net.

All six pass PDK KLayout DRC, PDK KLayout LVS, Magic DRC and netgen, and every negative test fails to match, as it
should (83c92c8b). Table: `macros/nmos_primitives/verification/COMPACT.md`. Reported to the coordinator; renders
sent to the owner.

## 2026-12-03, about 01:27 to 01:45: compact forms adopted under the original names

Owner decisions, relayed by the coordinator at 01:26:
- **Dummies:** a dummy on a gate line takes the line's gate net, whichever is more compact, for all cells.
- **DFLD removed:** `nfold_rb_slot` takes the `_c0` form.
- **Compact forms:** they become `oa_npair_slot`, `nfold_rb_slot`, `ncasc_d2s_pad`, `ncasc_s2d_pad` and
  `nab_d2s_pad`, with the same ports. The `_c` / `_c0` names and the first re-layout of these five are retired.

Gate-net dummies made only `oa_npair_slot` smaller: with D = S = `vss` instead of `vres` the outer drain side needs
no bus, which takes it to 59.17 x 17.02 um (1007 um2).

Ports were compared with the pushed versions and with the netlists before the re-layout (b8700b04): the same nets.

All nine gate-line cells were rerun: PDK KLayout DRC, PDK KLayout LVS, Magic DRC, netgen and the negative test
pass, all read from the logs. XOR against the previous commit:
- 0 for the four unchanged cells;
- 0 for nfold / ncasc_d2s / ncasc_s2d / nab against their `_c` / `_c0` forms;
- `oa_npair_slot` differs from `oa_npair_slot_c` in the dummy nets only.

Pushed as 1a0459ac. The coordinator has the commit and the rerun command, and will accept by rerun and XOR.

## 2026-12-03, about 01:32 to 01:55: BNC out of nfold_rb_slot, guard ring of one contact row

Owner remarks, relayed by the coordinator (migration 67245e31):
1. `nfold_rb_slot`: "maybe the long narrow transistor on top should be taken out of the array structure". BNC
   leaves the cell, and l2-slot places it as a single transistor. The cell is now F on one `vbnc` gate line. It has
   no end dummies, since DFLD was removed; I told the coordinator, whose message assumed end dummies.
2. "DOUBLE GUARD RING MAY BE EXCESSIVE". The nine gate-line cells now have a ring of one contact row: 0.38 um P+
   COMP and Metal1, one 0.22 um contact with 0.08 um enclosure. The Via1 of a `vss` bus still fits, and the contact
   column has a gap under it. Each side is 0.46 um smaller.

Latch-up:
- The KLayout deck has no `LU.*` rule.
- Design manual 14.3.1 (read on gf180mcu-pdk.readthedocs.io, `drm_14_3_1`), LU.3, LV / MV outside DNWELL: Psub tap
  to every point on the NCOMP boundary at most 15 um for MV. It limits distance only, not tap width.
- Checked per cell by sampling every NCOMP edge every 0.1 um. Worst case 7.83 um (`bg_npair_slot`).

Area in um2, before -> after:

| Cell | Before | After |
| --- | --- | --- |
| `bg_npair_slot` | 679 | 628 |
| `oa_npair_slot` | 1007 | 938 |
| `oa_triode_slot` | 319 | 285 |
| `nmirror_rb_slot` | 298 | 266 |
| `nmirror_bd_slot` | 301 | 269 |
| `nfold_rb_slot` (also without BNC) | 455 | 308 |
| `ncasc_d2s_pad` | 734 | 678 |
| `ncasc_s2d_pad` | 551 | 505 |
| `nab_d2s_pad` | 447 | 405 |

All nine pass the four checks and the negative test (6e33ad80). The other 13 cells keep the double ring; their
estimated saving (19 to 162 um2) is listed in `macros/nmos_primitives/verification/RING.md`. The coordinator has the
commit and the rerun command.

## 2026-12-03, about 01:39 to 01:45: latch-up table with l2-slot's checker

The coordinator pointed to l2-slot's `scripts/l2_slot/lu_check.py` (`claude/l2-slot` bf1f9e2e), which checks LU.3,
LU.4 and the LU.7 guideline. Run unchanged on the nine cells:
- LU.3 (MV 15 um, source / drain diffusion only): 1.97 to 6.27 um.
- LU.7 (tap contacts / gate area >= 3 %): 3.5 % (`bg_npair_slot`, L 10 gates) to 18.1 %.
- Everything ok; LU.4 does not apply (no PMOS).

Added to `macros/nmos_primitives/verification/RING.md` (2b1982e1) and sent to the coordinator.

## 2026-12-03, 01:41: nine cells accepted

The coordinator accepted the nine gate-line cells at 6e33ad80 (migration acd6d4d5, `ACCEPTANCE.md`):
- rerun rc 0, all checks PASS;
- XOR 0 against the committed GDS for all nine;
- `lu_check.py` gives the same values as mine.

`nfold_rb_slot` without end dummies is confirmed as correct, since the owner removed DFLD. The other 13 double-ring
cells: no action until the owner decides. The pad blocks can now rebuild on the new cells.

## 2026-12-03, about 01:45 to 02:05: one-row guard ring on the other 13 cells

Owner, in this session, to "whether my other 13 cells also move to a single-contact-row guard ring": "Yes."

`mos_array.py` default ring: 0.38 um, one contact row, and no contact under the vias of the ring-net buses.
`run_nmos.py all`:
- All 22 cells pass the four checks and the negative test, read from the logs.
- The nine accepted gate-line cells are unchanged (XOR 0).
- The 13 are each 0.92 um smaller in W and H (19 to 162 um2).
- Three of them (`bg_nsmall_slot`, `nsw_rb_slot`, `oa_nsmall_slot`) are l2-slot's to break up; the coordinator was
  told.

Latch-up (`lu_check.py`, on the double-ring and on the single-ring GDS files):
- **LU.3 > 15 um in `nsink_s2d_pad` (18.47) and `nsink_s2d_narrow` (19.82); `nsink_s2d_el` at 15.00.**
  - The numbers are the same with the double ring: the violation predates this change.
  - The middle of the grid is too far from every ring side, so it needs a tap strip inside the cell.
  - Left for the owner.
- LU.7 (guideline, 3 %): the four sink cells drop to 1.8 to 2.6 % with one contact row; they had 3.9 to 5.3 % with
  two.

Pushed 89ed17e7; table in `macros/nmos_primitives/verification/RING.md`. Reported to the coordinator.

## 2026-12-03, about 01:57 to 02:20: P+ tap strips in the four sink cells

Owner decision "tap strip", relayed by the coordinator: add a P+ substrate tap strip inside `nsink_d2s_pad`,
`nsink_s2d_pad`, `nsink_s2d_narrow` and `nsink_s2d_el`, between the grid rows. Targets: LU.3 within 15 um with
margin and LU.7 >= 3 % with the single ring.

New `mos_array.py` option `taps_after`:
- a 0.38 um P+ strip with one contact row, 0.6 um from the rows on both sides, so 0.98 um of height per strip;
- joined to the west ring; the east end stops 0.26 um short of the Metal1 straps;
- the strip contacts start 0.3 um inside the strip, clear of the ring's contact column.

I evaluated the options with `lu_check.py` as a library and chose symmetric placements with the fewest strips that
give LU.7 >= 3.25 %. LU.3 and LU.7, before -> after:

| Cell | Strips after rows | Size (um) | LU.3 (um) | LU.7 |
| --- | --- | --- | --- | --- |
| `nsink_d2s_pad` | 0 | 58.46 x 27.89 | 12.63 -> 5.93 | 2.6 -> 3.4 % |
| `nsink_s2d_pad` | 0, 1 | 62.18 x 40.57 | 18.47 -> 6.32 | 2.3 -> 3.7 % |
| `nsink_s2d_narrow` | 0, 1, 3, 4 | 41.66 x 68.18 | 19.82 -> 9.52 | 1.9 -> 3.3 % |
| `nsink_s2d_el` | 0, 1, 3, 4, 6, 7 | 33.86 x 98.49 | 15.00 -> 9.52 | 1.8 -> 3.3 % |

All four pass the four checks and the negative test (b38a9b66). Pin shifts (W pins in x unchanged, E pins -0.92 um
against the double ring; y +0.98 um per strip below a row) are in `RING.md`, and were sent to the coordinator for
l2-input-pad and l2-output-pad.

Slip: one edit script ran in an unquoted heredoc, so the shell tried to run the backtick-quoted names as commands
(all failed with "not found"). I checked the diffs: the documents were right, and the one missed edit (doc
generator) was redone with a quoted heredoc.

## 2026-12-03, about 02:09 to 02:25: new cell nmirror_tree_rb

Coordinator, owner decision 3: SF is separate from NI. New cell `nmirror_tree_rb` for the `bias_tree_rb` sheet,
from g2-slot 11839d6e (`pad_ref_rb.spice`), all on gate `ni`:
- NI: d = g = `ni`, 6/6 nf 5;
- NBP: d `vbp`, 2.4/6 nf 2;
- MDTN6: D = S = `vss`, 2/6;
- MDTN7: D = S = `vss`, 2.4/6.
SF is l2-slot's single transistor.

Layout:
- One gate line `ni`, L 6: MDTN7 MDTN6 NI NI NBP NI NBP NI NI MDTN6 MDTN7.
- Islands 1.2 / 1.0 um; NI and NBP centred exactly.
- Compact settings, one-row ring: 20.28 x 10.53 um, 214 um2 (`nmirror_rb_slot` with SF: 266 um2).

All checks and the negative test pass (6a567e6a); lu_check LU.3 1.97 um, LU.7 7.4 %. MDTN6 and MDTN7 merge in
LVS (same terminals). `nmirror_rb_slot` is retired once the coordinator accepts.

## 2026-12-03, about 02:13 to 02:45: one S/D channel for facing rows; nmirror_rb_slot retired

Coordinator, owner remark on `nsink_s2d_pad`: "the wires between the top rows look redundant". Rows 1 and 2 had a
5-track channel each, with the same nets, back to back. Task: one channel for facing rows, in the four sink cells
and in every other cell with back-to-back channels of the same nets; LU.3 / LU.7 must still pass.

`mos_array.py` `share_sd` (default on):
- **Track order:** where a terminal of the lower row and one of the upper row are closer in x than a via land plus
  the Metal1 space, the lower row's net goes below the upper row's. The shortest-stub valid order is used.
- **Split ring net:** where no order exists (`nsink_s2d_pad`), the ring net gets a bottom and a top track.
- **Tap strip:** a strip in a merged channel is the `vss` track. P+ COMP continuous, Metal1 broken at crossing
  stubs, no contact under a via, a via from each Metal1 piece to the `vss` bus.
- **Strip placement:** chosen again for the lowest height with LU.7 of about 3.25 %.
- **Regression:** with sharing off, all 23 cells are XOR 0 against HEAD.

The eight cells with facing channels get lower:

| Cell | Height (um) | LU.3 (um) | LU.7 |
| --- | --- | --- | --- |
| `nsink_d2s_pad` | 27.89 -> 24.91 | 7.12 | 3.2 % |
| `nsink_s2d_pad` | 40.57 -> 35.79 | 6.32 | 3.4 % |
| `nsink_s2d_narrow` | 68.18 -> 64.10 | 5.43 | 3.5 % |
| `nsink_s2d_el` | 98.49 -> 88.45 | 8.48 | 3.2 % |
| `nmirror_tree_pad` | 28.26 -> 27.16 | | |
| `nmirror_tree_s2d_pad` | 25.71 -> 22.61 | | |
| `nen_s2d_pad` | 15.61 -> 14.51 | | |
| `nmisc_d2s_pad` | 25.41 -> 24.31 | | |

The last three are also 0.78 um narrower, because fewer nets need straps. All 23 cells pass the four checks and
the negative test; the other 15 are XOR 0. Pins: `macros/nmos_primitives/verification/MERGED_PINS.txt`.

The coordinator accepted `nmirror_tree_rb` (6a567e6a). `nmirror_rb_slot` is out of the generator; its files are
kept, with a note in `macros/nmos_primitives/RETIRED.md`. Pushed 20604d0c.

The hook asked twice to commit while `run_nmos.py all` was rewriting the files. I waited for the run to finish (a
Monitor on its result file) and committed after all checks.

## 2026-12-03 02:45 to 2026-12-04 15:09: idle; 2026-12-04, about 15:09: logs exported

No work between the last report (merged S/D channels, 20604d0c) and the coordinator's message of 2026-12-04 15:09.
That message relayed the owner's request: export the running log and the chat log through now, with a header that
names no model, model identifiers and personal addresses redacted, and no internal reasoning trace. Done:
- chat log `sudelbuecher/chatlog/2026-12-01_opus_migration_l1-nmos-arrays.md` exported again with
  `export_chatlog.py` and redacted: the header names no model; "Claude <model>" in the commit attribution lines
  becomes "Claude", model ids in the exporter commands become `[model]`. No personal address was in it (the only
  address is the attribution's noreply address);
- its README entry updated;
- this entry appended.

## 2026-12-08, about 16:54 to 18:30: task R step 1 report

Coordinator, task R (owner 8 Dec): the split pads are re-joined into one 75 um-wide rectangle per pad, then a stretto
round. Step 1 (`docs/launch/L2_REJOIN_STRETTO_TASK.md`, migration e269f33a), due 9 Dec 10:00 UTC: per NMOS primitive
used in the pads or the slot, its current outline, the changes since 4 Dec, proposed compactness improvements with
sizes, and what the block must supply where a cell drops a guard structure (LU.*). No cell changes until confirmed.

- **State:**
  - no change since 4 Dec; the last change is 20604d0c, and the owner's last word to me was "Yes" on 3 Dec;
  - `nmirror_tree_slot` is unused;
  - `s16_core` on `migration` still places the retired `nmirror_rb_slot`.
- **Sizes:** computed with a scratch copy of the builders, with experimental options: ring sides off (block
  supplies the tap) and end dummies off (neighbour). Plus estimates of narrow 1 um gate-line dummies, F as one
  island, and a gate-line form of the L 6 um finger-row pad arrays (sinks, trees), and latch-up figures for each.
- **Main results:**
  - narrow dummies: `bg_npair_slot` 628 -> 490 um2, `ncasc_s2d_pad` 505 -> 389 um2;
  - gate-line form of the sinks and trees: 26 to 44 % smaller, but the sinks then need tap strips for LU.7;
  - ring dropped: 1.3 to 1.8 um per direction; for the sinks it would make the block supply 144 to 200 um of
    tap, so they should keep their ring except on sides shared with a neighbour.

Report `docs/migration/l1-nmos-arrays/STEP1_REPORT.md` (f04b9578); sent to the coordinator with the question which of
the five proposals to make. From now on the commit attribution line carries no model name ("No model identifiers in
files or commits", task R brief).

## 2026-12-08, about 17:02 to 17:31: task R step 1 built

Owner decisions 8 Dec 17:20 (`L2_REJOIN_STRETTO_TASK.md`, "Decisions"): build proposals 1 (narrow end dummies) and
2 (F of `nfold_rb_slot` as one island); proposals 4 and 5 on an l2 session's request; proposal 3 not in this round.
Owner at 17:25: "Make it faster if you can": push each cell as soon as it passes.

- **Narrow end dummies (1 um)**, e171c992 and 0e6bbdd3:
  - `oa_npair_slot` 56.92, `nmirror_bd_slot` 21.88, `ncasc_d2s_pad` 39.34, `ncasc_s2d_pad` 26.96 um wide
    (e171c992);
  - `bg_npair_slot` 28.28, `nab_d2s_pad` 27.29 um wide (0e6bbdd3);
  - heights unchanged.
- **`nfold_rb_slot`:** F as one 40 um island, 43.88 x 6.84 (e171c992).
- **l2-input-pad requests:**
  - ringless `nsw_s2d_pad` 26.73 x 12.15 and `nen_s2d_pad` 28.95 x 13.65 (e551c772);
  - `nmirror_tree_s2d_pad` without its west ring side, 29.85 x 22.61 (9b06492a).
- **Shared tree/sink dummy:** not feasible (5 rows of W 1.5 against 3 rows of W 6, separate diffusions); l2-input-pad
  took the shared ring side instead.
- **A cell without a substrate tap fails on its own:** `DF.14_MV` (the deck's coded 15 um tap distance) and LVS (bulk
  on `SUB`). New in `run_nmos.py`: a test fixture (the cell plus a one-row P+ ring tied to its `vss` pins) gets all
  four checks and the negative test. The bare cell's DRC may show `DF.14_MV` only.
- **Row builder:** at an open ring side, the adjacent ring bars stop 0.16 um inside the outline so that their P+
  extends beyond COMP. The first build of the tree had failed `PP.5di`.
- **Checks:** every changed cell passes all checks and its negative test. The cells the full run regenerated
  without change are XOR 0 and were restored.
- **Docs:** `BACKANNOTATION.md` started (F nf 4 -> 1, dummy W totals, earlier layout decisions); SUMMARY /
  PRIMITIVES / STEP1_REPORT updated (a2e2233c).
- Coordinator and the three l2 sessions have the commits and outlines.

## 2026-12-08, 17:38: step 1 accepted

The coordinator accepted a2e2233c by rerun (`run_nmos.py all`: 22 cells PASS, XOR 0 on all 25 GDS). It is merged
into `migration` (merge 0ef1b7aa, record 163a80d9). Step 1 is closed; standing by for l2 requests (proposals 4 and 5
on demand).

## 2026-12-09: owner rejects the step-1 acceptance; rework

Owner: "accepting your step-1 work was completely premature", with a list of corrections per cell, and "Also update
your layout skills, learning from the corrections"; then: "there are layout drawing skills in
sg13cmos5l_cm_ip__single2diff2single that you should have used as template".

- **l2 sessions and coordinator told** (before any change) that the primitives are being reworked and not to start
  updating yet.
- **Template found**: IHP repository, branch `sudel_buecher`, `agents/A3_oa_nmos_primitives/out/skill` (rotated-row MOS
  arrays) and `agents/A4_oa_pmos_primitives/out/skill` (compact MOS primitives), plus the block-assembly skill of
  `bg_core_pd_2026-10-28`. Most corrections are rules there already (rotated fingers on one gate strip, up to three
  vias per finger, pure rows / one track per line, coda for small devices, narrow strapped dummies, ties only where
  latch-up needs them).
- **Line builder** (4b8c663b): S/D stubs as wide as 2-4 vias; clash test with the islands' pads and Euclidean
  corners (first DRC failure: M1.2a 0.215 um corner to corner in `nab_d2s_pad`); same-net landings bridged; options
  for strapped dummies, P+ tap channels, local series nodes, open / absent ring sides. Nine gate-line cells
  regenerated: same size, 2-4 vias, all checks pass.
- **Rework of the other cells**: trees and sinks as gate lines in their old patterns, `nsw_rb_slot` two lines,
  `nsw_s2d_pad` / `nen_s2d_pad` / `nmisc_d2s_pad` cut down to the same-size / series devices (the rest out, for the
  l2 stages), gate heads per device in `oa_nsmall_slot` / `bg_nsmall_slot`. Failures on the way: `nsink_s2d_pad`
  stubs collided (landing of the facing line 0.16 um from a pad: `tb` 0.22 for the reworked cells);
  `nmirror_tree_s2d_pad` DV.8 at the open side (open margin 0.40); `nen_s2d_pad` LVS (the fixture did not know
  S / N pins of a turned cell); `nsink_s2d_pad` LU.7 2.9 % (tap strip with two contact rows: 3.6 %).
- **Skill**: `.claude/skills/gate-line-mos-primitives/` (SKILL.md: rules R1-R9 from the owner's corrections with
  the template rule each matches; gf180mcuD.md: values, pitfalls).
- **Full run** (`run_nmos.py all`): 21 cells + `nmirror_tree_rb` pass all checks and the negative test; the nine
  multi-via cells XOR 0 against 4b8c663b. Commits on `claude/l1-nmos-arrays`: 4b8c663b (multi-via), 9f3c275b
  (builders, specs, skill), 80be55da (cells, docs). Not reviewed by the owner; l2 sessions told to keep waiting.

## 2026-12-09, later: owner's second review ("reviewing in detail")

- Builder: via strips over the full contact line, same-net neighbours on one contact line, 2-3 vias on gate
  connections, buses trimmed to their landings (owner: full-width Metal2 buses are a nuisance; l2 may move pins),
  strapped dummies by default, shared buses ordered for the least crossing, crossing stubs split.
- Cells: one end dummy per side with the matching width; NBPC at the array ends inside the dummies; BN out of both
  tree cells; nmirror_tree_pad 2 x 4 legs (no inner dummy); nsink_d2s_pad two lines (no inner dummy, two-row ring for
  LU.7); sink BN + full-size dummy in the middle; nmirror_tree_rb without MDTN6; nmirror_rb_slot rebuilt (owner gave
  it instructions although retired on 3 Dec); oa_nsmall_slot = MC10 + MS2; bg_nsmall_slot retired; nsw_rb_slot a
  staging cell for l2.
- All 22 cells pass all checks (d1847cd2; builder and specs da9fe660). Skill R2, R3, R4, R7, R10 rewritten.
- Peer review with l1-pmos-arrays (common skill, R10-R14 from the owner's PMOS review, c60dcd69).

## 2026-12-09, evening: retirements, l2 sessions told to update their data

- `bde654d8`: SUMMARY notes that the 35 / 37 um strips behind `nsink_s2d_el` / `nsink_s2d_narrow` are gone (the old
  wide input-pad build; l2-input-pad now uses only `nsink_s2d_pad`).
- Owner: "retire nsink_s2d_el and nsink_s2d_narrow" (`ce250b0a`): removed from PRIMITIVES, files kept, RETIRED.md
  with their last checked state d1847cd2, their rows dropped from `verification/summary.txt`.
- Owner: "ok looks good enough. tell the l2 agents and the coordinator to update their data but not to start their
  layout quite yet." Passed on to the coordinator and the l2 sessions as written.
- Owner: "retire oa_nsmall_slot and nsw_rb_slot" (`eb731a63`): l2-slot places MC10, MS2, SKS, MS3, TGN, TDN and SPD
  as its own single transistors, so neither cell had a user. Same handling (RETIRED.md, summary rows dropped).
  18 cells remain.

## 2026-12-13, night: v8 input-pad cells held; line builder option `gate_snap`

- l2-input-pad asked for its NMOS cells at the v8 sizes (approved 13 Dec, `migration` merge 54a0d32e). Prototyping
  showed BN's 6.075 um fingers next to the 6 um sinks put two lines' gate vias 35-40 nm apart; the build stopped
  on colliding stubs.
- `a4277b51`: option `gate_snap` (a gate connection's vias may sit on the facing line's same-net gate vias). Off by
  default; all 18 released cells rebuild XOR 0 against eb731a63.
- The coordinator held the v8 request, then l2-input-pad withdrew it: the strip is l2-slot's. No v8 cells built.

## 2026-12-13, morning: receivers of bias_dist_pd; bd_rx_nmos / _sw retired; bd_nmos

- Owner, via the coordinator: the s16 bias receivers go into matched arrays at l1 level. Spec from l2-slot
  (`claude/g2-slot` 1c3f2489, `bias_dist_pd.spice`: MN1_x, MN2_x 6/6, MSN_x 1/1, x = h0, h1, e).
- `9556729f`: `bd_rx_nmos` (19.68 x 10.60 um, one receiver per cell, gate line iin, L 6: dummy MN1 MN2 MN2 MN1
  dummy, 3 um islands, nf 2 each) and `bd_rx_nmos_sw` (19.68 x 14.04 um, the same plus MSN on its own en line).
  Line builder: per-line `align` (west / east) and `internal` nets (bus without pin), off by default, released
  cells XOR 0. All checks PASS; LU.3 2.04 / 5.48 um, LU.7 6.7 / 7.4 %.
- Owner: "the switch transistor in bd_rx_nmos_sw as ABSOLUTELY NO BUSINESS TO BE IN THE GUARD RING. bd_rx_nmos MUST
  NOT BE A SEPARATE MACRO." `afb1071f`: `bd_rx_nmos_sw` retired at once; MSN_x stay single transistors for l2-slot.
- Owner: "absorb into an existing matched nmos array of bias_dist_pd." bias_dist_pd has no other matched NMOS (its
  other NMOS are 14 unrelated 1/1 switches), so I proposed one array of the three receivers' MN1 / MN2. A question
  of mine went unanswered ("You asked a question that I missed because I typed something else"); the owner's OK for
  the combined array came through the coordinator.
- `d7110607`: `bd_nmos`, 19.68 x 28.50 um: three gate lines `iin_h0`, `iin_h1`, `iin_e`, L 6, each dummy MN1 MN2
  MN2 MN1 dummy (3 um islands, nf 2, 1 um end dummies); h0 / h1 drains facing (one channel, no crossings), h1 / e
  sources facing (P+ tap strip). Pins `iin_x`, `n2_x` (Metal2), `vss` (ring). KLayout DRC / LVS, Magic DRC, netgen
  LVS, negative LVS test PASS; LU.3 7.48 um, LU.7 4.4 %. `bd_rx_nmos` retired. 19 cells current (summary.txt).
- Still open for the owner: `nmirror_tree_rb` or `nmirror_rb_slot` for the slot.

## 2026-12-14: slot 16 handover

- Coordinator, relaying the owner: tag every agent's state at the slot 16 handover (`gf180_cm_slot16` d5da800), log
  and chat-log. Manifest: `sudelbuecher/logs/migration/coordinator/HANDOVER_d5da800_STATE.md` (bf075245).
- No design work, no runs. This RUNLOG brought up to date; chat log re-exported with the house exporter
  (`sudelbuecher/chatlog/2026-12-01_opus_migration_l1-nmos-arrays.md`, 77 turns, 2026-12-01 to 2026-12-14; model
  identifiers redacted; no subagents used, so no further transcript files).
- **frozen at handover/slot16-d5da800/l1-nmos-arrays** (= `claude/l1-nmos-arrays` d7110607).
