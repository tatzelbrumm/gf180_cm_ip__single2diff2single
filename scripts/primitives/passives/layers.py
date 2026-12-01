# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""GF180MCU (gf180mcuD) layer numbers and the design-rule numbers the passive primitives use.

Layer numbers: PDK file libs.tech/klayout/tech/gf180mcu.lyp. Rule numbers: the PDK's KLayout DRC deck
(libs.tech/klayout/tech/drc/rule_decks/*.rb); each constant names the rule it comes from. All lengths in um.
"""

# ---- layers (GDS layer, datatype)
COMP = (22, 0)
NWELL = (21, 0)
DNWELL = (12, 0)
LVPWELL = (204, 0)
DUALGATE = (55, 0)
POLY2 = (30, 0)
NPLUS = (32, 0)
PPLUS = (31, 0)
SAB = (49, 0)
CONTACT = (33, 0)
METAL1 = (34, 0)
VIA1 = (35, 0)
METAL2 = (36, 0)
VIA2 = (38, 0)
METAL3 = (42, 0)
RESISTOR = (62, 0)      # HRES in Magic: marks the high-Rs (1k) poly resistor
RES_MK = (110, 5)       # RESDEF in Magic: resistor body marker
CAP_MK = (117, 5)
MOS_CAP_MK = (166, 5)
DRC_BJT = (127, 5)
LVS_BJT = (118, 5)
GUARD_RING_MK = (167, 5)
PR_BNDRY = (0, 0)
METAL1_LABEL = (34, 10)
METAL2_LABEL = (36, 10)
METAL3_LABEL = (42, 10)

# ---- rules (um)
GRID = 0.005
CO_SIZE = 0.22          # CO.1
CO_SPACE = 0.25         # CO.2a (single rows; 0.28 in 4x4 and larger arrays, CO.2b)
CO_SPACE_ARRAY = 0.28   # CO.2b
CO_POLY_ENC = 0.07      # CO.3
CO_COMP_ENC = 0.07      # CO.4
M1_CO_ENC_EOL = 0.06    # CO.6a / CO.6b
M1_W = 0.23             # M1.1
M1_S = 0.23             # M1.2a
M2_W = 0.28             # M2.1
M2_S = 0.28             # M2.2a
V1_SIZE = 0.26          # V1.1
V1_SPACE = 0.26         # V1.2a
V1_ENC_EOL = 0.06       # V1.3c / V1.4b (metal lines < 0.34 um)
COMP_W_MV = 0.30        # DF.1a_MV
PP_COMP_ENC = 0.16      # PP.5 (outside DNWELL)
PP_W = 0.40             # PP.1
PP_S = 0.40             # PP.2
DV_COMP_ENC = 0.24      # DV.6
DV_POLY_ENC = 0.40      # DV.8
# high-Rs poly resistor (hres.rb); head geometry as in the PDK PCell draw_ppolyf_u_high_Rs_res (draw_res.py:2853)
HRES_W_MIN = 1.00       # HRES.2
HRES_S = 0.40           # HRES.3
HRES_RES_ENC = 0.40     # HRES.4 (RESISTOR layer over Poly2)
HRES_RES_COMP = 0.30    # HRES.6
HRES_PP_CO_ENC = 0.20   # HRES.7
HRES_SAB_CO = 0.22      # HRES.8
HRES_SAB_W_ENC = 0.28   # HRES.9
HRES_PP_SAB = 0.10      # HRES.10 (exact)
HEAD = 0.64             # Poly2 beyond the body at each end (PCell poly_res_enc)
HEAD_PP_EXT = 0.18      # PPlus beyond the head (PCell implant_poly_enc)
# Contact row of the head, distance from the body edge: 0.32 .. 0.54. Magic's DRC (gf180mcuD-cifout.tech:861-884,
# res_cont_space_min / res_no_cont) wants the contacts exactly SAB (0.1) + 0.22 from the body, no farther than 0.54;
# the PDK PCell's 0.35 .. 0.57 fails it there. The KLayout deck accepts both (HRES.8 >= 0.22, HRES.7 PPlus 0.28 here).
HEAD_M1 = (0.26, 0.60)  # Metal1 pad of the head (contact + 0.06)
HEAD_CO = (0.32, 0.54)  # contact row of the head
PL_GR_S_MV = 0.30       # PL.5a_MV field Poly2 to guard ring
SB_COMP_S = 0.22        # SB.3

# ---- model constants of ppolyf_u_1k / ppolyf_u_1k_6p0 (sm141064.ngspice:38782-38874)
RSH_1K = 1000.0         # ohm/sq, body
RT_1K = 85.45           # ohm/sq of the 1 um terminal region at each end
DW_1K = 0.0148          # um, width reduction per side
DL_1K = 3.85e-5         # um, length reduction per side
