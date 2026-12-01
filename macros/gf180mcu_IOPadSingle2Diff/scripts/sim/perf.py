# Closed-loop bandwidth, noise, off current, enable time (IHP limits at 3.3 V).
import numpy as np, tempfile, os
from ng import run, TMP
from tb import bench
def acnoise(vdd=3.3, vcm=1.2, vref=1.0, corner='typical', temp=27, cl='0.5p', iref='5u', res=None):
    d=tempfile.mkdtemp(dir=TMP)
    b=bench(vdd,vcm,vref,iref=iref,cl=cl).replace(f"Vpad pad 0 {vref}", f"Vpad pad 0 dc {vref} ac 1")
    ctl=(f"ac dec 50 10 1e9\nwrdata {d}/ac.txt v(outp) v(outn)\n"
         f"noise v(outp,outn) Vpad dec 50 10 10e6\nsetplot noise2\nlet onz=onoise_total\necho RES onoise_total = $&onoise_total\n"
         f"setplot noise1\nwrdata {d}/nz.txt inoise_spectrum onoise_spectrum\n")
    v,o=run(b,ctl,corner,temp,keep=d,res=res)
    a=np.loadtxt(f'{d}/ac.txt'); f=a[:,0]; h=(a[:,1]+1j*a[:,2])-(a[:,4]+1j*a[:,5])
    m=abs(h); g0=m[0]
    i=np.where(m<g0/np.sqrt(2))[0][0]
    bw=np.interp(g0/np.sqrt(2),[m[i],m[i-1]],[f[i],f[i-1]])
    n=np.loadtxt(f'{d}/nz.txt'); fn=n[:,0]; ins=n[:,1]
    def at(fr): return np.interp(np.log10(fr),np.log10(fn),ins)
    peak=20*np.log10(m.max()/g0)
    return dict(gain_dB=20*np.log10(g0), bw_MHz=bw/1e6, peak_dB=peak, onoise_uV=v.get('onoise_total',np.nan)*1e6, in_1k_nV=at(1e3)*1e9, in_100k_nV=at(1e5)*1e9)
def offcurrent(vdd=3.3, corner='typical', temp=27, state='disabled', res=None):
    from stress import bench as sb
    d=tempfile.mkdtemp(dir=TMP)
    b=sb(vdd,state,1.2,1.0).replace("Vpad pad 0 0","Vpad pad 0 1.0")
    ctl="op\necho RES idd = $&i(vdvdd)\necho RES ipad = $&i(vpad)\nlet vdd_=v(outp)-v(outn)\necho RES vd = $&vdd_\nlet vc=(v(outp)+v(outn))/2-v(vcm)\necho RES vcmerr = $&vc\necho RES iiref = $&v(iref)\n"
    v,o=run(b,ctl,corner,temp,keep=d,res=res)
    return dict(idd_nA=-v['idd']*1e9, ipad_nA=-v['ipad']*1e9, vd_mV=v['vd']*1e3, cmerr_mV=v['vcmerr']*1e3, viref=v['iiref'])
def enable(vdd=3.3, vcm=1.2, vref=1.0, corner='typical', temp=27, u=0.25, cl='0.5p', res=None):
    d=tempfile.mkdtemp(dir=TMP)
    b=bench(vdd,vcm,vref,vpad=vref+u,cl=cl)
    b=b.replace("Ven en_3v3 0 3.3","Ven en_3v3 0 pwl(0 0 1u 0 1.01u 3.3)").replace("Venb en_3v3_b 0 0","Venb en_3v3_b 0 pwl(0 3.3 1u 3.3 1.01u 0)")
    b=b.replace("Iiref 0 iref 5u","Iiref 0 iref 5u\nDcl iref vsl dclamp\nVsl vsl 0 3.3\n.model dclamp d is=1e-14")
    ctl=f"tran 2n 10u uic\nwrdata {d}/tr.txt v(outp) v(outn) v(vcm) i(Vdvdd)\n"
    v,o=run(b,ctl,corner,temp,keep=d,res=res)
    a=np.loadtxt(f'{d}/tr.txt'); t=a[:,0]; vd=a[:,1]-a[:,3]; cm=(a[:,1]+a[:,3])/2-a[:,5]
    fin=vd[-1]; bad=np.where(abs(vd-fin)>1e-3)[0]
    ten=t[bad[-1]]-1e-6 if len(bad) else 0
    m=t>1e-6
    return dict(ten_us=ten*1e6, vd_end=fin, cm_glitch_hi=cm[m].max(), cm_glitch_lo=cm[m].min())
if __name__=='__main__':
    print(acnoise()); print(offcurrent()); print(offcurrent(state='slot_off')); print(enable())
