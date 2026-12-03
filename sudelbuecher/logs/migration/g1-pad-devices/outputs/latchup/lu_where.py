import sys, math, numpy as np, klayout.db as kdb
ly=kdb.Layout(); ly.read(sys.argv[1]); t=ly.top_cell()
g=lambda l,d: kdb.Region(t.begin_shapes_rec(ly.find_layer(l,d))).merged() if ly.find_layer(l,d) is not None else kdb.Region()
comp,nw,poly,pp,npl,cont,dnw,lumk=g(22,0),g(21,0),g(30,0),g(31,0),g(32,0),g(33,0),g(12,0),g(137,5)
diff=comp-poly; gate=comp&poly
ncs=((comp&npl)-nw-dnw)-gate; pcs=((comp&pp)&nw)-gate
pt=((diff&pp)-nw-dnw).interacting(cont); nt=((diff&npl)&nw).interacting(cont)
def worst(src,taps,label):
    E=np.array([(e.p1.x,e.p1.y,e.p2.x,e.p2.y) for p in taps.each() for e in p.each_edge()],float)
    res=[]
    for p in src.each():
        P=[]
        for e in p.each_edge():
            n=max(1,int(math.ceil(e.length()/250)))
            P+=[(e.p1.x+(e.p2.x-e.p1.x)*k/n,e.p1.y+(e.p2.y-e.p1.y)*k/n) for k in range(n)]
        P=np.array(P)
        x1,y1,x2,y2=(E[:,k][None,:] for k in range(4)); dx,dy=x2-x1,y2-y1
        t_=np.clip(((P[:,:1]-x1)*dx+(P[:,1:]-y1)*dy)/np.maximum(dx*dx+dy*dy,1),0,1)
        d=np.hypot(P[:,:1]-(x1+t_*dx),P[:,1:]-(y1+t_*dy)).min(1)
        i=d.argmax(); res.append((d[i]/1000,P[i]/1000,p.bbox(),(kdb.Region(p)&lumk).area()>0))
    res.sort(key=lambda r:-r[0])
    print(label)
    for r in res[:4]: print("   %.2f um at (%.2f, %.2f) in diffusion %s, Latchup_MK %s"%(r[0],r[1][0],r[1][1],r[2],r[3]))
    over=[r for r in res if r[0]>15]
    print("   diffusions > 15 um: %d of %d; marked %d; their y range %s"%(len(over),len(res),sum(r[3] for r in over),
          (min(r[2].bottom for r in over)/1000,max(r[2].top for r in over)/1000) if over else "-"))
worst(ncs,pt,"LU.3 NMOS S/D -> psub tap"); worst(pcs,nt,"LU.4 PMOS S/D -> nwell tap")
