#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Row placer of the glue library: place glue macros in a row with shared supply rails; write GDS and netlists.

    row_placer.py <row.json> [--out <dir>]

row.json:
  {"name": "ctrl_row",                       # top cell and subcircuit name
   "rails": {"top": ["vdd5", "vdd3"],         # rails above the row, inner (nearest the cells) first
             "bottom": ["vss"]},              # rails below the row, inner first
   "gap": 2.0,                                # um between cell boundaries (wells of different nets need 1.7)
   "instances": [
     {"inst": "X1", "cell": "xgate", "orient": "R0",           # R0, MX (mirror top/bottom), MY, R180
      "nets": {"vdd": "vdd5", "vss": "vss", "in": "a", "out": "b", "ena": "en", "ena_b": "en_b"}},
     ...]}
A pin whose net is a rail name is a supply pin: it is strapped straight out of its cell to that rail (top or bottom
side as the rail list says). Every other pin keeps its own metal and gets a top-level label with its net name
(default <inst>_<pin>). The placer does not route signals: a signal net on more than one pin is refused.

Wiring (common rules, low interconnect layers): rails on Metal2 (1.0 um); a strap leaves the pin shape on the pin's
own metal, straight towards its rail; it reaches the innermost rail of its side directly on Metal2, other rails on
Metal1 (crossing the inner Metal2 rails underneath) with Via1 pads at the rail. A Metal3 pin steps down to Metal2
just outside its cell (Via2). Before drawing, each strap is checked against the cell's own shapes on that metal
(clearance 0.4 um) and against the other straps; a conflict stops the placer with a message.
Writes <out>/<name>.gds, <name>.spice (netgen: row + macro schematic netlists) and <name>.cdl (KLayout).
"""
import argparse, json, os, re, sys
import klayout.db as db

GLUE = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
LAY = {"m1": (34, 0), "m2": (36, 0), "m3": (42, 0), "via1": (35, 0), "via2": (38, 0)}
LABEL_DT = 10
NUM2M = {34: "m1", 36: "m2", 42: "m3", 46: "m4", 81: "m5"}
RAIL_W, RAIL_S, CLEAR = 1.0, 1.2, 2.0      # rail width, rail-to-rail space, cell boundary to the inner rail
STRAP_W_MAX, KEEP = 0.8, 0.4                # strap width limit, clearance to foreign shapes
VIA, VIA_S, VIA_ENC = 0.26, 0.26, 0.10
PAD = 2 * VIA + VIA_S + 2 * VIA_ENC        # 0.98 um square pad holding 2 x 2 vias
GRID = 0.005


def snap(x):
    return round(round(x / GRID) * GRID, 4)


def subckt_ports(netlist, cell):
    txt = open(netlist).read()
    m = re.search(r"^\.subckt\s+" + re.escape(cell) + r"\s+(.*?)$((?:\n\+.*$)*)", txt, re.M | re.I)
    if not m:
        sys.exit(f"no .subckt {cell} in {netlist}")
    s = (m.group(1) + " " + m.group(2).replace("\n+", " ")).split()
    return [p for p in s if "=" not in p]


def subckt_blocks(path):
    """{name: text} of the .subckt blocks of a netlist (continuation lines kept)."""
    out, cur, name = {}, [], None
    for line in open(path):
        if re.match(r"^\.subckt\s", line, re.I):
            name, cur = line.split()[1], [line]
        elif name is not None:
            cur.append(line)
            if re.match(r"^\.ends", line, re.I):
                out.setdefault(name, "".join(cur)); name = None
    return out


class Row:
    def __init__(self, spec):
        self.spec = spec
        self.ly = db.Layout(); self.ly.dbu = 0.001
        self.top = self.ly.create_cell(spec["name"])
        self.li = {k: self.ly.layer(*v) for k, v in LAY.items()}
        self.straps = []        # (metal, Box in um, net)
        self.errors = []

    def um(self, b):
        return db.DBox(b.left * self.ly.dbu, b.bottom * self.ly.dbu, b.right * self.ly.dbu, b.top * self.ly.dbu)

    def box(self, metal, x1, y1, x2, y2):
        self.top.shapes(self.li[metal]).insert(db.DBox(snap(min(x1, x2)), snap(min(y1, y2)), snap(max(x1, x2)), snap(max(y1, y2))))

    def vias(self, vname, xc, yc):
        """2 x 2 vias centred at (xc, yc), pads of PAD on both metals drawn by the caller."""
        o = (VIA + VIA_S) / 2
        for dx in (-o, o):
            for dy in (-o, o):
                x, y = snap(xc + dx - VIA / 2), snap(yc + dy - VIA / 2)
                self.top.shapes(self.li[vname]).insert(db.DBox(x, y, x + VIA, y + VIA))

    def place(self):
        sp = self.spec; x = 0.0; gap = sp.get("gap", 2.0)
        self.insts = []
        for it in sp["instances"]:
            cell = it["cell"]
            src = db.Layout(); src.read(os.path.join(GLUE, cell, "layout", cell + ".gds"))
            stop = src.top_cell()
            if stop.name != cell:
                sys.exit(f"{cell}.gds: top cell is {stop.name}")
            c = self.ly.create_cell(cell) if self.ly.cell(cell) is None else self.ly.cell(cell)
            if c.is_empty():
                c.copy_tree(stop)
            o = it.get("orient", "R0")
            rot, mir = {"R0": (0, False), "MX": (0, True), "MY": (2, True), "R180": (2, False)}[o]
            t0 = db.Trans(rot, mir, 0, 0)
            bb = c.bbox().transformed(t0)
            t = db.Trans(rot, mir, int(round(x / self.ly.dbu)) - bb.left, -bb.bottom)
            self.top.insert(db.CellInstArray(c.cell_index(), t))
            ibb = self.um(c.bbox().transformed(t))
            self.insts.append(dict(spec=it, cell=c, trans=t, bbox=ibb, src=src, stop=stop))
            x = ibb.right + gap
        self.height = max(i["bbox"].top for i in self.insts)
        self.width = self.insts[-1]["bbox"].right
        r = sp["rails"]
        self.rail_y = {}
        for k, n in enumerate(r.get("top", [])):
            y0 = self.height + CLEAR + k * (RAIL_W + RAIL_S)
            self.rail_y[n] = ("top", k, y0, y0 + RAIL_W)
        for k, n in enumerate(r.get("bottom", [])):
            y1 = -CLEAR - k * (RAIL_W + RAIL_S)
            self.rail_y[n] = ("bottom", k, y1 - RAIL_W, y1)
        for n, (_, _, ya, yb) in self.rail_y.items():
            self.box("m2", -1.0, ya, self.width + 1.0, yb)
            self.top.shapes(self.ly.layer(36, LABEL_DT)).insert(db.DText(n, db.DTrans(db.DVector(-0.5, (ya + yb) / 2))))

    def pin_shapes(self, inst):
        """{pin name: (metal, DPolygon of the merged metal at the label, label point)} in row coordinates."""
        src, stop, t = inst["src"], inst["stop"], inst["trans"]
        dbu = self.ly.dbu
        out = {}
        for li in src.layer_indexes():
            inf = src.get_info(li)
            if inf.datatype != LABEL_DT or inf.layer not in NUM2M:
                continue
            ml = src.find_layer(inf.layer, 0)
            reg = db.Region(stop.begin_shapes_rec(ml)).merged() if ml is not None else db.Region()
            for sh in stop.shapes(li).each():
                if not sh.is_text():
                    continue
                p = db.Point(sh.text.x, sh.text.y)
                hit = [q for q in reg.each() if q.inside(p)]
                poly = hit[0].transformed(t) if hit else None
                out[sh.text.string] = (NUM2M[inf.layer], poly, t * p, reg.transformed(t))
        return out

    def connect(self):
        rails = self.rail_y
        signal_use = {}
        for inst in self.insts:
            it = inst["spec"]; pins = self.pin_shapes(inst)
            ports = subckt_ports(os.path.join(GLUE, it["cell"], "netlist", "schematic", it["cell"] + "_magic.spice"), it["cell"])
            inst["ports"] = ports
            nets = {p: it.get("nets", {}).get(p, f"{it['inst']}_{p}") for p in ports}
            inst["netmap"] = nets
            for p in ports:
                lp = p if p in pins else next((q for q in pins if q.lower() == p.lower()), None)
                if lp is None:
                    # a schematic port without a layout label (e.g. sw_lvl_shift avdd vs label vdd): use the explicit alias
                    alias = it.get("pin_alias", {}).get(p)
                    if alias is None or alias not in pins:
                        self.errors.append(f"{it['inst']}: port {p} has no label in {it['cell']}.gds (give pin_alias)")
                        continue
                    lp = alias
                metal, poly, lpt, reg = pins[lp]
                if poly is None:
                    self.errors.append(f"{it['inst']}.{p}: label not on {metal} metal"); continue
                n = nets[p]
                if n in rails:
                    self.strap_to_rail(inst, p, n, metal, poly, reg)
                else:
                    signal_use.setdefault(n, []).append(f"{it['inst']}.{p}")
                    x, y = lpt.x * self.ly.dbu, lpt.y * self.ly.dbu
                    self.top.shapes(self.ly.layer(LAY[metal][0], LABEL_DT)).insert(db.DText(n, db.DTrans(db.DVector(x, y))))
        for n, users in signal_use.items():
            if len(users) > 1:
                self.errors.append(f"signal net {n} on {users}: the placer does not route signals; name them apart")
        self.check_straps()

    def strap_to_rail(self, inst, p, net, metal, poly, reg):
        side, k, ya, yb = self.rail_y[net]
        dbu = self.ly.dbu; bb = inst["bbox"]
        pb = poly.bbox()
        reg_um = db.Region(poly)
        if side == "top":
            ye = pb.top
            slab = db.Region(db.Box(pb.left, ye - 50, pb.right, ye)) & reg_um
        else:
            ye = pb.bottom
            slab = db.Region(db.Box(pb.left, ye, pb.right, ye + 50)) & reg_um
        if slab.is_empty():
            self.errors.append(f"{inst['spec']['inst']}.{p}: no edge towards the {side} rail"); return
        sb = slab.bbox()
        xa, xb = sb.left * dbu, sb.right * dbu
        w = min(xb - xa, STRAP_W_MAX)
        if w < 0.5:
            self.errors.append(f"{inst['spec']['inst']}.{p}: pin edge only {xb - xa:.2f} um wide"); return
        xc = snap((xa + xb) / 2); ye_um = ye * dbu
        sgn = 1 if side == "top" else -1
        cell_edge = bb.top if side == "top" else bb.bottom
        # clearance: the strap corridor from the pin edge to the cell boundary against the cell's other shapes
        corridor = db.DBox(xc - w / 2 - KEEP, min(ye_um, cell_edge), xc + w / 2 + KEEP, max(ye_um, cell_edge))
        others = reg - db.Region(poly)
        hitr = others & db.Region(db.Box(int(round(corridor.left / dbu)), int(round(corridor.bottom / dbu)),
                                         int(round(corridor.right / dbu)), int(round(corridor.top / dbu))))
        if not hitr.is_empty():
            self.errors.append(f"{inst['spec']['inst']}.{p}: {metal} corridor to the {side} rail blocked inside {inst['spec']['cell']}"); return
        y_out = cell_edge + sgn * (CLEAR / 2)          # step point just outside the cell
        y_rail_near = ya if side == "top" else yb       # rail edge facing the cells
        y_rail_c = (ya + yb) / 2
        ov = 0.3 * sgn                                  # overlap into the pin shape
        lay = metal
        if metal == "m3":    # step down to Metal2 outside the cell
            self.box("m3", xc - w / 2, ye_um - ov, xc + w / 2, y_out + sgn * PAD / 2)
            self.box("m3", xc - PAD / 2, y_out - PAD / 2, xc + PAD / 2, y_out + PAD / 2)
            self.box("m2", xc - PAD / 2, y_out - PAD / 2, xc + PAD / 2, y_out + PAD / 2)
            self.vias("via2", xc, y_out)
            self.straps.append(("m3", db.DBox(xc - PAD / 2, ye_um - ov, xc + PAD / 2, y_out + sgn * PAD / 2), net))
            lay, start = "m2", y_out
        else:
            start = ye_um - ov
        if lay == "m2" and k == 0:       # straight to the inner rail on Metal2
            self.box("m2", xc - w / 2, start, xc + w / 2, y_rail_c)
            self.straps.append(("m2", db.DBox(min(xc - w / 2, xc - PAD / 2) if metal == "m3" else xc - w / 2, min(start, y_rail_near), max(xc + w / 2, xc + PAD / 2) if metal == "m3" else xc + w / 2, max(start, y_rail_near)), net))
            return
        if lay == "m2":                  # Metal2 -> Metal1 outside the cell, then Metal1 under the inner rails
            ystep = y_out if metal != "m3" else y_out
            self.box("m2", xc - w / 2, start, xc + w / 2, ystep)
            self.box("m2", xc - PAD / 2, ystep - PAD / 2, xc + PAD / 2, ystep + PAD / 2)
            self.box("m1", xc - PAD / 2, ystep - PAD / 2, xc + PAD / 2, ystep + PAD / 2)
            self.vias("via1", xc, ystep)
            self.straps.append(("m2", db.DBox(xc - PAD / 2, min(start, ystep - PAD / 2), xc + PAD / 2, max(start, ystep + PAD / 2)), net))
            start = ystep
        # Metal1 from start to the rail centre, Via1 pad at the rail
        wm1 = max(w, 0.5) if lay == "m1" else PAD
        self.box("m1", xc - wm1 / 2, start, xc + wm1 / 2, y_rail_c)
        self.box("m1", xc - PAD / 2, y_rail_c - PAD / 2, xc + PAD / 2, y_rail_c + PAD / 2)
        self.vias("via1", xc, y_rail_c)
        self.straps.append(("m1", db.DBox(xc - PAD / 2, min(start, y_rail_c - PAD / 2), xc + PAD / 2, max(start, y_rail_c + PAD / 2)), net))

    def check_straps(self):
        for i, (m, b, n) in enumerate(self.straps):
            for (m2, b2, n2) in self.straps[i + 1:]:
                if m == m2 and n != n2 and b.enlarged(db.DVector(KEEP, KEEP)).overlaps(b2):
                    self.errors.append(f"straps of {n} and {n2} on {m} too close at {b} / {b2}")

    def netlists(self, outdir):
        name = self.spec["name"]
        rails = list(self.rail_y)
        sig = []
        for inst in self.insts:
            for p in inst["ports"]:
                n = inst["netmap"][p]
                if n not in rails and n not in sig:
                    sig.append(n)
        ports = rails + sig
        for kind, suffix in (("spice", "_magic.spice"), ("cdl", "_klayout.cdl")):
            blocks = {}
            for inst in self.insts:
                f = os.path.join(GLUE, inst["spec"]["cell"], "netlist", "schematic", inst["spec"]["cell"] + suffix)
                for k, v in subckt_blocks(f).items():
                    blocks.setdefault(k, v)
            L = [f"* {name}: row of glue macros, written by macros/glue/scripts/row_placer.py\n"]
            L += [v + "\n" for v in blocks.values()]
            L.append(f".subckt {name} " + " ".join(ports) + "\n")
            for inst in self.insts:
                L.append(f"X{inst['spec']['inst']} " + " ".join(inst["netmap"][p] for p in inst["ports"]) + f" {inst['spec']['cell']}\n")
            L.append(f".ends {name}\n.end\n")
            open(os.path.join(outdir, name + "." + kind), "w").write("".join(L))
        return ports


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("spec"); ap.add_argument("--out", default=None)
    a = ap.parse_args()
    spec = json.load(open(a.spec))
    out = a.out or os.path.dirname(os.path.abspath(a.spec))
    os.makedirs(out, exist_ok=True)
    r = Row(spec); r.place(); r.connect()
    if r.errors:
        print("row_placer: refused:\n  " + "\n  ".join(r.errors)); sys.exit(1)
    ports = r.netlists(out)
    r.ly.write(os.path.join(out, spec["name"] + ".gds"))
    bb = r.top.dbbox()
    print(f"{spec['name']}: {len(r.insts)} macros, {bb.width():.2f} x {bb.height():.2f} um, ports {' '.join(ports)}")


if __name__ == "__main__":
    main()
