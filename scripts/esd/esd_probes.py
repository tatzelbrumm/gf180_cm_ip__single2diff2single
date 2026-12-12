#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""ngspice evaluation script for the ESD decks (task V, row 8): peak device stresses of every device of a DUT netlist.

ngspice cannot save device quantities by wildcard, so the device list comes from the DUT netlist itself. The ESD
testbenches (macros/<pad>/verification/cace/templates/*_tb_esd_*.sch) call this script from their .control block,
after the transient, with the netlist CACE simulates (schematic or extracted), and then `source` the script it
writes. The evaluation itself runs in ngspice on the simulated waveforms; this script only writes the expressions.

Needs in the testbench: `.options savecurrents` and `save all` (node voltages and device currents), and the DUT
instantiated as `xdut` with each port on a net of the same name.

Per device (written in netlist order to <devices.csv>; its header line and the device columns come from this
script, the peak values are appended by ngspice):
  MOSFET (X... nfet_* / pfet_*): vox = peak over time of max(|Vg-Vs|, |Vg-Vd|, |Vg-Vb|) at the inner device m0;
          for the *_dss devices the inner drain and source are the nodes d1 / s1 behind the salicide-block
          resistors. vds = peak |Vd-Vs| (outer terminals). id = peak current at the outer terminals: for *_dss
          devices the larger of the drain-side and the source-side terminal currents, each the sum of the
          salicide-block resistor's current and its junction diode's current (extracted netlists put the
          3.78 um block on either side); for other MOSFETs the channel current of m0 (junction currents of
          plain MOSFETs are not available as vectors). jd = id / (w * nf * m) in mA/um.
  MOS capacitor (cap_nmos_* / cap_pmos_*): vox = peak |V1-V2|.
  diode (D... diode_*): vr = peak reverse voltage, id = peak |Id|, jd = id / finger length in mA/um, the length
          taken as the long side of the rectangle with the given area and perimeter (pj).
Aggregates set as ngspice variables for the testbench's CACE echo line:
  vox_core  max vox over MOSFETs that are not *_dss          vox_esd  max vox over *_dss MOSFETs
  vox_cap   max vox over MOS capacitors                       vds_esd  max vds over *_dss MOSFETs
  jd_esd    max jd over *_dss MOSFETs (mA/um)                 jd_dio   max jd over diodes (mA/um)
(each 0 when the class is empty).

usage: esd_probes.py <DUT netlist> <DUT subckt> <out.cir> <devices.csv>
"""
import math
import re
import sys

SUFFIX = {"t": 1e12, "g": 1e9, "meg": 1e6, "k": 1e3, "m": 1e-3, "u": 1e-6, "n": 1e-9, "p": 1e-12, "f": 1e-15}


def num(tok, default=None):
    """SPICE number with suffix; quoted expressions are evaluated when they are plain arithmetic"""
    if tok is None:
        return default
    t = tok.strip().strip("'").strip('"').lower()
    m = re.fullmatch(r"([-+]?\d*\.?\d+(?:e[-+]?\d+)?)(meg|[tgkmunpf])?[a-z]*", t)
    if m:
        return float(m.group(1)) * SUFFIX.get(m.group(2) or "", 1.0)
    try:  # e.g. '20u * 1u' or 2*1u + 2*20u
        expr = re.sub(r"(\d*\.?\d+(?:e[-+]?\d+)?)(meg|[tgkmunpf])\b",
                      lambda mm: f"({mm.group(1)}*{SUFFIX[mm.group(2)]})", t)
        if re.fullmatch(r"[0-9eE.+\-*/() ]+", expr):
            return float(eval(expr, {"__builtins__": {}}))
    except Exception:
        pass
    return default


def read_lines(path):
    out = []
    for raw in open(path, errors="replace"):
        line = raw.rstrip("\n")
        if not line.strip() or line.lstrip().startswith("*"):
            continue
        line = line.split(";")[0] if line.lstrip()[:1] != "." else line
        if line.startswith("+") and out:
            out[-1] += " " + line[1:]
        else:
            out.append(line)
    return out


def tokens(line):
    """split a netlist line, keeping quoted parameter values ('a * b') in one token"""
    toks, cur, q = [], "", None
    for ch in line:
        if q:
            cur += ch
            if ch == q:
                q = None
        elif ch in "'\"":
            cur += ch
            q = ch
        elif ch.isspace():
            if cur:
                toks.append(cur)
                cur = ""
        else:
            cur += ch
    if cur:
        toks.append(cur)
    # join "name = value" written with blanks
    j = []
    for t in toks:
        if j and (t == "=" or j[-1].endswith("=")):
            j[-1] += t
        elif j and t.startswith("=") and len(t) > 1:
            j[-1] += t
        else:
            j.append(t)
    return j


def parse(path):
    subckts, cur = {}, None
    for line in read_lines(path):
        t = tokens(line)
        k = t[0].lower()
        if k == ".subckt":
            ports = [x for x in t[2:] if "=" not in x]
            cur = subckts[t[1].lower()] = {"ports": [p.lower() for p in ports], "elems": []}
        elif k == ".ends":
            cur = None
        elif cur is not None and not k.startswith("."):
            cur["elems"].append(t)
    return subckts


def params(toks):
    p = {}
    for x in toks:
        if "=" in x:
            a, b = x.split("=", 1)
            p[a.lower()] = b
    return p


def flatten(subckts, top, devices, prefix="xdut", netmap=None):
    sc = subckts[top]
    netmap = netmap if netmap is not None else {p: p for p in sc["ports"]}

    def net(n):
        n = n.lower()
        if n in ("0", "gnd!"):
            return "0"
        return netmap.get(n, f"{prefix}.{n}")

    for t in sc["elems"]:
        name = t[0].lower()
        kind = name[0]
        pos = [x for x in t[1:] if "=" not in x]
        prm = params(t[1:])
        if kind == "x":
            model = pos[-1].lower()
            nodes = [net(n) for n in pos[:-1]]
            path = f"{prefix}.{name}"
            if model in subckts:
                flatten(subckts, model, devices, path, dict(zip(subckts[model]["ports"], nodes)))
            elif re.match(r"[np]fet_", model):
                d, g, s, b = nodes[:4]
                dss = model.endswith("_dss")
                w, nf, m = num(prm.get("w"), 0.0), num(prm.get("nf"), 1.0), num(prm.get("m"), 1.0)
                if dss:
                    # SAB resistor subckt: node 1 = outer terminal, 2 = inner, 3 = bulk; its diode d1 runs from the
                    # outer terminal to the bulk (pplus, PMOS) or from the bulk to the outer terminal (nplus, NMOS)
                    sg = "+" if model.startswith("pfet") else "-"
                    cur = [f"(@b.{path}.{r}.brb[i] {sg} @d.{path}.{r}.d1[id])" for r in ("xr1", "xr2")]
                else:
                    cur = [f"@m.{path}.m0[id]"]
                devices.append({"cls": "esd" if dss else "core", "kind": "mos", "name": path, "model": model,
                                "d": d, "g": g, "s": s, "b": b,
                                "di": f"{path}.d1" if dss else d, "si": f"{path}.s1" if dss else s,
                                "i": cur, "wtot": w * nf * m,
                                "size": f"w={prm.get('w')} l={prm.get('l')} nf={prm.get('nf', '1')} m={prm.get('m', '1')}"})
            elif re.match(r"cap_[np]mos_", model):
                devices.append({"cls": "cap", "kind": "cap", "name": path, "model": model, "n1": nodes[0],
                                "n2": nodes[1], "size": f"c_width={prm.get('c_width')} c_length={prm.get('c_length')}"})
        elif kind == "d":
            a, c, model = net(pos[0]), net(pos[1]), pos[2].lower()
            area, pj = num(prm.get("area"), 0.0), num(prm.get("pj"), 0.0)
            # long side of the rectangle with this area and perimeter: s = pj/2, x = (s + sqrt(s^2 - 4 area)) / 2
            s = pj / 2.0
            disc = s * s - 4.0 * area
            length = (s + math.sqrt(disc)) / 2.0 if disc >= 0 and s > 0 else (math.sqrt(area) if area > 0 else 0.0)
            m = num(prm.get("m"), 1.0)
            # ngspice names an element inside a subcircuit <letter>.<instance path>.<name>
            path = f"{name[0]}.{prefix}.{name}" if prefix else name
            devices.append({"cls": "dio", "kind": "dio", "name": f"{prefix}.{name}", "model": model, "a": a, "c": c,
                            "i": f"@{path}[id]", "len": length * m,
                            "size": f"area={prm.get('area')} pj={prm.get('pj')} m={prm.get('m', '1')}"})
    return devices


def v(n):
    return "0" if n == "0" else f"v({n})"


def main():
    netlist, top, out, csv = sys.argv[1:5]
    subckts = parse(netlist)
    devs = flatten(subckts, top.lower(), [])
    L = ["* ESD device stress evaluation, written by scripts/esd/esd_probes.py from " + netlist, ".control"]
    agg = {k: [] for k in ("vox_core", "vox_esd", "vox_cap", "vds_esd", "jd_esd", "jd_dio")}
    with open(csv, "w") as f:
        f.write("idx,class,device,model,size,vox_V,vds_or_vr_V,id_A,jd_mA_per_um\n")
    for k, d in enumerate(devs):
        p = f"e{k}"
        if d["kind"] == "mos":
            L += [f"let {p}a = vecmax(abs({v(d['g'])} - {v(d['si'])}))",
                  f"let {p}b = vecmax(abs({v(d['g'])} - {v(d['di'])}))",
                  f"let {p}c = vecmax(abs({v(d['g'])} - {v(d['b'])}))",
                  f"let {p}ab = ({p}a + {p}b + abs({p}a - {p}b)) / 2",
                  f"let {p}vox = ({p}ab + {p}c + abs({p}ab - {p}c)) / 2",
                  f"let {p}vds = vecmax(abs({v(d['d'])} - {v(d['s'])}))",
                  f"let {p}id = vecmax(abs({d['i'][0]}))"]
            if len(d["i"]) > 1:
                L += [f"let {p}is = vecmax(abs({d['i'][1]}))",
                      f"let {p}id = ({p}id + {p}is + abs({p}id - {p}is)) / 2"]
            L += [f"let {p}jd = {p}id / {d['wtot'] * 1e6:.6g} * 1000"]
            agg["vox_esd" if d["cls"] == "esd" else "vox_core"].append(f"{p}vox")
            if d["cls"] == "esd":
                agg["vds_esd"].append(f"{p}vds")
                agg["jd_esd"].append(f"{p}jd")
            L.append(f"echo {k},{d['cls']},{d['name']},{d['model']},{d['size']},$&{p}vox,$&{p}vds,$&{p}id,$&{p}jd >> {csv}")
        elif d["kind"] == "cap":
            L += [f"let {p}vox = vecmax(abs({v(d['n1'])} - {v(d['n2'])}))"]
            agg["vox_cap"].append(f"{p}vox")
            L.append(f"echo {k},{d['cls']},{d['name']},{d['model']},{d['size']},$&{p}vox,,, >> {csv}")
        else:
            L += [f"let {p}vr = vecmax({v(d['c'])} - {v(d['a'])})",
                  f"let {p}id = vecmax(abs({d['i']}))",
                  f"let {p}jd = {p}id / {max(d['len'], 1e-12) * 1e6:.6g} * 1000"]
            agg["jd_dio"].append(f"{p}jd")
            L.append(f"echo {k},{d['cls']},{d['name']},{d['model']},{d['size']},,$&{p}vr,$&{p}id,$&{p}jd >> {csv}")
    for name, items in agg.items():
        L.append(f"let {name} = 0")
        for it in items:
            L.append(f"let {name} = ({name} + {it} + abs({name} - {it})) / 2")
    L += [f"echo esd_probes: {len(devs)} devices ({sum(d['kind'] == 'mos' for d in devs)} MOS, "
          f"{sum(d['kind'] == 'cap' for d in devs)} MOS caps, {sum(d['kind'] == 'dio' for d in devs)} diodes)", ".endc"]
    open(out, "w").write("\n".join(L) + "\n")
    print(f"esd_probes: {len(devs)} devices from {netlist}", file=sys.stderr)


if __name__ == "__main__":
    main()
