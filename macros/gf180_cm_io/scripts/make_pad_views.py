# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Schematic views of the gutted pads gf180_cm_io__asig_in / __asig_out, from one device table.

Writes, for every cell in CELLS:
  netlist/schematic/<cell>.spice     reference subcircuit (simulation, Magic/netgen LVS)
  schematic/xschem/<cell>.sch        device-level sheet (label draft: every terminal on a stub with a lab_pin)
  schematic/xschem/<cell>.sym        symbol, pin order = .subckt port order

Device sources:
  sizes, device types, d_sab/s_sab   PDK pad netlist $PDK_ROOT/gf180mcuD/libs.ref/gf180mcu_ocd_io/spice/gf180mcu_ocd_io.spice:
                                     drive_select (16T: NMOS 2 x W 38 L 1.15, PMOS W 80 + W 40, L 0.7),
                                     drive_select_24 (24T: NMOS 2 x W 37 L 0.8, PMOS W 120 nf 2 + W 60, L 0.7),
                                     4 per pad (io_out, io_out_24); resistors XR206/207/209/1 and diodes D2/D3 of
                                     gf180mcu_ocd_io__in_c and __bi_24t
  which finger is on which stub      the gut reports layout/klayout/custom_pads/*.gut_report.json (stub names) and
                                     the KLayout extraction scripts/kl_extract_pad.py (finger x positions)
  as/ad/ps/pd                        drawn geometry, per finger, from scripts/kl_extract_pad.py --fingers; the PDK
                                     netlist's formula values (0.18 um diffusion) understate the drain on PAD ~20x
Replica legs (item 3): a leg is two fingers around one drain; a replica leg's drain is off PAD and, with diode on,
joined to its own two gates (scripts/pcells esd_outdrv, README "Replica legs").

usage: python3 -I make_pad_views.py [<macro dir>]      (default: the folder above this script)
"""
import os
import sys

MACRO = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), ".."))

# per-finger geometry: W, L (um), drain area/perimeter on PAD (half a shared drain), inner and outer source
BLOCKS = {
    "16T": dict(n=dict(W=38, L=1.15, ad=156.18, pd=46.22, as_in=23.18, ps_in=39.22, as_out=30.02, ps_out=77.58),
                p=dict(W=40, L=0.7, ad=124.4, pd=46.22, as_in=24.4, ps_in=41.22, as_out=31.6, ps_out=81.58),
                pdk_cell="comp018green_out_paddrv_16T"),
    "24T": dict(n=dict(W=37, L=0.8, ad=152.07, pd=45.22, as_in=22.57, ps_in=38.22, as_out=29.23, ps_out=75.58),
                p=dict(W=60, L=0.7, ad=186.6, pd=66.22, as_in=36.6, ps_in=61.22, as_out=47.4, ps_out=121.58),
                pdk_cell="comp018green_out_paddrv_24T"),
}
D_SAB = dict(n=3.78, p=2.78)
S_SAB = 0.28
# gate stub of every finger, left to right (pad coordinates in the README table)
N_STUBS = [f"ng{i}" for i in range(8)]
P_STUBS = ["pg0", "pg0", "pg1", "pg2", "pg3", "pg3", "pg4", "pg4", "pg5", "pg6", "pg7", "pg7"]

CELLS = {
    # cell name: (block, NMOS replica legs, PMOS replica legs, GDS it describes)
    "gf180_cm_io__asig_in": ("16T", [], [], "layout/klayout/custom_pads/gf180_cm_io__asig_in.gds.gz"),
    "gf180_cm_io__asig_out_norep": ("24T", [], [], "layout/klayout/custom_pads/gf180_cm_io__asig_out.gds.gz "
                                    "(cell gf180_cm_io__asig_out, before the replica legs)"),
    "gf180_cm_io__asig_out": ("24T", [1], [2], "macros/gf180_cm_io/layout/gf180_cm_io__asig_out.gds"),
}
REP_NET = dict(n="nrep", p="prep")


def devices(block, n_rep, p_rep):
    """List of (name, model, {terminal: net}, params) and the gate port list in stub order."""
    b = BLOCKS[block]
    devs = []
    for kind, stubs, reps, rail in (("n", N_STUBS, n_rep, "DVSS"), ("p", P_STUBS, p_rep, "DVDD")):
        g = b[kind]
        nf = len(stubs)
        for i, stub in enumerate(stubs):
            leg = i // 2
            outer = i in (0, nf - 1)
            if leg in reps:
                name = f"M{kind.upper()}REP{leg}_{i % 2}"
                d = gate = REP_NET[kind]
            else:
                name = f"M{kind.upper()}{i}"
                d, gate = "PAD", stub
            params = dict(L=f"{g['L']}u", W=f"{g['W']}u", nf=1,
                          ad=f"{g['ad']}p", as_=f"{g['as_out' if outer else 'as_in']}p",
                          pd=f"{g['pd']}u", ps=f"{g['ps_out' if outer else 'ps_in']}u",
                          nrd=0, nrs=0, sa=0, sb=0, sd=0, d_sab=f"{D_SAB[kind]}u", s_sab=f"{S_SAB}u", m=1)
            devs.append((name, f"{'n' if kind == 'n' else 'p'}fet_06v0_dss",
                         dict(D=d, G=gate, S=rail, B=rail), params))
    for i in range(4):          # four ppolyf_u 2.5 x 2.8 um in parallel, pad to ana, over n-well on DVDD
        devs.append((f"R{i + 1}", "ppolyf_u", dict(P="PAD", M="ana", B="DVDD"), dict(W="2.5e-6", L="2.8e-6", m=1)))
    for i in range(2):          # 2 x (20 x 1 um) each way
        devs.append((f"DN{i + 1}", "diode_nd2ps_06v0", dict(p="DVSS", m="ana"), dict(r_w="20u", r_l="1u", m=1)))
        devs.append((f"DP{i + 1}", "diode_pd2nw_06v0", dict(p="ana", m="DVDD"), dict(r_w="20u", r_l="1u", m=1)))
    gates = []
    for d in devs:
        g = d[2].get("G")
        if g and g not in gates and g != "PAD":
            gates.append(g)
    return devs, gates


def ports(gates):
    return ["PAD", "ana"] + gates + ["DVDD", "DVSS", "VDD", "VSS"]


PINLIST = {"nfet_06v0_dss": ["D", "G", "S", "B"], "pfet_06v0_dss": ["D", "G", "S", "B"],
           "ppolyf_u": ["M", "P", "B"], "diode_nd2ps_06v0": ["p", "m"], "diode_pd2nw_06v0": ["p", "m"]}


def spice_line(name, model, t, p):
    nets = " ".join(t[k] for k in PINLIST[model])
    if model.endswith("dss"):
        return (f"X{name} {nets} {model} L={p['L']} W={p['W']}\n+ nf={p['nf']} ad={p['ad']} as={p['as_']} "
                f"pd={p['pd']} ps={p['ps']}\n+ nrd={p['nrd']} nrs={p['nrs']} sa={p['sa']} sb={p['sb']} sd={p['sd']}"
                f"\n+ d_sab={p['d_sab']} s_sab={p['s_sab']}\n+ m={p['m']} par={p['m']}")
    if model == "ppolyf_u":
        return f"X{name} {nets} {model} r_width={p['W']} r_length={p['L']} m={p['m']}"
    return f"{name} {nets} {model} area='{p['r_w']} * {p['r_l']} ' pj='2*{p['r_w']} + 2*{p['r_l']} ' m={p['m']}"


def write_spice(cell, block, n_rep, p_rep, src):
    devs, gates = devices(block, n_rep, p_rep)
    pl = ports(gates)
    b = BLOCKS[block]
    lines = [f"* {cell}: gutted pad, devices only (generated by macros/gf180_cm_io/scripts/make_pad_views.py)",
             f"* describes {src}",
             f"* output transistors: {BLOCKS[block]['pdk_cell']}, NMOS 8 x W {b['n']['W']} L {b['n']['L']}, "
             f"PMOS 12 x W {b['p']['W']} L {b['p']['L']} (one line per finger)",
             "* gate stubs: ng0..ng7 one NMOS finger each; pg0 pg3 pg4 pg7 two PMOS fingers each (one leg), "
             "pg1 pg2 pg5 pg6 one finger each"]
    if n_rep or p_rep:
        lines.append(f"* replica legs: NMOS leg(s) {n_rep} -> nrep, PMOS leg(s) {p_rep} -> prep, diode-connected "
                     "(drain off PAD, joined to both gates)")
    lines += ["* ana: protected node behind the 4 poly resistors; DVSS = substrate (nfet bulk), DVDD = n-wells",
              "* VDD, VSS: core rails across the cell; no device of the cell is on them (VSS taps the substrate,",
              "*   so an extraction joins VSS to DVSS through the substrate)",
              f".subckt {cell} " + " ".join(pl),
              "*.PININFO " + " ".join(f"{p}:B" for p in pl)]
    lines += [spice_line(*d) for d in devs]
    lines += [".ends", ""]
    path = os.path.join(MACRO, "netlist/schematic", cell + ".spice")
    open(path, "w").write("\n".join(lines))
    return path


# ---------------------------------------------------------------------------------------------------- xschem
SYM_PINS = {  # pin offsets read from $PDK_ROOT/gf180mcuD/libs.tech/xschem/symbols/*.sym (B 5 box centres)
    "nfet_06v0_dss": dict(D=(20, -30), G=(-20, 0), S=(20, 30), B=(20, 0)),
    "pfet_06v0_dss": dict(D=(20, 30), G=(-20, 0), S=(20, -30), B=(20, 0)),
    "ppolyf_u": dict(M=(0, 30), P=(0, -30), B=(-20, 0)),
    "diode_nd2ps_06v0": dict(p=(0, -30), m=(0, 30)),
    "diode_pd2nw_06v0": dict(p=(0, -30), m=(0, 30)),
}
STUB = 30  # label stub length


def stub_dir(off):
    x, y = off
    if x < 0:
        return (-1, 0)
    if y < 0:
        return (0, -1)
    if y > 0:
        return (0, 1)
    return (1, 0)


def sch_props(model, name, p):
    if model.endswith("dss"):
        return (f"name={name}\nL={p['L']}\nW={p['W']}\nnf={p['nf']}\nm={p['m']}\nd_sab={p['d_sab']}\n"
                f"s_sab={p['s_sab']}\nad={p['ad']}\npd={p['pd']}\nas={p['as_']}\nps={p['ps']}\nnrd={p['nrd']} "
                f"nrs={p['nrs']}\nsa={p['sa']} sb={p['sb']} sd={p['sd']}\nmodel={model}\nspiceprefix=X\n")
    if model == "ppolyf_u":
        return f"name={name}\nW={p['W']}\nL={p['L']}\nmodel=ppolyf_u\nspiceprefix=X\nm={p['m']}"
    return f"name={name}\nmodel={model}\nr_w={p['r_w']}\nr_l={p['r_l']}\nm={p['m']}"


def write_sch(cell, block, n_rep, p_rep, src):
    devs, gates = devices(block, n_rep, p_rep)
    pl = ports(gates)
    out = ["v {xschem version=3.4.5 file_version=1.2}", "G {}", "K {}", "V {}", "S {}", "E {}"]
    lab = 0
    # ports: one column at the left
    for i, p in enumerate(pl):
        out.append(f"C {{devices/iopin.sym}} 60 {-1000 + 40 * i} 0 1 {{name=p{i + 1} lab={p}}}")
    rows = {"pfet_06v0_dss": -700, "nfet_06v0_dss": -250}
    col = {"pfet_06v0_dss": 0, "nfet_06v0_dss": 0}
    other = 0
    for name, model, t, p in devs:
        if model in rows:
            x, y = 300 + 200 * col[model], rows[model]
            col[model] += 1
        else:
            x, y = 300 + 200 * other, 150
            other += 1
        out.append(f"C {{symbols/{model}.sym}} {x} {y} 0 0 {{{sch_props(model, name, p)}}}")
        for term, off in SYM_PINS[model].items():
            dx, dy = stub_dir(off)
            px, py = x + off[0], y + off[1]
            ex, ey = px + STUB * dx, py + STUB * dy
            net = t[term]
            out.append(f"N {px} {py} {ex} {ey} {{lab={net}}}")
            lab += 1
            flip = 0 if dx < 0 else 1
            out.append(f"C {{devices/lab_pin.sym}} {ex} {ey} 0 {flip} {{name=l{lab} sig_type=std_logic lab={net}}}")
    out.append(f"T {{{cell}: gutted pad, devices only. Label draft generated by scripts/make_pad_views.py; "
               f"reference netlist netlist/schematic/{cell}.spice}} 200 -1100 0 0 0.4 0.4 {{}}")
    path = os.path.join(MACRO, "schematic/xschem", cell + ".sch")
    open(path, "w").write("\n".join(out) + "\n")
    return path


def write_sym(cell, block, n_rep, p_rep, src):
    devs, gates = devices(block, n_rep, p_rep)
    pl = ports(gates)
    left = gates
    n = max(len(left), 6)
    h = 20 * (n + 1)
    top, bot = -h // 2, h // 2 + (h // 2) % 10
    lines = ["v {xschem version=3.4.5 file_version=1.2}", "G {}",
             'K {type=subcircuit\nformat="@name @pinlist @symname"\ntemplate="name=x1"\n}', "V {}", "S {}", "E {}",
             f"P 4 5 -120 {top} 120 {top} 120 {bot} -120 {bot} -120 {top} {{}}"]
    pins = []
    for p in pl:
        if p == "PAD":
            pins.append((p, 140, -20, "right"))
        elif p == "ana":
            pins.append((p, 140, 20, "right"))
        elif p in ("DVDD", "VDD"):
            pins.append((p, -40 if p == "DVDD" else 40, top - 20, "top"))
        elif p in ("DVSS", "VSS"):
            pins.append((p, -40 if p == "DVSS" else 40, bot + 20, "bottom"))
        else:
            pins.append((p, -140, top + 20 + 20 * left.index(p), "left"))
    for p, x, y, side in pins:
        lines.append(f"B 5 {x - 2.5} {y - 2.5} {x + 2.5} {y + 2.5} {{name={p} dir=inout}}")
    for p, x, y, side in pins:
        if side == "left":
            lines.append(f"L 4 {x} {y} -120 {y} {{}}")
            lines.append(f"T {{{p}}} -115 {y - 6} 0 0 0.2 0.2 {{}}")
        elif side == "right":
            lines.append(f"L 4 120 {y} {x} {y} {{}}")
            lines.append(f"T {{{p}}} 115 {y - 6} 0 1 0.2 0.2 {{}}")
        elif side == "top":
            lines.append(f"L 4 {x} {y} {x} {top} {{}}")
            lines.append(f"T {{{p}}} {x + 5} {top + 3} 0 0 0.2 0.2 {{}}")
        else:
            lines.append(f"L 4 {x} {bot} {x} {y} {{}}")
            lines.append(f"T {{{p}}} {x + 5} {bot - 17} 0 0 0.2 0.2 {{}}")
    lines.append(f"T {{@symname}} -60 {bot - 40} 0 0 0.25 0.25 {{}}")
    lines.append(f"T {{@name}} 125 {top - 20} 0 0 0.2 0.2 {{}}")
    path = os.path.join(MACRO, "schematic/xschem", cell + ".sym")
    open(path, "w").write("\n".join(lines) + "\n")
    return path


if __name__ == "__main__":
    for cell, (block, n_rep, p_rep, src) in CELLS.items():
        for f in (write_spice, write_sch, write_sym):
            print(f(cell, block, n_rep, p_rep, src))
