#!/usr/bin/env python3
"""Phase 3 (session l2-slot): per-sheet layout blocks. The owner (2026-12-03): "layout follows sheets"; every layout
cell above the primitives has a sheet of the same name and lives in macros/<block>/layout/ (pad_ref_rb's sub-blocks
under macros/pad_ref_rb/). Each block is built only from accepted primitives (p3prims.py, pinned by commit) plus
routing, with the router of s16_core.py (scripts/l2_slot/router.py, Metal1 to Metal3 on a 0.70 um grid; glue mode:
cell outlines, pins from each cell's top-level labels, the cells' metal as exact obstacles).

Rules (PRIMITIVE_RELAYOUT.md section 5, stretto rules 1-9): compactness first; blocks in Metal1-Metal3; current bias
and replica bias routed in Metal1 / Metal2, Metal3 only where needed (each Metal3 segment listed in the report).

Reference: the block's sheet netlist at g2-slot's accepted commit (11839d6e, with the dummies), parameters
resolved, written as CDL (M cards, KLayout LVS) and SPICE (X cards, netgen). Checks per block: KLayout DRC (PDK
deck), KLayout LVS (combine, check_ports), negative LVS (one device's W changed in the reference must fail), Magic DRC,
Magic extraction + netgen, latch-up (lu_check.py: LU.3 / LU.4 / LU.7 on the flattened block), renders.

    python3 scripts/l2_slot/p3prims.py fetch
    python3 scripts/l2_slot/p3block.py <sheets checkout at 11839d6e> <block> [build|check|all]
"""
import json
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import p3prims as P  # noqa: E402
import s16_core as B  # noqa: E402

ROOT = B.ROOT
SHEETS_COMMIT = "11839d6e"
CHECKS = os.path.join(HERE, ".cache", "src_pmos_abut", "scripts", "primitives")


# ---- block definitions ---------------------------------------------------------------------------------------------
# place: (instance, cell, x, y, orient, {cell pin: block net}); (x, y) = lower left of the cell's outline after orient
BLOCKS = {}


def block(name, netlist, macro, W, H, place, ports, cost=None, keepout=(), detail=None):
    BLOCKS[name] = dict(name=name, netlist=netlist, macro=macro, W=W, H=H, place=place, ports=ports, detail=detail,
                        cost=cost or {0: (3.0, 3.0), 1: (1.0, 1.6), 2: (4.0, 4.0)}, keepout=list(keepout))


# bias_dist_pd: the slot's reference legs (20 devices + 4 dummies). One row 25.1 um high: OA mirror, OA cascodes, BG
# cascodes, BG mirror (mirrored so its cb pins face the cascodes), then the single transistors in two abutted columns;
# 2.1 um (3 tracks) between cells, 3.5 um margins (ports on the bottom edge).
_Y, _G = 3.5, 2.1
_xa = _G
_xc = _xa + 94.46 + _G
_xd = _xc + 11.50 + _G
_xb = _xd + 6.94 + _G
_x1 = _xb + 41.56 + _G
_x2 = _x1 + 6.30 + _G
block("bias_dist_pd", "macros/bias_dist_pd/netlist/source/bias_dist_pd.spice", "bias_dist_pd",
      round(_x2 + 4.78 + _G, 2), round(_Y + 25.10 + 3.5, 2), [
    ("A", "pmos_dist_oa_mirror", _xa, _Y, None, dict(vpg_oa="vpg_oa", co0="co0", co1="co1", co2="co2", vdd="vdd")),
    ("C", "pmos_oa_cascodes", _xc, _Y, None, dict(co0="co0", co1="co1", co2="co2", d0="d0", d1="d1", d2="d2",
                                                   vpc_oa="vpc_oa", vdd="vdd")),
    ("D", "pmos_dist_bg_cascodes", _xd, _Y, None, dict(cb0="cb0", cb1="cb1", cb2="cb2", d0="d0", d1="d1", d2="d2",
                                                        vpcl="vpcl", vdd="vdd")),
    ("Bm", "pmos_dist_bg_mirror", _xb, _Y, "MY", dict(vpg_bg="vpg_bg", cb0="cb0", cb1="cb1", cb2="cb2", cbv="cbv",
                                                       vdd="vdd")),
    ("PBCV", "l2s_p_w12l1nf2", _x1, _Y, None, dict(d="ivcm", g="vpc_bg", s="cbv", vdd="vdd")),
    ("PS0", "l2s_p_w4l1", _x1, _Y + 9.48, None, dict(d="iout0", g="en0_b", s="d0", vdd="vdd")),
    ("PS1", "l2s_p_w4l1", _x1, _Y + 9.48 + 7.48, None, dict(d="iout1", g="en1_b", s="d1", vdd="vdd")),
    ("PS2", "l2s_p_w4l1", _x2, _Y, None, dict(d="iout2", g="en2_b", s="d2", vdd="vdd")),
    ("TSP", "l2s_p_w1l1", _x2, _Y + 7.48, None, dict(d="vpc_bg", g="selbg_b", s="vpcl", vdd="vdd")),
    ("SPU", "l2s_p_w1l1", _x2, _Y + 7.48 + 4.48, None, dict(d="vpcl", g="selbg", s="vdd", vdd="vdd")),
    ("TSN", "l2s_tsn", _x2, _Y + 7.48 + 2 * 4.48, None, dict(vpc_bg="vpc_bg", vpcl="vpcl", selbg="selbg", vss="vss")),
], {
    "vpg_oa": ("bottom", 2, 40), "vdd": ("bottom", 40, 95), "vpc_oa": ("bottom", 96, 112),
    "vpg_bg": ("bottom", 120, 165), "vpc_bg": ("bottom", 160, 180), "ivcm": ("bottom", 160, 180),
    "iout0": ("bottom", 160, 180), "iout1": ("bottom", 160, 180), "iout2": ("bottom", 160, 180),
    "en0_b": ("bottom", 160, 180), "en1_b": ("bottom", 160, 180), "en2_b": ("bottom", 160, 180),
    "selbg": ("bottom", 160, 180), "selbg_b": ("bottom", 160, 180), "vss": ("bottom", 160, 180),
}, detail=(140.0, 0.0, 180.24, 32.1))


# bg_core_pd: the bandgap core (s16_bg retired; the sheet's own cell). Bottom row: bg_res (its vpg / eb pins on the
# bottom edge, the others facing up). Second row: pnp8, bg_npair_slot (l2s_su_bg above it), pmos_bg_mirror,
# pmos_bg_cascodes, a column of MS2 / SKS / MS3 / SPG; l2s_su_bg (67.3 um) in a third row above them. 2.1 um between cells, 3.5 um margins, ports on the bottom edge.
_ya = 3.5
_yb = _ya + 18.08 + _G
_xp = _G
_xn = _xp + 29.84 + _G
_xm = _xn + 36.28 + _G
_xk = _xm + 24.96 + _G
_xs = _xk + 6.94 + _G
block("bg_core_pd", "macros/bg_core_pd/netlist/source/bg_core_pd.spice", "bg_core_pd",
      round(_G + 112.0 + _G, 2), round(_yb + 23.84 + _G + 6.58 + 3.5, 2), [
    ("R", "bg_res", _G, _ya, None, dict(ea="ea", eb="eb", e2="e2", vpc="vpc", vpg="vpg", vssr="vss", sub="vss")),
    ("Q", "pnp8", _xp, _yb, None, dict(ea="ea", e2="e2", vss="vss")),
    ("N", "bg_npair_slot", _xn, _yb, None, dict(g="g", vpc="vpc", ea="ea", eb="eb", vss="vss")),
    ("S1", "l2s_su_bg", _xn, _yb + 23.84 + _G, None, dict(en_b="en_b", ms1m="ms1m", ks="ks", vdd="vdd")),
    ("M", "pmos_bg_mirror", _xm, _yb, None, dict(vpg_bg="vpg", ca="ca", cb="cb", vdd="vdd")),
    ("K", "pmos_bg_cascodes", _xk, _yb, None, dict(cb="cb", ca="ca", vpg_bg="vpg", g="g", vpc_bg="vpc", vdd="vdd")),
    ("MS2", "l2s_n_w10l1", _xs, _yb, None, dict(d="ks", g="g", s="vss", vss="vss")),
    ("SKS", "l2s_n_w1l1", _xs, _yb + 12.68, None, dict(d="ks", g="en_b", s="vss", vss="vss")),
    ("MS3", "l2s_n_w0p5l2", _xs, _yb + 12.68 + 3.68, None, dict(d="vpg", g="ks", s="vss", vss="vss")),
    ("SPG", "l2s_p_w1l1", _xs, _yb + 12.68 + 3.68 + 3.18, None, dict(d="vpg", g="en", s="vdd", vdd="vdd")),
], {
    "vss": ("bottom", 2, 50), "vpc": ("bottom", 10, 50), "vpg": ("bottom", 50, 70), "en_b": ("bottom", 60, 116),
    "en": ("bottom", 90, 116), "vdd": ("bottom", 70, 116),
}, detail=(70.0, 20.0, 116.2, 59.7))


# bias_tree_rb (pad_ref_rb sub-sheet): PMOS mirror on the left; right column: nmirror_tree_rb, BNC above it, then
# TGN, TDN, TGP abutted in a row on top. Ports on the bottom edge.
_tx = _G + 13.72 + _G
_ty1 = _Y + 10.53 + 1.4
_ty2 = _ty1 + 3.68 + 1.4
block("bias_tree_rb", "macros/pad_ref_rb/netlist/source/pad_ref_rb.spice", "pad_ref_rb/bias_tree_rb",
      round(_tx + 20.28 + _G, 2), round(_Y + 22.52 + 3.5, 2), [
    ("P", "pmos_tree_mirror", _G, _Y, None, dict(vbp="vbp", vbnc="vbnc", vdd="vdd")),
    ("N", "nmirror_tree_rb", _tx, _Y, None, dict(ni="ni", vbp="vbp", vss="vss")),
    ("BNC", "l2s_n_w1l15", _tx, _ty1, None, dict(d="vbnc", g="vbnc", s="vss", vss="vss")),
    ("TGN", "l2s_n_w1l1", _tx, _ty2, None, dict(d="iref", g="en", s="ni", vss="vss")),
    ("TDN", "l2s_n_w1l1", _tx + 3.5, _ty2, None, dict(d="ni", g="en_b", s="vss", vss="vss")),
    ("TGP", "l2s_tgp", _tx + 7.0, _ty2, None, dict(en_b="en_b", ni="ni", iref="iref", vdd="vdd")),
], {
    "vdd": ("bottom", 2, 16), "vbp": ("bottom", 2, 20), "vbnc": ("bottom", 10, 25), "vss": ("bottom", 18, 40),
    "ni": ("bottom", 18, 40), "iref": ("bottom", 18, 40), "en": ("bottom", 18, 40), "en_b": ("bottom", 18, 40),
}, detail=(15.0, 10.0, 40.3, 29.52))


# vref_s2d_rb (pad_ref_rb sub-sheet): F (nfold_rb_slot) in a row, SF (next to NI at slot level, decision 3) and SPD
# above it. Ports on the bottom edge.
_vy = _Y + 6.84 + 1.4
block("vref_s2d_rb", "macros/pad_ref_rb/netlist/source/pad_ref_rb.spice", "pad_ref_rb/vref_s2d_rb",
      round(_G + 44.96 + _G, 2), round(_vy + 3.68 + 3.5, 2), [
    ("F", "nfold_rb_slot", _G, _Y, None, dict(vdd="vdd", vbnc="vbnc", vref="vref", vss="vss")),
    ("SF", "l2s_n_w2l6nf2", _G, _vy, None, dict(d="vref", g="ni", vss="vss")),
    ("SPD", "l2s_n_w1l1", _G + 15.02 + _G, _vy, None, dict(d="vref", g="en_b", s="vss", vss="vss")),
], {
    "vdd": ("bottom", 2, 25), "vbnc": ("bottom", 2, 25), "vref": ("bottom", 20, 47), "vss": ("bottom", 20, 47),
    "ni": ("bottom", 2, 47), "en_b": ("bottom", 20, 47),
}, detail=(0.0, 0.0, 25.0, 18.92))


# bypass_rb (pad_ref_rb sub-sheet): CBR (capb_vref) and CBM (capb_vcm) side by side, mirrored (MX) so that their top
# plate pins face the ports on the bottom edge.
block("bypass_rb", "macros/pad_ref_rb/netlist/source/pad_ref_rb.spice", "pad_ref_rb/bypass_rb",
      round(_G + 42.44 + _G + 30.44 + _G, 2), round(_Y + 41.77 + 1.0, 2), [
    ("CBR", "capb_vref", _G, _Y, "MX", dict(vref="vref", vss="vss")),
    ("CBM", "capb_vcm", _G + 42.44 + _G, _Y, "MX", dict(vcm="vcm", vss="vss")),
], {"vref": ("bottom", 2, 45), "vss": ("bottom", 2, 77), "vcm": ("bottom", 45, 77)},
    detail=(30.0, 0.0, 60.0, 15.0))


# ---- reference netlists from the sheet ------------------------------------------------------------------------------
def sheet_subckt(sheets, blk):
    sys.path.insert(0, os.path.join(sheets, "scripts", "g2slot"))
    import xs
    subs = xs.read_spice(os.path.join(sheets, blk["netlist"]))
    rev = subprocess.run(["git", "-C", sheets, "rev-parse", "--short=8", "HEAD"], capture_output=True,
                         text=True).stdout.strip()
    return subs[blk["name"]], rev


def fmt_um(v):
    return f"{v * 1e6:.6g}u"


def write_refs(sheets, blk, d):
    sub, rev = sheet_subckt(sheets, blk)
    name = blk["name"]
    cards = []
    for iname, ins in sub["insts"].items():
        p, model, nodes = ins["params"], ins["cell"], ins["nodes"]
        base = iname[1:] if iname[0] in "Xx" else iname
        if "fet" in model:
            kv = f"W={fmt_um(p['w'])} L={fmt_um(p['l'])} nf={int(p.get('nf', 1))}"
        elif "ppolyf" in model:
            kv = f"r_width={fmt_um(p['r_width'])} r_length={fmt_um(p['r_length'])}"
        elif "cap" in model:
            kv = f"c_width={fmt_um(p['c_width'])} c_length={fmt_um(p['c_length'])}"
        else:
            kv = " ".join(f"{k}={int(v) if isinstance(v, float) and v.is_integer() else v}" for k, v in p.items())
        cards.append((base, nodes, model, kv))
    hdr = f"* {name}: block reference from its sheet ({blk['netlist']} at {rev}), written by scripts/l2_slot/p3block.py"
    os.makedirs(d, exist_ok=True)
    out = {}
    for kind, pre in (("cdl", "M"), ("spice", "X")):
        f = os.path.join(d, f"{name}.{kind}")
        with open(f, "w") as fh:
            fh.write(f"{hdr}\n.subckt {name} {' '.join(sub['ports'])}\n")
            for base, nodes, model, kv in cards:
                c = (pre if "fet" in model else "X") + base     # resistors, capacitors, PNPs as X cards (as passives)
                fh.write(f"{c} {' '.join(nodes)} {model} {kv}\n")
            fh.write(".ends\n")
        out[kind] = f
    # KLayout's reference: the SPICE (X cards, xschem dialect) through the PDK's converter, as passives' checks do
    # (resistors and PNPs are only read as devices in KLayout's dialect)
    conv = os.path.join(os.environ.get("PDK_ROOT", "/foss/pdks"), os.environ.get("PDK", "gf180mcuD"), "libs.tech",
                        "klayout", "tech", "lvs", "gf180_xschem_klayout_spice_convert.py")
    subprocess.run([sys.executable, conv, "-o", out["cdl"], out["spice"]], check=True, capture_output=True)
    # negative: the first MOS device's W doubled must make LVS fail
    neg = os.path.join(d, f"{name}_negative.cdl")
    txt = open(out["cdl"]).read()
    m = (re.search(r"^([MX]\S+ .*fet\S* .*?W=)([0-9.e+-]+)(u|e-6)", txt, re.M | re.I)      # first MOS, else
         or re.search(r"^([A-Z]\S+ .*?\bW=)([0-9.e+-]+)(u|e-6)", txt, re.M | re.I))       # first device with a W
    with open(neg, "w") as fh:
        fh.write(txt[:m.start(2)] + f"{float(m.group(2)) * 2:g}" + txt[m.end(2):])
    out["neg"], out["neg_dev"] = neg, m.group(1).split()[0]
    out["rev"], out["ports"] = rev, sub["ports"]
    return out


# ---- build --------------------------------------------------------------------------------------------------------
def build(blk, out_dir):
    B.I.clear()
    for inst, cell, x, y, orient, nets in blk["place"]:
        B.place(inst, cell, x, y, nets, orient)
    B.BOX_W, B.BOX_H, B.CELL = blk["W"], blk["H"], blk["name"]
    B.PORTS, B.GROUND, B.SHIELD, B.GLUE = blk["ports"], "vss", None, True
    B.GLUE_COST, B.KEEPOUT, B.PORT_EDGE = blk["cost"], blk["keepout"], "bottom"
    B.prim_gds = P.path
    B.prims = P
    B.M2_PIN_JOG = True
    gds = os.path.join(out_dir, blk["name"] + ".gds")
    first = []
    for attempt in range(10):
        r = B.build(gds, os.path.join(out_dir, blk["name"] + "_route.json"), first)
        bad = [f.split(":")[0] for f in r["failed"]]
        print(f"{blk['name']}: attempt {attempt}: failed {r['failed']}", flush=True)
        if not bad:
            break
        first = list(dict.fromkeys(bad + first))
    return gds, r


def metal3_segments(gds, cell):
    import klayout.db as db
    ly = db.Layout()
    ly.read(gds)
    top = ly.cell(cell)
    reg = db.Region(top.shapes(ly.layer(42, 0))).merged()
    return [(round(p.bbox().left * ly.dbu, 2), round(p.bbox().bottom * ly.dbu, 2), round(p.bbox().right * ly.dbu, 2),
             round(p.bbox().top * ly.dbu, 2)) for p in reg.each()]


def check(blk, gds, refs, vdir, render_dir):
    sys.path.insert(0, CHECKS)
    import l1_checks
    import relayout_prims as RP
    name = blk["name"]
    shutil.rmtree(vdir, ignore_errors=True)
    n, per, rep = l1_checks.drc(gds, name, os.path.join(vdir, "drc"))
    ok, log = l1_checks.lvs(gds, name, refs["cdl"], os.path.join(vdir, "lvs"))
    nok, nlog = l1_checks.lvs(gds, name, refs["neg"], os.path.join(vdir, "lvs_negative"))
    mn, mok, mrpt, mout = l1_checks.magic_netgen(gds, name, refs["spice"], os.path.join(vdir, "magic"))
    lu = subprocess.run([sys.executable, os.path.join(HERE, "lu_check.py"), "--per-well", gds], capture_output=True,
                        text=True).stdout.strip()
    os.makedirs(render_dir, exist_ok=True)
    RP.draw(gds, os.path.join(render_dir, name + ".png"), top_labels_only=True)
    if blk.get("detail"):
        RP.draw(gds, os.path.join(render_dir, name + "_detail.png"), list(blk["detail"]))
    rel = lambda p: os.path.relpath(p, ROOT)  # noqa: E731
    res = dict(block=name, sheets_commit=refs["rev"], drc=n, drc_per=per, drc_report=rel(rep), lvs=ok, lvs_log=rel(log),
               negative=dict(changed=refs["neg_dev"], fails=not nok, log=rel(nlog)), magic_drc=mn, netgen=mok,
               magic_report=rel(mrpt), netgen_report=rel(mout), lu_check=lu, size=[blk["W"], blk["H"]],
               metal3=metal3_segments(gds, name), primitives=json.load(open(os.path.join(P.CACHE, "provenance.json"))))
    with open(os.path.join(vdir, "RESULTS.json"), "w") as f:
        json.dump(res, f, indent=1)
    print(f"{name}: KLayout DRC {n} {per or ''}; LVS {'match' if ok else 'MISMATCH'}; negative "
          f"{'fails as expected' if not nok else 'DID NOT FAIL'}; Magic DRC {mn}; netgen {'match' if mok else 'MISMATCH'};"
          f" {blk['W']} x {blk['H']} um; Metal3 shapes {len(res['metal3'])}", flush=True)
    print(lu, flush=True)
    return res


def main():
    sheets, name = sys.argv[1], sys.argv[2]
    what = sys.argv[3] if len(sys.argv) > 3 else "all"
    blk = BLOCKS[name]
    base = os.path.join(ROOT, "macros", blk["macro"])
    out_dir = os.path.join(base, "layout")
    refs = write_refs(sheets, blk, os.path.join(base, "netlist", "lvs"))
    gds = os.path.join(out_dir, name + ".gds")
    if what in ("build", "all"):
        gds, r = build(blk, out_dir)
        if r["failed"]:
            raise SystemExit(f"{name}: routing failed: {r['failed']}")
    if what in ("check", "all"):
        check(blk, gds, refs, os.path.join(base, "verification", "layout"), os.path.join(base, "layout", "render"))


if __name__ == "__main__":
    main()
