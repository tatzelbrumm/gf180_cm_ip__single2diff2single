# Summary of the session `l1-logic-macros` (glue and test logic library)

Repository `tatzelbrumm/gf180_cm_ip__single2diff2single`, branch `claude/l1-logic-macros` (from `migration`,
merged up to `160eb85`). Task: `docs/launch/L1_logic_macros_TASK.md`. Deliverable: `macros/glue/`, documented in
`macros/glue/README.md`. Log: `sudelbuecher/logs/migration/l1-logic-macros/RUNLOG.md` on `sudel_buecher`.
Labels: [V] verified by a run whose output is named, [I] inferred, [U] unverified.

**No departure from the shared unit cell** (this session has none). **Departure from "low interconnect layers":**
none by this session; the placer adds Metal1 / Metal2 only. Four unchanged harness cells use Metal3 internally and
`analog_switch_med` uses Metal4 (section 4).

## 1. Assumptions made

1. Cells are taken unchanged, including their device choice (`nfet_05v0` / `pfet_05v0` at minimum length, Avalon
   3.3 V cells). The common rules' device rule (6 V devices, no minimum length at full supply) is written for the
   pads; the task says "take the cells, do not design them". Consequence in section 3, criterion 2.
2. The plain 3.3 V gates are the Avalon cells `gf180mcu_as_sc_mcu7t3v3` (the library the harness cells already use),
   each paired with its well tap `tap_2` as a library entry `std_<gate>`.
3. The fail-safe question is answered against g2-slot's enable scheme (`docs/migration/g2-slot/INTERFACE.md` on
   `claude/g2-slot`, as the coordinator asked): the pads make the complement and level shift from `en_3v3` on their
   always-on supplies. Under that scheme `level_shift_5v` is fail-safe, so `ls_up_fs` was not ported.
4. Testbench supplies: 3.3 V cells at 3.0 and 3.3 V only; 5 V cells at 3.0 / 3.3 / 5.0 / 5.5 V; level shifter
   input side at 3.0 and 3.3 V; analog switches with `dvdd` = 3.0 V.
5. Environment: the container's setup had failed (apt 503). Until the coordinator's `scripts/env/repair_setup.sh`
   I worked around it (conda Tcl/Tk, a GLU stub, a tech copy with the Magic version relaxed); **every result below
   was rerun after the repair** with KLayout 0.30.12, Magic 8.3.706, netgen 1.5.332 and the unmodified PDK tech.

## 2. Acceptance checks

Acceptance (task file): every cell of the README table passes its checks, with the report files cited; the row
placer produces a DRC-clean row of at least three different macros whose layout-versus-schematic matches.

| check | command | output file | result |
| --- | --- | --- | --- |
| Magic DRC, 14 cells | `make magic-drc` in `macros/glue/<cell>` | `<cell>/verification/drc/<cell>.magic.drc/<cell>.magic.drc.rpt` | **pass**, `COUNT: 0` for all 14 [V] |
| KLayout DRC, 14 cells | `make klayout-drc` (`sak-drc.sh -k -l macro`, PDK deck, 743 rules) | `<cell>/verification/drc/<cell>.klayout.drc/` | **pass**, `SUCCESS (0 violations)` for all 14 [V] |
| netgen LVS, 14 cells | `make magic-lvs` | `<cell>/verification/lvs/<cell>.magic.lvs/<cell>.lvs.out` | **13 pass** (`Circuits match uniquely`); **`sw_lvl_shift` fails** on its pin names only (`Netlists match uniquely`, `Top level cell failed pin matching`: layout `vdd`/`vss`, schematic `avdd`/`avss`; with those two names changed in a copy it matches, `sw_lvl_shift/verification/lvs/diag_pin_rename/`) [V] |
| KLayout LVS, 14 cells | `make klayout-lvs` (PDK deck, `combine=true`, `check_ports=true`; flat copy where `KLAYOUT_LVS_FLAT = 1`) | `<cell>/verification/lvs/<cell>.klayout.lvs/<cell>.lvs.log`, `.lvsdb` | **13 pass** (`Netlists match`); `sw_lvl_shift` fails, same pin names [V] |
| Layout = author's GDS (biasgen cells) | `python3 macros/glue/scripts/xor_cells.py <cell>/layout/<cell>.gds <cell> <biasgen>/gds/gf180mcu_ocd_ip__voltgen.gds.gz <cell>` | `<cell>/verification/import/<cell>.xor_vs_voltgen_gds.txt` | **pass**, 0 differing layers, same labels, for `xgate`, `level_shift_5v`, `hv_inv_1` [V] |
| Testbench per cell, 3.0 / 3.3 / 5.0 / 5.5 V | `python3 <cell>/testbenches/spice/run_*.py` | `<cell>/testbenches/spice/results/*.md`, `.csv` | **done** for all 14 (switch Ron and leakage; level shifter thresholds and delays; gate thresholds and delays; tie levels) [V] |
| Fail-safe (task item 4) | `run_levelshift.py` (failsafe), `run_failsafe_padscheme.py` | `level_shift_5v/.../results/level_shift_5v_failsafe.md`, `level_shift_5v_failsafe_padscheme.md`, `sw_lvl_shift/.../sw_lvl_shift_failsafe.md` | answered: not fail-safe when driven from the slot's 3.3 V (latch holds, 15/15); fail-safe in g2-slot's scheme (out 0 V, 60/60) [V] |
| Row placer, >= 3 different macros, DRC clean, LVS match | `python3 macros/glue/scripts/row_placer.py macros/glue/rows/demo_row/demo_row.json; macros/glue/scripts/check_cell.sh macros/glue/rows/demo_row glue_demo_row` | `macros/glue/rows/demo_row/verification/` | **pass**: Magic DRC `COUNT: 0`, KLayout DRC `SUCCESS (0 violations)`, netgen `Circuits match uniquely` and `Cell pin lists are equivalent`, KLayout `Netlists match` [V] |
| Second row, two supply domains, 4 macros | same with `rows/two_domain_row/two_domain_row.json` | `macros/glue/rows/two_domain_row/verification/` | **pass**, all four checks [V] |

So: **acceptance met except `sw_lvl_shift`'s LVS**, which fails on the source cell's own pin names and cannot be
fixed without changing the cell. It is usable inside `analog_switch_small` (which passes) or with the placer's
`pin_alias`.

## 3. The three first criteria

1. **Headroom at 3.0 V** [V]: every cell works at 3.0 V at all corners and temperatures. Switches lose most:
   `xgate` Ron up to 33.9 kOhm at 3.0 V (7.8 kOhm at 5.5 V), `analog_switch_small` up to 3.16 kOhm (633 Ohm),
   `analog_switch_med` up to 167 Ohm (32 Ohm), all at mid-signal, worst at ss. The level shifters flip with `in_p`
   >= 1.45 V at worst, against a 3.0 V logic high: 1.5 V margin. 3.3 V gates: thresholds 1.11 .. 1.43 V at 3.0 V.
   (`results/*_switch.md`, `*_levelshift.md`, `*_gate.md`.)
2. **Voltage every device sees at 5.5 V** [I, from the netlists; not simulated as a stress check]: the 5 V cells
   (`xgate`, `level_shift_5v`, `sw_lvl_shift`, `hv_inv_1`, the switch cores) use `nfet_05v0` L 0.6 um and
   `pfet_05v0` L 0.5 um, the **minimum lengths** of the 5 V devices (PDK DRC `poly2.rb` PL.2_MV), and their
   gate-source and drain-source voltages reach the full supply, 5.5 V. That is inside the 6 V breakdown but against
   the owner's rule "no minimum length where a device can see the full supply". These are Tim Edwards's harness cells
   for the 5 V domain; the library cannot change them. **For the owner:** accept them up to 5.5 V, or limit the ring
   with these cells to 5.0 V, or ask for a longer-channel variant. The 3.3 V cells (`std_*`, `gate_drive_3v3`, the
   inverters inside the analog switches) must stay on 3.3 V supplies (3.6 V max).
3. **Pin driven outside the rails or ring unpowered** [V, `results/*_unpowered.md`]: an unpowered switch does
   **not** isolate. With its supply off (10 kOhm to ground in the bench) and its control at 0 V, a pin driven above
   about 0.6 V forward-biases the PMOS drain / n-well diode, back-powers the dead rail (to about `in` - 0.9 V) and the
   switch conducts: at 3.3 V on the pin, 0.26 mA through `xgate`, 7.0 mA through `analog_switch_small`, 3.1 mA
   through `analog_pswitch_small`, 141 mA through `analog_switch_med` (typical, 27 C). This answers the open
   question of g2-slot's note N1: if a pad drives `outp`/`outn` while the slot's `vdd_5v0` gate is off, these switches
   load it. The enable rule (pads disabled whenever the slot is off) is what keeps this from happening.

## 4. Open problems

- `sw_lvl_shift` pin names (section 2); reported, not fixable here.
- Criterion 2: minimum-length 5 V devices at 5.5 V (section 3); owner's decision.
- Criterion 3: unpowered switches conduct; the slot must rely on the pads being disabled when its supply is off.
- `analog_switch_med` uses Metal4 and is 77.8 um high: not usable under the `papst_text` art.
- Metal3 inside `level_shift_5v`, `sw_lvl_shift`, `analog_switch_small`, `analog_pswitch_small` (unchanged harness
  layouts): allowed under the art, but not "if possible no Metal3".
- The row placer does not route signals (by design: one label per signal pin, shared signal nets refused).
- No parasitic extraction or Monte Carlo of the cells.
- `gate_drive_3v3` simulates only with relaxed tolerances (reltol 1e-3, abstol 1e-12), stated in its result file.

## 5. Rerun everything

```
cd <repository root>; export PDK_ROOT=/foss/pdks USER=root; source .designinit
pip install --break-system-packages docopt-ng
bash scripts/env/repair_setup.sh          # only in a container whose setup hit the apt 503 of 2026-12-01
cd macros/glue
for c in xgate level_shift_5v hv_inv_1 sw_lvl_shift analog_switch_small analog_switch_med analog_pswitch_small \
         gate_drive_3v3 std_inv_2 std_nand2_2 std_nor2_2 std_tiel_4 std_tieh_4; do
  (cd $c && make magic-drc magic-lvs klayout-drc klayout-lvs && for t in testbenches/spice/run_*.py; do python3 $t; done)
done
python3 scripts/row_placer.py rows/demo_row/demo_row.json && scripts/check_cell.sh rows/demo_row glue_demo_row
python3 scripts/row_placer.py rows/two_domain_row/two_domain_row.json && scripts/check_cell.sh rows/two_domain_row glue_two_domain_row
python3 scripts/cell_info.py
```

Re-import from the sources (overwrites the copies; the GDS XOR check needs the author's GDS):

```
git clone https://github.com/RTimothyEdwards/gf180mcu_ocd_ip__biasgen          # at 96a93f8
git clone https://github.com/RTimothyEdwards/gf180mcu_ocd_ip__analog_switches  # at c21d8c0
python3 scripts/import_cell.py <biasgen checkout> xgate            # level_shift_5v, hv_inv_1 likewise
python3 scripts/import_cell.py <analog_switches checkout> analog_switch_med --sch-deps gate_drive_med
python3 scripts/make_std_macro.py inv_2 nand2_2 nor2_2 tiel_4 tieh_4
```
