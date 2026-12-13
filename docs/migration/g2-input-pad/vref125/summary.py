# Table from accept.py's JSON (125 C, 15 runs per supply / vref = 5 MOS x 3 resistor corners).
# Usage: python3 summary.py <folder with accept_<vdd>_<vref>.json>
import sys, json, glob, os
print("vdd|vref|window 2 mV (worst)|window 1 mV (worst)|gain min..max|INL +-0.35 not here; INL05 max mV|BW min MHz|CM err mV|Idd max uA|ten max us")
for f in sorted(glob.glob(os.path.join(sys.argv[1], 'accept_*.json'))):
    R = json.load(open(f)); v = R[0]['vdd']; r = R[0]['vref']
    w2 = (max(x['dc.win2mV'][0] for x in R), min(x['dc.win2mV'][1] for x in R))
    w1 = (max(x['dc.win1mV'][0] for x in R), min(x['dc.win1mV'][1] for x in R))
    g = [x['dc.gain'] for x in R]; bw = min(x['ac.bw_MHz'] for x in R); cm = [x['dc.cmerr_mV'] for x in R]
    inl = max(x['dc.inl05_mV'] for x in R); idd = max(x['dc.idd_uA'] for x in R); ten = max(x['en.ten_us'] for x in R)
    print(f"{v}|{r}|{w2[0]:+.3f}..{w2[1]:+.3f}|{w1[0]:+.3f}..{w1[1]:+.3f}|{min(g):.4f}..{max(g):.4f}|{inl:.2f}|{bw:.3f}|{min(cm):+.1f}..{max(cm):+.1f}|{idd:.1f}|{ten:.2f}")
