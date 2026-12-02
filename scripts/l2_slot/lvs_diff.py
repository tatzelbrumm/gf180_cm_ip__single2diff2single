"""Print what a KLayout LVS run (lvsdb) did not match: nets, devices, pins."""
import sys
import klayout.db as db
lvs = db.LayoutVsSchematic()
lvs.read(sys.argv[1])
xref = lvs.xref()
for cp in xref.each_circuit_pair():
    a, b = cp.first(), cp.second()
    print("circuit", a.name if a else None, b.name if b else None, cp.status())
    for np_ in xref.each_net_pair(cp):
        if np_.status() != db.NetlistCrossReference.Match:
            print("  net", np_.first().expanded_name() if np_.first() else None, "|",
                  np_.second().expanded_name() if np_.second() else None, np_.status())
    for dp in xref.each_device_pair(cp):
        if dp.status() != db.NetlistCrossReference.Match:
            d1, d2 = dp.first(), dp.second()
            def ds(d):
                if d is None:
                    return None
                ts = [d.net_for_terminal(t.id()) for t in d.device_class().terminal_definitions()]
                ps = {p.name: round(d.parameter(p.id()), 3) for p in d.device_class().parameter_definitions() if p.name in ("W", "L")}
                return f"{d.expanded_name()} {d.device_class().name} {[n.expanded_name() if n else None for n in ts]} {ps}"
            print("  dev", ds(d1), "|", ds(d2), dp.status())
