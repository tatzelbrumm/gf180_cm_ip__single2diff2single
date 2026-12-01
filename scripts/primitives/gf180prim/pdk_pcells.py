# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""The PDK's own device PCells (library gf180mcu_klayoutapi: 31 cells) from standalone Python.

    from gf180prim import pdk_pcells
    pdk_pcells.place(builder, "ppolyf_u_high_Rs_resistor", {"volt": "5/6V", "w": 20.0, "l": 1.0}, x, y)

Findings (g1-klayout-flow, 2026-12-01): the library loads in plain `python3` once `klayout.db` is registered as
`pya` and USER is set. `pfet`/`nfet` with volt="6V", bulk="Guard Ring" are DRC clean alone; with bulk="None" they
violate DF.13_MV (no well/substrate tap within 15 um). Note the parameter names of the high-Rs resistor:
`w` is the body *length* and `l` the *width* (their descriptions say so). A PCell cell placed with no
connection to anything has no pins, and the LVS deck then drops its devices from the extracted netlist: connect
and label it before judging LVS.
"""
import os
import sys

_LIB = "gf180mcu_klayoutapi"


def load():
    import klayout.db as pya
    os.environ.setdefault("USER", "root")
    sys.modules.setdefault("pya", pya)
    p = os.path.join(os.environ.get("PDKPATH", "/foss/pdks/gf180mcuD"), "libs.tech/klayout/tech/pymacros")
    if p not in sys.path:
        sys.path.insert(0, p)
    if pya.Library.library_by_name(_LIB) is None:
        from klayout_api_cells import gf180mcu_klayoutapi
        gf180mcu_klayoutapi()
    return pya.Library.library_by_name(_LIB)


def names():
    return sorted(load().layout().pcell_names())


def params(name):
    decl = load().layout().pcell_declaration(name)
    return {p.name: (p.default, p.description, list(p.choice_values() or [])) for p in decl.get_parameters()}


def place(b, name, prm, x=0.0, y=0.0, rot=0, mirror=False):
    """Instantiate PCell `name` with parameters `prm` into Builder b at (x, y). Returns the PCell variant cell."""
    import klayout.db as kdb
    load()
    c = b.layout.create_cell(name, _LIB, prm)
    if c is None:
        raise ValueError(f"PCell {name} not found in {_LIB}")
    b.cell.insert(kdb.DCellInstArray(c.cell_index(), kdb.DCplxTrans(1.0, rot, mirror, x, y)))
    return c
