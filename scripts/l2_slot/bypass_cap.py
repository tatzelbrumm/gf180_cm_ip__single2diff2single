#!/usr/bin/env python3
"""Bypass capacitor macros (owner, 13 Dec, via the coordinator: "pad_ref_rb should have the huge bypass capacitors
split off as separate macros. The slot router should have the freedom to place them where they fit, and vary aspect
ratio."). One macro = one capacitor of the sheet (gate net to plate net, cap_nmos_06v0_b), drawn as `units` parallel
gates of W x L in ONE n-well (the plate) with shared n+ strips, a p+ tap strip on the bottom edge (the plate is the
substrate net, tied to it), the gates joined by one Metal2 bar over their heads.

Geometry: l1-passives' generator (scripts/primitives/passives/moscap.py at ecd95c71, git archive into the cache):
kind "n" (one COMP strip, neighbours share their S/D strip), strip mode, then LVPWELL replaced by an n-well 0.60 um
beyond the COMP (NW_ENC of its kind "nb"), as cap_nmos_06v0_b needs (the KLayout deck: gate over COMP and n-well
with MOS_CAP_MK; plate = n-well, contacted by the n+ strips). The released capb_vref / capb_vcm / capb_cb are the
single-unit case of its kind "nb".

The model (sm141064.ngspice, cap_nmos_06v0_b) is area only: C = W L (1.293 + 0.863 tanh(1.053 V + 0.737)) fF/um2,
1.83 fF/um2 at 0 V, 2.16 at large V. So any split of the sheet's gate area gives the same C; the sheet takes
`m = units` with the unit's c_width / c_length (back-annotation).

    python3 scripts/l2_slot/bypass_cap.py shapes <gate area um2> [--hmax H] [--wmax W]   # the shape list
    python3 scripts/l2_slot/bypass_cap.py build <area> <units> <L> [--name N]   # W = area / units / L; cell bypass_cap_<area>
    python3 scripts/l2_slot/bypass_cap.py check <name>                       # DRC, LVS, negative, Magic, netgen

Interface (g2-slot 88f27345, macros/bypass_cap): ports c (gate, Metal2 on the top edge) and vss (plate and tap strip,
Metal1 on the bottom edge); parameter area (um2). One layout cell per area and shape, named bypass_cap_<area>.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys

import klayout.db as db

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import p3prims as P  # noqa: E402
import stretto_oa as SO  # noqa: E402

ROOT = P.ROOT
PASSIVES = "ecd95c71"
SO.GEN.setdefault("c", PASSIVES)
NW_ENC = 0.60                    # n-well beyond COMP (moscap.py NW_ENC, kind "nb")
GRID = 0.01                      # W, L grid (um)
DENS = (1.834, 2.156)            # fF/um2 at 0 V and at large V (model)
OUT = os.path.join(ROOT, "macros", "bypass_cap")    # g2-slot's macro (sheet: .subckt bypass_cap c vss area=576)


def _moscap():
    p = SO.gen_src("c")
    if p not in sys.path:
        sys.path.insert(0, p)
    from passives import moscap as MC
    assert os.path.abspath(MC.__file__).startswith(os.path.abspath(p)), MC.__file__
    from passives import layers as Ly
    return MC, Ly


def snap(v):
    return round(round(v / GRID) * GRID, 3)


def unit_w(area, units, L):
    return snap(area / units / L)


def make(name, gate, area, units, L, plate="vss"):
    """returns (layout, meta); W from the gate area, rounded to the grid (the drawn area is reported)"""
    MC, Ly = _moscap()
    W = unit_w(area, units, L)
    ly = db.Layout()
    ly.dbu = 0.001
    c, info = MC.build(ly, name, [(gate, plate)] * units, "n", W, L, sub=plate, strip=True)
    top = c.cell
    lv, nw, comp, m2, v1 = (ly.layer(*Ly.LVPWELL), ly.layer(*Ly.NWELL), ly.layer(*Ly.COMP), ly.layer(*Ly.METAL2),
                            ly.layer(*Ly.VIA1))
    top.shapes(lv).clear()                                           # cap_nmos_06v0_b: n-well, not LVPWELL
    capc = db.Region(top.shapes(comp)) & db.Region(top.shapes(ly.layer(*Ly.NPLUS)))     # the capacitor COMP (not
    top.shapes(nw).insert(capc.merged().sized(int(round(NW_ENC / ly.dbu))))              # the p+ tap strip)
    gx = info["gate_x"]
    ya, yb = info["comp_y"][1] + 0.09, info["comp_y"][1] + 0.47     # the gate heads' Metal2 bars (moscap.py)
    if units > 1:                                                     # join them: one bar over all heads
        top.shapes(m2).insert(db.DBox(gx[0] + 0.21, ya, gx[-1] + L - 0.21, yb).to_itype(ly.dbu))
    pr = db.Region(top.shapes(ly.layer(*Ly.PR_BNDRY))).bbox().to_dtype(ly.dbu)
    assert db.Region(top.shapes(nw)).bbox().to_dtype(ly.dbu).top <= pr.top - 0.25, "n-well too near the top edge"
    meta = dict(cell=name, device="cap_nmos_06v0_b", gate=gate, plate=plate, units=units, W_um=W, L_um=L,
                gate_area_um2=round(units * W * L, 2), area_target_um2=area,
                c_pF=[round(units * W * L * d * 1e-3, 3) for d in DENS], size_um=[round(pr.width(), 3),
                round(pr.height(), 3)], pins=info["pins"], generator=f"l1-passives {PASSIVES} moscap.py (kind n, "
                f"strip) + n-well, by scripts/l2_slot/bypass_cap.py")
    return ly, meta


def shapes(area, units=(1, 2, 3, 4, 6, 8), Ls=None, hmax=None, wmax=None, wmin=3.0):
    """the feasible shapes for a gate area: units x (W, L), sorted by outline area; hmax / wmax filter the outline"""
    Ls = Ls or [6, 8, 9, 10, 12, 15, 18, 20, 24, 30, 36, 40, 45, 48]
    out = []
    for n in units:
        for L in Ls:
            W = unit_w(area, n, L)
            if W < wmin or W > 120:
                continue
            ly, m = make("probe", "g", area, n, L)
            w, h = m["size_um"]
            if (hmax and h > hmax) or (wmax and w > wmax):
                continue
            out.append(dict(units=n, W=W, L=L, size=(w, h), outline_um2=round(w * h, 1), gate_um2=m["gate_area_um2"]))
    return sorted(out, key=lambda s: s["outline_um2"])


def spice(meta):
    lines = [f"* {meta['cell']}: {meta['units']} x cap_nmos_06v0_b {meta['W_um']} x {meta['L_um']} um "
             f"({meta['gate_area_um2']} um2, {meta['c_pF'][0]} .. {meta['c_pF'][1]} pF), scripts/l2_slot/bypass_cap.py",
             f".subckt {meta['cell']} {meta['gate']} {meta['plate']}"]
    for k in range(meta["units"]):
        lines.append(f"XC{k} {meta['gate']} {meta['plate']} cap_nmos_06v0_b c_width={meta['W_um']}u "
                     f"c_length={meta['L_um']}u")
    lines.append(f".ends {meta['cell']}")
    return "\n".join(lines) + "\n"


def paths(name):
    return dict(gds=os.path.join(OUT, "layout", name + ".gds"), json=os.path.join(OUT, "layout", name + ".json"),
                png=os.path.join(OUT, "layout", "render", name + ".png"),
                spice=os.path.join(OUT, "netlist", "lvs", name + ".spice"),
                cdl=os.path.join(OUT, "netlist", "lvs", name + ".cdl"),
                neg=os.path.join(OUT, "netlist", "lvs", name + "_negative.cdl"),
                vdir=os.path.join(OUT, "verification", "layout", name))


def build(area, units, L, name=None, gate="c", plate="vss"):
    name = name or f"bypass_cap_{area:g}"
    ly, meta = make(name, gate, area, units, L, plate)
    p = paths(name)
    for k in ("gds", "png", "spice"):
        os.makedirs(os.path.dirname(p[k]), exist_ok=True)
    ly.write(p["gds"])
    with open(p["spice"], "w") as f:
        f.write(spice(meta))
    with open(p["json"], "w") as f:
        json.dump(meta, f, indent=1)
    return meta


def check(name):
    sys.path.insert(0, os.path.join(HERE, ".cache", "src_pmos_abut", "scripts", "primitives"))
    import l1_checks
    import relayout_prims as RP
    p = paths(name)
    gds, ref, cdl = p["gds"], p["spice"], p["cdl"]
    meta = json.load(open(p["json"]))
    conv = os.path.join(os.environ.get("PDK_ROOT", "/foss/pdks"), os.environ.get("PDK", "gf180mcuD"), "libs.tech",
                        "klayout", "tech", "lvs", "gf180_xschem_klayout_spice_convert.py")
    subprocess.run([sys.executable, conv, "-o", cdl, ref], check=True, capture_output=True)
    neg = p["neg"]
    txt = open(cdl).read()
    w = f"{meta['W_um']}u"
    assert w in txt or f"{meta['W_um'] * 1e-6:g}" in txt or "c_width" in txt.lower(), txt[:400]
    import re
    m = re.search(r"(c_width|W)=([0-9.e+-]+)(u|e-6)?", txt, re.I)
    with open(neg, "w") as f:
        f.write(txt[:m.start(2)] + f"{float(m.group(2)) * 2:g}" + txt[m.end(2):])
    vdir = p["vdir"]
    shutil.rmtree(vdir, ignore_errors=True)
    n, per, rep = l1_checks.drc(gds, name, os.path.join(vdir, "drc"))
    ok, log = l1_checks.lvs(gds, name, cdl, os.path.join(vdir, "lvs"))
    nok, nlog = l1_checks.lvs(gds, name, neg, os.path.join(vdir, "lvs_negative"))
    mn, mok, mrpt, mout = l1_checks.magic_netgen(gds, name, ref, os.path.join(vdir, "magic"))
    lu = subprocess.run([sys.executable, os.path.join(HERE, "lu_check.py"), "--per-well", gds], capture_output=True,
                        text=True).stdout.strip()
    RP.draw(gds, p["png"], top_labels_only=True)
    res = dict(meta, drc=n, drc_per=per, lvs=ok, negative_fails=not nok, magic_drc=mn, netgen=mok, lu_check=lu)
    with open(os.path.join(vdir, "RESULTS.json"), "w") as f:
        json.dump(res, f, indent=1)
    print(f"{name}: {meta['units']} x {meta['W_um']} x {meta['L_um']} um, {meta['size_um'][0]} x {meta['size_um'][1]} "
          f"um; KLayout DRC {n} {per or ''}; LVS {'match' if ok else 'MISMATCH'}; negative "
          f"{'fails as expected' if not nok else 'DID NOT FAIL'}; Magic DRC {mn}; netgen {'match' if mok else 'MISMATCH'}")
    return res


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sp = ap.add_subparsers(dest="cmd", required=True)
    a = sp.add_parser("shapes")
    a.add_argument("area", type=float)
    a.add_argument("--hmax", type=float)
    a.add_argument("--wmax", type=float)
    a.add_argument("--top", type=int, default=40)
    b = sp.add_parser("build")
    b.add_argument("area", type=float)
    b.add_argument("units", type=int)
    b.add_argument("L", type=float)
    b.add_argument("--name")
    c = sp.add_parser("check")
    c.add_argument("name")
    o = ap.parse_args()
    if o.cmd == "shapes":
        for s in shapes(o.area, hmax=o.hmax, wmax=o.wmax)[:o.top]:
            print(f"units {s['units']}  W {s['W']:6.2f}  L {s['L']:5.1f}  outline {s['size'][0]:7.2f} x "
                  f"{s['size'][1]:6.2f} = {s['outline_um2']:7.1f} um2  (gate {s['gate_um2']})")
    elif o.cmd == "build":
        print(json.dumps(build(o.area, o.units, o.L, o.name)))
    else:
        check(o.name)
