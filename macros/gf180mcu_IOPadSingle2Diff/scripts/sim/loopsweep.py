import sys, itertools
from multiprocessing import Pool
from loop import loop
def job(a):
    vdd,c,t,cl,m=a
    try: return a, loop(vdd,1.1 if vdd<3.2 else 1.2,0.8 if vdd<3.2 else 1.0,c,t,cl,mode=m)
    except Exception as e: return a, {'err':str(e)[:80]}
if __name__=='__main__':
    vdds=[float(x) for x in sys.argv[1].split(',')]; cls=sys.argv[2].split(',')
    cs=['typical','ss','ff','sf','fs']; ts=[-40,27,125]
    jobs=list(itertools.product(vdds,cs,ts,cls,['dm','cm']))
    with Pool(4) as p: R=p.map(job,jobs)
    for m in ['dm','cm']:
      for cl in cls:
        rs=[(a,r) for a,r in R if a[4]==m and a[3]==cl and 'err' not in r and r.get('pm') is not None]
        a,r=min(rs,key=lambda x:x[1]['pm']); a2,r2=min(rs,key=lambda x:x[1]['dc']); a3,r3=min(rs,key=lambda x:x[1]['fc_MHz'])
        print(f"{m} cl={cl}: PM min {r['pm']:.1f} at {a[:3]} ; DC min {r2['dc']:.1f} dB at {a2[:3]} ; fc {min(x[1]['fc_MHz'] for x in rs):.2f}..{max(x[1]['fc_MHz'] for x in rs):.2f} MHz; GM min {min(x[1]['gm'] or 99 for x in rs):.1f} ; n={len(rs)} err={sum(1 for a,r in R if 'err' in r)}")
