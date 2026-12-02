#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Render the xschem sheets to PNG for review: schematic/png/<cell>.png (headless xschem -> SVG -> cairosvg).

Run: python3 render_sheets.py [cell ...]   (SHEETS=<folder> renders the sheets there; PNG_DIR=<folder> sets the output)
"""
import os
import subprocess
import sys

import cairosvg

import gen_sheets as G

SCHDIR = os.environ.get('SHEETS', G.SCH)
PNG = os.environ.get('PNG_DIR', os.path.join(G.MAC, 'schematic', 'png'))


def render(cell, width=1800):
    os.makedirs(PNG, exist_ok=True)
    svg = os.path.join('/tmp', cell + '.svg') if not os.environ.get('SVG_DIR') else os.path.join(os.environ['SVG_DIR'], cell + '.svg')
    if os.path.exists(svg):
        os.remove(svg)
    env = dict(os.environ, PWD=SCHDIR)
    cmd = ['xvfb-run', '-a', 'xschem', '-q', '--rcfile', os.path.join(SCHDIR, 'xschemrc'), '--command',
           f'xschem zoom_full; xschem print svg {svg}; xschem exit closewindow force', os.path.join(SCHDIR, cell + '.sch')]
    subprocess.run(cmd, cwd=SCHDIR, env=env, capture_output=True, text=True, timeout=120)
    out = os.path.join(PNG, cell + '.png')
    cairosvg.svg2png(url=svg, write_to=out, output_width=width, background_color='white')
    print('wrote', out)
    return out


if __name__ == '__main__':
    cells = sys.argv[1:] or [c[1] for c in G.CELLS]
    for c in cells:
        render(c)
