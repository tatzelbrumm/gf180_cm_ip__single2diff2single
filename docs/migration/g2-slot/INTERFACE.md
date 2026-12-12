# Slot 16 interface: every net between the slot and the two custom pads (g2-slot)

Repository `tatzelbrumm/gf180_cm_ip__single2diff2single`, branch `claude/g2-slot`. Written 2026-12-01 15:10 UTC (updated 18:50 UTC: constant vcm; 2026-12-03: input pad split, section 2) as
the first deliverable of the session `g2-slot` (`docs/launch/G2_slot_TASK.md` on `migration`). Pad sessions: check
your assumptions against this file; where you need something different, say so (message to the coordinator or a
note in your SUMMARY) and this file is changed, not your pad silently.

Labels: **[V]** verified in the named file, **[I]** inferred, **[A]** assumption of this session (decision that keeps
work moving; may change).

## 1. Supplies: who sits on what

| Net | Where it comes from | Used by | Note |
| --- | --- | --- | --- |
| pad `DVDD` / `DVSS` | chip pins `vdd5v0` / `vss5v0`, one ring around the whole chip, **not switched** | both pads (amplifiers, output stage, ESD) | [V] `scripts/gf180mcu_padframe_template.v` lines 112-131 of `tatzelbrumm/gf180mcu_ocd_chipalooza` branch `custom_padframe` (PDK pads; the custom pads get the same, `custom_pads/README.md`: "supply pins DVDD DVSS VDD VSS, connected by the padframe template") |
| pad `VDD` / `VSS` | chip `vddd` (housekeeping 3.3 V, **always on**) / `vss3v3` | the pads' 3.3 V side (enable input stage) | [V] same template lines (`.VDD(vddd)`); [I] that the custom pads get the same |
| slot `vdd_5v0` / `vss_5v0` | the same chip `vdd5v0` through the slot's power gate (< 1 Ohm), register 0x51 bit 1 | **all analog in the slot**: references, distribution, replica bias, analog switches | [V] harness document `doc/gf180mcu_chipalooza_harness.pdf` (block diagram: `vdd5v0` -> power gate -> `vdd5v0_N`; "There is only one 5.0V power domain which is continuous around the padframe") |
| slot `vdd_3v3` / `vss_3v3` | chip `vdd3v3` through the slot's power gate, register 0x51 bit 2 | mode logic (from `macros/glue/`), `en_3v3` drivers, `dig_out` hold-low | [V] same document |
| grounds | `vss5v0` and `vss3v3` are **one net** in this harness | | [V] same document ("ground returns are not physically separate in this version") |

**Consequence [A], decided here:** the slot's analog circuits run on the slot's `vdd_5v0`, which is the pads' `DVDD`
behind a < 1 Ohm switch. The replica bias therefore sees the pads' supply to within the switch drop (at 100 uA
slot current: < 0.1 mV). This is better than IHP slot 7, where the replicas ran on the slot's 3.3 V and not on the ring.
When the slot's 5 V gate is off and the ring is up, the slot's analog is unpowered and every slot output to the
pads is low or open (section 3); `en_3v3` is then held low (section 2).

Ring voltage: nominal 5.0 V, may be run at 3.3 V; design range **3.0 to 5.5 V** (common rules). Every slot
analog circuit is specified over that range on `vdd_5v0`. `vdd_3v3` is 3.3 V nominal (3.0 to 3.6 V [A]).

## 2. Nets between slot and pads

Slot pin names are those of `slot16_wrapper` (labels on layer 42/10 at x = 2.24 um, the slot's left edge, in
`final/gds/slot_16.gds` of `tatzelbrumm/gf180_cm_slot16` at `0033b25`, read with KLayout) [V]. The pad pin is
`<pin>` of the pad at `s16_an[k]`, `pads/pads.txt` [V]. Direction as seen from the **slot**.

### Input pad `gf180_cm_io__asig_in` at `s16_an[0]`

| Slot pin (y in slot) | Pad pin | Dir. (slot) | Level | Source / sink in the slot | Pad's load / drive (expected) | Slot supplies off, ring up |
| --- | --- | --- | --- | --- | --- | --- |
| `s16_an_0_outp` (312.165) | `outp` | in | analog, 0 .. DVDD; common mode `vcm` | loop switches to `s16_an_1_vinp`/`vinn`, monitor switches to `analog_bus0`/`1` (switch matrix, section 4) | pad drives; slot load per output: switches + route, **target <= 0.5 pF** [A] (IHP limit was 0.5 pF per output) | slot switches unpowered: their 6 V NMOS/PMOS gates at 0 V; drain-bulk diodes to `vdd_5v0` (= 0 V) conduct if `outp` > ~0.5 V. Pad should be disabled then (en low), so `outp` is pulled to rails by the pad's own off state, see note N1 |
| `s16_an_0_outn` (307.165) | `outn` | in | as `outp` | as `outp` | as `outp` | as `outp` |
| `s16_an_0_vcm` (302.165) | `vcm` | out | DC, gate voltage, **1.12 V nominal; windows incl. 3-sigma mismatch: 1.03 .. 1.15 V at 3.0 V, 1.03 .. 1.25 V at 3.3 .. 5.5 V** (coordinator, `docs/migration/coordinator/LIMIT_CHANGES.md`); slot over joint corners: 1.088 .. 1.107 V at 3.0 V, 1.094 .. 1.149 V at 3.3 .. 5.5 V | bandgap current x `ppolyf_u_1k_6p0` resistor, buffered by a unit-device OTA (same net as `s16_an_1_vref`), with bypass MOS capacitors in the slot; output resistance **<= 30 kOhm** [A] | gates only, no DC current [A] | 0 V (replica off: pulled to `vss`; unpowered: discharged through the slot's devices) |
| `s16_an_0_vref` (297.165) | `vref` | out | DC, gate voltage, **0.469 .. 0.806 V** over joint corners (0.59 V typical 3.3 V), replica of the S2D fold node; **accepted by g2-input-pad** (needs >= 0.45 V at every corner; pad range about 0.05 .. 0.95 V) | replica bias `vref`, bypass capacitors in the slot, **<= 30 kOhm** | gates only | 0 V |
| `s16_an_0_vbp` | `vbp` | out | DC, gate voltage, **referenced to the ring**: about `vdd_5v0` - 1.2 V (1.81 / 2.11 / 4.30 V at 3.0 / 3.3 / 5.5 V, typical, 27 C) | `s2d_slot`'s bias tree (`Xt`, s2d_bias_tree) on `vdd_5v0`; the slot's `vdd_5v0` is the pad's `DVDD` behind the < 1 Ohm power gate, so the gate drop enters the tails' Vgs directly (1 mV per mV) | gates of the pad part's PMOS tails (`XTa`, `XTb` in `unit_r2` of XA1 / XA2 / XF1 / XF2) on `DVDD`; no DC current | 0 V (slot unpowered: undriven; the tails are then fully on, but `x` / `y` have no sink, see N6) |
| `s16_an_0_x` | `x` | in (sinks current) | folding node, 0.48 / 0.48 / 0.50 V at 3.0 / 3.3 / 5.5 V | `s2d_slot`'s NMOS sinks `XSX` and cascodes `XCX` (folded cascode) | pad part: drains of the input-pair PMOS (`XMb`, side `x`) of the four units | slot unpowered: rises to `DVDD` (no path to the dead `vdd_5v0`: NMOS only on the slot side), see N6 |
| `s16_an_0_y` | `y` | in (sinks current) | as `x` | `XSY` / `XCY` | drains `XMa` (side `y`) | as `x` |

Before the split (until 2026-12-03) the input pad also had `iref`, `en_3v3` and `en_3v3_b`. They are now internal
to the slot (coordinator's net plan, 2026-12-03): the S2D amplifier core, its bias tree and enable moved into the slot as
`s2d_slot` (instance `XS2D` in `macros/slot_16/netlist/source/slot_16.spice`; netlist
`macros/gf180mcu_IOPadSingle2Diff/netlist/source/s2d_slot.spice`, g2-input-pad), supplied from `vdd_5v0` / `vss_5v0`.
Its `iref` is the `bias_dist_pd` leg `iout1` that fed the pad (net `s2d_iref`, 5 uA, about 1.02 V); its `en_3v3` /
`en_3v3_b` are the slot's enable nets, and its `vcm` is the replica `vcm`. The input pad part
(`gf180mcu_IOPadSingle2Diff`: pad cell, input pairs, `Rsub`) keeps `DVDD DVSS VDD VSS pad` and the 7 core-edge nets
`outn outp vref vbp vcm x y`. Positions at the slot edge: not assigned yet for `vbp` / `x` / `y`; the former `iref` /
`en_3v3` / `en_3v3_b` positions (292.165 / 287.165 / 282.165) are free. Proof that the split changes no device and no connection (other than the supply move):
`docs/migration/g2-slot/results/split/check_slot_split.txt`.

### Output pad `gf180_cm_io__asig_out` at `s16_an[1]` (split, option (c), since 2026-12-03)

The output pad is split like the input pad (owner 2026-12-03 14:10, option (c) = cut G+AB with the pass switch XPS;
`docs/migration/l2-output-pad/PARTITION_75UM.md`; g2-output-pad). Its slot part `d2s_slot` is `XD2S` in `slot_16`
(`macros/gf180mcu_IOPadDiff2Single/netlist/source/d2s_slot.spice`) on `vdd_5v0` / `vss_5v0` and `vdd_3v3` (the level
shifter's input inverters, on the pad's always-on `VDD` before the split). Its inputs are slot-internal now:
`d2s_vinp` / `d2s_vinn` (the switch matrix: `outp` / `outn` direct or swapped, or `analog_bus0` / `1` in feed), `vref` =
`vcm`, `iref` = `d2s_iref` (distribution leg `iout2`, 5 uA), `en_3v3` / `en_3v3_b`. The pad part
(`gf180mcu_IOPadDiff2Single`: the gutted pad cell with the output stage, Miller caps, class-AB control, replica halves,
clamps, and the five devices added for the split) keeps `DVDD DVSS VDD VSS pad` and 7 core-edge nets, in this order at
pad x 26 .. 56 um. Slot pin names as l2-slot expects (`scripts/l2_slot/p3slot.py` `PAD1_NETS` c); positions at the slot
edge are l2-slot's. Levels: default mode (output = `vcm` + 0.1 V into 1 kOhm), typical, 27 C, slot supplies = ring, at
3.0 / 3.3 / 5.0 / 5.5 V (`results/split_d2s/d2s_edge_levels.txt`).

| Slot pin | Pad pin | Dir. (slot) | Level | Slot side | Pad side | Slot supplies off, ring up |
| --- | --- | --- | --- | --- | --- | --- |
| `s16_an_1_en_hvd` | `en_hvd` | out | logic on the ring level: 2.99 / 3.29 / 4.98 / 5.47 V enabled, 0 V disabled; the only switching line | `en_delay` (delayed enable) | clamps `XSA` / `XSABP`, local inverter `XPIP` / `XPIN` (makes `en_bdp`), weak pull-down `XPDH` | undriven, the pad's pull-down reads it as disabled |
| `s16_an_1_vfb` | `vfb` | in | 1.20 / 1.20 / 1.23 / 1.24 V (= the pad voltage, through the CDM block) | gates of the amplifier's feedback pair | the pad cell's protected node `ana` | follows the pad |
| `s16_an_1_vabp` | `vabp` | out (bias, with current) | 0.91 / 1.21 / 2.91 / 3.40 V | bias tree (`XNABP` sink) | replica half `XRP2` (diode), class-AB `XABP` gate, clamp `XSABP` | clamped to `DVDD` by `XSABP` when disabled |
| `s16_an_1_a` | `a` | out | 1.84 / 2.14 / 3.84 / 4.34 V; high impedance (dominant-pole node, folded-cascode output) | `XPCR` drain | through the pass switch `XPS` (w 40 u, nf 5) to the OP gates `ag` and `CMA` | `XPS` opens with the clamps (`en_bdp`), so the slot's PMOS drain on `a` cannot pull the clamped OP gates |
| `s16_an_1_vcn2` | `vcn2` | out (bias gate) | 2.99 / 3.27 / 3.72 / 3.73 V (three stacked NMOS diodes: near the supply at 3.0 / 3.3 V, g2-output-pad's design) | bias tree (`XPCN2` source into three NMOS diodes) | class-AB cascode `XNCA` gate | undriven (gate line only) |
| `s16_an_1_b` | `b` | out | 0.72 / 0.73 / 0.73 / 0.74 V; high impedance (ON gates and `CMB`) | `XCY` drain | ON gates (6 stubs), `CMB`, `XABN`, clamp `XSB` | clamped by `XSB` |
| `s16_an_1_vabn` | `vabn` | out (bias, with current) | 1.92 / 1.92 / 1.93 / 1.94 V | bias tree | replica half `XRN2` (diode), class-AB `XABN` gate, clamp `XSABN` | clamped by `XSABN` |

Proof that the split changes nothing but the declared devices and the supply move: `results/split_d2s/` (`check_slot_split_d2s.py`,
`check_d2s_sheet.py`). **Consequence for the enable rule below:** `d2s_slot`'s level shifter now takes `en_3v3` through
inverters on the slot's `vdd_3v3`; if `vdd_3v3` is lost while enabled, that latch holds 'on' and the output pad keeps
driving `s16_an_1` at about `vcm` (`slot_modes` `v3_drop_*`, `tb_sheets` power-up; excluded by the sequencing rule in
section 3).

### The enable rule (what the pads must do) [A]

`en_3v3` is high only when **all** of these hold: harness `enable` = 1, the slot's `vdd_3v3` on, the slot's
`vdd_5v0` on (the slot makes `en_3v3` from a signal of its 5 V domain, so it falls when that domain is off).
With the slot's supplies off, **both** `en_3v3` and `en_3v3_b` sit near 0 V (undriven: held only by the output
devices of an unpowered driver, between 0 and about one diode drop). Therefore:

1. A pad is **disabled whenever `en_3v3` is low, whatever `en_3v3_b` does.** It must not need `en_3v3_b` high to
   switch off (`en_3v3_b` low with `en_3v3` low is the unpowered state, not a contradiction).
2. Each pad makes its own complement and level shift from `en_3v3` on its own always-on supplies (`VDD` = `vddd`
   for the 3.3 V side, `DVDD` for the ring side), and puts a **weak pull-down to `VSS` on `en_3v3`** (for example
   a long NMOS with its gate on `VDD`), so that an undriven `en_3v3` reads low.
3. `en_3v3_b` stays a pin (IHP pin list) and is driven as the complement while the slot is powered; a pad may leave
   it unused.

## 3. What the slot guarantees in each state

| State | `en_3v3` | `iref` (D2S pad; `s2d_slot` inside) | `vcm`, `vref` | `vinp`, `vinn` | `outp`, `outn` load |
| --- | --- | --- | --- | --- | --- |
| slot powered, `enable` = 1 | high | 5 uA each, from the selected reference | replica values | driven by exactly one path (direct, swapped or feed) | loop switch to the D2S + optional monitor switch |
| slot powered, `enable` = 0 | low | 0 (legs and reference off) | pulled to `vss` [A] | all switches open | all switches open |
| slot 3.3 V off (5 V on) | low (undriven) | 0 | 0 V | open | open |
| slot 5 V off (3.3 V on) | low (driven: made from the 5 V domain) | 0 | 0 V | open | open |
| both off, ring up | low (undriven) | 0 | 0 V | open | open |

Pads enabled while the slot is off cannot happen by this rule (`en_3v3` is low).

**Power sequencing of the slot (decided, owner 2026-12-03 11:35 UTC; no keepers on the 5 V latches `s16_ls5`):**
- switch on: `enable` = 0; slot `vdd_3v3` (register 0x51 bit 2) on **before** slot `vdd_5v0` (bit 1); then `enable` = 1;
- switch off: `enable` = 0 first; then `vdd_5v0` off **before** `vdd_3v3`.

Harness facts (0x51's power bits act only on the slot selected in 0x50 and reset to off) and the firmware requirements
that follow from them: `docs/OPERATING_LIMITS.md` section 1.1 on `migration` (h-harness 019060b5, merged).

The rows "slot 3.3 V off (5 V on)" above hold only when that state is reached by this rule. Not covered: a reset or
software fault that turns `vdd_3v3` off while `vdd_5v0` stays on. Then the latches keep their last state or drift (held by
leakage only): after a `vdd_3v3` loss while enabled the slot stays on (`vcm` / `vref` driven onto the pads' nets; in `mon`
mode also `analog_bus0` / `1`), and `vdd_5v0` can draw **up to 4.1 mA at -40 C** through cross-conducting inverters
(`SUMMARY.md` section 8). (A rule "slot `vdd_5v0` on whenever the ring is up", owner 13:42, was dropped at about 14:10
UTC: the RTL facts above make it impossible.)

## 4. Harness pins used by the slot [A] (as IHP slot 7, plus the reference select)

| Harness pin | Use | Level |
| --- | --- | --- |
| `enable` | master enable of the slot and both pads | 3.3 V |
| `dig_in[3]` = 1, `dig_in[4]` = 0 | key: the mode bits below count only with this key; any other key (e.g. all `dig_in` equal after a harness reset) gives the default | 3.3 V |
| `dig_in[0]` swap | loop S2D -> D2S crossed | 3.3 V |
| `dig_in[1]` mon | S2D `outp`/`outn` -> `analog_bus0`/`1` (loop stays on) | 3.3 V |
| `dig_in[2]` feed | `analog_bus0`/`1` -> D2S `vinp`/`vinn`, loop off (wins over swap and mon) | 3.3 V |
| `dig_in[5]` ext | slot replica bias disconnected from the pads, the pads take `vcm` / `vref` from `analog_bus2` / `3` | 3.3 V |
| `dig_in[6]` refsel | **new:** 0 = Oguey-Aebischer reference (default), 1 = bandgap; the unselected reference is powered down | 3.3 V |
| `analog_bus0` / `1` | monitor of the S2D outputs, or feed of the D2S inputs, through 50 kOhm each in the slot | 0 .. `vdd5v0` |
| `analog_bus2` / `3` | `vcm` / `vref`, through 50 kOhm each to the pads' nets (the harness's per-slot bus switch, register 0x51 bits 6 / 7, is the off switch) | 0 .. `vdd5v0` |
| `dig_out[11:0]` | held low (NMOS to `vss_3v3`, gate on `vdd_3v3`) | 3.3 V |
| `ibias0`, `ibias1`, `vbias`, `clk`, `reset`, `dig_in[7..23]` | unused [A]; candidates for test modes the owner may add late (the mode block keeps its inputs reassignable) | |

Default with `enable` = 1 and no key: Oguey-Aebischer reference, replica bias on, loop direct, `analog_bus0`/`1`
disconnected, `vcm` / `vref` on `analog_bus2` / `3`.

## 5. Notes

- **N1, pad pins seen by unpowered slot switches.** The slot's switches are 6 V transmission gates on `vdd_5v0`.
  With that supply off, their PMOS drain/source-to-n-well diodes clamp `outp`, `outn` (and `vinp`, `vinn`,
  `vcm`, `vref`) to about 0.5 V above the dead `vdd_5v0` rail. The S2D pad is disabled in that state (rule above), so
  its outputs are at its off level; the pad sessions should state that level and say whether a diode current into
  the slot's dead rail is possible (criterion 3 of the common rules). The slot session will report the current
  with a pad output forced to 5.5 V and `vdd_5v0` = 0 V.
- **N2, pin positions.** The pad nets enter the slot at its left edge (x = 2.24 um, y 117 .. 312 um); the
  `papst_text` box where the references, distribution and replica bias sit is x 232 .. 687 um, y 187.7 .. 225.05 um.
  The 13 nets run about 230 um to the box; the integration session routes them below Metal4. Since the input-pad split
  (2026-12-03) the input pad's 7 nets are `outp outn vcm vref vbp x y`; `x` / `y` carry the input pairs' currents into
  the slot's folded cascode and `vbp` sets the pad's tail currents, so all three are sensitive nodes (keep them short,
  shielded from the digital lines, and `x` / `y` matched).
- **N3, iref compliance.** The slot's PMOS cascode legs keep 5 uA (within 1 % [A], to be verified) for pad-side node
  voltages from 0 V up to `vdd_5v0` - 1.0 V at the worst corner [A, to be verified]; at 3.0 V ring that is >= 2.0 V,
  well above the pad's diode voltage.
- **N5, bus resistors (since 20:45 UTC):** each `analog_bus` pin reaches the slot through 50 kOhm `ppolyf_u_1k_6p0`.
  An unpowered slot then takes at most 49 uA (bus at 3.3 V) / 90 uA (5.5 V) from a driven bus instead of milliamps
  through its switches' n-well diodes. All loads behind them are gates, so DC values hold; **monitoring through the
  buses needs a meter of >= 10 MOhm** (0.5 % error; 1 MOhm reads 5 % low).
- **N6, slot unpowered with the ring up, after the split** (top-level operating point, ring 5.5 V, slot `vdd_5v0` /
  `vdd_3v3` at 0 V or floating behind 1 MOhm, `enable` = 0, typical, 27 C): ring current 1.8 nA (2.1 nA before the split);
  `vbp` sits at 0 V instead of being pulled to `DVDD` by the pad's own bias tree as before, so the pad part's tails are on,
  but `x` / `y` only see NMOS drains in the slot and rise to `DVDD` (5.5 V): no current path, `vdd_5v0` stays at
  0.01 uV. The slot's NMOS on `x` / `y` see at most 5.5 V. Script: `results/split/ring_check.py`.
- **N4, values in this file that are provisional:** the input pad's `vref`, the 0.5 pF load target, the output
  resistance. `vcm` is fixed at 1.12 V (coordinator). The pin names, directions,
  supplies and the enable rule are not provisional.
