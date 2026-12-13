#!/usr/bin/env python3
"""Verify the slot 16 art: XOR against the untouched wrapper, DRC (variant D) before / after, and the dummy-fill test with a control.

usage: verify_slot16.py [--skip-runs] [--work DIR]
 - XOR: merged GDS with the art cells deleted vs the original slot16_wrapper.gds, every layer/datatype, flattened.
 - DRC: PDK run_drc.py --variant=D (5 metals, 11K top metal) with density and antenna on, original and merged; rule sets and marker counts compared.
 - Fill: the harness' fill (gf180mcuD/libs.tech/klayout/tech/drc/filler_generation/fill_all.rb) on the merged GDS, and on a control copy whose art cells have their
   the PMNDMY marker (152/5) and the active background (COMP 22/0, Pplus 31/0) removed; dummy shapes (datatype 4 of COMP, Poly2, Metal1-5) inside each art box are counted.
Writes verify_report.md / verify_report.json.  LVS: the wrapper has no netlist and the art is floating, so none is run.
"""
import argparse, json, os, subprocess, sys, shutil, glob, collections
import xml.etree.ElementTree as ET
import klayout.db as db
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import tughra_rules as R

ap = argparse.ArgumentParser()
ap.add_argument("--skip-runs", action="store_true"); ap.add_argument("--work", default="/tmp/gf180_art_verify"); ap.add_argument("--art-dir", default=HERE)
ap.add_argument("--orig", default=None, help="the GDS without the art (default: the wrapper named in floorplan.json)")
ap.add_argument("--top", default=None, help="top cell of both files (default: floorplan.json)")
ap.add_argument("--merged", default=None, help="the GDS with the art (default: <art-dir>/slot_with_sultan.gds)")
ap.add_argument("--placement", default=None, help="placement report of merge_slot16.py (default: <art-dir>/placement.json)")
ap.add_argument("--report", default="tughra_verify_report", help="name of the report files in <art-dir>, without extension")
a = ap.parse_args()
fp = {"pieces": [{"name": "tughra", "cell": "tughra_art"}]}
ORIG = a.orig or os.path.join(HERE, "source/slot16_base/slot_16_with_aloisius_papst.gds"); TOPC = a.top or "slot_16"; MERGED = a.merged or os.path.join(a.art_dir, "slot_with_sultan.gds")
PDK_DRC = R.PDK_DRC_DIR
env = dict(os.environ, PDK_ROOT=os.path.abspath(os.path.join(PDK_DRC, "../../../../..")), PDK="gf180mcuD")
os.makedirs(a.work, exist_ok=True)
place = json.load(open(a.placement or os.path.join(a.art_dir, "tughra_placement.json")))
rep = {}


def xor():
    o = db.Layout(); o.read(ORIG); m = db.Layout(); m.read(MERGED)
    for p in fp["pieces"]:
        m.delete_cell(m.cell(p["cell"]).cell_index())
    ot, mt = o.cell(TOPC), m.cell(TOPC)
    keys = set()
    for ly in (o, m):
        for li in ly.layer_indexes():
            i = ly.get_info(li); keys.add((i.layer, i.datatype))
    res = {"layers": {}, "total": 0}
    for (l, d) in sorted(keys):
        lo, lm = o.find_layer(l, d), m.find_layer(l, d)
        ro = db.Region(ot.begin_shapes_rec(lo)).merged() if lo is not None else db.Region()
        rm = db.Region(mt.begin_shapes_rec(lm)).merged() if lm is not None else db.Region()
        n = (ro ^ rm).count(); res["layers"][f"{l}/{d}"] = n; res["total"] += n
    return res


def parse_rdb(path):
    t = ET.parse(path).getroot(); cnt = collections.Counter()
    for it in t.iter("item"):
        cnt[it.findtext("category").strip("'")] += 1
    return cnt


def drc(tag, gds):
    rd = os.path.join(a.work, "drc_" + tag)
    log = os.path.join(a.work, f"drc_{tag}.log")
    if not a.skip_runs:
        shutil.rmtree(rd, ignore_errors=True)
        with open(log, "w") as f:
            subprocess.run(["python3", os.path.join(PDK_DRC, "run_drc.py"), f"--path={gds}", "--variant=D", f"--topcell={TOPC}", f"--run_dir={rd}", "--mp=2", "--thr=2", "--density", "--antenna"],
                           stdout=f, stderr=subprocess.STDOUT, env=env)
    cnt = collections.Counter()
    for f in glob.glob(os.path.join(rd, "*.lyrdb")):
        cnt.update(parse_rdb(f))
    return dict(cnt)


def fill(tag, gds, boxes):
    """Run the harness' fill on gds; count dummy shapes (datatype 4) inside each box (um)."""
    out = os.path.join(a.work, f"filled_{tag}.gds")
    if not a.skip_runs:
        subprocess.run(["klayout", "-zz", "-r", os.path.join(os.environ.get("FILL_DIR", os.path.join(PDK_DRC, "filler_generation")), "fill_all.rb"), "-rd", f"input={gds}", "-rd", f"output={out}"],
                       capture_output=True, env=env, timeout=3000)
    ly = db.Layout(); ly.read(out); top = ly.cell(TOPC)
    names = {"COMP": (22, 4), "Poly2": (30, 4), "Metal1": (34, 4), "Metal2": (36, 4), "Metal3": (42, 4), "Metal4": (46, 4), "Metal5": (81, 4)}
    res = {}
    for pname, (bx0, by0, bx1, by1) in boxes.items():
        box = db.Region(db.Box(int(bx0 * 1000), int(by0 * 1000), int(bx1 * 1000), int(by1 * 1000)))
        r = {}
        for n, (l, d) in names.items():
            li = ly.find_layer(l, d)
            reg = db.Region(top.begin_shapes_rec(li)).merged() if li is not None else db.Region()
            inside = reg & box
            r[n] = {"shapes_inside": inside.count(), "area_um2": round(inside.area() * 1e-6, 1)}
        res[pname] = r
    return res


def control_copy():
    ly = db.Layout(); ly.read(MERGED)
    for p in fp["pieces"]:
        c = ly.cell(p["cell"])
        for (l, d) in ((111, 5), (152, 5), (22, 0), (31, 0)):      # markers and the active background: what the fill does without any protection
            li = ly.find_layer(l, d)
            if li is not None:
                c.shapes(li).clear()
    out = os.path.join(a.work, "with_art_nomarkers.gds"); ly.write(out); return out


def main():
    rep["xor"] = xor()
    rep["drc"] = {"original": drc("base", ORIG), "merged": drc("merged", MERGED)}
    b, m = rep["drc"]["original"], rep["drc"]["merged"]
    rep["drc"]["new_rules_violated_by_art"] = sorted(set(m) - set(b))
    rep["drc"]["marker_count_changes"] = {k: [b.get(k, 0), m.get(k, 0)] for k in sorted(set(b) | set(m)) if b.get(k, 0) != m.get(k, 0)}
    boxes = {"tughra": place["art_box_um"]}
    rep["fill"] = {"with_markers": fill("merged", MERGED, boxes), "control_no_markers": fill("nomarkers", control_copy(), boxes)}
    json.dump(rep, open(os.path.join(a.art_dir, a.report + ".json"), "w"), indent=1)
    L = ["# Verification report (verify_tughra.py)", "", f"## XOR: {os.path.basename(MERGED)} with the art cells deleted vs {os.path.basename(ORIG)} (top cell {TOPC})", "",
         f"XOR polygons over {len(rep['xor']['layers'])} layer/datatypes: **{rep['xor']['total']}**", "",
         "## DRC (PDK run_drc.py --variant=D, density and antenna on)", "",
         f"- without the art: {sorted(b)}", f"- with the art: {sorted(m)}", f"- **rules newly violated because of the art: {rep['drc']['new_rules_violated_by_art']}**",
         f"- marker count changes (original, merged): {rep['drc']['marker_count_changes']}", "",
         "## Dummy fill inside the art boxes (harness fill_all.rb)", ""]
    for k, v in rep["fill"].items():
        L += [f"### {k}", "", "| art | " + " | ".join(next(iter(v.values())).keys()) + " |", "|---|" + "---|" * len(next(iter(v.values())))]
        for pn, r in v.items():
            L.append(f"| {pn} | " + " | ".join(f"{x['shapes_inside']} ({x['area_um2']} um2)" for x in r.values()) + " |")
        L.append("")
    open(os.path.join(a.art_dir, a.report + ".md"), "w").write("\n".join(L))
    print("\n".join(L))


main()
