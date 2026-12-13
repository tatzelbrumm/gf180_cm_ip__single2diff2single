"""Wired, human-readable sheet of bias_dist_pd (13 Dec), generated from bd_def (the same source as the netlist)."""
import sys; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from bd_def import *
D={d[0]:d for d in devices()}
E=['v {xschem version=3.4.8RC file_version=1.3}','G {}','K {}','V {}','S {}','E {}']
def mos(name,x,y,rot=0,flip=0):
    n,m,d,g,s,b,W,L,nf=D[name]
    E.append(f'''C {{symbols/{m}.sym}} {x} {y} {rot} {flip} {{name={n}
L={L}
W={W}
nf={nf}
m=1
ad="'int((nf+1)/2) * W/nf * 0.18u'"
pd="'2*int((nf+1)/2) * (W/nf + 0.18u)'"
as="'int((nf+2)/2) * W/nf * 0.18u'"
ps="'2*int((nf+2)/2) * (W/nf + 0.18u)'"
nrd="'0.18u / W'"
nrs="'0.18u / W'"
sa=0
sb=0
sd=0
model={m}
spiceprefix=X}}''')
def w(x1,y1,x2,y2,net=''):
    if (x1,y1)!=(x2,y2): E.append(f'N {x1} {y1} {x2} {y2} {{lab={net}}}')
k=[0]
def lab(x,y,net,flip=0):
    k[0]+=1; E.append(f'C {{devices/lab_pin.sym}} {x} {y} 0 {flip} {{name=l{k[0]} sig_type=std_logic lab={net}}}')
def port(kind,x,y,net,flip=0):
    E.append(f'C {{devices/{kind}.sym}} {x} {y} 0 {flip} {{name=p_{net} lab={net}}}')
def text(x,y,t,s=0.4): E.append(f'T {{{t}}} {x} {y} 0 0 {s} {s} {{}}')
XV, XS = 200, 240            # vdd / vss trunks
YR, YVPG, YPM, YPC, YGRP = -70, -50, 0, 80, 130
YBUS = {'irb':180,'ivcm':200,'s2d_iref':220,'d2s_iref':240,'iref':260}
YT, YTV, YVPC, YTSS = 480, 320, 540, 580      # triples, their vdd line, vpc line, vss line
YDUM, YVDUM = 700, 760                         # dummy row (DCW) and its vdd line
YSEL = {n: 880 + 20*i for i, n in enumerate(['en_rb_b','bch_s2d_b','bch_d2s_b'] + SELS)}   # select bundle rows
dum_x = []
OUTS = [o[0] for o in OUT]
# ---------------- receivers (left), one above the other
# receivers sit above the legs they feed (H1 / H0 over the harness block, E over the external block): rows y -700 .. -300
RXOY = -500
RXO, RXLANE = {}, {}
FEEDY = {('oa','vpg'):-100,('oa','vpc'):-120,('bg','vpg'):-140,('bg','vpc'):-160,('h1','vpg'):-180,('h1','vpc'):-200,
         ('h0','vpg'):-220,('h0','vpc'):-240,('e','vpg'):-260,('e','vpc'):-280}
PORTROW = {'h1':(-720,-740),'h0':(-760,-780),'e':(-800,-820)}   # (en, iin): farther receivers on higher rows
SELROW = {}   # select / switch line -> its bundle row (below the select cells), wired from the left port column
def receiver(r, ox, oy):
    L=lambda x,y:(ox+x-60, oy+y)   # local x = 60 is the old port column
    def lw(x1,y1,x2,y2,net):
        a=L(x1,y1); b=L(x2,y2); w(a[0],a[1],b[0],b[1],net)
    vdd,vss,iin,en,vpg,vpc,n2='vdd','vss',f'iin_{r}',f'en_{r}',f'vpg_{r}',f'vpc_{r}',f'n2_{r}'
    lw(60,-200,560,-200,vdd); lw(60,200,500,200,vss)
    w(XV,oy-200,L(60,0)[0],oy-200,vdd); w(XS,oy+200,L(60,0)[0],oy+200,vss)
    lw(60,80,280,80,iin); lw(280,80,280,110,iin); lw(280,80,370,80,iin); lw(370,80,370,140,iin); lw(320,140,420,140,iin)
    lw(280,170,280,200,vss); lw(280,140,240,140,vss); lw(240,140,240,200,vss)
    lw(460,170,460,200,vss); lw(460,140,500,140,vss); lw(460,60,500,60,vss); lw(500,60,500,200,vss)
    lw(460,90,460,110,n2)
    lw(60,60,420,60,en); lw(240,-140,240,60,en); lw(240,-140,280,-140,en)
    lw(460,-110,460,-70,vpg); lw(500,-140,540,-140,vpg); lw(540,-140,540,-90,vpg); lw(460,-90,540,-90,vpg)
    lw(320,-110,320,-90,vpg); lw(320,-90,460,-90,vpg)
    lw(460,-10,460,30,vpc); lw(500,-40,540,-40,vpc); lw(540,-40,540,0,vpc); lw(460,0,540,0,vpc)
    lw(460,-40,420,-40,vdd); lw(420,-40,420,-140,vdd)
    lw(460,-170,460,-200,vdd); lw(460,-140,420,-140,vdd); lw(420,-140,420,-200,vdd)
    lw(320,-170,320,-200,vdd); lw(320,-140,360,-140,vdd); lw(360,-140,360,-200,vdd)
    # PMOS end dummies of the receiver: DM on vpg, DCE on vpc (D = S = B = vdd, one vertical up to the rail)
    lw(560,-200,720,-200,vdd); lw(720,-20,720,-200,vdd)
    lw(680,-160,680,-90,vpg); lw(680,-50,680,0,vpc)
    mos(f'DM_{r}',*L(700,-160)); mos(f'DCE_{r}',*L(700,-50))
    # end dummies of the NMOS line (G = iin_r, D = S = B = vss): left of MN1, gates up to the iin line
    for nm,dx in ((f'MDB_{r}',100),(f'MDA_{r}',180)):
        lw(dx-20,110,dx-20,200,vss); lw(dx+20,140,dx+20,80,iin)
        mos(nm,*L(dx,140),0,1)
    for nm,(x,y),fl in ((f'MN1_{r}',(300,140),1),(f'MN2_{r}',(440,140),0),(f'MSN_{r}',(440,60),0),
                        (f'MPR_{r}',(480,-140),1),(f'MPRC_{r}',(480,-40),1),(f'MSP_{r}',(300,-140),0)):
        mos(nm,*L(x,y),0,fl)
    # ports iin / en on the sheet's port column: along their row above the receivers, down beside the receiver, in
    yen, yin = PORTROW[r]; gx = L(60,0)[0]
    port('ipin',60,yen,en); w(60,yen,gx-20,yen,en); w(gx-20,yen,gx-20,oy+60,en); w(gx-20,oy+60,gx,oy+60,en)
    port('iopin',60,yin,iin,1); w(60,yin,gx-40,yin,iin); w(gx-40,yin,gx-40,oy+80,iin); w(gx-40,oy+80,gx,oy+80,iin)
    # gate lines out: right, down their lane to the feed row
    for net,ly in ((vpg,-90),(vpc,0)):
        x0,y0=L(540,ly); lane=RXLANE[(r,net[:3])]; fy=FEEDY[(r,net[:3])]
        w(x0,y0,lane,y0,net); w(lane,y0,lane,fy,net)
    text(L(60,0)[0]+60, oy-360, f'receiver {r.upper()}: iin_{r} -> NMOS diode MN1, mirror MN2, switch MSN (en_{r}),\nstacked PMOS diodes MPR / MPRC -> gate lines vpg_{r} / vpc_{r}; en_{r} low: MSP pulls vpg_{r} to vdd', 0.3)
# ---------------- source blocks
blocks=[]; xb=600
for s in ('oa','bg','hb','ext'):
    outs=[o for o in OUTS if s in dict((o[0],o[4]) for o in OUT)[o]]
    X0=xb+300; Xs={o:X0+320*i for i,o in enumerate(outs)}
    blocks.append((s,outs,Xs)); xb=X0+320*len(outs)+160
    rx = {'hb':['h1','h0'],'ext':['e']}.get(s,[])
    for i,r in enumerate(rx):                 # receiver r above this block: gx = its left edge
        gx = X0-260+880*i; RXO[r]=(gx,RXOY); RXLANE[(r,'vpg')]=gx+780; RXLANE[(r,'vpc')]=gx+820
        xb = max(xb, gx+960)
for r,(ox,oy) in RXO.items(): receiver(r,ox,oy)
XEND=xb
GRP={o[0]:o[1] for o in OUT}; HB={o[0]:o[2] for o in OUT}
def src_net(s,o,kind):          # gate line of source s for output o
    if s=='hb': return f'{kind}_{HB[o]}'
    return {'oa':f'{kind}_oa','bg':f'{kind}_bg','ext':f'{kind}_e'}[s]
feeds={}   # feed key -> (x destination, y bottom)
for s,outs,Xs in blocks:
    X0=Xs[outs[0]]
    text(X0-260,-560,{'oa':'Oguey-Aebischer legs (vpg_oa / vpc_oa)','bg':'bandgap legs (vpg_bg / vpc_bg)',
         'hb':'harness legs (receiver H1 for irb / ivcm, H0 for the pads)','ext':'external legs (receiver E)'}[s],0.4)
    # legs
    for o in outs:
        X=Xs[o]; pm,pc=f'PM_{o}_{s}',f'PC_{o}_{s}'
        mos(pm,X,YPM); mos(pc,X,YPC)
        w(X+20,YPM-30,X+20,YR,'vdd'); w(X+20,YPM,X+40,YPM,'vdd'); w(X+20,YPC,X+40,YPC,'vdd'); w(X+40,YPC,X+40,YR,'vdd')
        w(X+20,YPM+30,X+20,YPC-30,D[pm][2])
        w(X-20,YPM,X-40,YPM,D[pm][3]); w(X-40,YPM,X-40,YVPG,D[pm][3])
        dnode=D[pc][2]; w(X+20,YPC+30,X+20,YBUS[o],dnode)
        w(X-20,YPC,X-40,YPC,D[pc][3])
        if GRP[o]=='vcm': w(X-40,YPC,X-40,YVPC,'vpc_bg')   # ivcm: cascode gate on vpc_bg (no select cell)
    # gate lines (vpg) per segment
    segs={}
    for o in outs: segs.setdefault(src_net(s,o,'vpg'),[]).append(Xs[o]-40)
    if s in ('oa','bg'):   # end dummies DOA / DBG left and right of the leg row, on the block's vpg line
        nm={'oa':'DOA','bg':'DBG'}[s]; net=src_net(s,outs[0],'vpg')
        for side,Xd in (('l',X0-160),('r',Xs[outs[-1]]+320)):
            mos(f'{nm}_{side}',Xd,YPM); w(Xd+20,YPM+30,Xd+20,YR,'vdd')
            w(Xd-20,YPM,Xd-40,YPM,net); w(Xd-40,YPM,Xd-40,YVPG,net); segs[net].append(Xd-40)
    for net,xs_ in segs.items():
        w(min(xs_),YVPG,max(xs_),YVPG,net); feeds[(net,'vpg')]=(min(xs_),YVPG)
    # selection triples, one per group, under the group's first leg
    taps={}
    for g,ss in GROUPS:
        if s not in ss: continue
        go=[o for o in outs if GRP[o]==g]; Xg=Xs[go[0]]; xt=Xg-210
        tn,tp,pu=f'TN_{g}_{s}',f'TP_{g}_{s}',f'PU_{g}_{s}'
        mos(tn,xt,YT,2,1); mos(tp,xt+180,YT); mos(pu,xt+80,YT-110)
        vpcl=D[tn][4]; vpc=D[tn][2]; sel=D[tn][3]; selb=D[tp][3]
        w(xt+20,YT-30,xt+200,YT-30,vpcl); w(xt+20,YT+30,xt+200,YT+30,vpc)
        w(xt+20,YT,xt+40,YT,'vss'); w(xt+40,YT,xt+40,YTSS,'vss')
        w(xt+200,YT,xt+240,YT,'vdd'); w(xt+240,YT,xt+240,YTV,'vdd')
        w(xt+100,YT-80,xt+100,YT-30,vpcl); w(xt+100,YT-140,xt+100,YTV,'vdd')
        w(xt+100,YT-110,xt+140,YT-110,'vdd'); w(xt+140,YT-110,xt+140,YTV,'vdd')
        # select lines from the bundle below: sel up to TN's gate and on to PU's gate, sel_b up to TP's gate
        SELROW.setdefault(sel,[]).append(xt-40); SELROW.setdefault(selb,[]).append(xt+140)
        w(xt-40,YSEL[sel],xt-40,YT-110,sel); w(xt-40,YT,xt-20,YT,sel); w(xt-40,YT-110,xt+60,YT-110,sel)
        w(xt+140,YSEL[selb],xt+140,YT,selb); w(xt+140,YT,xt+160,YT,selb)
        # riser to the cascode gates of the group's legs
        w(Xg-40,YT-30,Xg-40,YPC,vpcl)
        if len(go)>1:
            for o in go[1:]: w(Xs[o]-40,YPC,Xs[o]-40,YGRP,vpcl)
            w(Xg-40,YGRP,Xs[go[-1]]-40,YGRP,vpcl)
        w(xt+110,YT+30,xt+110,YVPC,vpc); taps.setdefault(vpc,[]).append(xt+110)
        # cascode end dummy DCW_r on this select line (h0: s2d / hb, h1: irb / hb, e: irb / ext): dummy row below
        for r_,(gg,ss_) in {'h0':('s2d','hb'),'h1':('irb','hb'),'e':('irb','ext')}.items():
            if (g,s)==(gg,ss_):
                Xd=Xg-20; w(Xg-40,YT-30,Xg-40,YDUM,vpcl); mos(f'DCW_{r_}',Xd,YDUM)
                w(Xd+20,YDUM-30,Xd+20,YVDUM,'vdd'); dum_x.append(Xd+20)
    # vpc lines: lane down from the feed row, then along y = YVPC to the taps
    lanes={}
    for i,net in enumerate(taps): lanes[net]=X0+100+40*i
    for net,xs_ in taps.items():
        allx=xs_+[lanes[net]]; w(min(allx),YVPC,max(allx),YVPC,net); feeds[(net,'vpc')]=(lanes[net],YVPC)
# feeds: horizontal row at FEEDY from the source, then down to the destination
srcx={'oa':60,'bg':60}
for (net,kind),(xd,yd) in feeds.items():
    src=net.split('_',1)[1]; fy=FEEDY[(src,kind)]
    x0 = 60 if src in ('oa','bg') else RXLANE[(src,kind)]
    if src in ('oa','bg'): port('ipin',60,fy,net)
    w(x0,fy,xd,fy,net); w(xd,fy,xd,yd,net)
# rails
YTOP=RXOY-200; YVSS0=RXOY+200
w(XV,YTOP,XV,YVDUM,'vdd'); w(XS,YVSS0,XS,YTSS,'vss')
port('iopin',60,YTOP,'vdd',1); w(60,YTOP,XV,YTOP,'vdd')
port('iopin',60,YTSS,'vss',1); w(60,YTSS,XS,YTSS,'vss')
# output switches and outputs
xp={'irb':XEND+100,'s2d_iref':XEND+250,'d2s_iref':XEND+400}; yp={'irb':330,'s2d_iref':430,'d2s_iref':530}
XOUT=XEND+600
w(XV,YR,XEND+460,YR,'vdd'); w(XV,YTV,XEND-160,YTV,'vdd'); w(XS,YTSS,XEND-160,YTSS,'vss'); w(XV,YVDUM,max(dum_x),YVDUM,'vdd')
x_first={o:min(Xs[o] for s,outs,Xs in blocks if o in Xs)+20 for o in OUTS}
for o in OUTS:
    if o in xp:
        x,y=xp[o],yp[o]; ps=f'PS_{o}'; mos(ps,x,y); dn=D[ps][4]
        w(x_first[o],YBUS[o],x+20,YBUS[o],dn); w(x+20,YBUS[o],x+20,y-30,dn)
        w(x+20,y+30,x+20,y+60,o); w(x+20,y+60,XOUT,y+60,o); port('opin',XOUT,y+60,o)
        w(x+20,y,x+60,y,'vdd'); w(x+60,y,x+60,YR,'vdd')
        sw=D[ps][3]; SELROW.setdefault(sw,[]).append(x-40)
        w(x-40,YSEL[sw],x-40,y,sw); w(x-40,y,x-20,y,sw)
    else:
        w(x_first[o],YBUS[o],XOUT,YBUS[o],o); port('opin',XOUT,YBUS[o],o)
# select / switch lines: one bundle row each, from its port at the left to its last tap
for p,yy in YSEL.items():
    port('ipin',60,yy,p); w(60,yy,max(SELROW[p]),yy,p)
text(60,-1060,'bias_dist_pd (gf180mcuD, 13 Dec): per-channel bias legs, one per source, selected by cascode gate; with the three bias current receivers',0.6)
text(60,-990,'Receivers (above their legs) set the gate lines vpg / vpc. Each source block: PMOS legs PM (mirror) / PC (cascode) into the output buses;\nselect cells TN / TP pass the source\'s vpc to the cascode gates (vpcl), PU pulls them to vdd when deselected. Output switches PS on the right.\nSelect lines (irb_*, s2d_*, d2s_*, iref_* with complements) and the switch enables come from the decoder: a wired bundle along the bottom. Netlist: netlist/source/bias_dist_pd.spice.',0.35)
open(sys.argv[1],'w').write('\n'.join(E)+'\n')
