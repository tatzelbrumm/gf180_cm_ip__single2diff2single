# Summary, session `l2-input-pad` (gf180mcuD migration)

Repository `tatzelbrumm/gf180_cm_ip__single2diff2single`, branch `claude/l2-input-pad` (from `migration`, last merged
`ab703f3` on 2026-12-02). Task `docs/launch/L2_integration_TASK.md`; plan changed by the coordinator at 22:20 UTC to the wide pad
(COMMON_RULES section 2, "Wide pads"). Notes and tool logs: branch `sudel_buecher`,
`sudelbuecher/logs/migration/l2-input-pad/` (`RUNLOG.md`, `wide/`).

**2026-12-03, split (owner: "input pair in the 75um pad for now", option B):** the cell `gf180mcu_IOPadSingle2Diff` is
now the PAD PART (75 x 350 um, `cdm_right` pad, `rtie_pair`, the 4-unit array with `deg_r4_ab`; `build_pad75.py`):
DRC 0, LVS match, equivalent to g2-input-pad's split sheet (`98cbd21c`), contacts PASS, edge check ok, core-edge pins
fixed. Details and numbers: `PAD_PART.md`; proposal `SPLIT_PROPOSAL.md`. The slot part `s2d_slot` is next. What
follows below is the 155 um wide pad (archived on `claude/archive-wide-pads-20261202`).

**First criteria at a glance** (details in "The three first criteria"): (1) headroom at 3.0 V passes on the
extracted layout, input range up to 1.080 V (limit 1.0 V), INL <= 1.12 mV; (2) at 5.5 V no device sees more than
5.5 V, all 6 V devices; (3) with the pad outside the rails or the ring unpowered only the pad's own diodes conduct,
the amplifier's outputs stay at or below 1 uV unpowered. Acceptance: DRC clean, LVS match, contacts PASS,
extraction and the typical deck done; the enable test on the extracted netlist needs a testbench fix, a compliance clamp on the reference current (Open problems 1); with it all 18 corners finish with linear load capacitors, 17 of 18 with cap_nmos_06v0.

## Finalizing round (2026-12-02, coordinator's message of 03:21; task section "Finalizing the layouts")

1. **Folders:** the module layouts moved from `layout/gds/` to `macros/gf180mcu_IOPadSingle2Diff/layout/klayout/`,
   the integration primitives to `layout/klayout/prims/`; scripts and docs follow (`616fa52`). `layout/gds/` is empty
   (reserved for the exported tapeout files).
2. **Tap ring (owner, 03:20):** the pad of the delivered layout is now `gf180_cm_io__asig_in_wr4_4`
   (`scripts/layout/make_pad_lohi.py 4 4`). The VSS tap ring of 3LM_METAL_RAIL (COMP, p+, contacts, Metal1) is
   moved to the cell edges x -40 / 115, with the same widths and heights, so it encloses the full 155 um. Its inner
   sides at x 0 / 75 are removed. Metal3..Metal5 rails and stripes are unchanged. The changed cells are renamed
   (`*_wr4_4`) so that they cannot clash with the PDK's or g1-pad-devices' cells; if the harness looks for the
   PDK names, h-harness must say so. The bare pad passes: rails one net each, plain Magic/netgen LVS match, DRC 0
   (`verification/pad_wr4_4/`). Two supply taps of the amplifier sat too close to the new ring and were moved: the
   tails' DVDD tap (it touched the ring: DVDD-VSS short, found by the contact check and LVS) and the 0.2 um spacing
   of the sink / capl DVSS taps (`M1.2a`). Then all checks pass (table below).
3. **Compaction:** the pad still needs **4 stripes on each side** (155 um) with the present primitives. The 145 um
   form (4 + 3) is placed but not routed: beside the bias tails and the fold cascodes there are 7 corridor tracks
   for 9 nets. The ways out are new primitive forms (two-row tails or cascodes) or a second corridor layer.
   3 stripes on the low side need a sink no wider than 25 um. Details, numbers and the stretto merges with their
   areas (about 300 um2 possible, none changes a strip's width) are in `FLOORPLAN.md` section 0.4. The 145 um pad cell
   `gf180_cm_io__asig_in_wr4_3` is built and checked on its own (`verification/pad_wr4_3/`). The builder
   `build_pad_compact.py` is marked unfinished.
   **Coordinator's decision (04:03): symmetric absorption only (owner), so the delivered pad stays at 4 + 4
   (155 um); the 145 um work stays committed and marked unfinished; the 3 + 3 option goes to the owner.**
   Free width left at 4 + 4 [V, from the builder's placed outlines and corridor tracks]:
   - low side: none beside the 4-unit array (it and the corridor fill the strip), 0.4 um beside the sink, 9.4 um
     beside capl_pair (y 72-88 only);
   - high side: 0.65 um beside IP, 1.8 um beside nen, 2.1 nsw, 2.7 tree, 3.3 tails, 5.4 ncasc, 6.6 the 2-unit array,
     14.4 the pd switches (13 corridor tracks used, x 75.69 .. 83.61).

   For 3 + 3 (135 um), the sink must fit the low strip's 3-stripe room beside the corridor: outline (with its
   ring) at most 24.5 um wide (x -28.0 .. -3.4) and at most 113 um tall (between capl_pair and the 4-unit array's south
   channel, y 88.4 .. 201.6). It keeps the bus pins on its east side, the 17 fingers W 6 L 6 and the SX / SY centroid
   matching. The plain one-column form (about 19 um wide, about 200 um tall) does not fit; a form with the fingers
   turned or split into two blocks might. The other conditions for 3 + 3 are also needed:
   - the 4-unit array straddling the left pad edge (VDD strap in its Metal2 gap);
   - on the high side, the 145 um arrangement (FLOORPLAN.md 0.4) with two-row tails or cascodes.
4. **Single top cell:** the layout GDS used to carry the 16 flattened primitives as unreferenced top cells, since the
   first wide layout. The builder now prunes them; the geometry is identical (XOR 0 on every layer). DRC, LVS and the
   contact check were rerun and pass.
5. **Back-annotation:** `BACKANNOTATION.md` now names the xschem sheet of each item. Items 1, 2, 5, 6, 7 and 8 are
   the layout-forced changes for the sheets (8 is already in g2-input-pad's v4.1). Item 12 is the tap ring (pad
   only).
6. **Deck:** g1-test-decks fixed its templates (`6b5a4d9`, merged). The loads had been scaled twice, so the earlier
   runs below had no 0.5 pF load. The typical deck was rerun on the extracted and the source netlist (section "Deck"):
   extracted 79 pass / 7 not passed, source 84 / 2; the 2 shared fails are design items, the other 5 are the enable
   test's simulation error on the extracted netlist.

## Departures and assumptions (read first)

1. **Shared unit cell kept**, but the six units sit in two arrays: A1 A2 F1 F2 in a 4-unit array in the left strip,
   M1 M2 (CMFB) in a 2-unit array in the right strip, about 110 um apart (the 6-unit array, 50.3 um wide, fits neither
   35.75 um strip). Each unit's own a/b matching is as in the primitive. [I] The output common mode no longer gets
   placement matching between the CMFB units and the signal units; to be checked by Monte Carlo on the layout.
2. **Sink array:** `nsink_s2d_el` of `l1-nmos-arrays` (34.78 x 93.53 um, 9 x 2 grid, SX / SY centroids within
   0.14 um; on `migration` at `fdb93f9`). Until it landed a stand-in from their generator (`nsink_s2d_9x2`) was used;
   it stays in `layout/klayout/prims/` (`build_pad_wide.py --sink <gds>` takes either).
3. **Metal3 is used for crossings** between the strips and the pad part: one 0.38 um wire in each 1 um gap between
   the pad's rail bands (0.31 um from the bands, never touching a band, ending inside the cell), 66 shapes, 440 um2 in
   all. Metal1/Metal2 cannot cross the pad's right edge at all and the left edge only at y 325-350 (tap ring and rail
   straps). No Metal4/Metal5 drawn. Confirmed by the coordinator with conditions (COMMON_RULES section 2, "Metal3
   crossings in wide pads"); the high-impedance nets that cross are the outputs, their added capacitance is in
   `BACKANNOTATION.md` (about 170 fF per output, 52 fF between them).
4. **Core-side pins:** `vref` at the top of the left strip (x -2.96); `outp outn vcm iref en_3v3 en_3v3_b` at the top
   of the right strip (x 75.7-84); Metal2 shapes to y = 350 with labels on 36/10. Positions for `h-harness`.
5. **Primitives flattened** into the top cell (the pad stays a subcell): Magic reads Dualgate per cell, and the unit
   arrays' tub subcells have none (they extracted as `pfet_03v3` before; coordinator's rule of 18:09).
6. **Integration primitives** made here with the L1 generators (each checked): `pmos_unit_array4_g53`,
   `pmos_unit_array2_g50` (resistor channels 53 / 50 um instead of 46.5, room for the source jogs),
   `deg_r2_ab` (l1-passives `deg_r.py --units 2 --ab --dummies 1`), `pmos_s2d_ip` (IP, no L1 primitive held it),
   `nsink_s2d_9x2` (item 2).
7. **Stretto:** with the wide pad the layout fits with room to spare, so the cells keep their own rings. One merge:
   IP abuts the 2-unit array, both n-wells on DVDD (saves 1.2 um of corridor width over 55 um, about 66 um2; it buys
   the 13th corridor track beside IP). Two supply straps join rings instead of separate taps (pd switches to bias
   tails, load cascodes to loads).

## Acceptance checks (task file)

Layout of 2026-12-02 (pad with the widened tap ring, `019c90e`); every check rerun on it.

| Check | Command | Output (branch `claude/l2-input-pad` unless noted) | Result |
| --- | --- | --- | --- |
| KLayout DRC, PDK deck, all but density / antenna | `run_checks.sh` (below) | `macros/gf180mcu_IOPadSingle2Diff/verification/gf180mcu_IOPadSingle2Diff/gf180mcu_IOPadSingle2Diff.drc.lyrdb`, `RESULTS.txt` | **PASS**: 743 rules, 0 items [V] |
| KLayout DRC, all decks | same | `...drc_all.lyrdb` | only die coverage: `DCF.1a` 4, `PL.8` 1, `M1.4` 1, `M2.4` 1 [V] (the bare wide pad shows the same kinds) |
| LVS, Magic + netgen (pads) | same (`macros/gf180_cm_io/scripts/lvs_magic.sh`) | `.../magic_lvs/gf180mcu_IOPadSingle2Diff.lvs.out` against `netlist/lvs/gf180mcu_IOPadSingle2Diff_lvs.spice` | **PASS**: "Circuits match uniquely", 97 devices, 40 nets, pin lists equivalent [V] |
| LVS reference against the design's source netlist (equivalence) | `python3 macros/gf180mcu_IOPadSingle2Diff/scripts/layout/lvs_equiv.py --rev origin/migration` | `.../lvs_equiv/report.txt`, `equiv.out` | **MATCH** [V]: both sides flattened. The same reductions are applied to both sides and every removed device is listed: devices with drain = source or both ends on one net (26 in the reference: array, load, tail and sink dummies, resistor dummy stripes; 2 sink dummies in the source), series resistor segments, parallel fingers. The source's `Rsub DVSS VSS 1` (a simulation element) is dropped. Then 68 = 68 devices, and netgen reports "Circuits match uniquely", no property errors. Negative tests (one unit's x / y swapped, nsw's `en_3v3_b` on `en_3v3`) give MISMATCH (`lvs_equiv/negative/`). The reference itself is written by `write_lvs_netlist.py` from the primitives' netlists, not derived from the source netlist; this check closes that gap. |
| Contacts of the kept ESD blocks on the same nets as in the gutted pad (reference: `gf180_cm_io__asig_in_wr4_4`, the pad with the widened tap ring) | `check_pad_contacts.py ... --internal ana` | `.../contacts.txt` | **PASS**: DVDD, DVSS, VSS, PAD, ana (internal) keep all their contacts on one net each; the 8 ng and 8 pg stubs on one net each [V] |
| Extraction | `pex_magic.sh` | `.../pex/gf180mcu_IOPadSingle2Diff_pex.spice` | done: Magic, capacitance and coupling, 592 capacitors, no resistance [V] |
| Test deck on the extracted netlist, typical corner | `run_deck.py ..._typ.yaml --model pex --tag typ` | `macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/results/pex_typ/summary.md` | see "Deck" below |
| Gate-tie cell `s2d_pad_in` alone (first milestone) | `run_checks.sh` on `s2d_pad_in.gds.gz` | `verification/s2d_pad_in/RESULTS.txt` | DRC 0; all decks PL.8 / DCF.1a; netgen match; negative tests (open_pg, short) fail as they must; contact check PASS [V] |
| Wiring connectivity (debug aid, not acceptance) | `check_conn.py` | `.../check_conn.txt` | 0 opens, 0 shorts [V] |

## Deck (typical corner) on the extracted netlist, against the source netlist

Run of 2026-12-02 on the layout with the widened tap ring (`019c90e`), with g1-test-decks' fixed templates
(`6b5a4d9`: the 0.5 pF loads per output are now really in the testbench; the earlier runs had them scaled twice, i.e.
unloaded). Command: `python3 scripts/acceptance/run_deck.py macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/gf180mcu_IOPadSingle2Diff_typ.yaml
--model pex --tag typ` (and `--model src`), deck = g1-test-decks' input pad deck at typical / 27 C (all supplies,
references, loads and states; Monte Carlo left out; `scripts/layout/deck_typ.py`). Summaries:
`macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/results/{pex_typ,src_typ}/summary.md`; side by side:
`docs/migration/l2-input-pad/deck_typ_pex_vs_src.md` (`scripts/sim_l2/compare_decks.py`). [V] for every number
(min .. max over the deck's conditions):

| Quantity | Source netlist | Extracted layout | Limit (min / max) | Status (extracted / source) |
| --- | --- | --- | --- | --- |
| Gain | 1.99935 .. 1.99936 | 1.99935 | 1.99 / 2.01 | Pass / Pass |
| INL (3.0 / 3.3 V) | 0.386 mV .. 1.109 mV | 0.386 mV .. 1.117 mV | any / 2 mV | Pass / Pass |
| INL (5.0 / 5.5 V) | 6.024 mV .. 6.417 mV | 5.990 mV .. 6.380 mV | any / 2 mV | Fail / Fail |
| Output CM error (3.0 / 3.3 V) | -2.878 mV .. -1.513 mV | -2.870 mV .. -1.498 mV | -30 mV / 30 mV | Pass / Pass |
| Ring current (3.0 / 3.3 V) | 95.584 uA .. 96.367 uA | 95.572 uA .. 96.355 uA | any / 135 uA | Pass / Pass |
| Input range high end, 3.0 / 3.3 V | 1.081 V .. 1.188 V | 1.080 V .. 1.189 V | 1.0 V / any | Pass / Pass |
| Input range high end, 5.0 / 5.5 V (PROPOSED) | 1.408 V .. 1.421 V | 1.409 V .. 1.422 V | 1.515 V / any | Fail / Fail |
| Closed-loop bandwidth | 2.360 MHz .. 2.380 MHz | 1.816 MHz .. 1.832 MHz | 1 MHz / any | Pass / Pass |
| Phase margin, differential (equivalent) | 88.973 ° .. 89.054 ° | 88.198 ° .. 88.264 ° | 60 ° / any | Pass / Pass |
| Phase margin, common mode (equivalent) | 75.528 ° .. 75.938 ° | 74.875 ° .. 75.247 ° | 55 ° / any | Pass / Pass |
| PSRR DVDD at 1 kHz | 123.165 dB .. 124.905 dB | 116.374 dB .. 117.189 dB | 60 dB / any | Pass / Pass |
| CMRR at 1 kHz | 117.434 dB .. 118.290 dB | 112.660 dB .. 113.203 dB | 70 dB / any | Pass / Pass |
| Step: rise 10-90 % | 46.201 ns .. 148.633 ns | 90.282 ns .. 192.986 ns | any / any | Pass / Pass |
| Step: settling to 1 % | 98.067 ns .. 313.237 ns | 192.471 ns .. 408.673 ns | any / 1000 ns | Pass / Pass |
| Step: overshoot | 0.000 % | 0.000 % | any / 5 % | Pass / Pass |
| Step: output CM deviation | 7.271 mV .. 33.091 mV | 14.933 mV .. 40.857 mV | any / 50 mV | Pass / Pass |
| Input noise at 1 kHz | 552.054 nV/rtHz | 552.073 nV/rtHz | any / 1000 nV/rtHz | Pass / Pass |
| Input noise at 100 kHz | 136.137 nV/rtHz | 136.785 nV/rtHz | any / 250 nV/rtHz | Pass / Pass |
| Off: ring current | 0.126 nA .. 0.281 nA | 0.367 nA .. 0.571 nA | any / 1000 nA | Pass / Pass |
| Off: pad leakage | -0.123 nA .. 0.061 nA | -0.123 nA .. 0.061 nA | -100 nA / 100 nA | Pass / Pass |
| Enable time | 0.862 us .. 0.959 us | simulation error | any / 3 us | Error / Pass |
| Enable: ring current | 95.583 uA .. 103.565 uA | simulation error | any / any | Error / Pass |

Count: extracted layout 79 pass / 7 not passed (the 2 design fails below, 5 enable rows with a simulation error);
source netlist 84 pass / 2 fail (the same 2 design fails). The step test now runs on both netlists.

Reading [I]: the layout reproduces the source's DC behaviour to 3 or 4 digits. With the 0.5 pF load per output, the
wiring capacitance (about 170 fF per output, BACKANNOTATION.md) lowers the bandwidth from 2.37 to 1.82 MHz (limit 1 MHz) and
lengthens settling from at most 313 to at most 409 ns (limit 1 us). Phase margins stay near 88 deg (differential) and
75 deg (common mode). Two rows fail in both netlists, so they are design items for g2-input-pad: INL at 5.0 / 5.5 V
(about 6.2 mV, limit 2 mV) and the input range at 5 V (1.41 V, PROPOSED limit 1.515 V). The enable test on the
extracted netlist stops in ngspice because the testbench's ideal reference current drives the disabled iref pin
to 13.5 kV. With a compliance clamp all 18 corners pass (Open problems 1, `ENABLE_DIAG.md`).

**Cause of the simulation errors (superseded 2026-12-02: the enable failure's root cause is the testbench's unclamped reference current, Open problems 1 and `ENABLE_DIAG.md`; the paragraph below is the analysis of the old, unloaded testbench)** [V by substitution, I for the mechanism]: the first transient step already fails
(7.5e-17 s with a 1 ps step), before any stimulus changes; the currents that do not settle are those of the two
built-in load capacitors `cap_nmos_06v0` (PDK model `c='...tanh(v(1,2))...'`, which ngspice-47 turns into a 1 F
auxiliary capacitor and a 1e9 controlled source: about 1e-4 A of round-off on 1.2e9 A). In the unloaded runs of 2026-12-01 the
source netlist's step test failed the same way ("Timestep too small", `vcm#branch`, at 2.4 .. 3.0 us); with the
fixed templates (0.5 pF loads) it runs, while the enable test on the extracted netlist still fails. `method=trap`, `cshunt=1e-18`,
`rshunt=1e12`, `gmin`, removing the wiring capacitors on `vcm` do not help; removing all wiring capacitors or
replacing the two MOS capacitors by linear 0.22 pF (their value at 1.0 .. 1.4 V: 2.11 .. 2.17 fF/um2 x 100 um2) does.
**Diagnostic run, not an acceptance result** (`scripts/sim_l2/lincl.py`, models `pexlin` / `srclin`,
`run_deck.py ... --model pexlin --tag typ_diag -p enable_params tran_params`, results
`verification/acceptance/results/{pexlin,srclin}_typ_diag/summary.md`), every row passes:

| Quantity (linear 0.22 pF loads) | Source netlist | Extracted layout | Limit |
| --- | --- | --- | --- |
| Enable time | 0.577 .. 0.597 us | 0.576 .. 0.904 us | 3 us |
| Differential output at the end / ring current, enabled | 0.500 V / 95.6 .. 103.6 uA | 0.500 V / 95.6 .. 103.5 uA | 0.5 V / report |
| Step: rise 10-90 % / settling to 1 % | 47 ns / 99 .. 101 ns | 91 ns / 194 .. 197 ns | settling <= 1 us |
| Step: overshoot / CM deviation | 0 % / 23.6 .. 33.8 mV | 0 % / 31.8 .. 41.2 mV | 5 % / 50 mV |

The fix (a numerically robust form of the load capacitor, or a deck option) is for `g2-input-pad` /
`g1-test-decks`; this session does not change the deck or the design's model.

## The three first criteria

All three from the deck at the typical corner (section "Deck"), the extracted layout and the source netlist side by
side in `docs/migration/l2-input-pad/deck_typ_pex_vs_src.md`; [V] for the numbers.

1. **Headroom at 3.0 V** (deck rows `range_params`, `window_3v3_params`, `dc_3v3_params`, DVDD 3.0 and 3.3 V, ideal
   5 uA and the slot reference): the input range reaches 1.080 .. 1.189 V at the high end (limit 1.0 V) and
   0.000 .. 0.015 V at the low end (limit 0.1 V); the usable input swing, linear to 1 mV, is 0.976 .. 1.284 V
   (source netlist 0.978 .. 1.283 V); gain 1.99935, INL 0.39 .. 1.12 mV (limit 2 mV), ring current 95.6 .. 96.4 uA.
   **Passes at 3.0 V on the layout**, the same as the source to 1 mV. At 5.0 / 5.5 V the PROPOSED range limit
   (1.515 V) and INL (2 mV) fail in both netlists (1.41 V, 6.0 .. 6.4 mV): a design item for `g2-input-pad`.

2. **Device voltages at 5.5 V** [V] (`python3 macros/gf180mcu_IOPadSingle2Diff/scripts/sim_l2/devvolt.py 5.5`, output
   `verification/gf180mcu_IOPadSingle2Diff/devvolt_5v5.txt`; extracted layout, typical, 27 C, enabled, pad at 0, 1.0,
   2.75, 5.5 V): the core devices see at most 5.5 V gate-to-source on `IP` (W 1 L 50, gate on DVSS, source DVDD: the
   always-on load of the enable inverter, by design, not minimum length), 5.0 V drain-source on `CYC` (drain on DVDD,
   L 2), 3.4 V gate-source otherwise; the pad's own clamps (`*_dss`) see the full 5.5 V gate-to-pad when the pad sits
   at a rail (the PDK pad's design); MOS capacitors 3.4 V; poly resistors 0.2 V. Nothing above 5.5 V; all 6 V
   devices. The joint-corner sweep of this is `g2-input-pad`'s (their SUMMARY.md); not repeated on the layout.

3. **Pad pin outside the rails, ring unpowered** (deck rows `fault_params`, operating point; DVDD 3.3 / 5.5 V; pex
   and source identical to 4 digits): pad 0.5 V below DVSS, powered: 110 uA out of the pad (the pad's diode to
   DVSS), outputs saturate at 3.04 V (3.3 V) / 4.61 V (5.5 V) and 0.30 V, no other effect; pad 0.5 V above DVDD,
   powered: 3.9 uA into the pad, outputs 2.23 / 2.39 V and 0.30 V. Ring unpowered with DVDD left floating (1 MOhm
   to ground) and the pad at 3.3 / 5.5 V: 2.8 / 5.0 uA into the pad, DVDD floats up to 2.81 / 4.99 V through the
   pad's diode, outputs below 1 uV. Ring unpowered with DVDD held at 0 V through 1 mOhm: the pad's diode to DVDD
   conducts into that short, 1752 A / 3932 A, outputs below 1 uV: the testbench has no source resistance there, so
   the number says only that the diode conducts; the real current is set by the driving source. [I] Nothing in the
   amplifier conducts in any fault case (outputs, ring current); the pad's own diodes carry it, as in the PDK pad.

## Open problems

0. **4 stripes per side** (155 um): delivered, as the coordinator decided (symmetric only). 3 + 3 (135 um) is the owner's decision; what it needs is in Finalizing round, item 3.
1. **Enable test on the extracted netlist: cause found (2026-12-02), the testbench's reference current.**
   `acc_iref` (`scripts/acceptance/iref_source.spice`, g1-test-decks) is an ideal 5 uA source without compliance.
   While the pad is disabled, nothing takes the current, and the iref pin sits at 13.5 kV in the source and in the
   extracted netlist alike [V]. At the enable edge it collapses within 5 ns. Through the extracted wiring capacitance
   (about 70 fF from iref to its neighbours) that edge kicks internal nodes to tens of volts: "Timestep too small",
   output common mode -17 .. -74 V. The source netlist has no such capacitance and passes.
   With a junction clamp from iref to the source's supply vslot (what a real PMOS mirror output has), the enable group
   finishes on the extracted netlist in all 18 corners with linear load capacitors. With the original `cap_nmos_06v0`
   loads it finishes in 17 of 18: ss / -40 C / 5.5 V still stops at t = 0.44 ps, the MOS-capacitor stall at t = 0. Enable time
   1.06 .. 1.60 us against 0.81 .. 1.06 us for the source (limit 3 us) (`ENABLE_DIAG.md`). So the MOS-capacitor
   model is a second, smaller issue. Fix for g1-test-decks: give `acc_iref` a compliance clamp. No change in the
   extraction or the design.
2. Monte Carlo and the corner deck on the extracted netlist not run (time; the typical run took about 16 minutes per
   netlist with 4 jobs).
3. INL and input range at 5.0 / 5.5 V fail in both netlists (design, `g2-input-pad`).
4. The CMFB units (2-unit array) sit 110 um from the signal units (item 1 above): output common-mode error to be
   checked by Monte Carlo on the layout.
5. Harness edge / abutment checks of the wide pad's views: the tools are in the harness fork and the views are
   `h-harness`' / `g1-pad-devices`'; this session ran the PDK DRC (COMMON_RULES section 2, Metal3 condition).
   Pin positions (item 4 above) went to the coordinator for `h-harness`.

## Rerun everything

```
bash scripts/env/repair_setup.sh                        # only if /foss/setup.log shows the broken setup
pip install --break-system-packages docopt-ng; export USER=root PDK=gf180mcuD PDKPATH=/foss/pdks/gf180mcuD PDK_ROOT=/foss/pdks
M=macros/gf180mcu_IOPadSingle2Diff; L=$M/scripts/layout; V=$M/verification/gf180mcu_IOPadSingle2Diff
python3 $L/fit_check.py                                  # first fit check (75 um pad)
python3 $L/gen_prims.py                                  # integration primitives with their checks
python3 $L/build_pad_in.py                               # s2d_pad_in (gate ties)
bash $L/run_checks.sh $M/layout/klayout/s2d_pad_in.gds.gz s2d_pad_in $M/netlist/lvs/s2d_pad_in_lvs.flat.spice $M/verification/s2d_pad_in
python3 $L/make_pad_lohi.py 4 4                          # the pad with the widened tap ring (and 4 3 for the 145 um cell)
python3 $L/build_pad_wide.py                             # the wide pad -> $M/layout/klayout/gf180mcu_IOPadSingle2Diff.gds.gz
python3 $L/write_lvs_netlist.py                          # LVS reference
bash $L/run_checks.sh $M/layout/klayout/gf180mcu_IOPadSingle2Diff.gds.gz gf180mcu_IOPadSingle2Diff $M/netlist/lvs/gf180mcu_IOPadSingle2Diff_lvs.spice $V
python3 $L/check_pad_contacts.py $M/layout/klayout/gf180_cm_io__asig_in_wr4_4.gds.gz gf180_cm_io__asig_in_wr4_4 $M/layout/klayout/gf180mcu_IOPadSingle2Diff.gds.gz gf180mcu_IOPadSingle2Diff --internal ana
python3 $L/check_conn.py
bash $L/pex_magic.sh $M/layout/klayout/gf180mcu_IOPadSingle2Diff.gds.gz gf180mcu_IOPadSingle2Diff $V/pex
python3 $L/deck_typ.py
source .designinit; python3 scripts/acceptance/run_deck.py $M/verification/acceptance/gf180mcu_IOPadSingle2Diff_typ.yaml --model pex --tag typ
python3 scripts/acceptance/run_deck.py $M/verification/acceptance/gf180mcu_IOPadSingle2Diff_typ.yaml --model src --tag typ
python3 $M/scripts/sim_l2/compare_decks.py $M/verification/acceptance/results/pex_typ/summary.md $M/verification/acceptance/results/src_typ/summary.md docs/migration/l2-input-pad/deck_typ_pex_vs_src.md
python3 $M/scripts/sim_l2/lincl.py                      # DIAGNOSTIC: linear load capacitors (Deck section)
for m in pexlin srclin; do python3 scripts/acceptance/run_deck.py $M/verification/acceptance/gf180mcu_IOPadSingle2Diff_typ.yaml --model $m --tag typ_diag -p enable_params tran_params -j 4; done
python3 $M/scripts/sim_l2/devvolt.py 5.5                # first criterion 2
```
