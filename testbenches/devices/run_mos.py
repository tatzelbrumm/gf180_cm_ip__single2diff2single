#!/usr/bin/env python3
"""g1-devices item 1: nfet_06v0 / pfet_06v0 over L, corner and temperature.

Rerun:  python3 testbenches/devices/run_mos.py [--quick]
Writes docs/migration/g1-devices/data/{nfet,pfet}_06v0_{vgs_sweep,density_table,knee}.csv
Testbench: tb_mos_dc.cir.in (2-D DC sweep, W = 10 um, nf = 1, source/bulk at 0).
"""
import sys, os, itertools, csv
from multiprocessing import Pool
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

W = 10e-6
LS = [0.7, 1.0, 2.0, 4.0]
DENS = [0.1, 0.3, 1.0, 3.0, 10.0]          # uA per um of W (gate-width density)
VGRID = np.round(np.arange(0, 3.3 + 1e-9, 0.05), 3)
VDGRID = np.round(np.arange(0, 3.0 + 1e-9, 0.05), 3)
VDS_REF = 1.5

def simulate(args):
    dev, l, corner, temp = args
    sgn = "" if dev.startswith("nfet") else "-"
    tag = f"{dev}_L{l}_{corner}_T{temp}"
    out = os.path.join(WORK, tag + ".dat")
    t = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "tb_mos_dc.cir.in")).read()
    t = (t.replace("@HEADER@", header(corner, temp)).replace("@DEV@", dev).replace("@W@", f"{W}")
          .replace("@L@", f"{l}u").replace("@SGN@", sgn).replace("@OUT@", out))
    p = run_ngspice(t, tag)
    scale, v = read_wrdata(out, 8)
    nvg, nvd = len(VGRID), len(VDGRID)
    arr = np.abs(np.array(v)).reshape(8, nvg, nvd)
    return args, arr

def analyse(args, a):
    dev, l, corner, temp = args
    idd, gm, gds, vth, vdsat, gmbs, cgg, cgd = a            # [vg, vd]
    iv = int(round(VDS_REF / 0.05))
    iw = int(round(0.05 / 0.05))
    rows, dens_rows, knee_rows = [], [], []
    for ig, vg in enumerate(VGRID):
        idw = idd[ig, iv] / (W * 1e6)                         # A/um
        gmid = gm[ig, iv] / idd[ig, iv] if idd[ig, iv] > 1e-15 else np.nan
        rows.append([l, corner, temp, vg, idw * 1e6, gmid, gm[ig, iv] / (W * 1e6) * 1e6,
                     vth[ig, iv], vg - vth[ig, iv], vdsat[ig, iv],
                     gm[ig, iv] / gds[ig, iv] if gds[ig, iv] > 0 else np.nan,
                     gm[ig, 10] / gds[ig, 10] if gds[ig, 10] > 0 else np.nan,   # Vds = 0.5 V
                     gds[ig, iv] / (W * 1e6) * 1e6,
                     gm[ig, iv] / (2 * np.pi * cgg[ig, iv]) / 1e9 if cgg[ig, iv] > 0 else np.nan])
    # threshold, constant current 0.1 uA * W/L at Vds = 50 mV (linear) and at Vds = 1.5 V
    def vth_cc(ivd):
        target = 0.1e-6 * W / (l * 1e-6)
        i = idd[:, ivd]
        k = np.searchsorted(i, target)
        if k == 0 or k >= len(i): return np.nan
        f = (np.log(target) - np.log(i[k-1])) / (np.log(i[k]) - np.log(i[k-1]))
        return VGRID[k-1] + f * (VGRID[k] - VGRID[k-1])
    vt_lin, vt_sat = vth_cc(iw), vth_cc(iv)
    for d in DENS:
        target = d * 1e-6 * (W * 1e6)                      # A: d uA/um * W in um
        i = idd[:, iv]
        k = np.searchsorted(i, target)
        if k == 0 or k >= len(i):
            continue
        f = (np.log(target) - np.log(i[k-1])) / (np.log(i[k]) - np.log(i[k-1]))
        itp = lambda arr: arr[k-1] + f * (arr[k] - arr[k-1])
        vgs = VGRID[k-1] + f * (VGRID[k] - VGRID[k-1])
        vthm = itp(vth[:, iv])
        gmid = itp(gm[:, iv]) / target
        gmgds = itp(gm[:, iv] / gds[:, iv])
        gmgds05 = itp(gm[:, 10] / gds[:, 10])
        ratio = itp(gm / np.where(gds > 0, gds, np.nan))     # vs vd
        r_ref = ratio[iv]
        kn = np.nan
        for j in range(1, len(VDGRID)):
            if ratio[j] >= 0.5 * r_ref:
                kn = VDGRID[j]; break
        dens_rows.append([l, corner, temp, d, vgs, vthm, vgs - vthm, vgs - vt_sat, itp(vdsat[:, iv]), gmid,
                          gmgds, gmgds05, itp(gds[:, iv]) / (W * 1e6) * 1e6, kn,
                          itp(gm[:, iv]) / (W * 1e6) * 1e6, vt_lin, vt_sat])
    return rows, dens_rows

HDR1 = ["L_um", "corner", "temp_C", "vgs_abs_V", "id_per_w_uA_um", "gm_over_id_1_V", "gm_per_w_uS_um",
        "vth_model_V", "vov_V", "vdsat_model_V", "gm_over_gds_at_vds1p5", "gm_over_gds_at_vds0p5",
        "gds_per_w_uS_um", "ft_GHz"]
HDR2 = ["L_um", "corner", "temp_C", "id_per_w_uA_um", "vgs_abs_V", "vth_model_V", "vov_model_V", "vov_cc_V",
        "vdsat_model_V", "gm_over_id_1_V", "gm_over_gds_vds1p5", "gm_over_gds_vds0p5", "gds_per_w_uS_um",
        "vds_half_gain_V", "gm_per_w_uS_um", "vth_cc_lin_V", "vth_cc_sat_V"]

def main():
    quick = "--quick" in sys.argv
    ensure_dirs()
    devs = ["nfet_06v0", "pfet_06v0"]
    ls = LS[:1] if quick else LS
    cs = CORNERS[:2] if quick else CORNERS
    ts = TEMPS[1:2] if quick else TEMPS
    jobs = list(itertools.product(devs, ls, cs, ts))
    res = {d: ([], []) for d in devs}
    with Pool(4) as pool:
        for args, a in pool.imap_unordered(simulate, jobs):
            r1, r2 = analyse(args, a)
            res[args[0]][0].extend(r1); res[args[0]][1].extend(r2)
            print("done", args, flush=True)
    for d in devs:
        r1, r2 = res[d]
        key = lambda r: (r[0], CORNERS.index(r[1]), r[2], r[3])
        r1.sort(key=key); r2.sort(key=key)
        for name, hdr, rows in (("vgs_sweep", HDR1, r1), ("density_table", HDR2, r2)):
            with open(os.path.join(DATA, f"{d}_{name}{'_quick' if quick else ''}.csv"), "w", newline="") as f:
                w = csv.writer(f); w.writerow(hdr)
                for r in rows: w.writerow([f"{x:.6g}" if isinstance(x, (float, np.floating)) else x for x in r])

if __name__ == "__main__":
    main()
