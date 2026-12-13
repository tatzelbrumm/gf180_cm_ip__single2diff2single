#!/usr/bin/env python3
"""Analog band S of slot_16 (owner 13 Dec 09:38: option (a), "all 7 lines, with the Metal1 crossings under the vss
Metal2 plane"; plan: docs/migration/l2-slot/render/slot_plan_v2.png, 27b4cefa).

The seven harness analog lines ibias0, ibias1, vbias, analog_bus0..3 run from the wrapper's east-edge pins as one
shielded bundle: 1.0 um Metal3 lines, 1.0 um pitch-1.4 Metal3 vss guards between and beside them (every gap filled),
a vss Metal2 plane below and a vss Metal4 plane above, guards via-tied to both planes. Path: west from the pins, north
at x 1150.65 .. 1171.25 (east of the art window), west at y 377.15 .. 397.75 (under the vdd_5v0 trunk, above papst),
south down the gap x 346.35 .. 366.95 between bias_dist_pd and the switch matrix.

Exits (the router makes the last hops and every crossing; the band is a router keep-out on Metal2 / Metal3 only, so
routes cross it on Metal1, under the vss Metal2 plane):
  ibias1 / ibias0 end at y 246.05 / 243.95 beside bias_dist_pd's iin pins: Metal3 -> Via2 -> Metal2 pad (cut out of
  the plane) -> Via1 -> Metal1, west under the bus lines to x 344.05 (outside the band) -> Via1 -> Metal2 terminal
  (cell p3_bsi), from where the router takes them to the iin pins (a Metal1 terminal inside the band was not
  reachable: the router's pin access climbs to Metal2 / Metal3).
  vbias, analog_bus0..3 end below the band (y 47.95, cell p3_bsb, Metal3 terminals); the router takes them to the
  matrix's west-edge pins (slot y 24.85 .. 30.45).
The Metal4 plane is cut where another supply's Metal4 crosses (the matrix's vdd_5v0 strap, PLANE_CUTS) and around the
papst strap; Metal4 straps from the top segment into the vss_5v0 trunk tie the planes and guards to vss_5v0.

Track order follows the bundle (left to right in the direction of travel from the pins): guard, vbias, guard, ibias0,
guard, ibias1, guard, analog_bus3, guard, analog_bus2, guard, analog_bus1, guard, analog_bus0, guard.
"""
import klayout.db as db

DBU = 0.001
W_LINE, SPACE, PITCH = 1.0, 0.4, 1.4
ORDER = ["vbias", "ibias0", "ibias1", "analog_bus3", "analog_bus2", "analog_bus1", "analog_bus0"]
NTRK = 2 * len(ORDER) + 1                     # 15 tracks, guards at even j
WIDTH = (NTRK - 1) * PITCH + W_LINE           # 20.6
# bundle edges (track centres on the router grid 0.35 + 0.7 k where the router meets them)
XV0 = 1151.15                                  # east vertical: track j centre x = XV0 + 1.4 j (j = 0 west)
YT0 = 377.65                                   # top segment: track j centre y = YT0 + 1.4 j (j = 0 south)
XD0 = 366.45                                   # drop: track j centre x = XD0 - 1.4 j (j = 0 east)
PIN_X0 = 1268.0                                # pin zone: lines as tall as the wrapper pins east of here
STUB_Y = (176.0, 206.75)                       # stub envelope (y)
EXIT_Y = {"ibias1": 246.05, "ibias0": 243.95}   # ibias exits (on the grid); ibias0's Metal1 run passes below ibias1's pad
X_TERM = 344.05                                # ibias terminals (Metal2), west of the band (west edge 346.35), on the grid
END_Y, LAND_Y = 50.45, 47.95                   # envelope end of the drop; bus / vbias terminals (Metal3, on the grid)
EXITS = {"ibias0", "ibias1"}
PLANE_CUTS = [(346.0, 185.2, 367.3, 187.4)]    # Metal4: the matrix's vdd_5v0 strap (y 185.8 .. 186.8) crosses the drop
PAPST_CUT = (536.0, 543.2)                     # Metal4: the papst plate's vss strap (x 536.6 .. 542.6) crosses the top
V4_STRAPS = [x for x in range(360, 1150, 60) if not (530 <= x <= 546)]   # Metal4 straps into the vss_5v0 trunk
TRUNK_VSS = (400.0, 412.2)
LAY = {"M1": (34, 0), "M2": (36, 0), "M3": (42, 0), "M4": (46, 0), "V1": (35, 0), "V2": (38, 0), "V3": (40, 0),
       "M1L": (34, 10), "M3L": (42, 10)}


def um(v):
    return int(round(v / DBU))


def box(x0, y0, x1, y1):
    return db.Box(um(min(x0, x1)), um(min(y0, y1)), um(max(x0, x1)), um(max(y0, y1)))


def env_boxes():
    """the bundle's envelope: stub, east vertical, top segment, drop (slot um)"""
    xw, xe = XD0 - (NTRK - 1) * PITCH - W_LINE / 2, XD0 + W_LINE / 2
    return [(XV0 - W_LINE / 2, STUB_Y[0], PIN_X0 - SPACE, STUB_Y[1]),
            (XV0 - W_LINE / 2, STUB_Y[0], XV0 + (NTRK - 1) * PITCH + W_LINE / 2, YT0 + (NTRK - 1) * PITCH + W_LINE / 2),
            (xw, YT0 - W_LINE / 2, XV0 + (NTRK - 1) * PITCH + W_LINE / 2, YT0 + (NTRK - 1) * PITCH + W_LINE / 2),
            (xw, END_Y, xe, YT0 + (NTRK - 1) * PITCH + W_LINE / 2)]


def signal_paths(pins):
    """{net: [points]} the centre line of each signal, rectilinear, and its pin box (wrapper)"""
    out = {}
    for k, n in enumerate(ORDER):
        j = 2 * k + 1
        bb = pins[n]
        yc = round(round((bb.bottom + bb.top) / 2 / 0.005) * 0.005, 3)
        xv, yt, xd = XV0 + PITCH * j, YT0 + PITCH * j, XD0 - PITCH * j
        yend = EXIT_Y[n] if n in EXITS else LAND_Y
        out[n] = [(PIN_X0, yc), (xv, yc), (xv, yt), (xd, yt), (xd, yend)]
    return out


def path_region(pts, w):
    r = db.Region()
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        r.insert(box(min(x0, x1) - w / 2, min(y0, y1) - w / 2, max(x0, x1) + w / 2, max(y0, y1) + w / 2))
    return r.merged()


def via_array(b, enc=0.06, pitch=0.62, size=0.26):
    x1, y1, x2, y2 = b[0] + enc, b[1] + enc, b[2] - enc, b[3] - enc
    if x2 - x1 < size or y2 - y1 < size:
        return []
    nx, ny = int((x2 - x1 - size) / pitch + 1e-9) + 1, int((y2 - y1 - size) / pitch + 1e-9) + 1
    g = lambda v: round(round(v / 0.005) * 0.005, 3)  # noqa: E731   (0.005 um manufacturing grid)
    ox = g(x1 + (x2 - x1 - (size + pitch * (nx - 1))) / 2)
    oy = g(y1 + (y2 - y1 - (size + pitch * (ny - 1))) / 2)
    return [(g(ox + i * pitch), g(oy + k * pitch), g(ox + i * pitch + size), g(oy + k * pitch + size))
            for i in range(nx) for k in range(ny)]


def geometry(pins):
    """Regions (dbu 0.001) per layer: signals (M3, by net), guards (M3), planes (M2, M4), vias, exit pads, terminals;
    plus the keep-out boxes for the router (M2 / M3) and the Metal4 straps into the vss trunk (for supplies())"""
    env = db.Region()
    for b in env_boxes():
        env.insert(box(*b))
    env.merge()
    sig = {}
    for n, pts in signal_paths(pins).items():
        r = path_region(pts, W_LINE)
        bb = pins[n]                                  # the pin zone: as tall as the wrapper pin, up to its east end
        r.insert(box(PIN_X0 - W_LINE / 2, bb.bottom, bb.right, bb.top))
        sig[n] = r.merged()
    allsig = db.Region()
    for r in sig.values():
        allsig += r
    guards = (env - allsig.sized(um(SPACE))).merged()
    guards = guards.sized(-um(0.15)).sized(um(0.15)) & env       # no slivers below 0.3 um
    # ibias exits: Metal2 pad (1.0 x 1.4 under the line end) cut out of the plane, Via2 above it, Via1 below, a
    # Metal1 run west under the band to X_TERM, Via1 up to a Metal2 terminal pad outside the band
    m2pads, m1pads, v1, v2, term_m2, m2term, keep_m1 = db.Region(), db.Region(), [], [], {}, db.Region(), []
    for n, pts in signal_paths(pins).items():
        if n not in EXITS:
            continue
        x, y = pts[-1]
        pad = (x - 0.5, y - 0.7, x + 0.5, y + 0.7)
        m2pads.insert(box(*pad))
        m1pads.insert(box(*pad))
        v2 += via_array(pad)
        v1 += via_array(pad)
        run = (X_TERM - 0.5, y - 0.3, x, y + 0.3)
        tpad = (X_TERM - 0.5, y - 0.5, X_TERM + 0.5, y + 0.5)        # Metal1 landing (router keep-out on Metal1)
        tnode = (X_TERM - 0.19, y - 0.19, X_TERM + 0.19, y + 0.19)   # Metal2: exactly the router's terminal node
        m1pads.insert(box(*run))
        m1pads.insert(box(*tpad))
        m2term.insert(box(*tnode))
        v1 += [(X_TERM - 0.13, y - 0.13, X_TERM + 0.13, y + 0.13)]   # one Via1 under the node
        term_m2[n] = (X_TERM, y)
        keep_m1 += [run, pad, tpad]
    m1pads.merge()
    m2 = (env - m2pads.sized(um(0.5))).merged() + m2pads
    m4 = env.dup()
    for c in PLANE_CUTS:
        m4 -= db.Region(box(*c))
    ytop = YT0 + (NTRK - 1) * PITCH + W_LINE / 2
    m4 -= db.Region(box(PAPST_CUT[0], YT0 - W_LINE / 2, PAPST_CUT[1], ytop))
    straps = [(x, ytop - 1.0, x + 3.0, TRUNK_VSS[1] - 0.4) for x in V4_STRAPS]
    m4.merge()
    # guard <-> plane vias: along each guard piece, a via array every ~5 um
    v23 = []
    for p in guards.each():
        for t in db.Region(p).decompose_trapezoids_to_region().each():
            b = t.bbox()
            x0, y0, x1, y1 = b.left * DBU, b.bottom * DBU, b.right * DBU, b.top * DBU
            if x1 - x0 < 0.5 or y1 - y0 < 0.5:
                continue
            horiz = (x1 - x0) >= (y1 - y0)
            L = (x1 - x0) if horiz else (y1 - y0)
            n = max(1, int(L / 5.0))
            for i in range(n):
                c = (x0 + (i + 0.5) * (x1 - x0) / n, y0) if horiz else (x0, y0 + (i + 0.5) * (y1 - y0) / n)
                sub = (c[0] - 0.4, y0, c[0] + 0.4, y1) if horiz else (x0, c[1] - 0.4, x1, c[1] + 0.4)
                sub = (max(sub[0], x0), max(sub[1], y0), min(sub[2], x1), min(sub[3], y1))
                if sub[2] - sub[0] >= 0.5 and sub[3] - sub[1] >= 0.5:
                    v23 += via_array(sub)
    v23r = db.Region()
    for q in v23:
        v23r.insert(box(*q))
    plane2 = (env - m2pads.sized(um(0.5))).merged()
    v23r = v23r.select_inside(plane2.sized(-um(0.06)))   # whole Via2 only, inside the Metal2 plane (not at the exit cuts)
    v3 = v23r.dup().select_inside(m4.sized(-um(0.06)))   # whole Via3 only, where the Metal4 plane covers them
    term_m3 = {n: (pts[-1][0], LAND_Y) for n, pts in signal_paths(pins).items() if n not in EXITS}
    keep = [b for b in env_boxes()] + [(PIN_X0 - W_LINE, STUB_Y[0], 1274.27, STUB_Y[1])]
    return dict(env=env, sig=sig, guards=guards, m2=m2, m4=m4, v1=v1, v2=v2, v23=v23r, v3=v3, m1pads=m1pads,
                m2term=m2term, straps=straps, term_m2=term_m2, term_m3=term_m3, keep=keep, keep_m1=keep_m1)


def write_cell(ly, g, name="band_s"):
    """the band (signals, guards, planes, vias, exit pads) as one cell, in slot coordinates"""
    c = ly.create_cell(name)
    li = {k: ly.layer(*v) for k, v in LAY.items()}
    for r in g["sig"].values():
        c.shapes(li["M3"]).insert(r)
    c.shapes(li["M3"]).insert(g["guards"])
    c.shapes(li["M2"]).insert(g["m2"])
    c.shapes(li["M4"]).insert(g["m4"])
    for b in g["straps"]:
        c.shapes(li["M4"]).insert(box(*b))
    c.shapes(li["M1"]).insert(g["m1pads"])
    c.shapes(li["M2"]).insert(g["m2term"])
    for q in g["v1"]:
        c.shapes(li["V1"]).insert(box(*q))
    for q in g["v2"]:
        c.shapes(li["V2"]).insert(box(*q))
    c.shapes(li["V2"]).insert(g["v23"])               # guard -> Metal2 plane
    c.shapes(li["V3"]).insert(g["v3"])                # guard -> Metal4 plane
    return c


def terminal_cells(ly_new, save, g):
    """router terminals: p3_bsi (ibias0 / ibias1, Metal2 nodes west of the band), p3_bsb (vbias / analog_bus0..3,
    Metal3 nodes at the line ends below the band); returns {cell: DBox}"""
    out = {}
    ly, c = ly_new("p3_bsi")
    for n, (x, y) in g["term_m2"].items():
        c.shapes(ly.layer(*LAY["M2"])).insert(box(x - 0.19, y - 0.19, x + 0.19, y + 0.19))
        c.shapes(ly.layer(36, 10)).insert(db.Text(n, db.Trans(um(x), um(y))))
    save(ly, "p3_bsi")
    out["p3_bsi"] = c.bbox().to_dtype(DBU)
    ly, c = ly_new("p3_bsb")
    for n, (x, y) in g["term_m3"].items():
        c.shapes(ly.layer(*LAY["M3"])).insert(box(x - 0.19, y - 0.19, x + 0.19, y + 0.19))
        c.shapes(ly.layer(*LAY["M3L"])).insert(db.Text(n, db.Trans(um(x), um(y))))
    save(ly, "p3_bsb")
    out["p3_bsb"] = c.bbox().to_dtype(DBU)
    return out
