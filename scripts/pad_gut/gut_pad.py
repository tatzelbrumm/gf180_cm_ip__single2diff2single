#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Gut a digital pad of gf180mcu_ocd_io: keep the ESD devices, remove the logic.

Kept   : the pad frame (metal rails, bond pad), the output transistor block (comp018green_out_paddrv_*),
         the resistor-and-diode block (comp018green_esd_cdm), and the wiring of the base cell that serves them.
Removed: every other sub-cell of the base cell (pre-drivers, level shifters, input receiver, pull-up/down, gates,
         tie cells) and the base cell's own shapes that belong to them.

Rule for the base cell's own shapes, by extracted net (klayout LayoutToNetlist, connectivity only):
  net touches kept sub-cells only          -> metal 2 and above kept in full, the layers below clipped to the keep window
  net touches removed sub-cells only       -> removed
  net touches both                         -> clipped to the keep window (kept blocks grown by MARGIN); pieces that
                                              no longer reach a kept sub-cell are removed
  net touches no sub-cell                  -> kept if it runs the full height of the base cell (edge straps), else removed
Shapes on non-conductor layers (wells, implants, markers) are kept where they overlap a kept diffusion or poly shape.

usage: gut_pad.py <pdk gds> <pad cell> <base cell> <new pad cell name> <out.gds> <report.json>
"""
import sys, json
import klayout.db as kdb

KEEP_PREFIX = ("comp018green_out_paddrv", "comp018green_esd_cdm")
MARGIN = 2.0          # um, keep window around the kept blocks
DIGITAL_PINS = {"A", "CS", "IE", "OE", "PD", "PU", "SL", "Y", "PDRV0", "PDRV1"}
COND = [("comp", 22, 0), ("poly", 30, 0), ("cont", 33, 0), ("m1", 34, 0), ("v1", 35, 0), ("m2", 36, 0), ("v2", 38, 0),
        ("m3", 42, 0), ("v3", 40, 0), ("m4", 46, 0), ("v4", 41, 0), ("m5", 81, 0)]
STACK = ["sd", "cont", "m1", "v1", "m2", "v2", "m3", "v3", "m4", "v4", "m5"]
VIAS = {"cont", "v1", "v2", "v3", "v4"}
UPPER = {"m2", "v2", "m3", "v3", "m4", "v4", "m5"}


def extract(ly, top):
    """Connectivity-only extraction. Returns (l2n, dict of layer regions)."""
    l2n = kdb.LayoutToNetlist(kdb.RecursiveShapeIterator(ly, top, []))
    R = {n: l2n.make_polygon_layer(ly.layer(l, d), n) for n, l, d in COND}
    resmk = l2n.make_polygon_layer(ly.layer(110, 5), "resmk")
    R["t2"] = l2n.make_text_layer(ly.layer(36, 10), "t2")
    R["t5"] = l2n.make_text_layer(ly.layer(81, 10), "t5")
    R["sd"] = R["comp"] - R["poly"]; l2n.register(R["sd"], "sd")      # source/drain and taps: diffusion outside gates
    R["pc"] = R["poly"] - resmk; l2n.register(R["pc"], "pc")          # poly as a conductor: not through resistor bodies
    for n in STACK + ["pc"]:
        l2n.connect(R[n])
    for a, b in zip(STACK, STACK[1:]):
        l2n.connect(R[a], R[b])
    l2n.connect(R["pc"], R["cont"]); l2n.connect(R["m2"], R["t2"]); l2n.connect(R["m5"], R["t5"])
    l2n.extract_netlist()
    return l2n, R


def is_keep(name):
    return name.startswith(KEEP_PREFIX)


def top_names(l2n, top_name, base_name):
    """Map: cluster id of a base-cell net -> name of the top-level net it is on."""
    nl = l2n.netlist(); tc, bc = nl.circuit_by_name(top_name), nl.circuit_by_name(base_name)
    m = {}
    for sc in tc.each_subcircuit():
        if sc.circuit_ref().name != base_name:
            continue
        for p in bc.each_pin():
            tn, bn = sc.net_for_pin(p.id()), bc.net_for_pin(p.id())
            if tn is not None and bn is not None:
                m[bn.cluster_id] = tn.name or ""
    return m


def named_contacts(l2n, R, top_name, window):
    """Per top-level net name: the contacts of that net (whole hierarchy) inside the window. The comparison of this
    before and after gutting is the check that the kept devices sit on the same supplies and on the pad."""
    out = {}
    for net in l2n.netlist().circuit_by_name(top_name).each_net():
        if not net.name:
            continue
        r = l2n.shapes_of_net(net, R["cont"], True) & window
        out[net.name] = out.get(net.name, kdb.Region()) + r
    return {k: v.merged() for k, v in out.items()}


def group_of(net, drv_circuit):
    """'N' / 'P' / '?' : which transistor group of the output block a base-cell net reaches."""
    g = set()
    for pr in net.each_subcircuit_pin():
        sc = pr.subcircuit()
        if sc.circuit_ref().name != drv_circuit.name:
            continue
        inner = drv_circuit.net_for_pin(pr.pin_id())
        if inner is None:
            continue
        for pr2 in inner.each_subcircuit_pin():
            n = pr2.subcircuit().circuit_ref().name
            if "NMOS_GROUP" in n: g.add("N")
            if "PMOS_GROUP" in n: g.add("P")
    return "".join(sorted(g)) or "?"


def main():
    gds, pad, base, newpad, out_gds, out_json = sys.argv[1:7]
    src = kdb.Layout(); src.read(gds)
    ly = kdb.Layout(); ly.dbu = src.dbu; u = ly.dbu
    top = ly.create_cell(pad); top.copy_tree(src.cell(pad))
    bc = ly.cell(base)
    report = {"source_cell": pad, "base_cell": base, "margin_um": MARGIN}

    # ---- before: nets, classes, reference contacts
    l2n, R = extract(ly, top)
    names = top_names(l2n, pad, base)
    binst = [i for i in top.each_inst() if i.cell.name == base][0]
    keep_boxes = [i.bbox() for i in bc.each_inst() if is_keep(i.cell.name)]
    grow = int(round(MARGIN / u))
    window = kdb.Region()
    for b in keep_boxes:
        window.insert(b.enlarged(grow, grow))
    window.merge()
    window_top = window.transformed(binst.trans)
    kept_top = kdb.Region()
    for b in keep_boxes:
        kept_top.insert(b)
    kept_top = kept_top.transformed(binst.trans)
    ref = named_contacts(l2n, R, pad, kept_top)
    circ = l2n.netlist().circuit_by_name(base)
    H = bc.bbox().height()
    keep_reg = {n: kdb.Region() for n in STACK + ["pc"]}
    counts = {"keep": 0, "gut": 0, "both": 0, "frame": 0, "none_removed": 0}
    for net in circ.each_net():
        kinds = {("keep" if is_keep(pr.subcircuit().circuit_ref().name) else "gut") for pr in net.each_subcircuit_pin()}
        shapes = {n: l2n.shapes_of_net(net, R[n], False) for n in STACK + ["pc"]}
        bb = kdb.Box()
        for r in shapes.values():
            bb += r.bbox()
        if kinds == {"keep"}:
            cls = "keep"
        elif kinds == {"gut"}:
            cls = "gut"
        elif kinds == {"keep", "gut"}:
            cls = "both"
        else:
            cls = "frame" if (not bb.empty() and bb.height() >= 0.9 * H) else "none_removed"
        counts[cls] += 1
        if cls == "frame":
            for n, r in shapes.items():
                keep_reg[n] += r
        elif cls == "keep":
            # metal 2 and above in full (supply risers to the rails); diffusion, poly, contacts, metal 1 and via 1
            # only inside the keep window, so that no half device of the base cell stays behind in the freed area
            for n, r in shapes.items():
                keep_reg[n] += r if n in UPPER else (r.inside(window) if n in VIAS else (r & window))
        elif cls == "both":
            for n, r in shapes.items():
                keep_reg[n] += (r.inside(window) if n in VIAS else (r & window))
    report["base_nets_by_class"] = counts

    # ---- rebuild the base cell
    own = {}
    for li in ly.layer_indexes():
        if bc.shapes(li).size():
            info = ly.get_info(li); own[(info.layer, info.datatype)] = kdb.Region(bc.shapes(li))
    removed_cells = {}
    for inst in list(bc.each_inst()):
        if not is_keep(inst.cell.name):
            removed_cells[inst.cell.name] = removed_cells.get(inst.cell.name, 0) + 1
            inst.delete()
    report["removed_instances"] = removed_cells
    report["kept_instances"] = sorted(i.cell.name for i in bc.each_inst())
    for li in ly.layer_indexes():
        bc.shapes(li).clear()
    def mostly(shapes, kept):
        """Own diffusion or poly shapes of which at least half the area is on a kept net (whole shapes, never cut)."""
        out = kdb.Region()
        for p in shapes.each():
            r = kdb.Region(p)
            if (r & kept).area() * 2 >= r.area():
                out.insert(p)
        return out
    comp_keep = mostly(own.get((22, 0), kdb.Region()), keep_reg["sd"] + own.get((30, 0), kdb.Region()))
    comp_keep = comp_keep.interacting(keep_reg["sd"])
    poly_keep = mostly(own.get((30, 0), kdb.Region()), keep_reg["pc"])
    new = {(22, 0): comp_keep, (30, 0): poly_keep}
    for n, l, d in COND:
        if n in ("comp", "poly"):
            continue
        new[(l, d)] = keep_reg[n].merged()
    # own contacts must still land on diffusion or poly (kept own shapes or the kept sub-cells)
    landing = comp_keep + poly_keep
    for inst in bc.each_inst():
        for (l, d) in ((22, 0), (30, 0)):
            landing += kdb.Region(inst.cell.begin_shapes_rec(ly.layer(l, d))).transformed(inst.trans)
    new[(33, 0)] = new[(33, 0)].inside(landing.merged())
    anchor = comp_keep + poly_keep
    for key, r in own.items():
        if key in new:
            continue
        new[key] = r.interacting(anchor)
    for (l, d), r in new.items():
        if not r.is_empty():
            bc.shapes(ly.layer(l, d)).insert(r)

    # ---- top level: digital pin stubs and labels go
    gone = []
    for (l, d) in ((36, 10), (81, 10), (34, 10), (42, 10), (46, 10)):
        sh = top.shapes(ly.layer(l, d))
        for s in list(sh.each()):
            if s.is_text() and s.text.string in DIGITAL_PINS:
                p = kdb.Region(kdb.Box(s.text.x - 5, s.text.y - 5, s.text.x + 5, s.text.y + 5))
                msh = top.shapes(ly.layer(l, 0))
                for m in list(msh.each()):
                    if not kdb.Region(m.polygon if not m.is_box() else kdb.Polygon(m.box)).interacting(p).is_empty():
                        m.delete()
                gone.append(s.text.string); s.delete()
    report["removed_top_pins"] = sorted(set(gone))

    # ---- drop pieces that no longer reach a kept sub-cell (repeat until stable)
    for it in range(6):
        l2n, R = extract(ly, top)
        circ = l2n.netlist().circuit_by_name(base)
        H = bc.bbox().height(); dropped = 0
        for net in circ.each_net():
            if any(True for _ in net.each_subcircuit_pin()):
                continue
            shapes = {n: l2n.shapes_of_net(net, R[n], False) for n in STACK + ["pc"]}
            bb = kdb.Box()
            for r in shapes.values():
                bb += r.bbox()
            if bb.empty() or bb.height() >= 0.9 * H:
                continue
            for n, r in shapes.items():
                l, d = {"sd": (22, 0), "pc": (30, 0)}.get(n) or next((l, d) for nn, l, d in COND if nn == n)
                li = ly.layer(l, d)
                cur = kdb.Region(bc.shapes(li))
                rem = cur.interacting(r) if n in ("sd", "pc") else (cur - r)
                if n in ("sd", "pc"):
                    rem = cur - cur.interacting(r)
                bc.shapes(li).clear(); bc.shapes(li).insert(rem)
            dropped += 1
        if not dropped:
            break
    report["cleanup_passes"] = it + 1

    # ---- after: check the kept devices' contacts net by net, list and label the open stubs
    l2n, R = extract(ly, top)
    names = top_names(l2n, pad, base)
    chk = named_contacts(l2n, R, pad, kept_top)
    report["check_named_contacts"] = {}
    for k in sorted(set(ref) | set(chk)):
        a, b = ref.get(k, kdb.Region()), chk.get(k, kdb.Region())
        report["check_named_contacts"][k] = {"before": a.count(), "after": b.count(), "xor": (a ^ b).count()}
    nl = l2n.netlist(); circ = nl.circuit_by_name(base)
    drv = [c for c in nl.each_circuit() if c.name.startswith("comp018green_out_paddrv") and "GROUP" not in c.name][0]
    stubs = []
    for net in circ.each_net():
        kids = sorted({pr.subcircuit().circuit_ref().name for pr in net.each_subcircuit_pin()})
        if not kids or names.get(net.cluster_id, ""):
            continue
        bb = kdb.Box(); toplayer = None
        for n in ("m1", "m2"):
            r = l2n.shapes_of_net(net, R[n], False)
            if r.count():
                bb += r.bbox(); toplayer = n
        stubs.append({"touches": kids, "group": group_of(net, drv) if any("paddrv" in k for k in kids) else "cdm",
                      "bbox": [bb.left, bb.bottom, bb.right, bb.top] if not bb.empty() else None, "layer": toplayer,
                      "id": net.cluster_id})
    cnt = {}
    for s in sorted(stubs, key=lambda s: (s["group"], (s["bbox"] or [0])[0])):
        g = s["group"]; cnt[g] = cnt.get(g, 0) + 1
        s["label"] = {"N": "ng", "P": "pg", "cdm": "ana"}.get(g, "x") + (str(cnt[g] - 1) if g != "cdm" or cnt[g] > 1 else "")
        if s["bbox"]:
            net = [n for n in circ.each_net() if n.cluster_id == s["id"]][0]
            r = l2n.shapes_of_net(net, R[s["layer"]], False)
            top_edge = max(p.bbox().top for p in r.each())
            pb = [p.bbox() for p in r.each() if p.bbox().top == top_edge][0]
            x, y = (pb.left + pb.right) // 2, pb.top - min(200, pb.height() // 2)
            ll = ly.layer(36, 10) if s["layer"] == "m2" else ly.layer(34, 10)
            bc.shapes(ll).insert(kdb.Text(s["label"], kdb.Trans(x, y)))
            s["label_at_um"] = [round(x * u, 3), round(y * u, 3)]
            s["bbox"] = [round(v * u, 3) for v in s["bbox"]]
        del s["id"]
    report["open_stubs"] = sorted(stubs, key=lambda s: s["label"])
    b = bc.bbox()
    free = kdb.Region(kdb.Box(b.left, b.bottom, b.right, b.top))
    occupied = kdb.Region()
    for li in ly.layer_indexes():
        info = ly.get_info(li)
        if (info.layer, info.datatype) in ((22, 0), (30, 0), (34, 0), (36, 0)):
            occupied += kdb.Region(bc.begin_shapes_rec(li))
    freed = (free - occupied.sized(grow)).merged()
    big = max(freed.each(), key=lambda p: p.area(), default=None)
    if big is not None:
        bb = big.bbox(); report["largest_free_region_um"] = {"bbox": [round(v * u, 2) for v in (bb.left, bb.bottom, bb.right, bb.top)],
                                                               "area_um2": round(big.area() * u * u, 1)}
    newbase = newpad + "_base"
    bc.name = newbase; top.name = newpad
    report["new_cells"] = [newpad, newbase]
    ly.write(out_gds)
    json.dump(report, open(out_json, "w"), indent=1)
    print(json.dumps({k: report[k] for k in ("base_nets_by_class", "removed_instances", "kept_instances", "removed_top_pins",
                                             "cleanup_passes", "check_named_contacts", "largest_free_region_um")}, indent=None))
    print("open stubs:", [(s["label"], s["group"], s["layer"], s["bbox"]) for s in report["open_stubs"]])


if __name__ == "__main__":
    main()
