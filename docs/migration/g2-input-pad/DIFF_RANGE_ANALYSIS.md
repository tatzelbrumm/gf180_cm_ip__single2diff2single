<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# Input pad: why the differential range shrank from IHP to gf180 (g2-input-pad, 12 Dec 2026)

Owner's question (via the coordinator and directly, 12 Dec): what limits the input pad's differential range, and why
it got worse than in the IHP design. Analysis of existing results plus one operating-point check (below, about
1 minute of simulation); no schematic or layout change.

Abbreviations: u = pad - vref (input signal), vd = outp - outn = 2u, vcm = output common mode (gate-only input),
DDA = differential difference amplifier (the four signal units A1 A2 F1 F2 of `s2d_mpdda`), CMFB = common-mode
feedback, INL = integral nonlinearity, tt / ss / ff = typical / slow / fast MOS corner.

## 1. Answer in four lines

- Topology and currents are the same as IHP's (`s2d_mpdda`: four split-tail PMOS units, folded cascode, 5 uA per tail).
- Each output moves by u around vcm, between a **floor** (NMOS fold node + NMOS cascode) and a **ceiling** (the
  outputs are the gates of the PMOS units F1 / F2; a gate can rise only to vdd - |Vgs(input)| - tail headroom).
- **The ceiling is what got worse: about 0.25 V lower in gf180**, because the gf180 6 V PMOS needs |Vgs| = 0.99 V
  (tt, 27 C) to 1.20 V (ss, -40 C) at 5 uA, against the IHP high-voltage PMOS's about 0.25 V less
  (IHP README: unit gates <= about iovdd - 1.3 V; gf180: about vdd - 1.55 V). gf180's slow-corner thresholds are
  also about 0.2 V above typical (PMOS |Vth| 0.87 -> 1.09 V, NMOS 0.68 -> 0.89 V), so the loss is worst at ss, -40 C.
- The floor is only about 0.05 .. 0.1 V higher (gf180 NMOS cascode with half IHP's W/L, higher NMOS threshold).
  The ESD protection plays no part: the pad sees only gates (vin of A1 / A2) and a few nA of leakage.

## 2. Same deck template, same conditions

Window = range of u in which vd stays within 1 mV (input-referred) of the small-signal line, pad swept 0 .. vdd,
vref 0.5 V, vcm 1.2 V, MOS ss / tt / ff x -40 / 27 / 125 C (IHP template `..._tb_range.sch`; gf180 `tb_range.sch`,
ported by g1-test-decks).

| | IHP sg13cmos5l | gf180mcuD (v5, back-annotated) |
| --- | --- | --- |
| 3.0 V, ss, worst over temperature | pad 0.018 .. 1.057 V, u -0.48 .. +0.56 V (span 1.04 V) | pad 0.186 .. 0.840 V, u -0.31 .. +0.34 V (span 0.65 V) |
| 3.0 V, tt | pad 0.050 .. 1.126 V | pad 0.065 .. 0.997 V |
| 3.3 V, ss | pad 0.013 .. 1.154 V | pad 0.050 .. 1.015 V |
| 3.3 V, tt, 27 C, vref = vcm = 1.2 V | pad 0.48 .. 1.94 V, u -0.72 .. +0.74 V | pad 0.58 .. 1.85 V, u -0.62 .. +0.655 V |

Sources: IHP `tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single`, branch `claude/c5-slot7-schematics` (2c1903e),
`macros/sg13cmos5l_IOPadSingle2Diff/verification/cace/results/sg13cmos5l_IOPadSingle2Diff/window_params.csv` and
`macros/sg13cmos5l_IOPadSingle2Diff/README.md` (lines 92-94, 213-215). gf180: branch `claude/g2-input-pad`,
`macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/results/design/parameters/window_3v3_params.md`; last row
from the check below (sudel_buecher `sudelbuecher/logs/migration/g2-input-pad/diff_range/why_range.txt`).

At IHP's own nominal point the loss is moderate (about 0.1 V at each end, span 1.27 V against 1.46 V). In the slow
corner at 3.0 V the gf180 span is 60 % of IHP's.

## 3. Where the edges are (gf180, measured)

`why_range.py` (sudel_buecher `sudelbuecher/logs/migration/g2-input-pad/diff_range/`): outputs at the window edges
and the operating point at u = 0, vref = vcm = 1.2 V, unsplit netlist (identical to `s2d_sys`).

| Case | Window (1 mV / 2 mV) | Outputs at the edges | Fold node x | Cascode CX Vgs / Vth / Vdsat | F1 input Vgs / Vth | F1 tail Vds / Vdsat |
| --- | --- | --- | --- | --- | --- | --- |
| 3.3 V tt 27 C | -0.62 .. +0.655 / -0.67 .. +0.685 | low 0.54, high 1.85 (= vdd - 1.45) | 0.487 V | 1.04 / 0.91 / 0.13 V | 0.99 / 0.87 V | 1.11 / 0.25 V |
| 3.0 V tt 27 C | -0.485 .. +0.49 / -0.565 .. +0.565 | low 0.62, high 1.76 (= vdd - 1.24) | 0.485 V | 1.04 / 0.91 / 0.13 V | 0.99 / 0.87 V | 0.81 / 0.25 V |
| 3.0 V ss -40 C | -0.275 .. +0.265 / -0.33 .. +0.315 | low 0.87, high 1.52 (= vdd - 1.48) | 0.428 V | 1.20 / 1.09 / 0.11 V | 1.20 / 1.09 V | 0.60 / 0.22 V |

At 3.0 V, ss, -40 C, vcm 1.2 V the window closes at the **ceiling** (1.52 V) while the low output is still at 0.87 V,
well above the floor. With vcm moved down to 1.1 V the same corner gives u -0.41 .. +0.44 V (outputs 0.69 .. 1.54 V;
sudel_buecher `sudelbuecher/logs/migration/g2-input-pad/vcmscan_v4_quick.txt`): floor about 0.69 V, ceiling about
1.54 V, output span 0.85 V. In IHP's slow corner the outputs spanned about 0.64 .. 1.76 V (span 1.12 V; window
above, vcm 1.2 V).

| Edge | gf180, 3.0 V ss -40 C | IHP, 3.0 V ss | Difference | Set by |
| --- | --- | --- | --- | --- |
| Ceiling | about 1.53 V (vdd - 1.47) | about 1.76 V (vdd - 1.24) | -0.23 V | vdd - |Vgs(F-unit PMOS input)| - tail Vds; gf180 |Vgs| 1.20 V |
| Floor | about 0.69 V | <= 0.64 V (IHP's low end partly at the sweep start) | about -0.05 V | fold node x = vbnc - Vgs(CX), plus Vdsat(CX) |

So about four fifths of the loss is the ceiling, i.e. the threshold voltage of the 6 V PMOS.

## 4. Why each block is where it is (gf180)

| Block | What it sets | gf180 numbers | Compared with IHP |
| --- | --- | --- | --- |
| Input units A1 A2 (pad -> gates) | not the limit: they see only u, which is at most 0.48 V; the pad's lowest usable level is about 0.05 V | pad 0.04 .. 0.05 V lowest at every supply (sudel_buecher `.../range_vcmlaw/rangecheck.txt`) | same role |
| Feedback units F1 F2 (outputs -> gates) | the **ceiling**: an output is a PMOS gate, which must stay at least |Vgs| + tail headroom below vdd | |Vgs| 0.99 V (tt 27 C) .. 1.20 V (ss -40 C); tail Vdsat 0.22 .. 0.25 V (W20/L4, 5 uA) | IHP hv PMOS about 0.25 V lower |Vgs| |
| Folded cascode (sinks SX SY, cascodes CX CY) | the **floor**: fold node x + Vdsat(CX) | x 0.43 .. 0.49 V (sink SX Vds, Vdsat 0.23 .. 0.28 V); CX W/L = 10u/2u (IHP 30u/3u) | +0.05 .. 0.1 V |
| PMOS loads (LP LN, LPC LNC) | would cap at vdd - Vsd(LP) - Vdsat(LPC) | LPC Vds 1.44 .. 1.74 V at u = 0: not binding | same |
| vcm (fixed, about 1.12 V) | centres the outputs between floor and ceiling | optimum at 3.0 V ss: about 1.1 V; at 5 V the ceiling rises with vdd but the floor does not, so u <= vcm - floor = about 0.43 V | IHP ran at 3.0 .. 3.6 V only, vcm 1.2 V |
| Pad cell / ESD | nothing (gate load, leakage) | | same |

## 5. Why the output pad reaches more

The output pad `gf180mcu_IOPadDiff2Single` takes vd on gates of its input units and drives the pad through a class-AB
stage; its own linear range is set by its output stage (about 0.03 .. 2.05 V at 3.3 / 5 V, vref 1.0 V) and by the
input units' common-mode window, not by a folded cascode whose nodes are also feedback gates. In the input pad the
same node (outp / outn) has to be both the high-impedance output of the folded cascode and the gate of a PMOS
feedback unit; the PMOS threshold then takes about 1.2 V off the top. (Output pad numbers: `docs/pad_diff_range/
PAD_DIFF_RANGE.md`, branch `claude/l2-slot` 5f132f50, from `docs/migration/g2-output-pad/SUMMARY.md` on `migration`.)

## 6. What would widen it (for the owner's decision; nothing started)

| Lever | Expected gain (inferred) | Cost / risk |
| --- | --- | --- |
| Raise the ceiling: wider F-unit input pairs (W/L 20/1 -> about 80/1) | about 0.05 V (only the overdrive part of |Vgs|; |Vth| dominates) | small; more input capacitance on outp / outn (bandwidth) |
| Raise the ceiling: F1 F2 with NMOS input pairs (outputs on NMOS gates) | removes the PMOS-threshold ceiling; the new limit moves to the bottom (NMOS |Vgs| about 1.0 .. 1.2 V above the tail) | redesign of the DDA balance (A and F units no longer identical: gain accuracy, matching); days, not hours |
| Lower the floor: wider NMOS cascodes CX CY (back to IHP's 30u/3u) and a lower vbnc | about 0.05 .. 0.1 V | moderate; more capacitance on the fold node |
| vcm per supply (declined 3 Dec) | 3.3 V u -0.48 .. +0.51 V; 5 V about +-0.75 V; 3.0 V unchanged | g2-slot's vcm generator; supply ripple on vcm |
| Accept (owner, 3 Dec) | u +-0.35 V at every supply | none |

Numbers that would need a new run (not started, the owner decides): the gain of each lever over the 15-corner grid,
about 10 minutes of simulation per lever after the sizing change (vcm scan as `scripts/sim/vcmscan.py`, window as
`rangecheck.py`), plus loop / phase margin (`scripts/sim/loopsweep.py`, about 5 minutes) for any change on outp / outn.
