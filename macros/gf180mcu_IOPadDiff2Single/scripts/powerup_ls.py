#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Power sequencing of the enable level shifter (glue level_shift_5v, XM1 .. XM10, inputs from two std_inv_2 on VDD).

Question (coordinator, 2026-12-02, after l1-logic-macros e67fee0): level_shift_5v comes up HIGH when the ring rises
with its 3.3 V inputs unpowered, and stays high if VDD goes off while high. What does the output pad do then?

Cases (tt, 27 C, design netlist with the Miller caps linear, as for every transient: results/README.md):
  ramp     DVDD 0 -> 3.3 / 5.0 V in 1 us / 100 us, VDD = 0, en_3v3 = 0 (the slot's 3.3 V logic is off)
  ramp_hi  as ramp, with a 10 fF kick from DVDD to ls_s1n so that the shifter comes up HIGH (the l1 finding), to see
           what the pad does in that state whatever this netlist's own power-up does
  vddoff   DVDD constant, VDD 3.3 V and en_3v3 = VDD, pad enabled; VDD (and with it en_3v3) falls to 0 in 1 us at 20 us
  dis      DVDD constant, VDD 3.3 V, en_3v3 = 0: the normal disabled state (check that a variant still disables)
Trial variants (LS_VARIANT, temporary netlist copies, not the design): swap = shifter inputs swapped so that its
output is en_b (XIEP / XIEN then make en_hv); swapkeep = swap plus a weak pull-up (pfet 0.5 / 50 um, gate DVSS) on
ls_s1n.
Slot side: the slot's own OA reference on DVDD feeds iref (vdd_5v0 = the ring); vref = vinp = vinn = 1.12 V held
(live inputs: the worst case, an enabled amplifier then drives the pad). Load: 1 kOhm || 100 pF from the pad to 0 V.
Output: verification/sim/results/powerup_ls.csv (values at the end of each run; peaks over the run, for vddoff from 10 us
(after the uic start-up)).
Run: python3 powerup_ls.py; LS_VARIANT=swap python3 powerup_ls.py (trial: shifter polarity swapped, powerup_ls_swap.csv)
"""
import os, re, csv, subprocess, tempfile
import d2s_sim as S

OUT = os.path.join(S.MAC, 'verification', 'sim', 'results', 'powerup_ls%s.csv' % ('_' + os.environ['LS_VARIANT'] if os.environ.get('LS_VARIANT') else ''))
CM = {'XCMA': 0.853, 'XCMB': 0.770}   # linc values (make_model_linc.py)


def linc_top(d):
    t = open(os.path.join(S.SRC, 'gf180mcu_IOPadDiff2Single.spice')).read()
    for inst, val in CM.items():
        t = re.sub(rf"^{inst} (\S+) (\S+) cap_nmos_06v0_b[^\n]*$", f"C{inst[1:]} \\1 \\2 {val}p", t, flags=re.M)
    if os.environ.get('LS_VARIANT') in ('swap', 'swapkeep'):
        # TRIAL ONLY (not the design): shifter inputs swapped, so its output is en_b; XIEP / XIEN make en_hv from it
        t = t.replace('XM8 ls_net1 ls_inp ', 'XM8 ls_net1 ls_inn ').replace('XM1 ls_s1n ls_inn ', 'XM1 ls_s1n ls_inp ')
        t = t.replace('XM2 en_hv ls_s2n', 'XM2 en_b ls_s2n').replace('XM5 en_hv ls_s2n', 'XM5 en_b ls_s2n')
        t = t.replace('XIEP en_b en_hv ', 'XIEP en_hv en_b ').replace('XIEN en_b en_hv ', 'XIEN en_hv en_b ')
    if os.environ.get('LS_VARIANT') == 'swapkeep':
        # TRIAL ONLY: plus a weak always-on pull-up on ls_s1n (long PMOS, gate DVSS): with both inputs low (VDD off)
        # the latch falls to s1n high = disabled; while enabled, XM1 (gate ls_inp) holds s1n low against it
        t = t.replace('XM9 ls_s1n ls_net1 DVDD DVDD', 'XKP ls_s1n DVSS DVDD DVDD pfet_06v0 w=0.5u l=50u nf=1\nXM9 ls_s1n ls_net1 DVDD DVDD')
    if os.environ.get('LS_VARIANT') == 'keepn':
        # TRIAL ONLY: original polarity plus a weak always-on pull-down on ls_s1n (long NMOS, gate DVDD): with both
        # inputs low the latch falls to s1n low = disabled; while enabled, XM9 holds s1n high against it
        t = t.replace('XM9 ls_s1n ls_net1 DVDD DVDD', 'XKN ls_s1n DVDD DVSS DVSS nfet_06v0 w=0.5u l=50u nf=1\nXM9 ls_s1n ls_net1 DVDD DVDD')
    f = os.path.join(d, 'top_linc.spice')
    open(f, 'w').write(t)
    return f


def deck(case, vring, tr, top):
    inc = '\n'.join(f".include {os.path.join(S.SRC, f)}" for f in S.DUT_FILES[:-1]) + f"\n.include {top}\n"
    if case == 'dis':
        src = f"VDVDD DVDD 0 {vring}\nVVDD VDD 0 3.3\nVEN en 0 0\n"
        tstop, tmax, tfrom = 40e-6, 50e-9, 10e-6
    elif case == 'vddoff':
        src = (f"VDVDD DVDD 0 {vring}\nVVDD VDD 0 pwl(0 3.3 20u 3.3 21u 0)\nBEN en 0 v = v(VDD)\n")
        tstop, tmax = 60e-6, 50e-9
        tfrom = 10e-6   # peaks after the start-up at t = 0 (uic), i.e. around the VDD edge at 20 us
    else:
        src = f"VDVDD DVDD 0 pwl(0 0 {tr} {vring})\nVVDD VDD 0 0\nVEN en 0 0\n"
        tstop, tmax = tr + 40e-6, max(tr / 200, 20e-9)
        tfrom = 0
    kick = "CKICK DVDD X1.ls_s1n 10f\n" if case == 'ramp_hi' else ""
    return f"""* power-up of the enable level shifter: {case} {vring} V {tr}
{S.models()}
{inc}
.temp 27
.option gmin=1e-12 abstol=1e-12 reltol=1e-4 method=gear
{src}VENB enb 0 0
VREF vref 0 1.12
{S.iref_lines('oa')}
X1 DVDD 0 VDD 0 pad vref vref vref iref en enb gf180mcu_IOPadDiff2Single
{kick}RL pad 0 1k
CL pad 0 100p
.control
tran {tmax} {tstop} 0 {tmax} uic
let ipad = v(pad) / 1k
let iring = -i(VDVDD)
meas tran enhv_end find v(X1.en_hv) at={tstop}
meas tran enhvd_end find v(X1.en_hvd) at={tstop}
meas tran enbd_end find v(X1.en_bd) at={tstop}
meas tran pad_end find v(pad) at={tstop}
meas tran ipad_end find ipad at={tstop}
meas tran iring_end find iring at={tstop}
meas tran pad_max max v(pad) from={tfrom}
meas tran ipad_max max ipad from={tfrom}
meas tran iring_max max iring from={tfrom}
meas tran enhv_max max v(X1.en_hv)
echo $&enhv_end $&enhvd_end $&enbd_end $&pad_end $&ipad_end $&iring_end $&pad_max $&ipad_max $&iring_max $&enhv_max > res.txt
.endc
.end
"""


def main():
    rows = []
    d0 = tempfile.mkdtemp(prefix='pu_', dir=S.RUNROOT if os.path.isdir(S.RUNROOT) else None)
    top = linc_top(d0)
    cases = [(c, v, tr) for c in ('ramp', 'ramp_hi') for v in (3.3, 5.0) for tr in (1e-6, 100e-6)]
    cases += [(c, v, 1e-6) for c in ('vddoff', 'dis') for v in (3.3, 5.0)]
    keys = ['enhv_end', 'enhvd_end', 'enbd_end', 'pad_end', 'ipad_end', 'iring_end', 'pad_max', 'ipad_max', 'iring_max', 'enhv_max']
    for c, v, tr in cases:
        d, out = S.run(deck(c, v, tr, top), f'pu_{c}')
        r = dict(case=c, dvdd=v, ramp_us=round(tr * 1e6, 3))
        try:
            vals = open(os.path.join(d, 'res.txt')).read().split()
            r.update(dict(zip(keys, (float(x) for x in vals))))
            r['class_ab'] = 'ON' if r['enhvd_end'] > v / 2 and r['enbd_end'] < v / 2 else 'off'
        except Exception as e:
            r['error'] = out[-300:].replace('\n', ' ')
        rows.append(r)
        print(r)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=['case', 'dvdd', 'ramp_us'] + keys + ['class_ab', 'error'])
        w.writeheader()
        w.writerows(rows)
    print('wrote', OUT)


if __name__ == '__main__':
    main()
