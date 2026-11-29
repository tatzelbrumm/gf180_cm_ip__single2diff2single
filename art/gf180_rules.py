"""GF180MCU (gf180mcuD, 5 metal levels, 11K top metal = variant D) layer numbers and design rules, read from the PDK's KLayout DRC deck.

Nothing is hard-coded: the layer numbers come from `rule_decks/layers_def.drc` (`name = get_polygons(layer, datatype)`) and the rule
values from the `output('ID', 'ID : text : value')` lines of the rule decks.  The PDK checkout is the wafer.space fork
`github.com/wafer-space/gf180mcu` (`gf180mcuD/libs.tech/klayout/tech/drc`), the one the harness' `run_gen_filled_final_gds.sh` takes its
fill script from.  Set PDK_DRC_DIR to another checkout of that directory if needed.
"""
import os, re, glob

PDK_DRC_DIR = os.environ.get("PDK_DRC_DIR", "/home/user/gf180_pdk_src/ws_gf180/gf180mcuD/libs.tech/klayout/tech/drc")
ART_LAYERS = ["Poly2", "Metal1", "Metal2", "Metal3", "Metal4", "Metal5"]    # bottom to top; Metal5 is the 1.1 um thick top metal of variant D
NAME_OF = {"Poly2": "poly2", "Metal1": "metal1_drawn", "Metal2": "metal2_drawn", "Metal3": "metal3_drawn", "Metal4": "metal4_drawn", "Metal5": "metal5_drawn"}
# rule ids (width, space) per art layer; Metal5 of the 5LM / 11K stack is checked against the metal5 table, the MetalTop table is looked up too
RULE_IDS = {"Poly2": ("PL.1_LV", "PL.3a"), "Metal1": ("M1.1", "M1.2a"), "Metal2": ("M2.1", "M2.2a"), "Metal3": ("M3.1", "M3.2a"),
            "Metal4": ("M4.1", "M4.2a"), "Metal5": ("M5.1", "M5.2a")}
WIDE_SPACE_IDS = {"Metal1": "M1.2b", "Metal2": "M2.2b", "Metal3": "M3.2b", "Metal4": "M4.2b", "Metal5": "M5.2b"}   # space to wide metal (> 10 um)
AREA_IDS = {"Metal1": "M1.3", "Metal2": "M2.3", "Metal3": "M3.3", "Metal4": "M4.3", "Metal5": "M5.3"}


def layer_numbers():
    """{'poly2': (30, 0), 'metal1_drawn': (34, 0), 'pmndmy': (152, 5), ...} from layers_def.drc."""
    txt = open(os.path.join(PDK_DRC_DIR, "rule_decks", "layers_def.drc")).read()
    return {m.group(1): (int(m.group(2)), int(m.group(3))) for m in re.finditer(r"^\s*(\w+)\s*=\s*get_polygons\((\d+),\s*(\d+)\)", txt, re.M)}


def _all_rule_lines():
    out = []
    for f in sorted(glob.glob(os.path.join(PDK_DRC_DIR, "rule_decks", "*.drc"))):
        out += re.findall(r"\.output\(\s*'([^']+)',\s*'([^']*)'", open(f).read())
    return out


def rule_values(rule_id):
    """All values (um) quoted in the description lines of `rule_id` (a rule can appear for several options)."""
    vals = []
    for rid, desc in _all_rule_lines():
        if rid == rule_id:
            m = re.findall(r":\s*([0-9]*\.?[0-9]+)\s*(?:µm|um)", desc)
            if m:
                vals.append(float(m[-1]))
    return vals


def layer_rules():
    """{'Metal1': {'w': 0.23, 's': 0.23, 's_wide': 0.3, 'area': 0.1444}, ...}; the largest value found for a rule id is taken (conservative)."""
    out = {}
    for L in ART_LAYERS:
        w, s = RULE_IDS[L]
        e = {"w": max(rule_values(w)), "s": max(rule_values(s))}
        if L in WIDE_SPACE_IDS:
            e["s_wide"] = max(rule_values(WIDE_SPACE_IDS[L])); e["area"] = max(rule_values(AREA_IDS[L]))
        out[L] = e
    # In the 5LM stack Metal5 is the top metal (rule_decks/layers_def.drc: top_metal = metal5), so the MetalTop table applies to it as well; for the 9K / 11K
    # top metal of variant D it is 0.44 / 0.46 um (0.6 um to wide metal, minimum area 0.5625 um2), coarser than the generic Metal5 table.
    m5 = out["Metal5"]
    m5["w"] = max(m5["w"], max(rule_values("MT.1"))); m5["s"] = max(m5["s"], max(rule_values("MT.2a")))
    m5["s_wide"] = max(m5["s_wide"], max(rule_values("MT.2b"))); m5["area"] = max(m5["area"], max(rule_values("MT.4")))
    return out


def gds_layer(art_layer):
    return layer_numbers()[NAME_OF[art_layer]]


def marker_layers():
    ln = layer_numbers()
    return {"NDMY": ln["ndmy"], "PMNDMY": ln["pmndmy"]}


if __name__ == "__main__":
    ln = layer_numbers()
    for L in ART_LAYERS:
        print(L, gds_layer(L))
    print("markers", marker_layers())
    for k, v in layer_rules().items():
        print(k, v)
