"""Primitive frames [P] from l2-slot's list on the g2-slot sheets (coordinator 2026-12-03 04:24 / 05:26: draw l2-slot's
claude/l2-slot 7c94103e list, docs/migration/l2-slot/frames/<sheet>.frames, on this tree; l2-slot's files are only read).

The list was made on the sheets of g2-slot fd5d2c48 (frames.json: sheets_commit). For every frame this script
  1. finds the instances it encloses on the fd5d2c48 sheet (instance origin inside the rectangle; labels and pins skipped),
  2. finds where those instances are on the current sheet; if they all moved by one common (dx, dy), the rectangle and
     its text move by that offset (only slot_16 moved: the s2d_slot column of 2026-12-03); differing offsets are an error,
  3. checks that the rectangle encloses exactly the same instances on the current sheet,
  4. reports every edge crossing with a frame already on the sheet ([D] dummies, function frames [S] [C] [E] ...).
The frames are appended to the sheet (graphics only, after removing [P] frames from an earlier run), and the sheet is
netlisted with xschem before and after: the two netlists must be identical.
Usage: python3 scripts/g2slot/draw_frames.py [--check]   (--check: report, write nothing)"""
import json, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
import xs

LIST = "0ac80fac"                      # claude/l2-slot (7c94103e rerun on 6d458b1e: l2s_rbus holds the RR dummies)
FDIR = "docs/migration/l2-slot/frames"


def git_show(rev, path):
    return subprocess.run(["git", "show", f"{rev}:{path}"], cwd=xs.ROOT, capture_output=True, text=True, check=True).stdout


def instances(sch_text):
    out = {}
    for m in re.finditer(r"^C \{([^}]*)\} (\S+) (\S+) \S+ \S+ \{[^}]*?name=(\S+?)[\s}]", sch_text, re.M):
        sym = m.group(1)
        if re.search(r"(lab_pin|lab_wire|ipin|opin|iopin|title|gnd|vdd)\.sym$", sym):
            continue
        out[m.group(4)] = (float(m.group(2)), float(m.group(3)))
    return out


def rect(poly):
    v = list(map(float, re.match(r"P 10 5 (.*?) \{", poly).group(1).split()))
    return min(v[0::2]), min(v[1::2]), max(v[0::2]), max(v[1::2])


def inside(box, ins):
    return sorted(n for n, (x, y) in ins.items() if box[0] <= x <= box[2] and box[1] <= y <= box[3])


def frames_on(sch_text):
    """existing dashed frames (not [P]) with their titles: list of (box, title)"""
    boxes = [rect(l) for l in sch_text.split("\n") if l.startswith("P 10 5 ") and "{dash=" in l]
    titles = [(float(m.group(2)), float(m.group(3)), m.group(1)) for m in re.finditer(r"^T \{(\[[^\]]+\][^}]*)\} (\S+) (\S+) ", sch_text, re.M)]
    out = []
    for b in boxes:
        t = min(titles, key=lambda t: abs(t[0] - b[0] - 5) + abs(t[1] - b[1] + 20), default=(0, 0, "?"))
        out.append((b, t[2] if abs(t[0] - b[0] - 5) + abs(t[1] - b[1] + 20) < 30 else "(untitled frame)"))
    return out


def crosses(a, b):
    """edges of a and b cross: they overlap, and neither contains the other"""
    ov = a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]
    cont = lambda p, q: p[0] <= q[0] and p[1] <= q[1] and p[2] >= q[2] and p[3] >= q[3]
    return ov and not cont(a, b) and not cont(b, a)


def shift(line, dx, dy):
    if line.startswith("P "):
        head, coords, tail = re.match(r"(P 10 5 )(.*?)( \{.*)", line).groups()
        v = list(map(float, coords.split()))
        v = [c + (dx if i % 2 == 0 else dy) for i, c in enumerate(v)]
        return head + " ".join(f"{c:g}" for c in v) + tail
    m = re.match(r"(T \{[^}]*\} )(\S+) (\S+)( .*)", line)
    return f"{m.group(1)}{float(m.group(2)) + dx:g} {float(m.group(3)) + dy:g}{m.group(4)}"


def main(check_only=False):
    meta = json.loads(git_show(LIST, f"{FDIR}/frames.json"))
    base = meta["sheets_commit"]
    by_sheet = {}
    for f in meta["frames"]:
        by_sheet.setdefault(f["file"], []).append(f)
    total_err, report = 0, []
    for path, frs in by_sheet.items():
        cur_text = open(os.path.join(xs.ROOT, path)).read()
        old_i, cur_i = instances(git_show(base, path)), instances(cur_text)
        existing = frames_on(re.sub(r"^(P 10 5 .*\n)(?=T \{\[P\])|^T \{\[P\].*\n", "", cur_text, flags=re.M))
        lines, errs, notes = [], [], []
        for f in frs:
            box = rect(f["polygon"])
            members = inside(box, old_i)
            if not members:
                errs.append(f"{f['label']}: encloses no instance on the {base} sheet")
                continue
            d = {(round(cur_i[n][0] - old_i[n][0], 3), round(cur_i[n][1] - old_i[n][1], 3)) for n in members if n in cur_i}
            if any(n not in cur_i for n in members) or len(d) != 1:
                errs.append(f"{f['label']}: instances {members} missing or moved apart on the current sheet ({sorted(d)})")
                continue
            dx, dy = d.pop()
            poly, text = shift(f["polygon"], dx, dy), shift(f["text"], dx, dy)
            nbox = rect(poly)
            now = inside(nbox, cur_i)
            if now != members:
                errs.append(f"{f['label']}: encloses {now} on the current sheet, {members} on {base}")
                continue
            if (dx, dy) != (0, 0):
                notes.append(f"{f['label']} moved by ({dx:g}, {dy:g}) with its instances {members}")
            for eb, et in existing:
                if crosses(nbox, eb):
                    notes.append(f"{f['label']} {nbox} crosses the existing frame {et} {eb}")
            lines += [poly, text]
        total_err += len(errs)
        cell = os.path.basename(path)[:-4]
        report.append(f"{cell}: {len(frs)} frames, {len(errs)} error(s)")
        report += ["    ERROR " + e for e in errs] + ["    " + n for n in notes]
        if errs or check_only:
            continue
        before = open(xs.xschem_netlist(os.path.join(xs.ROOT, path))).read()
        stripped = re.sub(r"^P 10 5 .*\n(?=T \{\[P\])|^T \{\[P\].*\n", "", cur_text, flags=re.M)
        new_text = stripped.rstrip("\n") + "\n" + "\n".join(lines) + "\n"
        open(os.path.join(xs.ROOT, path), "w").write(new_text)
        after = open(xs.xschem_netlist(os.path.join(xs.ROOT, path))).read()
        strip_hdr = lambda t: "\n".join(l for l in t.split("\n") if not l.startswith("**"))
        same = strip_hdr(before) == strip_hdr(after)
        report.append(f"    netlist before / after the frames: {'IDENTICAL' if same else 'DIFFERENT'}")
        total_err += not same
    print("\n".join(report))
    print(f"frames from claude/l2-slot {LIST} (sheets_commit {base}): {len(meta['frames'])} frames, {total_err} error(s)")
    return 1 if total_err else 0


if __name__ == "__main__":
    sys.exit(main("--check" in sys.argv[1:]))
