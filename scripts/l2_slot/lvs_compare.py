#!/usr/bin/env python3
"""The circuit comparison of a KLayout LVS run (lvsdb), apart from the deck's port check (session l2-slot).

The PDK deck ANDs the comparison with `flag_missing_ports` (check_ports=true): a net that carries two different
pin labels fails it although the circuits match. slot_16 joins wrapper pins in metal on purpose (slot16_top.JOINED:
both pads' en_3v3 / en_3v3_b, both pads' vref); this prints the comparison of every circuit, the top circuit's pin
pairs whose layout pin carries more than one name, and every unmatched net / device / pin.

    python3 scripts/l2_slot/lvs_compare.py <lvsdb>
"""
import sys

import klayout.db as db

lvs = db.LayoutVsSchematic()
lvs.read(sys.argv[1])
x = lvs.xref()
bad = 0
for cp in x.each_circuit_pair():
    a, b = cp.first(), cp.second()
    st = cp.status()
    print(f"circuit {a.name if a else None} / {b.name if b else None}: {st}")
    if st not in (db.NetlistCrossReference.Match, db.NetlistCrossReference.MatchWithWarning):
        bad += 1
    for pp in x.each_pin_pair(cp):
        p1, p2 = pp.first(), pp.second()
        n1 = p1.name() if p1 else None
        if (n1 and "," in n1) or pp.status() not in (db.NetlistCrossReference.Match,):
            print(f"  pin {n1} / {p2.name() if p2 else None}: {pp.status()}")
    for np_ in x.each_net_pair(cp):
        if np_.status() not in (db.NetlistCrossReference.Match, db.NetlistCrossReference.MatchWithWarning):
            print(f"  net {np_.first().expanded_name() if np_.first() else None} / "
                  f"{np_.second().expanded_name() if np_.second() else None}: {np_.status()}")
    for dp in x.each_device_pair(cp):
        if dp.status() != db.NetlistCrossReference.Match:
            d1, d2 = dp.first(), dp.second()
            print(f"  device {d1.expanded_name() if d1 else None} / {d2.expanded_name() if d2 else None}: "
                  f"{dp.status()}")
print("COMPARISON:", "MATCH" if bad == 0 else f"{bad} circuit(s) not matching")
