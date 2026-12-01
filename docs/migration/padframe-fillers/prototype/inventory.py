import sys,re
f=open(sys.argv[1]).read().split('\n')
scale=None;insts=[];cur=None
for l in f:
    if l.startswith('magscale'): a,b=map(int,l.split()[1:3])
    if l.startswith('use '): p=l.split(); cur={'cell':p[1],'inst':p[2]}
    elif l.startswith('transform') and cur: cur['t']=list(map(int,l.split()[1:]))
    elif l.startswith('box') and cur: cur['box']=list(map(int,l.split()[1:])); insts.append(cur); cur=None
# lambda 0.05um? magscale a b: internal unit = lambda*a/b ; gf180 lambda=0.05um
u=0.005
W={l.split()[0].split('__')[-1]:float(l.split()[1]) for l in open(sys.argv[2])}
X0={l.split()[0].split('__')[-1]:float(l.split()[2]) for l in open(sys.argv[2]) if len(l.split())>2}  # abutment box x0 (wide pads)
for i in insts:
    a1,b1,c,d,e,f2=i['t'];cn=i['cell'].split('__')[-1]; x0,y0,x1,y1=X0.get(cn,0)*200,0,(X0.get(cn,0)+W.get(cn,75))*200,(355 if cn=='cor' else 350)*200
    xs=[a1*x+b1*y+c for x,y in((x0,y0),(x1,y1))];ys=[d*x+e*y+f2 for x,y in((x0,y0),(x1,y1))]
    i['bb']=[min(xs)*u,min(ys)*u,max(xs)*u,max(ys)*u]
pads=[i for i in insts if 'gf180' in i['cell'] or 'cm_io' in i['cell']]
X=max(i['bb'][2] for i in pads);Y=max(i['bb'][3] for i in pads)
def side(i):
    x0,y0,x1,y1=i['bb']
    if x1-x0>y1-y0+1e-6 and x0<=1: return 'left'
    if x1-x0>y1-y0+1e-6: return 'right'
    if y0<=1: return 'bottom'
    return 'top'
out=[]
for s in ['bottom','right','top','left']:
    el=[i for i in pads if side(i)==s and 'cor' not in i['cell'].split('__')[-1][:3]]
    k=0 if s in('bottom','top') else 1
    el.sort(key=lambda i:i['bb'][k])
    gap=[];cells=[]
    for i in el:
        c=i['cell'].split('__')[-1]
        if c.startswith(('fill','brk')): gap.append(i);continue
        cells.append((i,gap));gap=[]
    tail=gap
    for n,(i,g) in enumerate(cells):
        nxt=cells[n+1][1] if n+1<len(cells) else tail
        w=lambda g:sum(j['bb'][k+2]-j['bb'][k] for j in g)
        brk=lambda g:'B' if any('brk' in j['cell'] for j in g) else ''
        lo,hi=i['bb'][k],i['bb'][k+2]
        print(f"{s:6} {i['inst']:16} {i['cell'].split('__')[-1]:10} {lo:8.2f} {hi:8.2f} before {w(g):6.2f}{brk(g):1} after {w(nxt):6.2f}{brk(nxt):1}")
