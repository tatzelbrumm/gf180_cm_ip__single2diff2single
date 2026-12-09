#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Cells of the output pad that no l1 session drew, made with the l1 generators (not modified, only called):
    d2s_pab_tubs  ABP, FPL, RP2: pfet_06v0 in n-wells of their own on their sources (pmos_slot.tub_row)
    d2s_psw       SA, SABP, IEP: PMOS switches in one n-well on DVDD (pmos_slot.switch_row)
    d2s_nsw       SB, SABN, IEN: NMOS switches (nmos/mos_array)
    d2s_npde      PDE1, PDE2: the weak pull-down on en_hv, 0.5 / 50 um each (nmos/mos_array)
    d2s_cma, d2s_cmb  Miller capacitors cap_nmos_06v0_b 20 x 20 um, one each (passives/moscap)
    d2s_rsa, d2s_rsb  the 2 kOhm resistors of the two 2 kOhm stages, ppolyf_u_1k_6p0 2 x 4 um (passives/rpair)
Output: macros/gf180mcu_IOPadDiff2Single/layout/klayout/prims/<cell>.gds, .json (outline, pins), .spice (reference).
    export USER=root PDK=gf180mcuD PDKPATH=/foss/pdks/gf180mcuD
    python3 scripts/l2_output_pad/cells.py
"""
import json, os, sys
R = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
P = os.path.join(R, "scripts", "primitives")
sys.path.insert(0, P); sys.path.insert(0, os.path.join(P, "nmos"))
OUT = os.path.join(R, "macros", "gf180mcu_IOPadDiff2Single", "layout", "klayout", "prims")
import pmos_slot
from gdsio import write_gds  # deterministic GDS (no timestamps): a rebuild gives the committed bytes
from pmos_arrays import write_netlists
from mos_array import ArraySpec, Segment, MosArray
from passives import moscap, rpair


def pmos(kind, fn, args, name):
    ly, top, info, ports = fn(args, cell_name=name) if kind != "switch" else fn(args, bulk="vdd", cell_name=name)
    base = os.path.join(OUT, name)
    write_gds(ly, base + ".gds"); write_netlists(info, ports, base)
    json.dump(info, open(base + ".json", "w"), indent=1)
    print(f"{name}: {info['size'][0]} x {info['size'][1]} um")


def nmos(spec):
    arr = MosArray(spec)
    base = os.path.join(OUT, spec.name)
    write_gds(arr.ly, base + ".gds")
    open(base + ".spice", "w").write(f"* {spec.name}: reference netlist (PDK subcircuit calls, Magic/netgen)\n" + arr.spice("X"))
    json.dump(arr.info, open(base + ".json", "w"), indent=1, default=str)
    print(f"{spec.name}: {arr.info['width']:.2f} x {arr.info['height']:.2f} um")


def main():
    os.makedirs(OUT, exist_ok=True)
    pmos("tub", pmos_slot.tub_row, [("ABP", 8.0, 1.0, 2, False), ("FPL", 8.0, 1.0, 2, False),
                                     ("RP2", 6.5, 1.0, 1, True)], "d2s_pab_tubs")
    pmos("switch", pmos_slot.switch_row, [("SA", 2.0, 0.7, "vdd", "a", "en_hv"),
                                          ("SABP", 1.0, 0.7, "vdd", "vabp", "en_hv"),
                                          ("IEP", 2.0, 0.7, "vdd", "en_b", "en_hv")], "d2s_psw")
    nmos(ArraySpec(name="d2s_nsw", rows=[[Segment(["b", "vss"], ["en_b"], w=2.0, l=0.7),
                                          Segment(["vss", "vabn"], ["en_b"], w=1.0, l=0.7),
                                          Segment(["vss", "en_b"], ["en_hv"], w=1.0, l=0.7)]],
                   w=1.0, l=0.7, polarity="n", ring_net="vss"))
    # PDE1 / PDE2: L 30 um instead of 50 (layout decision, BACKANNOTATION.md): the cell must fit 37 um
    nmos(ArraySpec(name="d2s_npde", rows=[[Segment(["en_hv", "pde"], ["en_hv"], w=0.5, l=30.0)],
                                          [Segment(["vss", "pde"], ["en_hv"], w=0.5, l=30.0)]],
                   w=0.5, l=30.0, polarity="n", ring_net="vss"))
    # fold cascodes CX / CY in two rows (point-symmetric), 2 legs of 2 x 7.5 / 3 um each (ncasc_d2s_pad in one row
    # is 42.9 um wide: too wide for the strip beside the moved resistor block)
    from nmos_arrays import finger_row
    devs = dict(CX=dict(s="x", d="l1", g="vbnc"), CY=dict(s="y", d="b", g="vbnc"))
    nmos(ArraySpec(name="d2s_ncasc2", rows=[finger_row(["CX", "CX", "CY", "CY"], devs, dummy_gate="vbnc", dummy_strip="vss"),
                                            finger_row(["CY", "CY", "CX", "CX"], devs, dummy_gate="vbnc", dummy_strip="vss")],
                   w=7.5, l=3.0, polarity="n", ring_net="vss"))
    for name, caps in (("d2s_cma", [("a", "pa")]), ("d2s_cmb", [("pb", "b")])):
        # 20 x 20 um as capm_pair (wide pad: room enough)
        m = moscap.generate("nb", 20.0, 20.0, caps, OUT + "/_p", name)
        os.replace(m["gds"], os.path.join(OUT, name + ".gds"))
        os.replace(OUT + f"/_p/layout/gds/{name}.json", os.path.join(OUT, name + ".json"))
        os.replace(OUT + f"/_p/netlist/source/{name}.spice", os.path.join(OUT, name + ".spice"))
        print(f"{name}: {m['size_um']}")
    for name, res in (("d2s_rsa", [("pa", "pad")]), ("d2s_rsb", [("pb", "pad")])):
        m = rpair.generate(2.0, 4.0, res, OUT + "/_p", name, n_dummy=0)
        os.replace(m["gds"], os.path.join(OUT, name + ".gds"))
        os.replace(OUT + f"/_p/layout/gds/{name}.json", os.path.join(OUT, name + ".json"))
        os.replace(OUT + f"/_p/netlist/source/{name}.spice", os.path.join(OUT, name + ".spice"))
        print(f"{name}: {m['size_um']}")


def wide_extras():
    """Cells for the wide pad that no l1 primitive holds: PABN / PCN2 (vbp mirror legs, drawn as the tails),
    SB (NMOS switch on b), the level-shift latch (en_3v3 -> en_hv on the ring; replaces ls_ideal)."""
    ly, top, info, ports = pmos_slot.tail_row([("PABN", 10.0, "vabn"), ("PCN2", 2.0, "vcn2")], l=4.0, nf=4,
                                              gate="vbp", src="vdd", cell_name="d2s_ptails2")
    base = os.path.join(OUT, "d2s_ptails2")
    write_gds(ly, base + ".gds"); write_netlists(info, ports, base); json.dump(info, open(base + ".json", "w"), indent=1)
    print(f"d2s_ptails2: {info['size'][0]} x {info['size'][1]} um")
    nmos(ArraySpec(name="d2s_nsb", rows=[[Segment(["vss", "b"], ["en_b"], w=2.0, l=0.7)]],
                   w=2.0, l=0.7, polarity="n", ring_net="vss"))
    # level shifter en_3v3 -> en_hv: the circuit of macros/glue/level_shift_5v (cross-coupled pair M8/M10, M1/M9 and
    # the buffer M4/M3, M2/M5; same widths and finger counts), re-laid on Metal1/Metal2 in 6 V devices at their
    # minimum lengths (NMOS 0.7, PMOS 0.55 um; the glue cell uses *_05v0 at 0.6 / 0.5 um). Inputs in_p / in_n come
    # from two glue std_inv_2 on the pad's VDD.
    nmos(ArraySpec(name="d2s_lsn", rows=[
        [Segment(["net1", "vss", "net1"], ["in_p", "in_p"], w=4.0, l=0.7),
         Segment(["s1n", "vss", "s1n"], ["in_n", "in_n"], w=4.0, l=0.7)],
        [Segment(["s2n", "vss", "s2n"], ["s1n", "s1n"], w=1.0, l=0.7),
         Segment(["out", "vss", "out", "vss", "out"], ["s2n"] * 4, w=1.0, l=0.7)]],
        w=4.0, l=0.7, polarity="n", ring_net="vss"))
    nmos(ArraySpec(name="d2s_lsp", rows=[
        [Segment(["net1", "vdd", "net1"], ["s1n", "s1n"], w=1.0, l=0.55),
         Segment(["s1n", "vdd", "s1n"], ["net1", "net1"], w=1.0, l=0.55)],
        [Segment(["s2n", "vdd", "s2n"], ["s1n", "s1n"], w=2.0, l=0.55),
         Segment(["out", "vdd", "out", "vdd", "out"], ["s2n"] * 4, w=2.0, l=0.55)]],
        w=2.0, l=0.55, polarity="p", ring_net="vdd"))
    # g2-output-pad ae7d3e20: the shifter's output is en_b ("out"); XIEP (en_hv from en_b, 4 x 2 um, L 0.55, as XM2) is a
    # third row of the PMOS cell: d2s_lsp2 (same n-well and ring)
    nmos(ArraySpec(name="d2s_lsp2", rows=[
        [Segment(["net1", "vdd", "net1"], ["s1n", "s1n"], w=1.0, l=0.55),
         Segment(["s1n", "vdd", "s1n"], ["net1", "net1"], w=1.0, l=0.55)],
        [Segment(["s2n", "vdd", "s2n"], ["s1n", "s1n"], w=2.0, l=0.55),
         Segment(["out", "vdd", "out", "vdd", "out"], ["s2n"] * 4, w=2.0, l=0.55)],
        [Segment(["hv", "vdd", "hv", "vdd", "hv"], ["out"] * 4, w=2.0, l=0.55)]],
        w=2.0, l=0.55, polarity="p", ring_net="vdd"))


def en_delay_cells():
    """g2-output-pad's back-annotation of 2026-12-02 (f3cb84d, 2533d14): the delayed release of the switches.
    d2s_edp / d2s_edn3 / d2s_edc: block en_delay (XED): XDLP 2/4 (xs, vbp), XDIP 1/0.7 (x, en_b, from xs), XD2P / XD2N 1/0.7
    (en_bd from x), XD3P 2/0.7 / XD3N 1/0.7 (en_hvd from en_bd), XDIN 1/0.7 (x to DVSS, en_b), XDC 10/10 (gate cap on
    x, drain = source = bulk = DVSS). d2s_psw3: pmos_d2s_switches with SA and SABP on en_hvd (IEP is in d2s_lsp2
    since ae7d3e20). d2s_nmisc3: nmisc_d2s_pad with SABN on en_bd, XTDI (iref to DVSS, en_b) added, TDN / SABN at the
    schematic's W 1 um (nmisc_d2s_pad draws them 2 um, BACKANNOTATION item 9), and IEN as 4 x 1 um (en_hv from en_b).
    XIEP (4 x 2 um, L 0.55, en_hv from en_b) is the third row of the shifter's PMOS cell d2s_lsp2."""
    nmos(ArraySpec(name="d2s_edp", rows=[
        [Segment(["vdd", "xs"], ["vbp"], w=2.0, l=4.0), Segment(["xs", "x"], ["en_b"], w=1.0, l=0.7)],
        [Segment(["en_bd", "vdd"], ["x"], w=1.0, l=0.7), Segment(["vdd", "en_hvd"], ["en_bd"], w=2.0, l=0.7)]],
        w=2.0, l=0.7, polarity="p", ring_net="vdd"))
    nmos(ArraySpec(name="d2s_edn3", rows=[
        [Segment(["x", "vss", "en_bd"], ["en_b", "x"], w=1.0, l=0.7), Segment(["vss", "en_hvd"], ["en_bd"], w=1.0, l=0.7)]],
        w=1.0, l=0.7, polarity="n", ring_net="vss"))
    nmos(ArraySpec(name="d2s_edc", rows=[[Segment(["vss", "vss"], ["x"], w=10.0, l=10.0)]],
                   w=10.0, l=10.0, polarity="n", ring_net="vss"))
    # g2-output-pad ae7d3e20 (level shifter polarity swapped, en_hv made from en_b by XIEP / XIEN 8 / 4 um nf 4):
    # d2s_psw3 = d2s_psw2 without XIEP; XIEP is the third row of d2s_lsp2, XIEN four fingers in d2s_nmisc3
    pmos("switch", pmos_slot.switch_row, [("XSA", 2.0, 0.7, "vdd", "a", "en_hvd"),
                                          ("XSABP", 1.0, 0.7, "vdd", "vabp", "en_hvd"),
                                          ("XBPC", 1.0, 4.0, "vdd", "vbpc", "vbpc")], "d2s_psw3")

    r0 = [Segment(["iref", "ni"], ["en_hv"], w=2.0, l=0.7),                        # TGN
          Segment(["iref", "vss", "ni"], ["en_b", "en_b"], w=1.0, l=0.7),          # TDI, TDN
          Segment(["vss", "vabn"], ["en_bd"], w=1.0, l=0.7),                        # SABN
          Segment(["en_hv", "vss", "en_hv", "vss", "en_hv"], ["en_b"] * 4, w=1.0, l=0.7),   # IEN 4 x 1 um
          Segment(["vss", "vbnc"], ["vbnc"], w=1.0, l=12.0),                        # BNC
          Segment(["vss", "dc1", "dc2", "vcn2"], ["dc1", "dc2", "vcn2"], w=2.0, l=2.0)]   # DC1..DC3
    r1 = [Segment(["pde", "en_3v3"], ["en_3v3"], w=0.5, l=50.0)]
    r2 = [Segment(["vss", "pde"], ["en_3v3"], w=0.5, l=50.0)]
    nmos(ArraySpec(name="d2s_nmisc3", rows=[r0, r1, r2], w=1.0, l=0.7, polarity="n", ring_net="vss"))


def diodes():
    """d2s_dio: the four diodes of the two 2 kOhm stages (PDK PCells diode_nd2ps / diode_pd2nw, 5/6V, 1 x 2 um:
    area 2 um2, perimeter 6 um, as d2s_sp2k), with labels: pa / pb on the diode COMP, vss / vdd on the taps."""
    sys.path.insert(0, P)
    from gf180prim import pdk_pcells, geom
    b = geom.Builder("d2s_dio")
    x = 0.0
    for core in ("pa", "pb"):
        pdk_pcells.place(b, "diode_nd2ps", {"volt": "5/6V", "w": 1.0, "l": 2.0, "pcmpgr": 0}, x, 0.0)
        b.label("m1_label", x + 1.34, 1.0, core); b.label("m1_label", x + 0.18, 1.0, "vss")
        x += 4.0
        pdk_pcells.place(b, "diode_pd2nw", {"volt": "5/6V", "w": 1.0, "l": 2.0, "pcmpgr": 0}, x, 0.0)
        b.label("m1_label", x + 1.34, 1.0, core); b.label("m1_label", x + 0.18, 1.0, "vdd")
        x += 5.0
    # flatten the PCell variants into the cell (one GDS cell, no library proxies)
    b.cell.flatten(True)
    b.write(os.path.join(OUT, "d2s_dio.gds"))
    open(os.path.join(OUT, "d2s_dio.spice"), "w").write(
        ".subckt d2s_dio pa pb vdd vss\nD0 vss pa diode_nd2ps_06v0 area=2e-12 pj=6e-6\nD1 pa vdd diode_pd2nw_06v0 area=2e-12 pj=6e-6\n"
        "D2 vss pb diode_nd2ps_06v0 area=2e-12 pj=6e-6\nD3 pb vdd diode_pd2nw_06v0 area=2e-12 pj=6e-6\n.ends d2s_dio\n")
    print("d2s_dio:", b.cell.dbbox())


if __name__ == "__main__":
    main()
    diodes()
    wide_extras()
    en_delay_cells()
