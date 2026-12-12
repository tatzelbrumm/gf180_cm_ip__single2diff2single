# Output impedance at 1 kHz on d2s_sys: the pass switch XPS (option (c))

g1-test-decks 9a1f520c ran the deck on d2s_sys with XPS 8u / 0.7u: ac "Output impedance at 1 kHz, closed loop" 10.305 Ohm
(limit 10 Ohm) at ff MOS / ss R / 125 C / 3.0 V (run_131), unsplit 9.313 Ohm. Bench: the deck's own ac_params bench
(templates/src: head_model.inc + head_d2s.inc + tb_ac.tb, CACE conditions substituted) through `scripts/sim_zout_split.py`;
it reproduces both numbers exactly (XPS 8u row below: 10.305, as committed in 1ec72d79's parent).

## run_131's corner, variants of the pad part

Made by `python3 scripts/sim_zout_split.py run131 unsplit split xps_r1 no_xpdh xps_w16 ... xps_w64` (the netlist now has
XPS 40u nf 5, so `split` = that; the XPS 8u row was: Zout 1 kHz 10.305 Ohm, Zout 1 MHz 181.5, CMRR 83.1 dB, PSRR 68.9 dB,
f3dB 1.599 MHz, PM_eq 76.96 deg). xps_r1 = XPS replaced by 1 Ohm; no_xpdh = XPDH1 / XPDH2 removed (with XPS 40u here; with
XPS 8u it gave 10.305, i.e. no effect).

| variant | Zout 1 kHz (Ohm) | Zout 1 MHz (Ohm) | CMRR 1 kHz (dB) | PSRR 1 kHz (dB) | f3dB (MHz) | PM_eq (deg) |
| --- | --- | --- | --- | --- | --- | --- |
| unsplit | 9.313 | 178.7 | 88.9 | 69.8 | 1.611 | 76.92 |
| d2s_sys (now: XPS 40u nf 5) | 9.493 | 185.5 | 87.6 | 69.5 | 1.596 | 76.79 |
| xps_r1 | 9.314 | 178.7 | 88.9 | 69.8 | 1.611 | 76.92 |
| no_xpdh | 9.493 | 185.5 | 87.6 | 69.5 | 1.596 | 76.79 |
| xps_w16 | 9.778 | 182.0 | 85.8 | 70.0 | 1.601 | 76.89 |
| xps_w24 | 9.617 | 183.1 | 86.8 | 69.8 | 1.600 | 76.85 |
| xps_w32 | 9.539 | 184.3 | 87.3 | 69.7 | 1.598 | 76.82 |
| xps_w36 | 9.513 | 184.9 | 87.5 | 69.6 | 1.597 | 76.81 |
| xps_w40 | 9.493 | 185.5 | 87.6 | 69.5 | 1.596 | 76.79 |
| xps_w40n5 | 9.493 | 185.5 | 87.6 | 69.5 | 1.596 | 76.79 |
| xps_w48 | 9.462 | 186.7 | 87.8 | 69.3 | 1.593 | 76.77 |
| xps_w64 | 9.425 | 189.3 | 88.1 | 69.1 | 1.588 | 76.72 |

## All 180 ac_params conditions (4 supplies x 5 MOS x 3 R x 3 temperatures)

Made by `scripts/sim_zout_split.py` sweeps (variants unsplit, split at 8u, xps_w40, xps_w48, xps_w40n5).

| variant | Zout_1k max (Ohm) | at | worst Zout_1k - unsplit at the same corner | at | conditions > 10 Ohm | CMRR_1k min (dB) | Zout_1M max (Ohm) | PM_eq min (deg) | f3dB min (MHz) | Peak max (dB) | PSRR_1k min (dB) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| unsplit (reference) | 9.419 | ff / ss R / 125 C / 5.5 V | — | — | 0 | 88.9 | 201.8 | 70.60 | 1.503 | 0.000 | 65.8 |
| XPS 8u (as in 9a1f520c) | 10.305 | ff / ss R / 125 C / 3.0 V | +0.991 (10.305 vs 9.313) | ff / ss R / 125 C / 3.0 V | 1 | 83.1 | 203.8 | 70.53 | 1.502 | 0.000 | 65.3 |
| XPS 40u, nf 1 | 9.514 | ff / ss R / 125 C / 5.5 V | +0.179 (9.493 vs 9.313) | ff / ss R / 125 C / 3.0 V | 0 | 87.6 | 209.4 | 70.47 | 1.494 | 0.000 | 65.5 |
| XPS 40u, nf 5 (5 x 8u, now in the netlist) | 9.514 | ff / ss R / 125 C / 5.5 V | +0.180 (9.493 vs 9.313) | ff / ss R / 125 C / 3.0 V | 0 | 87.6 | 209.3 | 70.48 | 1.494 | 0.000 | 65.5 |
| XPS 48u, nf 1 | 9.498 | ff / ss R / 125 C / 5.5 V | +0.149 (9.462 vs 9.313) | ff / ss R / 125 C / 3.0 V | 0 | 87.8 | 210.9 | 70.46 | 1.492 | 0.000 | 65.5 |

Limits of the deck: Zout_1k 10 Ohm, Zout_1M 300 Ohm, CMRR_1k 70 dB (unchanged). nf 1 and nf 5 differ by at most 0.0005 Ohm over the 180 conditions (the instance carries no ad / as).

With XPS 40u nf 5 on this netlist: `scripts/sim_split.py` (split_gabs.md: dead-slot rows identical to XPS 8u; enabled T0 / fc / PM
within 0.3 dB / 0.01 MHz / 0.2 deg) and `scripts/sim_enable_split.py` (enable_split.md).
