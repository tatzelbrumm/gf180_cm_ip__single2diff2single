import os
# Flatten the source netlists, list every device with its op point (3.3 V, typical, 27 C, vcm 1.2, vref 1.0, pad = vref)
import re, sys
from tb import *
SRC=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','netlist','source')
subs={}
for f in ['s2d_units.spice','s2d_mpdda.spice','s2d_pd.spice','s2d_pad_in.spice','../../../gf180_cm_io/netlist/schematic/gf180_cm_io__asig_in.spice','unsplit/gf180mcu_IOPadSingle2Diff.spice']:
    cur=None
    txt=open(f'{SRC}/{f}').read().replace('\n+',' ')
    for l in txt.split('\n'):
        l=l.strip()
        if l.lower().startswith('.subckt'):
            p=l.split(); cur=p[1]; subs[cur]={'pins':[x for x in p[2:] if '=' not in x],'lines':[]}
        elif l.lower().startswith('.ends'): cur=None
        elif cur and l and l[0] in 'XxDdRrCc': subs[cur]['lines'].append(l)
PRIM=('pfet_06v0','nfet_06v0','pfet_06v0_dss','nfet_06v0_dss','ppolyf_u_1k_6p0','ppolyf_u','cap_nmos_06v0','diode_nd2ps_06v0','diode_pd2nw_06v0')
out=[]
def walk(cell,path,netmap):
    for l in subs[cell]['lines']:
        toks=l.split(); name=toks[0]
        args=[t for t in toks[1:] if '=' not in t]; params=' '.join(t for t in toks[1:] if '=' in t)
        model=args[-1]; nets=args[:-1]
        if name[0] in 'Rr' and model.replace('.','').isdigit(): continue
        if name[0] in 'Dd':
            model=args[2]; nets=args[:2]
        if model in subs:
            m={p:(netmap.get(n,path+n) if True else n) for p,n in zip(subs[model]['pins'],nets)}
            walk(model,path+name.lower()+'.',m)
        else:
            out.append((path+name.lower(), model, [netmap.get(n,path+n) for n in nets], params))
walk('gf180mcu_IOPadSingle2Diff','x1.',{p:p for p in subs['gf180mcu_IOPadSingle2Diff']['pins']})
if __name__=='__main__':
    ctl='op\n'
    fets=[o for o in out if 'fet' in o[1]]
    for n,m,_,_ in fets:
        for p in ['id','vds','vgs','vdsat']:
            ctl+=f'echo RES {n}.{p} = $&@m.{n}.m0[{p}]\n'
    v,o=run(bench(3.3,1.2,1.0),ctl)
    for n,m,nets,par in out:
        s=f"{n}|{m}|{' '.join(nets)}|{par}"
        if 'fet' in m:
            try: s+=f"|{abs(v[n+'.id'])*1e6:.2f}|{abs(v[n+'.vds']):.2f}|{abs(v[n+'.vgs']):.2f}|{abs(v[n+'.vdsat']):.2f}"
            except Exception as e: s+='|?'
        print(s)
