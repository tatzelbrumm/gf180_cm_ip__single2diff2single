from tb import INC, WIRING
from ng import run, TMP
import numpy as np, tempfile
def loop(vdd=3.3, vcm=1.2, vref=1.0, corner='typical', temp=27, cl='0.5p', iref='5u', mode='dm', res=None):
    d=tempfile.mkdtemp(dir=TMP)
    sn = '-0.5' if mode=='dm' else '0.5'
    body=INC+f"""
Vdvdd DVDD 0 {vdd}
Iiref 0 iref {iref}
Vvcm vcm 0 {vcm}
Vvref vref 0 {vref}
Ven en_3v3 0 3.3
Venb en_3v3_b 0 0
Vpad pad 0 {vref}
Xp DVDD 0 VDD 0 pad ana s2d_pad_in
Vvdd VDD 0 3.3
Xt DVDD 0 iref vbp vbn vbpc vbnc en_3v3 en_3v3_b s2d_bias_tree
Xa DVDD 0 ana vref vcm outp outn vfbp vfbn vbp vbn vbpc vbnc en_3v3 en_3v3_b s2d_mpdda_pd
Clp outp 0 {cl}
Cln outn 0 {cl}
{WIRING}Lp outp vfbp 1e12
Ln outn vfbn 1e12
Cp vfbp sp 1
Cn vfbn sn 1
Vsp sp 0 dc 0 ac 0.5
Vsn sn 0 dc 0 ac {sn}
"""
    ctl=f"ac dec 40 1 1e9\nwrdata {d}/ac.txt v(outp) v(outn)\n"
    v,o=run(body,ctl,corner,temp,keep=d,res=res)
    a=np.loadtxt(f'{d}/ac.txt')
    f=a[:,0]; op=a[:,1]+1j*a[:,2]; on=a[:,4]+1j*a[:,5]
    T = -(op-on) if mode=='dm' else -(op+on)
    mag=20*np.log10(abs(T)); ph=np.unwrap(np.angle(T))*180/np.pi
    i=np.where(mag<0)[0]
    if len(i)==0: return dict(dc=mag[0], fc=None, pm=None)
    i=i[0]
    fc=np.interp(0,[mag[i],mag[i-1]],[f[i],f[i-1]])
    phc=np.interp(0,[mag[i],mag[i-1]],[ph[i],ph[i-1]])
    pm=180+phc
    # gain margin: where phase = -180
    j=np.where(ph<=-180)[0]
    gm = -mag[j[0]] if len(j) else None
    return dict(dc=mag[0], fc_MHz=fc/1e6, pm=pm, gm=gm)
if __name__=='__main__':
    import sys
    a=sys.argv[1:]
    vdd=float(a[0]); c=a[1] if len(a)>1 else 'typical'; t=float(a[2]) if len(a)>2 else 27
    cl=a[3] if len(a)>3 else '0.5p'
    for m in ['dm','cm']:
        print(vdd,c,t,cl,m,loop(vdd,corner=c,temp=t,cl=cl,mode=m))
