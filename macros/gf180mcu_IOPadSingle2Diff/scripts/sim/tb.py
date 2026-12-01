import os
import sys
from ng import run
SRC=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','netlist','source')
INC=''.join(f'.include {SRC}/{f}\n' for f in ['s2d_units.spice','s2d_mpdda.spice','s2d_pd.spice','s2d_pad_in.spice','gf180mcu_IOPadSingle2Diff.spice'])
def bench(vdd=3.3, vcm=1.2, vref=1.0, vpad=None, iref='5u', en=1, cl='0.5p', extra=''):
    vpad = vref if vpad is None else vpad
    return INC + f"""
Vdvdd DVDD 0 {vdd}
Vvdd VDD 0 3.3
Iiref 0 iref {iref}
Vvcm vcm 0 {vcm}
Vvref vref 0 {vref}
Ven en_3v3 0 {3.3 if en else 0}
Venb en_3v3_b 0 {0 if en else 3.3}
Vpad pad 0 {vpad}
X1 DVDD 0 VDD 0 pad outp outn vcm vref iref en_3v3 en_3v3_b gf180mcu_IOPadSingle2Diff
Clp outp 0 {cl}
Cln outn 0 {cl}
{extra}
"""
