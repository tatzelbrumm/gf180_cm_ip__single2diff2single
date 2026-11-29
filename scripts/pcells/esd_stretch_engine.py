# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Template-stretch engine for the ESD cells of gf180mcu_ocd_io. Pure Python, integer database units, no klayout.

A template is the flattened geometry of a reference cell (refdata/<cell>.json.gz, made by extract_refdata.py).
A cell of another size is made by stretching the template along cut lines:

  stretch(geo, axis, c, delta): every vertex with coordinate > c moves by delta along the axis. Shapes that cross
  the cut line get longer or shorter, shapes beyond it move. With delta = 0 nothing changes, so a template with all
  parameters at their reference values is the reference cell, shape for shape.

Contacts and vias have a fixed size, so they are not stretched: boxes beyond the cut move, and where the cut passes
through a regular row the gap that opens is filled at the row's own pitch (when shrinking, boxes in the removed band
go, and one more if the seam would become tighter than the pitch).

A shrink is refused if a polygon vertex lies in the band that would be removed: the band must be plain.
"""
import gzip, json, copy


class StretchError(ValueError):
    pass


def load(path):
    with gzip.open(path, "rb") as f:
        d = json.loads(f.read().decode())
    d["layers"] = {k: [{"hull": [tuple(p) for p in q["hull"]], "holes": [[tuple(p) for p in h] for h in q["holes"]]}
                       for q in v] for k, v in d["layers"].items()}
    d["cuts"] = {k: [tuple(b) for b in v] for k, v in d["cuts"].items()}
    d["texts"] = {k: [tuple(t) for t in v] for k, v in d["texts"].items()}
    return d


def _mv(p, a, c, delta):
    return (p[0] + delta, p[1]) if (a == 0 and p[0] > c) else ((p[0], p[1] + delta) if (a == 1 and p[1] > c) else p)


def stretch(geo, axis, c, delta, skip_layers=()):
    """Return a new geometry stretched by delta (database units, may be negative) at the cut line axis = c."""
    if delta == 0:
        return geo
    a = 0 if axis == "x" else 1
    out = copy.copy(geo)
    out["layers"] = {}; out["cuts"] = {}; out["texts"] = {}
    for k, polys in geo["layers"].items():
        if k in skip_layers:
            out["layers"][k] = polys; continue
        new = []
        for q in polys:
            if delta < 0:
                for p in q["hull"] + [x for h in q["holes"] for x in h]:
                    if c + delta < p[a] <= c:
                        raise StretchError(f"layer {k}: vertex at {p} lies in the band removed at {axis}={c} by {delta}")
            new.append({"hull": [_mv(p, a, c, delta) for p in q["hull"]],
                        "holes": [[_mv(p, a, c, delta) for p in h] for h in q["holes"]]})
        out["layers"][k] = new
    for k, boxes in geo["cuts"].items():
        if k in skip_layers:
            out["cuts"][k] = boxes; continue
        rows = {}
        for (x, y, w, h) in boxes:
            pos, other = (x, y) if a == 0 else (y, x)
            rows.setdefault((other, w, h), []).append(pos)
        new = []
        for (other, w, h), plist in rows.items():
            plist.sort(); size = w if a == 0 else h
            below = [p for p in plist if p <= c]; above = [p for p in plist if p > c]
            pm = min((b2 - b1 for b1, b2 in zip(plist, plist[1:])), default=None)
            # the cut passes through a regular row only if its two neighbours are at the row pitch and close together
            same_run = bool(below and above and pm and (above[0] - below[-1]) * 2 <= 3 * pm and (above[0] - below[-1]) <= 4 * size)
            pitch = (above[0] - below[-1]) if same_run else None
            if delta < 0:
                below = [p for p in below if p + size <= c + delta]      # nothing that reaches into the removed band stays
            above = [p + delta for p in above]
            if same_run and below and above:
                if delta > 0:
                    y = below[-1] + pitch
                    while y + pitch <= above[0]:
                        below.append(y); y += pitch
                elif above[0] - below[-1] < pitch:
                    above = above[1:]
            elif delta < 0 and below and above and above[0] - below[-1] < size + (pm - size if pm else 0):
                above = above[1:]
            for p in below + above:
                new.append((p, other, w, h) if a == 0 else (other, p, w, h))
        out["cuts"][k] = sorted(new)
    for k, tl in geo["texts"].items():
        out["texts"][k] = [(s, x + delta if (a == 0 and x > c) else x, y + delta if (a == 1 and y > c) else y) for (s, x, y) in tl]
    return out


def _gaps(geo, a, lo, hi):
    """Vertex-free intervals of the polygon layers along the axis inside [lo, hi], widest first."""
    vs = {lo, hi}
    for polys in geo["layers"].values():
        for q in polys:
            for p in q["hull"]:
                if lo < p[a] < hi:
                    vs.add(p[a])
            for h in q["holes"]:
                for p in h:
                    if lo < p[a] < hi:
                        vs.add(p[a])
    vs = sorted(vs)
    return sorted(((v1 - v0, v0, v1) for v0, v1 in zip(vs, vs[1:])), reverse=True)


def auto_stretch(geo, axis, lo, hi, delta, keep=1000, grid=5):
    """Stretch by delta inside the range [lo, hi] of the axis, choosing the cut lines.

    Growing: one cut in the middle of the widest vertex-free interval. Shrinking: the amount is taken from the
    vertex-free intervals, widest first; each keeps at least `keep` (so no sliver and no tight spacing is made) and
    the removed band sits in the middle of its interval. Refused if the intervals do not hold the amount.
    Returns (geometry, list of (cut, delta) used)."""
    a = 0 if axis == "x" else 1
    if delta == 0:
        return geo, []
    gaps = _gaps(geo, a, lo, hi)
    if delta > 0:
        size, v0, v1 = gaps[0]
        c = ((v0 + v1) // 2) // grid * grid
        return stretch(geo, axis, c, delta), [(c, delta)]
    need = -delta; plan = []
    for size, v0, v1 in gaps:
        take = min(need, (size - keep) // grid * grid)
        if take > 0:
            c = (v1 - (size - take) // 2) // grid * grid
            plan.append((c, -take)); need -= take
        if need == 0:
            break
    if need:
        raise StretchError(f"cannot shrink by {-delta / 1000:g} um along {axis}: the plain stretches of the template hold only "
                           f"{(-delta - need) / 1000:g} um (each keeps {keep / 1000:g} um)")
    for c, d in sorted(plan, reverse=True):          # from the far end, so that earlier cuts stay where they are
        geo = stretch(geo, axis, c, d)
    return geo, sorted(plan, reverse=True)


def drop_layers(geo, keys):
    out = copy.copy(geo)
    out["layers"] = {k: v for k, v in geo["layers"].items() if k not in keys}
    out["cuts"] = {k: v for k, v in geo["cuts"].items() if k not in keys}
    out["texts"] = {k: v for k, v in geo["texts"].items() if k not in keys}
    return out


def bbox(geo):
    xs, ys = [], []
    for polys in geo["layers"].values():
        for q in polys:
            xs += [p[0] for p in q["hull"]]; ys += [p[1] for p in q["hull"]]
    for boxes in geo["cuts"].values():
        for (x, y, w, h) in boxes:
            xs += [x, x + w]; ys += [y, y + h]
    return (min(xs), min(ys), max(xs), max(ys))


def boxes_of(geo, key):
    """The polygons of a layer that are plain rectangles, as (x0, y0, x1, y1)."""
    out = []
    for q in geo["layers"].get(key, []):
        if len(q["hull"]) == 4 and not q["holes"]:
            xs = sorted({p[0] for p in q["hull"]}); ys = sorted({p[1] for p in q["hull"]})
            if len(xs) == 2 and len(ys) == 2:
                out.append((xs[0], ys[0], xs[1], ys[1]))
    return out
