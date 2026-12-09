#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Tables for SUMMARY.md from verification/sim/results/*.csv (accept.py). Writes results/summary.md."""
import os, csv, math, json
import numpy as np
import accept as A

R = A.RES


def load(g):
    p = os.path.join(R, g + '.csv')
    if not os.path.exists(p):
        return None
    rows = list(csv.DictReader(open(p)))
    for r in rows:
        for k, v in r.items():
            try:
                r[k] = float(v)
            except (TypeError, ValueError):
                pass
    return rows


def rng(rows, k, s=1.0, fmt='%.4g'):
    xs = [r[k] * s for r in rows if isinstance(r.get(k), float) and not math.isnan(r[k])]
    if not xs:
        return 'n/a'
    return (fmt + ' .. ' + fmt) % (min(xs), max(xs))


def worst(rows, k, mode, s=1.0):
    rr = [r for r in rows if isinstance(r.get(k), float) and not math.isnan(r[k])]
    r = (min if mode == 'min' else max)(rr, key=lambda r: r[k])
    return '%.4g (%s / res %s, %g C, %g V)' % (r[k] * s, r['mos'], r.get('res', 'typical'), r['temp'], r['vdd'])


def main():
    o = []
    c = load('corners')
    if c:
        o.append('### Corners (5 MOS x 3 resistor corners x -40 / 27 / 125 C, ideal iref 5 uA, vref 1.0 V, 1 kOhm || 100 pF)\n')
        o.append('Source: `verification/sim/results/corners.csv` (`accept.py corners`), %d runs, %d with errors.\n' % (
            len(c), sum(1 for r in c if r.get('error'))))
        o.append('| DVDD | gain | offset (mV) | INL +-1 V (mV) | I_Q (uA) | ring (uA) | T0 (dB) | f_c (MHz) | PM (deg) | BW (MHz) | peaking (dB) |')
        o.append('|---|---|---|---|---|---|---|---|---|---|---|')
        for v in (3.0, 3.3, 5.0, 5.5):
            rr = [r for r in c if r['vdd'] == v]
            o.append('| %.1f | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |' % (
                v, rng(rr, 'gain'), rng(rr, 'offset_vd0', 1e3, '%.3g'), rng(rr, 'inl', 1e3, '%.3g'), rng(rr, 'iq_p', 1e6, '%.0f'),
                rng(rr, 'idd', 1e6, '%.0f'), rng(rr, 'T0_db', 1, '%.1f'), rng(rr, 'fc', 1e-6, '%.2f'), rng(rr, 'pm', 1, '%.1f'),
                rng(rr, 'bw', 1e-6, '%.2f'), rng(rr, 'peak_db', 1, '%.2f')))
        o.append('\nWorst cases: INL %s mV; PM %s deg; BW %s MHz; I_Q min %s uA, max %s uA; gain min %s.\n' % (
            worst(c, 'inl', 'max', 1e3), worst(c, 'pm', 'min'), worst(c, 'bw', 'min', 1e-6), worst(c, 'iq_p', 'min', 1e6),
            worst(c, 'iq_p', 'max', 1e6), worst(c, 'gain', 'min')))
    l = load('loads')
    if l:
        o.append('### Load (3.3 V, 5 MOS corners x 3 temperatures, 1 kOhm to vref || C_L)\n')
        o.append('Source: `verification/sim/results/loads.csv`.\n')
        o.append('| C_L | PM (deg) | f_c (MHz) | gain margin (dB) | BW (MHz) | peaking (dB) |')
        o.append('|---|---|---|---|---|---|')
        for cl in ('10p', '100p', '300p', '1n'):
            rr = [r for r in l if r['cl'] == cl]
            o.append('| %s | %s | %s | %s | %s | %s |' % (cl, rng(rr, 'pm', 1, '%.1f'), rng(rr, 'fc', 1e-6, '%.2f'),
                                                     rng(rr, 'gm_db', 1, '%.1f'), rng(rr, 'bw', 1e-6, '%.2f'), rng(rr, 'peak_db', 1, '%.2f')))
        o.append('')
    d = load('drive')
    if d:
        o.append('### Drive and output range (5 MOS corners x 3 temperatures, typical resistors)\n')
        o.append('Source: `verification/sim/results/drive.csv`. Linear range: pad levels over which the output stays within 10 mV '
                 'of 0.5 vd (vd swept to +-6 V, 1 kOhm to vref); "full swing": the extremes at full overdrive into 1 kOhm.\n')
        o.append('| DVDD | short-circuit source (mA) | sink (mA) | linear range, vref 1.0 V (V) | linear range, vref DVDD/2 (V) | full swing, vref 1.0 V (V) |')
        o.append('|---|---|---|---|---|---|')
        for v in (3.0, 3.3, 5.0, 5.5):
            rr = [r for r in d if r['vdd'] == v]
            lo = max(r['vout_lin_min'] for r in rr); hi = min(r['vout_lin_max'] for r in rr)
            lom = max(r['vout_lin_min_mid'] for r in rr); him = min(r['vout_lin_max_mid'] for r in rr)
            fl = max(r['vout_min'] for r in rr); fh = min(r['vout_max'] for r in rr)
            o.append('| %.1f | %s | %s | %.2f .. %.2f | %.2f .. %.2f | %.2f .. %.2f |' % (
                v, rng(rr, 'isc_source', 1e3, '%.1f'), rng(rr, 'isc_sink', 1e3, '%.1f'), lo, hi, lom, him, fl, fh))
        o.append('\n(ranges are the intersection over corners: every corner reaches at least this)\n')
    f = load('off')
    if f:
        o.append('### Disabled (5 MOS corners x 3 temperatures x 4 supplies, pad held at 0, DVDD/2, DVDD)\n')
        o.append('Source: `verification/sim/results/off.csv`.\n')
        o.append('| DVDD | pad leakage at 0 V (nA) | at DVDD/2 (nA) | at DVDD (nA) | ring current, off (nA) |')
        o.append('|---|---|---|---|---|')
        for v in (3.0, 3.3, 5.0, 5.5):
            rr = [r for r in f if r['vdd'] == v]
            o.append('| %.1f | %s | %s | %s | %s |' % (v, rng(rr, 'ileak_pad_0', 1e9, '%.3g'), rng(rr, 'ileak_pad_mid', 1e9, '%.3g'),
                                                    rng(rr, 'ileak_pad_vdd', 1e9, '%.3g'), rng(rr, 'iring_off_max', 1e9, '%.3g')))
        o.append('')
    s = load('stress')
    if s:
        o.append('### Pad driven from outside (tt / ff / ss, -40 / 27 / 125 C)\n')
        o.append('Source: `verification/sim/results/stress.csv`. Current into the pad (mA; positive = into the pad).\n')
        keys = [k for k in s[0] if k.startswith('ipad_at_')]
        for st, v in (('on', 3.3), ('on', 5.5), ('off', 3.3), ('off', 5.5), ('unpowered', 0.0)):
            rr = [r for r in s if r['state'] == st and r['vdd'] == v]
            ks = [k for k in keys if any(isinstance(r.get(k), float) for r in rr)]
            o.append('- **%s, DVDD %.1f V**: ' % (st, v) + '; '.join('pad %s V: %s' % (k[8:], rng(rr, k, 1e3, '%.3g')) for k in ks)
                     + '; `ana` %s V' % rng(rr, 'ana_min', 1, '%.2f').split(' ..')[0] + ' .. ' + rng(rr, 'ana_max', 1, '%.2f').split('.. ')[-1])
        o.append('')
    fl = load('float')
    if fl:
        o.append('### Ring unpowered and floating (1 MOhm from DVDD to ground, DVSS = 0, pad driven through 1 kOhm; tt / ff / ss x 3 temperatures)\n')
        o.append('Source: `verification/sim/results/float.csv`. The pad back-powers the ring through the output PMOS drain diodes and the resistor-block diode:\n')
        o.append('| source (V) | pad (V) | DVDD (V) | source current (mA) |')
        o.append('|---|---|---|---|')
        for vs in (1.0, 3.3, 5.5, 6.5):
            o.append('| %.1f | %s | %s | %s |' % (vs, rng(fl, 'vsrc_%.1f_vpad' % vs, 1, '%.2f'), rng(fl, 'vsrc_%.1f_vdvdd' % vs, 1, '%.2f'),
                                              rng(fl, 'vsrc_%.1f_isrc_mA' % vs, 1, '%.3g')))
        o.append('')
    for g, title in (('devvolt_5v5_enabled', 'enabled, vd = -3 / -1 / 0 / 1 / 3 V, tt / ff / ss, -40 / 125 C'),
                     ('devvolt_5v5_disabled', 'disabled, pad open (1 kOhm to vref), held at 0 V and at 5.5 V, tt 27 C')):
        dv = load(g)
        if dv:
            o.append('### Device voltages at DVDD 5.5 V (%s)\n' % title)
            o.append('Source: `verification/sim/results/%s.csv`. The ten largest, by max(|Vgs|, |Vds|, |Vgd|):\n' % g)
            o.append('| device | Vgs | Vds | Vgd | worst case |')
            o.append('|---|---|---|---|---|')
            for r in dv[:10]:
                k = max(('vgs', 'vds', 'vgd'), key=lambda k: abs(r[k]))
                o.append('| %s | %.2f | %.2f | %.2f | %s |' % (r['dev'], r['vgs'], r['vds'], r['vgd'], r.get(k + '_case', '')))
            mx = max(max(abs(r['vgs']), abs(r['vds']), abs(r['vgd'])) for r in dv)
            o.append('\nLargest terminal voltage of any device: %.2f V (%d devices).\n' % (mx, len(dv)))
    ps = load('psrr')
    if ps:
        o.append('### Supply rejection from DVDD (5 MOS corners x 3 temperatures, 1 kOhm || 100 pF; PSRR = signal gain / DVDD gain)\n')
        o.append('Source: `verification/sim/results/psrr.csv`.\n')
        o.append('| DVDD | PSRR 1 kHz (dB) | 100 kHz (dB) | 1 MHz (dB) |')
        o.append('|---|---|---|---|')
        for v in (3.0, 3.3, 5.0, 5.5):
            rr = [r for r in ps if r['vdd'] == v]
            o.append('| %.1f | %s | %s | %s |' % (v, rng(rr, 'psrr_1k', 1, '%.1f'), rng(rr, 'psrr_100k', 1, '%.1f'), rng(rr, 'psrr_1M', 1, '%.1f')))
        o.append('')
    vw = load('vref')
    if vw:
        o.append('### vref window (= input common mode; tt 27 C, ss and ff at -40 and 125 C, typical resistors, vd +-1 V; grid 0.1 V at 3.x V, 0.25 V at 5.x V)\n')
        o.append('Source: `verification/sim/results/vref.csv`. vref values (grid as stated) at which every corner meets the limit.\n')
        o.append('| DVDD | INL <= 10 mV and gain 0.49 .. 0.51 | INL <= 2 mV |')
        o.append('|---|---|---|')
        for v in (3.0, 3.3, 5.0, 5.5):
            out = []
            for lim in (10e-3, 2e-3):
                ok = []
                for vr in sorted(set(r['vref'] for r in vw if r['vdd'] == v)):
                    rr = [r for r in vw if r['vdd'] == v and r['vref'] == vr]
                    if all(isinstance(r.get('inl'), float) and r['inl'] <= lim and 0.49 <= r['gain'] <= 0.51 for r in rr):
                        ok.append(vr)
                out.append('%.1f .. %.1f V' % (min(ok), max(ok)) if ok else 'none')
            o.append('| %.1f | %s | %s |' % (v, out[0], out[1]))
        o.append('')
    m = load('mc')
    if m:
        o.append('### Mismatch Monte Carlo (tt, 27 C, MOS mismatch of the PDK; no resistor mismatch model for ppolyf_u_1k_6p0)\n')
        o.append('Source: `verification/sim/results/mc.csv`.\n')
        o.append('| DVDD | runs | gain mean / sigma / min..max | offset mean / sigma (mV) / min..max | I_Q mean / sigma / min..max (uA) |')
        o.append('|---|---|---|---|---|')
        for v in (3.3, 3.0):
            rr = [r for r in m if r['vdd'] == v and isinstance(r.get('gain'), float)]
            g = np.array([r['gain'] for r in rr]); of = np.array([r['offset_vd0'] for r in rr]) * 1e3; iq = np.array([r['iq_p'] for r in rr]) * 1e6
            o.append('| %.1f | %d | %.4f / %.4f / %.4f..%.4f | %.2f / %.2f / %.1f..%.1f | %.0f / %.1f / %.0f..%.0f |' % (
                v, len(rr), g.mean(), g.std(ddof=1), g.min(), g.max(), of.mean(), of.std(ddof=1), of.min(), of.max(),
                iq.mean(), iq.std(ddof=1), iq.min(), iq.max()))
        o.append('')
    t = load('track')
    if t:
        o.append('### Tracking comparison (joint corners: 5 MOS x 3 resistor corners x 3 temperatures, per supply)\n')
        o.append('Source: `verification/sim/results/track.csv` (`accept.py track`). "track": iref = 0.75 V across a 150 kOhm '
                 'ppolyf_u_1k_6p0 of the same corner and temperature; "ideal": 5 uA. Range over the 45 joint corners, and '
                 'the spread (max - min) / mean.\n')
        o.append('| DVDD | iref | gain | BW (MHz) | PM (deg) | I_Q (uA) | linear range, vref 1.0 V (V) | spread BW / PM / I_Q |')
        o.append('|---|---|---|---|---|---|---|---|')
        for v in (3.0, 3.3):
            for ir in ('track', 'ideal'):
                rr = [r for r in t if r['vdd'] == v and r['iref'] == ir]
                if not rr:
                    continue
                def spread(k):
                    xs = np.array([r[k] for r in rr if isinstance(r.get(k), float)])
                    return 100 * (xs.max() - xs.min()) / xs.mean()
                o.append('| %.1f | %s | %s | %s | %s | %s | %.2f .. %.2f | %.0f %% / %.0f %% / %.0f %% |' % (
                    v, ir, rng(rr, 'gain'), rng(rr, 'bw', 1e-6, '%.2f'), rng(rr, 'pm', 1, '%.1f'), rng(rr, 'iq_p', 1e6, '%.0f'),
                    max(r['vout_lin_min'] for r in rr), min(r['vout_lin_max'] for r in rr), spread('bw'), spread('pm'), spread('iq_p')))
        o.append('')
    to = load('track_oa')
    if to:
        t2 = load('track') or []
        o.append('### Tracking with three references (joint corners: 5 MOS x 3 resistor corners x 3 temperatures, vref 1.0 V)\n')
        o.append('Sources: `track_oa.csv` (oa: the slot\'s Oguey-Aebischer core + bias_dist_pd leg, g2-slot, its own supply '
                 'current not counted), `track.csv` (stand-in: 0.75 V across a 150 kOhm unit resistor; ideal: 5 uA). '
                 'Limits at 3.3 V: I_Q 150 .. 300 uA, ring <= 400 uA, gain 0.49 .. 0.51, BW >= 1 MHz, PM >= 60 deg.\n')
        o.append('| DVDD | iref | I_Q (uA) | ring (uA) | class-AB floor (uA) | gain | BW (MHz) | PM (deg) |')
        o.append('|---|---|---|---|---|---|---|---|')
        for v in (3.0, 3.3, 5.0):
            for ir, rows_ in (('oa', to), ('track', t2), ('ideal', t2)):
                rr = [r for r in rows_ if r['vdd'] == v and r['iref'] == ir]
                if not rr:
                    continue
                o.append('| %.1f | %s | %s | %s | %s | %s | %s | %s |' % (
                    v, 'stand-in' if ir == 'track' else ir, rng(rr, 'iq_p', 1e6, '%.0f'), rng(rr, 'idd', 1e6, '%.0f'),
                    rng(rr, 'imin_out', 1e6, '%.0f'), rng(rr, 'gain'), rng(rr, 'bw', 1e-6, '%.2f'), rng(rr, 'pm', 1, '%.1f')))
        o.append('')
    cm = os.path.join(R, 'cmiller.json')
    if os.path.exists(cm):
        j = json.load(open(cm))
        o.append('### Miller capacitors over the linear output range (tt, 27 C, vref 1.0 V; `scripts/cmiller.py`, `results/cmiller.json`)\n')
        o.append('| DVDD | pad range (V) | CMA min / at vd = 0 / max (pF) | CMB min / at vd = 0 / max (pF) |')
        o.append('|---|---|---|---|')
        for v, x in j.items():
            o.append('| %s | %.2f .. %.2f | %.3f / %.3f / %.3f | %.3f / %.3f / %.3f |' % (
                v, x['pad_lo'], x['pad_hi'], x['cma_min_pF'], x['cma_q_pF'], x['cma_max_pF'], x['cmb_min_pF'], x['cmb_q_pF'], x['cmb_max_pF']))
        o.append('')
    out = '\n'.join(o)
    open(os.path.join(R, 'summary.md'), 'w').write(out + '\n')
    print(out)


if __name__ == '__main__':
    main()
