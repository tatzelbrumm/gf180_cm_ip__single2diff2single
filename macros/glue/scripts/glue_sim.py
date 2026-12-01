# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Small ngspice helper for the glue library testbenches (macros/glue/<cell>/testbenches/spice/run_*.py).

- models(corner): the PDK model includes (sm141064.ngspice of the installed PDK, common rules section 3)
- run(deck, name, workdir): writes <name>.spice, runs `ngspice -b`, returns (log text, {wrdata file: rows})
- meas(log, key): reads a .meas / print result "key = value" from the log
- pmap(fn, jobs): runs jobs in parallel processes

Corners, temperatures and supplies of the common rules: CORNERS, TEMPS, VDDS.
"""
import os, re, subprocess, multiprocessing

PDK_ROOT = os.environ.get("PDK_ROOT", "/foss/pdks")
PDK = os.environ.get("PDK", "gf180mcuD")
NGDIR = os.path.join(PDK_ROOT, PDK, "libs.tech", "ngspice")
CORNERS = ["typical", "ff", "ss", "fs", "sf"]
TEMPS = [-40, 27, 125]
VDDS = [3.0, 3.3, 5.0, 5.5]
GLUE = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
STDCELLS = os.path.join(PDK_ROOT, PDK, "libs.ref", "gf180mcu_as_sc_mcu7t3v3", "spice", "gf180mcu_as_sc_mcu7t3v3.spice")


def models(corner="typical"):
    """FET corner plus the diode section of the same direction (the Avalon diode_2 cell needs diode models)."""
    dio = {"ff": "diode_ff", "ss": "diode_ss"}.get(corner, "diode_typical")
    return (f".include {NGDIR}/design.ngspice\n"
            f".lib {NGDIR}/sm141064.ngspice {corner}\n"
            f".lib {NGDIR}/sm141064.ngspice {dio}\n")


def netlist(cell):
    """Schematic netlist of a glue cell as written by `make magic-lvs-netlist` (xschem)."""
    p = os.path.join(GLUE, cell, "netlist", "schematic", f"{cell}_magic.spice")
    if not os.path.exists(p):
        raise SystemExit(f"{p} missing: run `make magic-lvs-netlist` in macros/glue/{cell} first")
    return p


def run(deck, name, workdir):
    os.makedirs(workdir, exist_ok=True)
    sp = os.path.join(workdir, name + ".spice")
    with open(sp, "w") as f:
        f.write(deck)
    r = subprocess.run(["ngspice", "-b", name + ".spice"], cwd=workdir, capture_output=True, text=True, timeout=900)
    log = r.stdout + r.stderr
    with open(os.path.join(workdir, name + ".log"), "w") as f:
        f.write(log)
    if r.returncode != 0 or "Error" in log and "simulation(s) aborted" in log:
        raise RuntimeError(f"ngspice failed for {sp}, see {name}.log")
    data = {}
    for fn in os.listdir(workdir):
        if fn.startswith(name + ".") and fn.endswith(".dat"):
            rows = []
            for line in open(os.path.join(workdir, fn)):
                try:
                    rows.append([float(x) for x in line.split()])
                except ValueError:
                    pass
            data[fn[len(name) + 1:-4]] = rows
    return log, data


def meas(log, key):
    m = re.search(r"^\s*" + re.escape(key.lower()) + r"\s*=\s*([-+0-9.eE]+)", log.lower(), re.M)
    return float(m.group(1)) if m else float("nan")


def pmap(fn, jobs, procs=None):
    with multiprocessing.Pool(procs or min(8, os.cpu_count() or 2)) as p:
        return p.map(fn, jobs)


def eng(x, unit=""):
    """Engineering format: 1.23k, 4.5u ..."""
    if x != x:
        return "nan"
    for s, e in (("T", 1e12), ("G", 1e9), ("M", 1e6), ("k", 1e3), ("", 1), ("m", 1e-3), ("u", 1e-6), ("n", 1e-9),
                 ("p", 1e-12), ("f", 1e-15), ("a", 1e-18)):
        if abs(x) >= e:
            return f"{x / e:.3g}{s}{unit}"
    return f"0{unit}"
