#!/usr/bin/env python3
"""g1-devices item 6: how a Monte Carlo run sees mismatch on a pair (ngspice, sm141064.ngspice).

Rerun: python3 testbenches/devices/run_mismatch.py
Testbench: tb_mismatch.cir.in. For each case N runs; every run calls `reset` and `op`, which draws new mismatch values.
Writes docs/migration/g1-devices/data/mismatch_pair.csv (standard deviations of the pair difference against the Pelgrom value
that the model's own parameters give).
"""
import sys, os, csv
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

HERE = os.path.dirname(os.path.abspath(__file__))
N = 400
# model parameters (sm141064.ngspice, `fets_mm` library): sigma_vth(single) = 0.7071 * par_vth * 1e-6 / sqrt(Leff * Weff)
PAR = {"nfet_06v0": dict(par_vth=0.01155, par_k=0.0, par_l=0.4, par_w=-0.5, vg=0.9, vd=1.5),
       "pfet_06v0": dict(par_vth=0.01051, par_k=0.00517, par_l=0.3, par_w=-0.4, vg=-1.0, vd=-1.5)}
CASES = [  # name, dev, W um, L um, instance parameters, sw_stat_mismatch, sw before include? (no -> after)
    ("nf1_10x1",       "nfet_06v0", 10, 1, "nf=1", 1),
    ("nf1_40x1",       "nfet_06v0", 40, 1, "nf=1", 1),
    ("nf1_10x4",       "nfet_06v0", 10, 4, "nf=1", 1),
    ("nf4_40x1",       "nfet_06v0", 40, 1, "nf=4", 1),
    ("m4_10x1",        "nfet_06v0", 10, 1, "nf=1 m=4", 1),
    ("m4par4_10x1",    "nfet_06v0", 10, 1, "nf=1 m=4 par=4", 1),
    ("off_10x1",       "nfet_06v0", 10, 1, "nf=1", 0),
    ("pf1_10x1",       "pfet_06v0", 10, 1, "nf=1", 1),
    ("pf1_40x1",       "pfet_06v0", 40, 1, "nf=1", 1),
    ("pf4_40x1",       "pfet_06v0", 40, 1, "nf=4", 1),
    ("pm4par4_10x1",   "pfet_06v0", 10, 1, "nf=1 m=4 par=4", 1),
]

def run(case):
    name, dev, w, l, inst, sw = case
    out = os.path.join(WORK, f"mm_{name}.dat")
    s = open(os.path.join(HERE, "tb_mismatch.cir.in")).read()
    p = PAR[dev]
    for k, v in (("PDK", PDK), ("SW", sw), ("VD", p["vd"]), ("VG", p["vg"]), ("DEV", dev), ("W", f"{w}u"), ("L", f"{l}u"),
                 ("INST", inst), ("SEED", 11), ("OUT", out), ("N", N)):
        s = s.replace(f"@{k}@", str(v))
    run_ngspice(s, f"mm_{name}")
    a = np.loadtxt(out)
    return case, a

def main():
    ensure_dirs()
    with Pool(4) as pool:
        res = pool.map(run, CASES)
    rows = []
    for (name, dev, w, l, inst, sw), a in res:
        p = PAR[dev]
        weff, leff = w - p["par_w"], l - p["par_l"]
        sig_single = 0.7071 * p["par_vth"] / np.sqrt(leff * weff)           # V
        sig_pair = np.sqrt(2) * sig_single
        rows.append([name, dev, w, l, inst, sw, len(a), f"{a[:,0].mean()*1e3:.3f}", f"{a[:,0].std(ddof=1)*1e3:.3f}",
                     f"{sig_pair*1e3:.3f}", f"{a[:,1].std(ddof=1)*100:.3f}"])
    with open(os.path.join(DATA, "mismatch_pair.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["case", "device", "W_total_um", "L_um", "instance_params", "sw_stat_mismatch", "runs", "mean_dVth_mV",
                    "sigma_dVth_pair_sim_mV", "sigma_dVth_pair_pelgrom_from_model_params_mV_for_par1", "sigma_dId_over_Id_pct"])
        w.writerows(rows)
    for r in rows: print(r)

if __name__ == "__main__":
    main()
