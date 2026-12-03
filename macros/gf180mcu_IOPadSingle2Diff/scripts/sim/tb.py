import os
import sys
from ng import run
SRC=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','netlist','source')
# the unsplit amplifier (identical to s2d_sys flattened, scripts/check_split.py); since the 2026-12-03 split the cell
# gf180mcu_IOPadSingle2Diff in netlist/source is the pad part only
INC=''.join(f'.include {SRC}/{f}\n' for f in ['s2d_units.spice','s2d_mpdda.spice','s2d_pd.spice','s2d_pad_in.spice','../../../gf180_cm_io/netlist/schematic/gf180_cm_io__asig_in.spice','unsplit/gf180mcu_IOPadSingle2Diff.spice'])
# iref following the unit resistor: 0.75 V across 150 kOhm of ppolyf_u_1k_6p0 (4 x 1u x 36.2u, as in unit_r2),
# same corner and temperature as the pad; 5.0 uA at typical, 27 C
TRACK='''Vtrk rt0 0 0.75
Xtr3 rt0 rt1 0 ppolyf_u_1k_6p0 r_width=1u r_length=36.2u
Xtr2 rt1 rt2 0 ppolyf_u_1k_6p0 r_width=1u r_length=36.2u
Xtr1 rt2 rt3 0 ppolyf_u_1k_6p0 r_width=1u r_length=36.2u
Xtr0 rt3 rt4 0 ppolyf_u_1k_6p0 r_width=1u r_length=36.2u
Vtrs rt4 0 0
Ftrk 0 iref Vtrs 1'''
# Wiring capacitance of the outputs as laid out (l2-input-pad BACKANNOTATION.md, Magic extraction): about 170 fF per
# output to ground and 52 fF between the outputs. Set S2D_NO_WIRING=1 to leave it out (schematic-only comparisons).
WIRING = '' if os.environ.get('S2D_NO_WIRING') else "Cwp outp 0 170f\nCwn outn 0 170f\nCwpn outp outn 52f\n"
def bench(vdd=3.3, vcm=1.2, vref=1.0, vpad=None, iref='5u', en=1, cl='0.5p', extra=''):
    vpad = vref if vpad is None else vpad
    isrc = f"Iiref 0 iref {iref}" if iref!='track' else TRACK
    return INC + f"""
Vdvdd DVDD 0 {vdd}
Vvdd VDD 0 3.3
{isrc}
Vvcm vcm 0 {vcm}
Vvref vref 0 {vref}
Ven en_3v3 0 {3.3 if en else 0}
Venb en_3v3_b 0 {0 if en else 3.3}
Vpad pad 0 {vpad}
X1 DVDD 0 VDD 0 pad outp outn vcm vref iref en_3v3 en_3v3_b gf180mcu_IOPadSingle2Diff
Clp outp 0 {cl}
Cln outn 0 {cl}
{WIRING}{extra}
"""
