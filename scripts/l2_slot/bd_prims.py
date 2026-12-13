#!/usr/bin/env python3
"""Matched PMOS arrays of the redesigned bias_dist_pd and of s16_bias_rx (session l2-slot, 13 Dec; owner: "I want
common centroid"), built with l1-pmos-arrays' generator as it is (scripts/primitives/pmos_build.py, pmos_slot.py at
claude/l1-pmos-arrays 52fd4122, pinned; git archive into scripts/l2_slot/.cache/src_pmos_52fd). Outputs and checks as
pmos_build does them (KLayout DRC, LVS, negative test, Magic DRC + netgen), under macros/l2_slot_primitives/bd/.

Mirrors (rot_mirror: two rows of 2-finger slots on one horizontal gate line per row, point-symmetric assignment =
common centroid, end dummies on the gate line, sources on the n+ ring, drains into the middle channel):
  bd_oa_mirror   vpg_oa  PM_{irb,s2d_iref,d2s_iref,iref}_oa        80/4 nf 20 each (W 4 units), 20 columns (2ccae785)
  bd_bg_mirror   vpg_bg  PM_{irb,ivcm,s2d_iref,d2s_iref,iref}_bg   24/4 nf 4 (W 6 units), 5 columns
  bd_ext_mirror  vpg_e   PM_{irb,ivcm,s2d_iref,d2s_iref}_ext        24/4 nf 4, 4 columns
  bd_h1_mirror   vpg_h1  PM_{irb,ivcm}_hb                           24/4 nf 4, 2 columns
  bd_h0_mirror   vpg_h0  PM_{s2d_iref,d2s_iref}_hb                  24/4 nf 4, 2 columns
  rx_mpr         vpg     MPR (s16_bias_rx), 24/4 nf 4, 1 column; its drain pin vpg_d is joined to the gate by the block
Cascode pairs on one gate line (gate_stack, irb and ivcm share the select line vpcl_irb_<src>):
  bd_{oa,bg,hb,ext}_casc   PC_irb_<src> / PC_ivcm_<src>

    python3 scripts/l2_slot/bd_prims.py fetch
    python3 scripts/l2_slot/bd_prims.py [cell ...]
"""
import functools
import io
import os
import shutil
import subprocess
import sys
import tarfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
GEN = "52fd4122"
SRC = os.path.join(HERE, ".cache", "src_pmos_52fd")
OUT = os.path.join(ROOT, "macros", "l2_slot_primitives", "bd")


def fetch():
    shutil.rmtree(SRC, ignore_errors=True)
    os.makedirs(SRC)
    tar = subprocess.run(["git", "-C", ROOT, "archive", GEN, "scripts/primitives"], capture_output=True, check=True).stdout
    tarfile.open(fileobj=io.BytesIO(tar)).extractall(SRC, filter="data")


def cells():
    import pmos_slot as S
    rm = S.rot_mirror
    leg = lambda ch, src, u: (f"PM_{ch}_{src}", f"c_{ch}_{src}", u)  # noqa: E731
    five = ("irb", "ivcm", "s2d_iref", "d2s_iref", "iref")
    four = ("irb", "ivcm", "s2d_iref", "d2s_iref")
    out = {
        # g2-slot 2ccae785 (owner 13 Dec: vcm from the bandgap only): ivcm has no OA leg any more, four legs x 20
        "bd_oa_mirror": (functools.partial(rm, [leg(c, "oa", 20) for c in ("irb", "s2d_iref", "d2s_iref", "iref")]),
                         dict(gate="vpg_oa", ncols=20, gap=1.60, ring_rows=2, cell_name="bd_oa_mirror"),
                         ("c_irb_oa", "vpg_oa")),
        "bd_bg_mirror": (functools.partial(rm, [leg(c, "bg", 4) for c in five]),
                         dict(w=6.0, gate="vpg_bg", ncols=5, gap=1.60, ring_rows=2, cell_name="bd_bg_mirror"),
                         ("c_irb_bg", "vpg_bg")),
        "bd_ext_mirror": (functools.partial(rm, [leg(c, "ext", 4) for c in four]),
                          dict(w=6.0, gate="vpg_e", ncols=4, gap=1.60, ring_rows=2, cell_name="bd_ext_mirror"),
                          ("c_irb_ext", "vpg_e")),
        "bd_h1_mirror": (functools.partial(rm, [leg(c, "hb", 4) for c in ("irb", "ivcm")]),
                         dict(w=6.0, gate="vpg_h1", ncols=2, gap=1.60, ring_rows=2, cell_name="bd_h1_mirror"),
                         ("c_irb_hb", "vpg_h1")),
        "bd_h0_mirror": (functools.partial(rm, [leg(c, "hb", 4) for c in ("s2d_iref", "d2s_iref")]),
                         dict(w=6.0, gate="vpg_h0", ncols=2, gap=1.60, ring_rows=2, cell_name="bd_h0_mirror"),
                         ("c_s2d_iref_hb", "vpg_h0")),
        "rx_mpr": (functools.partial(rm, [("MPR", "vpg_d", 4)]),
                   dict(w=6.0, gate="vpg", ncols=1, gap=1.60, ring_rows=2, cell_name="rx_mpr"), ("vpg_d", "vpg")),
    }
    # receivers absorbed (owner 13 Dec 06:15): each receiver's MPR (24/4 nf 4, diode on its vpg) as one more 4-unit
    # device in the array of its own legs, same end dummies; its drain pin vpg_<x>_d is joined to the gate by the block
    out["bd_h0rx_mirror"] = (functools.partial(rm, [leg(c, "hb", 4) for c in ("s2d_iref", "d2s_iref")]
                                               + [("MPR_h0", "vpg_h0_d", 4)]),
                             dict(w=6.0, gate="vpg_h0", ncols=3, gap=1.60, ring_rows=2, cell_name="bd_h0rx_mirror"),
                             ("c_s2d_iref_hb", "vpg_h0"))
    out["bd_h1rx_mirror"] = (functools.partial(rm, [leg(c, "hb", 4) for c in ("irb", "ivcm")] + [("MPR_h1", "vpg_h1_d", 4)]),
                             dict(w=6.0, gate="vpg_h1", ncols=3, gap=1.60, ring_rows=2, cell_name="bd_h1rx_mirror"),
                             ("c_irb_hb", "vpg_h1"))
    out["bd_extrx_mirror"] = (functools.partial(rm, [leg(c, "ext", 4) for c in four] + [("MPR_e", "vpg_e_d", 4)]),
                              dict(w=6.0, gate="vpg_e", ncols=5, gap=1.60, ring_rows=2, cell_name="bd_extrx_mirror"),
                              ("c_irb_ext", "vpg_e"))
    # each receiver's MPRC (12/1 nf 2, diode on its vpc, source on its vpg): its own gate line vpc_<x>, the legs'
    # cascode fingers (gate_stack, 6 um fingers)
    for x in ("h0", "h1", "e"):
        out[f"rx_mprc_{x}"] = (functools.partial(S.gate_stack, [(f"MPRC_{x}", 6.0, f"vpg_{x}", f"vpc_{x}_d")]),
                               dict(nf=2, l=1.0, gate=f"vpc_{x}", cell_name=f"rx_mprc_{x}"), (f"vpc_{x}_d", f"vpc_{x}"))
    for src, wf, nf in (("oa", 4.0, 5), ("bg", 6.0, 2), ("hb", 6.0, 2), ("ext", 6.0, 2)):
        out[f"bd_{src}_casc"] = (functools.partial(S.gate_stack, [(f"PC_irb_{src}", wf, f"c_irb_{src}", "d_irb"),
                                                                  (f"PC_ivcm_{src}", wf, f"c_ivcm_{src}", "ivcm")]),
                                 dict(nf=nf, l=1.0, gate=f"vpcl_irb_{src}", cell_name=f"bd_{src}_casc"),
                                 ("d_irb", "ivcm"))
    return out


OUT_N = os.path.join(ROOT, "macros", "l2_slot_primitives", "bd_n")


def nmos(names=("rx_mn",)):
    """NMOS gate lines with l1-nmos-arrays' generator (scripts/primitives/nmos, same pinned commit): rx_mn = the
    receiver's diode / mirror MN1 (d iin) and MN2 (d n2), 6 / 6 um each, on ONE gate line iin (L 6): end dummy (1 um,
    D = S = vss), MN1, MN2, end dummy; checks and outputs by run_nmos.py under macros/l2_slot_primitives/bd_n/"""
    nd = os.path.join(SRC, "scripts", "primitives", "nmos")
    sys.path.insert(0, nd)
    sys.path.insert(0, os.path.dirname(nd))
    import nmos_arrays as NA
    import run_nmos

    def rx_mn_line(**k):
        row = [NA._dum(NA.END_DUM), NA._isl("MN1", 6.0, "vss", "iin"), NA._isl("MN2", 6.0, "vss", "n2"),
               NA._dum(NA.END_DUM)]
        return NA._line_spec("rx_mn", [dict(gate="iin", l=6.0, islands=row)], 6.0, 6.0, opts=dict(NA.COMPACT),
                             meta=dict(pattern=["* MN1 MN2 *"]), **{**NA.CKW, **k})
    NA.PRIMITIVES["rx_mn"] = rx_mn_line
    try:
        run_nmos.main(list(names) + ["--out", OUT_N])
    except SystemExit as e:
        print("run_nmos exit", e.code)
    for n in names:
        print(f"{n}: Metal2 labels added for {m2_labels(os.path.join(OUT_N, 'layout', 'gds', n + '.gds'))}")


def m2_labels(gds):
    """a Metal1 pin label (34/10) that lies under Metal2 of the cell (the gate line's Metal2 inside the ring, which joins
    the two rows' gate heads; skill R10) gets the same label on Metal2 (36/10): l2-slot's router reaches a pin only on
    the shape it is labelled on, and treats the cell's Metal2 as an obstacle. No geometry changes."""
    import klayout.db as db
    ly = db.Layout()
    ly.read(gds)
    t = ly.top_cell()
    m2 = db.Region(t.shapes(ly.layer(36, 0))).merged()
    m1 = db.Region(t.shapes(ly.layer(34, 0))).merged()
    v1 = db.Region(t.shapes(ly.layer(35, 0)))
    lab2 = ly.layer(36, 10)
    have = {(s.text.string, s.text.x, s.text.y) for s in t.shapes(lab2).each() if s.is_text()}
    added = []
    for s in list(t.shapes(ly.layer(34, 10)).each()):
        if not s.is_text():
            continue
        pt = db.Point(s.text.x, s.text.y)
        p2 = [q for q in m2.each() if q.inside(pt)]
        p1 = [q for q in m1.each() if q.inside(pt)]
        # only where that Metal2 is the same net: a Via1 inside both the labelled Metal1 shape and the Metal2 shape (a
        # drain track's label under the gate line's Metal2, which crosses the channel, gets no copy)
        same = p1 and p2 and not (v1 & db.Region(p1[0]) & db.Region(p2[0])).is_empty()
        if same and (s.text.string, pt.x, pt.y) not in have:
            t.shapes(lab2).insert(db.Text(s.text.string, db.Trans(pt.x, pt.y)))
            added.append(s.text.string)
    if added:
        ly.write(gds)
    return added


def main(names):
    sys.path.insert(0, os.path.join(SRC, "scripts", "primitives"))
    import pmos_build as PBLD
    PBLD.OUT = OUT
    tab = cells()
    PBLD.PRIMITIVES.update(tab)
    names = names or list(tab)
    res = [PBLD.build(n) for n in names]
    for n in names:
        print(f"{n}: Metal2 labels added for {m2_labels(os.path.join(OUT, 'layout', n + '.gds'))}", flush=True)
    PBLD.magic_all(names)
    return res


if __name__ == "__main__":
    if sys.argv[1:2] == ["nmos"]:
        nmos(sys.argv[2:] or ("rx_mn",))
    elif sys.argv[1:2] == ["fetch"]:
        fetch()
        print(f"fetched l1-pmos-arrays {GEN} scripts/primitives into {SRC}")
    else:
        main(sys.argv[1:])
