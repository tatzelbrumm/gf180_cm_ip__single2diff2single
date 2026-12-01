# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Mutation test of drc_port.py: each case breaks one rule in a clean primitive and the port must
report that rule (and the clean original must report nothing).

    python3 test_drc_port.py <clean.gds> [report.txt]
"""
import os
import sys
import tempfile

try:
    import pya as kdb
except ImportError:
    import klayout.db as kdb

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import drc_port  # noqa: E402


def mutate(src, dst, fn):
    ly = kdb.Layout(); ly.read(src)
    c = ly.top_cells()[0]
    fn(ly, c)
    ly.write(dst)


def L(ly, l, d):
    return ly.layer(l, d)


def first_box(ly, c, l, d, pred=lambda b: True):
    for sh in c.shapes(L(ly, l, d)).each():
        b = sh.bbox()
        if pred(b):
            return sh, b
    raise RuntimeError("no shape")


def m_contact_near_poly(ly, c):
    # a COMP contact 0.10 um from a finger (CO.7 0.15)
    _, pb = first_box(ly, c, 30, 0, lambda b: b.height() > 2000)
    c.shapes(L(ly, 33, 0)).insert(kdb.Box(pb.right + 100, pb.bottom + 400, pb.right + 320, pb.bottom + 620))


def m_short_endcap(ly, c):
    sh, pb = first_box(ly, c, 30, 0, lambda b: b.height() > 2000)
    c.shapes(L(ly, 30, 0)).erase(sh)
    c.shapes(L(ly, 30, 0)).insert(kdb.Box(pb.left, pb.bottom + 120, pb.right, pb.top))   # end cap 0.10


def m_thin_m1(ly, c):
    c.shapes(L(ly, 34, 0)).insert(kdb.Box(0, -30000, 200, -28000))            # 0.20 wide, isolated


def m_m2_space(ly, c):
    sh, b = first_box(ly, c, 36, 0)
    c.shapes(L(ly, 36, 0)).insert(kdb.Box(b.left + 2000, b.top + 200, b.left + 3000, b.top + 700))


def m_no_implant(ly, c):
    r = kdb.Region(c.begin_shapes_rec(L(ly, 32, 0)))
    c.shapes(L(ly, 32, 0)).clear()
    bb = r.bbox()
    c.shapes(L(ly, 32, 0)).insert(kdb.Box(bb.left, bb.bottom, bb.center().x, bb.top))  # half the row uncovered


def m_via_no_m2(ly, c):
    c.shapes(L(ly, 35, 0)).insert(kdb.Box(0, -40000, 260, -39740))
    c.shapes(L(ly, 34, 0)).insert(kdb.Box(-100, -40100, 360, -39640))


def m_no_ring(ly, c):
    for l, d in ((22, 0), (31, 0)):
        r = kdb.Region(c.begin_shapes_rec(L(ly, l, d)))
        keep = r.interacting(kdb.Region(c.begin_shapes_rec(L(ly, 30, 0)))) if (l, d) == (22, 0) else kdb.Region()
        c.shapes(L(ly, l, d)).clear()
        c.shapes(L(ly, l, d)).insert(keep)


def m_dualgate_partial(ly, c):
    r = kdb.Region(c.begin_shapes_rec(L(ly, 55, 0)))
    bb = r.bbox()
    c.shapes(L(ly, 55, 0)).clear()
    c.shapes(L(ly, 55, 0)).insert(kdb.Box(bb.left, bb.bottom, bb.center().x, bb.top))


def m_short_l(ly, c):
    sh, pb = first_box(ly, c, 30, 0, lambda b: b.height() > 2000)
    c.shapes(L(ly, 30, 0)).insert(kdb.Box(pb.left, pb.bottom, pb.left + 600, pb.top))  # adds nothing: same poly
    # a separate short gate on the row's COMP: 0.6 um long, between two contacts' worth of COMP
    _, cb = first_box(ly, c, 22, 0, lambda b: b.width() > 5000 and 1000 <= b.height() < 20000)
    x = cb.right + 3000
    c.shapes(L(ly, 22, 0)).insert(kdb.Box(x, cb.bottom, x + 2000, cb.top))
    c.shapes(L(ly, 32, 0)).insert(kdb.Box(x - 300, cb.bottom - 300, x + 2300, cb.top + 300))
    c.shapes(L(ly, 30, 0)).insert(kdb.Box(x + 700, cb.bottom - 220, x + 1300, cb.top + 220))
    c.shapes(L(ly, 55, 0)).insert(kdb.Box(x - 700, cb.bottom - 700, x + 2700, cb.top + 700))   # in Dualgate


CASES = [
    ("CO.7", m_contact_near_poly),
    ("PL.4_MV", m_short_endcap),
    ("M1.1", m_thin_m1),
    ("M2.2a", m_m2_space),
    ("DF.12", m_no_implant),
    ("V1.4a", m_via_no_m2),
    ("DF.14_MV", m_no_ring),
    ("DV.7", m_dualgate_partial),
    ("PL.2_MV nfet_06v0", m_short_l),
]


def main(src, rep=None):
    lines = []
    name, res = drc_port.run(src)
    tot = sum(n for n, _ in res.values())
    lines.append(f"clean {name}: {tot} violations -> {'PASS' if tot == 0 else 'FAIL'}")
    ok = tot == 0
    tmp = tempfile.mkdtemp()
    for rule, fn in CASES:
        dst = os.path.join(tmp, f"mut_{rule.replace(' ', '_').replace('.', '_')}.gds")
        mutate(src, dst, fn)
        _, r = drc_port.run(dst)
        hit = sum(n for k, (n, _) in r.items() if k.startswith(rule))
        others = sorted(k.split(' ')[0] for k, (n, _) in r.items() if n and not k.startswith(rule))
        lines.append(f"mutation {rule:20s}: rule fires {hit:3d} x -> {'PASS' if hit else 'FAIL'}"
                     + (f"   (also: {', '.join(others)})" if others else ""))
        ok &= hit > 0
    lines.append("ALL PASS" if ok else "SOME FAIL")
    txt = "\n".join(lines) + "\n"
    print(txt, end="")
    if rep:
        open(rep, "w").write(txt)
    return ok


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
