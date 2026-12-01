#!/usr/bin/env python3
"""g1-devices item 3: nfet_06v0_dss / pfet_06v0_dss versus plain devices (and plain + series R)
at the sizes of the pad's output transistors.

Rerun: python3 testbenches/devices/run_dss.py
Writes docs/migration/g1-devices/data/dss_{id_vds,ron,sat_check,cdrain}.csv
Testbenches: tb_dss_dc.cir.in, tb_dss_cap.cir.in.

Blocks (per finger, one subcircuit instance per finger so that every instance stays inside the model bin W <= 100 um):
  out_N  24T output pad NMOS : 8 x 37 um, L 0.8
  in_N   16T input pad  NMOS : 8 x 38 um, L 1.15
  out_P  24T output pad PMOS : 12 x 60 um, L 0.7
  in_P   16T input pad  PMOS : 12 x 40 um, L 0.7
Flavours: dss (PDK subcircuit, drain SAB 3.78 / 2.78 um, source SAB 0.28 um), plain, plainR
(plain + series resistors R = rsh * sab / W_finger on drain and source side, rsh 60 / 185 ohm/sq, nominal, no temperature or corner
dependence, and the junction area AD/AS and perimeter PD/PS of the silicide-blocked diffusion; `plain` is the bare transistor).
"""
import sys, os, itertools, csv
from multiprocessing import Pool
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

HERE = os.path.dirname(os.path.abspath(__file__))
BLOCKS = {  # name: (type, nfingers, W per finger um, L um)
    "out_N": ("n", 8, 37, 0.8), "in_N": ("n", 8, 38, 1.15),
    "out_P": ("p", 12, 60, 0.7), "in_P": ("p", 12, 40, 0.7)}
RSH = {"n": 60.0, "p": 185.0}
DSAB = {"n": 3.78, "p": 2.78}
FLAVOURS = ["dss", "plain", "plainR"]
VGS_LIST = [1.5, 2.5, 3.0, 3.3, 5.0, 5.5]
VDMAX = 6.6

def devices(block, flavour):
    t, nf, w, l = BLOCKS[block]
    base = "nfet_06v0" if t == "n" else "pfet_06v0"
    lines = []
    for k in range(nf):
        if flavour == "dss":
            lines.append(f"x{k} d g 0 0 {base}_dss w={w}u l={l}u nf=1")
        elif flavour == "plain":
            lines.append(f"x{k} d g 0 0 {base} w={w}u l={l}u nf=1")
        else:
            # plain device plus what the dss subcircuit contains outside its transistor: series resistors on drain and
            # source side (nominal sheet resistance) and the diffusion junction area/perimeter of the drain / source block
            dsab, ssab = DSAB[t], 0.28
            rd, rs = RSH[t] * dsab / w, RSH[t] * ssab / w
            lines.append(f"r{k}d d dd{k} {rd:.5f}\nr{k}s ss{k} 0 {rs:.5f}\n"
                         f"x{k} dd{k} g ss{k} 0 {base} w={w}u l={l}u nf=1 "
                         f"ad={w*dsab*1e-12:.4g} pd={2*(w+dsab)*1e-6:.4g} as={w*ssab*1e-12:.4g} ps={2*(w+ssab)*1e-6:.4g}")
    return "\n".join(lines)

def fill(tpl, **kw):
    s = open(os.path.join(HERE, tpl)).read()
    for k, v in kw.items():
        s = s.replace(f"@{k}@", str(v))
    return s

def sim_dc(args):
    block, flavour, corner, temp = args
    t = BLOCKS[block][0]
    sgn = "" if t == "n" else "-"
    tag = f"dss_{block}_{flavour}_{corner}_T{temp}"
    out = os.path.join(WORK, tag + ".dat")
    vds = np.round(np.arange(0, VDMAX + 1e-9, 0.05), 3)
    vgs = np.round(np.arange(0, 5.5 + 1e-9, 0.1), 3)
    net = fill("tb_dss_dc.cir.in", HEADER=header(corner, temp), DEVICES=devices(block, flavour), SGN=sgn,
               VD0=0, VDMAX=VDMAX, VG0=0, VG1=5.5, VGSTEP=0.1, OUT=out)
    run_ngspice(net, tag)
    cur = np.abs(np.loadtxt(out)[:, 1]).reshape(len(vgs), len(vds))      # [vg, vd]
    return args, vds, vgs, cur

def sim_cap(args):
    block, flavour, vdc = args
    t = BLOCKS[block][0]
    tag = f"cap_{block}_{flavour}_{vdc}"
    out = os.path.join(WORK, tag + ".dat")
    net = fill("tb_dss_cap.cir.in", HEADER=header("typical", 27), DEVICES=devices(block, flavour),
               SGN="" if t == "n" else "-", VDC=vdc, OUT=out)
    run_ngspice(net, tag)
    return args, float(np.loadtxt(out).reshape(-1)[1])

def main():
    ensure_dirs()
    jobs = [(b, f, c, t) for b in BLOCKS for f in FLAVOURS for c in CORNERS for t in TEMPS]
    res = {}
    with Pool(4) as pool:
        for args, vds, vgs, cur in pool.imap_unordered(sim_dc, jobs):
            res[args] = (vds, vgs, cur)
    ig = lambda vgs, v: int(np.argmin(abs(vgs - v)))
    keyf = lambda kv: (list(BLOCKS).index(kv[0][0]), kv[0][1], CORNERS.index(kv[0][2]), kv[0][3])
    # --- id_vds: typical, 27 C, all flavours
    with open(os.path.join(DATA, "dss_id_vds.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["block", "flavour", "vgs_abs_V", "vds_abs_V", "id_mA", "gds_mS"])
        for b in BLOCKS:
            for fl in FLAVOURS:
                vds, vgs, cur = res[(b, fl, "typical", 27)]
                for vg in VGS_LIST:
                    i = ig(vgs, vg); gds = np.gradient(cur[i], vds)
                    for j, vd in enumerate(vds):
                        w.writerow([b, fl, vg, vd, f"{cur[i, j]*1e3:.5g}", f"{gds[j]*1e3:.5g}"])
    # --- ron at Vds = 50 mV
    rows = []
    for (b, fl, c, t), (vds, vgs, cur) in sorted(res.items(), key=keyf):
        for vg in (3.0, 3.3, 5.0, 5.5):
            ron = vds[1] / cur[ig(vgs, vg), 1]
            rows.append([b, fl, c, t, vg, f"{ron:.5g}", f"{ron*BLOCKS[b][1]*BLOCKS[b][2]:.5g}"])
    with open(os.path.join(DATA, "dss_ron.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["block", "flavour", "corner", "temp_C", "vgs_abs_V", "ron_total_ohm", "ron_x_W_ohm_um"])
        w.writerows(rows)
    # --- saturation check at Vds = 2.5 V and up to 6.6 V
    rows = []
    j25 = int(round(2.5 / 0.05)); j55 = int(round(5.5 / 0.05)); j66 = int(round(6.6 / 0.05))
    for (b, fl, c, t), (vds, vgs, cur) in sorted(res.items(), key=keyf):
        for vg in (1.5, 2.5, 3.3, 5.0, 5.5):
            i = ig(vgs, vg)
            idv = cur[i]
            gds = np.gradient(idv, vds)
            gm = np.gradient(cur[:, j25], vgs)[i]
            rows.append([b, fl, c, t, vg, "yes" if np.diff(idv).min() >= -1e-12 else "NO", f"{gds[1:].min()*1e3:.4g}",
                         f"{idv[j55]/idv[j25]:.4f}", f"{idv[j66]/idv[j25]:.4f}", f"{gm*1e3:.5g}", f"{gm/gds[j25]:.4g}"])
    with open(os.path.join(DATA, "dss_sat_check.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["block", "flavour", "corner", "temp_C", "vgs_abs_V", "id_monotonic_in_vds",
                                       "min_gds_mS_above_0V", "id_5p5_over_id_2p5", "id_6p6_over_id_2p5", "gm_mS_at_vds2p5", "gm_over_gds_at_vds2p5"])
        w.writerows(rows)
    # --- drain-node capacitance, device off
    rows = []
    with Pool(4) as pool:
        for args, c in pool.imap_unordered(sim_cap, [(b, fl, v) for b in BLOCKS for fl in FLAVOURS for v in (0.0, 1.0, 2.5, 5.0)]):
            rows.append(list(args) + [f"{c*1e12:.5g}"])
    rows.sort(key=lambda r: (list(BLOCKS).index(r[0]), FLAVOURS.index(r[1]), r[2]))
    with open(os.path.join(DATA, "dss_cdrain.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["block", "flavour", "vds_abs_V", "c_drain_pF_at_10MHz"]); w.writerows(rows)

if __name__ == "__main__":
    main()
