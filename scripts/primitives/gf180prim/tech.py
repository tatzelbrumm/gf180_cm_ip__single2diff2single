# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""gf180mcuD layer numbers and the design-rule values the generators use.

Every value below was read from the PDK's KLayout DRC deck of open_pdks e7a6777
(`$PDKPATH/libs.tech/klayout/tech/drc/rule_decks/*.rb`, `generic_layers.rb`); the rule name is given so it can be
checked. Values marked "margin" are deliberately larger than the rule (guard structures may be overdesigned).
The final authority is always the DRC run (gf180prim.checks.drc), not this table.
"""

GRID = 0.005  # manufacturing grid in um (the deck's off-grid check)
DBU = 0.001   # GDS database unit in um

# (GDS layer, datatype), names as in the DRC/LVS decks
L = {
    "nwell": (21, 0),
    "comp": (22, 0),
    "poly": (30, 0),       # poly2
    "pplus": (31, 0),
    "nplus": (32, 0),
    "contact": (33, 0),
    "m1": (34, 0), "m1_label": (34, 10), "m1_pin": (34, 10),
    "via1": (35, 0),
    "m2": (36, 0), "m2_label": (36, 10),
    "via2": (38, 0),
    "m3": (42, 0), "m3_label": (42, 10),
    "via3": (40, 0),
    "m4": (46, 0), "m4_label": (46, 10),
    "via4": (41, 0),
    "m5": (81, 0), "m5_label": (81, 10),
    "sab": (49, 0),        # salicide block
    "dualgate": (55, 0),   # thick gate oxide: 5 V / 6 V devices
    "resistor": (62, 0),   # "RESISTOR" (high-Rs poly implant region), drawn like the PDK PCell does
    "res_mk": (110, 5),    # resistor marker: defines the resistor body (L x W) for LVS
    "v5_xtor": (112, 1),   # 5 V marker (NOT drawn for 6 V devices; with it the device extracts as *_05v0)
    "pr_bndry": (0, 0),    # place-and-route boundary
    "poly_label": (30, 10),
}

# metal stack: name -> (drawn layer, label layer); via between metal i and i+1
METALS = ["m1", "m2", "m3", "m4", "m5"]
VIAS = {("m1", "m2"): "via1", ("m2", "m3"): "via2", ("m3", "m4"): "via3", ("m4", "m5"): "via4"}

R = {
    # COMP (diffusion)
    "comp_w": 0.30,            # DF.1a_MV
    "comp_s": 0.36,            # DF.3a_MV (COMP space, 6 V)
    "sd_ext": 0.40,            # DF.6_MV COMP beyond gate (source/drain overhang)
    "nw_enc_pcomp": 0.60,      # DF.4c_MV
    "nw_enc_ncomp": 0.16,      # DF.4d_MV
    "nw_s_ncomp": 0.60,        # DF.16_MV nwell to NCOMP outside nwell
    "nw_s_pcomp": 0.16,        # DF.17_MV nwell to PCOMP outside nwell
    "tap_dist_max": 15.0,      # DF.13_MV / DF.14_MV: tap within 15 um of every device COMP
    # poly
    "poly_w": 0.20,            # PL.1_MV interconnect
    "poly_s": 0.24,            # PL.3a
    "poly_endcap": 0.22,       # PL.4_MV
    "poly_s_comp": 0.30,       # PL.5a_MV / PL.5b_MV field poly to COMP
    "gate_l_min_p6": 0.55,     # PL.2 (6 V PMOS)
    "gate_l_min_n6": 0.70,     # PL.2 (6 V NMOS)
    # contact
    "co_w": 0.22,              # CO.1
    "co_s": 0.25,              # CO.2a
    "co_s_big": 0.28,          # CO.2b (4x4 or larger arrays)
    "co_enc_poly": 0.07,       # CO.3
    "co_enc_comp": 0.07,       # CO.4
    "co_s_gate": 0.15,         # CO.7 COMP contact to poly
    "poly_co_s_comp": 0.17,    # CO.8 poly contact to COMP
    "m1_enc_co": 0.06,         # CO.6a/b (end of line); 0.005 otherwise; we use 0.06 everywhere (margin)
    # implants
    "imp_w": 0.40,             # NP.1 / PP.1
    "imp_s": 0.40,             # NP.2 / PP.2
    "imp_enc_comp": 0.16,      # NP.5b, PP.5b
    "imp_enc_gate": 0.23,      # NP.5a / PP.5a overlap of gate (beyond COMP, along the poly)
    "imp_s_comp": 0.16,        # NP.3a / PP.3a implant to opposite-type COMP
    "imp_area": 0.35,          # NP.8a / PP.8a
    # well
    "nw_w": 0.86,              # NW.1a_MV
    "nw_s_diff": 1.70,         # NW.2b_MV
    # dualgate
    "dg_enc_comp": 0.24,       # DV.6
    "dg_enc_poly": 0.40,       # DV.8
    "dg_w": 0.70,              # DV.5
    "dg_s": 0.44,              # DV.2
    # metals and vias
    "m1_w": 0.23, "m1_s": 0.23,
    "m2_w": 0.28, "m2_s": 0.28,
    "mx_w": 0.28, "mx_s": 0.28,   # metal3..metal5
    "via_w": 0.26, "via_s": 0.26,  # Vn.1, Vn.2a
    "via_s_big": 0.36,             # Vn.2b (large arrays)
    "m_enc_via": 0.06,             # Vn.3c/Vn.4 end of line 0.06 (0.01 otherwise); 0.06 everywhere (margin)
    # high-Rs poly resistor (ppolyf_u_1k)
    "hres_w_min": 1.0,         # HRES.2
    "hres_s": 0.40,            # HRES.3
    "hres_res_enc": 0.40,      # HRES.4 RESISTOR (62/0) over poly
    "hres_res_s_comp": 0.30,   # HRES.6
    "hres_pp_enc_co": 0.20,    # HRES.7
    "hres_sab_s_co": 0.22,     # HRES.8
    "hres_sab_enc_w": 0.28,    # HRES.9 SAB beyond poly in width direction
    "hres_pp_ov_sab": 0.10,    # HRES.10 (min and max)
}

SHEET_RES = {"ppolyf_u_1k": 1000.0, "ppolyf_u_1k_6p0": 1000.0}  # ohm/sq, nominal (the LVS deck's value)


def snap(x):
    """Round a coordinate in um to the manufacturing grid."""
    return round(round(x / GRID) * GRID, 6)


def snap_up(x):
    import math
    return round(math.ceil(round(x / GRID, 6)) * GRID, 6)


def snap_down(x):
    import math
    return round(math.floor(round(x / GRID, 6)) * GRID, 6)
