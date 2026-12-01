# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Guard rings: p+ substrate ring (ptap) and n+ tap ring in an n-well (ntap), densely contacted, on Metal1.

ring(b, inner, kind, ...) draws a rectangular ring whose *inner* COMP edge is `inner` grown by `space`.
Each side can be left out (`sides`, a subset of "nsew"), so the integration session can open a ring where
neighbours share one. The ring's Metal1 covers its COMP; a `strap_m2=True` ring also gets Metal2 on top with vias
(handy where Metal1 must cross under nothing). Returns a dict with the COMP boxes per side, the outer box, the
inner free box and the well box (for ntap).

For an n-well ring the caller usually wants the n-well to cover the ring and everything inside it: pass
`well=True` (default for ntap) and the ring draws nwell = outer box grown by DF.4d_MV (0.16 um).
"""
from . import tech, route
from .geom import Box

R = tech.R


def ring(b, inner, kind="ptap", width=0.60, space=0.80, sides="nsew", well=None, strap_m2=False,
         implant_enc=None):
    """kind: "ptap" (p+ COMP, Pplus; substrate or p-well tie) or "ntap" (n+ COMP, Nplus; n-well tie).

    inner: box the ring must surround; space: from `inner` to the ring's inner COMP edge;
    width: COMP width of the ring (>= 0.36 um for one contact column; 0.60 default leaves margin).
    """
    if kind not in ("ptap", "ntap"):
        raise ValueError("kind ptap or ntap")
    well = (kind == "ntap") if well is None else well
    imp = "pplus" if kind == "ptap" else "nplus"
    ienc = R["imp_enc_comp"] if implant_enc is None else implant_enc
    w = tech.snap_up(width)
    i = inner.grow(space).snapped_out()
    o = i.grow(w)
    boxes = {}
    # the north and south bars span the full outer width; east and west fill in between
    if "n" in sides:
        boxes["n"] = Box(o.x1, i.y2, o.x2, o.y2)
    if "s" in sides:
        boxes["s"] = Box(o.x1, o.y1, o.x2, i.y1)
    if "e" in sides:
        boxes["e"] = Box(i.x2, o.y1 if "s" in sides else i.y1, o.x2, o.y2 if "n" in sides else i.y2)
    if "w" in sides:
        boxes["w"] = Box(o.x1, o.y1 if "s" in sides else i.y1, i.x1, o.y2 if "n" in sides else i.y2)
    for s, bx in boxes.items():
        b.box("comp", bx)
        b.box(imp, bx.grow(ienc))
        b.box("m1", bx)
        # contacts: along the side, excluding the corners already covered by the north/south bars
        cb = bx
        if s in "ew":
            y1 = i.y1 if "s" in sides else bx.y1
            y2 = i.y2 if "n" in sides else bx.y2
            cb = Box(bx.x1, y1, bx.x2, y2)
        route.contacts(b, cb)
        if strap_m2:
            b.box("m2", bx)
            if s in "ns":
                route.vias(b, bx, "m1", "m2")
            else:
                route.vias(b, Box(bx.x1, i.y1, bx.x2, i.y2), "m1", "m2")
    for ly in ("comp", imp, "m1") + (("m2",) if strap_m2 else ()):
        b.merge_layer(ly)
    res = {"sides": boxes, "outer": o, "inner": i, "kind": kind}
    if well:
        res["well"] = b.box("nwell", o.grow(R["nw_enc_ncomp"] + 0.04))
    res["extent"] = res.get("well", o).union(o.grow(ienc))
    return res
