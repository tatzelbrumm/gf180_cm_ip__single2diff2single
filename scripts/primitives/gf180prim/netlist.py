# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Reference netlists written by the generators, in the two dialects the two LVS paths read.

- KLayout (PDK deck gf180mcu.lvs): CDL-like, `M` for MOS with total W (KLayout's device combination adds the
  fingers' widths; run the deck with combine=true), `R a b sub model W= L=` for resistors (the deck's reader takes
  W and L, computes nothing from R).
- Magic + netgen (sak-lvs.sh): xschem-style `X` instances, `W= L= nf=` for MOS, `r_width= r_length=` for the
  resistors (the parameter names of the PDK's netgen setup file).

One Netlist object, two writers, so both paths compare against the same circuit.
"""


def _u(x):
    """um value -> SPICE string with the u suffix, no float noise."""
    s = f"{x:.6f}".rstrip("0").rstrip(".")
    return f"{s}u"


class Netlist:
    def __init__(self, name, ports):
        self.name = name
        self.ports = list(ports)
        self.devs = []

    def mos(self, name, d, g, s, b, model, w, l, nf=1):
        """w: total width in um (all fingers), l in um."""
        self.devs.append(("M", name, (d, g, s, b), model, dict(w=w, l=l, nf=nf)))

    def res(self, name, a, b, sub, model, w, l):
        """w, l: body width and length in um (the RES_MK box)."""
        self.devs.append(("R", name, (a, b, sub), model, dict(w=w, l=l)))

    def cdl(self):
        out = [f"* reference netlist of {self.name} for KLayout LVS (gf180prim)",
               f".SUBCKT {self.name} {' '.join(self.ports)}"]
        for kind, name, nets, model, p in self.devs:
            if kind == "M":
                out.append(f"M{name} {' '.join(nets)} {model} W={_u(p['w'])} L={_u(p['l'])}")
            else:
                out.append(f"R{name} {' '.join(nets)} {model} W={_u(p['w'])} L={_u(p['l'])}")
        out.append(f".ENDS {self.name}")
        return "\n".join(out) + "\n"

    def spice(self):
        out = [f"* reference netlist of {self.name} for Magic + netgen LVS (gf180prim)",
               f".subckt {self.name} {' '.join(self.ports)}"]
        for kind, name, nets, model, p in self.devs:
            if kind == "M":
                out.append(f"XM{name} {' '.join(nets)} {model} L={_u(p['l'])} W={_u(p['w'])} nf={p['nf']} m=1")
            else:
                out.append(f"XR{name} {' '.join(nets)} {model} r_width={_u(p['w'])} r_length={_u(p['l'])} m=1")
        out.append(".ends")
        return "\n".join(out) + "\n"

    def write(self, cdl_path=None, spice_path=None):
        if cdl_path:
            open(cdl_path, "w").write(self.cdl())
        if spice_path:
            open(spice_path, "w").write(self.spice())
