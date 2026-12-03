# Per-block testbenches of the slot: what is checked, limits, sources (plan for the coordinator)

Owner, 2026-12-03 ~02:00 UTC (`docs/launch/l2_s16_core_REPARTITION_TASK.md`, last section): one xschem testbench per
slot block in `macros/<block>/testbenches/xschem/`, the block's symbol alone, ideal sources and loads in place of its
neighbours, checks of the block's own job against written limits (pass / fail), a run script, a results file; the
same testbench must run later on the block's extracted layout netlist. **Status: plan, nothing built yet.**

## Common to all

- **DUT swappable.** The run script (`run_tb.py` per block) netlists the testbench with xschem, removes the DUT's
  `.subckt` block from that netlist and includes either the sheet's own netlist (default) or a file given with
  `--dut <netlist.spice>` (the extracted layout netlist, same subckt name and port order). The testbench sheet does not
  change between the two.
- **Conditions.** `--corners typ`: typical, 27 C, at 3.0 / 3.3 / 5.0 / 5.5 V on `vdd_5v0` (3.0 / 3.3 / 3.6 V on
  `vdd_3v3` for the logic). `--corners all`: the joint corners of the slot decks (5 MOS corners with their resistor /
  MOS-cap corners, -40 / 27 / 125 C, the four supplies). Limits apply over the set that was run unless a row says
  "typical".
- **Models.** PDK `sm141064.ngspice`; the MOS capacitors as in the slot decks (linear 2.1 fF/um2 in transients only;
  DC and AC on the PDK model).
- **Results file** `macros/<block>/testbenches/xschem/results/<block>_tb.md`: one row per check and condition, value,
  limit, pass / fail, and the DUT netlist used (sheet or file, with its sha256).
- Limit sources: **[S]** spec (task file, `INTERFACE.md`, a coordinator / owner decision, a `g1-test-decks` deck),
  **[I]** the IHP original's testbench, **[P]** my proposal (regression window around this design's corner results with
  margin; the reference blocks are not limited by themselves per `G2_slot_TASK.md`, so their windows only guard
  against a broken netlist or layout).

## Stand-ins for neighbours (ideal unless noted)

| Neighbour | Stand-in |
| --- | --- |
| OA core's `vpg` / `vpc` (for `bias_dist_pd`) | ideal current into a diode-connected copy of P0 / P0C (the testbench's only devices besides the DUT); current set so the copy carries the core's unit current |
| bandgap core's `vpg` / `vpc` | the same with a copy of PB / PBC |
| bandgap leg `ivcm` (for `vcm_rb`, `pad_ref_rb`) | a current that follows 1 / R of the resistor stripe: an ideal 0.788 V across a testbench copy of one `ppolyf_u_1k_6p0` 1 x 7.90 um stripe chain, mirrored by a CCCS (keeps the tracking the design relies on) |
| `iref` from the distribution | ideal 5 uA source |
| pads' loads on `vcm`, `vref`, `iref`, `en_3v3` | gate loads as capacitors (1 pF), `iref` into a diode-connected NMOS stand-in or a voltage source swept 0.7 .. 1.4 V |
| logic inputs | ideal PWL / DC sources at 0 / `vdd_3v3` |

## Checks per block

### oa_core_pd (Oguey-Aebischer core)

| Check | Limit | Source |
| --- | --- | --- |
| unit current, read as a 1 x P0 copy (4 / 4 um + 1 / 1 um cascode) into 2.0 V | typical 27 C 3.3 V: 0.248 uA +- 5 % (design 4.96 uA per 20 units); all corners: 0.21 .. 0.31 uA (design 4.334 .. 5.907 uA / 20, with 5 % margin) | [P] from `dist_corners_oa.txt` |
| supply sensitivity of the unit current, 3.0 -> 5.5 V | <= +2.5 % (design +0.3 .. +1.4 %) | [P] |
| start-up after a 1 us `vdd` ramp, enabled | 90 % of final within 2 us of the ramp end (design within +-0.41 us) | [P] from `startup_psrr.txt` |
| enable from off (en / en_b step) | 90 % within 5 us | [P] |
| disabled (en = 0) | I(vdd) <= 10 nA; vpg >= vdd - 50 mV (SVPG pulls it up) | [S] `INTERFACE.md` section 3 (off = 0), [P] numbers |

### bg_core_pd (bandgap core)

| Check | Limit | Source |
| --- | --- | --- |
| unit current x R_unit, read as a 1 x PB copy into the pads' unit resistor (4 x 36.3 um stripes `ppolyf_u_1k_6p0`) | all corners 0.73 .. 0.83 V (design 0.754 .. 0.802 V) | [S] tracking criterion (`G2_slot_TASK.md`, acceptance 2), [P] window |
| I x R_unit over temperature, typical 3.3 V | -40 .. 125 C within 1.5 % (design 0.785 / 0.788 / 0.789 V) | [S] design principle, [P] number |
| supply sensitivity 3.0 -> 5.5 V | <= +5 % (design +3.6 .. +3.8 %) | [P] |
| start-up after a 1 us ramp | 90 % within 2 us of the ramp end (design within +-0.58 us) | [P] |
| disabled | I(vdd) <= 10 nA | [S] / [P] as above |

### bias_dist_pd (legs and reference selection)

| Check | Limit | Source |
| --- | --- | --- |
| truth table: selbg = 0 / 1 x en0_b..en2_b each 0 / 1 | the selected core's legs carry current, the other's <= 1 nA; `iout_k` <= 1 nA when `enk_b` = 1; `ivcm` always from the bandgap leg | [I] IHP `bias_dist_pd/testbenches/spice/tb_truth.spice`, [S] `INTERFACE.md` |
| output current per leg, OA selected, 1 x unit in (stand-in) | 20.0 x unit +- 3 % (copy ratio of PO / P0) | [P] |
| output current per leg, BG selected | 1.00 x PB unit +- 3 % | [P] |
| compliance: `iout_k` swept 0.7 .. 1.4 V (the pads' NMOS diode range) at 3.0 V and 5.5 V | change <= 1 % | [S] `INTERFACE.md` (0.7 .. 1.4 V), [P] number |
| supply 3.0 -> 5.5 V | <= +2 % (design restructured for this: was 5 %) | [P] from SUMMARY section 0 item 4 |
| leg to leg (systematic) | <= 0.5 % | [P] |

### bias_tree_rb, vcm_rb, vref_s2d_rb, bypass_rb, pad_ref_rb (replica bias)

| Block | Check | Limit | Source |
| --- | --- | --- | --- |
| `bias_tree_rb` | `ni`, `vbp`, `vbnc` with iref = 5 uA ideal, enabled | regression windows around the joint-corner values (to be listed from the first run) | [P] |
| `bias_tree_rb` | disabled (en = 0) | ni and vbnc <= 10 mV, vbp >= vdd - 10 mV; I(vdd) <= 10 nA | [P] |
| `vcm_rb` | follower: vcm - V(ivcm node) | <= +-5 mV over corners (the OTA's systematic offset) | [P] |
| `vcm_rb` | vcm with the tracking `ivcm` stand-in | 1.03 .. 1.15 V at 3.0 V, 1.03 .. 1.25 V at 3.3 .. 5.5 V | [S] coordinator's window (`LIMIT_CHANGES.md`), deck `pad_ref_rb` |
| `vcm_rb` | load: +-10 uA into vcm | delta vcm <= 10 mV | [P] (crit 3 shows +-9 uA fights) |
| `vcm_rb` | disabled (en_b = 1) | vcm <= 1 mV | [S] deck `pad_ref_rb` (pd: Vcm <= 0.001 V) |
| `vref_s2d_rb` | vref with ni / vbnc from the ideal tree values | room 0.13 .. 1.2 V, hot 0.37 .. 1.28 V, cold 0.10 .. 1.15 V; and >= 0.45 V at every corner | [S] deck `pad_ref_rb` (vref limits); [S] `INTERFACE.md` (input pad needs >= 0.45 V) |
| `vref_s2d_rb` | disabled | vref <= 1 mV | [S] deck (pd) |
| `bypass_rb` | small-signal C at vcm (1.1 V) and vref (0.6 V) | design value +- 20 % | [P] |
| `pad_ref_rb` | vcm, vref windows as above; total I(vdd) | Ib <= 25 uA at 3.0 / 3.3 V, <= 38 uA at 5.0 V | [S] deck `pad_ref_rb` (the slot run fails the 25 uA row at 3.0 / 3.3 V with 32.0 uA: known, SUMMARY section 7.2) |
| `pad_ref_rb` | disabled | vcm, vref <= 1 mV; Ib <= 0.1 uA | [S] deck (pd) |

### s16_mode, s16_ls5, s16_ctrl (control)

| Block | Check | Limit | Source |
| --- | --- | --- | --- |
| `s16_mode` | truth table, all 256 combinations of enable, d0..d6, DC | every output equals the decoder equations of `s16_ctrl.spice` (header) | [S] mode definition (`s16_ctrl.spice`, `CONTROL_PINLIST.md`; IHP slot 7 modes) |
| `s16_mode` | output levels | high >= vdd3 - 0.1 V, low <= 0.1 V | [S] deck `en_ctrl` (Verr <= 0.1 V) |
| `s16_mode` | static I(vdd3), all 256 states, 3.0 .. 3.6 V | <= 240 nA | [S] deck `en_ctrl` (I_vdd3) |
| `s16_ls5` | levels: in = 0 / vdd3 at vdd3 3.0 .. 3.6 V, vdd5 3.0 .. 5.5 V | out, out_b within 0.1 V of the rails, complementary | [S] deck `en_ctrl` (Verr) |
| `s16_ls5` | input threshold (in swept) | switches between 0.3 and 0.7 x vdd3 | [P] |
| `s16_ls5` | power-up: vdd5 ramped with vdd3 = 0 | out = 0 (bit off), out_b high | [S] owner decision 2026-12-02 (power-up means off); caveat: layout parasitics decide in the drawn cell (SUMMARY section 8) |
| `s16_ls5` | static I(vdd5) per shifter | <= 45 nA (the deck's 364 nA over 8 shifters) | [S] deck `en_ctrl` / 8, [P] split |
| `s16_ctrl` | per mode (12 modes of `slot_modes.py`): each xgate on / off as the mode table says | on: R(in-out) <= 5 kOhm at 1.1 V; off: <= 1 nA at 1 V across | [S] mode table; [P] numbers |
| `s16_ctrl` | en_3v3 / en_3v3_b, select outputs | Verr <= 0.1 V | [S] deck `en_ctrl` |
| `s16_ctrl` | static currents | I(vdd3) <= 240 nA, I(vdd5) <= 364 nA | [S] deck `en_ctrl` |
| `s16_ctrl` | enable / disable delay (enable to en_3v3) | td_on <= 40 ns, disable <= 410 ns | [S] deck `en_ctrl` |
| `s16_ctrl` | enable rule: vdd3 off or vdd5 off | en_3v3 <= 0.1 V | [S] `INTERFACE.md` section 2 |

## Open questions for the coordinator

1. The reference windows ([P]) are regression windows, not design limits (the task says the references are not limited
   by themselves). Accept as such, or give limits?
2. Stand-ins that contain devices (the P0 / PB copies reading the core's gate lines, the stripe in the `ivcm`
   stand-in) are not "ideal". They are the smallest neighbour that keeps the block's job measurable; alternative:
   read the core current through an ammeter in its own branch only (no copy), which an extracted netlist may not
   expose as a pin.
3. `pad_ref_rb`'s Ib 25 uA row fails today (32.0 uA at 3.0 / 3.3 V): keep the deck's limit and report it as a known
   fail, or use the coordinator's figure if one exists.

## Changes while building (after the coordinator's approval, 7352f3dc)

Built: all 11 testbenches, joint-corner results in `results/block_tb_summary.md`. Departures from the plan, each
visible in the results' source column:

1. **vcm_rb load:** +-10 uA of the plan saturates the follower (it sources at most its 5 uA tail; output resistance about
   27 kOhm). vcm drives gates only, so the check is +-0.1 uA (an upper bound of the switch and pad leakage) <= 5 mV, plus
   an information row with the output resistance.
2. **bias_tree_rb disabled:** the plan's rail checks on vbp / vbnc (10 mV) are dropped: the tree has no pull on them
   (0.09 .. 0.72 V below vdd / 0.10 .. 0.63 V). Harmless: vcm and vref have their own pull-downs (VCM-S2, VRF-S3 pass)
   and the block draws <= 0.1 nA. Reported as an information row. ni and the supply current are checked.
3. **bg_core_pd temperature window:** the plan's 1.5 % came from the typical corner only; the source run's own corner
   data give -1.56 .. +0.82 %, so the regression window is -2.0 .. +1.5 %.
4. **ivcm stand-in:** the plan's 0.788 V was the bandgap's older tuning; today's typical I x R_unit is 0.7644 V at
   3.0 V + 11.16 mV/V (bg_core_pd_tb, tracking.txt @ cd9e1fb1). With 0.788 V, vcm crossed 1.15 V by 0.44 mV at ff
   -40 C 3.0 V (the slot run with the real bandgap gives 1.104 V there).
5. **s16_mode static current:** read from a DC sweep (the inputs as behavioural sources decoding 0..255): the
   transient's supply current at the sample points is integration noise (+-2.6 uA), the true static current 0.24 nA.
6. **s16_ctrl switch states:** black-box per mode: the conductances of the switches the mode table closes are solved
   from the net currents (they form a tree in every mode), and the unexplained current must stay below 100 nA (an
   unexpectedly closed switch leaves microamps); leakage from a separate disabled case with >= 1 V across every switch.

Decided by the coordinator (2026-12-03 02:24, on 454f3bd9): departures 1-6 accepted; LS-P1 threshold 0.2 .. 0.8 x vdd3
(was 0.3 .. 0.7; fs 125 C gave 0.283); CT-P1 R_on <= 10 kOhm (was 5 kOhm; sf 125 C 3.0 V gave 5.98 kOhm). Both pass now.

pad_ref_rb supply current: the owner's limit (LIMIT_CHANGES.md, migration 95f8bf7a) is <= 35 uA typical (27 C, typical
MOS / R, 3.0 .. 5.5 V) and <= 46 uA over all joint corners, for the deck's measurement (replica bias with the bandgap core
and the vcm leg). It is in the deck (`macros/slot_16/verification/acceptance/pad_ref_rb/`, gen_deck.py: the vcm groups
and the new group ib_typ_params). In the block testbench the block-alone current (10.7 .. 11.6 uA) is a regression row
(PRB-R1), not that spec.
