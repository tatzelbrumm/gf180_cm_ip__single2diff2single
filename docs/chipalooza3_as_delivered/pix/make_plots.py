# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Typical curves of slot 16 from committed simulation results (no simulation is run).

    python3 docs/chipalooza3_as_delivered/pix/make_plots.py      (from the repository root)

Inputs (schematic, slot benches of the session g2-slot): docs/migration/g2-slot/results/dist_corners_oa.json,
dist_corners_bg.json (reference currents) and rb_corners_oa.json (vcm, vref with the Oguey-Aebischer reference).
Outputs: plots/*.png next to this file.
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
    print('wrote', os.listdir(OUT))


if __name__ == '__main__':
    main()
