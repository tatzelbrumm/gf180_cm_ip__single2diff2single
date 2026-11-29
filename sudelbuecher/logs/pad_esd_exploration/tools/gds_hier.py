import sys, klayout.db as kdb
gds, top, depth = sys.argv[1], sys.argv[2], int(sys.argv[3])
ly = kdb.Layout(); ly.read(gds); u = ly.dbu
names = {}
try:
    for l in open(sys.argv[4]):
        a = l.rstrip('\n').split('\t'); names[a[1]] = a[0]
except Exception: pass
def lname(li):
    i = ly.get_info(li); k = f"{i.layer}/{i.datatype}"; return names.get(k, k)
def own(c):
    d = {}
    for li in ly.layer_indexes():
        n = c.shapes(li).size()
        if n: d[lname(li)] = n
    return d
def walk(c, d, pre=""):
    b = c.bbox()
    print(f"{pre}{c.name}  bbox=({b.left*u:.2f},{b.bottom*u:.2f})-({b.right*u:.2f},{b.top*u:.2f})  own shapes: {sum(own(c).values())}  flat insts below: {c.hierarchy_levels()}")
    if d == 0: return
    seen = {}
    for inst in c.each_inst():
        seen.setdefault(inst.cell.name, []).append(inst)
    for n, il in sorted(seen.items()):
        bb = kdb.Box()
        for i in il: bb += i.bbox()
        na = sum(i.na*i.nb for i in il)
        print(f"{pre}  [{len(il)} inst, {na} placements] union bbox=({bb.left*u:.2f},{bb.bottom*u:.2f})-({bb.right*u:.2f},{bb.top*u:.2f})")
        walk(il[0].cell, d-1, pre + "    ")
walk(ly.cell(top), depth)
print("own shapes of top by layer:", own(ly.cell(top)))
