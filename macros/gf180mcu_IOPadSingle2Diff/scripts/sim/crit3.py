# First criterion 3: the pad driven outside the rails, and the ring unpowered.
import numpy as np, itertools
from stress import sweep, fetstress, V
print("# pad swept; current into the pad (positive = into the pad), protected node ana, DVDD, outputs; worst FET voltage")
print("# source behind 1 kOhm; src V = source voltage, pad V = pad node\ncase|state|corner|T|src V|pad V|I(pad) mA|ana V|DVDD V|outp V|outn V|max FET |V| and where")
cases=[('ring 5.5 V',5.5,'on',-1.0,6.5),('ring 3.0 V',3.0,'on',-1.0,4.0),('ring off, DVDD shorted to 0',0.0,'short',-1.0,5.5),('ring off, DVDD floating (1 MOhm, 1 nF)',0.0,'float',-1.0,5.5)]
for (name,vdd,ring,lo,hi),st,(c,t) in itertools.product(cases,['enabled','slot_off'],[('typical',27),('ff',125),('ss',-40)]):
    if ring!='on' and st=='enabled': continue
    r=sweep(vdd,st,c,t,vcm=1.2,vref=1.0,lo=lo,hi=hi,ring=ring,rs=1000)
    vs=r['v(v-sweep)']; vp=V(r,'pad'); ip=-r['i(vpad)']
    fs=fetstress(r)
    for target in [lo,0.0,vdd if vdd>0 else 3.3,hi]:
        k=int(np.argmin(abs(vs-target)))
        fsk=fetstress(r,maskpad=slice(k,k+1))
        w=max(fsk,key=lambda x:max(x[2:5]))
        print(f"{name}|{st}|{c}|{t}|{vs[k]:.2f}|{vp[k]:.2f}|{ip[k]*1e3:.3f}|{V(r,'x1.ana')[k]:.2f}|{V(r,'dvdd')[k]:.2f}|{V(r,'outp')[k]:.2f}|{V(r,'outn')[k]:.2f}|{max(w[2:5]):.2f} {w[0]}")
