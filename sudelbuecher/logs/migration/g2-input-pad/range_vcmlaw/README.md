# Input window with g2-slot's vcm law (2026-12-03, coordinator / owner question)

Simulation only (no sheet change). `rangecheck.py` (this folder), run from the macro's `scripts/sim`; result
`rangecheck.txt` (88 s on 4 cores). Unsplit netlist (= `s2d_sys` flattened, `scripts/check_split.py`). Window:
input-referred deviation from the small-signal line <= 2 mV, contiguous around u = pad - vref; worst case over
5 MOS corners (resistor corner tied) x -40 / 27 / 125 C; ideal iref 5 uA. vcm law (g2-slot): vcm = 0.35 + 0.25 vdd,
spread at 5.0 / 5.5 V.

| vdd | vcm | vref | window u (worst) | pad range | limit |
| --- | --- | --- | --- | --- | --- |
| 3.0 | 1.10 | 0.47 / 0.65 / 0.81 | -0.39 / -0.40 / -0.40 .. +0.43 | 0.08 .. 0.90 (vref 0.47) | output floor (ss 125 C) both edges |
| 3.3 | 1.175 | 0.47 / 0.65 / 0.81 | -0.42 / -0.48 / -0.48 .. +0.51 / +0.51 / +0.50 | 0.05 .. 0.98 (vref 0.47) | output floor; at vref 0.47 the pad's 0.05 V |
| 5.0 | 1.52 / 1.60 / 1.70 | 0.47 | -0.42 .. +0.66 / +0.65 / +0.64 | 0.05 .. 1.13 | low end: pad >= 0.05 V (input side) |
| 5.0 | 1.52 / 1.60 / 1.70 | 0.65 | -0.60 .. +0.72 / +0.70 / +0.68 | 0.05 .. 1.37 | low end: pad >= 0.05 V |
| 5.0 | 1.52 / 1.60 / 1.70 | 0.758 | -0.71 / -0.71 / -0.72 .. +0.76 / +0.73 / +0.71 | 0.04 .. 1.52 / 1.49 / 1.47 | low: pad 0.04 V; high: output floor (vcm <= 1.6) or input (1.7) |
| 5.0 | 1.52 / 1.60 / 1.70 | 0.80 | -0.75 / -0.76 / -0.75 .. +0.78 / +0.74 / +0.72 | 0.04 .. 1.58 / 1.54 / 1.52 | as above |
| 5.0 | 1.52 / 1.60 / 1.70 | 1.00 | -0.77 / -0.76 / -0.75 .. +0.84 / +0.84 / +0.78 | 0.23 .. 1.84 / 1.84 / 1.78 | output floor (vcm <= 1.6), input (1.7) |
| 5.5 | 1.64 / 1.725 / 1.82 | 0.80 | -0.76 / -0.75 / -0.74 .. +0.76 / +0.74 / +0.72 | 0.04 .. 1.56 / 1.54 / 1.52 | output floor (1.64), input (1.725, 1.82) |
| 5.5 | 1.64 / 1.725 / 1.82 | 1.00 | -0.76 / -0.75 / -0.74 .. +0.85 / +0.80 / +0.77 | 0.24 .. 1.85 / 1.80 / 1.77 | output floor (1.64), input (above) |

"Limit": an edge counts as output-limited if an output is within 0.15 V of the floor (0.75 V) or ceiling
(vdd - 1.55 V) at the limiting corner, else input-limited (inferred attribution, not a device-level analysis).
The pad's lowest usable voltage is 0.04 .. 0.05 V at every supply and vref (sf / ff, 125 C).
