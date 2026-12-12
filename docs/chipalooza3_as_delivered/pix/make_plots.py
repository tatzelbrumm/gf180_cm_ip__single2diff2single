# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Typical curves of slot 16 from committed simulation results (no simulation is run).

    python3 docs/chipalooza3_as_delivered/pix/make_plots.py      (from the repository root)

Inputs (schematic, slot benches of the session g2-slot): docs/migration/g2-slot/results/dist_corners_oa.json,
dist_corners_bg.json (reference currents) and rb_corners_oa.json (vcm, vref with the Oguey-Aebischer reference).
Pad curves: from the per-run tables of the committed CACE results (`parameters/<group>.md`): input pad
`results/design/` (schematic, current INL definition) and `results/pexsplit/` (extracted split), output pad
`results/design_d2ssys/` (schematic split). Outputs: plots/*.png next to this file.
"""
import json
import os

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
RES = os.path.join(ROOT, 'docs', 'migration', 'g2-slot', 'results')
OUT = os.path.join(HERE, 'plots')
CORNERS = ['typical', 'ff', 'ss', 'sf', 'fs']
COL = {'typical': '#222222', 'ff': '#c25e00', 'ss': '#1f5fbf', 'sf': '#2e7d32', 'fs': '#7b3fa0'}
STYLE = {3.0: ':', 3.3: '-', 5.0: '--', 5.5: '-.'}


def load(name):
    return json.load(open(os.path.join(RES, name)))


def by_temp(rows, corner, vdd, key, scale=1.0):
    pts = sorted((r['temp'], r[key] * scale) for r in rows if r['corner'] == corner and abs(r['vdd'] - vdd) < 1e-6)
    return [p[0] for p in pts], [p[1] for p in pts]


def panel(ax, rows, key, scale, ylabel, title):
    for c in CORNERS:
        for v in (3.0, 5.5):
            t, y = by_temp(rows, c, v, key, scale)
            if t:
                ax.plot(t, y, STYLE[v], color=COL[c], marker='o', ms=3, label=f'{c}, {v} V')
    ax.set_xlabel('temperature (°C)')
    ax.set_ylabel(ylabel)
    ax.set_title(title, fontsize=10)
    ax.grid(alpha=0.3)


IN = os.path.join(ROOT, 'macros', 'gf180mcu_IOPadSingle2Diff', 'verification', 'acceptance', 'results')
OUTP = os.path.join(ROOT, 'macros', 'gf180mcu_IOPadDiff2Single', 'verification', 'acceptance', 'results')
RMARK = {'typical': 'o', 'ff': '^', 'ss': 'v'}


def runs(path, vdd=None):
    """Rows of a CACE parameters/<group>.md table as dicts; vdd for tables of one fixed supply (no vdd column)."""
    rows, hdr = [], None
    for line in open(path, encoding='utf-8'):
        if not line.startswith('|'):
            continue
        c = [x.strip() for x in line.strip().strip('|').split('|')]
        if c[0] == 'run':
            hdr = c
        elif hdr and not set(''.join(c)) <= set(':- ') and len(c) == len(hdr):
            rows.append(dict(zip(hdr, c)))
            if vdd is not None:
                rows[-1].setdefault('vdd', str(vdd))
    return rows


def pad_panel(ax, rows, col, scale, ylabel, title, vdds, limit=None, limit_label=''):
    """col vs temperature: colour = MOS corner, marker = resistor corner, small x-offset per supply."""
    for r in rows:
        try:
            v, t, y = float(r['vdd']), float(r['temp']), float(r[col]) * scale
        except (KeyError, ValueError):
            continue
        if v not in vdds:
            continue
        dx = (vdds.index(v) - (len(vdds) - 1) / 2) * 6
        ax.plot(t + dx, y, RMARK.get(r.get('corner_r', 'typical'), 'o'), color=COL[r['corner_mos']], ms=4,
                mfc='none' if r.get('corner_r', 'typical') != 'typical' else COL[r['corner_mos']])
    if limit is not None:
        ax.axhline(limit, color='#b00020', lw=1, ls='--')
        ax.text(ax.get_xlim()[0], limit, ' ' + limit_label, color='#b00020', fontsize=7, va='bottom')
    ax.set_xticks([-40, 27, 125])
    ax.set_xlabel('temperature (°C); supplies left to right: ' + ' / '.join(f'{v:g}' for v in vdds) + ' V', fontsize=8)
    ax.set_ylabel(ylabel)
    ax.set_title(title, fontsize=9)
    ax.grid(alpha=0.3)


def legend(fig):
    from matplotlib.lines import Line2D
    h = [Line2D([], [], color=COL[c], marker='o', ls='', label=f'MOS {c}') for c in CORNERS]
    h += [Line2D([], [], color='#444', marker=RMARK[r], ls='', mfc='none' if r != 'typical' else '#444',
                 label=f'resistor {r}') for r in RMARK]
    fig.legend(handles=h, loc='lower center', ncol=8, fontsize=7, frameon=False)


def pad_plots():
    # input pad: INL (current definition, schematic) and bandwidth (extracted split)
    fig, axs = plt.subplots(1, 3, figsize=(12, 4))
    pad_panel(axs[0], runs(os.path.join(IN, 'design', 'parameters', 'dc_3v3_params.md')), 'INL', 1e3, 'INL (mV)',
              'Input pad INL, u = ±0.35 V, 3.0 / 3.3 V (schematic)', [3.0, 3.3], 2.0, 'limit 2 mV')
    pad_panel(axs[1], runs(os.path.join(IN, 'design', 'parameters', 'dc_5v0_params.md')), 'INL', 1e3, 'INL (mV)',
              'Input pad INL, u = ±0.35 V, 5.0 / 5.5 V (schematic)', [5.0, 5.5], 2.0, 'limit 2 mV')
    pad_panel(axs[2], runs(os.path.join(IN, 'pexsplit', 'parameters', 'ac_params.md')), 'f3dB', 1e-6, 'f−3dB (MHz)',
              'Input pad bandwidth (extracted split)', [3.0, 3.3, 5.0, 5.5], 1.0, 'limit 1 MHz')
    legend(fig)
    fig.tight_layout(rect=(0, 0.07, 1, 1))
    fig.savefig(os.path.join(OUT, 'input_pad_inl_bw.png'), dpi=150)

    # output pad: INL, bandwidth, phase margin, quiescent current (schematic split)
    D = os.path.join(OUTP, 'design_d2ssys', 'parameters')
    fig, axs = plt.subplots(2, 2, figsize=(11, 7.2))
    dc = runs(os.path.join(D, 'dc_3v0_params.md'), 3.0) + runs(os.path.join(D, 'dc_3v3_params.md'), 3.3) + \
        runs(os.path.join(D, 'dc_5v0_params.md'))
    pad_panel(axs[0][0], dc, 'INL', 1e3, 'INL (mV)', 'Output pad INL over ±1 V (limit at 3.3 to 5.5 V)',
              [3.0, 3.3, 5.0, 5.5], 10.0, 'limit 10 mV (none at 3.0 V)')
    ac = runs(os.path.join(D, 'ac_params.md'))
    pad_panel(axs[0][1], ac, 'f3dB', 1e-6, 'f−3dB (MHz)', 'Output pad bandwidth, 1 kΩ ∥ 100 pF',
              [3.0, 3.3, 5.0, 5.5], 1.0, 'limit 1 MHz')
    pad_panel(axs[1][0], ac, 'PM_eq', 1.0, 'phase margin (°)', 'Output pad phase margin, 1 kΩ ∥ 100 pF',
              [3.0, 3.3, 5.0, 5.5], 60.0, 'limit 60°')
    pad_panel(axs[1][1], dc, 'IqP', 1e6, 'I_Q, PMOS output (µA)', 'Output pad quiescent current',
              [3.0, 3.3, 5.0, 5.5], None)
    for y in (150, 300):
        axs[1][1].axhline(y, color='#b00020', lw=1, ls='--')
    legend(fig)
    fig.suptitle('Output pad, pad part + d2s_slot, schematic, joint corners (design_d2ssys)', fontsize=10)
    fig.tight_layout(rect=(0, 0.05, 1, 0.97))
    fig.savefig(os.path.join(OUT, 'output_pad_inl_bw_pm_iq.png'), dpi=150)


def main():
    os.makedirs(OUT, exist_ok=True)
    oa, bg, rb = load('dist_corners_oa.json'), load('dist_corners_bg.json'), load('rb_corners_oa.json')

    fig, axs = plt.subplots(1, 2, figsize=(10, 3.8), sharey=True)
    panel(axs[0], oa, 'i0', 1e6, 'reference current (µA)', 'Oguey-Aebischer (dist_corners_oa.json)')
    panel(axs[1], bg, 'i0', 1e6, '', 'bandgap (dist_corners_bg.json)')
    axs[1].legend(fontsize=7, ncol=2)
    fig.suptitle('Reference current per distribution leg, 5 MOS corners (resistor corner tied), 3.0 and 5.5 V (schematic)', fontsize=10)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, 'reference_current_vs_temp.png'), dpi=150)

    fig, axs = plt.subplots(1, 2, figsize=(10, 3.8))
    panel(axs[0], rb, 'vcm', 1.0, 'vcm (V)', 'vcm (rb_corners_oa.json)')
    axs[0].axhspan(1.03, 1.15, color='#2e7d32', alpha=0.08)
    axs[0].text(-38, 1.035, 'window at 3.0 V: 1.03 to 1.15 V', fontsize=7)
    panel(axs[1], rb, 'vref', 1.0, 'vref (V)', 'vref (rb_corners_oa.json)')
    axs[1].legend(fontsize=7, ncol=2)
    fig.suptitle('Replica bias outputs with the Oguey-Aebischer reference, 5 MOS corners (resistor corner tied), '
                 '3.0 and 5.5 V (schematic)', fontsize=10)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, 'vcm_vref_vs_temp.png'), dpi=150)
    pad_plots()
    print('wrote', sorted(os.listdir(OUT)))


if __name__ == '__main__':
    main()
