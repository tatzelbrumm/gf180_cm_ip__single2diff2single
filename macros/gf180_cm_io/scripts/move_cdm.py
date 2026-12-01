# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Variant of a delivered pad layout with the resistor-and-diode block comp018green_esd_cdm moved sideways.

Why sideways only: the block's five supply parts reach the Metal3 rails through its own Via2/Metal3; the rails run
across the full pad width, so a horizontal move keeps every part under the same rail, while a vertical move breaks
the sequence (docs/PAD_STRUCTURES.md section 16.3).

What moves by dx (base cell coordinates): the cdm instance, and every Metal1/Via1/Metal2 shape of the base cell itself
that belongs to a net touching the block other than PAD (the ana stub, the clipped wiring of the block's own nets,
including its Via2 taps to the rail bands above the block),
and the ana label in the pad's top cell. The PAD strap (Metal2, 2 um wide, from the PAD lattice over the PMOS row up
into the block) is cut at the top of the stubs and rerouted: its lower part stays up to y_jog1, a 2 um Metal2 jog
at y_jog0..y_jog1 runs to the new x, and the upper part rises from there into the moved block.

usage: python3 -I move_cdm.py <in.gds.gz> <top> <out.gds.gz> <dx um> [<jog y0 in pad coordinates, default 210.1>]
Prints the moved shapes per net and the contact check (scripts/pad_gut/gut_pad.py: named_contacts): per named net,
the contacts before and after, with the moved ones shifted back by -dx; XOR must be empty.
"""
import os
import sys

import klayout.db as kdb

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../../../scripts/pad_gut"))
import gut_pad  # noqa: E402

L = {"m1": (34, 0), "v1": (35, 0), "m2": (36, 0), "v2": (38, 0)}


def contacts(ly, top):
    l2n, R = gut_pad.extract(ly, top)
    return gut_pad.named_contacts(l2n, R, top.name, kdb.Region(top.bbox())), l2n, R


def main():
    src, top_name, out, dx_um = sys.argv[1:5]
    jog0_pad = float(sys.argv[5]) if len(sys.argv) > 5 else 210.1
    ly = kdb.Layout(); ly.read(src)
    u = ly.dbu
    top = ly.cell(top_name); base = ly.cell(top_name + "_base")
    bi = [i for i in top.each_inst() if i.cell_index == base.cell_index()][0]
    cdm = [i for i in base.each_inst() if i.cell.name == "comp018green_esd_cdm"][0]
    dx = int(round(float(dx_um) / u))
    yoff = bi.trans.disp.y
    before, l2n, R = contacts(ly, top)
    cbox = cdm.bbox()
    win = kdb.Region(cbox.enlarged(3000, 3000))
    circ = l2n.netlist().circuit_by_name(base.name)
    move = {k: kdb.Region() for k in L}
    strap = None
    for n in circ.each_net():
        near = {k: l2n.shapes_of_net(n, R[k], False) for k in L}
        if all(r.interacting(win).is_empty() for r in near.values()):
            continue
        if any(not r.interacting(win).is_empty() and not (r - win).is_empty() and
               r.bbox().bottom < cbox.bottom - 3000 for r in near.values()):
            # the net comes from below the block: the PAD strap
            s = near["m2"].interacting(win)
            if strap is not None or s.count() != 1 or not near["m1"].interacting(win).is_empty():
                raise SystemExit(f"unexpected net from below the block: {n.expanded_name()} {s}")
            strap = list(s.each())[0].bbox()
            print(f"PAD strap (net {n.expanded_name() or n.cluster_id}): base {strap.to_dtype(u)}")
            continue
        for k in L:
            move[k] += near[k]
        print(f"moves with the block: net {n.expanded_name() or n.cluster_id}: " +
              ", ".join(f"{k} {near[k].count()}" for k in L if near[k].count()))
    if strap is None:
        raise SystemExit("PAD strap not found")
    # remove the shapes that move (base cell's own shapes), re-insert shifted
    for k, reg in move.items():
        li = ly.layer(*L[k])
        if reg.is_empty():
            continue
        for sh in list(base.shapes(li).each()):
            if not (kdb.Region(sh.polygon) & reg).is_empty() and (kdb.Region(sh.polygon) - reg).is_empty():
                base.shapes(li).erase(sh)
        base.shapes(li).insert(reg.moved(dx, 0))
    cdm.transform(kdb.Trans(dx, 0))
    # PAD strap reroute (Metal2)
    li = ly.layer(*L["m2"])
    for sh in list(base.shapes(li).each()):
        if sh.polygon.bbox() == strap:
            base.shapes(li).erase(sh)
    j0 = int(round(jog0_pad / u)) - yoff
    j1 = j0 + 2000
    w = strap.width()
    for b in (kdb.Box(strap.left, strap.bottom, strap.right, j1),
              kdb.Box(min(strap.left, strap.left + dx), j0, max(strap.right, strap.right + dx), j1),
              kdb.Box(strap.left + dx, j0, strap.right + dx, strap.top)):
        base.shapes(li).insert(b)
    print(f"PAD strap rerouted: jog y {j0 * u:.3f}-{j1 * u:.3f} (base) = {(j0 + yoff) * u:.3f}-{(j1 + yoff) * u:.3f} "
          f"(pad), new riser x {(strap.left + dx) * u:.3f}-{(strap.right + dx) * u:.3f} (base), width {w * u:.2f}")
    # ana label in the top cell
    for lname in ((36, 10),):
        lt = ly.layer(*lname)
        for sh in list(top.shapes(lt).each()):
            if sh.is_text() and sh.text_string == "ana":
                t = sh.text
                t.trans = kdb.Trans(t.trans.rot, t.trans.is_mirror(), t.trans.disp + kdb.Vector(dx, 0))
                sh.text = t
                print("ana label moved to", (t.trans.disp * u))
    ly.write(out)
    # contact check
    ly2 = kdb.Layout(); ly2.read(out)
    after, _, _ = contacts(ly2, ly2.cell(top_name))
    newbox = kdb.Region(cdm.bbox().transformed(bi.trans))     # the block itself: base-cell shapes that moved carry no contacts
    ok = True
    print("contact check (gut_pad.named_contacts): net: before / after / XOR after shifting moved contacts by -dx")
    for k in sorted(set(before) | set(after)):
        a, b = before.get(k, kdb.Region()), after.get(k, kdb.Region())
        back = (b & newbox).moved(-dx, 0) + (b - newbox)
        x = (a ^ back.merged()).count()
        ok &= a.count() == b.count() and x == 0
        print(f"  {k}: {a.count()} / {b.count()} / {x}")
    print("CONTACT_CHECK", "ok" if ok else "FAILED")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
