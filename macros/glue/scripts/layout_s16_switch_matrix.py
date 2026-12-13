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

Floorplan (pin edges agreed with l2-slot, 13 Dec): the decoder at the top; below it two xgate rows, each xgate under
the decoder output pair that drives it (the second xgate of a pair one row down, 6.3 um east), the pull-downs in the
upper row; the analog trunks in the channel below the rows; the bus resistors (R270) in the east channel. Pins:
harness signals (dig_out, dig_in, enable, vbias, analog_bus) on the east edge; the bias select lines, bus3, en_rb_b,
bch_* and the receiver nets on the top edge (bias_dist_pd and the receivers sit above); the rest on the west edge;
vdd3 on the bottom edge, vdd5 / vss on the top edge (3 x 1.4 um Metal3 pads). Each pin is one grid node with a Metal3
lane kept free in front of it. Routing: l2-slot's builder and router (imported unchanged), Metal1 to
Metal3. Checks: as the decoder (p3block chain).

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
DEC_GDS = os.path.join(MAC, "layout", "s16_sm_decoder.gds")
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


# ---- placement (pin edges agreed with l2-slot, 13 Dec: harness pins east, the rest west, vdd3 bottom, vdd5 / vss top)
M = 1.4                    # margins
DW, DH = 469.0, 90.64      # decoder outline
XG_W, XG_H = 6.67, 4.90
G7 = 0.7
# west channel (west pins, analog trunks), east channel (digital fan-in, resistors), channel below the xgates, row
# pitch, xgates to decoder, above the decoder (its 3.3 V pins turn east there), east pins start this far above y_dec;
# SMX_GEOM="WC,EC,CH0,ROWP,CH1,TOP_M,E_OFF" overrides (floorplan sweeps)
WC, EC, CH0, ROWP, CH1, TOP_M, E_OFF = (float(v) for v in os.environ.get(
    "SMX_GEOM", "39.2,70,39.8,21,23.8,30,10").split(","))
# grid phase: the decoder's pins sit on its own 0.35 + 0.7 k grid, so WC must be a multiple of 0.7 (else its 0.7 um
# pitch top pins land 0.1 um off the router grid and the middle one of three has no access); the xgate rows keep
# the phase the first build routed with (CH0 = 0.6 mod 0.7, ROWP and CH1 multiples of 0.7)
for _v, _ph in ((WC, 0.0), (CH0, 0.6), (ROWP, 0.0), (CH1, 0.0)):
    assert abs((_v - _ph) / G7 - round((_v - _ph) / G7)) < 1e-6, f"SMX_GEOM: {_v} off the 0.7 um grid phase {_ph}"
LANE = float(os.environ.get("SMX_LANE", "2.6"))      # Metal3 access lane depth at the east / west pins


def gy(k):
    return round(0.35 + G7 * k, 2)


EAST = [f"dig_out[{k}]" for k in range(12)] + [f"dig_in[{k}]" for k in range(24)] + ["enable"]
EAST2 = ["vbias", "ibias0", "ibias1", "analog_bus3", "analog_bus2", "analog_bus1", "analog_bus0"]
WEST = (["vinp", "vinn", "i_oa", "i_bg", "s2d_iref", "d2s_iref", "irb", "i_ext", "i_hb0", "i_hb1", "rx_ext_in",
         "en_rxe", "en_rxh0", "en_rxh1", "en_s2d", "en_d2s", "en_oa", "en_oa_b", "en_bg", "en_bg_b", "en_rb", "en_rb_b",
         "bch_s2d_b", "bch_d2s_b", "outp", "outn", "vcm", "vref", "vcm_rb", "vref_rb"])
K_W0 = 14                  # first west pin on grid row 14 (y 10.15)
# EAST / EAST2 / WEST keep the slots of the pin list sent to l2-slot on 13 Dec ~04:31: a name that is no block pin
# (or moved to the top edge) leaves its slot empty, so the other pins keep their positions.
# Top edge (l2-slot / coordinator, 13 Dec ~04:40, bias_dist_pd and the receivers above the block): the bias select
# lines and their companions under bias_dist_pd (x 8..198), bus3 at the east end of that range (nearest RB3), the
# receiver nets under the receivers (x 218..356); vdd5 / vss pads stay at x 100.45 / 206.15.
SEL = ([f"irb_{c}{b}" for c in ("oa", "bg", "hb", "ext") for b in ("", "_b")]
       + [f"{d}_{c}{b}" for d in ("s2d", "d2s") for c in ("oa", "bg", "hb", "ext") for b in ("", "_b")]
       + [f"iref_{c}{b}" for c in ("oa", "bg") for b in ("", "_b")])
TOP_A = SEL + ["en_rb_b", "bch_s2d_b", "bch_d2s_b"]
TOP_A_K0 = 11              # x 8.05, 1.4 um pitch
TOP_BUS3_K = 280           # x 196.35
TOP_B = ["en_rxe", "en_rxh0", "en_rxh1", "rx_ext_in"]
TOP_B_K0 = 312             # x 218.75


def k_e0():
    """first east pin: E_OFF above the decoder's bottom edge (the digital nets come over the top and down the east
    channel beside the decoder)"""
    y_dec = CH0 + ROWP + XG_H + CH1
    return int(round((y_dec + E_OFF - 0.35) / G7))


def placement(ports, subckts, top):
    dec_pins = {p[2]: p[1] for p in D.pins_report(DEC_GDS) if p[0] == "bottom"}       # net -> x on the decoder
    W = round(WC + DW + EC, 2)
    y_row2 = CH0
    y_row1 = round(y_row2 + ROWP, 2)
    y_dec = round(y_row1 + XG_H + CH1, 2)
    H = round(y_dec + DH + TOP_M, 2)
    place, used = [], {}
    for iname, cell, nets, prm in top:
        if cell == "s16_bias_rx":
            continue
        if cell == "s16_sm_decoder":
            pins = dict(zip(subckts[cell], nets))
            place.append(("XDEC", cell, WC, y_dec, None, pins))
        elif cell == "xgate":
            pins = dict(zip(subckts[cell], nets))
            x = dec_pins[pins["ena"]] - 0.6
            row = used.get(pins["ena"], 0)
            used[pins["ena"]] = row + 1
            # the second xgate of a pair (ld, lx, sb, bd) one row down and 6.3 um east: its pin column (all pins but
            # out on the west side, 0.7 um apart) must not sit under the first one's
            place.append((iname, "xgate", round(WC + x + (6.3 if row else 0.0), 2), y_row1 if row == 0 else y_row2,
                          None, pins))
        elif cell == "nfet_06v0":
            d_, g_, s_, b_ = nets
            x = dec_pins[g_] - 1.5
            place.append((iname, "l2s_n_w1l1", round(WC + x, 2), y_row1, None, {"d": d_, "g": g_, "s": s_, "vss": b_}))
    res = {iname: nets for iname, cell, nets, prm in top if cell == "ppolyf_u_1k_6p0"}
    for nm in ("XRB0", "XRB1", "XRB2", "XRB3"):
        assert nm in res, nm
    # the resistor cells in the east channel, R270: analog_bus pins east (toward their pins), bus pins west
    xr = round(W - 24.0, 2)
    K_E0 = k_e0()
    place.append(("XRBS", "sm_rb_sig", xr, round(gy(K_E0 + 40 * 2) + 2.0, 2), "R270",
                  {"analog_bus0": "analog_bus0", "bus0": "bus0", "analog_bus1": "analog_bus1", "bus1": "bus1",
                   "sub": "vss"}))
    place.append(("XRBB", "sm_rb_bias", xr, round(gy(K_E0 + 40 * 2) - 12.0, 2), "R270",
                  {"analog_bus2": "analog_bus2", "bus2": "bus2", "analog_bus3": "analog_bus3", "bus3": "bus3",
                   "sub": "vss"}))
    return place, W, H, res


def block_pins(ports, place):
    """the sheet's ports and the receivers' nets that a device of this block touches, in the sheet's order (ibias0 /
    ibias1 and vpg_* / vpc_* feed only the receivers, which are not drawn: no pin, and left out of the references)"""
    used = {n for _, _, _, _, _, nets in place for n in nets.values()}
    return [p for p in dict.fromkeys(ports + RX_NETS) if p in used]


def ports_layout(pins, W, H):
    """one grid node per pin (the window holds exactly one), in l2-slot's order"""
    P = {}
    win = lambda edge, y: (edge, round(y - 0.35, 2), round(y + 0.35, 2))   # noqa: E731
    top = set(TOP_A + TOP_B + ["bus3"])

    def put(n, w):
        if n in pins and n not in P:
            P[n] = w
    k = k_e0()
    for n in EAST:
        put(n, win("right", gy(k))); k += 2
    k += 6                                  # gap: 4.2 um more than the pitch
    for n in EAST2:
        put(n, win("right", gy(k))); k += 2
    k = K_W0
    for n in WEST:
        if n not in top:
            put(n, win("left", gy(k)))
        k += 2
    for i, n in enumerate(TOP_A):
        put(n, win("top", gy(TOP_A_K0 + 2 * i)))
    put("bus3", win("top", gy(TOP_BUS3_K)))
    for i, n in enumerate(TOP_B):
        put(n, win("top", gy(TOP_B_K0 + 2 * i)))
    put("vdd3", win("bottom", 60.55))       # one node each: the supply pads stay where l2-slot has them
    put("vdd5", win("top", 100.45))
    put("vss", win("top", 206.15))
    missing = [p for p in pins if p not in P]
    assert not missing, missing
    return P


def edge_keepout(P, W, H):
    """Keep the east / west edge columns (and the top edge row, where pins sit) free: block every grid node of the edge column on Metal1 / Metal2, and on
    Metal3 every node but the pins' own, so no net runs along the edge or through another net's pin node (a pin
    window holds one node; l2-slot's router fails on an empty target set)."""
    ko = []
    for edge, x1, x2, l1, l2 in (("left", 0.0, 0.5, 0.0, LANE), ("right", round(W - 0.5, 2), W, round(W - LANE, 2), W)):
        ys = sorted((a + b) / 2 for (e, a, b) in P.values() if e == edge)
        for lay in (0, 1):
            ko.append((lay, x1, 0.0, x2, H))
        # Metal3: a lane LANE um deep per pin, blocked between the pins, so no net runs vertically on Metal3 along
        # the edge (the router prefers vertical Metal3) and shuts the next pins' only access off
        lo = 0.0
        for y in ys:
            ko.append((2, l1, lo, l2, round(y - 0.65, 3)))     # the router blocks a halo (pad / 2 + space = 0.48)
            lo = round(y + 0.65, 3)                            # around a box: keep 0.65 clear of the pin row
        ko.append((2, l1, lo, l2, H))
    # top edge (bias select lines, receiver nets, vdd5 / vss): the same, turned (lanes are columns)
    xs = sorted((a + b) / 2 for (e, a, b) in P.values() if e == "top")
    if xs:
        y1, l1 = round(H - 0.5, 2), round(H - LANE, 2)
        for lay in (0, 1):
            ko.append((lay, 0.0, y1, W, H))
        lo = 0.0
        for x in xs:
            ko.append((2, lo, l1, round(x - 0.65, 3), H))
            lo = round(x + 0.65, 3)
        ko.append((2, lo, l1, W, H))
    return ko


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
