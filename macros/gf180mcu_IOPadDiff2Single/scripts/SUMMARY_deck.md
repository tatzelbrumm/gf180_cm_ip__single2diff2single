Combined CACE summary: `macros/gf180mcu_IOPadDiff2Single/verification/acceptance/results/design/summary.md`
(written by `verification/acceptance/combine_summary.py` from the deck parts; folders and their use in
`verification/acceptance/results/README.md`). **114 rows, 1 Fail (mm Vos_out, below), 0 Error**, rerun after merging migration (shared templates of g1-test-decks: iref compliance clamp,
faults 2 / 3 through 1 kOhm, default abstol / gmin). vref = vicm = vterm 1.12 V at 3.x V, except drive_3v3 at 1.65 V and
drive_5v0 at 2.5 V. Rows changed against the run before the merge: `results/README.md`.

How to read it:
- The deck probes ONE output finger; the conditions probe_kp = 10 / probe_kn = 6 scale IqP / IqN / Imin to the whole
  output stage (deck change, open problem 11).
- Transient groups (tran, thd, enable) run on the model `linc`: the design with CMA / CMB as linear 0.853 / 0.770 pF,
  because ngspice 47 stalls on cap_nmos_06v0_b in transients (open problem 10). DC, AC, noise, drive, pd, fault and
  tracking run on the design with the MOS caps.
- Several deck templates were changed in this pad's copy to remove spurious operating points and solver stalls (open
  problem 11). No limit was changed.

| group (folder) | result, worst case over the group's corners |
|---|---|
| dc_3v3 / 3v0 / 5v0 (design_p1b) | gain >= 0.4952, offset <= 1.78 mV, INL <= 2.56 mV (7.48 mV at 3.0 V, report), IqP / IqN 191 .. 251 uA, floor >= 75 uA, ring <= 311 uA (353 uA at 5 V) |
| dc_iref, range (design_p1b) | IqP 140 .. 314 uA over iref (120 .. 350); vref sweep: report |
| mm (design_p1b) | **offset -13.0 .. 21.3 mV: FAIL** (+-20 mV), 30 samples, mean -0.4 mV, sigma 8.6 mV; gain 0.4996 .. 0.5005, IqP 182 .. 229 uA. With the level shifter's devices added, every sample draws different mismatch numbers; the spread itself is the circuit's (sigma 8.2 mV, 120 runs, `verification/sim/results/mc.csv`, extremes -21.1 / +24.2 mV), so +-20 mV at about 2.4 sigma is decided by the draw |
| ac, ac_load (design_p1) | BW >= 1.50 MHz, PM >= 70.5 deg (>= 41.9 deg at 10 .. 300 pF, stated), peaking <= 2.9 dB, PSRR >= 65.8 dB at 1 kHz / >= 29.3 dB at 100 kHz, CMRR >= 88.9 dB, Zout <= 9.4 / 203 Ohm |
| ac_1nF (design_p1) | report: BW 1.38 .. 1.66 MHz, peaking 3.6 .. 6.6 dB, PM 27 .. 39 deg |
| tran, thd (linc_p2l) | SR >= 1.73 V/us, overshoot <= 9.9 %, settling <= 0.78 us, THD <= -69.4 dB |
| noise (design_p2) | 672 nV/rtHz at 1 kHz, 150 at 100 kHz, 234 uV integrated |
| drive_3v3 (design_p2c) | at vref = vterm 1.65 V: 0.654 .. 0.783 V (limit 0.9 V) to 3.23 .. 3.28 V into 1 kOhm; short circuit >= 25.0 mA source / >= 27.7 mA sink. The low end is set by the input pairs (vinn near DVDD at vd = -vdbig), not the output stage [inferred] |
| drive_5v0 (design_p2c) | high >= 4.93 V; low 1.28 .. 1.35 V against the PROPOSED 1.364 V (15 mV margin; the low end is not set by the output stage, which sinks >= 57.9 mA shorted; cause not investigated); short circuit >= 60.7 / 57.9 mA |
| pd (design_p2d) | ring off <= 2.9 / 3.9 nA, VDD 3 pA, pad leakage -1.3 .. 19.5 nA |
| enable (linc_dly) | t_on 1.04 .. 1.40 us, glitch -255 .. +150 mV (+-400), ring at the end 285 .. 353 uA |
| fault (design_p3b) | report, 48 / 48 runs (`results/design_p3b/parameters/fault_params.md`): faults 0 / 1 (pad 0.5 V beyond a rail, ring on) -138 .. +120 mA; faults 2 / 3 (ring off / floating, pad driven through 1 kOhm) at most 4.9 mA |
| track_* (design_p3, design_p4) | ideal 5 uA and slot reference: gain >= 0.4947, BW >= 1.43 MHz, PM >= 70.5 deg, swing 1.06 .. 2.52 V; slot reference I_Q 139 .. 343 uA, ring 212 .. 479 uA |

PSRR definitions differ: the deck reports -20 log |v(pad) / v(DVDD)| (`templates/src/tb_ac.tb`); `psrr.csv` divides by
the signal gain 0.5 as well (`scripts/accept.py` f_psrr), which is 6.02 dB less. The 24.7 dB of psrr.csv at 100 kHz
is 30.7 dB in the deck's definition, consistent with the deck's 29.3 .. 33.0 dB (different corners and vref).

The slot-reference stand-in of the deck spreads iref 3.88 .. 6.70 uA; with the OA reference of the slot itself
(`verification/sim/results/track_oa.csv`) I_Q stays 160 .. 278 uA and the ring 241 .. 397 uA (acceptance item 4).
