* SPDX-FileCopyrightText: 2026 Christoph Maier
* SPDX-License-Identifier: Apache-2.0
*
* gf180mcu_IOPadDiff2Single, MATCHED-VARIATION behavioural model (g1-test-decks): controlled sources only.
* MATCHED-VARIATION variant (g1-test-decks, task item 5). Differs from the ideal model in three assumed dependencies
* that make the design principle visible with controlled sources (replace by the real netlists when they exist):
*   k = iref * R_unit(pad corner, pad temperature) / 0.7603 V, sensed with a 150 kOhm ppolyf_u_1k unit resistor
*   inside the pad (k = 1 when the reference is the unit-resistor current of the same corner);
*   (1) loop bandwidth proportional to k (gm of a resistor-degenerated unit cell ~ I R);
*   (2) linear input range proportional to k (the unit cell's linear range is set by I R): |vinp - vinn| <= 1.2 V * k;
*   (3) output headroom of the 6 V output devices: pad clips at DVDD - 0.25 V - 0.25 V sqrt(iref / 5 uA) (assumed).
*   pad - vref = (vinp - vinn)/2 through a two-pole loop L(s) = wu/s * 1/(1 + s/p2), p2 = 2 wu (phase margin
*   65.5 deg, Butterworth closed loop), fu = 3 MHz * k, k = iref / 5 uA; the response does not depend on the load.
*   Class-AB output stage: quiescent current Iq = 40 iref (200 uA) through PMOS and NMOS (sense: the B sources
*   Bsrc / Bsnk, probes @b.xdut.bsrc[i] / @b.xdut.bsnk[i]); output current limited to +-40 mA; output resistance
*   1 Ohm; target clipped 0.25 V inside the ring.
*   Driver ring current 16 iref (80 uA) besides the output stage; VDD current 0.
*   Disabled (en_3v3 low, en_3v3_b ignored): output stage and driver off, pad high impedance; enable time
*   constant 0.3 us.
*   Pad: diodes to DVDD / DVSS (the protection block); iref sunk in a "diode", 0.9 V + 10 kOhm * i to DVSS.
*   Feedthroughs that keep the dB measures finite: 1e-5 of DVDD and 1e-5 of the input common mode into the pad.
* Pins as docs/launch/G2_output_pad_TASK.md: DVDD DVSS VDD VSS pad vinp vinn vref iref en_3v3 en_3v3_b
.subckt gf180mcu_IOPadDiff2Single DVDD DVSS VDD VSS pad vinp vinn vref iref en_3v3 en_3v3_b
.param a0=0.5 fu0=3e6 cint=1e-12
* ---- pad protection diodes
Dp pad DVDD dprot
Dn DVSS pad dprot
.model dprot d is=1e-16 n=1.0 rs=5
* ---- iref sink and bias factor
Rir iref irs 10k
Vir irs irm dc 0
Eir irm DVSS vol = '0.9'
Vun run DVSS dc 0.7603
Xrun run rub DVSS ppolyf_u_1k r_width=2e-6 r_length=300e-6
Vurs rub DVSS dc 0
Bk kk 0 V = max(i(Vir), 0) / max(i(Vurs), 1e-9)
* ---- enable
Ben enr 0 V = ( v(en_3v3, VSS) > 0.5*v(VDD, VSS) && v(DVDD, DVSS) > 1.5 ) ? 1 : 0
Ren enr enf 300k
Cen enf 0 1p
* ---- loop: target a0 (vinp - vinn) + feedthroughs, relative to vref
Be ed 0 V = a0*min(max(v(vinp, vinn), -1.2*v(kk)), 1.2*v(kk)) + 1e-5*0.5*(v(vinp, DVSS) + v(vinn, DVSS)) + 1e-5*v(DVDD, DVSS) - v(d2)
Gi 0 d1 cur = v(enf) * v(kk) * 2*pi*fu0*cint * v(ed)
Ci d1 0 {cint}
Rl d1 0 1e13
Gp 0 d2 cur = (v(d1) - v(d2)) * v(kk) * 2*pi*2*fu0*cint
Cp d2 0 {cint}
Rl2 d2 0 1e13
* ---- output stage: target vt, current io = (vt - pad)/1 Ohm limited to +-40 mA, class AB split
Bvt vt 0 V = min(max(v(vref, DVSS) + v(d2), 0.25), v(DVDD, DVSS) - 0.25 - 0.25*sqrt(max(i(Vir), 0)/5e-6)) + v(DVSS)
Bio io 0 V = min(max((v(vt) - v(pad)), -0.04), 0.04)
Bsrc DVDD pad I = v(enf) * ( 40*max(i(Vir), 0) + max(v(io), 0) )
Bsnk pad DVSS I = v(enf) * ( 40*max(i(Vir), 0) + max(-v(io), 0) )
* ---- driver ring current
Bdrv DVDD DVSS I = v(enf) * 16 * max(i(Vir), 0) + 1e-9
* ---- gate inputs
Rgen en_3v3 VSS 1e12
Rgenb en_3v3_b VSS 1e12
Rvinp vinp DVSS 1e12
Rvinn vinn DVSS 1e12
Rvref vref DVSS 1e12
.ends gf180mcu_IOPadDiff2Single
