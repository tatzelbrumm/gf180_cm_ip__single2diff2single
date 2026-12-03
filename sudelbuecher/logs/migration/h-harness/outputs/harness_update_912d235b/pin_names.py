# pin_names.py <slot_16.gds> <reference slot_16.gds> <pad verilog>...: slot labels vs reference labels and vs pad core pins
import re, sys, collections, klayout.db as k
def labels(f):
    l = k.Layout(); l.read(f); t = l.cell("slot_16"); out = collections.defaultdict(list)
    for li in l.layer_indexes():
        i = l.get_info(li)
        for s in t.shapes(li).each():
            if s.is_text(): out[s.text_string].append((f"{i.layer}/{i.datatype}", round(s.dtext.x, 3), round(s.dtext.y, 3)))
    return out
new, ref = labels(sys.argv[1]), labels(sys.argv[2])
print("slot labels: new", len(new), "names /", sum(map(len, new.values())), "texts; reference", len(ref), "names")
print("in reference, not in new:", sorted(set(ref) - set(new)))
print("in new, not in reference:", sorted(set(new) - set(ref)))
moved = sorted(n for n in set(new) & set(ref) if sorted(new[n]) != sorted(ref[n]))
print("same name, other position or layer:", moved)
for f, pfx in zip(sys.argv[3:], ("s16_an_0_", "s16_an_1_")):
    v = open(f).read(); mod = re.search(r"module (\S+)", v).group(1)
    core = [(m.group(2), m.group(1)) for m in re.finditer(r"^\s*(input|output|inout) (\w+);", v, re.M) if m.group(2) not in ("DVDD", "DVSS", "VDD", "VSS", "pad")]
    for p, d in core:
        print(f"  {mod:28s} {p:9s} {d:6s} -> slot label {pfx+p:18s} {'present ' + str(new.get(pfx+p)) if pfx+p in new else 'MISSING'}")
    extra = sorted(n for n in new if n.startswith(pfx) and n[len(pfx):] not in [p for p, _ in core])
    print(f"  slot labels {pfx}* with no {mod} pin: {extra}")
# one point carrying two labels (joined nets)
pos = collections.defaultdict(list)
for n, ps in new.items():
    for p in ps: pos[p].append(n)
print("positions with more than one label:", {str(p): n for p, n in pos.items() if len(n) > 1})
