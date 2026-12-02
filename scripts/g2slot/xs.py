"""xschem helpers for the g2-slot sheets (gf180mcuD): read / write .sch, look up symbols and pin positions (read from the
.sym files, never assumed), netlist a sheet with xschem and compare it device by device with its SPICE source.
Used by port_sheets.py (IHP template sheets -> gf180 sheets) and check_sheets.py."""
import math, os, re, subprocess, tempfile
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
PDK_ROOT = os.environ.get("PDK_ROOT", "/foss/pdks")
def _share():
    for d in ("/foss/tools/xschem/share/xschem/xschem_library", "/usr/local/share/xschem/xschem_library", "/usr/share/xschem/xschem_library"):
        if os.path.isdir(d):
            return d
    return "/usr/local/share/xschem/xschem_library"
SHARE = _share()
RC = f"{ROOT}/macros/slot_16/schematic/xschem/xschemrc"

def sym_dirs():
    """the library path of RC (macros/slot_16/schematic/xschem/xschemrc), in its order: the slot sheet directory, the block
    directories it appends, the glue cells, the PDK, xschem's devices. Not every macro: other macros carry cells of the
    same name (e.g. a std_inv_2.sym with other pin positions) that xschem would not see either."""
    d = [f"{ROOT}/macros/slot_16/schematic/xschem", f"{PDK_ROOT}/gf180mcuD/libs.tech/xschem", f"{SHARE}/devices", f"{SHARE}"]
    rc = open(RC).read()
    d += [f"{ROOT}/macros/{m}/schematic/xschem" for m in re.findall(r"\.\./\.\./\.\./(\w+)/schematic/xschem", rc)]
    d += [f"{ROOT}/macros/glue/{c}/schematic/xschem" for c in sorted(os.listdir(f"{ROOT}/macros/glue"))]
    d += [f"{ROOT}/macros/gf180mcu_IOPadSingle2Diff/schematic/xschem", f"{ROOT}/macros/gf180mcu_IOPadDiff2Single/schematic/xschem",
          f"{ROOT}/schematic/xschem"]   # pads and the project top (after the glue cells; my sheets name glue cells by full path)
    d += [f"{ROOT}/macros"]   # for full-path symbol references such as glue/std_inv_2/schematic/xschem/std_inv_2.sym
    return [x for x in d if os.path.isdir(x)]

def find_sym(ref):
    for d in sym_dirs():
        p = os.path.join(d, ref)
        if os.path.isfile(p):
            return p
    raise FileNotFoundError(ref)

_cache = {}
def sym_info(ref):
    if ref in _cache:
        return _cache[ref]
    _cache[ref] = sym_info_path(find_sym(ref))
    return _cache[ref]

def sym_info_path(path):
    s = open(path).read()
    k = re.search(r'^K \{(.*?)\n?\}\s*$', s, re.M | re.S)
    kb = k.group(1) if k else ""
    pins = []
    for m in re.finditer(r'^B 5 ([-\d.e]+) ([-\d.e]+) ([-\d.e]+) ([-\d.e]+) \{([^}]*)\}', s, re.M):
        x1, y1, x2, y2 = map(float, m.group(1, 2, 3, 4))
        a = dict(re.findall(r'(\w+)=(\S+)', m.group(5)))
        pins.append((a.get("name"), (x1 + x2) / 2, (y1 + y2) / 2))
    t = re.search(r'\btype=(\S+)', kb)
    ex = re.search(r'\bextra="([^"]*)"', kb)
    return dict(pins=pins, type=t and t.group(1), extra=(ex.group(1).split() if ex else []))

def xform(dx, dy, rot, flip):
    if flip:
        dx = -dx
    for _ in range(rot % 4):
        dx, dy = -dy, dx
    return dx, dy

def pin_xy(c, pin):
    for n, dx, dy in sym_info(c["sym"])["pins"]:
        if n == pin:
            ox, oy = xform(dx, dy, c["rot"], c["flip"])
            return (round(c["x"] + ox, 3), round(c["y"] + oy, 3))
    raise KeyError((c["sym"], pin))

# ---------------- .sch I/O ----------------
def _split_props(s):
    """props string of a C line -> ordered dict (values may be quoted, multi-line)."""
    out, i = {}, 0
    pat = re.compile(r'\s*(\w+)=("((?:\\.|[^"\\])*)"|\S+)', re.S)
    while True:
        m = pat.match(s, i)
        if not m:
            break
        out[m.group(1)] = m.group(2)
        i = m.end()
    return out

def read_sch(path):
    """-> list of elements: dict(kind='C', sym, x, y, rot, flip, props) | dict(kind='N', x1..y2, props) | dict(kind='raw', text)."""
    txt = open(path).read()
    els, i = [], 0
    for m in re.finditer(r'^(C|N|T|L|B|P|A|v|G|K|V|S|E) ', txt, re.M):
        pass
    # tokenise top-level records: a record starts at line start with a letter and ends at the matching closing brace
    lines = txt.split("\n"); buf = ""; depth = 0
    recs = []
    for l in lines:
        if not buf and not l.strip():
            continue
        buf = l if not buf else buf + "\n" + l
        depth = 0; esc = False
        for ch in buf:
            if esc:
                esc = False; continue
            if ch == "\\":
                esc = True; continue
            if ch == "{": depth += 1
            elif ch == "}": depth -= 1
        if depth <= 0:
            recs.append(buf); buf = ""
    for r in recs:
        if r.startswith("C {"):
            m = re.match(r'C \{([^}]*)\} ([-\d.e]+) ([-\d.e]+) (\d+) (\d+) \{(.*)\}\s*$', r, re.S)
            els.append(dict(kind="C", sym=m.group(1), x=float(m.group(2)), y=float(m.group(3)), rot=int(m.group(4)),
                            flip=int(m.group(5)), props=_split_props(m.group(6))))
        elif r.startswith("N "):
            m = re.match(r'N ([-\d.e]+) ([-\d.e]+) ([-\d.e]+) ([-\d.e]+) \{(.*)\}\s*$', r, re.S)
            els.append(dict(kind="N", x1=float(m.group(1)), y1=float(m.group(2)), x2=float(m.group(3)), y2=float(m.group(4)),
                            props=_split_props(m.group(5))))
        else:
            els.append(dict(kind="raw", text=r))
    return els

def _fmt(v):
    return str(int(v)) if float(v).is_integer() else f"{v:g}"

def write_sch(path, els, header=None):
    out = [header or "v {xschem version=3.4.5 file_version=1.2}"]
    for e in els:
        if e["kind"] == "raw":
            if e["text"].startswith("v {"):
                continue
            out.append(e["text"])
        elif e["kind"] == "N":
            p = " ".join(f"{k}={v}" for k, v in e["props"].items())
            out.append(f"N {_fmt(e['x1'])} {_fmt(e['y1'])} {_fmt(e['x2'])} {_fmt(e['y2'])} {{{p}}}")
        else:
            p = "\n".join(f"{k}={v}" for k, v in e["props"].items())
            out.append(f"C {{{e['sym']}}} {_fmt(e['x'])} {_fmt(e['y'])} {e['rot']} {e['flip']} {{{p}}}")
    open(path, "w").write("\n".join(out) + "\n")

# ---------------- source netlists ----------------
SI = dict(f=1e-15, p=1e-12, n=1e-9, u=1e-6, m=1e-3, k=1e3, meg=1e6, g=1e9)
def num(s):
    s = str(s).strip().strip("'\"{}").lower()
    m = re.match(r'^([-+]?\d*\.?\d+(?:e[-+]?\d+)?)(meg|[fpnumkg])?', s)
    if not m:
        raise ValueError(s)
    return float(m.group(1)) * (SI[m.group(2)] if m.group(2) else 1)

def _eval(expr, params):
    e = expr.strip("{}' ")
    e = re.sub(r'(\d*\.?\d+(?:e[-+]?\d+)?)(meg|[fpnumkg])\b', lambda m: repr(float(m.group(1)) * SI[m.group(2).lower()]), e, flags=re.I)
    return eval(e, {"__builtins__": {}}, dict(params, int=int, sqrt=math.sqrt))

def read_spice(path):
    """-> {subckt: dict(ports=[...], params={}, insts={name: dict(cell, nodes, params)})}"""
    raw = open(path).read().split("\n"); lines = []
    for l in raw:
        if l.startswith("+") and lines:
            lines[-1] += " " + l[1:]
        else:
            lines.append(l)
    subs, cur = {}, None
    for l in lines:
        l = re.sub(r"'[^']*'", "0", l)
        l = l.split(";")[0].strip()
        if not l or l.startswith("*"):
            continue
        t = l.split()
        if t[0].lower() == ".subckt":
            cur = dict(ports=[x for x in t[2:] if "=" not in x], params={}, insts={})
            for x in t[2:]:
                if "=" in x:
                    k, v = x.split("=", 1); cur["params"][k] = num(v)
            subs[t[1]] = cur
        elif t[0].lower() == ".ends":
            cur = None
        elif cur is None:
            continue
        elif t[0].lower() == ".param":
            for k, v in re.findall(r'(\w+)\s*=\s*(\{[^}]*\}|\S+)', l[6:]):
                cur["params"][k] = _eval(v, cur["params"]) if "{" in v else num(v)
        elif t[0][0].upper() in "XMRCVQ":
            pos = [x for x in t[1:] if "=" not in x]
            prm = {}
            for k, v in re.findall(r'(\w+)\s*=\s*(\{[^}]*\}|\S+)', " ".join(x for x in t[1:])):
                try:
                    prm[k.lower()] = _eval(v, cur["params"]) if "{" in v else num(v)
                except Exception:
                    prm[k.lower()] = v
            if t[0][0].upper() == "V":
                cell, nodes = "vsource", pos[:2]
            else:
                cell, nodes = pos[-1], pos[:-1]
            cur["insts"][t[0]] = dict(cell=cell, nodes=nodes, params=prm)
    return subs

# ---------------- netlist a sheet and compare ----------------
RC_TOP = f"{ROOT}/schematic/xschem/xschemrc"
def rc_for(sch):
    """the project top and the testbenches use the repository's top-level rc (pads first, then slot 16's rc)"""
    a = os.path.abspath(sch)
    return RC_TOP if (a.startswith(f"{ROOT}/schematic/") or a.startswith(f"{ROOT}/testbenches/")) else RC

def xschem_netlist(sch, subckt=True):
    out = tempfile.mkdtemp()
    d = os.path.dirname(os.path.abspath(sch))
    env = dict(os.environ, PDK_ROOT=PDK_ROOT, PDK="gf180mcuD", PWD=d)
    cmd = ["xschem", "-n", "-s", "-q", "-x", "--no_x", "--rcfile", rc_for(sch), "-o", out]
    if subckt:
        cmd += ["--tcl", "set top_is_subckt 1"]
    r = subprocess.run(cmd + [os.path.abspath(sch)], cwd=d, env=env, capture_output=True, text=True, timeout=180)
    net = os.path.join(out, os.path.basename(sch)[:-4] + ".spice")
    if not os.path.exists(net):
        raise RuntimeError(f"xschem wrote no netlist for {sch}: {r.stderr[-600:]}")
    txt = open(net).read()
    if "IS MISSING" in txt:
        raise RuntimeError(f"missing symbol in {sch}: " + "; ".join(l for l in txt.split("\n") if "MISSING" in l)[:600])
    return net

KEYS = {"w": "w", "l": "l", "nf": "nf", "m": "m", "r_width": "w", "r_length": "l", "c_width": "w", "c_length": "l"}
def _norm_params(p):
    out = {}
    for k, v in p.items():
        k2 = KEYS.get(k.lower())
        if k2 and not isinstance(v, str):
            out[k2] = v
    out.setdefault("m", 1.0); out.setdefault("nf", 1.0) if "w" in out and "r_width" not in p else None
    return out

def compare(sch, src_path, cell):
    """Netlist sch, compare the subckt `cell` with the source subckt of the same name. -> list of mismatch strings."""
    net = xschem_netlist(sch)
    bad0 = [f"malformed parameter text: {l.strip()[:90]}" for l in open(net) if re.search(r"\s\w+=\w+=|=\\\s*$|=\\ ", l)]
    if bad0:
        return bad0[:5]
    got = read_spice(net)
    src = read_spice(src_path)[cell]
    g = got.get(cell) or got.get(os.path.basename(sch)[:-4])
    if g is None:
        return [f"{cell}: xschem netlist has no .subckt {cell} (has {list(got)})"]
    bad = []
    if g["ports"] != src["ports"]:
        bad.append(f"ports: sheet {g['ports']} source {src['ports']}")
    norm = lambda k: re.sub(r"[\[\]_]", "", k.lstrip("Xx").upper())
    gi = {norm(k): v for k, v in g["insts"].items()}
    si = {norm(k): v for k, v in src["insts"].items()}
    # internal (non-port) nets may carry other names in the sheet: they must map one to one (checked over all pins)
    fwd, back = {}, {}
    def same(a, b):
        if a in src["ports"] or b in src["ports"]:
            return a == b
        if fwd.setdefault(a, b) != b or back.setdefault(b, a) != a:
            return False
        return True
    for n, s in si.items():
        x = gi.get(n)
        if x is None:
            bad.append(f"{n}: missing in sheet"); continue
        if x["cell"] != s["cell"]:
            bad.append(f"{n}: cell sheet {x['cell']} source {s['cell']}")
        sn = s["nodes"][:2] if s["cell"] == "vsource" else s["nodes"]
        xn = x["nodes"][:2] if s["cell"] == "vsource" else x["nodes"]
        if len(xn) != len(sn) or not all(same(a, b) for a, b in zip(sn, xn)):
            bad.append(f"{n}: nodes sheet {xn} source {sn}")
        ps, px = _norm_params(s["params"]), _norm_params(x["params"])
        for k in set(ps) | set(px):
            a, b = ps.get(k, 1.0 if k in ("m", "nf") else None), px.get(k, 1.0 if k in ("m", "nf") else None)
            if a is None or b is None or abs(a - b) > 1e-9 * max(abs(a), abs(b), 1e-12):
                bad.append(f"{n}: {k} sheet {b} source {a}")
    for n in set(gi) - set(si):
        bad.append(f"{n}: extra in sheet")
    return bad
