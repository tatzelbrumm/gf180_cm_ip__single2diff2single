# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Layout versus schematic for the matched-array primitives with KLayout's own engine, from Python.

NOT the PDK deck (libs.tech/klayout/tech/lvs/gf180mcu.lvs is Ruby and needs the KLayout application,
which this container does not have). This script repeats the deck's derivations and connections for
the devices the primitives contain, with the same layer numbers and names:

    general_derivations.lvs   tgate = poly2 & comp; ngate = nplus & tgate; ncomp / pcomp;
                              nsd = ncomp outside nwell, interacting ngate, minus ngate;
                              ptap = pcomp outside nwell and dnwell; psd / ntap likewise for P
    mos_derivations.lvs       ngate_6v = ngate & dualgate, not v5_xtor, not nwell (outside DNWELL)
    mos_extraction.lvs        mos4('nfet_06v0') { SD: nsd, G: ngate_6v, tS/tD: nsd, tG: poly2, W: sub }
                              mos4('pfet_06v0') { SD: psd, G: pgate_6v, W: nwell }
    general_connections.lvs   ptap / ntap / nsd / psd / poly2 - contact - metal1 - via1 - metal2,
                              labels 34/10 on metal1, 36/10 on metal2
    substrate_connections.lvs connect_global(ptap, 'SUB'); the bulk of nfet_06v0 is 'SUB'
    gf180mcu.lvs              netlist.simplify; netlist.combine_devices on both sides; compare

The schematic is a SPICE file with M cards (as written by nmos_arrays.py), W and L in um.

    python3 lvs_port.py <layout.gds> <reference.spice> [<top cell>] [--report out.lvsdb] [--netlist out.cir]

Prints MATCH or MISMATCH and the device count per class on both sides.
"""
import sys

try:
    import pya as kdb
except ImportError:
    import klayout.db as kdb


def run(gds, ref_spice, top=None, report=None, netlist_out=None):
    ly = kdb.Layout()
    ly.read(gds)
    cell = ly.cell(top) if top else ly.top_cells()[0]
    lvs = kdb.LayoutVsSchematic(kdb.RecursiveShapeIterator(ly, cell, []))
    lvs.name = cell.name

    def poly(l, d, name):
        return lvs.make_layer(ly.layer(l, d), name)

    def text(l, d, name):
        return lvs.make_text_layer(ly.layer(l, d), name)

    comp = poly(22, 0, "comp"); nwell = poly(21, 0, "nwell"); dnwell = poly(12, 0, "dnwell")
    dualgate = poly(55, 0, "dualgate"); poly2 = poly(30, 0, "poly2")
    nplus = poly(32, 0, "nplus"); pplus = poly(31, 0, "pplus"); v5x = poly(112, 1, "v5_xtor")
    contact = poly(33, 0, "contact"); m1 = poly(34, 0, "metal1"); via1 = poly(35, 0, "via1")
    m2 = poly(36, 0, "metal2")
    m1_l = text(34, 10, "metal1_label"); m2_l = text(36, 10, "metal2_label")

    tgate = poly2 & comp
    ngate = nplus & tgate
    pgate = pplus & tgate
    ncomp = comp & nplus
    pcomp = comp & pplus
    nsd = (ncomp - nwell).interacting(ngate) - ngate
    psd = (pcomp & nwell).interacting(pgate) - pgate
    ptap = (pcomp - nwell) - dnwell
    ntap = (ncomp & nwell) - dnwell
    ngate_6v = ((ngate & dualgate) - v5x) - nwell - dnwell
    pgate_6v = ((pgate & dualgate) & nwell) - v5x - dnwell
    sub = kdb.Region()  # bulk terminal layer of nfet_06v0, as the deck's empty 'sub', global 'SUB'

    for name, r in (("tgate", tgate), ("nsd", nsd), ("psd", psd), ("ptap", ptap), ("ntap", ntap),
                    ("ngate_6v", ngate_6v), ("pgate_6v", pgate_6v)):
        lvs.register(r, name)
    lvs.register(sub, "sub")

    lvs.extract_devices(kdb.DeviceExtractorMOS4Transistor("nfet_06v0"),
                        {"SD": nsd, "G": ngate_6v, "tS": nsd, "tD": nsd, "tG": poly2, "W": sub})
    lvs.extract_devices(kdb.DeviceExtractorMOS4Transistor("pfet_06v0"),
                        {"SD": psd, "G": pgate_6v, "tS": psd, "tD": psd, "tG": poly2, "W": nwell})

    # intra-layer connectivity (the Ruby deck's connect() implies it; the Python API does not)
    for a in (ptap, ntap, nsd, psd, poly2, contact, m1, via1, m2, nwell, sub):
        lvs.connect(a)
    for a in (ptap, ntap, nsd, psd, poly2):
        lvs.connect(a, contact)
    lvs.connect(contact, m1)
    lvs.connect(m1, via1)
    lvs.connect(via1, m2)
    lvs.connect(m1, m1_l)
    lvs.connect(m2, m2_l)
    lvs.connect(nwell, ntap)
    lvs.connect_global(ptap, "SUB")
    lvs.connect_global(sub, "SUB")
    lvs.extract_netlist()

    nl = lvs.netlist()
    nl.simplify()
    nl.combine_devices()
    ref = kdb.Netlist()
    ref.read(ref_spice, kdb.NetlistSpiceReader())
    ref.simplify()
    ref.combine_devices()
    lvs.reference = ref

    cmp = kdb.NetlistComparer()
    ok = lvs.compare(cmp)
    # port check (the deck's flag_missing_ports, CHECK_PORTS): every pin net of the reference must be
    # matched to the layout net carrying the same label; topology alone would accept a dangling,
    # unlabelled drain in place of a pin net.
    port_errors = []
    xref = lvs.xref()
    for cp in xref.each_circuit_pair():
        for np_ in xref.each_net_pair(cp):
            a, b = np_.first(), np_.second()
            if b is not None and b.pin_count() > 0:
                an = a.name if a is not None else None
                if an is None or an.lower() != b.name.lower():
                    port_errors.append(f"reference pin net {b.name} matched to layout net {an!r}")
    for ck in ref.each_circuit():
        for pin in ck.each_pin():
            nm = pin.name()
            if not any(np_.second() is not None and np_.second().name.lower() == nm.lower()
                       for cp in xref.each_circuit_pair() for np_ in xref.each_net_pair(cp)):
                port_errors.append(f"reference pin {nm} has no matched net")
    ok = ok and not port_errors
    run.port_errors = port_errors
    if report:
        lvs.write_l2n(report.replace(".lvsdb", ".l2n")) if report.endswith(".lvsdb") else None
        lvs.write(report)
    if netlist_out:
        nl.write(netlist_out, kdb.NetlistSpiceWriter())

    def count(n):
        c = {}
        for ck in n.each_circuit():
            for d in ck.each_device():
                k = d.device_class().name
                c[k] = c.get(k, 0) + 1
        return c

    def devlist(n):
        out = []
        for ck in n.each_circuit():
            for d in ck.each_device():
                terms = [d.net_for_terminal(t.id()).name if d.net_for_terminal(t.id()) else "?"
                         for t in d.device_class().terminal_definitions()]
                out.append((d.device_class().name, tuple(terms),
                            round(d.parameter("W"), 4), round(d.parameter("L"), 4)))
        return sorted(out)

    return ok, count(nl), count(ref), devlist(nl), devlist(ref)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    rep = net = None
    if "--report" in sys.argv:
        rep = sys.argv[sys.argv.index("--report") + 1]; args.remove(rep)
    if "--netlist" in sys.argv:
        net = sys.argv[sys.argv.index("--netlist") + 1]; args.remove(net)
    ok, cl, cr, dl, dr = run(args[0], args[1], args[2] if len(args) > 2 else None, rep, net)
    print(("MATCH" if ok else "MISMATCH") + f"  layout devices {cl}  reference devices {cr}")
    for e in getattr(run, "port_errors", []):
        print("  port check:", e)
    print("layout (after simplify / combine):")
    for d in dl:
        print("   ", d)
    print("reference:")
    for d in dr:
        print("   ", d)
