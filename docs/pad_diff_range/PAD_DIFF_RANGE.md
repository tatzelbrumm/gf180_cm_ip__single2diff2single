<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# Input and output pad: differential voltage range (data sheet extract, 12 Dec 2026)

Pads: `gf180mcu_IOPadSingle2Diff` (input: pad -> outp / outn, `vd = outp - outn = 2 (pad - vref) = 2u`, output common
mode `vcm`) and `gf180mcu_IOPadDiff2Single` (output: vinp / vinn -> pad, `pad - vref = vd / 2`, input common mode =
`vref` = the slot's `vcm`). Compiled by l2-slot from the simulation results on `migration` (all from before the 4 Dec
rework; no range simulation since). Nothing new was simulated for this sheet.

![Differential range per supply](pad_diff_range.png)

## 1. The problem in one line

The input pad delivers a linear differential signal of only **vd about -0.8 .. +0.9 V** (INL <= 2 mV) at every supply,
because its output nodes sit around a fixed `vcm` of about 1.12 V between a floor of about 0.75 V and a ceiling of
about `vdd - 1.55 V`. The output pad accepts **vd about +-1.4 V at 3.0 V and about +-2 V at 3.3 / 5 V**, and its own INL
is specified over vd +-1 V. So the chain is limited by the input pad. The IHP 3.3 V window (u = -0.4 .. +0.5 V, vd -0.8
.. +1.0 V) and the scaled 5 V window (u = +-0.758 V, vd +-1.52 V) are not met.

## 2. Ranges (figure data)

| Supply | Input pad delivers: u window (INL <= 2 mV) | as vd = 2u | Output pad accepts: linear pad range at vref 1.0 V | as vd | Target |
| --- | --- | --- | --- | --- | --- |
| 3.0 V | -0.39 .. +0.44 V (vcm 1.12 V) | -0.78 .. +0.88 V | 0.31 .. 1.69 V | -1.38 .. +1.38 V | output-pad INL spec over vd +-1 V |
| 3.3 V | -0.40 .. +0.46 V (vcm 1.12 V) | -0.80 .. +0.92 V | 0.05 .. 2.01 V | -1.90 .. +2.02 V | IHP input window u -0.4 .. +0.5 V (vd -0.8 .. +1.0 V) |
| 5.0 V | -0.45 .. +0.47 V (vcm 1.15 V) | -0.90 .. +0.94 V | 0.03 .. 2.05 V | -1.94 .. +2.10 V | scaled window u +-0.758 V (vd +-1.52 V) |

- Input pad: worst of the joint corners (15 MOS x resistor x temperature); at every supply and combination the window
  is at least -0.37 .. +0.40 V. The accepted limit for this tape-out is **INL <= 2 mV over u = +-0.35 V** (vd +-0.70 V).
- Output pad: linear = within 10 mV of the line, every corner, vref 1.0 V (drive.csv); at vref = DVDD / 2 the 3.0 V
  range shrinks to 1.37 .. 1.63 V (vd +-0.26 V) because the PMOS input pairs run out of headroom. Usable swing at the
  operating point vref = vicm = 1.12 V: span >= 1.058 V at 3.x V, >= 1.849 V at 5.x V (vd span >= 2.1 / 3.7 V).

## 3. Input pad `gf180mcu_IOPadSingle2Diff`

| Parameter | Value | Conditions | Verdict |
| --- | --- | --- | --- |
| Gain vd / u | 1.9977 .. 1.9995 | joint corners, extracted | pass (1.99 .. 2.01) |
| INL over u = +-0.35 V | <= 4.31 mV (rcx 4.38) at 3.0 V ss / ss / -40 C; 0.75 mV at 5 V | vcm 1.12 V | fail (2 mV), accepted by the owner |
| INL over u = +-0.5 V (old IHP window) | 43.3 mV | vcm 1.2 V, extracted | fail |
| Output-node limits | floor about 0.75 V (fold node + NMOS cascode); ceiling about vdd - 1.55 V (input pair abs(Vgs) 1.2 V + tail Vds) | ss, -40 C | cause of the window |
| Input range at vref 0.5 V (3.0 / 3.3 V) | 0.122 .. 0.922 V | | pass (<= 0.15 / >= 0.85 V); fails the old 0.1 / 1.0 V |
| Input range at vref 0.758 V (5 V) | 0.383 .. 1.156 V | | pass (<= 0.408 / >= 1.108 V); fails the proposed 0.152 / 1.515 V |
| Output CM error | -17 .. +15 mV schematic; 41.5 .. 89.0 mV with the whole slot extracted | | rcx fail (+-30 mV), accepted |
| Offset, mismatch | sigma 6.5 mV; -20.54 mV worst | | fail (+-20 mV), accepted |
| Bandwidth / phase margin | >= 1.67 MHz; >= 87.5 / 69.4 deg (diff / CM) | rcx | pass |

## 4. Output pad `gf180mcu_IOPadDiff2Single`

| Parameter | Value | Conditions | Verdict |
| --- | --- | --- | --- |
| Gain (pad - vref) / vd | 0.4951 .. 0.5000 | joint corners | pass (0.49 .. 0.51) |
| INL over vd = +-1 V | <= 2.58 mV (3.3 / 5 V); 7.47 mV at 3.0 V (report) | vref 1.12 V | pass (10 mV) |
| Input-CM (vref) window, INL <= 10 mV | 0.6 .. 1.1 V (3.0 V), 0.6 .. 1.4 V (3.3 V), 0.7 .. 3.0 V (5.0 V), 0.7 .. 3.5 V (5.5 V); vcm 1.15 V at 3.0 V gives 10.6 mV | | proposal pending |
| Linear output range, vref 1.0 V | 0.31 .. 1.69 / 0.05 .. 2.01 / 0.03 .. 2.05 / 0.03 .. 2.09 V at 3.0 / 3.3 / 5.0 / 5.5 V | every corner | report |
| Usable output swing, vref = vicm = 1.12 V | span >= 1.058 V (3.x V), >= 1.849 V (5.x V) | | pass |
| Drive into 1 kOhm to 1.65 V (3.3 V) | high >= 3.234 V, low <= 0.783 V | | pass |
| Offset, mismatch | -24.2 / +21.1 mV (sigma 8.2 mV) | | fail, accepted |
| Bandwidth / phase margin | >= 1.49 MHz / 70.4 .. 80.7 deg | 1 kOhm // 100 pF | pass |

## 5. The interface between the pads

- `vcm` must lie in **1.03 .. 1.15 V** at 3.0 V: the lower edge is set by the input pad, the upper edge by the output
  pad's INL at -40 C. The slot delivers 1.088 .. 1.149 V, i.e. at the upper edge.
- The input pad's `vref` (from the slot) runs from 0.47 to 0.81 V with temperature, while the specified round-trip
  window `pad_in` 0 .. 1.0 V assumes vref 0.5 V. Round trip on `migration` (`docs/migration/g1-test-decks/
  ROUNDTRIP_DELIVERED.md`): error max over 0 .. 1.0 V at 3.3 V **43.8 mV** (31 of 81 runs fail the 6.5 mV limit); over
  the proposed 0 .. 1.515 V at 5 V **189 mV** (90 of 90 fail). "Hot, its lower end means u = -0.78 V, past the input
  pad's range."

## 6. Decisions and options

- Owner, 3 Dec ~12:15 UTC: **"keep today's design."** Known limit for this tape-out: input window INL <= 2 mV over
  u = +-0.35 V at every supply; the IHP 3.3 V window and the scaled 5 V window are not met.
- Declined options (estimates by g2-input-pad / g2-slot, 3 Dec):
  - vcm = 0.35 + 0.25 vdd: 3.3 V window -0.48 .. +0.51 V; 5 V pad 0.05 .. 1.13 V cold / 1.59 V hot; 6 - 7 h, medium
    risk;
  - the same plus vref from a divider: 5 V pad 0.05 .. 1.58 V at every temperature; 9 - 10 h, high risk;
  - both cost 0.25 V/V supply ripple on vcm and on the output pad's DC level, and 7 - 15 uA; **3.0 V stays at about
    +-0.4 V in every option** (output floor 0.75 V, ceiling vdd - 1.55 V).
- With vcm 1.6 V the input pad reaches u = +-0.80 V at 5.0 V (vd +-1.6 V); the output pad's CM window allows it.

## 7. Gaps

- No transfer curve vd(pad) exists for either pad, nor one for the whole chain; the figure shows window end points.
- The output pad's linear range is at vref 1.0 V, not at the operating point 1.12 V. An extracted typical run at 3.0 V
  gave vd -1.94 .. +1.92 V; all corners together give +-1.38 V.
- The input pad's "usable swing" deck rows ran at vcm = vref = 1.2 V (the deck default), not at 1.12 V.
- No input-pad run with the current definitions over the full corner grid on extracted layout (a subset only).

## Sources (branch `migration` unless noted)

- `docs/migration/coordinator/LIMIT_CHANGES.md` (rows 2026-12-01 18:00, 2026-12-02 04:30 / 10:15, 2026-12-03 12:15)
- `docs/migration/g2-input-pad/SUMMARY.md` (section 4, window table); sudel_buecher
  `sudelbuecher/logs/migration/g2-input-pad/vcm108scan_v4.txt`, `range_vcmlaw/`
- `docs/migration/g2-output-pad/SUMMARY.md`; `macros/gf180mcu_IOPadDiff2Single/verification/sim/results/drive.csv`
- `docs/chipalooza3_as_delivered/datasheets/gf180mcu_IOPadSingle2Diff.md`, `gf180mcu_IOPadDiff2Single.md`, `DIGEST.md`
- `docs/migration/g1-test-decks/ROUNDTRIP_DELIVERED.md`; `docs/SPEC.md`; `docs/MIGRATION_ASSESSMENT_AND_PLAN.md`
- Figure: `docs/pad_diff_range/plot_pad_diff_range.py` (numbers from section 2)
