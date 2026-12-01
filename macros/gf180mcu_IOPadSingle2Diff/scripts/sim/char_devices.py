from ng import run
body = """
Ip gp 0 5u
XMp gp gp sp sp pfet_06v0 W=20u L=1u nf=2
Vsp sp 0 3
It gt 0 10u
XMt gt gt st st pfet_06v0 W=20u L=6u nf=2
Vst st 0 3
It5 gt5 0 5u
XMt5 gt5 gt5 st st pfet_06v0 W=5u L=6u nf=1
In 0 gn 5u
XMn gn gn 0 0 nfet_06v0 W=6u L=6u nf=1
Inc 0 gnc 2u
XMnc gnc gnc 0 0 nfet_06v0 W=1u L=8u nf=1
Ipc gpc 0 2u
XMpc gpc gpc st st pfet_06v0 W=1u L=4u nf=1
"""
ctl = """op
let vgsin = v(sp)-v(gp)
echo RES vgs_in = $&vgsin
echo RES vdsat_in = $&@m.xmp.m0[vdsat]
echo RES vgs_tail = $&v(gt)
echo RES vdsat_tail = $&@m.xmt.m0[vdsat]
echo RES vgs_tail5 = $&v(gt5)
echo RES vdsat_tail5 = $&@m.xmt5.m0[vdsat]
echo RES vgs_n = $&v(gn)
echo RES vdsat_n = $&@m.xmn.m0[vdsat]
echo RES vgs_nc = $&v(gnc)
echo RES vgs_pc = $&v(gpc)
"""
import sys
for c in ['typical','ss','ff','sf','fs']:
  for t in [-40,27,125]:
    v,o = run(body, ctl, c, t)
    if not v: print(o[-2000:]); raise SystemExit
    print(c,t,v)
