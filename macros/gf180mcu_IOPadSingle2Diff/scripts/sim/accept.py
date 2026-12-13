# Acceptance item 2/3 at schematic level: all corners (MOS x resistor), temperatures; one supply per call.
# Usage: python3 accept.py VDD VCM VREF OUT.json [TEMPS, e.g. 125 or -40,27,125 (default)]
import sys, itertools, json, numpy as np
from multiprocessing import Pool
from dc import dc
from perf import acnoise, offcurrent, enable
from loop import loop
MOS=['typical','ss','ff','sf','fs']; RES=['res_typical','res_ss','res_ff']; TEMP=[-40,27,125]
def job(a):
    vdd,c,r,t,vcm,vref=a
    o={}
    o.update({('dc',k):v for k,v in dc(vdd,vcm,vref,c,t,res=r,span=0.8).items()})
    o.update({('ac',k):v for k,v in acnoise(vdd,vcm,vref,c,t,res=r).items()})
    o.update({('off',k):v for k,v in offcurrent(vdd,c,t,'disabled',res=r).items()})
    o.update({('slotoff',k):v for k,v in offcurrent(vdd,c,t,'slot_off',res=r).items()})
    o.update({('en',k):v for k,v in enable(vdd,vcm,vref,c,t,res=r).items()})
    return a,o
if __name__=='__main__':
    vdd=float(sys.argv[1]); vcm=float(sys.argv[2]); vref=float(sys.argv[3]); outf=sys.argv[4]
    if len(sys.argv)>5: TEMP=[float(x) for x in sys.argv[5].split(',')]  # optional: only these temperatures
    jobs=list(itertools.product([vdd],MOS,RES,TEMP,[vcm],[vref]))
    with Pool(4) as p: R=p.map(job,jobs)
    rows=[]
    for a,o in R:
        rows.append({'vdd':a[0],'mos':a[1],'res':a[2],'temp':a[3],'vcm':a[4],'vref':a[5],**{f'{k[0]}.{k[1]}':(list(v) if isinstance(v,tuple) else float(v)) for k,v in o.items()}})
    json.dump(rows,open(outf,'w'),indent=0)
    keys=[k for k in rows[0] if '.' in k]
    print(f"# vdd {vdd} vcm {vcm} vref {vref}: {len(rows)} runs (5 MOS x 3 resistor corners x {'/'.join(f'{t:g}' for t in TEMP)} C)")
    for k in keys:
        vals=[r[k] for r in rows]
        if isinstance(vals[0],list):
            lo=max(v[0] for v in vals); hi=min(v[1] for v in vals); print(f"{k}: worst {lo:+.3f} .. {hi:+.3f}")
        else:
            i=int(np.argmin(vals)); j=int(np.argmax(vals))
            print(f"{k}: min {vals[i]:.4g} ({rows[i]['mos']},{rows[i]['res']},{rows[i]['temp']})  max {vals[j]:.4g} ({rows[j]['mos']},{rows[j]['res']},{rows[j]['temp']})")
