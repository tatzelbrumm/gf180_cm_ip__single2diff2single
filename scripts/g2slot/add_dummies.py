"""Layout dummies on the sheets (owner decision 4, 2026-12-03: "dummies go on the sheets"; list:
docs/migration/l2-slot/S16_CORE_PARTITION.md section 4 on claude/l2-slot @ e8299413; gate-line end dummies take the
gate net (owner); the F row ends of vref_s2d_rb (DFLD) were removed by the owner and are not added).

Each sheet gets one dashed frame "[D] layout dummies" in free space, added to the sheet as it is (nothing else is
redrawn), and the same devices are appended to its source netlist, so the sheet / source compare stays meaningful.
PMOS dummies with D = S = B are drawn with wires (one wire through S, B, D; a common rail; a gate bus); NMOS dummies,
whose bulk differs from D / S, get short labelled stubs.
Usage: add_dummies.py [sheet ...]   (idempotent: a sheet that already has its [D] frame is left alone)"""
import os, re, shutil, sys
sys.path.insert(0, os.path.dirname(__file__))
import xs

PROPS = """L={L}
W={W}
nf={nf}
m=1
ad="'int((nf+1)/2) * W/nf * 0.18u'"
pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'"
as="'int((nf+2)/2) * W/nf * 0.18u'"
ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'"
nrd="'0.18u / W'"
nrs="'0.18u / W'"
sa=0
sb=0
sd=0
model={model}
spiceprefix=X"""

# rows of dummies: (kind, y, x0, pitch, [(name, W, L, nf, D, G, S, B, source-netlist W / L expressions)])
SPEC = {
    "oa_core_pd": dict(
        sch="macros/oa_core_pd/schematic/xschem/oa_core_pd.sch",
        src="macros/oa_core_pd/netlist/source/oa_core_pd.spice",
        frame=(1000, -440, 1800, -90),
        title="[D] layout dummies (owner 2026-12-03, S16_CORE_PARTITION section 4)",
        sub=["DMPL, DMPR: pmos_oa_core_mirror end dummies (XDEL / XDER), W 4 L 4 nf 4, gate on vpg; DP0: P0's partner finger, D = G = S = vpg (continuous gate bar)",
             "DN0, DN1: M10 / M11 row ends, W 5 L 2, gate vnc, D = S = vres; DT0, DT1: MCS / MCL row ends, W 1 L 17.5, all on vbr"],
        rows=[("pmos_rail", -330, 1060, 120, [
                  ("DMPL", "4u", "4u", 4, "vdd", "vpg", "vdd", "vdd", "{wpu}", "{lpm}"),
                  ("DMPR", "4u", "4u", 4, "vdd", "vpg", "vdd", "vdd", "{wpu}", "{lpm}")]),
              ("labels", -330, 1620, 0, [
                  ("DP0", "4u", "4u", 1, "vpg", "vpg", "vpg", "vdd", "{wpu}", "{lpm}")]),
              ("nmos_labels", -170, 1080, 200, [
                  ("DN0", "5u", "2u", 1, "vres", "vnc", "vres", "vss", "{wnu}", "{lnm}"),
                  ("DN1", "5u", "2u", 1, "vres", "vnc", "vres", "vss", "{wnu}", "{lnm}"),
                  ("DT0", "1u", "17.5u", 1, "vbr", "vbr", "vbr", "vss", "{wcl/2}", "{lcl}"),
                  ("DT1", "1u", "17.5u", 1, "vbr", "vbr", "vbr", "vss", "{wcl/2}", "{lcl}")])]),
    "bias_dist_pd": dict(
        sch="macros/bias_dist_pd/schematic/xschem/bias_dist_pd.sch",
        src="macros/bias_dist_pd/netlist/source/bias_dist_pd.spice",
        frame=None, title="[D] layout dummies (owner 2026-12-03, S16_CORE_PARTITION section 4)",
        sub=["DPOL, DPOR: pmos_dist_oa_mirror end dummies (XDEL / XDER), W 4 L 4 nf 4, gate on vpg_oa",
             "DPBL, DPBR: pmos_dist_bg_mirror end dummies (XDEL / XDER), W 4 L 4 nf 4, gate on vpg_bg"],
        rows=[("pmos_rail", None, None, 120, [
                  (f"DPO{i}", "4u", "4u", 4, "vdd", "vpg_oa", "vdd", "vdd", "{wpu}", "{lpm}") for i in "LR"]),
              ("pmos_rail", None, None, 120, [
                  (f"DPB{i}", "4u", "4u", 4, "vdd", "vpg_bg", "vdd", "vdd", "{wpu}", "{lbo}") for i in "LR"])]),
    "bg_core_pd": dict(
        sch="macros/bg_core_pd/schematic/xschem/bg_core_pd.sch",
        src="macros/bg_core_pd/netlist/source/bg_core_pd.spice",
        frame=None, title="[D] layout dummies (owner 2026-12-03; l2-slot BACKANNOTATION.md, l1-nmos-arrays bg_npair_slot)",
        sub=["DNP0, DNP1: NA / NB pair end fingers (bg_npair_slot), W 5 L 10, gate on g, D = S = B = vss",
             "DR0..3: bg_res dummy stripes, ppolyf_u_1k_6p0 1 x 7.90 um, all terminals on vss",
             "DPL, DPR: pmos_bg_mirror end dummies (XDEL / XDER, l1-pmos-arrays c33b0ab6), W 4 L 4 nf 4, gate on vpg"],
        rows=[("pmos_rail", None, None, 120, [
                  (f"DP{i}", "4u", "4u", 4, "vdd", "vpg", "vdd", "vdd", "4u", "{lpm}") for i in "LR"]),
              ("nmos_rail", None, None, 120, [
                  (f"DNP{i}", "5u", "10u", 1, "vss", "g", "vss", "vss", "{wn/2}", "{lnp}") for i in range(2)]),
              ("res_rail", None, None, 120, [
                  (f"DR{i}", "1e-6", "7.9e-6", 1, "vss", None, "vss", "vss", "{rw}", "7.9u") for i in range(4)])]),
    "vcm_rb": dict(
        sch="macros/pad_ref_rb/schematic/xschem/vcm_rb.sch",
        src="macros/pad_ref_rb/netlist/source/pad_ref_rb.spice",
        frame=None, title="[D] layout dummies (owner 2026-12-03; l2-slot BACKANNOTATION.md)",
        sub=["DRV0..3: l2s_rvcm dummy stripes, ppolyf_u_1k_6p0 1 x 7.90 um, all terminals on vss"],
        rows=[("res_rail", None, None, 120, [
                  (f"DRV{i}", "1e-6", "7.9e-6", 1, "vss", None, "vss", "vss", "1u", "7.9u") for i in range(4)])]),
}


def _extent(path):
    xs_, ys_ = [], []
    for l in open(path):
        if l.startswith("N "):
            a = l.split(); xs_ += [float(a[1]), float(a[3])]; ys_ += [float(a[2]), float(a[4])]
        elif l.startswith("P "):        # frames drawn on the sheet
            v = [float(t) for t in l.split("{")[0].split()[3:]]
            xs_ += v[0::2]; ys_ += v[1::2]
        elif l.startswith("C {") and "title.sym" not in l:
            m = re.match(r"C \{[^}]*\} ([-\d.]+) ([-\d.]+)", l)
            xs_.append(float(m.group(1))); ys_.append(float(m.group(2)))
    return min(xs_), max(xs_), min(ys_), max(ys_)


class Out:
    def __init__(self):
        self.L, self.n = [], 0

    def w(self, x1, y1, x2, y2, lab):
        self.L.append(f"N {x1:g} {y1:g} {x2:g} {y2:g} {{lab={lab}}}")

    def lab(self, x, y, net, flip):
        self.n += 1
        self.L.append(f"C {{devices/lab_pin.sym}} {x:g} {y:g} 0 {flip} {{name=ld{self.n}\nsig_type=std_logic\nlab={net}}}")

    def res(self, d, x, y):
        self.L.append(f"C {{symbols/ppolyf_u_1k_6p0.sym}} {x:g} {y:g} 0 0 {{name={d[0]}\nW={d[1]}\nL={d[2]}\n"
                      "model=ppolyf_u_1k_6p0\nspiceprefix=X\nm=1}")

    def mos(self, d, x, y):
        name, W, L, nf, D, G, S, B = d[:8]
        sym = "symbols/pfet_06v0.sym" if B == "vdd" else "symbols/nfet_06v0.sym"
        model = "pfet_06v0" if B == "vdd" else "nfet_06v0"
        self.L.append(f"C {{{sym}}} {x:g} {y:g} 0 0 {{name={name}\n" + PROPS.format(L=L, W=W, nf=nf, model=model) + "}")


def draw_rows(o, rows):
    for kind, y, x0, pitch, devs in rows:
        if kind == "pmos_rail":          # D = S = B = rail, G = gate net; pfet: S (20,-30) top, B (20,0), D (20,30)
            rail, gate = devs[0][4], devs[0][5]
            xs_ = [x0 + pitch * i for i in range(len(devs))]
            for d, x in zip(devs, xs_):
                o.mos(d, x, y)
                o.w(x + 20, y - 60, x + 20, y + 30, rail)          # rail stub through S, B and D
                o.w(x - 20, y, x - 20, y + 60, gate)               # gate stub down to the gate bus
            o.w(xs_[0] - 20, y - 60, xs_[-1] + 20, y - 60, rail)   # rail
            o.w(xs_[0] - 40, y + 60, xs_[-1] - 20, y + 60, gate)   # gate bus
            o.lab(xs_[0] - 20, y - 60, rail, 0)
            o.lab(xs_[0] - 40, y + 60, gate, 0)
        elif kind == "nmos_rail":        # D = S = B = rail, G = gate net; nfet: D (20,-30) top, B (20,0), S (20,30)
            rail, gate = devs[0][4], devs[0][5]
            xs_ = [x0 + pitch * i for i in range(len(devs))]
            for d, x in zip(devs, xs_):
                o.mos(d, x, y)
                o.w(x + 20, y - 30, x + 20, y + 60, rail)          # rail stub through D, B and S
                o.w(x - 20, y, x - 20, y - 60, gate)               # gate stub up to the gate bus
            o.w(xs_[0] - 20, y + 60, xs_[-1] + 20, y + 60, rail)
            o.w(xs_[0] - 40, y - 60, xs_[-1] - 20, y - 60, gate)
            o.lab(xs_[0] - 20, y + 60, rail, 0)
            o.lab(xs_[0] - 40, y - 60, gate, 0)
        elif kind == "res_rail":         # all three terminals on one net; ppolyf: P (0,-30), M (0,30), B (-20,0)
            net = devs[0][4]
            xs_ = [x0 + pitch * i for i in range(len(devs))]
            for d, x in zip(devs, xs_):
                o.res(d, x, y)
                o.w(x, y - 30, x, y - 60, net)
                o.w(x, y + 30, x, y + 60, net)
                o.w(x - 20, y, x - 20, y + 60, net)
            o.w(xs_[0] - 20, y + 60, xs_[-1] + 40, y + 60, net)
            o.w(xs_[0], y - 60, xs_[-1] + 40, y - 60, net)
            o.w(xs_[-1] + 40, y - 60, xs_[-1] + 40, y + 60, net)
            o.lab(xs_[0] - 20, y + 60, net, 0)
        elif kind == "pmos_off":         # P0's partner: G = S = B = vdd, D = vpg
            d = devs[0]; x = x0
            o.mos(d, x, y)
            o.w(x + 20, y - 60, x + 20, y, d[6])                   # S and B on vdd
            o.w(x - 20, y - 60, x + 20, y - 60, d[6])
            o.w(x - 20, y - 60, x - 20, y, d[5])                   # gate up to the same rail
            o.w(x + 20, y + 30, x + 20, y + 60, d[4])
            o.lab(x + 20, y - 60, d[6], 1)
            o.lab(x + 20, y + 60, d[4], 1)
        elif kind in ("nmos_labels", "labels"):   # labelled stubs; nfet D (20,-30) / S (20,30), pfet the reverse
            for i, d in enumerate(devs):
                x = x0 + pitch * i
                o.mos(d, x, y)
                top, bot = (d[4], d[6]) if d[7] != "vdd" else (d[6], d[4])
                o.w(x + 20, y - 30, x + 20, y - 50, top); o.lab(x + 20, y - 50, top, 1)
                o.w(x + 20, y + 30, x + 20, y + 50, bot); o.lab(x + 20, y + 50, bot, 1)
                o.w(x - 20, y, x - 40, y, d[5]); o.lab(x - 40, y, d[5], 0)
                o.w(x + 20, y, x + 50, y, d[7]); o.lab(x + 50, y, d[7], 1)


def add(cell):
    sp = SPEC[cell]
    sch, src = f"{xs.ROOT}/{sp['sch']}", f"{xs.ROOT}/{sp['src']}"
    text = open(sch).read()
    if "[D] layout dummies" in text:
        print(cell, "already has its [D] frame; left alone"); return None
    before = xs.xschem_netlist(sch)
    keep = f"{xs.ROOT}/docs/migration/g2-slot/results/dummies"
    os.makedirs(keep, exist_ok=True)
    shutil.copy(before, f"{keep}/{cell}_before.spice")
    rows = sp["rows"]
    if sp["frame"] is None:              # right of the existing drawing, near its top
        x0, x1, y0, y1 = _extent(sch)
        fx0, fy0 = x1 + 160, y0 + 120
        new = [(kind, fy0 + 140 + 200 * i, fx0 + 120, pitch, devs) for i, (kind, _, _, pitch, devs) in enumerate(rows)]
        rows = new
        sp["frame"] = (fx0, fy0, fx0 + 120 + 120 * max(len(r[4]) for r in rows) + 40, fy0 + 140 + 200 * (len(rows) - 1) + 120)
    o = Out()
    fx0, fy0, fx1, fy1 = sp["frame"]
    o.L.append(f"P 10 5 {fx0} {fy0} {fx1} {fy0} {fx1} {fy1} {fx0} {fy1} {fx0} {fy0} {{dash=6}}")
    n = len(sp["sub"])                   # caption block grows upwards with its line count
    o.L.append(f"T {{{sp['title']}}} {fx0 + 5} {fy0 - 30 - 18 * n} 0 0 0.3 0.3 {{layer=10}}")
    for i, t in enumerate(sp["sub"]):
        o.L.append(f"T {{{t}}} {fx0 + 5} {fy0 - 22 - 18 * (n - i - 1)} 0 0 0.2 0.2 {{layer=10}}")
    draw_rows(o, rows)
    # the sheet's own note "No dummies." becomes a pointer to the frame
    text = text.replace(" No dummies.}", " Layout dummies: frame [D].}")
    open(sch, "w").write(text.rstrip("\n") + "\n" + "\n".join(o.L) + "\n")
    # source netlist: the same devices, before .ends of the cell
    s = open(src).read()
    lines = ["* layout dummies (owner decision 4, 2026-12-03; S16_CORE_PARTITION.md section 4): gate-line end dummies on the gate net"]
    for kind, _, _, _, devs in rows:
        for name, W, L, nf, D, G, S, B, we, le in devs:
            if kind == "res_rail":
                lines.append(f"X{name} {D} {S} {B} ppolyf_u_1k_6p0 r_width={we} r_length={le}")
                continue
            model = "pfet_06v0" if B == "vdd" else "nfet_06v0"
            lines.append(f"X{name} {D} {G} {S} {B} {model} W={we} L={le} nf={nf}")
    s = re.sub(rf"^\.ends {cell}\b", "\n".join(lines) + f"\n.ends {cell}", s, count=1, flags=re.M)
    open(src, "w").write(s)
    after = xs.xschem_netlist(sch)
    shutil.copy(after, f"{keep}/{cell}_after.spice")
    return xs.compare(sch, src, cell)


if __name__ == "__main__":
    for c in sys.argv[1:] or list(SPEC):
        r = add(c)
        if r is not None:
            print(f"{c}: MISMATCHES {len(r)}", r[:6])
