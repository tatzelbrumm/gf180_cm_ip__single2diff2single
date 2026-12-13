#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Layout of s16_switch_matrix (macros/s16_ctrl/layout/s16_switch_matrix.gds) as one checked block, from the sheet
macros/s16_ctrl/schematic/xschem/s16_switch_matrix.sch (its xschem netlist). Owner, 13 Dec: "cut corners with the
layout. you have space on the slot"; "do away with the art" for this digital control block.

Cells: the decoder s16_sm_decoder (macros/s16_ctrl/layout/s16_sm_decoder.gds, checked block) as a sub-block; xgate
(glue); the pull-downs XPDV / XPDR as l2s_n_w1l1 (l2-slot's nfet_06v0 1/1); RB0 / RB1 (1 x 5 um) and RB2 / RB3
(1 x 2 um) as two cells of l1-passives' bg_res generator (macros/s16_ctrl/layout/cells/). Sheet: g2-slot's version
with the per-channel bias_dist_pd (claude/g2-slot 169c15ca, owner 13 Dec: "17 gates with the new bias_dist_pd"): 17
xgates, the 28 bias select lines and bus3 are ports. The three receivers s16_bias_rx are not drawn (l2-slot places
them above the block): en_rxe, en_rxh0, en_rxh1 and rx_ext_in are block pins; ibias0 / ibias1 and vpg_* / vpc_*
touch no device here and get no pin; the receivers are left out of the LVS reference.

Floorplan (the clean floorplan of 13 Dec, docs/migration/l1-logic-macros/S16_SWITCH_MATRIX_CLEANUP_PLAN.md):
bottom-up, the analog channel (RB0..RB3 at its west end), the xgate band (each xgate under the decoder output pair that
drives it, pair partners one row lower, the pull-downs under their gate line), the decoder on top. Pins (edges from
l2-slot, 13 Dec ~07:08; west order (1) as proposed to l2-slot): select lines and en_rx* top, straight above the decoder;
harness digital east, straight from the decoder; enables, analog signals and analog_bus / vbias west; vdd5 / vss top
(west end), vdd3 bottom (3 x 1.4 um Metal3 pads). Each pin is one grid node with a Metal3 lane kept free in front of
it. Routing: l2-slot's builder and router (imported unchanged), Metal1 to Metal3. Checks: as the decoder.

    python3 macros/glue/scripts/layout_s16_switch_matrix.py [build|check|all|pins]
"""
import json, os, re, subprocess, sys, tempfile, types

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import layout_s16_sm_decoder as D  # noqa: E402  (also sets up l2-slot's builder imports)

B, PB = D.B, D.PB
_route = B.R.Grid.route


def _route_safe(self, k, tree, tgt, *a, **kw):
    """an empty target set (a pin node taken or blocked) is a failed net, not a crash (l2-slot's router unchanged)"""
    return _route(self, k, tree, tgt, *a, **kw) if tgt else None


B.R.Grid.route = _route_safe
NAME = "s16_switch_matrix"
MAC = D.MAC
SCH = os.path.join(MAC, "schematic", "xschem")
CELLDIR = os.path.join(MAC, "layout", "cells")
OUTDIR = os.environ.get("SMX_OUT", os.path.join(MAC, "layout"))
DEC_GDS = os.environ.get("SMX_DEC", os.path.join(MAC, "layout", "s16_sm_decoder.gds"))   # trial decoder elsewhere
RX_NETS = ["en_rxe", "en_rxh0", "en_rxh1", "rx_ext_in", "ibias0", "ibias1", "vpg_h0", "vpg_h1", "vpg_e", "vpc_h0",
           "vpc_h1", "vpc_e"]      # the receivers' nets; the ones no device of this block touches get no pin


def gpath(c, kind="gds"):
    if c == "s16_sm_decoder":
        return {"gds": DEC_GDS, "net": os.path.join(MAC, "netlist", "lvs", "s16_sm_decoder.cdl"),
                "mspice": os.path.join(MAC, "netlist", "lvs", "s16_sm_decoder.spice")}[kind]
    if c == "l2s_n_w1l1":
        d = os.path.join(ROOT, "macros", "l2_slot_primitives")
        return {"gds": f"{d}/layout/{c}.gds", "net": f"{d}/netlist/{c}.cdl", "mspice": f"{d}/netlist/{c}.spice"}[kind]
    if c.startswith("sm_rb_"):
        return {"gds": f"{CELLDIR}/{c}.gds", "net": f"{CELLDIR}/{c}.cdl", "mspice": f"{CELLDIR}/{c}.spice"}[kind]
    return D.gpath(c, kind)


def ports_of_cell(c):
    for l in open(gpath(c, "net")):
        t = l.split()
        if t and t[0].lower() == ".subckt" and t[1] == c:
            return [x for x in t[2:] if "=" not in x]
    raise SystemExit(f"no .subckt {c}")


PRIMS = types.SimpleNamespace(path=gpath, LABEL_LAYERS=D.p3prims.LABEL_LAYERS, subckt_ports=ports_of_cell)


def resistor_cdl():
    """KLayout CDL of the two resistor cells (R cards, as l2-slot's l2s_rbus)"""
    for c in ("sm_rb_sig", "sm_rb_bias"):
        out = []
        for line in open(gpath(c, "mspice")):
            m = re.match(r"X(\S+)\s+(\S+)\s+(\S+)\s+(\S+)\s+(ppolyf\S+)\s+r_width=(\S+)\s+r_length=(\S+)", line)
            out.append(f"R{m.group(1)} {m.group(2)} {m.group(3)} {m.group(4)} {m.group(5)} W={m.group(6)} "
                       f"L={m.group(7)}\n" if m else line)
        open(gpath(c, "net"), "w").write("".join(out))


# ---- the sheet ------------------------------------------------------------------------------------------------------
def sheet():
    work = tempfile.mkdtemp()
    subprocess.run(["xschem", "--rcfile", os.path.join(SCH, "xschemrc"), "-n", "-s", "-q", "-x", "--no_x", "-o", work,
                    "-N", "sm.spice", "s16_switch_matrix.sch"], cwd=SCH, env=dict(os.environ, PWD=SCH),
                   capture_output=True)
    sp = open(os.path.join(work, "sm.spice")).read()
    assert "IS MISSING" not in sp.upper() and not re.search(r"\bnet\d+\b", sp)
    ports = re.search(r"^\*\*\.subckt s16_switch_matrix(.*?)\n\*\.", sp, re.S | re.M).group(1)
    ports = re.sub(r"\n\*\+", " ", ports).replace(",", " ").split()
    lines = sp.replace("\n+", " ").split("\n")
    subckts, top, cur = {}, [], None
    for l in lines:
        t = l.split()
        if not t:
            continue
        if t[0] == ".subckt":
            subckts[t[1]] = [x for x in t[2:] if "=" not in x]; cur = t[1]
        elif t[0] == ".ends":
            cur = None
        elif cur is None and t[0][0] in "Xx":
            k = next((i for i in range(1, len(t)) if "=" in t[i]), len(t))
            top.append((t[0], t[k - 1], t[1:k - 1], t[k:]))
    return ports, subckts, top


# ---- placement (clean floorplan c48a9289, owner's GO 13 Dec ~07:00; edges: l2-slot ~07:08 + my order (1) west) ----
# bottom-up: the analog channel (trunks; RB0..RB3 at its west end, R90, analog_bus pins west), the xgate band (every
# xgate under the decoder output pair that drives it, pair partners one row lower; the pull-downs under their gate
# line), the decoder (its row B outputs drop straight into the band, its row T outputs rise straight to the top edge,
# its harness / en_s2d / en_d2s pins continue straight to the east / west edge).
G7 = 0.7
LANE = 2.6
XG_H = 4.90
DX, DXE, DT = 7.0, 2.8, 2.8       # decoder offset from the west edge (room for the vdd5 / vss risers), east, top
AN = 21.0                         # analog channel
X2_Y = 23.7                       # pair-partner xgate row (y = 0.6 mod 0.7: the xgates' pin phase on the grid)
X1_Y = 32.1                       # first xgate row
DY = 42.0                         # decoder bottom (a multiple of 0.7: its side pins stay on the grid)
DEC_W, DEC_H = 262.5, 118.0
# west edge, top to bottom (order (1), proposed to l2-slot): the enables turning west below the decoder's west end
# (westmost slice highest: no crossings), then the analog pins in the channel, analog_bus / vbias at the bottom next
# to RB0..RB3
WEST_EN = ["en_oa_b", "en_oa", "en_bg_b", "en_bg", "en_rb_b", "en_rb", "bch_s2d_b", "bch_d2s_b"]
WEST_AN = ["bus3", "rx_ext_in", "vref_rb", "vref", "vcm_rb", "vcm", "outn", "outp", "vinn", "vinp", "analog_bus3",
           "analog_bus2", "analog_bus1", "analog_bus0", "vbias"]


def gy(k):
    return round(0.35 + G7 * k, 2)


def dec_pins():
    """edge pins of the decoder GDS: {edge: {net: coordinate along the edge}}"""
    out = {}
    for e, v, n, _ in D.pins_report(DEC_GDS):
        out.setdefault(e, {})[n] = v
    return out


def placement(ports, subckts, top):
    dp = dec_pins()
    W = round(DX + DEC_W + DXE, 2)
    H = round(DY + DEC_H + DT, 2)
    xo = D.pin_pos("xgate", None, 0.0, 0.0)          # xgate pins relative to its outline's lower left corner
    po = D.pin_pos("l2s_n_w1l1", None, 0.0, 0.0, gpath("l2s_n_w1l1"))
    place, used = [], {}
    for iname, cell, nets, prm in top:
        if cell == "s16_bias_rx":
            continue
        pins = dict(zip(subckts[cell], nets)) if cell in subckts else None
        if cell == "s16_sm_decoder":
            place.append(("XDEC", cell, DX, DY, None, pins))
        elif cell == "xgate":
            # pin column (ena_b, in, ena, ...) under the slice's out_b line; out comes down one column east of it
            x = DX + dp["bottom"][pins["ena_b"]] - xo["ena_b"][0]
            row = used.get(pins["ena"], 0)
            used[pins["ena"]] = row + 1
            place.append((iname, "xgate", round(x + (6.3 if row else 0.0), 3), X1_Y if row == 0 else X2_Y, None, pins))
        elif cell == "nfet_06v0":
            d_, g_, s_, b_ = nets
            x = DX + dp["bottom"][g_] - po["g"][0]
            place.append((iname, "l2s_n_w1l1", round(x, 3), X1_Y, None, {"d": d_, "g": g_, "s": s_, "vss": b_}))
    res = {iname: nets for iname, cell, nets, prm in top if cell == "ppolyf_u_1k_6p0"}
    for nm in ("XRB0", "XRB1", "XRB2", "XRB3"):
        assert nm in res, nm
    # RB0..RB3 at the west end of the analog channel, R90: analog_bus pins west (to their pins), bus pins east
    place.append(("XRBS", "sm_rb_sig", 6.3, 3.5, "R90",
                  {"analog_bus0": "analog_bus0", "bus0": "bus0", "analog_bus1": "analog_bus1", "bus1": "bus1",
                   "sub": "vss"}))
    place.append(("XRBB", "sm_rb_bias", 6.3, 12.6, "R90",
                  {"analog_bus2": "analog_bus2", "bus2": "bus2", "analog_bus3": "analog_bus3", "bus3": "bus3",
                   "sub": "vss"}))
    return place, W, H, res


def block_pins(ports, place):
    """the sheet's ports and the receivers' nets that a device of this block touches, in the sheet's order"""
    used = {n for _, _, _, _, _, nets in place for n in nets.values()}
    return [p for p in dict.fromkeys(ports + RX_NETS) if p in used]


def ports_layout(pins, W, H):
    """one grid node per pin. Decoder edge pins continue straight to the block edge (top: select lines and en_rx*;
    east: harness; west: en_s2d / en_d2s); the rest per WEST_EN / WEST_AN; vdd5 / vss on the top edge west of the
    select lines; vdd3 on the bottom edge straight below the decoder's vdd3 pin"""
    dp = dec_pins()
    P = {}
    win = lambda edge, v: (edge, round(v - 0.35, 2), round(v + 0.35, 2))   # noqa: E731
    for n, x in dp.get("top", {}).items():
        P[n] = win("top", round(DX + x, 2))
    for n, y in dp.get("right", {}).items():
        P[n] = win("right", round(DY + y, 2))
    for n, y in dp.get("left", {}).items():
        P[n] = win("left", round(DY + y, 2))
    k = int(round((DY - 2.1 - 0.35) / G7))
    for n in WEST_EN:
        P[n] = win("left", gy(k)); k -= 2
    k = int((AN + 2.8 - 0.35) / G7)            # 15 pins at 1.4 um from y 23.45 down to 3.85 (clear of the bottom
    for n in WEST_AN:                          # edge's Metal3 band)
        P[n] = win("left", gy(k)); k -= 2
    P["vdd5"] = win("top", 3.15)
    P["vss"] = win("top", 6.65)
    P["vdd3"] = win("bottom", round(DX + dp["bottom"]["vdd3"], 2))
    P = {n: v for n, v in P.items() if n in pins}
    missing = [p for p in pins if p not in P]
    assert not missing, missing
    assert min(v[1] for v in P.values() if v[0] == "left") > 0.3, "west pins below the edge"
    return P


def edge_keepout(P, W, H):
    return D.edge_keepout(P, W, H, LANE)


def m3_notch_fill(gds, top_name, space=0.28):
    """D.m2_notch_fill on Metal3 (M3.2a): a gap narrower than the space rule inside ONE connected top-level Metal3
    shape (a router pin-access jog folding back on its own wire) is filled; a gap between two shapes is only reported"""
    import klayout.db as db
    ly = db.Layout(); ly.read(gds)
    top = ly.cell(top_name)
    li = ly.layer(42, 0)
    m3 = db.Region(top.shapes(li)).merged()
    h = int(round(space / 2 / ly.dbu)) + 1
    fills = (m3.sized(h).sized(-h) - m3).merged()
    added, skipped = 0, []
    for f in fills.each():
        if m3.interacting(db.Region(f.sized(1))).count() == 1 and f.area() < int(1.0 / ly.dbu ** 2):
            top.shapes(li).insert(f); added += 1
        else:
            skipped.append(f.bbox().to_dtype(ly.dbu).center().to_s())
    ly.write(gds)
    return {"m3_notch_fills": added, "m3_skipped": skipped}


def supply_pads(gds, top_name, nets=("vdd3", "vdd5", "vss"), along=3.0, depth=1.4):
    """Metal3 pads 3 um wide at the supply pins on the edge (l2-slot drops via stacks onto them)"""
    import klayout.db as db
    r = D.m2_notch_fill(gds, top_name)
    r.update(m3_notch_fill(gds, top_name))
    ly = db.Layout(); ly.read(gds)
    top = ly.cell(top_name); box = top.bbox()
    li = ly.layer(42, 0); lab = ly.find_layer(42, 10)
    n = 0
    for sh in top.shapes(lab).each():
        if sh.is_text() and sh.text.string in nets:
            x, y = sh.text.x, sh.text.y
            a, dpt = int(round(along / 2 / ly.dbu)), int(round(depth / ly.dbu))     # int(1.4 / 0.001) = 1399
            if abs(y - box.top) < 1000:
                top.shapes(li).insert(db.Box(x - a, box.top - dpt, x + a, box.top))
            elif abs(y - box.bottom) < 1000:
                top.shapes(li).insert(db.Box(x - a, box.bottom, x + a, box.bottom + dpt))
            n += 1
    ly.write(gds)
    r["supply_pads"] = n
    return r


def write_refs(ports, top, place, d):
    os.makedirs(d, exist_ok=True)
    resistor_cdl()
    pl = block_pins(ports, place)        # netgen fails on a reference pin it can't extract
    lines = [f".subckt {NAME} {' '.join(pl)}"]
    for name, cell, x, y, o, nets in place:
        lines.append(f"X{name.lstrip('X')} " + " ".join(nets[p] for p in ports_of_cell(cell)) + f" {cell}")
    lines.append(f".ends {NAME}")
    top_txt = "\n".join(lines) + "\n"
    hdr = (f"* {NAME}: layout reference from s16_switch_matrix.sch (xschem netlist), written by "
           f"layout_s16_switch_matrix.py; receivers XRXE / XRX0 / XRX1 left out (placed outside by l2-slot), their nets are pins\n")
    cells = ["s16_sm_decoder", "xgate", "l2s_n_w1l1", "sm_rb_sig", "sm_rb_bias"]
    lib = "\n".join(open(gpath(c, "net")).read() for c in cells)
    cdl = os.path.join(d, f"{NAME}.cdl")
    open(cdl, "w").write(hdr + PB.flatten_glue(top_txt, lib))
    spice = os.path.join(d, f"{NAME}.spice")
    open(spice, "w").write(hdr + top_txt + "".join(f"* {c}\n" + re.sub(r"^\*.*\n", "", open(gpath(c, "mspice")).read(),
                                                                         flags=re.M).rstrip() + "\n" for c in cells))
    txt = open(cdl).read()
    m = re.search(r"^([MX]\S+ .*fet\S* .*?W=)([0-9.e+-]+)(u|e-6)?", txt, re.M | re.I)
    neg = os.path.join(d, f"{NAME}_negative.cdl")
    open(neg, "w").write(txt[:m.start(2)] + f"{float(m.group(2)) * 2:g}" + txt[m.end(2):])
    return dict(cdl=cdl, spice=spice, neg=neg, neg_dev=m.group(1).split()[0], rev="working tree")


def main():
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    gds = os.path.join(OUTDIR, NAME + ".gds")
    if what == "pins":
        D.NAME = NAME
        for edge in ("top", "bottom", "left", "right"):
            ps = [p for p in D.pins_report(gds) if p[0] == edge]
            if ps:
                print(f"{edge} ({len(ps)}): " + ", ".join(f"{n} {v}" for _, v, n, _ in ps))
        return
    ports, subckts, top = sheet()
    place, W, H, res = placement(ports, subckts, top)
    P = ports_layout(block_pins(ports, place), W, H)
    blk = dict(name=NAME, W=W, H=H, place=place, ports=P, cost={0: (3.0, 3.0), 1: (1.0, 1.6), 2: (1.6, 1.0)},
               keepout=edge_keepout(P, W, H), port_layer=2, access_m3=True, detail=(0.0, 0.0, 140.0, 80.0), post=supply_pads,
               join={})
    print(f"{NAME}: {len(place)} cells, {W} x {H} um, {len(P)} ports", flush=True)
    refs = write_refs(ports, top, place, os.path.join(MAC, "netlist", "lvs"))
    if what in ("build", "all"):
        PB.B.prim_gds = gpath
        PB.block_gds = gpath
        PB.P = PRIMS
        gds, r = PB.build(blk, OUTDIR)
        if r["failed"]:
            raise SystemExit(f"{NAME}: routing failed: {r['failed']}")
    if what in ("check", "all"):
        vdir = os.path.join(MAC, "verification", "switch_matrix_layout")      # own folder: check() empties it first
        PB.P = types.SimpleNamespace(CACHE=tempfile.mkdtemp())
        json.dump({c: {"gds": os.path.relpath(gpath(c), ROOT)} for c in
                   ("s16_sm_decoder", "xgate", "l2s_n_w1l1", "sm_rb_sig", "sm_rb_bias")},
                  open(os.path.join(PB.P.CACHE, "provenance.json"), "w"), indent=1)
        PB.check(blk, gds, refs, vdir, os.path.join(OUTDIR, "render"))


if __name__ == "__main__":
    main()
