"""Block symbols of the g2-slot cells in the style of the IHP symbols (tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single):
outline body (P 4 polygon, no filled box), 20-unit pin stubs (L 4), supplies on top / bottom, inputs left, outputs right,
pin labels inside, @symname below, @name above. The B 5 pin records are written in the .subckt port order (xschem's
@pinlist order). Where an IHP symbol of the same block exists, the pins it shares (by name, or through RENAME) keep its
positions, so the IHP sheets' wires land on them.
Usage: make_syms.py [cell ...]"""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
import xs
IHP = os.environ.get("IHP_REPO", "/home/user/tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single")
NL = lambda c: f"{xs.ROOT}/macros/{c}/netlist/source/{c}.spice"
# cell: (netlist, output dir, IHP symbol or None, rename IHP pin -> gf180 pin, side of new pins, description)
SYMS = {
    "oa_core_pd": (NL("oa_core_pd"), "oa_core_pd", None, {}, {"vpg": "R", "vpc": "R", "en": "L", "en_b": "L"},
                   "oa_core_pd: Oguey-Aebischer reference core, 6 V devices; vpg / vpc gate lines out"),
    "bg_core_pd": (NL("bg_core_pd"), "bg_core_pd", "bg_core_pd", {"en_3v3": "en", "en_3v3_b": "en_b"}, {"vpg": "R", "vpc": "R"},
                   "bg_core_pd: bandgap-type reference core (ppolyf_u_1k, vertical pnp), 6 V devices"),
    "bias_dist_pd": (NL("bias_dist_pd"), "bias_dist_pd", None, {}, {},
                     "bias_dist_pd: reference legs from the OA or the bandgap core (selbg), per-leg enables"),
    "bias_tree_rb": (f"{xs.ROOT}/macros/pad_ref_rb/netlist/source/pad_ref_rb.spice", "pad_ref_rb", "bias_tree_rb",
                     {"en_3v3": "en", "en_3v3_b": "en_b"}, {}, "bias_tree_rb: input of the replica bias (iref -> ni, vbp, vbnc)"),
    "vcm_rb": (f"{xs.ROOT}/macros/pad_ref_rb/netlist/source/pad_ref_rb.spice", "pad_ref_rb", "vcm_rb",
               {"en_3v3_b": "en_b", "ni": "ivcm"}, {}, "vcm_rb: the pads' vcm from ivcm * RVCM, OTA follower"),
    "vref_s2d_rb": (f"{xs.ROOT}/macros/pad_ref_rb/netlist/source/pad_ref_rb.spice", "pad_ref_rb", "vref_s2d_rb",
                    {"en_3v3_b": "en_b"}, {}, "vref_s2d_rb: the S2D pad's vref (source follower from vbnc)"),
    "bypass_rb": (f"{xs.ROOT}/macros/pad_ref_rb/netlist/source/pad_ref_rb.spice", "pad_ref_rb", "bypass_rb", {}, {},
                  "bypass_rb: bypass capacitors on vcm / vref"),
    "pad_ref_rb": (NL("pad_ref_rb"), "pad_ref_rb", "pad_ref_rb",
                   {"vddh": "vdd", "vssh": "vss", "en_3v3": "en", "en_3v3_b": "en_b"}, {"ivcm": "L"},
                   "pad_ref_rb: replica bias of the pads (vcm, vref) from iref / ivcm"),
    "s16_mode": (f"{xs.ROOT}/macros/s16_ctrl/netlist/source/s16_ctrl.spice", "s16_ctrl", None, {}, {},
                 "s16_mode: mode decoder of slot 16 (glue gates on vdd_3v3)"),
    "s16_ls5": (f"{xs.ROOT}/macros/s16_ctrl/netlist/source/s16_ctrl.spice", "s16_ctrl", None, {}, {},
                "s16_ls5: 3.3 V -> vdd_5v0 shift with out / out_b (level_shift_5v)"),
    "gf180_cm_ip__single2diff2single": (f"{xs.ROOT}/netlist/source/gf180_cm_ip__single2diff2single.spice", "@top", None, {},
                                        {"s16_an_0": "L", "s16_an_1": "R", **{f"dig_out{i}": "R" for i in range(12)}},
                                        "gf180_cm_ip__single2diff2single: project top, slot 16 with its two analog pads"),
    "slot_16": (f"{xs.ROOT}/macros/slot_16/netlist/source/slot_16.spice", "slot_16", None, {},
                {**{p: "R" for p in ("s16_an_0_outp", "s16_an_0_outn", "s16_an_0_vcm", "s16_an_0_vref", "s16_an_0_iref",
                                     "s16_an_0_en_3v3", "s16_an_0_en_3v3_b", "s16_an_1_vinp", "s16_an_1_vinn", "s16_an_1_vref",
                                     "s16_an_1_iref", "s16_an_1_en_3v3", "s16_an_1_en_3v3_b")},
                 **{f"dig_out{i}": "R" for i in range(12)}},
                "slot_16: slot 16 (references, distribution, replica bias, control)"),
    "s16_ctrl": (f"{xs.ROOT}/macros/s16_ctrl/netlist/source/s16_ctrl.spice", "s16_ctrl", None, {}, {},
                 "s16_ctrl: enable, mode decode and switch matrix of slot 16"),
}
PITCH = {"slot_16": 40, "gf180_cm_ip__single2diff2single": 40}   # pin spacing where 20 crowds the wires of the sheet that places the symbol
SUPPLY_TOP = {"vdd", "vdd3", "vdd5", "vddh", "vdd5v0", "vddd", "vdd_3v3", "vdd_5v0"}
SUPPLY_BOT = {"vss", "vssh", "vss5v0", "vss3v3", "vss_3v3", "vss_5v0"}
OUTS = {"vpg", "vpc", "vcm", "vref", "ni", "vbp", "vbnc", "out", "out_b", "iout0", "iout1", "iout2", "ivcm_o",
        "en", "ld", "lx", "sb", "bd", "rc", "oa", "bs", "en_3v3", "en_3v3_b", "en5", "en5_b", "oa5", "oa5_b", "bg5",
        "bg5_b", "bs5", "bs5_b", "outp", "outn", "bus0", "bus1", "vcm_pad", "vref_pad", "iout0", "ivcm"}

def _ihp_sym(name):
    import glob
    f = glob.glob(f"{IHP}/macros/*/schematic/xschem/{name}.sym")
    return f[0] if f else None

def ihp_pins(name):
    f = _ihp_sym(name)
    return {n: (x, y) for n, x, y in xs.sym_info_path(f)["pins"]} if f else {}

def ihp_body(name):
    """half width / half height of the IHP symbol's outline polygon (P 4), or None"""
    f = _ihp_sym(name)
    m = f and re.search(r"^P 4 5 ([-\d. ]+)\{", open(f).read(), re.M)
    if not m:
        return None
    v = [float(x) for x in m.group(1).split()]
    return max(abs(x) for x in v[0::2]), max(abs(y) for y in v[1::2])

def side_of(cell, p, newside):
    if p in SUPPLY_TOP:
        return "T"
    if p in SUPPLY_BOT:
        return "B"
    if p in newside:
        return newside[p]
    if cell in ("s16_mode", "s16_ls5", "s16_ctrl", "bias_dist_pd") and p in OUTS and not (cell == "s16_mode" and p == "enable"):
        return "R"
    if cell == "s16_ctrl" and p in ("vinp", "vinn", "vcm_rb", "vref_rb"):
        return "R"
    if cell == "bias_dist_pd" and p in ("iout0", "iout1", "iout2", "ivcm"):
        return "R"
    if cell in ("bias_tree_rb",) and p in ("ni", "vbp", "vbnc"):
        return "R"
    if p in ("vcm", "vref", "vpg", "vpc"):
        return "R"
    return "L"

def write(cell):
    net, d, ihp, ren, newside, desc = SYMS[cell]
    ports = xs.read_spice(net)[cell]["ports"]
    old = {ren.get(n, n): xy for n, xy in (ihp_pins(ihp).items() if ihp else [])}
    pos = {p: old[p] for p in ports if p in old}
    sides = {s: [p for p in ports if p not in pos and side_of(cell, p, newside) == s] for s in "LRTB"}
    # body: from the IHP pins, else from the pin counts
    nl = max(len(sides["L"]), 1); nr = max(len(sides["R"]), 1)
    if pos:
        xs_ = [x for x, _ in pos.values()]; ys = [y for _, y in pos.values()]
        W = max(abs(x) for x in xs_ if abs(x) > 0) - 20 if any(abs(x) > 0 for x in xs_) else 80
        H = max(abs(y) for y in ys) - 20 if ys else 60
        if ihp and ihp_body(ihp):
            W, H = ihp_body(ihp)
        free = {s: sorted({round(y) for (x, y) in pos.values() if (x < 0 if s == "L" else x > 0)}) for s in "LR"}
        for s in "LR":   # new side pins below the existing ones, 20 apart
            y0 = (max(free[s]) + 20) if free[s] else -H + 20
            for i, p in enumerate(sides[s]):
                pos[p] = ((-W - 20) if s == "L" else (W + 20), y0 + 20 * i)
                H = max(H, abs(y0 + 20 * i) + 20)
    else:
        pitch = PITCH.get(cell, 20)
        W = {"s16_ctrl": 100, "slot_16": 140, "gf180_cm_ip__single2diff2single": 140}.get(cell, 80)
        H = max(nl, nr) * pitch // 2 + 20
        for s in "LR":
            for i, p in enumerate(sides[s]):
                pos[p] = ((-W - 20) if s == "L" else (W + 20), -H + 20 + pitch * i)
    for s, sgn in (("T", -1), ("B", 1)):
        for i, p in enumerate(sides[s]):
            pos[p] = (40 * i - 20 * (len(sides[s]) - 1), sgn * (H + 20))
    L = ["v {xschem version=3.4.8RC file_version=1.3}", "G {}",
         'K {type=subcircuit\nformat="@name @pinlist @symname"\ntemplate="name=x1"\n' + f'description="{desc}"\n}}',
         "V {}", "S {}", "F {}", "E {}"]
    for p in ports:
        x, y = pos[p]
        if abs(y) > H:      # top / bottom
            L.append(f"L 4 {x:g} {y:g} {x:g} {y - 20 * (1 if y > 0 else -1):g} {{}}")
        else:
            L.append(f"L 4 {x:g} {y:g} {x - 20 * (1 if x > 0 else -1):g} {y:g} {{}}")
    for p in ports:
        x, y = pos[p]
        dr = "inout" if (p in SUPPLY_TOP | SUPPLY_BOT) else ("out" if x > 0 and abs(y) <= H else "in")
        L.append(f"B 5 {x - 2.5:g} {y - 2.5:g} {x + 2.5:g} {y + 2.5:g} {{name={p} dir={dr}}}")
    for p in ports:
        x, y = pos[p]
        if abs(y) > H:
            L.append(f"T {{{p}}} {x + 4:g} {(-H + 2) if y < 0 else (H - 22):g} 0 0 0.2 0.2 {{}}")
        elif x < 0:
            L.append(f"T {{{p}}} {-W + 4:g} {y - 7:g} 0 0 0.2 0.2 {{}}")
        else:
            L.append(f"T {{{p}}} {W - 4:g} {y - 7:g} 0 1 0.2 0.2 {{}}")
    L.append(f"P 4 5 {-W:g} {-H:g} {W:g} {-H:g} {W:g} {H:g} {-W:g} {H:g} {-W:g} {-H:g} {{}}")
    L.append(f"T {{@symname}} {-W + 10:g} {H + 4:g} 0 0 0.25 0.25 {{}}")
    L.append(f"T {{@name}} {W - 20:g} {-H - 20:g} 0 0 0.2 0.2 {{}}")
    out = f"{xs.ROOT}/schematic/xschem/{cell}.sym" if d == "@top" else f"{xs.ROOT}/macros/{d}/schematic/xschem/{cell}.sym"
    open(out, "w").write("\n".join(L) + "\n")
    xs._cache.clear()
    return out

if __name__ == "__main__":
    for c in sys.argv[1:] or list(SYMS):
        print(c, os.path.relpath(write(c), xs.ROOT))
