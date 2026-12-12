#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Simulation harness for gf180mcu_IOPadDiff2Single (schematic level, plain ngspice decks).

Each test writes a deck into a run folder, runs ngspice in batch mode and parses wrdata / print output.
Corners: mos in {typical, ff, ss, fs, sf}, res in {typical, ff, ss}; temperatures, supplies, vref free.
iref: 'ideal' (5 uA) or 'track' (a fixed voltage across a ppolyf_u_1k_6p0 resistor of the same corner,
5 uA at typical / 27 C: 0.75 V across 150 kOhm).
"""
import os, subprocess, re, math, json, sys, itertools, tempfile
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
MAC = os.path.dirname(HERE)
SRC = os.path.join(MAC, 'netlist', 'source')
PDKNG = '/foss/pdks/gf180mcuD/libs.tech/ngspice'
RUNROOT = os.environ.get('D2S_RUNDIR', '/home/user/work/runs')
SPICEINIT = """set ngbehavior=hsa
set ng_nomodcheck
option noinit
set num_threads=1
"""
# glue std_inv_2 (the level shifter's input inverters, Avalon standard cell, 3.3 V devices)
STDINV = os.path.join(MAC, '..', 'glue', 'std_inv_2', 'netlist', 'schematic', 'std_inv_2_magic.spice')
# the unsplit pad (netlist/source/unsplit/): today's deck DUT until the deck switches to d2s_sys; the main
# gf180mcu_IOPadDiff2Single.spice is now the split's pad part (scripts/check_split.py)
TOPFILE = 'unsplit/gf180mcu_IOPadDiff2Single.spice'
DUT_FILES = ['units.spice', 'bias_tree_pd.spice', 'd2s_mpdda_pd.spice', STDINV,
             os.path.join(MAC, '..', 'gf180_cm_io', 'netlist', 'schematic', 'gf180_cm_io__asig_out.spice'),
             TOPFILE]
PFING = ['xmp0', 'xmp1', 'xmp2', 'xmp3', 'xmp6', 'xmp7', 'xmp8', 'xmp9', 'xmp10', 'xmp11']
NFING = ['xmn0', 'xmn1', 'xmn4', 'xmn5', 'xmn6', 'xmn7']
def isum(x, fings, prefix='x1'):
    return ' + '.join('@m.%s.xpad.%s.m0[id]' % (prefix, f) for f in fings)
RESLIB = {'typical': 'res_typical', 'ff': 'res_ff', 'ss': 'res_ss'}
CAPLIB = {'typical': 'moscap_typical', 'ff': 'moscap_ff', 'ss': 'moscap_ss'}
DIOLIB = {'typical': 'diode_typical', 'ff': 'diode_ff', 'ss': 'diode_ss'}


def models(mos='typical', res='typical', mc=False):
    s = [f".include {PDKNG}/design.ngspice"]
    if mc:
        s.append(".param sw_stat_mismatch=1")
    s.append(f".lib {PDKNG}/sm141064.ngspice {mos}")
    s.append(f".lib {PDKNG}/sm141064.ngspice {RESLIB[res]}")
    s.append(f".lib {PDKNG}/sm141064.ngspice {CAPLIB[res]}")
    s.append(f".lib {PDKNG}/sm141064.ngspice {DIOLIB['typical']}")
    return '\n'.join(s)


def dut_includes():
    return '\n'.join(f".include {os.path.join(SRC, f)}" for f in DUT_FILES)


def dut_params(p):
    return ' '.join(f"{k}={v}" for k, v in (p or {}).items())


def iref_lines(mode, iref=5e-6):
    """Reference current into the pin, from the slot's 3.3 V domain (VSLOT), losing compliance within ~0.3 V of it.
    'ideal': constant 5 uA. 'track': 0.75 V across a ppolyf_u_1k_6p0 resistor of 150 kOhm (same corner and
    temperature as the pad's unit resistors), 5 uA at typical / 25 C."""
    s = "VSLOT vslot 0 3.3\n"
    if mode == 'oa':
        # the slot's real reference (g2-slot, on migration): Oguey-Aebischer core + distribution leg iout2 on DVDD
        mroot = os.path.join(MAC, '..')
        return (f".include {os.path.join(mroot, 'oa_core_pd', 'netlist', 'source', 'oa_core_pd.spice')}\n"
                f".include {os.path.join(mroot, 'bias_dist_pd', 'netlist', 'source', 'bias_dist_pd.spice')}\n"
                "EREFSUP dvddr 0 DVDD 0 1\n"
                "XOA dvddr 0 vpg_oa vpc_oa dvddr 0 oa_core_pd\n"
                "XDIST dvddr 0 vpg_oa vpc_oa dvddr dvddr io0 io1 iref ivcm 0 0 0 0 dvddr bias_dist_pd\n"
                "VIO0 io0 0 1.0\nVIO1 io1 0 1.0\nVIVCM ivcm 0 1.0")
    if mode == 'ideal':
        s += f"BREF vslot iref i = {iref} * tanh(max(v(vslot)-v(iref),0)/0.1)"
        return s
    return s + ("VRT rt 0 0.75\n"
            "XRT rt rtm 0 ppolyf_u_1k_6p0 r_width=1u r_length=145.2u\n"
            "VRTM rtm 0 0\n"
            "BREF vslot iref i = i(VRTM) * tanh(max(v(vslot)-v(iref),0)/0.1)")


def bench(vdd=3.3, vref=1.0, iref='ideal', load_r='1k', load_c='100p', en=True, p=None, vd=0.0,
          vcore=3.3, iref_mode=None):
    if iref_mode is not None:
        iref = iref_mode
    enb = 0 if en else vcore
    env = vcore if en else 0
    return f"""
VDVDD DVDD 0 {vdd}
VVDD VDD 0 {vcore}
VEN en 0 {env}
VENB enb 0 {enb}
VREF vref 0 {vref}
VD vd 0 {vd}
EINP vinp vref vd 0 0.5
EINN vinn vref vd 0 -0.5
{iref_lines(iref)}
X1 DVDD 0 VDD 0 pad vinp vinn vref iref en enb gf180mcu_IOPadDiff2Single {dut_params(p)}
"""


def run(deck, name):
    os.makedirs(RUNROOT, exist_ok=True)
    d = tempfile.mkdtemp(prefix=name + '_', dir=RUNROOT)
    with open(os.path.join(d, '.spiceinit'), 'w') as f:
        f.write(SPICEINIT)
    with open(os.path.join(d, 'deck.spice'), 'w') as f:
        f.write(deck)
    r = subprocess.run(['ngspice', '-b', 'deck.spice'], cwd=d, capture_output=True, text=True, timeout=180)
    out = r.stdout + r.stderr
    with open(os.path.join(d, 'ngspice.log'), 'w') as f:
        f.write(out)
    return d, out


def wr(d, fn):
    a = np.loadtxt(os.path.join(d, fn))
    return a


def head(mos, res, temp, mc=False, seed=None):
    s = f"* gf180mcu_IOPadDiff2Single test deck\n{models(mos, res, mc)}\n{dut_includes()}\n.temp {temp}\n"
    s += ".option gmin=1e-12 abstol=1e-13 reltol=1e-4\n"
    return s


def dc(mos='typical', res='typical', temp=27, vdd=3.3, vref=1.0, iref='ideal', p=None, vdmax=1.0,
       load_r='1k', mc=False, seed=None):
    deck = head(mos, res, temp, mc) + bench(vdd, vref, iref, p=p) + f"""
RL pad vref {load_r}
.control
{('setseed %d' % seed) if seed is not None else ''}
op
let iq_p = {isum(0, PFING)}
let iq_n = {isum(0, NFING)}
let idd = -i(VDVDD)
let irp1 = @m.x1.xpad.xmprep2_0.m0[id] + @m.x1.xpad.xmprep2_1.m0[id]
let irn1 = @m.x1.xpad.xmnrep1_0.m0[id] + @m.x1.xpad.xmnrep1_1.m0[id]
print iq_p iq_n idd irp1 irn1 > op.txt
print v(pad) v(x1.a) v(x1.b) v(x1.vabp) v(x1.vabn) v(x1.vcn2) v(x1.xd.nda) v(x1.xd.x) v(x1.xd.y) v(x1.xd.l1) v(x1.xd.l2) v(x1.vbp) v(x1.vbn) v(x1.vbpc) v(x1.vbnc) > opv.txt
dc VD {-vdmax} {vdmax} 0.02
let vo = v(pad)-v(vref)
let ip = -({isum(0, PFING)})
let in = {isum(0, NFING)}
wrdata dc.txt vo ip in
.endc
.end
"""
    d, out = run(deck, 'dc')
    r = {}
    try:
        for fn in ('op.txt', 'opv.txt'):
            for line in open(os.path.join(d, fn)):
                m = re.match(r'\s*(\S+)\s*=\s*(\S+)', line)
                if m:
                    r[m.group(1)] = float(m.group(2))
        a = wr(d, 'dc.txt')
        vd, vo = a[:, 0], a[:, 1]
        ip, inn = a[:, 3], a[:, 5]
        k, c = np.polyfit(vd, vo, 1)
        r['gain'] = k
        r['offset'] = c
        r['inl'] = float(np.max(np.abs(vo - (k * vd + c))))
        i0 = np.argmin(np.abs(vd))
        r['offset_vd0'] = vo[i0]
        r['imin_out'] = float(np.min(np.minimum(np.abs(ip), np.abs(inn))))
    except Exception as e:
        r['error'] = str(e)
        r['log'] = out[-2000:]
    return r


def loop(mos='typical', res='typical', temp=27, vdd=3.3, vref=1.0, iref='ideal', p=None, load_r='1k',
         load_c='100p', vd=0.0):
    """Loop gain, broken between the protected node ana and vfb (gate input: no loading)."""
    # break: replace the vfb connection. The top cell ties vfb = ana internally, so use a fixture copy.
    deck = head(mos, res, temp) + fixture_loop() + bench(vdd, vref, iref, p=p, vd=vd).replace(
        'gf180mcu_IOPadDiff2Single', 'd2s_loopfix').replace(
        'X1 DVDD 0 VDD 0 pad', 'X1 DVDD 0 VDD 0 pad vfb') + f"""
RL pad vref {load_r}
CL pad 0 {load_c}
LB ana_x vfb 1e6
CB vfb vac 1
VAC vac 0 0 ac 1
EANA ana_x 0 x1.ana 0 1
.control
op
ac dec 40 1 1e9
let T = -v(x1.ana)/v(vfb)
wrdata loop.txt db(T) 180*cph(T)/pi
.endc
.end
"""
    d, out = run(deck, 'loop')
    r = {}
    try:
        a = wr(d, 'loop.txt')
        f, g, ph = a[:, 0], a[:, 1], a[:, 3]
        r['T0_db'] = g[0]
        i = np.where(g < 0)[0]
        if len(i):
            i = i[0]
            fc = f[i - 1] * (f[i] / f[i - 1]) ** (g[i - 1] / (g[i - 1] - g[i]))
            phc = ph[i - 1] + (ph[i] - ph[i - 1]) * (math.log(fc / f[i - 1]) / math.log(f[i] / f[i - 1]))
            r['fc'] = fc
            # phase margin: unwrap relative to low-frequency phase (0 deg for negative feedback T)
            phu = np.unwrap(np.radians(ph))
            phu = np.degrees(phu)
            phc = np.interp(math.log(fc), np.log(f), phu)
            r['pm'] = 180 + (phc - phu[0]) if False else 180 - abs(phc - phu[0])
            j = np.where(np.abs(phu - phu[0]) >= 180)[0]
            r['gm_db'] = -float(g[j[0]]) if len(j) else float('nan')
    except Exception as e:
        r['error'] = str(e)
        r['log'] = out[-2000:]
    return r


def fixture_loop():
    """Copy of the top cell with vfb as a pin (the loop break), built from the top-cell source text."""
    t = open(os.path.join(SRC, TOPFILE)).read()
    m = re.search(r'\.subckt gf180mcu_IOPadDiff2Single (.*?)\.ends gf180mcu_IOPadDiff2Single', t, re.S)
    body = m.group(1)
    body = body.replace('DVDD DVSS VDD VSS pad vinp', 'DVDD DVSS VDD VSS pad vfb vinp', 1)
    body = body.replace('vinp vinn vref ana a b', 'vinp vinn vref vfb a b', 1)
    return '.subckt d2s_loopfix ' + body + '.ends d2s_loopfix\n'


def acl(mos='typical', res='typical', temp=27, vdd=3.3, vref=1.0, iref='ideal', p=None, load_r='1k',
        load_c='100p'):
    """Closed-loop response vin -> pad, bandwidth and peaking; PSRR from DVDD."""
    deck = head(mos, res, temp) + bench(vdd, vref, iref, p=p).replace('VD vd 0 0.0', 'VD vd 0 0 ac 1') + f"""
RL pad vref {load_r}
CL pad 0 {load_c}
.control
op
ac dec 40 1 1e9
wrdata acl.txt db(v(pad)) 
.endc
.end
"""
    d, out = run(deck, 'acl')
    r = {}
    try:
        a = wr(d, 'acl.txt')
        f, g = a[:, 0], a[:, 1]
        g0 = g[0]
        r['acl_db'] = g0
        r['peak_db'] = float(np.max(g) - g0)
        i = np.where(g < g0 - 3)[0]
        r['bw'] = float(f[i[0]]) if len(i) else float('nan')
    except Exception as e:
        r['error'] = str(e)
        r['log'] = out[-2000:]
    return r


if __name__ == '__main__':
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument('test')
    ap.add_argument('--vdd', type=float, default=3.3)
    ap.add_argument('--vref', type=float, default=1.0)
    ap.add_argument('--mos', default='typical')
    ap.add_argument('--res', default='typical')
    ap.add_argument('--temp', type=float, default=27)
    ap.add_argument('--cl', default='100p')
    ap.add_argument('--p', default='{}')
    a = ap.parse_args()
    p = json.loads(a.p)
    f = {'dc': dc, 'loop': loop, 'acl': acl}[a.test]
    kw = dict(mos=a.mos, res=a.res, temp=a.temp, vdd=a.vdd, vref=a.vref, p=p)
    if a.test in ('loop', 'acl'):
        kw['load_c'] = a.cl
    print(json.dumps(f(**kw), indent=1))
