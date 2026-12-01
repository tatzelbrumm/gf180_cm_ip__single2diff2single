# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Negative test of lvs_port.py: a clean primitive must MATCH; a broken layout or a wrong reference
must not.

    python3 test_lvs_port.py <clean.gds> <reference.spice> [report.txt]
"""
import os
import re
import sys
import tempfile

try:
    import pya as kdb
except ImportError:
    import klayout.db as kdb

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lvs_port  # noqa: E402


def mutate_layout(src, dst, kind):
    ly = kdb.Layout(); ly.read(src)
    c = ly.top_cells()[0]
    if kind == "drop one Via1 of a drain strip":
        li = ly.find_layer(35, 0)
        m2 = kdb.Region(c.begin_shapes_rec(ly.find_layer(36, 0)))
        # the via whose Metal2 bus is the lowest one (a diffusion bus of row 0)
        shapes = sorted(c.shapes(li).each(), key=lambda s: s.bbox().center().y)
        c.shapes(li).erase(shapes[0])
    elif kind == "short two Metal2 buses":
        m2 = sorted(c.shapes(ly.find_layer(36, 0)).each(), key=lambda s: s.bbox().center().y)
        a, b = m2[0].bbox(), m2[1].bbox()
        x = (a.left + a.right) // 2
        c.shapes(ly.find_layer(36, 0)).insert(kdb.Box(x, a.bottom, x + 500, b.top))
    elif kind == "cut the gate poly of one finger":
        li = ly.find_layer(30, 0)
        compr = kdb.Region(c.begin_shapes_rec(ly.find_layer(22, 0)))
        fing = sorted([s for s in c.shapes(li).each() if not (kdb.Region(s.bbox()) & compr).is_empty()],
                      key=lambda s: (s.bbox().bottom, s.bbox().left))
        fing = [s for s in fing if s.bbox().bottom == fing[0].bbox().bottom]   # row 0 ("up")
        pick = fing[len(fing) // 2]
        b = pick.bbox()
        c.shapes(li).erase(pick)
        # keep the gate, cut it off the head (0.3 um gap above COMP's top edge region)
        comp = kdb.Region(c.begin_shapes_rec(ly.find_layer(22, 0)))
        cb = [p.bbox() for p in comp.each() if p.bbox().overlaps(b)][0]
        c.shapes(li).insert(kdb.Box(b.left, b.bottom, b.right, cb.top + 220))
        c.shapes(li).insert(kdb.Box(b.left, cb.top + 380, b.right, b.top))
    ly.write(dst)


def mutate_ref(src, dst):
    txt = open(src).read()
    m = re.search(r"W=([0-9.]+)u", txt)                   # the first device 25 % too narrow
    txt = txt[:m.start()] + f"W={float(m.group(1)) * 0.75:g}u" + txt[m.end():]
    open(dst, "w").write(txt)


def main(gds, ref, rep=None):
    lines = []
    ok, *_ = lvs_port.run(gds, ref)
    lines.append(f"clean layout vs reference: {'MATCH' if ok else 'MISMATCH'} -> {'PASS' if ok else 'FAIL'}")
    allok = ok
    tmp = tempfile.mkdtemp()
    for kind in ("drop one Via1 of a drain strip", "short two Metal2 buses", "cut the gate poly of one finger"):
        dst = os.path.join(tmp, "m.gds")
        mutate_layout(gds, dst, kind)
        ok2, *_ = lvs_port.run(dst, ref)
        lines.append(f"layout mutation '{kind}': {'MATCH' if ok2 else 'MISMATCH'} -> {'PASS' if not ok2 else 'FAIL'}")
        allok &= not ok2
    rdst = os.path.join(tmp, "r.spice")
    mutate_ref(ref, rdst)
    ok3, *_ = lvs_port.run(gds, rdst)
    lines.append(f"reference mutation 'first device W x 0.75': {'MATCH' if ok3 else 'MISMATCH'} -> {'PASS' if not ok3 else 'FAIL'}")
    allok &= not ok3
    lines.append("ALL PASS" if allok else "SOME FAIL")
    txt = "\n".join(lines) + "\n"
    print(txt, end="")
    if rep:
        open(rep, "w").write(txt)
    return allok


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
