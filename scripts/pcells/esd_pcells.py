# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""KLayout PCell library gf180_cm_esd: the ESD transistor blocks of gf180mcu_ocd_io as parametric cells.

  esd_nmos : output / clamp NMOS block (nfet_06v0_dss, 8 fingers, drain silicide block, guard ring, metal stacks)
  esd_pmos : output / clamp PMOS block (pfet_06v0_dss, 12 fingers)
  esd_outdrv : the whole output block of a pad (both groups and their pad wiring) with replica legs: legs whose
               drain is taken off the pad and, optionally, joined to their own gates

Parameters: finger width w, gate length l, template (which hand-drawn reference is stretched), metal3 (keep the
Metal3 straps and Via2 that tie the block to the pad's supply rails), guideline (refuse sizes outside the foundry
manual's rules for ESD transistors, which the DRC deck does not check). At the default parameters each cell is the
PDK reference cell, shape for shape. See README.md.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
try:
    import pya
except ImportError:
    import klayout.db as pya
from esd_cells import FAMILIES, template, generate, generate_outdrv, OUTDRV
from esd_stretch_engine import StretchError
from esd_klayout import to_cell

LIBRARY = "gf180_cm_esd"


class EsdBlock(pya.PCellDeclarationHelper):
    def __init__(self, family, default_template):
        super().__init__()
        self.family = family
        _, info = template(family, default_template)
        self.param("w", self.TypeDouble, "Finger width W (um)", default=info["w"] / 1000)
        self.param("l", self.TypeDouble, "Gate length L (um)", default=info["l"] / 1000)
        self.param("template", self.TypeString, "Template (reference cell that is stretched)", default="auto",
                   choices=[("auto: nearest in W", "auto")] + [(f"{t}: {c}", t) for t, c in FAMILIES[family]["templates"].items()])
        self.param("metal3", self.TypeBoolean, "Metal3 straps and Via2 to the pad rails", default=True)
        self.param("guideline", self.TypeBoolean, "Refuse sizes outside the foundry's ESD transistor rules", default=True)
        self.param("nf", self.TypeInt, "Fingers", default=info["nf"], readonly=True)
        self.param("w_total", self.TypeDouble, "Total width (um)", default=info["w"] * info["nf"] / 1000, readonly=True)
        self.param("status", self.TypeString, "Status", default="ok", readonly=True)

    def display_text_impl(self):
        return f"{self.family} W={self.w:g} L={self.l:g} nf={self.nf} ({self.template})"

    def coerce_parameters_impl(self):
        self.w = round(self.w / 0.005) * 0.005
        self.l = round(self.l / 0.005) * 0.005
        try:
            _, meta = generate(self.family, self.w, self.l, self.template, self.metal3, self.guideline)
            self.nf = meta["nf"]; self.w_total = meta["w_total_um"]; self.status = "ok, template " + meta["template"] + ("; outside: " + "; ".join(meta["guideline_broken"]) if meta["guideline_broken"] else "")
        except StretchError as e:
            self.status = "refused: " + str(e)

    def produce_impl(self):
        try:
            g, _ = generate(self.family, self.w, self.l, self.template, self.metal3, self.guideline)
        except StretchError:
            return            # empty cell; the reason is in the status parameter
        to_cell(g, self.layout, self.cell)


class EsdOutDrv(pya.PCellDeclarationHelper):
    """The whole output block of a pad (NMOS and PMOS groups with their pad wiring), with replica legs."""
    def __init__(self):
        super().__init__()
        self.param("template", self.TypeString, "Template (PDK output block)", default="24T",
                   choices=[(f"{t}: {c}", t) for t, c in OUTDRV.items()])
        self.param("n_replica", self.TypeString, "NMOS replica legs (indices from the left, e.g. 1 or 0,3)", default="")
        self.param("p_replica", self.TypeString, "PMOS replica legs (indices from the left)", default="")
        self.param("diode", self.TypeBoolean, "Join each replica drain to its own gates (diode-connected)", default=True)
        self.param("status", self.TypeString, "Status", default="ok", readonly=True)

    @staticmethod
    def _idx(s):
        return tuple(int(v) for v in str(s).replace(";", ",").split(",") if v.strip() != "")

    def display_text_impl(self):
        return f"esd_outdrv {self.template} nrep[{self.n_replica}] prep[{self.p_replica}]"

    def coerce_parameters_impl(self):
        try:
            _, meta = generate_outdrv(self.template, self._idx(self.n_replica), self._idx(self.p_replica), self.diode)
            self.status = "ok; " + ", ".join(f"{r['name']} W {r['w_um']:g}" for r in meta["replicas"])
        except (StretchError, ValueError) as e:
            self.status = "refused: " + str(e)

    def produce_impl(self):
        try:
            g, _ = generate_outdrv(self.template, self._idx(self.n_replica), self._idx(self.p_replica), self.diode)
        except (StretchError, ValueError):
            return
        to_cell(g, self.layout, self.cell)


class EsdLibrary(pya.Library):
    def __init__(self):
        self.description = "ESD transistor blocks of gf180mcu_ocd_io, parametric (template stretch)"
        self.layout().register_pcell("esd_nmos", EsdBlock("esd_nmos", "4T"))
        self.layout().register_pcell("esd_pmos", EsdBlock("esd_pmos", "4T"))
        self.layout().register_pcell("esd_outdrv", EsdOutDrv())
        self.register(LIBRARY)


def load():
    if pya.Library.library_by_name(LIBRARY) is None:
        EsdLibrary()
    return pya.Library.library_by_name(LIBRARY)


if __name__ != "__main__":
    pass
