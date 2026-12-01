#!/usr/bin/env python3
"""g1-devices item 2: the models against the foundry spec table (docs/analog/spice/elec_specs/tables_clear/2_Medium_Voltage_Devices6v.csv
of github.com/google/gf180mcu-pdk): Vt0 (W/L 10/0.7 NMOS, 10/0.55 PMOS), Idsat at |Vds| = |Vgs| = 6 V, Ioff at |Vds| = 6.6 V, 25 C.
Rerun: python3 testbenches/devices/run_limits_check.py ; writes docs/migration/g1-devices/data/model_vs_manual.csv
The 6 V point is outside the design range (<= 5.5 V); it is simulated only to compare with the manual.
"""
import sys, os, csv
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
HERE = os.path.dirname(os.path.abspath(__file__))
CASES = [("nfet_06v0", 0.7, ""), ("pfet_06v0", 0.55, "-")]
SPEC = {"nfet_06v0": dict(vt=(0.61, 0.73, 0.85), idsat=(480, 570, 660), ioff=(None, 1, 10)),
        "pfet_06v0": dict(vt=(0.72, 0.85, 0.98), idsat=(240, 290, 340), ioff=(None, 1, 10))}   # magnitudes, uA/um, pA/um

def run(args):
    (dev, l, sgn), corner = args
    tag = f"lim_{dev}_{corner}"
    out = os.path.join(WORK, tag)
    s = open(os.path.join(HERE, "tb_limits_check.cir.in")).read()
    for k, v in (("HEADER", header(corner, 27)), ("DEV", dev), ("L", l), ("SGN", sgn), ("OUT", out)):
        s = s.replace(f"@{k}@", str(v))
    run_ngspice(s, tag)
    a = np.loadtxt(out + ".lin")
    vg = np.abs(a[:, 0]); i = np.abs(a[:, 1])
    gm = np.gradient(i, vg)
    k = int(np.argmax(gm))
    vt = vg[k] - i[k] / gm[k] - 0.1 / 2                   # extrapolation at max gm, minus Vds/2
    idsat = abs(float(open(out + ".idsat").read())) / 10 * 1e6   # uA/um (W = 10 um)
    ioff = abs(float(open(out + ".ioff").read())) / 10 * 1e12    # pA/um
    return (dev, corner), (vt, idsat, ioff)

def main():
    ensure_dirs()
    jobs = [(c, k) for c in CASES for k in CORNERS]
    with Pool(4) as p:
        res = dict(p.map(run, jobs))
    with open(os.path.join(DATA, "model_vs_manual.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["device", "corner", "Vt0_V_model", "Vt0_spec_min_typ_max", "Idsat_uA_um_model", "Idsat_spec_min_typ_max", "Ioff_pA_um_model", "Ioff_spec_typ_max"])
        for (dev, corner), (vt, idsat, ioff) in res.items():
            sp = SPEC[dev]
            w.writerow([dev, corner, f"{vt:.3f}", "/".join(map(str, sp["vt"])), f"{idsat:.1f}", "/".join(map(str, sp["idsat"])), f"{ioff:.3g}", f"{sp['ioff'][1]}/{sp['ioff'][2]}"])
if __name__ == "__main__":
    main()
