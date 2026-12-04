#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Fill the deck tables of the data sheets from the committed CACE summaries (no simulation is run).

    python3 docs/chipalooza3_as_delivered/datasheets/tools/cace_tables.py [--check]

In every data sheet of docs/chipalooza3_as_delivered/datasheets/, a block

    <!-- CACE TABLE <repository-relative path of a CACE summary.md> -->
    ... (generated) ...
    <!-- CACE TABLE END -->

is replaced by the rows of that summary: parameter, limits, min / typ / max values and status, plus a count line.
Skipped rows are counted, not reprinted. --check changes nothing and exits 1 if a block is out of date; the book
builder runs it so that the PDFs never show tables that differ from the committed deck results.
"""
import glob, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..', '..'))
ZW = '​'
BLOCK = re.compile(r'(<!-- CACE TABLE (\S+) -->\n)(.*?)(<!-- CACE TABLE END -->)', re.S)


def cells(line):
    return [c.strip().replace(ZW, '') for c in line.strip().strip('|').split('|')]


def table(path):
    rows, hdr, src = [], None, ''
    for line in open(os.path.join(ROOT, path), encoding='utf-8'):
        if line.startswith('**netlist source**'):
            src = line.split(':', 1)[1].strip()
        if not line.startswith('|'):
            continue
        c = cells(line)
        if c and c[0] == 'Parameter':
            hdr = c
            continue
        if set(''.join(c)) <= set(':- '):
            continue
        if hdr and len(c) > len(hdr):          # a '|' inside the parameter name
            k = len(c) - len(hdr) + 1
            c = ['/'.join(c[:k])] + c[k:]
        if hdr and len(c) == len(hdr):
            rows.append(dict(zip(hdr, c)))
    n = {k: sum(1 for r in rows if r['Status'].startswith(k)) for k in ('Pass', 'Fail', 'Skip')}
    out = [f'*Generated from `{path}` (CACE "netlist source": {src or "not stated"}): {n["Pass"]} pass, '
           f'{n["Fail"]} fail, {n["Skip"]} skipped (not reprinted).*', '',
           '| # | Parameter | Min limit | Min | Typ | Max | Max limit | Status |',
           '|---:|---|---:|---:|---:|---:|---:|---|']
    for i, r in enumerate(rows, 1):
        if r['Status'].startswith('Skip'):
            continue
        st = r['Status'].replace('✅', '').replace('❌', '').strip()
        st = f'**{st}**' if st.startswith('Fail') else st
        name = r['Parameter'].replace('|', '/')
        out.append(f'| {i} | {name} | {r["Min Limit"]} | {r["Min Value"]} | {r["Typ Value"]} | {r["Max Value"]} '
                   f'| {r["Max Limit"]} | {st} |')
    return '\n'.join(out) + '\n\n'


def main():
    check = '--check' in sys.argv
    stale = []
    for md in sorted(glob.glob(os.path.join(HERE, '..', '*.md'))):
        text = open(md, encoding='utf-8').read()
        new = BLOCK.sub(lambda m: m.group(1) + table(m.group(2)) + m.group(4), text)
        if new != text:
            stale.append(os.path.relpath(md, ROOT))
            if not check:
                open(md, 'w', encoding='utf-8').write(new)
    for s in stale:
        print(('out of date: ' if check else 'updated: ') + s)
    sys.exit(1 if check and stale else 0)


if __name__ == '__main__':
    main()
