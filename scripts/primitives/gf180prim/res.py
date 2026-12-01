# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""High-Rs poly resistor segments (ppolyf_u_1k, 1 kOhm/sq) and series strings of them.

The geometry around the resistor body copies the PDK PCell `ppolyf_u_high_Rs_resistor` (5/6V variant), which is
DRC clean, relative to the body (RES_MK box, L x W): poly head 0.64 um beyond the body, one contact column per
head, SAB 0.10 beyond the body in length and 0.28 in width, Pplus heads overlapping the SAB by 0.10, RESISTOR
(62/0) 0.40 around the poly. Unlike the PCell, no substrate tap is drawn per segment: the caller's p+ guard ring
is the substrate contact (the resistor's third terminal, SUB).

With `hv=True` the segment is covered by Dualgate and the LVS deck extracts `ppolyf_u_1k_6p0` (the 6 V model);
without, `ppolyf_u_1k`. The deck's sheet value is 1000 ohm/sq; R = 1000 * L / W.
"""
from dataclasses import dataclass

from . import tech, route
from .geom import Box

R = tech.R
HEAD = 0.64        # poly beyond the body (PCell)
CO_X = 0.07        # contact column starts 0.07 inside the poly end (CO.3)
SAB_L = 0.10       # SAB beyond the body in length (PCell)
PP_HEAD = 0.82     # Pplus from the body edge outwards (PCell: 0.82; overlaps SAB by 0.10)
PP_W = 0.18        # Pplus beyond the poly in width (PCell)


@dataclass
class Segment:
    body: Box      # RES_MK box (the resistor body, L x W)
    head_a: Box    # Metal1 pad of the left (or bottom) head
    head_b: Box    # Metal1 pad of the right (or top) head
    outline: Box   # RESISTOR layer box (everything of the segment)

    @property
    def model(self):
        return None


def segment(b, x0, y0, length, width, hv=True, draw_marker_layers=True):
    """One horizontal segment with its body from (x0, y0) to (x0+length, y0+width). Returns a Segment."""
    if width < R["hres_w_min"] - 1e-9:
        raise ValueError("HRES.2: width below 1 um")
    x0, y0 = tech.snap(x0), tech.snap(y0)
    length, width = tech.snap(length), tech.snap(width)
    body = Box(x0, y0, x0 + length, y0 + width)
    poly = b.box("poly", Box(x0 - HEAD, y0, x0 + length + HEAD, y0 + width))
    b.box("res_mk", body)
    b.box("sab", Box(x0 - SAB_L, y0 - R["hres_sab_enc_w"], x0 + length + SAB_L, y0 + width + R["hres_sab_enc_w"]))
    b.box("pplus", Box(x0 - PP_HEAD, y0 - PP_W, x0, y0 + width + PP_W))
    b.box("pplus", Box(x0 + length, y0 - PP_W, x0 + length + PP_HEAD, y0 + width + PP_W))
    outline = poly.grow(R["hres_res_enc"])
    if draw_marker_layers:
        b.box("resistor", outline)
        if hv:
            b.box("dualgate", outline)
    heads = []
    for xe, sgn in ((poly.x1, +1), (poly.x2, -1)):
        cx1 = xe + sgn * CO_X
        cx2 = cx1 + sgn * R["co_w"]
        cxa, cxb = min(cx1, cx2), max(cx1, cx2)
        route.cut_array(b, Box(cxa, y0, cxb, y0 + width), "contact", R["co_w"], R["co_s"], 0.0, enc_y=R["co_enc_poly"])
        heads.append(b.box("m1", Box(cxa - R["m1_enc_co"], y0, cxb + R["m1_enc_co"], y0 + width)))
    return Segment(body, heads[0], heads[1], outline)


def string(b, x0, y0, n, length, width, space=1.0, hv=True, merge_markers=True):
    """n segments stacked upwards with `space` between bodies, joined in series as a serpentine on Metal1.

    Returns (segments, end_a, end_b): end_a = left head of the first segment, end_b = free head of the last one.
    Series joins alternate between the right and the left side. space >= HRES.3 (0.4 um); default 1.0 um.
    """
    segs = []
    for i in range(n):
        segs.append(segment(b, x0, y0 + i * (width + space), length, width, hv=hv))
    for i in range(n - 1):
        a, c = segs[i], segs[i + 1]
        pa, pc = (a.head_b, c.head_b) if i % 2 == 0 else (a.head_a, c.head_a)
        b.box("m1", Box(pa.x1, pa.y1, pa.x2, pc.y2))
    end_a = segs[0].head_a
    # joins alternate right (i even) / left (i odd); the last join (i = n-2) uses one head of the last segment,
    # its other head is the free end: left for an even n, right for an odd n.
    end_b = segs[-1].head_a if n % 2 == 0 else segs[-1].head_b
    if merge_markers:
        # HRES.1: RESISTOR (62/0) shapes closer than 0.4 um must be merged; the per-segment outlines of a string
        # leave gaps of (space - 0.8 um), so the string gets one box around all of them (and Dualgate likewise).
        allb = Box.around(*[s.outline for s in segs])
        b.box("resistor", allb)
        if hv:
            b.box("dualgate", allb)
        for ly in ("resistor", "dualgate", "sab"):
            b.merge_layer(ly)
    return segs, end_a, end_b


def resistance(length, width, n=1, sheet=1000.0):
    return sheet * length / width * n
