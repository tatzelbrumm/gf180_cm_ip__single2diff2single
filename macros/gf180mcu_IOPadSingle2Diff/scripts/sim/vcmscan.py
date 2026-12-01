# Worst-case input window (2 mV deviation from the small-signal line, input referred) over 5 MOS corners
# (resistor corner tied) x -40/27/125 C, against vcm, for given vref. For the replica bias (g2-slot).
import sys, itertools, numpy as np
from multiprocessing import Pool
from dc import dc
CS=['typical','ss','ff','sf','fs']; TS=[-40,27,125]
def job(a):
    vdd,vcm,vref,c,t=a
    r=dc(vdd,vcm,vref,c,t,span=1.2,step=0.01)
    return a,(r['win2mV'],r['gain'],r['cmerr_mV'])
if __name__=='__main__':
    vdds=[3.0,3.3,5.0,5.5]; vrefs=[float(x) for x in sys.argv[1].split(',')]
    vcms=[round(x,2) for x in np.arange(0.8,2.61,0.1)]
    jobs=list(itertools.product(vdds,vcms,vrefs,CS,TS))
    with Pool(4) as p: R=dict(p.map(job,jobs))
    print("# worst-case window u = pad - vref with |deviation| <= 2 mV (input referred), 15 corners each; gain range")
    print("vdd|vref|vcm|u_lo|u_hi|pad_lo|pad_hi|gain_min|gain_max")
    for vdd,vref,vcm in itertools.product(vdds,vrefs,vcms):
        rs=[R[(vdd,vcm,vref,c,t)] for c in CS for t in TS]
        lo=max(r[0][0] for r in rs); hi=min(r[0][1] for r in rs)
        print(f"{vdd}|{vref}|{vcm}|{lo:+.2f}|{hi:+.2f}|{vref+lo:.2f}|{vref+hi:.2f}|{min(r[1] for r in rs):.4f}|{max(r[1] for r in rs):.4f}")
