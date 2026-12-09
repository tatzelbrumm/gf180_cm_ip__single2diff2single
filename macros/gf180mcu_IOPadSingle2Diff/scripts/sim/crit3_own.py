# First criterion 3, devices outside the pad block: worst |Vgs|, |Vgd|, |Vds| with the pad driven -1 .. DVDD+1 V behind 1 kOhm.
import itertools
from stress import sweep, fetstress, V
print("# worst |Vgs|,|Vgd|,|Vds| of devices outside the pad block (x1.xp), source behind 1 kOhm, -1 .. DVDD+1 V (ring off: -1 .. 6.5 V)")
for (vdd,ring),st,(c,t) in itertools.product([(5.5,'on'),(3.0,'on'),(0,'short'),(0,'float')],['enabled','disabled','slot_off'],[('typical',27),('ff',125),('ss',-40)]):
    if ring!='on' and st!='slot_off': continue
    r=sweep(vdd,st,c,t,vcm=1.2,vref=1.0,lo=-1.0,hi=(vdd if vdd>0 else 5.5)+1.0,ring=ring,rs=1000)
    fs=[f for f in fetstress(r) if not f[0].startswith('x1.xp')]
    w=max(fs,key=lambda x:max(x[2:5]))
    print(f"DVDD {vdd} ring {ring} {st} {c} {t}: {max(w[2:5]):.2f} V at {w[0]} (Vgs {w[2]:.2f} Vgd {w[3]:.2f} Vds {w[4]:.2f}); ana {V(r,'x1.ana').min():.2f}..{V(r,'x1.ana').max():.2f}; DVDD max {V(r,'dvdd').max():.2f}")
