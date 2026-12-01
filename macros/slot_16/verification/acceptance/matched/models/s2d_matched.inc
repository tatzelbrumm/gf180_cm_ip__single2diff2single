* SPDX-FileCopyrightText: 2026 Christoph Maier
* SPDX-License-Identifier: Apache-2.0
*
* gf180mcu_IOPadSingle2Diff, MATCHED-VARIATION behavioural model (g1-test-decks): controlled sources only.
* MATCHED-VARIATION variant (g1-test-decks, task item 5). Differs from the ideal model in three assumed dependencies
* that make the design principle visible with controlled sources (replace by the real netlists when they exist):
*   k = iref * R_unit(pad corner, pad temperature) / 0.7603 V, sensed with a 150 kOhm ppolyf_u_1k unit resistor
*   inside the pad (k = 1 when the reference is the unit-resistor current of the same corner);
*   (1) loop bandwidth proportional to k (gm of a resistor-degenerated unit cell ~ I R);
*   (2) linear input range proportional to k (the unit cell's linear range is set by I R): |pad - vref| <= 0.6 V * k;
*   (3) output headroom of the 6 V output devices: outputs clip at DVDD - 0.9 V - 0.25 V sqrt(iref / 5 uA) (Vth + Vov, assumed).
*   outp - outn = 2 (pad - vref), (outp + outn)/2 = vcm, both through a two-pole loop
*   L(s) = wu/s * 1/(1 + s/p2), p2 = 2 wu (phase margin 63.4 deg), fu = wu/2pi = 3 MHz * k, k = iref / 5 uA:
*   the bandwidth and the ring current follow iref (as a gm-C amplifier would), the gain does not.
*   Ring current from DVDD: 16 * iref (80 uA at 5 uA). VDD current: 0.
*   Disabled (en_3v3 low, en_3v3_b ignored, as g2-slot INTERFACE.md section 2 requires): no ring current,
*   outputs tied to vcm through 1 kOhm, enable time constant 0.3 us.
*   Pad: 110 Ohm and diodes to DVDD / DVSS (the protection block of the gutted pad), no other leakage.
*   iref is sunk in a "diode": 0.9 V + 10 kOhm * i to DVSS.
*   Small deliberate non-idealities so that the dB measures stay finite: supply feedthrough 2e-5 of DVDD into
*   the differential output (PSRR 100 dB input-referred), 1e-5 of the input common mode (CMRR about 106 dB),
*   1e-3 of DVDD into the output common mode (-60 dB).
*   Noise: none of its own (only the source resistance of the testbench).
* Pins as docs/launch/G2_input_pad_TASK.md: DVDD DVSS VDD VSS pad outp outn vcm vref iref en_3v3 en_3v3_b
.subckt gf180mcu_IOPadSingle2Diff DVDD DVSS VDD VSS pad outp outn vcm vref iref en_3v3 en_3v3_b
.param a0=2 fu0=3e6 cint=1e-12
* ---- input protection: 110 Ohm series, diodes to the rails
Rprot pad ana 110
Dp ana DVDD dprot
Dn DVSS ana dprot
.model dprot d is=1e-16 n=1.0 rs=5
* ---- iref sink and bias factor k = iref / 5 uA
Rir iref irs 10k
Vir irs irm dc 0
Eir irm DVSS vol = '0.9'
Vun run DVSS dc 0.7603
Xrun run rub DVSS ppolyf_u_1k r_width=2e-6 r_length=300e-6
Vurs rub DVSS dc 0
Bk kk 0 V = max(i(Vir), 0) / max(i(Vurs), 1e-9)
* ---- enable: en_3v3 against VDD/2, ring side needs DVDD > 1.5 V; first-order 0.3 us
Ben enr 0 V = ( v(en_3v3, VSS) > 0.5*v(VDD, VSS) && v(DVDD, DVSS) > 1.5 ) ? 1 : 0
Ren enr enf 300k
Cen enf 0 1p
* ---- differential loop: target 2 (ana - vref), integrator gm/C, second pole p2 = 2 wu (both scale with k)
Be ed 0 V = a0*min(max(v(ana, vref), -0.6*v(kk)), 0.6*v(kk)) + 1e-5*0.5*(v(ana, DVSS) + v(vref, DVSS)) + 2e-5*v(DVDD, DVSS) - v(d2)
Gi 0 d1 cur = v(enf) * v(kk) * 2*pi*fu0*cint * v(ed)
Ci d1 0 {cint}
Rl d1 0 1e13
Gp 0 d2 cur = (v(d1) - v(d2)) * v(kk) * 2*pi*2*fu0*cint
Cp d2 0 {cint}
Rl2 d2 0 1e13
* ---- common-mode loop: same structure, ideal gain 1 to vcm (plus 1e-3 of DVDD)
Bec ec 0 V = v(vcm, DVSS) + 1e-3*v(DVDD, DVSS) - v(c2)
Gci 0 c1 cur = v(kk) * 2*pi*fu0*cint * v(ec)
Cci c1 0 {cint}
Rcl c1 0 1e13
Gcp 0 c2 cur = (v(c1) - v(c2)) * v(kk) * 2*pi*2*fu0*cint
Ccp c2 0 {cint}
Rcl2 c2 0 1e13
* ---- outputs: clipped 0.2 V inside the ring when enabled, vcm when disabled, 50 Ohm
Bop op 0 V = v(enf)*min(max(v(c2) + 0.5*v(d2), 0.2), v(DVDD, DVSS) - 0.9 - 0.25*sqrt(max(i(Vir), 0)/5e-6)) + (1 - v(enf))*v(vcm, DVSS) + v(DVSS)
Bon on 0 V = v(enf)*min(max(v(c2) - 0.5*v(d2), 0.2), v(DVDD, DVSS) - 0.9 - 0.25*sqrt(max(i(Vir), 0)/5e-6)) + (1 - v(enf))*v(vcm, DVSS) + v(DVSS)
Rop op outp 50
Ron on outn 50
* ---- ring current: 16 iref when enabled, plus 1 nA leakage
Bio DVDD DVSS I = v(enf) * 16 * max(i(Vir), 0) + 1e-9
* ---- 3.3 V side: gate inputs only
Rgen en_3v3 VSS 1e12
Rgenb en_3v3_b VSS 1e12
Rvcm vcm DVSS 1e12
Rvref vref DVSS 1e12
.ends gf180mcu_IOPadSingle2Diff
