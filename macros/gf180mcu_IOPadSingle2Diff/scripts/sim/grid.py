import sys, itertools
from multiprocessing import Pool
from dc import dc
def job(a):
    vdd,c,t,vcm,vref=a
    try: return a, dc(vdd,vcm,vref,c,t,span=1.0)
    except Exception as e: return a, None
if __name__=='__main__':
    vdd=float(sys.argv[1]); cs=sys.argv[2].split(','); ts=[float(x) for x in sys.argv[3].split(',')]
    vcms=[float(x) for x in sys.argv[4].split(',')]; vrefs=[float(x) for x in sys.argv[5].split(',')]
    jobs=list(itertools.product([vdd],cs,ts,vcms,vrefs))
    res={}
    with Pool(8) as p:
        for a,r in p.imap(job,jobs):
            res[a]=r
    for vcm in vcms:
        for vref in vrefs:
            ws=[res[(vdd,c,t,vcm,vref)]['win1mV'] for c in cs for t in ts]
            lo=max(w[0] for w in ws); hi=min(w[1] for w in ws)
            cmax=max(abs(res[(vdd,c,t,vcm,vref)]['cmerr_mV']) for c in cs for t in ts)
            gmin=min(res[(vdd,c,t,vcm,vref)]['gain'] for c in cs for t in ts)
            print(f"vdd={vdd} vcm={vcm} vref={vref}: worst window u {lo:+.3f}..{hi:+.3f} (pad {vref+lo:.3f}..{vref+hi:.3f}) |cm|max={cmax:.1f}mV gainmin={gmin:.4f}")
