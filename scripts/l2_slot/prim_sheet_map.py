#!/usr/bin/env python3
"""Primitive-to-schematic map (session l2-slot, repartition task phase 1 item 5, owner 2026-12-03).

For every sheet under slot_16.sch: each MOSFET (and MOS capacitor) instance on the sheet, the layout primitive cell
that draws it (as built now: s16_core, s16_bg, slot_16, s16_ctrl), the instance's xschem position and its
finger / row / slot index inside the primitive (from the primitive's own placement data, JSON of the pinned commit).
Writes the Markdown tables to stdout and one annotated image per sheet: a copy of the sheet with a box and the
primitive's name around every mapped instance, exported by xschem (headless, as scripts/g2slot/render_sheet.sh),
as <out>/<sheet>_prims.svg and .png. Devices a primitive draws that no sheet instance has (dummies) are listed per
sheet. The sheets are read from a checkout of `migration`; nothing in it is changed (temporary copies are removed).

    git worktree add --detach /tmp/mig origin/migration
    python3 scripts/l2_slot/prim_sheet_map.py /tmp/mig docs/migration/l2-slot/render > map.md
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
PMOS = ("ff6264e", "macros/l1_pmos_primitives", "macros/l1_pmos_primitives/layout/{c}.json")
NMOS = ("2686c53", "macros/nmos_primitives", "macros/nmos_primitives/layout/{c}.json")
LOCAL = (None, "macros/s16_core/layout/klayout/prims", "macros/s16_core/layout/klayout/prims/{c}.json")
PASS = ("a242703", "macros/passives", None)
LIB = {"pmos_oa_mirror": PMOS, "pmos_oa_cascodes": PMOS, "pmos_slot_switches": PMOS, "pmos_rb_tails": PMOS,
       "pmos_rb_tubs": PMOS, "pmos_bg_mirror": PMOS, "pmos_bg_cascodes": PMOS, "pmos_bg_leg_cascodes": PMOS,
       "oa_npair_slot": NMOS, "oa_triode_slot": NMOS, "oa_nsmall_slot": NMOS, "nmirror_rb_slot": NMOS,
       "nmirror_bd_slot": NMOS, "nfold_rb_slot": NMOS, "nsw_rb_slot": NMOS, "bg_npair_slot": NMOS,
       "bg_nsmall_slot": NMOS, "l2s_su_oa": LOCAL, "l2s_su_bg": LOCAL, "l2s_tgp": LOCAL, "l2s_tsn": LOCAL,
       "l2s_pd": LOCAL, "l2s_do": LOCAL, "capb_cb": PASS, "capb_vcm": PASS, "capb_vref": PASS}
WHERE = {"s16_core": ["pmos_oa_mirror", "pmos_oa_cascodes", "pmos_slot_switches", "pmos_rb_tails", "pmos_rb_tubs",
                      "oa_npair_slot", "oa_triode_slot", "oa_nsmall_slot", "nmirror_rb_slot", "nmirror_bd_slot",
                      "nfold_rb_slot", "nsw_rb_slot", "l2s_su_oa", "l2s_tgp", "l2s_tsn", "capb_cb"],
         "s16_bg": ["pmos_bg_mirror", "pmos_bg_cascodes", "pmos_bg_leg_cascodes", "bg_npair_slot", "bg_nsmall_slot",
                    "l2s_su_bg"],
         "slot_16": ["l2s_pd", "l2s_do", "capb_vcm", "capb_vref"]}
BLOCK = {c: b for b, cs in WHERE.items() for c in cs}
# sheet -> {instance base name: (primitive cell, device key in the primitive, note)}
MAP = {
    "oa_core_pd": dict(P0=("pmos_oa_mirror", "P0"), P2=("pmos_oa_mirror", "P2"), P8=("pmos_oa_mirror", "P8"),
                       P0C=("pmos_oa_cascodes", "P0C"), P2C=("pmos_oa_cascodes", "P2C"),
                       P8C=("pmos_oa_cascodes", "P8C"), M10=("oa_npair_slot", "M10"), M11=("oa_npair_slot", "M11"),
                       MCS=("oa_triode_slot", "MCS"), MCL=("oa_triode_slot", "MCL"), MC10=("oa_nsmall_slot", "MC10"),
                       MS2=("oa_nsmall_slot", "MS2"), SKS=("oa_nsmall_slot", "SKS"), MS3=("oa_nsmall_slot", "MS3"),
                       SVPG=("pmos_slot_switches", "SVPG"), MS1A=("l2s_su_oa", "MS1A"), MS1B=("l2s_su_oa", "MS1B")),
    "bias_dist_pd": dict(**{f"PO{k}": ("pmos_oa_mirror", f"PO{k}") for k in range(3)},
                         **{f"POC{k}": ("pmos_oa_cascodes", f"POC{k}") for k in range(3)},
                         **{f"PB{k}": ("pmos_bg_mirror", f"PB{k}") for k in range(3)},
                         **{f"PBC{k}": ("pmos_bg_leg_cascodes", f"PBC{k}") for k in range(3)},
                         **{f"PS{k}": ("pmos_slot_switches", f"PS{k}") for k in range(3)},
                         PBV=("pmos_bg_mirror", "PBV"), PBCV=("pmos_bg_cascodes", "PBCV"),
                         TSP=("pmos_slot_switches", "TSP"), SPU=("pmos_slot_switches", "SPU"), TSN=("l2s_tsn", "TSN")),
    "bg_core_pd": dict(PA=("pmos_bg_mirror", "PA"), PB=("pmos_bg_mirror", "PB"), PAC=("pmos_bg_cascodes", "PAC"),
                       PBC=("pmos_bg_cascodes", "PBC"), NA=("bg_npair_slot", "NA"), NB=("bg_npair_slot", "NB"),
                       MS2=("bg_nsmall_slot", "MS2"), SKS=("bg_nsmall_slot", "SKS"), MS3=("bg_nsmall_slot", "MS3"),
                       MS1A=("l2s_su_bg", "MS1A"), MS1B=("l2s_su_bg", "MS1B"), SPG=("pmos_slot_switches", "SPG")),
    "bias_tree_rb": dict(TGN=("nsw_rb_slot", "TGN"), TDN=("nsw_rb_slot", "TDN"), TGP=("l2s_tgp", "TGP"),
                         NI=("nmirror_rb_slot", "NI"), NBP=("nmirror_rb_slot", "NBP"), BP=("pmos_rb_tails", "BP"),
                         PBNC=("pmos_rb_tails", "PBNC"), BNC=("nfold_rb_slot", "BNC"),
                         MDTN7=("nmirror_rb_slot", "dummy", "drawn as the row's end dummies (W 2.4 L 6, gate ni)"),
                         MDPBN=("pmos_rb_tails", "TD", "drawn as TD0 + TD1 (2 x W 4 L 4, gate vbp)"),
                         MDTN6=(None, None, "not drawn")),
    "vcm_rb": dict(BT=("pmos_rb_tails", "BT"), BA=("pmos_rb_tubs", "BA"), BB=("pmos_rb_tubs", "BB"),
                   BD=("nmirror_bd_slot", "BD"), BM=("nmirror_bd_slot", "BM"), SPD=("nsw_rb_slot", "SPDC"),
                   MDM=("nmirror_bd_slot", "dummy", "drawn as the row's end dummies (one W 3 L 6 in all, gate bd)"),
                   MDT=(None, None, "not drawn"), CB=("capb_cb", "C")),
    "vref_s2d_rb": dict(F=("nfold_rb_slot", "F"), SF=("nmirror_rb_slot", "SF"), SPD=("nsw_rb_slot", "SPDR")),
    "bypass_rb": dict(CBM=("capb_vcm", "C"), CBR=("capb_vref", "C")),
    "slot_16": dict(PDV=("l2s_pd", "PDV"), PDR=("l2s_pd", "PDR"), **{f"DO{k}": ("l2s_do", f"DO{k}") for k in range(12)}),
}
SHEETS = [("slot_16", "macros/slot_16/schematic/xschem/slot_16.sch"),
          ("oa_core_pd", "macros/oa_core_pd/schematic/xschem/oa_core_pd.sch"),
          ("bg_core_pd", "macros/bg_core_pd/schematic/xschem/bg_core_pd.sch"),
          ("bias_dist_pd", "macros/bias_dist_pd/schematic/xschem/bias_dist_pd.sch"),
          ("pad_ref_rb", "macros/pad_ref_rb/schematic/xschem/pad_ref_rb.sch"),
          ("bias_tree_rb", "macros/pad_ref_rb/schematic/xschem/bias_tree_rb.sch"),
          ("vcm_rb", "macros/pad_ref_rb/schematic/xschem/vcm_rb.sch"),
          ("vref_s2d_rb", "macros/pad_ref_rb/schematic/xschem/vref_s2d_rb.sch"),
          ("bypass_rb", "macros/pad_ref_rb/schematic/xschem/bypass_rb.sch"),
          ("s16_ctrl", "macros/s16_ctrl/schematic/xschem/s16_ctrl.sch"),
          ("s16_mode", "macros/s16_ctrl/schematic/xschem/s16_mode.sch"),
          ("s16_ls5", "macros/s16_ctrl/schematic/xschem/s16_ls5.sch")]
GLUE = {"std_inv_2", "std_nand2_2", "std_nor2_2", "level_shift_5v", "hv_inv_1", "xgate"}
LS5 = ["XLLD", "XLLX", "XLSB", "XLBD", "XLRC", "XLE", "XLO", "XLS"]


def git_json(spec, cell):
    commit, _, path = spec
    if path is None:
        return None
    if commit is None:
        p = os.path.join(ROOT, path.format(c=cell))
        return json.load(open(p)) if os.path.exists(p) else None
    r = subprocess.run(["git", "-C", ROOT, "show", f"{commit}:{path.format(c=cell)}"], capture_output=True, text=True)
    return json.loads(r.stdout) if r.returncode == 0 else None


def nmos_devices(cell):
    """device key -> (g, {d, s}) from the cell's netlist at its commit; key = the netlist's device name"""
    commit, folder, _ = LIB[cell]
    path = (f"{folder}/netlist/schematic/{cell}_klayout.cdl" if commit else
            f"macros/s16_core/layout/klayout/prims/{cell}.cdl")
    txt = (subprocess.run(["git", "-C", ROOT, "show", f"{commit}:{path}"], capture_output=True, text=True).stdout
           if commit else open(os.path.join(ROOT, path)).read())
    out = {}
    for line in txt.splitlines():
        t = line.split()
        if t and t[0][0] in "Mm":
            out[t[0]] = (t[2], {t[1], t[3]})
    return out


# NMOS cells: netlist device name -> sheet device key (the rest are dummies)
NKEY = {"oa_npair_slot": {"M0": "M10", "M1": "M11"}, "oa_triode_slot": {"M1": "MCS", "M2": "MCL"},
        "oa_nsmall_slot": {"M0": "MC10", "M1": "SKS", "M2": "MS2", "M3": "MS3"},
        "nmirror_rb_slot": {"M0": "NI", "M1": "NBP", "M2": "SF"}, "nmirror_bd_slot": {"M0": "BD", "M1": "BM"},
        "nfold_rb_slot": {"M0": "BNC", "M2": "F"}, "nsw_rb_slot": {"M0": "TGN", "M1": "TDN", "M2": "SPDC", "M3": "SPDR"},
        "bg_npair_slot": {"M0": "NA", "M1": "NB"}, "bg_nsmall_slot": {"M0": "MS2", "M1": "SKS", "M2": "MS3"},
        "l2s_tsn": {"M0": "TSN"}}


def fingers(cell):
    """device key -> position text; plus the list of dummy positions"""
    d = git_json(LIB[cell], cell)
    out, dummies = {}, []
    if cell in ("capb_cb", "capb_vcm", "capb_vref"):
        return {"C": "one MOS capacitor"}, []
    if d is None:
        return {}, []
    kind = d.get("kind") or (d.get("meta") or {}).get("kind")
    if kind == "mirror_array":
        for r, row in enumerate(d["placement"]):
            for c, dev in enumerate(row):
                out.setdefault(dev, []).append(f"r{r}c{c}")
        res = {k: "pair slots " + " ".join(v) + f" ({len(v)} of {len(d['placement'])} x {len(d['placement'][0])})"
               for k, v in out.items()}
        for dv in d.get("devices", []):
            if dv[0].startswith(("DE", "DP")):
                dummies.append(f"{dv[0]} ({dv[1]} {dv[2]} {dv[3]}, W {dv[5]:g} L {dv[6]:g})")
        return res, dummies
    if kind in ("device_row", "switch_row", "tub_row"):
        spec = d.get("devices_spec") or [[x[0]] for x in d["devices"]]
        n = len(spec)
        return {s[0]: f"device {k + 1} of {n} in the row, left to right" for k, s in enumerate(spec)}, []
    if kind == "tail_row":
        devs = d["devices"]
        res = {}
        for k, dv in enumerate(devs):
            key = re.sub(r"_\d+$", "", dv[0])
            if key.startswith("TD"):
                dummies.append(f"{dv[0]} ({dv[1]} {dv[2]} {dv[3]}, W {dv[5]:g} L {dv[6]:g}, {dv[7]} fingers)")
                res.setdefault("TD", []).append(dv[0])
            else:
                res[key] = f"device {k + 1} of {len(devs)} in the tail row, {dv[7]} fingers"
        if "TD" in res:
            res["TD"] = " + ".join(res["TD"]) + " (row-end dummies)"
        return res, dummies
    # NMOS: fingers with nets, in x order
    fl = sorted(d.get("fingers", []), key=lambda f: (f.get("row", 0), f.get("x", 0)))
    devs = nmos_devices(cell)
    keymap = NKEY.get(cell, {})
    pos = {}
    for k, f in enumerate(fl):
        hit = [n for n, (g, sd) in devs.items() if g == f["g"] and sd == {f["a"], f["b"]}]
        key = keymap.get(hit[0], "dummy") if hit else "dummy"
        pos.setdefault(key, []).append(f"{k + 1}" + (f" (row {f['row']})" if f.get("row") else ""))
        if key == "dummy":
            dummies.append(f"finger {k + 1}: gate {f['g']}, diffusions {f['a']} / {f['b']}")
    if cell.startswith("l2s_") and not fl:
        spec = d.get("devices_spec") or []
        return {s[0]: f"device {k + 1} of {len(spec)} in the row" for k, s in enumerate(spec)}, []
    pat = (d.get("meta") or {}).get("pattern")
    res = {k: f"finger {', '.join(v)} of {len(fl)}" + (f" (pattern {pat[0]})" if pat else "") for k, v in pos.items()}
    return res, dummies


def l2s_do_fingers():
    # l2s_do: two rows of three segments [do2k, vss, do2k+1], gate g (scripts/l2_slot/extra_prims.py)
    return {f"DO{2 * k + j}": f"row {k // 3}, segment {k % 3 + 1}, finger {j + 1}" for k in range(6) for j in range(2)}


def sym_box(xs, sym, x, y, rot, flip):
    p = xs.find_sym(sym)
    xsl, ysl = [], []
    for line in open(p):
        t = line.split()
        if not t:
            continue
        if t[0] in ("L", "B") and len(t) >= 6:
            xsl += [float(t[2]), float(t[4])]
            ysl += [float(t[3]), float(t[5])]
        elif t[0] == "A" and len(t) >= 5:
            cx, cy, r = float(t[2]), float(t[3]), float(t[4])
            xsl += [cx - r, cx + r]
            ysl += [cy - r, cy + r]
    if not xsl:
        return x - 20, y - 20, x + 20, y + 20
    pts = [xs.xform(a, b, rot, flip) for a in (min(xsl), max(xsl)) for b in (min(ysl), max(ysl))]
    return (x + min(p[0] for p in pts) - 6, y + min(p[1] for p in pts) - 6, x + max(p[0] for p in pts) + 6,
            y + max(p[1] for p in pts) + 6)


def render(xs, mig, sch, extra, out_svg, out_png, suffix="_prims"):
    d = os.path.dirname(sch)
    tmp = os.path.join(d, os.path.basename(sch)[:-4] + suffix + ".sch")      # the name in the title block
    shutil.copy(sch, tmp)
    with open(tmp, "a") as f:
        f.write("\n" + "\n".join(extra) + "\n")
    rc = f"{mig}/macros/slot_16/schematic/xschem/xschemrc"
    svg = tempfile.mktemp(suffix=".svg")
    try:
        subprocess.run(["xvfb-run", "-a", "xschem", "-q", "--rcfile", rc, "--command",
                        f"set dark_colorscheme 0; xschem build_colors; xschem zoom_full; xschem print svg {svg}; "
                        "xschem exit closewindow force", tmp], cwd=d, env=dict(os.environ, PWD=d, PDK="gf180mcuD"),
                       capture_output=True, timeout=240)
        if not os.path.exists(svg):
            raise RuntimeError(f"no SVG for {sch}")
        shutil.copy(svg, out_svg)
        import cairosvg
        cairosvg.svg2png(url=svg, write_to=out_png, output_width=2400, background_color="white")
    finally:
        os.remove(tmp)
        if os.path.exists(svg):
            os.remove(svg)


def main():
    mig, outdir = sys.argv[1], sys.argv[2]
    os.makedirs(outdir, exist_ok=True)
    sys.path.insert(0, os.path.join(mig, "scripts", "g2slot"))
    import xs
    xs.ROOT = mig
    xs.RC = f"{mig}/macros/slot_16/schematic/xschem/xschemrc"
    fing = {c: fingers(c) for c in LIB}
    fing["l2s_do"] = (l2s_do_fingers(), [])
    fing["l2s_pd"] = ({"PDV": "segment finger 1 (vcm - vss)", "PDR": "segment finger 2 (vss - vref)"}, [])
    rows = {}            # primitive cell -> rows
    sheet_info = {}
    colours = {}
    for sheet, rel in SHEETS:
        sch = os.path.join(mig, rel)
        els = [e for e in xs.read_sch(sch) if e["kind"] == "C"]
        extra, used, unmapped = [], {}, []
        for e in els:
            sym = os.path.basename(e["sym"])[:-4]
            name = e["props"].get("name", "?").strip('"')
            if sym in GLUE or sheet in ("s16_ctrl", "s16_mode", "s16_ls5"):
                if sym in ("lab_pin", "ipin", "opin", "iopin", "lab_wire", "title", "noconn") or sym not in GLUE:
                    continue
                if sheet == "s16_ctrl":
                    lay = name
                elif sheet == "s16_mode":
                    lay = f"XM_{name}"
                else:
                    lay = ", ".join(f"{p}_{name}" for p in LS5)
                cell, key, note, pos = sym, None, "glue cell, whole", f"layout instance {lay} in s16_ctrl"
            elif re.match(r"(n|p)fet_", sym) or sym.startswith("cap_nmos"):
                base = re.sub(r"\[.*\]$", "", name)
                m = MAP.get(sheet, {}).get(base)
                if m is None:
                    unmapped.append(name)
                    continue
                cell, key = m[0], m[1]
                note = m[2] if len(m) > 2 else ""
                if cell is None:
                    pos = "-"
                else:
                    f = fing[cell][0]
                    pos = f.get(key, "") if key not in ("dummy",) else "the row's dummy fingers"
                    if key == "TD":
                        pos = f.get("TD", "")
            else:
                continue
            x1, y1, x2, y2 = sym_box(xs, e["sym"], e["x"], e["y"], e["rot"], e["flip"])
            if cell is not None:
                lay_ = 4 + (len(colours) % 9 if cell not in colours else colours[cell])
                colours.setdefault(cell, lay_ - 4)
                lay_ = 4 + colours[cell]
                extra.append(f"B {lay_} {x1:g} {y1:g} {x2:g} {y2:g} {{fill=false dash=4}}")
                extra.append(f"T {{{cell}}} {x1:g} {y1 - 14:g} 0 0 0.22 0.22 {{layer={lay_}}}")
            rows.setdefault(cell or "(not drawn)", []).append(
                (sheet, rel, name, e["x"], e["y"], pos, note))
            used.setdefault(cell, []).append(name)
        out_svg = os.path.join(outdir, f"{sheet}_prims.svg")
        out_png = os.path.join(outdir, f"{sheet}_prims.png")
        if extra:
            render(xs, mig, sch, extra, out_svg, out_png)
        sheet_info[sheet] = (rel, used, unmapped, bool(extra))
    # ---- Markdown ----
    L = ["### 5.1 Map by primitive cell", "",
         "Position = the instance's origin on the sheet (xschem units). Finger / row index = inside the primitive "
         "(its own placement data: the slot matrix of the PMOS mirror arrays, row order of the PMOS rows, finger "
         "order of the NMOS rows from the left), as the primitive is built now.", ""]
    order = [c for b in ("s16_core", "s16_bg", "slot_16") for c in WHERE[b]] + sorted(GLUE) + ["(not drawn)"]
    for cell in order:
        if cell not in rows:
            continue
        folder = LIB.get(cell, (None, "macros/glue/" + cell, None))[1] if cell in LIB else (
            f"macros/glue/{cell}" if cell in GLUE else "-")
        commit = LIB.get(cell, (None,))[0]
        where = BLOCK.get(cell, "s16_ctrl" if cell in GLUE else "-")
        L += [f"**`{cell}`** ({folder}" + (f" @ {commit}" if commit else "") + f"; in {where})", "",
              "| sheet | instance | x, y | finger / row index | note |", "| --- | --- | --- | --- | --- |"]
        for sheet, rel, name, x, y, pos, note in rows[cell]:
            L.append(f"| `{rel}` | {name} | {x:g}, {y:g} | {pos} | {note} |")
        L.append("")
    L += ["### 5.2 Annotated sheets", ""]
    for sheet, rel in SHEETS:
        rel_, used, unmapped, img = sheet_info[sheet]
        L.append(f"**{sheet}** (`{rel}`)" + ("" if img else ": no MOSFET or glue instance (hierarchy only)"))
        L.append("")
        if img:
            L.append(f"![{sheet}](render/{sheet}_prims.png) ([SVG](render/{sheet}_prims.svg))")
            L.append("")
            dl = []
            for cell in [c for c in used if c]:
                du = fing.get(cell, ({}, []))[1]
                if du:
                    dl.append(f"`{cell}`: " + "; ".join(du))
            if dl:
                L.append("Primitive devices with no instance on this sheet (dummies): " + " | ".join(dl) + ".")
                L.append("")
            if unmapped:
                L.append("Instances not mapped: " + ", ".join(unmapped))
                L.append("")
    print("\n".join(L))


if __name__ == "__main__":
    main()
