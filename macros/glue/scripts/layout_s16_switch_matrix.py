#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Layout of s16_switch_matrix (macros/s16_ctrl/layout/s16_switch_matrix.gds) as one checked block, from the sheet
macros/s16_ctrl/schematic/xschem/s16_switch_matrix.sch (its xschem netlist). Owner, 13 Dec: "cut corners with the
layout. you have space on the slot"; "do away with the art" for this digital control block.

Cells: the decoder s16_sm_decoder (macros/s16_ctrl/layout/s16_sm_decoder.gds, checked block) as a sub-block; xgate
(glue); the pull-downs XPDV / XPDR as l2s_n_w1l1 (l2-slot's nfet_06v0 1/1); RB0 / RB1 (1 x 5 um) and RB2 / RB3
(1 x 2 um) as two cells of l1-passives' bg_res generator (macros/s16_ctrl/layout/cells/). The three receivers
s16_bias_rx (placeholders on the sheet) are not drawn: their nets en_rxe, en_rxh0, en_rxh1, rx_ext_in, i_ext, i_hb0,
i_hb1 are block pins, so the receivers can be placed beside the block later; they are left out of the LVS reference.

Floorplan: the decoder at the top (its 3.3 V pins become the top-edge pins); below it the xgates (and pull-downs), each
under the decoder output pair that drives it; then a wide channel; the bus resistors at the bottom; every other pin on
the bottom edge; a side channel east of the decoder for vss. Routing: l2-slot's builder and router (imported
unchanged), Metal1 to Metal3. Checks: as the decoder (p3block chain).

    python3 macros/glue/scripts/layout_s16_switch_matrix.py [build|check|all|pins]
"""
import json, os, re, subprocess, sys, tempfile, types

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import layout_s16_sm_decoder as D  # noqa: E402  (also sets up l2-slot's builder imports)

B, PB = D.B, D.PB
NAME = "s16_switch_matrix"
MAC = D.MAC
SCH = os.path.join(MAC, "schematic", "xschem")
CELLDIR = os.path.join(MAC, "layout", "cells")
OUTDIR = os.environ.get("SMX_OUT", os.path.join(MAC, "layout"))
DEC_GDS = os.path.join(MAC, "layout", "s16_sm_decoder.gds")
RX_NETS = ["en_rxe", "en_rxh0", "en_rxh1", "rx_ext_in", "i_ext", "i_hb0", "i_hb1"]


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


# ---- placement ------------------------------------------------------------------------------------------------------
M = 1.4                    # margins
DW, DH = 469.0, 90.64      # decoder outline
SIDE = 14.0                # side channel east of the decoder
XG_W, XG_H = 6.67, 4.90
CH1, ROWP, CH2 = 14.0, 14.0, 28.0
RB_H = 10.4


def placement(ports, subckts, top):
    dec_pins = {p[2]: p[1] for p in D.pins_report(DEC_GDS) if p[0] == "bottom"}       # net -> x on the decoder
    W = round(M + DW + SIDE + M, 2)
    y_rb = 4.2
    y_row2 = round(y_rb + RB_H + CH2, 2)
    y_row1 = round(y_row2 + XG_H + ROWP - XG_H + XG_H, 2)
    y_row1 = round(y_row2 + ROWP, 2)
    y_dec = round(y_row1 + XG_H + CH1, 2)
    H = round(y_dec + DH + M, 2)
    place, used = [], {}
    xg_order = []
    for iname, cell, nets, prm in top:
        if cell == "s16_bias_rx":
            continue
        if cell == "s16_sm_decoder":
            pins = dict(zip(subckts[cell], nets))
            place.append(("XDEC", cell, M, y_dec, None, pins))
        elif cell == "xgate":
            pins = dict(zip(subckts[cell], nets))
            x = dec_pins[pins["ena"]] - 0.6
            row = used.get(pins["ena"], 0)
            used[pins["ena"]] = row + 1
            # the second xgate of a pair (ld, lx, sb, bd) one row down and 6.3 um east: its pin column (all pins but
            # out on the west side, 0.7 um apart) must not sit under the first one's
            place.append((iname, "xgate", round(M + x + (6.3 if row else 0.0), 2), y_row1 if row == 0 else y_row2,
                          None, pins))
        elif cell == "nfet_06v0":
            d_, g_, s_, b_ = nets
            x = dec_pins[g_] - 1.5
            place.append((iname, "l2s_n_w1l1", round(M + x, 2), y_row1, None, {"d": d_, "g": g_, "s": s_, "vss": b_}))
    res = {n: nets for iname, cell, nets, prm in top if cell == "ppolyf_u_1k_6p0" for n in [iname]}
    # RB0 / RB1 and RB2 / RB3: one cell each, R180 (analog_bus pins down, bus pins up), at the west / east end
    place.append(("XRBS", "sm_rb_sig", 30.0, y_rb, "R180", {"analog_bus0": "analog_bus0", "bus0": "bus0",
                                                            "analog_bus1": "analog_bus1", "bus1": "bus1", "sub": "vss"}))
    place.append(("XRBB", "sm_rb_bias", round(W - 60.0, 2), y_rb, "R180",
                  {"analog_bus2": "analog_bus2", "bus2": "bus2", "analog_bus3": "analog_bus3", "bus3": "bus3",
                   "sub": "vss"}))
    for k, nm in ((0, "XRB0"), (1, "XRB1"), (2, "XRB2"), (3, "XRB3")):
        assert nm in res, nm
    return place, W, H, res


def ports_layout(ports, W, H):
    P = {}
    for p in ports + RX_NETS:
        if p.startswith(("dig_in", "dig_out")) or p in ("enable", "en_s2d", "en_d2s", "vdd3"):
            P[p] = ("top", M, round(W - M, 2))
        else:
            P[p] = ("bottom", M, round(W - M, 2))
    return P


def write_refs(ports, top, place, d):
    os.makedirs(d, exist_ok=True)
    resistor_cdl()
    pl = list(dict.fromkeys(ports + RX_NETS))
    lines = [f".subckt {NAME} {' '.join(pl)}"]
    for name, cell, x, y, o, nets in place:
        lines.append(f"X{name.lstrip('X')} " + " ".join(nets[p] for p in ports_of_cell(cell)) + f" {cell}")
    lines.append(f".ends {NAME}")
    top_txt = "\n".join(lines) + "\n"
    hdr = (f"* {NAME}: layout reference from s16_switch_matrix.sch (xschem netlist), written by "
           f"layout_s16_switch_matrix.py; receivers XRXE / XRX0 / XRX1 (placeholders) left out, their nets are pins\n")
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
    P = ports_layout(ports, W, H)
    blk = dict(name=NAME, W=W, H=H, place=place, ports=P, cost={0: (3.0, 3.0), 1: (1.0, 1.6), 2: (1.6, 1.0)},
               keepout=[], port_layer=2, access_m3=True, detail=(0.0, 0.0, 120.0, 60.0), post=D.m2_notch_fill,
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
