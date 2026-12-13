"""Per-block testbenches of the slot (owner 2026-12-03; plan docs/migration/g2-slot/BLOCK_TB_PLAN.md, approved by the
coordinator 7352f3dc with three conditions: [P] windows of the references reported as "regression" rows with their
source run, separate from spec rows; every stand-in named in the sheet and the results; pad_ref_rb's Ib row keeps the
deck's 25 uA and is reported as a known fail).

For each block: draws macros/<dir>/testbenches/xschem/<block>_tb.sch (the block's symbol alone, sources in one row at
the bottom wired up to its pins, loads on the right, neighbour stand-ins in a named code block), netlists it with
xschem, optionally replaces the DUT by another netlist (--dut, e.g. the extracted layout), runs every case at every
condition, evaluates the checks and writes results/<block>_tb.md.

Usage: block_tb.py draw <block ...>
       block_tb.py run <block> [--corners typ|all] [--dut <netlist.spice>] [--jobs N]
Blocks: see BLOCKS (the specs are in tb_specs.py)."""
import concurrent.futures, hashlib, os, re, subprocess, sys, tempfile, json
sys.path.insert(0, os.path.dirname(__file__))
import xs
from simlib import RES_FOR, CAP_FOR, MOS_CORNERS
from tb_specs import BLOCKS, GIT_REF

SLOT_RC = f"{xs.ROOT}/macros/slot_16/schematic/xschem/xschemrc"
MODEL = r"""
* corner, resistor corner, MOS-cap corner and temperature are replaced by the run script (block_tb.py run)
.include $::180MCU_MODELS/design.ngspice
.lib $::180MCU_MODELS/sm141064.ngspice typical
.lib $::180MCU_MODELS/sm141064.ngspice res_typical
.lib $::180MCU_MODELS/sm141064.ngspice moscap_typical
.lib $::180MCU_MODELS/sm141064.ngspice bjt_typical
.lib $::180MCU_MODELS/sm141064.ngspice diode_typical
.include $::env(PDK_ROOT)/$::env(PDK)/libs.ref/gf180mcu_as_sc_mcu7t3v3/spice/gf180mcu_as_sc_mcu7t3v3.spice
.temp 27
"""

def tb_dir(b):
    return f"{xs.ROOT}/macros/{BLOCKS[b]['dir']}/testbenches/xschem"

def esc(v):
    return str(v).replace("{", "\\{").replace("}", "\\}")

# ------------------------------------------------------------------ drawing
class Sheet:
    def __init__(self):
        self.L, self.n = [], 0
    def wire(self, x1, y1, x2, y2, lab=""):
        self.L.append(f"N {x1:g} {y1:g} {x2:g} {y2:g} {{lab={lab}}}")
    def inst(self, sym, name, x, y, rot=0, flip=0, props=""):
        self.L.append(f"C {{{sym}}} {x:g} {y:g} {rot} {flip} {{name={name}{(chr(10) + props) if props else ''}}}")
    def lab(self, x, y, net, flip=0):
        self.n += 1
        self.inst("devices/lab_pin.sym", f"l{self.n}", x, y, 0, flip, f"sig_type=std_logic lab={net}")
    def gnd(self, x, y):
        self.n += 1
        self.inst("devices/gnd.sym", f"l{self.n}", x, y, 0, 0, "lab=GND")
    def text(self, s, x, y, size=0.4):
        self.L.append(f"T {{{esc(s)}}} {x:g} {y:g} 0 0 {size} {size} {{}}")


def draw(b):
    spec = BLOCKS[b]
    sym = spec["sym"]
    pins = {n: (x, y) for n, x, y in xs.sym_info_path(f"{xs.ROOT}/macros/{spec['symdir']}/schematic/xschem/{sym}")["pins"]}
    s = Sheet()
    nl, nr = len(spec["left"]), len(spec["right"])
    PITCH = 160
    sup_rails = list(dict.fromkeys(r for r in spec["sup"].values() if r != "GND"))
    x_sup0 = 0
    x_ctl0 = x_sup0 + PITCH * len(sup_rails) + 80
    DX = x_ctl0 + PITCH * nl + 240 + max(abs(x) for x, _ in pins.values())
    SRC_Y, GND_Y = -300, -220
    maxy = max(y for _, y in pins.values()); miny = min(y for _, y in pins.values())
    DY = min(-900, SRC_Y - 200 - maxy)          # a tall symbol moves up so that it stays above the source row
    RAIL0 = min(-1500, DY + miny - 160)
    P = {n: (DX + x, DY + y) for n, (x, y) in pins.items()}
    s.text(f"{b}_tb: {spec['title']}", -80, RAIL0 - 400, 0.5)
    for i, t in enumerate(spec["notes"]):
        s.text(t, -80, RAIL0 - 340 + 36 * i, 0.33)
    s.inst(f"{spec['symdir']}/schematic/xschem/{sym}" if spec.get("fullpath") else sym, "x1", DX, DY)
    # loads on the right: nearest column for the lowest pin
    rpins = sorted(spec["right"], key=lambda p: -P[p][1])
    x_rl = [max(P[p][0] for p in spec["right"]) + 200 + PITCH * k for k in range(nr)] if nr else []
    xmax = max([P[n][0] for n in pins] + x_rl + [DX + 200])
    s.wire(x_sup0 - 80, GND_Y, xmax, GND_Y, "GND")
    s.gnd(x_sup0 - 80, GND_Y)
    # supply rails across the top
    rail_y = {r: RAIL0 + 40 * i for i, r in enumerate(sup_rails)}
    for k, r in enumerate(sup_rails):
        x = x_sup0 + PITCH * k
        val = spec["supsrc"][r]
        s.inst("devices/vsource.sym", f"V{r}", x, SRC_Y, props=f'value="{esc(val)}"')
        s.wire(x, SRC_Y - 30, x, rail_y[r], r)
        s.wire(x, SRC_Y + 30, x, GND_Y, "GND")
        ends = [P[p][0] for p, rr in spec["sup"].items() if rr == r]
        s.wire(x, rail_y[r], max(ends), rail_y[r], r)
        s.lab(x, rail_y[r], r, 0)
    for p, r in spec["sup"].items():
        px, py = P[p]
        if r == "GND":
            s.wire(px, py, px, GND_Y, "GND")
        else:
            s.wire(px, py, px, rail_y[r], r)
    # drivers on the left: leftmost column for the top pin
    lpins = sorted(spec["left"], key=lambda p: P[p][1])
    for k, p in enumerate(lpins):
        x = x_ctl0 + PITCH * k
        px, py = P[p]
        kind = spec["left"][p]
        net = kind[2] if kind[0] == "lab" else p
        if kind[0] == "V":
            s.inst("devices/vsource.sym", kind[1], x, SRC_Y, props=f'value="{esc(kind[2])}"')
            s.wire(x, SRC_Y + 30, x, GND_Y, "GND")
            s.wire(x, SRC_Y - 30, x, py, net)
        elif kind[0] == "I":     # current from GND into the pin: isource rot 2 (p at the bottom, m on top)
            s.inst("devices/isource.sym", kind[1], x, SRC_Y, 2, 0, props=f'value="{esc(kind[2])}"')
            s.wire(x, SRC_Y + 30, x, GND_Y, "GND")
            s.wire(x, SRC_Y - 30, x, py, net)
        if kind[0] == "lab":
            s.wire(px - 60, py, px, py, net)
            s.lab(px - 60, py, net, 0)
        else:
            s.wire(x, py, px, py, net)
            s.lab(x, py, net, 0)
    # loads on the right
    for k, p in enumerate(rpins):
        x = x_rl[k]
        px, py = P[p]
        kind = spec["right"][p]
        net = kind[2] if kind[0] == "lab" else p
        if kind[0] == "lab":
            s.wire(px, py, px + 60, py, net)
            s.lab(px + 60, py, net, 1)
            continue
        s.wire(px, py, x, py, net)
        s.lab(x, py, net, 1)
        if kind[0] == "VA":      # ammeter / voltage load: + on the pin net
            s.inst("devices/vsource.sym", kind[1], x, SRC_Y, props=f'value="{esc(kind[2])}"')
        elif kind[0] == "C":
            s.inst("devices/capa.sym", kind[1], x, SRC_Y, props=f"value={kind[2]}\nm=1")
        elif kind[0] == "I":     # current drawn out of the pin to GND
            s.inst("devices/isource.sym", kind[1], x, SRC_Y, props=f'value="{esc(kind[2])}"')
        s.wire(x, SRC_Y - 30, x, py, net)
        s.wire(x, SRC_Y + 30, x, GND_Y, "GND")
    # code blocks
    s.inst("devices/code_shown.sym", "MODEL", -80, -60, props='only_toplevel=true\nformat="tcleval( @value )"\nvalue="' + MODEL + '"')
    xc = 1100
    if spec.get("standin"):
        s.inst("devices/code_shown.sym", "STANDIN", xc, -60, props='only_toplevel=true\nvalue="' + esc(spec["standin"]) + '"')
        xc += 1300
    case0 = spec["cases"][0]
    s.inst("devices/code_shown.sym", "NGSPICE", xc, -60,
           props='only_toplevel=true\nvalue="' + esc(params_line(spec, case0) + "\n" + spec.get("options", ".option klu")
                                                   + "\n" + control(case0, "")) + '"')
    s.inst("devices/title.sym", "l0", 160, 1100, props='author="g2-slot (block testbench)"')
    os.makedirs(tb_dir(b), exist_ok=True)
    path = f"{tb_dir(b)}/{b}_tb.sch"
    open(path, "w").write("v {xschem version=3.4.8RC file_version=1.3}\nG {}\nK {}\nV {}\nS {}\nF {}\nE {}\n" + "\n".join(s.L) + "\n")
    rc = f"{tb_dir(b)}/xschemrc"
    open(rc, "w").write(
        "# testbench rc (g2-slot block_tb.py): the PDK's rc (sets 180MCU_MODELS for the MODEL block), the slot's rc (glue\n"
        "# cells, every slot block), then this folder\n"
        "if { ![info exists env(PDK_ROOT)] } { set ::env(PDK_ROOT) /foss/pdks }\n"
        "if { ![info exists env(PDK)] } { set ::env(PDK) gf180mcuD }\n"
        "if {![info exists PDK]} {\n"
        "    source $env(PDK_ROOT)/$env(PDK)/libs.tech/xschem/xschemrc\n"
        "    set PDK $env(PDK)\n"
        "}\n"
        "source [file normalize [file join [file dirname [info script]] ../../../slot_16/schematic/xschem/xschemrc]]\n"
        "append XSCHEM_LIBRARY_PATH :[file normalize [file dirname [info script]]]\n")
    return path


def params_line(spec, case):
    p = dict(spec["params"]); p.update(case.get("params", {}))
    return ".param " + " ".join(f"{k}={v}" for k, v in p.items())


def control(case, wdir):
    """the case's .control block; RESULT lines from op values, measures and wrdata files"""
    L = [".control", case["analysis"]]
    keys = []
    for k, e in case.get("let", {}).items():
        L.append(f"let r_{k} = {e}"); keys.append(k)
    L += case.get("meas", [])
    keys += case.get("meas_keys", [])
    if keys:
        L.append("echo RESULT " + " ".join(f"{k}=$&r_{k}" if k in case.get("let", {}) else f"{k}=$&{k}" for k in keys))
    if case.get("wrdata"):
        L.append("set wr_singlescale")
    for f, vecs in case.get("wrdata", {}).items():
        L.append(f"wrdata {os.path.join(wdir, f) if wdir else f} {vecs}")
    L.append(".endc")
    return "\n".join(L)

# ------------------------------------------------------------------ netlist, DUT swap
def netlist(b):
    path = f"{tb_dir(b)}/{b}_tb.sch"
    out = tempfile.mkdtemp()
    env = dict(os.environ, PDK_ROOT=xs.PDK_ROOT, PDK="gf180mcuD", PWD=tb_dir(b))
    subprocess.run(["xschem", "-n", "-s", "-q", "-x", "--no_x", "--rcfile", f"{tb_dir(b)}/xschemrc", "-o", out, path],
                   cwd=tb_dir(b), env=env, capture_output=True, text=True, timeout=300)
    f = f"{out}/{b}_tb.spice"
    if not os.path.exists(f):
        raise RuntimeError(f"xschem wrote no netlist for {path}")
    t = open(f).read()
    if "IS MISSING" in t:
        raise RuntimeError("missing symbol: " + "; ".join(l for l in t.split("\n") if "MISSING" in l))
    return t


def swap_dut(t, b, dut):
    """remove every .subckt of the sheet hierarchy and the hierarchy's own .include lines; include the given netlist"""
    head, sep, rest = t.partition("**** begin user architecture code")
    body = re.sub(r"^\.subckt .*?^\.ends.*?$", "", t, flags=re.S | re.M)
    body = "\n".join(l for l in body.split("\n")
                     if not (l.startswith(".include") and "/macros/" in l))   # spice_sym_def includes of the hierarchy
    return body.replace("**** begin user architecture code", f".include {os.path.abspath(dut)}\n**** begin user architecture code", 1)

# ------------------------------------------------------------------ running
def conditions(spec, sel):
    sup = spec.get("supplies", [{"vdd": v} for v in (3.0, 3.3, 5.0, 5.5)])
    if sel == "typ":
        return [("typical", 27, s) for s in sup]
    return [(c, t, s) for c in MOS_CORNERS for t in (-40, 27, 125) for s in sup]


def deck(base, spec, case, cond, wdir):
    corner, temp, sup = cond
    t = base
    t = t.replace("sm141064.ngspice typical", f"sm141064.ngspice {corner}")
    t = t.replace("sm141064.ngspice res_typical", f"sm141064.ngspice {RES_FOR[corner]}")
    t = t.replace("sm141064.ngspice moscap_typical", f"sm141064.ngspice {CAP_FOR[corner]}")
    t = re.sub(r"^\.temp .*$", f".temp {temp}", t, flags=re.M)
    p = dict(spec["params"]); p.update(sup); p.update(case.get("params", {}))
    t = re.sub(r"^\.param .*$", ".param " + " ".join(f"{k}={v}" for k, v in p.items()), t, count=1, flags=re.M)
    t = re.sub(r"^\.control.*?^\.endc", lambda m: control(case, wdir), t, count=1, flags=re.S | re.M)
    for pat, rep in case.get("subst", []):       # a case may replace sheet elements in its own deck (e.g. a DC state sweep)
        t = re.sub(pat, rep, t, flags=re.M)
    return t


def sim(text, wdir):
    p = os.path.join(wdir, "deck.spice")
    open(p, "w").write(text)
    r = subprocess.run(["ngspice", "-b", p], cwd=wdir, capture_output=True, text=True, timeout=int(os.environ.get("G2_TIMEOUT", "900")))
    out = r.stdout + r.stderr
    res = {}
    for l in out.split("\n"):
        if l.startswith("RESULT"):
            for kv in l.split()[1:]:
                k, _, v = kv.partition("=")
                try:
                    res[k] = float(v)
                except ValueError:
                    res[k] = None
    return res, out


def run_one(args):
    base, spec, case, cond = args
    with tempfile.TemporaryDirectory() as d:
        res, out = sim(deck(base, spec, case, cond, d), d)
        for f in case.get("wrdata", {}):
            fp = os.path.join(d, f)
            if os.path.exists(fp):
                rows = [list(map(float, l.split())) for l in open(fp) if l.strip() and not l.lstrip().startswith(("t", "#"))]
                res["_" + f] = rows
        if not any(not k.startswith("_") for k in res) and not case.get("wrdata"):
            res["_error"] = "\n".join(l for l in out.split("\n") if re.search(r"rror|too small|abort", l))[:400]
    return res


def run(b, corners="typ", dut=None, jobs=4):
    spec = BLOCKS[b]
    base = netlist(b)
    src = "sheet (xschem netlist of the hierarchy)"
    if dut:
        base = swap_dut(base, b, dut)
        src = f"{dut} (sha256 {hashlib.sha256(open(dut, 'rb').read()).hexdigest()[:16]})"
    conds = conditions(spec, corners)
    work = [(base, spec, case, cond) for cond in conds for case in spec["cases"]
            if case.get("when", lambda c: True)(cond)]
    with concurrent.futures.ThreadPoolExecutor(jobs) as ex:
        outs = list(ex.map(run_one, work))
    R = {}
    for (_, _, case, cond), r in zip(work, outs):
        R.setdefault(key(cond), {})[case["name"]] = r
    rows = [evaluate(chk, R, conds) for chk in spec["checks"]]
    write_results(b, spec, rows, R, conds, corners, src, "_dut" if dut else "")
    return rows


def key(cond):
    c, t, s = cond
    return (c, t, tuple(sorted(s.items())))


def evaluate(chk, R, conds):
    """chk: dict(id, kind S/I/P/R, what, limit (lo, hi), unit, scale, src, per: 'cond' | 'group', fn)"""
    vals = []
    for cond in conds:
        if chk.get("when") and not chk["when"](cond):
            continue
        try:
            v = chk["fn"](R, cond)
        except (KeyError, TypeError, ZeroDivisionError, IndexError) as e:
            v = None
        if v is None:
            vals.append((cond, None)); continue
        for vv in (v if isinstance(v, list) else [v]):
            vals.append((cond, vv))
    lo, hi = chk["limit"]
    sc = chk.get("scale", 1)
    bad = [(c, v) for c, v in vals if v is None or (lo is not None and v * sc < lo) or (hi is not None and v * sc > hi)]
    good = [v * sc for _, v in vals if v is not None]
    return dict(chk=chk, n=len(vals), fails=bad, lo=min(good) if good else None, hi=max(good) if good else None,
                passed=not bad and bool(vals))


def write_results(b, spec, rows, R, conds, corners, src, tag=""):
    os.makedirs(f"{tb_dir(b)}/results", exist_ok=True)
    head = {"S": "spec", "I": "IHP original", "P": "proposed limit", "R": "regression (not a spec)"}
    L = [f"# {b}: block testbench results", "",
         f"Testbench `macros/{spec['dir']}/testbenches/xschem/{b}_tb.sch`; DUT: {src}; conditions: `{corners}` "
         f"({len(conds)}: {'typical 27 C' if corners == 'typ' else 'joint corners x -40 / 27 / 125 C'} x supplies "
         f"{', '.join('/'.join(f'{k} {v}' for k, v in s.items()) for s in spec.get('supplies', [{'vdd': v} for v in (3.0, 3.3, 5.0, 5.5)]))}); "
         f"git {GIT_REF()}.", "",
         f"Rerun: `python3 macros/{spec['dir']}/testbenches/xschem/run_{b}_tb.py --corners {corners}` "
         "(add `--dut <extracted.spice>` for a layout netlist with the same subckt name and ports).", "",
         "**Stand-ins for the neighbours:** " + "; ".join(spec["standins"]) + ".", ""]
    for kind in ("S", "I", "P", "R"):
        sel = [r for r in rows if r["chk"]["kind"] == kind]
        if not sel:
            continue
        L += [f"## {head[kind]} rows", "", "| id | check | limit | min .. max over the runs | runs | result | source |",
              "| --- | --- | --- | --- | --- | --- | --- |"]
        for r in sel:
            c = r["chk"]
            lo, hi = c["limit"]
            lim = ("information" if lo is None and hi is None else f">= {lo:g}" if hi is None else f"<= {hi:g}" if lo is None
                   else f"{lo:g} .. {hi:g}") + f" {c.get('unit', '')}"
            rng = "-" if r["lo"] is None else f"{r['lo']:.4g} .. {r['hi']:.4g}"
            res = ("not run (needs --corners all)" if r["n"] == 0 else "**pass**" if r["passed"]
                   else f"**FAIL** ({len(r['fails'])} of {r['n']})" + (" (known)" if c.get("known") else ""))
            L.append(f"| {c['id']} | {c['what']} | {lim} | {rng} | {r['n']} | {res} | {c['src']} |")
        L.append("")
    fails = [(r["chk"]["id"], f) for r in rows for f in r["fails"]][:40]
    if fails:
        L += ["## Failing runs (first 40)", "", "| id | corner | temp | supplies | value |", "| --- | --- | --- | --- | --- |"]
        for i, (cond, v) in fails:
            c, t, s = cond
            L.append(f"| {i} | {c} | {t} | {' '.join(f'{k}={x}' for k, x in s.items())} | {v if v is None else f'{v:.5g}'} |")
        L.append("")
    errs = [(k, cn, r["_error"]) for k, cases in R.items() for cn, r in cases.items() if r.get("_error")]
    if errs:
        L += ["## Simulator errors", ""] + [f"- {k} {cn}: `{e[:200]}`" for k, cn, e in errs[:10]] + [""]
    open(f"{tb_dir(b)}/results/{b}_tb_{corners}{tag}.md", "w").write("\n".join(L))
    json.dump({repr(k): {cn: {kk: vv for kk, vv in r.items() if not kk.startswith("_")} for cn, r in v.items()}
               for k, v in R.items()}, open(f"{tb_dir(b)}/results/{b}_tb_{corners}{tag}.json", "w"), indent=0)


def write_runner(b):
    spec = BLOCKS[b]
    p = f"{tb_dir(b)}/run_{b}_tb.py"
    open(p, "w").write(f'''#!/usr/bin/env python3
"""Run the block testbench {b}_tb.sch (g2-slot). Options: --corners typ|all (default typ), --dut <netlist.spice>
(replace the block by another netlist, e.g. the extracted layout: same subckt name `{b}` and port order), --jobs N.
Results: results/{b}_tb_<corners>.md / .json next to this script."""
import os, sys
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, "../../../../scripts/g2slot"))
import block_tb
a = sys.argv[1:]
opt = lambda k, d: a[a.index(k) + 1] if k in a else d
rows = block_tb.run("{b}", opt("--corners", "typ"), opt("--dut", None), int(opt("--jobs", "4")))
for r in rows:
    print(("pass" if r["passed"] else "FAIL").ljust(5), r["chk"]["kind"], r["chk"]["id"], r["chk"]["what"])
sys.exit(0 if all(r["passed"] or r["chk"].get("known") or r["chk"]["kind"] == "R" for r in rows) else 1)
''')
    os.chmod(p, 0o755)


if __name__ == "__main__":
    cmd, args = sys.argv[1], sys.argv[2:]
    blocks = [a for a in args if not a.startswith("--") and a in BLOCKS]
    opt = lambda k, d: args[args.index(k) + 1] if k in args else d
    if cmd == "draw":
        for b in blocks or list(BLOCKS):
            print(os.path.relpath(draw(b), xs.ROOT)); write_runner(b)
    elif cmd == "run":
        for b in blocks:
            for r in run(b, opt("--corners", "typ"), opt("--dut", None), int(opt("--jobs", "4"))):
                c = r["chk"]
                rng = "-" if r["lo"] is None else f"{r['lo']:.4g} .. {r['hi']:.4g}"
                print(f"{b:13s} {('n/a' if r['n'] == 0 else 'pass' if r['passed'] else 'FAIL'):4s} [{c['kind']}] {c['id']:10s} {rng:>22s}  {c['what']}")
