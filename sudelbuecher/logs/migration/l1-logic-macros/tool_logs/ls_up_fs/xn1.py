import sys
sys.path.insert(0, "/home/user/gf180_cm_ip__single2diff2single/macros/glue/scripts")
import glue_sim as g
def one(job):
    c, t, vd = job
    tag = f"xn1_{c}_{t}_{vd}".replace("-", "m").replace(".", "p")
    deck = (f"* XN1 off current\n{g.models(c)}.temp {t}\nVd d 0 {vd}\nVg gg 0 0\nX1 d gg 0 0 nfet_06v0 W=1u L=1u nf=1\n"
            f".control\ndc Vg 0 0.5 0.1\nwrdata {tag}.i.dat i(Vd)\n.endc\n.end\n")
    _, d = g.run(deck, tag, "/var/tmp/claude-0/lsvar/leak/runs")
    return (c, t, vd, {round(r[0], 2): abs(r[1]) for r in d["i"]})
res = g.pmap(one, [(c, t, vd) for c in g.CORNERS for t in g.TEMPS for vd in (3.0, 5.5)])
for vg in (0.0, 0.2, 0.3, 0.4, 0.5):
    w = max(res, key=lambda r: r[3][vg])
    print(f"Vgs {vg}: XN1 current max {w[3][vg]*1e9:.3f} nA ({w[0]} {w[1]} C, Vds {w[2]})")
import csv
fu = list(csv.DictReader(open("/home/user/gf180_cm_ip__single2diff2single/macros/glue/ls_up_fs/testbenches/spice/results/ls_up_fs_function.csv")))
xn = {(r[0], r[1], r[2]): r[3] for r in res}
for vh in (3.0, 5.5):
    rows = []
    for c in g.CORNERS:
        for t in g.TEMPS:
            ion = max(float(r["i_on"]) for r in fu if r["corner"] == c and int(float(r["temp"])) == t and float(r["vddh"]) == vh)
            rows.append((ion / xn[(c, t, vh)][0.3], ion, xn[(c, t, vh)][0.3], c, t))
    rows.sort()
    print(f"vddh {vh}: leaker / XN1(0.3 V) worst {rows[0][0]:.1f} at {rows[0][3]} {rows[0][4]} C (leaker {rows[0][1]*1e9:.0f} nA, XN1 {rows[0][2]*1e9:.2f} nA); "
          f"leaker min {min(r[1] for r in rows)*1e9:.0f} nA, max {max(r[1] for r in rows)*1e9:.0f} nA")
