"""Owner decision 2026-12-03 11:40 UTC on the frame crossings ("if the frames are in the schematics, replace them with
yours"): the [P] layout-cell frames win. On every g2-slot sheet (scripts/g2slot/check_sheets.py's list):
  1. every older dashed rectangle (layer 10, not a [P] frame) whose edge crosses the edge of a [P] frame is removed;
     rectangles that do not cross (disjoint, or one inside the other) stay;
  2. the removed rectangle's title text stays where it is, as a plain note; if it overlaps a [P] title, it is moved by the
     smallest step (5-unit grid, nearest position first) that clears every [P] title, every other text, every wire and every device symbol;
  3. the sheet is netlisted with xschem before and after: the two netlists must be identical.
A [P] frame is a 'P 10 5 ...' line followed by a 'T {[P] ...}' line (as draw_frames.py writes them). Deterministic and
idempotent: a second run finds nothing to remove. --check reports and writes nothing (the crossing check over all sheets).
Text extents are estimated (xschem vector font: about 26 x size units per character, 70 x size units high).
Usage: python3 scripts/g2slot/drop_crossing_frames.py [--check]"""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
import xs
from check_sheets import SHEETS

CW, CH = 26.0, 70.0


def rect(line):
    v = list(map(float, re.match(r"P 10 5 (.*?) \{", line).group(1).split()))
    return min(v[0::2]), min(v[1::2]), max(v[0::2]), max(v[1::2])


def crosses(a, b):
    ov = a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]
    cont = lambda p, q: p[0] <= q[0] and p[1] <= q[1] and p[2] >= q[2] and p[3] >= q[3]
    return ov and not cont(a, b) and not cont(b, a)


def text_box(line):
    m = re.match(r"T \{(.*?)\} (\S+) (\S+) (\S+) (\S+) (\S+) (\S+)", line, re.S)
    s, x, y, sy = m.group(1), float(m.group(2)), float(m.group(3)), float(m.group(7))
    n = max(len(t) for t in s.split("\n"))
    return x, y, x + CW * sy * n, y + CH * sy * (s.count("\n") + 1)


def wires(L):
    """wire segments as thin boxes"""
    out = []
    for l in L:
        if l.startswith("N "):
            x1, y1, x2, y2 = map(float, l.split()[1:5])
            out.append((min(x1, x2) - 1, min(y1, y2) - 1, max(x1, x2) + 1, max(y1, y2) + 1))
    return out


def instances(L):
    """device instances (not labels / pins / title) as boxes around symbol and its text (rot 0: about -40 .. +80 in x,
    -45 .. +45 in y; rotated symbols get the square of that)"""
    out = []
    for l in L:
        m = re.match(r"C \{([^}]*)\} (\S+) (\S+) (\S+)", l)
        if m and not re.search(r"(lab_pin|lab_wire|ipin|opin|iopin|title|gnd|vdd)\.sym$", m.group(1)):
            x, y, r = float(m.group(2)), float(m.group(3)), int(float(m.group(4)))
            out.append((x - 40, y - 45, x + 80, y + 45) if r % 2 == 0 else (x - 80, y - 80, x + 80, y + 80))
    return out


def overlap(a, b):
    return a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]


def move_text(line, dx, dy):
    m = re.match(r"(T \{.*?\} )(\S+) (\S+)( .*)", line, re.S)
    return f"{m.group(1)}{float(m.group(2)) + dx:g} {float(m.group(3)) + dy:g}{m.group(4)}"


def analyse(text):
    L = text.split("\n")
    pidx = {i for i, l in enumerate(L) if l.startswith("P 10 5 ") and i + 1 < len(L) and L[i + 1].startswith("T {[P]")}
    pbox = [rect(L[i]) for i in sorted(pidx)]
    ptitle = [text_box(L[i + 1]) for i in sorted(pidx)]
    others = [i for i, l in enumerate(L) if l.startswith("P 10 5 ") and i not in pidx]
    texts = [i for i, l in enumerate(L) if l.startswith("T {") and not l.startswith("T {[P]")]
    drop = []
    for i in others:
        b = rect(L[i])
        hit = [p for p in pbox if crosses(b, p)]
        if hit:
            # its title block: the plain texts anchored in the band just above its top edge (x from 60 left of the frame
            # to its right edge, y up to 80 above the top edge and 10 below it); the title is the '[x] ...' one among them
            band = [j for j in texts if b[0] - 60 <= text_box(L[j])[0] <= b[2] and b[1] - 80 <= text_box(L[j])[1] <= b[1] + 10]
            # one '[x]' title per frame (the one nearest its left edge; another frame's title in the band is not moved)
            br = sorted((j for j in band if L[j].startswith("T {[")), key=lambda j: abs(text_box(L[j])[0] - b[0]))
            blk = [j for j in band if not L[j].startswith("T {[")] + br[:1]
            drop.append((i, b, blk, hit))
    pp = [(a, b) for k, a in enumerate(pbox) for b in pbox[k + 1:] if crosses(a, b)]
    return L, drop, ptitle, pp


def main(check_only):
    total, report = 0, []
    for sch, _, cell in SHEETS:
        path = os.path.join(xs.ROOT, sch)
        text = open(path).read()
        L, drop, ptitle, pp = analyse(text)
        total += len(drop) + len(pp)
        report.append(f"{cell}: {len(drop)} crossing frame(s){', ' + str(len(pp)) + ' [P]/[P] crossing(s)' if pp else ''}")
        for a, b in pp:
            report.append(f"    [P] {a} crosses [P] {b}")
        if not drop or check_only:
            for i, b, blk, hit in drop:
                report.append(f"    crosses: {b} title block {[L[j][:50] for j in blk]}")
            continue
        before = open(xs.xschem_netlist(path)).read()
        new = list(L)
        for i, b, blk, hit in drop:
            new[i] = None
            note = ""
            boxes = [text_box(L[j]) for j in blk]
            if any(overlap(tb, p) for tb in boxes for p in ptitle):
                # the moved note must also stay clear of every other text and every wire (not only of the [P] titles)
                obst = ptitle + [text_box(L[k]) for k in range(len(L)) if L[k].startswith("T {") and k not in blk
                                 and not L[k].startswith("T {[P]")] + wires(L) + instances(L)
                cands = sorted(((dx, dy) for dx in range(-300, 301, 5) for dy in range(-150, 151, 5)),
                               key=lambda d: (abs(d[0]) + abs(d[1]), abs(d[1]), d))
                for dx, dy in cands:
                    if not any(overlap((tb[0] + dx, tb[1] + dy, tb[2] + dx, tb[3] + dy), p) for tb in boxes for p in obst):
                        for j in blk:
                            new[j] = move_text(L[j], dx, dy)
                        note = f"; note block ({len(blk)} line(s)) moved by ({dx}, {dy})"
                        break
            tl = [re.match(r"T \{(.*?)\}", L[j], re.S).group(1).replace("\n", " ") for j in blk]
            title = next((t for t in tl if t.startswith("[")), tl[0] if tl else "(no title)")
            report.append(f"    removed P {b[0]:g},{b[1]:g} .. {b[2]:g},{b[3]:g}  title '{title}' kept as a note{note}")
        open(path, "w").write("\n".join(x for x in new if x is not None))
        after = open(xs.xschem_netlist(path)).read()
        hdr = lambda t: "\n".join(l for l in t.split("\n") if not l.startswith("**"))
        same = hdr(before) == hdr(after)
        report.append(f"    netlist before / after: {'IDENTICAL' if same else 'DIFFERENT'}")
        total += not same
        if analyse(open(path).read())[1]:
            report.append("    ERROR: crossings left after the edit"); total += 1
    print("\n".join(report))
    print(f"{'crossing check' if check_only else 'drop_crossing_frames'}: {total} {'crossing(s)' if check_only else 'crossing(s) handled / problem(s)'} over {len(SHEETS)} sheets")
    return 0


if __name__ == "__main__":
    sys.exit(main("--check" in sys.argv[1:]))
