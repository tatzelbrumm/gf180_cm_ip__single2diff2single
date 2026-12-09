# Acceptance item 4: key quantities over the joint corners with iref following the unit resistor vs a constant 5 uA.
import sys, itertools, json, numpy as np
from multiprocessing import Pool
from dc import dc
from perf import acnoise
from ng import run
from tb import bench
MOS=['typical','ss','ff','sf','fs']; RES=['res_typical','res_ss','res_ff']; TEMP=[-40,27,125]
def job(a):
    vdd,c,r,t,vcm,vref,mode=a
    iref='5u' if mode=='const' else 'track'
    d=dc(vdd,vcm,vref,c,t,res=r,span=1.0,iref=iref)
    ac=acnoise(vdd,vcm,vref,c,t,res=r,iref=iref)
    v,o=run(bench(vdd,vcm,vref,iref=iref),'op\necho RES i = $&i(vtrs)\n' if mode!='const' else 'op\n',c,t,res=r)
    return a, dict(iref_uA=v.get('i',5e-6)*1e6, gain=d['gain'], inl_mV=d['inl05_mV'], cmerr_mV=d['cmerr_mV'], idd_uA=d['idd_uA'],
                   win_lo=d['win1mV'][0], win_hi=d['win1mV'][1], bw_MHz=ac['bw_MHz'], onoise_uV=ac['onoise_uV'])
if __name__=='__main__':
    vdd=float(sys.argv[1]); vcm=float(sys.argv[2]); vref=float(sys.argv[3]); outf=sys.argv[4]
    jobs=list(itertools.product([vdd],MOS,RES,TEMP,[vcm],[vref],['track','const']))
    with Pool(4) as p: R=p.map(job,jobs)
    json.dump([dict(vdd=a[0],mos=a[1],res=a[2],temp=a[3],mode=a[6],**o) for a,o in R],open(outf,'w'),indent=0)
    print(f"# vdd {vdd} V, vcm {vcm} V, vref {vref} V; 45 joint corners (5 MOS x 3 resistor x 3 temperatures) per column")
    print("| quantity | iref follows the resistor: min .. max | constant 5 uA: min .. max |")
    print("| --- | --- | --- |")
    for k in ['iref_uA','gain','inl_mV','cmerr_mV','idd_uA','win_lo','win_hi','bw_MHz','onoise_uV']:
        cells=[]
        for m in ['track','const']:
            vals=[o[k] for a,o in R if a[6]==m]
            cells.append(f"{min(vals):.4g} .. {max(vals):.4g}")
        print(f"| {k} | {cells[0]} | {cells[1]} |")
