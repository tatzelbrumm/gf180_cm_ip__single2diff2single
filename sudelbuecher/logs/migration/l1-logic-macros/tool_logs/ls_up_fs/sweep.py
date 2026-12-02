import sys, json
sys.path.insert(0, "/home/user/gf180_cm_ip__single2diff2single/macros/glue/scripts")
sys.path.insert(0, "/var/tmp/claude-0/lsvar")
import glue_sim as g, tb_lsfs as t, gen
tag = sys.argv[1]; prm = json.loads(sys.argv[2])
p = f"/var/tmp/claude-0/lsvar/{tag}.spice"; open(p, "w").write((gen.net_dual if t.DUAL else gen.net)(**prm))
wd = "/var/tmp/claude-0/lsvar/runs_" + tag
fu = g.pmap(t._fun, [(p, c, tt, vh, 3.0, wd, tag) for c in g.CORNERS for tt in g.TEMPS for vh in (3.0, 5.5)])
fs = g.pmap(t._fs, [(p, c, tt, vh, s, wd, tag) for s in ("up_1us", "up_100us", "down_1us") for c in g.CORNERS for tt in g.TEMPS for vh in (3.0, 5.5)])
out = [f"{tag} {prm}"]
for vh in (3.0, 5.5):
    rs = [r for r in fu if r["vddh"] == vh]; w = max(rs, key=lambda r: r["t_dis"])
    out.append(f"  vddh {vh}: t_dis max {w['t_dis']*1e9:.0f} ns ({w['corner']} {w['temp']}), t_en max {max(r['t_en'] for r in rs)*1e9:.1f} ns, "
               f"I_on max {max(r['i_on'] for r in rs)*1e9:.0f} nA, vth {min(min(r['vth_up'],r['vth_dn']) for r in rs):.2f}..{max(max(r['vth_up'],r['vth_dn']) for r in rs):.2f}")
for s in ("up_1us", "up_100us", "down_1us"):
    rs = [r for r in fs if r["scenario"] == s]; w = max(rs, key=lambda r: r["vout_peak"])
    out.append(f"  {s}: peak max {w['vout_peak']:.3f} V ({w['corner']} {w['temp']} {w['vddh']}), end max {max(r['vout_end'] for r in rs):.4f}")
print("\n".join(out))
