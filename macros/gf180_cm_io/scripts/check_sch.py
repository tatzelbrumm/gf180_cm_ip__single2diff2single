# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Round-trip check of a generated xschem sheet against its reference subcircuit, without xschem.

Stand-in for `xschem -n` while the xschem binary cannot run (container without libtcl8.6, 2026-12-01). It
implements xschem's connectivity rules as far as the generated sheets use them: pin position = instance origin +
(flip, rot)-transformed B-5 box centre of the symbol; wire ends and pins that coincide, or a point that lies on a
wire, join; lab_pin / iopin names join nets of the same name. It then writes each device in the symbol's @pinlist
order and compares, device by device (terminal nets and sizes), with the reference .spice, and checks that the
.sym pin order equals the .subckt port order and that the sheet's iopin names equal the .sym pin names.

usage: python3 -I check_sch.py <cell.sch> <cell.sym> <cell.spice>     exit 0 = identical
"""
import os
import re
import sys

LIBS = [os.environ.get("PDK_ROOT", "/foss/pdks") + "/gf180mcuD/libs.tech/xschem",
        "/foss/tools/xschem/share/xschem/xschem_library"]


def find_sym(ref, here):
    for d in [here] + LIBS:
        p = os.path.join(d, ref)
        if os.path.exists(p):
            return p
    raise FileNotFoundError(ref)


def sym_info(path):
    s = open(path).read()
    pins = []
    for m in re.finditer(r'^B 5 ([-\d.e]+) ([-\d.e]+) ([-\d.e]+) ([-\d.e]+) \{([^}]*)\}', s, re.M):
        x1, y1, x2, y2 = map(float, m.group(1, 2, 3, 4))
        a = dict(re.findall(r'(\w+)=(\S+)', m.group(5)))
        pins.append((a.get("name"), (x1 + x2) / 2, (y1 + y2) / 2))
    return pins


def xform(x, y, rot, flip):
    if flip:
        x = -x
    for _ in range(rot % 4):
        x, y = -y, x
    return x, y


def parse_sch(path):
    s = open(path).read()
    insts, wires = [], []
    for m in re.finditer(r'^C \{([^}]*)\} ([-\d.]+) ([-\d.]+) (\d) (\d) \{(.*?)\}\s*$', s, re.M | re.S):
        props = dict(re.findall(r'(\w+)=([^\s]+)', m.group(6)))
        insts.append((m.group(1), float(m.group(2)), float(m.group(3)), int(m.group(4)), int(m.group(5)), props))
    for m in re.finditer(r'^N ([-\d.]+) ([-\d.]+) ([-\d.]+) ([-\d.]+) \{', s, re.M):
        wires.append(tuple(map(float, m.groups())))
    return insts, wires


class UF:
    def __init__(self):
        self.p = {}

    def f(self, a):
        self.p.setdefault(a, a)
        while self.p[a] != a:
            self.p[a] = self.p[self.p[a]]
            a = self.p[a]
        return a

    def u(self, a, b):
        self.p[self.f(a)] = self.f(b)


def netlist_sch(sch):
    here = os.path.dirname(os.path.abspath(sch))
    insts, wires = parse_sch(sch)
    uf = UF()
    pts = []
    for x1, y1, x2, y2 in wires:
        uf.u(("pt", x1, y1), ("pt", x2, y2))
        pts += [(x1, y1), (x2, y2)]
    devpins, labels = [], {}
    for sym, x, y, rot, flip, props in insts:
        pins = sym_info(find_sym(sym, here))
        for name, px, py in pins:
            dx, dy = xform(px, py, rot, flip)
            pt = (round(x + dx, 3), round(y + dy, 3))
            pts.append(pt)
            if os.path.basename(sym) in ("lab_pin.sym", "iopin.sym", "ipin.sym", "opin.sym"):
                labels.setdefault(props["lab"], []).append(pt)
            else:
                devpins.append((props["name"], sym, name, pt, props))
    for x, y in set(pts):           # a point on a wire joins it
        for x1, y1, x2, y2 in wires:
            if (x1 == x2 == x and min(y1, y2) <= y <= max(y1, y2)) or (y1 == y2 == y and min(x1, x2) <= x <= max(x1, x2)):
                uf.u(("pt", x, y), ("pt", x1, y1))
    for lab, ps in labels.items():
        for p in ps:
            uf.u(("pt",) + p, ("lab", lab))
    root_name = {}
    for lab in labels:
        r = uf.f(("lab", lab))
        if r in root_name and root_name[r] != lab:
            raise SystemExit(f"labels {root_name[r]} and {lab} are joined")
        root_name[r] = lab
    devs = {}
    for name, sym, pin, pt, props in devpins:
        r = uf.f(("pt",) + pt)
        devs.setdefault(name, dict(sym=sym, props=props, pins={}))["pins"][pin] = root_name.get(r, f"?{r}")
    ports = [lab for sym, x, y, rot, flip, p in insts if os.path.basename(sym) == "iopin.sym" for lab in [p["lab"]]]
    return devs, ports


def parse_spice(path):
    txt = re.sub(r"\n\+", " ", open(path).read())
    sub, devs = None, {}
    for line in txt.splitlines():
        if line.startswith(".subckt"):
            sub = line.split()[2:]
        elif line[:1] in ("X", "D"):
            t = line.split()
            name = t[0][1:] if t[0][0] == "X" else t[0]
            model = next(w for w in t[1:] if "_" in w and "=" not in w)
            i = t.index(model)
            params = dict(re.findall(r"(\w+)=('[^']*'|\S+)", " ".join(t[i + 1:])))
            devs[name] = dict(model=model, nets=t[1:i], params=params)
    return sub, devs


PINLIST = {"nfet_06v0_dss": ["D", "G", "S", "B"], "pfet_06v0_dss": ["D", "G", "S", "B"],
           "ppolyf_u": ["M", "P", "B"], "diode_nd2ps_06v0": ["p", "m"], "diode_pd2nw_06v0": ["p", "m"]}
SIZE_KEYS = {"nfet_06v0_dss": [("L", "L"), ("W", "W"), ("nf", "nf"), ("ad", "ad"), ("as", "as"), ("pd", "pd"),
                               ("ps", "ps"), ("d_sab", "d_sab"), ("s_sab", "s_sab"), ("m", "m")],
             "ppolyf_u": [("W", "r_width"), ("L", "r_length"), ("m", "m")]}
SIZE_KEYS["pfet_06v0_dss"] = SIZE_KEYS["nfet_06v0_dss"]


def main(sch, sym, spice):
    errs = []
    sdevs, sports = netlist_sch(sch)
    sub, rdevs = parse_spice(spice)
    sympins = [p[0] for p in sym_info(sym)]
    if sympins != sub:
        errs.append(f"symbol pin order {sympins} != .subckt ports {sub}")
    if sports != sub:
        errs.append(f"sheet iopin order {sports} != .subckt ports {sub}")
    if set(sdevs) != set(rdevs):
        errs.append(f"device names differ: only in sheet {sorted(set(sdevs) - set(rdevs))}, "
                    f"only in netlist {sorted(set(rdevs) - set(sdevs))}")
    for name in sorted(set(sdevs) & set(rdevs)):
        s, r = sdevs[name], rdevs[name]
        model = s["props"].get("model")
        if model != r["model"]:
            errs.append(f"{name}: model {model} != {r['model']}")
            continue
        nets = [s["pins"].get(p, "?") for p in PINLIST[model]]
        if nets != r["nets"]:
            errs.append(f"{name}: nets {nets} != {r['nets']}")
        for sk, rk in SIZE_KEYS.get(model, []):
            if s["props"].get(sk) != r["params"].get(rk):
                errs.append(f"{name}: {sk}={s['props'].get(sk)} != {rk}={r['params'].get(rk)}")
        if model.startswith("diode"):
            area = f"'{s['props']['r_w']} * {s['props']['r_l']} '"
            if r["params"].get("area") != area:
                errs.append(f"{name}: area {area} != {r['params'].get('area')}")
    print(f"{os.path.basename(sch)}: {len(sdevs)} devices in sheet, {len(rdevs)} in {os.path.basename(spice)}, "
          f"{len(sub)} ports; {'IDENTICAL' if not errs else str(len(errs)) + ' DIFFERENCES'}")
    for e in errs:
        print("  " + e)
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:4]))
