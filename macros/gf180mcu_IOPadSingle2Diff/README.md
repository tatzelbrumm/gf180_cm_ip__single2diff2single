# gf180mcu_IOPadSingle2Diff: single-ended pad in, differential out (gf180mcuD, 6 V devices)

`outp - outn = 2 (pad - vref)`, `(outp + outn) / 2 = vcm`. Port of the IHP input pad `sg13cmos5l_IOPadSingle2Diff`
(`tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single`, branch `claude/c4-replica-bias`): same topology, sizes re-derived
for `pfet_06v0` / `nfet_06v0`. Session `g2-input-pad` of the gf180mcuD migration, 2026-12-01. Results, open problems
and rerun commands: `docs/migration/g2-input-pad/SUMMARY.md`; device table for the layout: `DEVICES.md` beside it.

The October 2026 content of this folder (CDM front end with 3.3 V devices, `InputEnable`, CACE input-range deck) is
superseded. The CACE files in `verification/cace/` and the old testbench sheet still describe that front end.

## Structure

| Instance | Cell (file in `netlist/source/`) | Function |
| --- | --- | --- |
| `Xp` | `s2d_pad_in` (`s2d_pad_in.spice`) | the gutted pad `gf180_cm_io__asig_in` of session g1-pad-devices (vendored, `gf180_cm_io__asig_in.spice`): output transistors as clamps, four `ppolyf_u` resistors and diodes to the protected node `ana`; clamp gates tied off through 5.3 kOhm `ppolyf_u_1k_6p0` (RN to DVSS, RP to DVDD) |
| `Xe` | `s2d_en` (`s2d_pd.spice`) | fail-safe enable: complement `en_b` made on the ring (ratioed inverter), keeper pull-down on `en_3v3`; off whenever `en_3v3` is low |
| `Xt` | `s2d_bias_tree` (`s2d_pd.spice`) | `iref` (5 uA, sourced into the pad) -> NMOS diode NI -> bias lines `vbp vbn vbpc vbnc`; `iref` cut and `ni` grounded while disabled |
| `Xa` | `s2d_mpdda_pd` (`s2d_pd.spice`, `s2d_mpdda.spice`, `s2d_units.spice`) | matched-pair DDA from six `unit_r2` (A1 = A2 on `ana`, `vref`; F1, F2 feedback; M1, M2 CMFB), folded cascode, CMFB diode, 0.49 pF MOS load caps; outputs tied to `vcm` while disabled |
| `Rsub` | 1 Ohm | DVSS - VSS through the substrate (stand-in, as IHP) |

`unit_r2` (`s2d_units.spice`) is the cell shared with the output pad and the replica bias: split tails `pfet_06v0`
20u/6u nf 2, 150 kOhm of `ppolyf_u_1k_6p0` (4 x 1u x 36.3u) between the sources, inputs `pfet_06v0` 20u/1u nf 2 with
bulk = source.

## Ports

| Port | | |
| --- | --- | --- |
| DVDD, DVSS | ring | 3.0 to 5.5 V; everything runs on it |
| VDD, VSS | ring | the pad library's core rails; VDD not connected inside, VSS joins DVSS through the substrate |
| pad | inout | bond pad; the amplifier sees `ana` behind the pad's resistors |
| outp, outn | out | differential output, common mode `vcm` |
| vcm, vref | in | gate-only inputs from the slot's replica bias |
| iref | in | 5 uA sourced into the pad (0 A when the slot is off) |
| en_3v3 | in | 3.3 V logic, active high; low (or unpowered slot) = off |
| en_3v3_b | in | kept in the pin list; **not used inside** (cannot carry the off state when the slot is unpowered) |

## Files

- `netlist/source/*.spice`: the design (source of truth).
- `schematic/xschem/`: sheets and symbols drawn from the netlists (see SUMMARY.md for their check status).
- `scripts/sim/`: Python + ngspice simulation scripts; `run_all.sh <folder>` reruns everything SUMMARY.md cites.

## Running

```
pip install --break-system-packages docopt-ng; export USER=root
cd macros/gf180mcu_IOPadSingle2Diff/scripts/sim
python3 dc.py 3.3            # DC transfer at typical: gain, offset, INL, CM error, ring current, window
python3 loop.py 3.3          # differential and common-mode loop gain / phase margin, 0.5 pF per output
python3 perf.py              # bandwidth, noise, off current (disabled, slot off), enable time
./run_all.sh /tmp/s2d_out    # everything (about 20 minutes on 4 cores)
```
