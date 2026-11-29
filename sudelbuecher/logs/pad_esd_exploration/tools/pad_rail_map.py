"""Rail map of a pad: per supply net, the y intervals covered by Metal3 of the rail cell (pad coordinates),
and the Metal3 shapes of the resistor-and-diode block with their nets."""
import sys, klayout.db as kdb
sys.path.insert(0, sys.argv[3])
from gut_pad import extract
gds, top = sys.argv[1], sys.argv[2]
ly = kdb.Layout(); ly.read(gds); u = ly.dbu; tc = ly.cell(top)
l2n, R = extract(ly, tc)
f = lambda v: f"{v*u:.2f}"
base = [i for i in tc.each_inst() if "BASE" in i.cell.name or i.cell.name.endswith("_base")][0]
cdm = [i for i in base.cell.each_inst() if i.cell.name == "comp018green_esd_cdm"][0]
cb = cdm.bbox().transformed(base.trans); print("cdm block in pad coordinates: y", f(cb.bottom), "..", f(cb.top), "x", f(cb.left), "..", f(cb.right), "| base origin y", f(base.trans.disp.y))
win = kdb.Region(kdb.Box(cb.left, 0, cb.right, 400000000))
for net in l2n.netlist().circuit_by_name(top).each_net():
    if not net.name: continue
    m3 = l2n.shapes_of_net(net, R["m3"], True)
    col = (m3 & win).merged()
    iv = sorted({(p.bbox().bottom, p.bbox().top) for p in col.each()})
    mg = []
    for a, b in iv:
        if mg and a <= mg[-1][1]: mg[-1][1] = max(mg[-1][1], b)
        else: mg.append([a, b])
    print(f"{net.name:5s} Metal3 over the block's columns, y intervals:", " ".join(f"{f(a)}-{f(b)}" for a, b in mg)[:600])
    inblk = (m3 & kdb.Region(cb)).merged()
    v2 = (l2n.shapes_of_net(net, R["v2"], True) & kdb.Region(cb))
    if not v2.is_empty(): print(f"      Via2 of {net.name} inside the block: {v2.count()} boxes, y {f(v2.bbox().bottom)}..{f(v2.bbox().top)}, x {f(v2.bbox().left)}..{f(v2.bbox().right)}")
