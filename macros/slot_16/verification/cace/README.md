# CACE deck `slot_16`: references and supply currents (task V row 6, g2-slot)

Written by `scripts/g2slot/cace_slot16.py` (with `slot_16.yaml`, `templates/slot_16_tb_modes.sch`, 
`templates/pad_parts.spice` and the two primitive pad-part symbols); edit the generator.

**Representative subset, owner 4 Dec** ("Hold off on the full deck, choose representative subsets (a few dozen, not
6000+)"): 39 cases, the same on the schematic and the rcx view so the two compare case for case. No full-grid
run exists (the first full-grid design used a transient that stalls; it was never run beyond a 5-case smoke test).

Rerun (from `macros/slot_16/verification/cace/`):

```
cace slot_16.yaml -s schematic -j 4 --no-plot
touch netlist/rcx/slot_16.spice   # newer than the GDS: CACE uses it, does not re-extract
cace slot_16.yaml -s rcx -j 4 --no-plot
```

| # | Group | Reason | MOS | R | T (C) | vdd_3v3 | vdd_5v0 | Modes |
| ---: | --- | --- | --- | --- | ---: | ---: | ---: | --- |
| 1 | A | nominal | typical | typical | 27 | 3.3 | 5.0 | 0 OA, 1 bandgap |
| 2 | A | nominal, the other modes | typical | typical | 27 | 3.3 | 5.0 | 2 swap, 3 mon, 4 feed, 5 ext |
| 3 | A | nominal, disabled | typical | typical | 27 | 3.3 | 5.0 | 6 disabled |
| 4 | A | nominal at the 3.3 V ring | typical | typical | 27 | 3.3 | 3.3 | 0 OA, 1 bandgap |
| 5 | B | mixed MOS x R (the resistor-tied corners never ran these) | ss | ff | -40 | 3.3 | 3.0 | 0 OA, 1 bandgap |
| 6 | B | mixed MOS x R (the resistor-tied corners never ran these) | ss | ff | 27 | 3.3 | 3.0 | 0 OA, 1 bandgap |
| 7 | B | mixed MOS x R (the resistor-tied corners never ran these) | ss | ff | 125 | 3.3 | 3.0 | 0 OA, 1 bandgap |
| 8 | B | mixed MOS x R (the resistor-tied corners never ran these) | ff | ss | -40 | 3.3 | 3.0 | 0 OA, 1 bandgap |
| 9 | B | mixed MOS x R (the resistor-tied corners never ran these) | ff | ss | 27 | 3.3 | 3.0 | 0 OA, 1 bandgap |
| 10 | B | mixed MOS x R (the resistor-tied corners never ran these) | ff | ss | 125 | 3.3 | 3.0 | 0 OA, 1 bandgap |
| 11 | B | mixed MOS x R at the highest supply | ss | ff | -40 | 3.3 | 5.5 | 0 OA, 1 bandgap |
| 12 | B | mixed MOS x R at the highest supply | ss | ff | 125 | 3.3 | 5.5 | 0 OA, 1 bandgap |
| 13 | B | mixed MOS x R at the highest supply | ff | ss | -40 | 3.3 | 5.5 | 0 OA, 1 bandgap |
| 14 | B | mixed MOS x R at the highest supply | ff | ss | 125 | 3.3 | 5.5 | 0 OA, 1 bandgap |
| 15 | C | slow extreme, lowest supplies (currents, vref) | ss | ss | 125 | 3.0 | 3.0 | 0 OA, 1 bandgap |
| 16 | C | fast extreme, highest supplies, cold (currents) | ff | ff | -40 | 3.6 | 5.5 | 0 OA, 1 bandgap |
| 17 | C | fast extreme, highest supplies, hot (currents) | ff | ff | 125 | 3.6 | 5.5 | 0 OA |
| 18 | D | skewed MOS corner sf once | sf | typical | 27 | 3.3 | 5.0 | 0 OA |
| 19 | D | skewed MOS corner fs once | fs | typical | 27 | 3.3 | 5.0 | 0 OA |
| 20 | E | en_ctrl static current, vdd_3v3 > vdd_5v0 (limit 2 uA) | ff | ff | 125 | 3.6 | 3.0 | 6 disabled |
| 21 | E | en_ctrl static current, vdd_3v3 <= vdd_5v0 (limit 240 nA) | ff | ff | 125 | 3.6 | 5.5 | 6 disabled |
| 22 | E | en_ctrl static current, vdd_3v3 > vdd_5v0 at the 3.3 V ring (limit 2 uA) | ff | ff | 125 | 3.6 | 3.3 | 6 disabled |

Modes: 0 default (OA reference), 1 bandgap (key + dig_in6), 2 swap, 3 mon, 4 feed (bus0/1 = vcm +- 0.2 V
through 1 kOhm), 5 ext (bus2/3 = 1.25 / 0.55 V through 10 kOhm), 6 disabled (enable 0).

Analysis (owner 13 Dec): power-up transient, as the chip comes up: vdd_3v3 and vdd_5v0 ramp 0 -> V in 5 us, enable
5 -> 10 us, 120 us; values are averages over 96 .. 120 us. Until 13 Dec the deck used the DC operating point, which
turned out ill-conditioned at some corners (several DC states: latching shifters, keepers, two reference start-up
loops; tight tolerances gave non-convergence, a negative supply current and a factor-2 spread). The transient stalled
before on the PDK's expression form of cap_nmos_06v0_b, and l2-output-pad's charge form left some corners crawling
for > 10 min; the template includes linear MOS caps first (`templates/caps_lin.spice`, 2.0 / 2.1 fF/um2, as
`scripts/g2slot/slot_modes.py`). The averaged end values do not depend on C(V); the power-up sequence sets the state.

Limits (docs/SPEC.md only): Vcm / Vref bands of pad_ref_rb in modes 0 / 1; the en_ctrl static current on
vdd_3v3 with the slot disabled (mode 6): 240 nA while vdd_3v3 <= vdd_5v0, 2 uA while vdd_3v3 > vdd_5v0 (owner
4 Dec). The reference currents themselves are slot-internal (no port, no ammeter) and are not in this deck.
Everything else is reported without a limit.
