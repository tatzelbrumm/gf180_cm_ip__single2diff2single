# Summary, session `l2-input-pad` (gf180mcuD migration)

Repository `tatzelbrumm/gf180_cm_ip__single2diff2single`, branch `claude/l2-input-pad` (from `migration`, last merged
`285e3be`). Task `docs/launch/L2_integration_TASK.md`; plan changed by the coordinator at 22:20 UTC to the wide pad
(COMMON_RULES section 2, "Wide pads"). Notes and tool logs: branch `sudel_buecher`,
`sudelbuecher/logs/migration/l2-input-pad/` (`RUNLOG.md`, `wide/`).

## Departures and assumptions (read first)

1. **Shared unit cell kept**, but the six units sit in two arrays: A1 A2 F1 F2 in a 4-unit array in the left strip,
   M1 M2 (CMFB) in a 2-unit array in the right strip, about 110 um apart (the 6-unit array, 50.3 um wide, fits neither
   35.75 um strip). Each unit's own a/b matching is as in the primitive. [I] The output common mode no longer gets
   placement matching between the CMFB units and the signal units; to be checked by Monte Carlo on the layout.
2. **Sink array:** `nsink_s2d_el` of `l1-nmos-arrays` (34.78 x 93.53 um, 9 x 2 grid, SX / SY centroids within
   0.14 um; on `migration` at `fdb93f9`). Until it landed a stand-in from their generator (`nsink_s2d_9x2`) was used;
   it stays in `layout/prims/` (`build_pad_wide.py --sink <gds>` takes either).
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

| Check | Command | Output (branch `claude/l2-input-pad` unless noted) | Result |
| --- | --- | --- | --- |
| KLayout DRC, PDK deck, all but density / antenna | `run_checks.sh` (below) | `macros/gf180mcu_IOPadSingle2Diff/verification/gf180mcu_IOPadSingle2Diff/gf180mcu_IOPadSingle2Diff.drc.lyrdb`, `RESULTS.txt` | **PASS**: 743 rules, 0 items [V] |
| KLayout DRC, all decks | same | `...drc_all.lyrdb` | only die coverage: `DCF.1a` 5, `PL.8` 1, `M1.4` 1, `M2.4` 1 [V] (the bare wide pad shows the same kinds) |
| LVS, Magic + netgen (pads) | same (`macros/gf180_cm_io/scripts/lvs_magic.sh`) | `.../magic_lvs/gf180mcu_IOPadSingle2Diff.lvs.out` against `netlist/lvs/gf180mcu_IOPadSingle2Diff_lvs.spice` | **PASS**: "Circuits match uniquely", 97 devices, 40 nets, pin lists equivalent [V] |
| Contacts of the kept ESD blocks on the same nets as in the gutted pad | `check_pad_contacts.py ... --internal ana` | `.../contacts.txt` | **PASS**: DVDD, DVSS, VSS, PAD, ana (internal) keep all their contacts on one net each; the 8 ng and 8 pg stubs on one net each [V] |
| Extraction | `pex_magic.sh` | `.../pex/gf180mcu_IOPadSingle2Diff_pex.spice` | done: Magic, capacitance and coupling, 592 capacitors, no resistance [V] |
| Test deck on the extracted netlist, typical corner | `run_deck.py ..._typ.yaml --model pex --tag typ` | `macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/results/pex_typ/summary.md` | see "Deck" below |
| Gate-tie cell `s2d_pad_in` alone (first milestone) | `run_checks.sh` on `s2d_pad_in.gds.gz` | `verification/s2d_pad_in/RESULTS.txt` | DRC 0; all decks PL.8 / DCF.1a; netgen match; negative tests (open_pg, short) fail as they must; contact check PASS [V] |
| Wiring connectivity (debug aid, not acceptance) | `check_conn.py` | stdout in `RESULTS.txt` | 0 opens, 0 shorts [V] |

## Deck (typical corner) on the extracted netlist, against the source netlist

Command: `python3 scripts/acceptance/run_deck.py macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/gf180mcu_IOPadSingle2Diff_typ.yaml
--model pex --tag typ` (and `--model src`), deck = g1-test-decks' input pad deck with corners at typical / 27 C (all
supplies, references, loads and states kept; Monte Carlo left out; `scripts/layout/deck_typ.py`). Summaries:
`macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/results/{pex_typ,src_typ}/summary.md`; side by side:
`docs/migration/l2-input-pad/deck_typ_pex_vs_src.md` (`scripts/sim_l2/compare_decks.py`). [V] for every number:

| Quantity (3.0 / 3.3 V unless noted) | Source netlist | Extracted layout | Limit |
| --- | --- | --- | --- |
| Gain | 1.99935 | 1.99935 | 1.99 .. 2.01 |
| INL (3.0 / 3.3 V) | 0.386 .. 1.109 mV | 0.386 .. 1.117 mV | 2 mV |
| INL (5.0 / 5.5 V) | 6.0 .. 6.4 mV | 6.0 .. 6.4 mV | 2 mV: **fails in both** (design, not layout) |
| Output CM error | -2.9 .. -1.5 mV | -2.9 .. -1.5 mV | +-30 mV |
| Ring current | 95.6 .. 96.4 uA | 95.6 .. 96.4 uA | 135 uA |
| Input range high end, 3.0 / 3.3 V | 1.081 .. 1.188 V | 1.080 .. 1.189 V | >= 1.0 V |
| Input range high end, 5.0 / 5.5 V | 1.408 .. 1.421 V | 1.409 .. 1.422 V | >= 1.515 V (PROPOSED): **fails in both** |
| Closed-loop bandwidth | 7.48 .. 7.60 MHz | 3.85 .. 3.89 MHz | >= 1 MHz |
| Phase margin, differential (equivalent) | 86.8 .. 87.0 deg | 86.3 .. 86.4 deg | >= 60 deg |
| Phase margin, common mode (equivalent) | 54.2 .. 54.6 deg (fails) | 61.9 .. 62.2 deg | >= 55 deg |
| PSRR DVDD / DVSS at 1 kHz | 124 / 124 dB | 117 / 118 dB | >= 60 dB |
| CMRR at 1 kHz | 118 dB | 113 dB | >= 70 dB |
| Step: rise / settling to 1 % / overshoot / CM deviation | simulation error | 91 ns / 193 ns / 0 % / 41 mV | settling <= 1 us, overshoot <= 5 %, CM <= 50 mV |
| Input noise at 1 kHz / 100 kHz | 552 / 136 nV/rtHz | 552 / 137 nV/rtHz | 1000 / 250 |
| Off: ring current, pad leakage, outputs | 0.2 nA, -0.03 nA, 0 mV | 0.5 nA, -0.03 nA, 0 mV | 1 uA, 100 nA, 1 mV |
| Enable time | 0.61 .. 0.68 us | **simulation error** (see below) | 3 us |
| Fault: pad current, DVDD, outputs | same | same | report |

Count: extracted 79 pass / 7 not passed (2 design fails shared with the source, 5 enable rows with a simulation
error); source 79 / 7 (the same 2, the CM phase margin, 4 step rows with a simulation error).

Reading [I]: the layout reproduces the source's DC behaviour to 3 to 4 digits. The wiring capacitance (about 170 fF
per output, BACKANNOTATION.md) halves the bandwidth (7.5 -> 3.9 MHz, still 3.9 x the limit) and raises the CM phase
margin above its limit. **Enable transient on the extracted netlist:** ngspice stops at 51 ps ("timestep too small",
`vcm` source) in both runs; the same testbench on the extracted netlist without its capacitors runs and gives an
enable time of 0.82 us, final differential output 0.500 V, ring current 95.6 uA (by hand, RUNLOG). Being narrowed
down (a capacitor of the extraction); the source netlist passes this test.

## The three first criteria

2. **Device voltages at 5.5 V** [V] (`python3 macros/gf180mcu_IOPadSingle2Diff/scripts/sim_l2/devvolt.py 5.5`, output
   `verification/gf180mcu_IOPadSingle2Diff/devvolt_5v5.txt`; extracted layout, typical, 27 C, enabled, pad at 0, 1.0,
   2.75, 5.5 V): the core devices see at most 5.5 V gate-to-source on `IP` (W 1 L 50, gate on DVSS, source DVDD: the
   always-on load of the enable inverter, by design, not minimum length), 5.0 V drain-source on `CYC` (drain on DVDD,
   L 2), 3.4 V gate-source otherwise; the pad's own clamps (`*_dss`) see the full 5.5 V gate-to-pad when the pad sits
   at a rail (the PDK pad's design); MOS capacitors 3.4 V; poly resistors 0.2 V. Nothing above 5.5 V; all 6 V
   devices. The joint-corner sweep of this is `g2-input-pad`'s (their SUMMARY.md); not repeated on the layout.

## Open problems

1. Sink array: the stand-in's matching pattern; swap in `l1-nmos-arrays`' narrow form.
2. Metal3 gap crossings need the coordinator's / owner's word (item 3 above).
3. Monte Carlo and the corner deck on the extracted netlist not run (time; the typical run took about an hour).
4. `h-harness` needs the pin positions of item 4; the harness views of the wide pad must be regenerated from this
   layout.

## Rerun everything

```
bash scripts/env/repair_setup.sh                        # only if /foss/setup.log shows the broken setup
pip install --break-system-packages docopt-ng; export USER=root PDK=gf180mcuD PDKPATH=/foss/pdks/gf180mcuD PDK_ROOT=/foss/pdks
M=macros/gf180mcu_IOPadSingle2Diff; L=$M/scripts/layout; V=$M/verification/gf180mcu_IOPadSingle2Diff
python3 $L/fit_check.py                                  # first fit check (75 um pad)
python3 $L/gen_prims.py                                  # integration primitives with their checks
python3 $L/build_pad_in.py                               # s2d_pad_in (gate ties)
bash $L/run_checks.sh $M/layout/gds/s2d_pad_in.gds.gz s2d_pad_in $M/netlist/lvs/s2d_pad_in_lvs.flat.spice $M/verification/s2d_pad_in
python3 $L/build_pad_wide.py                             # the wide pad -> $M/layout/gds/gf180mcu_IOPadSingle2Diff.gds.gz
python3 $L/write_lvs_netlist.py                          # LVS reference
bash $L/run_checks.sh $M/layout/gds/gf180mcu_IOPadSingle2Diff.gds.gz gf180mcu_IOPadSingle2Diff $M/netlist/lvs/gf180mcu_IOPadSingle2Diff_lvs.spice $V
python3 $L/check_pad_contacts.py macros/gf180_cm_io/layout/gf180_cm_io__asig_in_w4_4.gds.gz gf180_cm_io__asig_in_w4_4 $M/layout/gds/gf180mcu_IOPadSingle2Diff.gds.gz gf180mcu_IOPadSingle2Diff --internal ana
python3 $L/check_conn.py
bash $L/pex_magic.sh $M/layout/gds/gf180mcu_IOPadSingle2Diff.gds.gz gf180mcu_IOPadSingle2Diff $V/pex
python3 $L/deck_typ.py
source .designinit; python3 scripts/acceptance/run_deck.py $M/verification/acceptance/gf180mcu_IOPadSingle2Diff_typ.yaml --model pex --tag typ
python3 scripts/acceptance/run_deck.py $M/verification/acceptance/gf180mcu_IOPadSingle2Diff_typ.yaml --model src --tag typ
```
