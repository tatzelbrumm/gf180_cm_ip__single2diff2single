from tb import *
import numpy as np
from ng import TMP, os, tempfile
def dc(vdd=3.3, vcm=1.2, vref=1.0, corner='typical', temp=27, span=0.8, step=0.005, iref='5u', res=None, extra='', seed=None):
    d=tempfile.mkdtemp(dir=TMP)
    ctl=f"dc Vpad {vref-span} {vref+span} {step}\nwrdata {d}/dc.txt v(outp) v(outn) i(Vdvdd)\n"
    v,o=run(bench(vdd,vcm,vref,iref=iref,extra=extra),ctl,corner,temp,res=res,keep=d,seed=seed,extra=(f'.param sw_stat_mismatch=1\n.options seed={seed}' if seed is not None else ''))
    try: a=np.loadtxt(f'{d}/dc.txt')
    except Exception: print(o[-2000:]); raise
    vp=a[:,0]; op=a[:,1]; on=a[:,3]; idd=-a[:,5]
    u=vp-vref; vd=op-on; cm=(op+on)/2
    i0=np.argmin(abs(u))
    sel=abs(u)<=0.1+1e-9
    g,b=np.polyfit(u[sel],vd[sel],1)
    err=(vd-(g*u+b))/2  # input referred deviation from small-signal line
    def win(lim):
        ok=abs(err)<=lim
        lo=i0; hi=i0
        while lo>0 and ok[lo-1]: lo-=1
        while hi<len(u)-1 and ok[hi+1]: hi+=1
        return u[lo],u[hi]
    s5=abs(u)<=0.5+1e-9
    inl=max(abs(err[s5]))*1e3 if (u.min()<=-0.5 and u.max()>=0.5) else float('nan')
    return dict(gain=g, vos_mV=b/g*1e3, inl05_mV=inl, cmerr_mV=(cm[i0]-vcm)*1e3, idd_uA=idd[i0]*1e6, win1mV=win(1e-3), win2mV=win(2e-3))
if __name__=='__main__':
    import sys
    a=sys.argv[1:]
    vdd=float(a[0]); c=a[1] if len(a)>1 else 'typical'; t=float(a[2]) if len(a)>2 else 27
    vcm=float(a[3]) if len(a)>3 else 1.2; vref=float(a[4]) if len(a)>4 else 1.0
    r=dc(vdd,vcm,vref,c,t)
    print(vdd,c,t,vcm,vref,{k:(round(x,4) if isinstance(x,float) else tuple(round(y,3) for y in x)) for k,x in r.items()})
