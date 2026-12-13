# Input pad: vref 0.81 / 0.83 / 0.85 V at 125 C (coordinator, 13 Dec, owner-approved)

Question: g2-slot's replica gives vref 0.787 .. 0.841 V at 125 C (with the OA reference; `macros/pad_ref_rb/verification/v6/README.md`
on `claude/g2-slot` 09c62bc3), above the verified band 0.47 .. 0.81 V by up to 31 mV. Is vref 0.85 V at 125 C inside the
verified window? Netlist v8 (`claude/g2-input-pad` 54a0d32e, floor redesign); vcm 1.12 V; **no design change**.

**Answer: yes.** At 125 C the window, gain, bandwidth and INL are the same at vref 0.81, 0.83 and 0.85 V at every supply; no run fails.
At 125 C the window is limited by the output floor (ss corner, lower output 0.45 .. 0.56 V), not by vref; the input side
(unit gates at vref + u) has margin to about vref 1.26 V (3.0 V) and 1.56 V (3.3 V) at 125 C.

| Ring | vref | Window, 2 mV (45 runs: 5 MOS x 3 R) | Window, 1 mV | Gain | -3 dB BW | CM error | Failures |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 3.0 V | 0.81 / 0.83 / 0.85 | -0.560 .. +0.595 V (all three) | -0.495 .. +0.560 V | 1.9965 .. 1.9979 | >= 1.450 MHz | -6.3 .. +5.3 mV | 0 |
| 3.3 V | 0.81 / 0.83 / 0.85 | -0.650 .. +0.660 V (all three) | -0.610 .. +0.635 V | 1.9969 .. 1.9982 | >= 1.451 MHz | -5.5 .. +5.8 mV | 0 |
| 5.0 V | 0.81 / 0.83 / 0.85 | -0.650 .. +0.660 / +0.660 / +0.655 V | -0.610 .. +0.630 V | 1.9972 .. 1.9982 | >= 1.459 MHz | -3.1 .. +8.6 mV | 0 |
| 5.5 V | 0.81 / 0.83 / 0.85 | -0.645 .. +0.655 / +0.650 / +0.650 V | -0.605 .. +0.625 V | 1.9969 .. 1.9978 | >= 1.462 MHz | -2.2 .. +10.8 mV | 0 |

(The 45 runs are 15 per vref: 5 MOS x 3 resistor corners at 125 C. Window = input-referred deviation from the small-signal
line <= 2 mV, contiguous around u = 0, worst over the corners; u = pad - vref.) Ring current <= 104.1 uA, enable time
<= 1.66 us, INL over +-0.5 V <= 1.05 mV (3.0 V) / <= 0.38 mV (3.3 .. 5.5 V). INL over the deck's +-0.35 V at 125 C, vref
0.82 .. 0.86 V (MOS ss / typical / ff, R typical; v8 scan `vrefscan_inl.py 1.12 0.10 1.60 0.02`, notes
`logs/migration/g2-input-pad/floor/v8/vrefscan_inl_vcm1p12.txt` on `sudel_buecher`): <= 0.30 mV at 3.0 V, <= 0.17 mV at 3.3 .. 5.5 V
(limit 2 mV). Pad range at vref 0.85 V: 0.29 .. 1.44 V (3.0 V), 0.20 .. 1.51 V (3.3 V).

Outputs at the window edges, 5 MOS x 125 C, resistors typical (`window_125C.txt`): limiting corner ss 125 C everywhere,
lower output 0.52 .. 0.56 V (3.0 V) and 0.45 .. 0.49 V (3.3 .. 5.5 V), upper output <= 1.77 V.

Files: `window_125C.txt` (rangecheck.py), `accept_<vdd>_vref<vref>_125C.txt` (accept.py, 15 runs each), `summary_125C.txt`
(summary.py over the JSON; JSON in the notes `logs/migration/g2-input-pad/vref125/`). Rerun from the repository root:
`bash docs/migration/g2-input-pad/vref125/run.sh` (398 s on 4 cores).
