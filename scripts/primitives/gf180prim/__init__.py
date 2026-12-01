# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""gf180prim: small layout library for gf180mcuD primitives, KLayout Python API, no GUI needed.

Modules: tech (layers, rules), geom (Box, Builder), route (cuts, straps, via stacks, pins), mos (finger rows,
A B B A pairs, routing to straps), res (ppolyf_u_1k segments and strings), guard (p+ / n+ rings), netlist
(reference netlists for both LVS paths), pdk_pcells (the PDK's own device PCells), checks (DRC/LVS/PEX wrapper).
See scripts/primitives/README.md.
"""
