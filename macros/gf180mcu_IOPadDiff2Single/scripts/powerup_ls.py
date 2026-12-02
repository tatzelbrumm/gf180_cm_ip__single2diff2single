#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Power sequencing of the enable level shifter (glue level_shift_5v, XM1 .. XM10, inputs from two std_inv_2 on VDD).

Question (coordinator, 2026-12-02, after l1-logic-macros e67fee0): level_shift_5v comes up HIGH when the ring rises
with its 3.3 V inputs unpowered, and stays high if VDD goes off while high. What does the output pad do then?

Cases (design netlist with the Miller caps linear, as for every transient: results/README.md), each at the MOS corners
and temperatures CORNERS below, DVDD 3.0 / 5.5 V:
  ramp       DVDD 0 -> DVDD in 1 us / 100 us, VDD = 0, en_3v3 = 0 (the slot's 3.3 V logic is off)
  ramp_kick  as ramp, with 10 fF from ls_s1n to DVSS holding s1n back, i.e. pushing the latch towards the state that
             means ENABLED since the polarity swap: how robust the power-up state is against an asymmetry
  vddoff     DVDD constant, VDD 3.3 V and en_3v3 = VDD, pad enabled; VDD (and with it en_3v3) falls to 0 in 1 us at 20 us
  dis        DVDD constant, VDD 3.3 V, en_3v3 = 0: the normal disabled state
  vddback0   as vddoff, then VDD back at 60 us (1 us edge) with en_3v3 = 0: does the shifter return to disabled?
  vddback1   the same with en_3v3 back high with VDD: enabled again? (end values at 100 us, peaks from 62 us)
Since 2026-12-02 the design has the shifter's inputs swapped (its output is en_b; XIEP / XIEN make en_hv). Trial
variant (LS_VARIANT=keep, a temporary netlist copy, not the design): a weak pull-up on ls_s1n (pfet 0.5 / 50 um, gate
DVSS), which also turns the pad off on a VDD loss (held: the keeper goes to the owner of level_shift_5v).
Results before the swap (and its trials): powerup_ls_before_swap*.csv, POWERUP_LS.md.
Slot side: the slot's own OA reference on DVDD feeds iref (vdd_5v0 = the ring); vref = vinp = vinn = 1.12 V held
(live inputs: the worst case, an enabled amplifier then drives the pad). Load: 1 kOhm || 100 pF from the pad to 0 V.
Output: verification/sim/results/powerup_ls.csv (values at the end of each run; peaks over the run, for vddoff from 10 us
(after the uic start-up)).
Run: python3 powerup_ls.py; PEX=<extracted .spice> python3 powerup_ls.py (powerup_ls_pex.csv); KICK_SWEEP=1 python3 powerup_ls.py (powerup_ls_kick.csv); LS_VARIANT=keep python3 powerup_ls.py (trial, powerup_ls_keep.csv)
"""
import os, re, csv, subprocess, tempfile
import d2s_sim as S

OUT = os.path.join(S.MAC, 'verification', 'sim', 'results', 'powerup_ls%s.csv' % ('_' + os.environ['LS_VARIANT'] if os.environ.get('LS_VARIANT') else ''))
CM = {'XCMA': 0.853, 'XCMB': 0.770}   # linc values (make_model_linc.py)


def linc_top(d):
    t = open(os.path.join(S.SRC, 'gf180mcu_IOPadDiff2Single.spice')).read()
    for inst, val in CM.items():
        t = re.sub(rf"^{inst} (\S+) (\S+) cap_nmos_06v0_b[^\n]*$", f"C{inst[1:]} \\1 \\2 {val}p", t, flags=re.M)
    if os.environ.get('LS_VARIANT') == 'keep':
        # TRIAL ONLY: a weak always-on pull-up on ls_s1n (long PMOS, gate DVSS): with both inputs low (VDD off) the
        # latch falls to s1n high = disabled; while enabled, XM1 (gate ls_inp) holds s1n low against it
        t = t.replace('XM9 ls_s1n ls_net1 DVDD DVDD', 'XKP ls_s1n DVSS DVDD DVDD pfet_06v0 w=0.5u l=50u nf=1\nXM9 ls_s1n ls_net1 DVDD DVDD')
    f = os.path.join(d, 'top_linc.spice')
    open(f, 'w').write(t)
    return f


CORNERS = [('typical', 27), ('ss', -40), ('ss', 125), ('ff', -40), ('ff', 125)]


def deck(case, vring, tr, top, mos='typical', temp=27):
    inc = '\n'.join(f".include {os.path.join(S.SRC, f)}" for f in S.DUT_FILES[:-1]) + f"\n.include {top}\n"
    if case == 'dis':
        src = f"VDVDD DVDD 0 {vring}\nVVDD VDD 0 3.3\nVEN en 0 0\n"
        tstop, tmax, tfrom = 40e-6, 50e-9, 10e-6
    elif case in ('vddback0', 'vddback1'):
        # enabled, VDD (and en_3v3) off at 20 us, VDD back at 60 us with en_3v3 = 0 (vddback0) or = VDD (vddback1)
        en = "pwl(0 3.3 20u 3.3 21u 0)" if case == 'vddback0' else "pwl(0 3.3 20u 3.3 21u 0 60u 0 61u 3.3)"
        src = f"VDVDD DVDD 0 {vring}\nVVDD VDD 0 pwl(0 3.3 20u 3.3 21u 0 60u 0 61u 3.3)\nVEN en 0 {en}\n"
        tstop, tmax, tfrom = 100e-6, 50e-9, 62e-6   # peaks after VDD is back
    elif case == 'vddoff':
        src = (f"VDVDD DVDD 0 {vring}\nVVDD VDD 0 pwl(0 3.3 20u 3.3 21u 0)\nBEN en 0 v = v(VDD)\n")
        tstop, tmax = 60e-6, 50e-9
        tfrom = 10e-6   # peaks after the start-up at t = 0 (uic), i.e. around the VDD edge at 20 us
    else:
        src = f"VDVDD DVDD 0 pwl(0 0 {tr} {vring})\nVVDD VDD 0 0\nVEN en 0 0\n"
        tstop, tmax = tr + 40e-6, max(tr / 200, 20e-9)
        tfrom = 0
    kick = "CKICK X1.ls_s1n 0 10f\n" if case == 'ramp_kick' else ""
    return f"""* power-up of the enable level shifter: {case} {vring} V {tr}
{S.models(mos)}
{inc}
.temp {temp}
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


def kick_sweep():
    """ramp_kick with 0.5 .. 5 fF: where the power-up state flips (powerup_ls_kick.csv)."""
    d0 = tempfile.mkdtemp(prefix='pu_', dir=S.RUNROOT if os.path.isdir(S.RUNROOT) else None)
    top = linc_top(d0)
    rows = []
    for kf in (0.5, 1, 2, 5):
        for (m, t) in CORNERS:
            for v in (3.0, 5.5):
                for tr in (1e-6, 100e-6):
                    dk = deck('ramp_kick', v, tr, top, m, t).replace('CKICK X1.ls_s1n 0 10f', f'CKICK X1.ls_s1n 0 {kf}f')
                    d, out = S.run(dk, 'pu_k')
                    try:
                        e = float(open(os.path.join(d, 'res.txt')).read().split()[0])
                    except Exception:
                        e = float('nan')
                    rows.append(dict(kick_fF=kf, mos=m, temp=t, dvdd=v, ramp_us=round(tr * 1e6, 3), enhv_end=e,
                                     pad='ON' if e > v / 2 else 'off'))
    f = OUT.replace('.csv', '_kick.csv')
    with open(f, 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    for kf in (0.5, 1, 2, 5):
        print(kf, 'fF: ON in', sum(1 for r in rows if r['kick_fF'] == kf and r['pad'] == 'ON'), '/ 20')
    print('wrote', f)


def pex_ramp(pex):
    """The ramp cases on l2-output-pad's extracted netlist (flat, Magic; DVSS = VSS; Miller caps made linear as above).
    That layout predates the polarity swap, but with VDD off both shifter inputs are low, so the power-up state of the
    cross-coupled pair (ls_s1n high or low) is the same in both polarities: ls_s1n high = disabled since the swap
    (enabled in the extracted, old polarity). Runs 2 ms (the undriven node drifts by leakage). Writes
    powerup_ls_pex.csv (with LS_VARIANT=keep: the held keeper added, powerup_ls_pex_keep.csv)."""
    d0 = tempfile.mkdtemp(prefix='pu_pex_', dir=S.RUNROOT if os.path.isdir(S.RUNROOT) else None)
    t = open(pex).read()
    name = re.search(r"^\.subckt\s+(\S+)", t, re.M).group(1)
    ports = re.search(r"^\.subckt\s+\S+(.*?)\n(?!\+)", t, re.M | re.S).group(1).replace("\n+", " ").split()
    t = re.sub(r"(^\.(subckt|ends)\s+)%s\b" % name, r"\1pex_top", t, flags=re.M)
    caps = iter(CM.values())
    t = re.sub(r"^(X\S+) (\S+) (\S+) cap_nmos_06v0_b[^\n]*$", lambda m: f"CMILL_{m.group(1)[1:]} {m.group(2)} {m.group(3)} {next(caps)}p", t, flags=re.M)
    if os.environ.get('LS_VARIANT') == 'keep':
        # TRIAL ONLY: the held keeper (weak pull-up on ls_s1n) added to the extracted netlist (DVSS = VSS there)
        t, k = re.subn(r"^\.ends\b.*$", "XKP ls_s1n VSS DVDD DVDD pfet_06v0 w=0.5u l=50u nf=1\n.ends pex_top", t, count=1, flags=re.M)
        assert k == 1, 'no .ends in the extracted netlist'
    conn = " ".join({"PAD": "pad"}.get(p, p) for p in ports)
    top = os.path.join(d0, 'pex_linc.spice')
    open(top, 'w').write(t + f"\n.subckt gf180mcu_IOPadDiff2Single DVDD DVSS VDD VSS pad vinp vinn vref iref en_3v3 en_3v3_b\n"
                         f"Xe {conn} pex_top\n.ends gf180mcu_IOPadDiff2Single\n")
    rows = []
    for (m, tt) in CORNERS:
        for v in (3.0, 5.5):
            for tr in (1e-6, 100e-6):
                dk = deck('ramp', v, tr, top, m, tt)
                dk = re.sub(r"^\.include %s/.*$" % re.escape(S.SRC), "", dk, flags=re.M)   # the flat PEX needs no source cells
                dk = re.sub(r"^\.include .*std_inv_2_magic\.spice$", "", dk, flags=re.M)
                dk = dk.replace('X1.', 'X1.Xe.')
                # 2 ms: with VDD off the latch node is set by leakage and drifts for about 1 ms (POWERUP_LS.md)
                T = tr + 2e-3
                dk = re.sub(r"^tran .*$", f"tran 1e-6 {T} 0 1e-6 uic", dk, flags=re.M)
                dk = re.sub(r"at=[0-9.e+-]+", f"at={0.999 * T}", dk)
                dk = dk.replace('echo $&enhv_end', f'meas tran s1n_end find v(X1.Xe.ls_s1n) at={0.999 * T}\n'
                                f'meas tran s1n_40u find v(X1.Xe.ls_s1n) at={tr + 40e-6}\n'
                                f'meas tran out_40u find v(X1.Xe.en_hv) at={tr + 40e-6}\n'
                                'echo $&s1n_end $&s1n_40u $&out_40u > s1n.txt\necho $&enhv_end')
                d, out = S.run(dk, 'pu_pex')
                try:
                    s1, s40, o40 = (float(x) for x in open(os.path.join(d, 's1n.txt')).read().split()[:3])
                    vals = open(os.path.join(d, 'res.txt')).read().split()
                    out_end = float(vals[0])   # X1.Xe.en_hv = the shifter's output in the extracted (old) wiring
                    rows.append(dict(mos=m, temp=tt, dvdd=v, ramp_us=round(tr * 1e6, 3), ls_s1n_40us=s40, out_40us=o40,
                                     ls_s1n_end=s1, out_end=out_end,
                                     after_swap='disabled' if out_end > v / 2 else 'ENABLED', error=''))
                except Exception:
                    rows.append(dict(mos=m, temp=tt, dvdd=v, ramp_us=round(tr * 1e6, 3), error=out[-300:].replace('\n', ' ')))
                print(rows[-1])
    f = OUT.replace('.csv', '_pex.csv') if 'keep' not in OUT else OUT.replace('_keep.csv', '_pex_keep.csv')
    with open(f, 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=['mos', 'temp', 'dvdd', 'ramp_us', 'ls_s1n_40us', 'out_40us', 'ls_s1n_end', 'out_end', 'after_swap', 'error'])
        w.writeheader()
        w.writerows(rows)
    print('wrote', f)


def main():
    if os.environ.get('PEX'):
        return pex_ramp(os.environ['PEX'])
    if os.environ.get('KICK_SWEEP'):
        return kick_sweep()
    rows = []
    d0 = tempfile.mkdtemp(prefix='pu_', dir=S.RUNROOT if os.path.isdir(S.RUNROOT) else None)
    top = linc_top(d0)
    cases = [(c, v, tr, m, t) for (m, t) in CORNERS for c in ('ramp', 'ramp_kick') for v in (3.0, 5.5) for tr in (1e-6, 100e-6)]
    cases += [(c, v, 1e-6, m, t) for (m, t) in CORNERS for c in ('vddoff', 'dis', 'vddback0', 'vddback1') for v in (3.0, 5.5)]
    keys = ['enhv_end', 'enhvd_end', 'enbd_end', 'pad_end', 'ipad_end', 'iring_end', 'pad_max', 'ipad_max', 'iring_max', 'enhv_max']
    for c, v, tr, m, t in cases:
        d, out = S.run(deck(c, v, tr, top, m, t), f'pu_{c}')
        r = dict(case=c, mos=m, temp=t, dvdd=v, ramp_us=round(tr * 1e6, 3))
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
        w = csv.DictWriter(f, fieldnames=['case', 'mos', 'temp', 'dvdd', 'ramp_us'] + keys + ['class_ab', 'error'])
        w.writeheader()
        w.writerows(rows)
    print('wrote', OUT)


if __name__ == '__main__':
    main()
