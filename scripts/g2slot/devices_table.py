"""Device table and layout-area estimate of the g2-slot blocks, read from the source netlists.
Area model (estimate, not a layout): MOS = nf * (L + 1.4 um) * (W/nf + 1.2 um) (6 V contacted source/drain and
end caps); MOS capacitor = (W + 1.0)(L + 1.0); poly resistor = (w + 1.0)(l + 2.0); PNP by its drawn size.
Block area = device sum x 2.2 (wells, 6 V well spacing, guard rings, Metal1/Metal2 routing), the factor of the IHP
oa_core_pd v2 layout (2355 um2 for about 1050 um2 of devices) rounded up for the wider 6 V spacings."""
import re, sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
FACTOR = 2.2
PNP = {"pnp_10p00x10p00": 13.0 * 13.0, "pnp_05p00x05p00": 8.0 * 8.0}

def si(x):
    x = x.strip("{}")
    m = re.fullmatch(r"([-+0-9.eE]+)(u|n|p|m|k)?", x)
    return float(m.group(1)) * {"u": 1, "n": 1e-3, "p": 1e-6, "m": 1e3, "k": 1e9, None: 1}[m.group(2)] if m else None

def evalp(expr, params):
    e = expr.strip("{}")
    for k, v in sorted(params.items(), key=lambda kv: -len(kv[0])):
        e = re.sub(rf"\b{k}\b", repr(v), e)
    e = re.sub(r"([0-9.]+)u\b", r"(\1)", e)
    return eval(e)

def parse(path):
    subs, cur, params = {}, None, {}
    joined = []
    for line in open(path):
        if line.startswith("+") and joined:
            joined[-1] = joined[-1].rstrip("\n") + " " + line[1:]
        else:
            joined.append(line)
    for line in joined:
        line = line.strip()
        if line.lower().startswith(".subckt"):
            cur = line.split()[1]; subs[cur] = []; params = {}
        elif line.lower().startswith(".param") and cur:
            for k, v in re.findall(r"(\w+)=(\S+)", line):
                params[k] = si(v)
        elif line.lower().startswith(".ends"):
            cur = None
        elif cur and line[:1] in "XxRr" and not line.startswith("*"):
            tok = line.split()
            kv = dict(re.findall(r"(\w+)=(\S+)", line))
            kvl = {k.lower(): v for k, v in kv.items()}
            dev = next((t for t in tok[1:] if "=" not in t and (t.startswith(("nfet", "pfet", "cap_", "ppolyf", "pnp")))), None)
            if dev is None:
                subs[cur].append(("inst", tok[0], [t for t in tok[1:] if "=" not in t][-1], None, None, None, ""))
                continue
            g = lambda k, d=None: evalp(kvl[k], params) if k in kvl else d
            if dev.startswith(("nfet", "pfet")):
                W, L, nf = g("w"), g("l"), int(g("nf", 1)); m = int(g("m", 1))
                area = m * nf * (L + 1.4) * (W / nf + 1.2)
                subs[cur].append(("mos", tok[0], dev, W, L, nf, f"{area:.1f}"))
            elif dev.startswith("cap_"):
                W, L = g("c_width"), g("c_length")
                subs[cur].append(("cap", tok[0], dev, W, L, 1, f"{(W+1)*(L+1):.1f}"))
            elif dev.startswith("ppolyf"):
                W, L = g("r_width"), g("r_length")
                subs[cur].append(("res", tok[0], dev, W, L, 1, f"{(W+1)*(L+2):.1f}"))
            elif dev.startswith("pnp"):
                m = int(g("m", 1))
                subs[cur].append(("pnp", tok[0], dev, None, None, m, f"{PNP.get(dev, 100)*m:.1f}"))
    return subs

def flat_area(subs, name):
    tot = 0.0
    for kind, inst, dev, W, L, nf, a in subs.get(name, []):
        tot += flat_area(subs, dev) if kind == "inst" else float(a)
    return tot

if __name__ == "__main__":
    for path in sys.argv[1:]:
        subs = parse(path)
        for name, rows in subs.items():
            print(f"\n#### `{name}` ({os.path.relpath(path, ROOT)})\n")
            print("| Device | Type | W (um) | L (um) | nf | est. area (um2) |\n|---|---|---|---|---|---|")
            for kind, inst, dev, W, L, nf, a in rows:
                if kind == "inst":
                    print(f"| {inst} | instance of `{dev}` | | | | {flat_area(subs, dev):.0f} |")
                else:
                    print(f"| {inst} | {dev} | {'' if W is None else f'{W:g}'} | {'' if L is None else f'{L:g}'} | {nf} | {a} |")
            da = flat_area(subs, name)
            print(f"\nDevice area {da:.0f} um2; block estimate x{FACTOR} = **{da*FACTOR:.0f} um2**.")
