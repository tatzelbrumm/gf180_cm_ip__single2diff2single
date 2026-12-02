"""Ports the hand-drawn IHP sheets of tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single (branch claude/c4-replica-bias) to
the gf180 netlists of g2-slot: same placement and wiring, gf180 symbols (same pin geometry for MOS), instance names and
sizes from the source netlist, edits where the gf180 topology differs (SPECS in sheet_specs.py). After the edits:
wire stubs left dangling by deleted instances are trimmed, and every pin that still touches nothing gets a short
labelled stub with its source net. Then the sheet is netlisted back with xschem and compared device by device.
Usage: port_sheets.py [cell ...]  (IHP checkout: $IHP_REPO, default /home/user/tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single)"""
import os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
import xs
from sheet_specs import SPECS
IHP = os.environ.get("IHP_REPO", "/home/user/tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single")
PRIM = {"nfet_06v0", "pfet_06v0", "nfet_06v0_dss", "pfet_06v0_dss", "ppolyf_u_1k", "ppolyf_u_1k_6p0", "cap_nmos_06v0_b",
        "cap_nmos_06v0", "pnp_05p00x05p00", "pnp_10p00x10p00", "nfet_03v3", "pfet_03v3"}
PORTSYM = ("devices/ipin.sym", "devices/opin.sym", "devices/iopin.sym", "ipin.sym", "opin.sym", "iopin.sym")
LABSYM = ("devices/lab_pin.sym", "devices/lab_wire.sym", "lab_pin.sym", "lab_wire.sym")

def template_props(sym):
    s = open(xs.find_sym(sym)).read()
    m = re.search(r'template="((?:\\.|[^"\\])*)"', s, re.S)
    return xs._split_props(m.group(1).replace('\\"', '"').replace("\\\\", "\\")) if m else {}

def dev_props(name, inst, sym):
    t = template_props(sym); p = inst["params"]; cell = inst["cell"]
    out = {"name": name}
    if cell.startswith(("nfet", "pfet")):
        out.update(L=f"{p['l']*1e6:g}u", W=f"{p['w']*1e6:g}u", nf=f"{p.get('nf', 1):g}", m=f"{p.get('m', 1):g}")
        # area / perimeter expressions as in the hand-made gf180 sheets of this repository (the PDK template's escaped
        # quotes do not survive a copy)
        out.update({"ad": '"\'int((nf+1)/2) * W/nf * 0.18u\'"', "pd": '"\'2*int((nf+1)/2) * (W/nf + 0.18u)\'"',
                    "as": '"\'int((nf+2)/2) * W/nf * 0.18u\'"', "ps": '"\'2*int((nf+2)/2) * (W/nf + 0.18u)\'"',
                    "nrd": '"\'0.18u / W\'"', "nrs": '"\'0.18u / W\'"', "sa": "0", "sb": "0", "sd": "0"})
        out["model"] = cell; out["spiceprefix"] = "X"
    elif cell.startswith("ppolyf"):
        out.update(W=f"{p['r_width']*1e6:g}e-6", L=f"{p['r_length']*1e6:g}e-6", model=cell, spiceprefix="X", m=f"{p.get('m', 1):g}")
    elif cell.startswith("cap_"):
        out.update(W=f"{p['c_width']*1e6:g}e-6", L=f"{p['c_length']*1e6:g}e-6", model=cell, spiceprefix="X", m=f"{p.get('m', 1):g}")
    elif cell.startswith("pnp"):
        out.update(model=cell, spiceprefix="X", m=f"{p.get('m', 1):g}")
    else:  # subcircuit / glue cell
        info = xs.sym_info(sym)
        for k in info["extra"]:
            out[k] = "?"
    return out

IHP_PINS = {"sg13_hv_nmos": [(20, -30), (-20, 0), (20, 30), (20, 0)], "sg13_hv_pmos": [(20, -30), (-20, 0), (20, 30), (20, 0)],
            "sg13_lv_nmos": [(20, -30), (-20, 0), (20, 30), (20, 0)], "sg13_lv_pmos": [(20, -30), (-20, 0), (20, 30), (20, 0)],
            "rhigh": [(0, -30), (0, 30)], "rppd": [(0, -30), (0, 30)], "rsil": [(0, -30), (0, 30)], "cap_cmim": [(0, -30), (0, 30)]}
def _ihp_pins(e):
    """pin points of a template instance (IHP symbol): from the table above, else from the template repo's own .sym."""
    base = os.path.basename(e["sym"])[:-4]
    offs = IHP_PINS.get(base)
    if offs is None:
        import glob
        f = glob.glob(f"{IHP}/macros/*/schematic/xschem/{base}.sym")
        offs = [(dx, dy) for _, dx, dy in xs.sym_info_path(f[0])["pins"]] if f else []
    return [(round(e["x"] + xs.xform(dx, dy, e["rot"], e["flip"])[0], 3), round(e["y"] + xs.xform(dx, dy, e["rot"], e["flip"])[1], 3)) for dx, dy in offs]

def _vec_inst(src, v, x, y):
    """vector instance <prefix>[0:n-1] of the source chain <prefix>_0 .. _n-1 (sizes from _0), rotation v['rot']"""
    key = f"X{v['prefix']}_0"; inst = src["insts"][key]; sym = sym_for(inst["cell"])
    n = sum(1 for k in src["insts"] if re.fullmatch(rf"[Xx]{v['prefix']}_\d+", k))
    e = dict(kind="C", sym=sym, x=x, y=y, rot=v.get("rot", 2), flip=0,
             props=dev_props(f"{v['prefix']}[0:{n - 1}]", inst, sym))
    e["_src"] = key; e["_vec"] = True
    return e

def sym_for(cell):
    if cell in PRIM:
        return f"symbols/{cell}.sym"
    if os.path.isdir(f"{xs.ROOT}/macros/glue/{cell}"):
        # glue cells by their full path below macros/: other macros carry symbols of the same name (std_inv_2.sym of the
        # output pad has other pin positions), which xschem would otherwise pick by library-path order
        return f"glue/{cell}/schematic/xschem/{cell}.sym"
    return f"{cell}.sym"

def _on_seg(p, w):
    x, y = p
    if w["x1"] == w["x2"] == x:
        return min(w["y1"], w["y2"]) - 1e-6 <= y <= max(w["y1"], w["y2"]) + 1e-6
    if w["y1"] == w["y2"] == y:
        return min(w["x1"], w["x2"]) - 1e-6 <= x <= max(w["x1"], w["x2"]) + 1e-6
    return False

def points(els):
    """connection points of instances (pins) and labels/ports."""
    pts = []
    for e in els:
        if e["kind"] != "C":
            continue
        try:
            info = xs.sym_info(e["sym"])
        except FileNotFoundError:
            continue
        for n, dx, dy in info["pins"]:
            ox, oy = xs.xform(dx, dy, e["rot"], e["flip"])
            pts.append((round(e["x"] + ox, 3), round(e["y"] + oy, 3)))
    return pts

def trim(els, seeds):
    """Remove only what deleted instances left behind: starting at their former pin points (seeds), drop a wire whose
    end lies on a seed and touches nothing else, and continue from its other end. Wires that merely run past their
    last pin (hand-drawn overshoots, rails) are never touched. Labels / ports standing alone on a removed point go too."""
    n = 0; seeds = set(seeds)
    while True:
        pts = points(els); ws = [e for e in els if e["kind"] == "N"]; rm = None
        for w in ws:
            ends = ((w["x1"], w["y1"]), (w["x2"], w["y2"]))
            for i, end in enumerate(ends):
                if end not in seeds or end in pts:
                    continue
                if any(o is not w and _on_seg(end, o) for o in ws):
                    continue
                rm = (w, ends[1 - i]); break
            if rm:
                break
        if not rm:
            for e in [e for e in els if e["kind"] == "C" and e["sym"] in LABSYM]:
                p = (round(e["x"], 3), round(e["y"], 3))
                if p in seeds and not any(_on_seg(p, w) for w in ws) and points(els).count(p) < 2:
                    els.remove(e); n += 1
            return n
        els.remove(rm[0]); seeds.add(rm[1]); n += 1

def touched(p, els):
    ws = [e for e in els if e["kind"] == "N"]
    if any(_on_seg(p, w) for w in ws):
        return True
    return sum(1 for q in points(els) if q == p) > 1

def stub(els, x, y, dx, dy, net, k):
    """lab_pin on a 20-unit stub from (x, y) in direction (dx, dy)."""
    x2, y2 = x + 20 * dx, y + 20 * dy
    els.append(dict(kind="N", x1=x, y1=y, x2=x2, y2=y2, props={"lab": net}))
    els.append(dict(kind="C", sym="lab_pin.sym", x=x2, y=y2, rot=0, flip=1 if dx >= 0 and dy == 0 or dy != 0 else 0,
                    props={"name": f"ls{k}", "sig_type": "std_logic", "lab": net}))

def port(cell, spec, verbose=True):
    src = xs.read_spice(spec["src"])[cell]
    els = xs.read_sch(f"{IHP}/{spec['template']}") if spec.get("template") else []
    ren = spec.get("inst", {}); nets = spec.get("nets", {})
    out = []; seeds = []
    for e in els:
        if e["kind"] == "C":
            nm = e["props"].get("name", "").strip('"')
            if e["sym"] in PORTSYM or e["sym"] in LABSYM:
                lab = e["props"].get("lab", "")
                lab = nets.get(lab, lab)
                lab = spec.get("relabel", {}).get(e["props"].get("name", "").strip('"'), lab)
                if (e["sym"] in PORTSYM and lab not in src["ports"]) or lab is None or lab in spec.get("drop_labels", ()):
                    seeds.append((round(e["x"], 3), round(e["y"], 3)))
                    continue  # port / label the gf180 cell does not have
                e["props"]["lab"] = lab
                e["sym"] = e["sym"] if e["sym"].startswith("devices/") else "devices/" + e["sym"]
            elif e["sym"].endswith("title.sym"):
                e["props"] = {"name": "l0", "author": '"C. Maier (IHP) / g2-slot"'}
            else:
                new = ren.get(nm, nm)
                if new is None:
                    seeds += _ihp_pins(e)
                    continue
                vec = spec.get("vec", {}).get(nm)
                if vec:
                    e = _vec_inst(src, vec, e["x"], e["y"])
                    out.append(e); continue
                busref = spec.get("bus", {}).get(nm)
                if busref:
                    key = next(k for k in src["insts"] if k.lstrip("Xx") == busref)
                    inst = src["insts"][key]; e["sym"] = sym_for(inst["cell"])
                    e["props"] = dev_props(nm, inst, e["sym"]); e["_src"] = key; e["_bus"] = nm
                    out.append(e); continue
                key = next((k for k in src["insts"] if k.lstrip("Xx") == new.lstrip("Xx")), None)
                if key is None:
                    seeds += _ihp_pins(e)
                    if verbose:
                        print(f"  template instance {nm} -> {new}: not in source, dropped")
                    continue
                inst = src["insts"][key]; e["sym"] = sym_for(inst["cell"])
                e["props"] = dev_props(key[1:] if inst["cell"] in PRIM and key[0] in "Xx" else key, inst, e["sym"])
                e["_src"] = key
        elif e["kind"] == "raw" and any(re.search(rx, e["text"]) for rx in spec.get("drop_raw", [])):
            continue
        elif e["kind"] == "N":
            if "lab" in e["props"]:
                e["props"]["lab"] = nets.get(e["props"]["lab"], e["props"]["lab"])
        out.append(e)
    els = out
    for w in spec.get("del_wires", []):
        hit = [e for e in els if e["kind"] == "N" and (e["x1"], e["y1"], e["x2"], e["y2"]) in (tuple(w), tuple(w[2:] + w[:2]))]
        for e in hit:
            seeds += [(e["x1"], e["y1"]), (e["x2"], e["y2"])]; els.remove(e)
    for w in spec.get("add_wires", []):
        els.append(dict(kind="N", x1=w[0], y1=w[1], x2=w[2], y2=w[3], props={"lab": w[4]} if len(w) > 4 else {}))
    placed = {e.get("_src") for e in els if e["kind"] == "C"}
    for nm, members in spec.get("bus_members", {}).items():
        placed |= {k for k in src["insts"] if k.lstrip("Xx") in members}
    for name, x, y, rot, flip in spec.get("add_inst", []):
        key = next(k for k in src["insts"] if k.lstrip("Xx") == name.lstrip("Xx"))
        inst = src["insts"][key]; sym = sym_for(inst["cell"])
        els.append(dict(kind="C", sym=sym, x=x, y=y, rot=rot, flip=flip,
                        props=dev_props(key[1:] if inst["cell"] in PRIM and key[0] in "Xx" else key, inst, sym), _src=key))
        placed.add(key)
    for v in spec.get("add_vec", []):
        e = _vec_inst(src, v, v["x"], v["y"]); els.append(e)
        for pin, lab in (("M", v["m"]), ("P", v["p"])):
            px, py = xs.pin_xy(e, pin); dy = -20 if py < v["y"] else 20
            els.append(dict(kind="N", x1=px, y1=py, x2=px, y2=py + dy, props={"lab": lab}))
            els.append(dict(kind="C", sym="devices/lab_pin.sym", x=px, y=py + dy, rot=0, flip=1,
                            props={"name": f"lv_{v['prefix']}_{pin}", "sig_type": "std_logic", "lab": lab}))
    for v in list(spec.get("vec", {}).values()) + spec.get("add_vec", []):
        placed |= {k for k in src["insts"] if re.fullmatch(rf"[Xx]{v['prefix']}_\d+", k)}
    for lab, kind, x, y, rot, flip in spec.get("add_pins", []):
        els.append(dict(kind="C", sym=f"devices/{kind}.sym", x=x, y=y, rot=rot, flip=flip, props={"name": f"p_{lab}", "lab": lab}))
    for lab, x, y, flip in spec.get("add_labels", []):
        els.append(dict(kind="C", sym="devices/lab_pin.sym", x=x, y=y, rot=0, flip=flip, props={"name": f"la_{lab}_{int(x)}_{int(-y)}", "sig_type": "std_logic", "lab": lab}))
    if not any(e["kind"] == "C" and e["sym"].endswith("title.sym") for e in els):
        els.append(dict(kind="C", sym="devices/title.sym", x=160, y=-40, rot=0, flip=0,
                        props={"name": "l0", "author": '"C. Maier (IHP) / g2-slot"'}))
    for t in spec.get("texts", []):
        els.append(dict(kind="raw", text=t))
    missing = [k for k in src["insts"] if k not in placed]
    nt = trim(els, seeds)
    # unconnected pins of devices -> labelled stubs with the source net
    k = 0
    for e in [e for e in els if e["kind"] == "C" and e.get("_src")]:
        inst = src["insts"][e["_src"]]; info = xs.sym_info(e["sym"])
        order = [n for n, _, _ in info["pins"]]
        for pin, net in zip(order, inst["nodes"]):
            if e.get("_vec") and pin != "B":
                continue  # vector strings connect through their bus labels
            p = xs.pin_xy(e, pin)
            if not touched(p, els):
                dx, dy = [(n_dx, n_dy) for n, n_dx, n_dy in info["pins"] if n == pin][0]
                ux, uy = xs.xform(dx, dy, e["rot"], e["flip"])
                d = (1 if ux > 0 else -1, 0) if abs(ux) >= abs(uy) else (0, 1 if uy > 0 else -1)
                k += 1; stub(els, p[0], p[1], d[0], d[1], net, k)
        for kk in info["extra"]:
            e["props"][kk] = inst["nodes"][order.__len__() + info["extra"].index(kk)]
    pins = {e["props"].get("lab"): e for e in els if e["kind"] == "C" and e["sym"] in PORTSYM}
    els = [pins[p] for p in src["ports"] if p in pins] + [e for e in els if not (e["kind"] == "C" and e["sym"] in PORTSYM)]
    for e in els:
        e.pop("_src", None); e.pop("_bus", None); e.pop("_vec", None)
    os.makedirs(os.path.dirname(spec["out"]), exist_ok=True)
    xs.write_sch(spec["out"], els)
    if verbose:
        print(f"{cell}: wrote {os.path.relpath(spec['out'], xs.ROOT)}; trimmed {nt} wires, {k} auto stubs; not placed: {missing}")
    return missing

if __name__ == "__main__":
    cells = sys.argv[1:] or list(SPECS)
    for c in cells:
        missing = port(c, SPECS[c])
        bad = xs.compare(SPECS[c]["out"], SPECS[c]["src"], c)
        print(f"  {c}: MISMATCHES {len(bad)}")
        for b in bad[:40]:
            print("   ", b)
