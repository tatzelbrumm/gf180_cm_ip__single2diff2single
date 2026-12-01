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
2. **The sink array is a stand-in:** `nsink_s2d_9x2` (35.26 x 91.73 um), made with `l1-nmos-arrays`' own generator
   (`nsink_s2d_pad(rows=9, cols=2)`), all four of their checks pass. Their 9 x 2 pattern is a search result; its
   centroid quality was not assessed here. Asked `l1-nmos-arrays` for their narrow form; it drops in when it lands
   (`build_pad_wide.py --sink <gds>`).
3. **Metal3 is used for crossings** between the strips and the pad part: one 0.38 um wire in each 1 um gap between
   the pad's rail bands (0.31 um from the bands), 66 shapes, 440 um2 in all. Metal1/Metal2 cannot cross the pad's
   right edge at all and the left edge only at y 325-350 (tap ring and rail straps). No Metal4/Metal5 drawn.
   Coordinator asked to confirm.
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

(filled in below when the runs finish)

## The three first criteria

(filled in below)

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
