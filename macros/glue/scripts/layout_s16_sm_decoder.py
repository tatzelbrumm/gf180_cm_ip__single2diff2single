#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Layout of s16_sm_decoder (macros/s16_ctrl/layout/s16_sm_decoder.gds) as one checked block, from the sheet
macros/s16_ctrl/schematic/xschem/s16_sm_decoder.sch (its xschem netlist), with the glue cells of this branch.

Placement (this script) and routing (l2-slot's builder and router, scripts/l2_slot/s16_core.py + router.py, glue mode,
imported unchanged; Metal1 to Metal3 on a 0.70 um grid):
- bottom: the level-shifter row, one slice per s16_ls5 of the sheet: hv_inv_1 (vdd5) at the bottom, level_shift_5v
  R180 above it (its vdd5 n-well facing down, R. T. Edwards' orientation), std_inv_2 (vdd3) above that; the wells keep
  their rule distances, so no join shapes are needed;
- above a routing channel: the 3.3 V logic in rows of abutted standard cells (rails joined by abutment, one VDD / VSS
  pin per row segment routed);
- ports: dig_in, enable, dig_out, en_s2d, en_d2s, vdd3, vss on the top edge (3.3 V side); the 5 V outputs and vdd5 on
  the bottom edge, each below its own slice.
Checks (p3block's chain, imported): KLayout DRC and LVS, negative LVS, Magic DRC + netgen, latch-up (lu_check.py).

    python3 macros/glue/scripts/layout_s16_sm_decoder.py [build|check|all]
"""
import json, os, re, subprocess, sys, types

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "scripts", "l2_slot"))
sys.path.insert(0, os.path.join(ROOT, "macros", "s16_ctrl", "verification", "sm_decoder"))
import p3prims  # noqa: E402
import s16_core as B  # noqa: E402
import p3block as PB  # noqa: E402
_argv, sys.argv = sys.argv, [sys.argv[0], __import__("tempfile").mkdtemp()]   # verify_logic reads argv[1] as its
import verify_logic as V  # noqa: E402                                     # output folder: give it a scratch one
sys.argv = _argv

NAME = "s16_sm_decoder"
MAC = os.path.join(ROOT, "macros", "s16_ctrl")
GLUE = os.path.join(ROOT, "macros", "glue")
LEAVES = ["std_inv_2", "std_nand2_2", "std_nor2_2", "std_mux4_2", "std_tieh_4", "std_tiel_4", "level_shift_5v",
          "hv_inv_1"]
WIDTH = {"std_inv_2": 3.36, "std_nand2_2": 5.04, "std_nor2_2": 5.04, "std_mux4_2": 19.60, "std_tieh_4": 3.36,
         "std_tiel_4": 3.36}


def gpath(c, kind="gds"):
    d = os.path.join(GLUE, c)
    return {"gds": f"{d}/layout/{c}.gds", "net": f"{d}/netlist/schematic/{c}_klayout.cdl",
            "mspice": f"{d}/netlist/schematic/{c}_magic.spice"}[kind]


PRIMS = types.SimpleNamespace(path=gpath, LABEL_LAYERS=p3prims.LABEL_LAYERS,
                              subckt_ports=lambda c: next(l.split()[2:] for l in open(gpath(c, "net"))
                                                          if l.lower().startswith(".subckt " + c.lower() + " ")))


# ---- the sheet: leaf instances with their nets ----------------------------------------------------------------------
def sheet():
    sp = V.netlist()
    ports, subckts, top = V.parse(sp)
    leaves, ls = [], []
    for name, sub, nets in top:
        pins = dict(zip(subckts[sub], nets))
        if sub == "s16_ls5":
            ls.append((name, pins))
        else:
            leaves.append((name, sub, pins))
    return ports, leaves, ls


def skip(n):
    """nets not routed: deliberately open outputs"""
    return n.endswith("_unused")


# ---- placement ------------------------------------------------------------------------------------------------------
G = 0.7
PLS = 12.6                      # level-shifter slice pitch (18 grid steps)
X0 = 1.4                        # west / east margin
Y_HV = 3.5                      # hv_inv_1 bottom (room for the bottom ports)
HV_H, LS_H, INV_H, LS_W = 7.09, 16.30, 3.92, 9.75
GAP_HV, GAP_INV = 1.8, 1.05
Y_LS = round(Y_HV + HV_H + GAP_HV, 3)
Y_INV = round(Y_LS + LS_H + GAP_INV, 3)
CH = 14.0                       # channel between the level-shifter row and the logic
NROWS = int(os.environ.get("SMD_NROWS", 4))
ROW_GAP = float(os.environ.get("SMD_ROW_GAP", 7.0))   # routing room between logic rows (10 tracks)
TOP_M = 6.3                     # room above the logic for the top ports


def placement(leaves, ls):
    nls = len(ls)
    W = round(2 * X0 + nls * PLS, 2)
    y_logic0 = round(Y_INV + INV_H + CH, 3)
    # logic rows: the sheet's order (blocks of the generator), filled row by row, abutted within a row. The 12
    # std_mux4_2 (19.6 um, one tap at their west end) are spread over the rows, never at a row's east end: the next
    # cell's tap then ties their east end down (LU.3 / LU.4 <= 15 um; LU.7 per row)
    place, rows = [], [[] for _ in range(NROWS)]
    small = [t for t in leaves if t[1] != "std_mux4_2"]
    muxes = [t for t in leaves if t[1] == "std_mux4_2"]
    per = -(-len(small) // NROWS)
    for r in range(NROWS):
        chunk = small[r * per:(r + 1) * per]
        mine = muxes[r::NROWS]
        step = max(1, len(chunk) // (len(mine) + 1))
        row = []
        for k, t in enumerate(chunk):
            row.append(t)
            if mine and (k + 1) % step == 0 and k < len(chunk) - 2:
                row.append(mine.pop(0))
        assert not mine, (r, len(mine))
        rows[r] = row
    xpos = {}
    for r, row in enumerate(rows):
        x = X0 + 0.7 * 2
        y = round(y_logic0 + r * (INV_H + ROW_GAP), 3)
        for k, (name, cell, pins) in enumerate(row):
            nets = {p: n for p, n in pins.items() if p not in ("VDD", "VSS")}
            nets["VDD"] = "vdd3" if k == 0 else f"_{name}_VDD"        # rails joined by abutment
            nets["VSS"] = "vss" if k == 0 else f"_{name}_VSS"
            place.append((name, cell, round(x, 2), y, None, nets))
            xpos.update({n: x + WIDTH[cell] / 2 for p, n in pins.items() if p in ("Y", "ONE", "ZERO")})
            x += WIDTH[cell]
        assert x <= W - X0, (r, x, W)
    H = round(y_logic0 + NROWS * INV_H + (NROWS - 1) * ROW_GAP + TOP_M, 2)
    # level-shifter slices, ordered by the x of the gate that drives their input
    order = sorted(ls, key=lambda t: (xpos.get(t[1]["in"], 0), t[0]))
    slices = []
    for k, (name, pins) in enumerate(order):
        x0 = round(X0 + k * PLS, 2)
        nb = f"{name}_in_b"
        ob = pins["out_b"] if not skip(pins["out_b"]) else f"{name}_ob"      # LS out also drives hv A: always a net
        place += [
            (f"{name}_O", "hv_inv_1", x0, Y_HV, None,
             {"vdd": "vdd5", "A": ob, "X": "_" + pins["out"] if skip(pins["out"]) else pins["out"], "vss": "vss"}),
            (f"{name}_L", "level_shift_5v", x0, Y_LS, "R180",
             {"in_n": pins["in"], "in_p": nb, "out": ob, "vdd": "vdd5", "vss": "vss"}),
            (f"{name}_I", "std_inv_2", round(x0 + LS_W - WIDTH["std_inv_2"], 2), Y_INV, None,
             {"A": pins["in"], "Y": nb, "VDD": "vdd3", "VSS": "vss"}),
        ]
        slices.append((name, x0, pins))
    return place, W, H, slices, rows


def ports_of(ports, slices, W, H):
    P = {}
    top = [p for p in ports if p.startswith(("dig_in", "dig_out")) or p in ("enable", "en_s2d", "en_d2s", "vdd3",
                                                                              "vss")]
    for p in top:
        P[p] = ("top", 1.4, round(W - 1.4, 2))
    for name, x0, pins in slices:
        for k in ("out", "out_b"):
            if not skip(pins[k]):
                P[pins[k]] = ("bottom", round(x0, 2), round(x0 + PLS, 2))
    P["vdd5"] = ("bottom", 1.4, round(W - 1.4, 2))
    return P


# ---- finishing step: Metal2 notches of the router's pin accesses ----------------------------------------------------
def m2_notch_fill(gds, top_name, space=0.28):
    """Fill Metal2 gaps narrower than the space rule (M2.2a) that lie inside ONE connected Metal2 shape of the top cell
    (a notch of one net, e.g. a pin access pad meeting its wire corner to corner). A fill touching two shapes is not
    drawn (it could join two nets); it is reported, and DRC then shows it."""
    import klayout.db as db
    ly = db.Layout(); ly.read(gds)
    top = ly.cell(top_name)
    li = ly.layer(36, 0)
    m2 = db.Region(top.shapes(li)).merged()
    h = int(round(space / 2 / ly.dbu)) + 1
    fills = (m2.sized(h).sized(-h) - m2).merged()
    added, skipped = 0, []
    for f in fills.each():
        touch = m2.interacting(db.Region(f.sized(1)))
        if touch.count() == 1 and f.area() < int(1.0 / ly.dbu ** 2):
            top.shapes(li).insert(f); added += 1
        else:
            skipped.append(f.bbox().to_dtype(ly.dbu).center().to_s())
    ly.write(gds)
    return {"m2_notch_fills": added, "skipped": skipped}


# ---- references (KLayout CDL, netgen SPICE, negative) ---------------------------------------------------------------
def write_refs(ports, place, d):
    os.makedirs(d, exist_ok=True)
    port_list = [p for p in ports]
    lines = [f".subckt {NAME} {' '.join(port_list)}"]
    for name, cell, x, y, o, nets in place:
        pl = PRIMS.subckt_ports(cell)
        lines.append(f"X{name.lstrip('X')} " + " ".join(nets[p].lstrip("_") if not nets[p].startswith("_")
                                                         else ("vdd3" if p == "VDD" else "vss" if p == "VSS" else
                                                               nets[p].lstrip("_")) for p in pl) + f" {cell}")
    lines.append(f".ends {NAME}")
    top = "\n".join(lines) + "\n"
    hdr = f"* {NAME}: layout reference from s16_sm_decoder.sch (xschem netlist), written by layout_s16_sm_decoder.py\n"
    lib = "\n".join(open(gpath(c, "net")).read() for c in LEAVES)
    cdl = os.path.join(d, f"{NAME}.cdl")
    open(cdl, "w").write(hdr + PB.flatten_glue(top, lib))
    spice = os.path.join(d, f"{NAME}.spice")
    open(spice, "w").write(hdr + top + "".join(f"* {c}\n" + open(gpath(c, "mspice")).read().rstrip() + "\n"
                                               for c in LEAVES))
    txt = open(cdl).read()
    m = re.search(r"^([MX]\S+ .*fet\S* .*?W=)([0-9.e+-]+)(u|e-6)?", txt, re.M | re.I)
    neg = os.path.join(d, f"{NAME}_negative.cdl")
    open(neg, "w").write(txt[:m.start(2)] + f"{float(m.group(2)) * 2:g}" + txt[m.end(2):])
    return dict(cdl=cdl, spice=spice, neg=neg, neg_dev=m.group(1).split()[0], rev="working tree")


def pins_report(gds):
    """Top-level port labels on the block edges, in order: [(edge, x or y, net, layer)]"""
    import klayout.db as db
    ly = db.Layout(); ly.read(gds)
    top = ly.cell(NAME)
    box = top.bbox().to_dtype(ly.dbu)
    names = {"34": "M1", "36": "M2", "42": "M3"}
    out = []
    for (l, d) in ((34, 10), (36, 10), (42, 10)):
        li = ly.find_layer(l, d)
        if li is None:
            continue
        for sh in top.shapes(li).each():
            if not sh.is_text():
                continue
            x, y = sh.dtext.x, sh.dtext.y
            e = min((abs(y - box.bottom), "bottom"), (abs(box.top - y), "top"), (abs(x - box.left), "left"),
                    (abs(box.right - x), "right"))
            if e[0] < 1.0:
                out.append((e[1], round(x if e[1] in ("bottom", "top") else y, 2), sh.text.string, names[str(l)]))
    return sorted(out)


def main():
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    if what == "pins":
        gds = os.path.join(os.environ.get("SMD_OUT", os.path.join(MAC, "layout")), NAME + ".gds")
        for edge in ("top", "bottom", "left", "right"):
            ps = [p for p in pins_report(gds) if p[0] == edge]
            if ps:
                print(f"{edge} ({len(ps)}, west to east / south to north): " + ", ".join(f"{n} {v}" for _, v, n, _ in ps))
        return
    ports, leaves, ls = sheet()
    place, W, H, slices, rows = placement(leaves, ls)
    P = ports_of(ports, slices, W, H)
    blk = dict(name=NAME, W=W, H=H, place=place, ports=P, cost={0: (3.0, 3.0), 1: (1.0, 1.6), 2: (1.6, 1.0)},
               keepout=[], port_layer=2, access_m3=True, detail=(0.0, 0.0, 80.0, H), post=m2_notch_fill, join={})
    print(f"{NAME}: {len(place)} cells ({len(leaves)} logic, {len(ls)} slices x 3), {W} x {H} um, "
          f"rows {[len(r) for r in rows]}", flush=True)
    refs = write_refs(ports, place, os.path.join(MAC, "netlist", "lvs"))
    B.prim_gds = gpath
    out_dir = os.environ.get("SMD_OUT", os.path.join(MAC, "layout"))   # trial builds elsewhere
    gds = os.path.join(out_dir, NAME + ".gds")
    if what in ("build", "all"):
        orig_build = PB.build
        PB.B.prim_gds = gpath
        PB.block_gds = gpath
        PB.P = PRIMS
        gds, r = orig_build(blk, out_dir)
        B.prims = PRIMS
        if r["failed"]:
            raise SystemExit(f"{NAME}: routing failed: {r['failed']}")
    if what in ("check", "all"):
        vdir = os.path.join(MAC, "verification", "sm_decoder_layout")   # own folder: check() empties it first
        import tempfile
        PB.P = types.SimpleNamespace(CACHE=tempfile.mkdtemp())          # provenance outside vdir (emptied by check)
        json.dump({c: {"gds": os.path.relpath(gpath(c), ROOT)} for c in LEAVES},
                  open(os.path.join(PB.P.CACHE, "provenance.json"), "w"), indent=1)
        PB.check(blk, gds, refs, vdir, os.path.join(out_dir, "render"))


if __name__ == "__main__":
    main()
