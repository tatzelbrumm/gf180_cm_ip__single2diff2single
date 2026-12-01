# First criteria 2 and 3: terminal voltages of every FET, and the pad's behaviour outside the rails / unpowered ring.
import sys, os, tempfile, itertools, numpy as np
from ng import run, TMP
from tb import INC
from devtable import out as DEVS
def rawread(fn):
    lines=open(fn).read().split('\n'); i=0; names=[]; n=0
    while i<len(lines):
        l=lines[i]
        if l.startswith('No. Variables:'): nv=int(l.split()[2])
        if l.startswith('No. Points:'): npts=int(l.split()[2])
        if l.startswith('Variables:'):
            for k in range(nv): names.append(lines[i+1+k].split()[1]); 
            i+=nv
        if l.startswith('Values:'): i+=1; break
        i+=1
    vals=[]
    toks=' '.join(lines[i:]).split()
    # format: index val1 \n val2 ...
    a=[]; j=0
    while j<len(toks):
        j+=1; a.append([float(t) for t in toks[j:j+nv]]); j+=nv
    a=np.array(a[:npts])
    return {nm.lower():a[:,k] for k,nm in enumerate(names)}
STATES={
 'enabled':     dict(en=3.3, enb=0.0, vcm=None, vref=None, iref='I'),
 'disabled':    dict(en=0.0, enb=3.3, vcm=None, vref=None, iref='I'),
 'slot_off':    dict(en=0.0, enb=0.0, vcm=0.0, vref=0.0, iref='R'),
}
def bench(vdd, st, vcm, vref, ring='on', rs=0):
    s=STATES[st]; vc=vcm if s['vcm'] is None else s['vcm']; vr=vref if s['vref'] is None else s['vref']
    ir = "Iiref 0 iref 5u\nDcl iref vsl dclamp\nVsl vsl 0 3.3\n.model dclamp d is=1e-14" if s['iref']=='I' else "Riref iref 0 1e9"
    ring_src = f"Vdvdd DVDD 0 {vdd}" if ring=='on' else ("Vdvdd DVDD 0 0" if ring=='short' else "Rdvdd DVDD 0 1e6\nCdvdd DVDD 0 1n")
    return INC+f"""
{ring_src}
Vvdd VDD 0 {3.3 if st!='slot_off' else 0}
{ir}
Vvcm vcm 0 {vc}
Vvref vref 0 {vr}
Ven en_3v3 0 {s['en']}
Venb en_3v3_b 0 {s['enb']}
{"Vpad pad 0 0" if rs==0 else f"Vpad psrc 0 0\nRs psrc pad {rs}"}
X1 DVDD 0 VDD 0 pad outp outn vcm vref iref en_3v3 en_3v3_b gf180mcu_IOPadSingle2Diff
Clp outp 0 0.5p
Cln outn 0 0.5p
"""
def sweep(vdd, st, corner='typical', temp=27, vcm=1.6, vref=1.6, lo=-1.0, hi=None, ring='on', rs=0):
    hi = (vdd+1.0) if hi is None else hi
    d=tempfile.mkdtemp(dir=TMP)
    ctl=f"set filetype=ascii\ndc Vpad {lo} {hi} 0.05\nwrite {d}/s.raw all\n"
    v,o=run(bench(vdd,st,vcm,vref,ring,rs),ctl,corner,temp,keep=d)
    if not os.path.exists(f'{d}/s.raw'): print(o[-2000:]); raise SystemExit
    return rawread(f'{d}/s.raw')
def V(r,n):
    n=n.lower()
    if n in ('0','dvss','vss'): return 0*r['v(v-sweep)']
    if n=='pad' and 'v(pad)' not in r: return r['v(v-sweep)']
    return r['v(%s)'%n] if 'v(%s)'%n in r else r[n]
def fetstress(r, maskpad=None):
    res=[]
    for name,model,nets,par in DEVS:
        if 'fet' not in model: continue
        d,g,s,b=[V(r,n) for n in nets]
        m = maskpad if maskpad is not None else slice(None)
        res.append((name,model,max(abs(g-s)[m]),max(abs(g-d)[m]),max(abs(d-s)[m]),max(abs(d-b)[m]),max(abs(s-b)[m])))
    return res
if __name__=='__main__':
    vdd=float(sys.argv[1]) if len(sys.argv)>1 else 5.5
    rows={}
    for st,c,t in itertools.product(['enabled','disabled','slot_off'],['typical','ff','ss'],[-40,27,125]):
        r=sweep(vdd,st,c,t,lo=0.0,hi=vdd)   # pad within the rails
        for row in fetstress(r):
            k=row[0]
            old=rows.get(k)
            rows[k]=row if old is None else (row[0],row[1])+tuple(max(a,b) for a,b in zip(old[2:],row[2:]))
    print(f"# DVDD = {vdd} V, pad 0..{vdd} V, states enabled/disabled/slot_off, typical/ff/ss, -40/27/125 C, vcm = vref = 1.6 V")
    print("device|model|max Vgs|max Vgd|max Vds|max Vdb|max Vsb")
    for k,row in sorted(rows.items(), key=lambda x:-max(x[1][2:5])):
        print('|'.join([row[0],row[1]]+[f'{x:.2f}' for x in row[2:]]))
