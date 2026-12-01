import sys, itertools, json
from multiprocessing import Pool
from dc import dc
from loop import loop
def job(a):
    vdd,c,t,vcm,vref=a
    try:
        r=dc(vdd,vcm,vref,c,t)
    except Exception as e:
        return a, {'err':str(e)[:100]}
    return a, r
if __name__=='__main__':
    vdds=[float(x) for x in sys.argv[1].split(',')]
    vcm=float(sys.argv[2]); vref=float(sys.argv[3])
    cs=sys.argv[4].split(',') if len(sys.argv)>4 else ['typical','ss','ff','sf','fs']
    ts=[float(x) for x in sys.argv[5].split(',')] if len(sys.argv)>5 else [-40,27,125]
    jobs=list(itertools.product(vdds,cs,ts,[vcm],[vref]))
    with Pool(16) as p:
        for a,r in p.imap(job,jobs):
            if 'err' in r: print(a,r); continue
            print(f"{a[0]:4} {a[1]:8s} {a[2]:5.0f} vcm={a[3]} vref={a[4]} gain={r['gain']:.4f} vos={r['vos_mV']:.3f}mV inl={r['inl05_mV']:.2f}mV cm={r['cmerr_mV']:.1f}mV idd={r['idd_uA']:.0f}uA win1={r['win1mV'][0]:+.3f}..{r['win1mV'][1]:+.3f}")
