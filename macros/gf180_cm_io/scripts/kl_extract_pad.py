# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Device-level extraction of a gutted pad with the KLayout Python module (no PDK LVS deck).

Purpose: a second, independent view of what the gutted pads contain (gate groups of the output transistors, the
resistor-and-diode block, which supply each device sits on), used to write and check the subcircuits of
macros/gf180_cm_io. It is NOT the layout-versus-schematic of record (that is Magic + netgen, see README).

usage: python3 -I kl_extract_pad.py <in.gds> <topcell> <out.cir> [<report.txt>] [--fingers]
  --fingers: do not combine parallel devices (one line per gate finger)

Recognition rules (gf180mcuD layer numbers):
  nfet / pfet   Poly2 30/0 over COMP 22/0 (Nplus 32/0 outside / Pplus 31/0 inside Nwell 21/0), outside RES_MK 110/5
  ppolyf_u      Poly2 under RES_MK 110/5 (and SAB 49/0); terminals are the poly outside RES_MK; bulk Nwell or substrate
  diode_nd2ps   Nplus COMP under DIODE_MK 115/5 outside Nwell (anode = substrate)
  diode_pd2nw   Pplus COMP under DIODE_MK 115/5 inside Nwell (cathode = Nwell)
The substrate is one node (the pad has no deep n-well); ISOSUB 23/5 is ignored here.
"""
import sys
import klayout.db as kdb

L = dict(nwell=(21, 0), comp=(22, 0), poly=(30, 0), pplus=(31, 0), nplus=(32, 0), cont=(33, 0), m1=(34, 0),
         v1=(35, 0), m2=(36, 0), v2=(38, 0), m3=(42, 0), v3=(40, 0), m4=(46, 0), v4=(41, 0), m5=(81, 0),
         sab=(49, 0), res_mk=(110, 5), dio_mk=(115, 5), dualgate=(55, 0))
TXT = dict(m1=(34, 10), m2=(36, 10), m3=(42, 10), m4=(46, 10), m5=(81, 10))


def extract(gds, top, combine=True):
    src = kdb.Layout(); src.read(gds)
    ly = kdb.Layout(); ly.dbu = src.dbu
    c = ly.create_cell(top); c.copy_tree(src.cell(top)); c.flatten(True)
    l2n = kdb.LayoutToNetlist(kdb.RecursiveShapeIterator(ly, c, []))
    R = {k: l2n.make_polygon_layer(ly.layer(*v), k) for k, v in L.items()}
    T = {k: l2n.make_text_layer(ly.layer(*v), k + "_txt") for k, v in TXT.items()}
    chip = kdb.Region(c.bbox().enlarged(10000, 10000))
    nwell = R["nwell"]; psub = l2n.make_polygon_layer(ly.layer(1000, 0), "psub")   # empty, filled below
    psub_r = chip - nwell.data() if hasattr(nwell, "data") else None
    # plain Region arithmetic on the deep layers
    comp, poly = R["comp"], R["poly"]
    ncomp = comp & R["nplus"]; pcomp = comp & R["pplus"]
    poly_c = poly - R["res_mk"]                          # conducting poly (gates, wires, resistor heads)
    rbody = poly & R["res_mk"]
    ngate = (poly_c & ncomp) - nwell
    pgate = (poly_c & pcomp) & nwell
    nsd = (ncomp - poly) - nwell; psd = (pcomp - poly) & nwell
    ntap = (ncomp - poly) & nwell; ptap = (pcomp - poly) - nwell
    ndio = nsd & R["dio_mk"]; pdio = psd & R["dio_mk"]
    nsd_fet = nsd - R["dio_mk"]; psd_fet = psd - R["dio_mk"]
    sub = l2n.make_polygon_layer(ly.layer(1001, 0), "sub_dummy")
    # substrate as a region: chip minus nwell
    subr = kdb.Region(c.bbox().enlarged(10000, 10000)) - kdb.Region(c.begin_shapes_rec(ly.layer(*L["nwell"])))
    li_sub = ly.layer(1002, 0); c.shapes(li_sub).insert(subr)
    sub = l2n.make_polygon_layer(li_sub, "sub")
    for n, r in dict(ngate=ngate, pgate=pgate, nsd_fet=nsd_fet, psd_fet=psd_fet, ntap=ntap, ptap=ptap, ndio=ndio,
                     pdio=pdio, poly_c=poly_c, rbody=rbody).items():
        l2n.register(r, n)
    nmos = kdb.DeviceExtractorMOS4Transistor("nfet")
    pmos = kdb.DeviceExtractorMOS4Transistor("pfet")
    l2n.extract_devices(nmos, {"SD": nsd_fet, "G": ngate, "P": poly_c, "W": sub})
    l2n.extract_devices(pmos, {"SD": psd_fet, "G": pgate, "P": poly_c, "W": nwell})
    res = kdb.DeviceExtractorResistorWithBulk("ppolyf_u", 1.0)
    l2n.extract_devices(res, {"R": rbody, "C": poly_c, "W": nwell})      # bulk: nwell where present
    dn = kdb.DeviceExtractorDiode("diode_nd2ps_06v0")
    dp = kdb.DeviceExtractorDiode("diode_pd2nw_06v0")
    l2n.extract_devices(dn, {"P": sub, "N": ndio})
    l2n.extract_devices(dp, {"P": pdio, "N": nwell})
    conductors = [nsd_fet, psd_fet, ntap, ptap, ndio, pdio, poly_c, R["cont"], R["m1"], R["v1"], R["m2"], R["v2"],
                  R["m3"], R["v3"], R["m4"], R["v4"], R["m5"], nwell, sub]
    for r in conductors:
        l2n.connect(r)
    for d in (nsd_fet, psd_fet, ntap, ptap, ndio, pdio, poly_c):
        l2n.connect(d, R["cont"])
    l2n.connect(ntap, nwell); l2n.connect(ptap, sub)
    chain = [R["cont"], R["m1"], R["v1"], R["m2"], R["v2"], R["m3"], R["v3"], R["m4"], R["v4"], R["m5"]]
    for a, b in zip(chain, chain[1:]):
        l2n.connect(a, b)
    for k, t in T.items():
        l2n.connect(R[k], t)
    l2n.extract_netlist()
    nl = l2n.netlist()
    if combine:
        nl.combine_devices()
    nl.make_top_level_pins()
    nl.purge()
    return l2n, nl, ly, c, R


def gate_map(l2n, ly, c, R):
    """Every gate finger of the output block: row (N/P), x of its left edge in pad coordinates, W, L, gate net and
    the nets left and right of it (one of them is the drain on PAD)."""
    poly = kdb.Region(c.begin_shapes_rec(ly.layer(*L["poly"]))) - kdb.Region(c.begin_shapes_rec(ly.layer(*L["res_mk"])))
    comp = kdb.Region(c.begin_shapes_rec(ly.layer(*L["comp"])))
    nw = kdb.Region(c.begin_shapes_rec(ly.layer(*L["nwell"])))
    rows = []
    for g in (poly & comp).merged().each():
        b = g.bbox()
        if b.height() < 8 * b.width():
            continue
        kind = "P" if not (kdb.Region(b) & nw).is_empty() else "N"
        pn = l2n.probe_net(l2n.layer_by_name("poly"), kdb.Point(b.center().x, b.top + 50)) or \
            l2n.probe_net(l2n.layer_by_name("poly_c"), b.center())
        def sd(x):
            for nm in ("nsd_fet", "psd_fet"):
                n = l2n.probe_net(l2n.layer_by_name(nm), kdb.Point(x, b.center().y))
                if n is not None:
                    return n.expanded_name()
            return "?"
        rows.append((kind, b.left * ly.dbu, b.width() * ly.dbu, b.height() * ly.dbu,
                     pn.expanded_name() if pn else "?", sd(b.left - 200), sd(b.right + 200), b.bottom * ly.dbu,
                     b.top * ly.dbu))
    rows.sort(key=lambda r: (r[0], r[1]))
    return rows


def main():
    gds, top, out = sys.argv[1:4]
    combine = "--fingers" not in sys.argv
    sys.argv = [a for a in sys.argv if a != "--fingers"]
    l2n, nl, ly, c, R = extract(gds, top, combine)
    w = kdb.NetlistSpiceWriter()
    nl.write(out, w, f"KLayout-Python extraction of {top}")
    rep = []
    circ = nl.circuit_by_name(top)
    for d in circ.each_device():
        terms = {t.name: (d.net_for_terminal(t.id()).expanded_name() if d.net_for_terminal(t.id()) else "?")
                 for t in d.device_class().terminal_definitions()}
        params = {p.name: round(d.parameter(p.id()), 4) for p in d.device_class().parameter_definitions()
                  if d.parameter(p.id()) != 0}
        rep.append(f"{d.device_class().name:18s} {d.expanded_name():8s} {terms} {params}")
    rep.sort()
    rep.append("")
    rep.append("gate fingers (pad coordinates, um): row x_left L W gate_net left_net right_net y0 y1")
    for r in gate_map(l2n, ly, c, R):
        rep.append(f"  {r[0]} x {r[1]:8.3f} L {r[2]:.2f} W {r[3]:.2f} gate {r[4]:6s} left {r[5]:10s} right {r[6]:10s} y {r[7]:.3f}..{r[8]:.3f}")
    txt = "\n".join(rep)
    if len(sys.argv) > 4:
        open(sys.argv[4], "w").write(txt + "\n")
    print(txt)


if __name__ == "__main__":
    main()
