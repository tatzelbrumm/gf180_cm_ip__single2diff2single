#!/usr/bin/env python3
"""docs/migration/l2-slot/BLOCKS.md from the phase 3 blocks' results (macros/<block>/verification/layout/RESULTS.json,
macros/<block>/layout/<block>_route.json).

    python3 scripts/l2_slot/p3report.py
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import p3block as PB  # noqa: E402

ROOT = PB.ROOT
NOTES = {
    "bias_dist_pd": "One row of 25.1 um cells: OA mirror, OA cascodes, BG cascodes, BG mirror (mirrored so that its cb "
                    "pins face the cascodes), then the single transistors in two abutted columns (PBCV, PS0, PS1 | PS2, "
                    "TSP, SPU, TSN).",
    "bg_core_pd": "Bottom row bg_res (its vpg / eb pins on the bottom edge, the others facing up); second row pnp8, "
                  "bg_npair_slot, pmos_bg_mirror, pmos_bg_cascodes and a column MS2 / SKS / MS3 / SPG; l2s_su_bg in a "
                  "third row. Nets cross bg_res on Metal2 (the resistor uses Metal1 only).",
    "bias_tree_rb": "PMOS mirror (pmos_tree_mirror) on the left; right column nmirror_tree_rb, BNC above it, then "
                    "TGN, TDN, TGP abutted in a row on top.",
    "vref_s2d_rb": "F (nfold_rb_slot, no end dummies: DFLD removed by the owner) in a row; SF (l2s_n_w2l6nf2) and "
                   "SPD (l2s_n_w1l1) above it. At slot level SF sits next to NI (decision 3).",
    "bypass_rb": "CBR (capb_vref, 36 x 36 um gate) and CBM (capb_vcm, 24 x 24) side by side, mirrored so that "
                 "their top plates face the ports on the bottom edge.",
    "vcm_rb": "Bottom row RVCM (l2s_rvcm with its four end stripes), BD / BM / MDM (nmirror_bd_slot), SPD; second "
              "row the tail (pmos_vcm_tail), the pair (pmos_rb_tubs, n-well on bt) and CB (capb_cb, 12 x 12).",
    "oa_core_pd": "Bottom row the NMOS pair (oa_npair_slot) with the start-up (l2s_su_oa) above it; upper row the "
                  "PMOS mirror, a column of PMOS single transistors (P8C, P2C, P0C, SVPG), two columns of NMOS ones "
                  "(MC10 / MS2; SKS / MS3) and the triode pair. Ports on the top edge.",
}


def section(name):
    blk = PB.BLOCKS[name]
    base = os.path.join(ROOT, "macros", blk["macro"])
    rf = os.path.join(base, "verification", "layout", "RESULTS.json")
    if not os.path.exists(rf):
        return f"## {name}\n\nNot built yet.\n"
    r = json.load(open(rf))
    rt = json.load(open(os.path.join(base, "layout", name + "_route.json")))
    mu = rt.get("metal_um2", {})
    tot = {L: sum(v.get(L, 0) for v in mu.values()) for L in ("M1", "M2", "M3")}
    m3 = sorted(((n, v["M3"]) for n, v in mu.items() if "M3" in v), key=lambda t: -t[1])
    cells = sorted({c for _, c, *_ in blk["place"]})
    prov = r["primitives"]
    W, H = r["size"]
    rel = os.path.relpath(base, ROOT)
    return f"""## {name}

| item | value |
| --- | --- |
| cell | `{rel}/layout/{name}.gds`, {W} x {H} um ({W * H:.0f} um2) |
| LVS reference | `{rel}/netlist/lvs/{name}.spice` (sheet at {r['sheets_commit']}), KLayout dialect `{name}.cdl` (PDK converter) |
| KLayout DRC (PDK deck) | {r['drc']} |
| KLayout LVS | {'match' if r['lvs'] else 'MISMATCH'} |
| negative LVS ({r['negative']['changed']} W doubled in the reference) | {'fails as expected' if r['negative']['fails'] else 'DID NOT FAIL'} |
| Magic DRC / netgen | {r['magic_drc']} / {'match' if r['netgen'] else 'MISMATCH'} |
| primitives | {', '.join(f"`{c}` ({prov[c]['commit']})" for c in cells)} |
| routing metal | Metal1 {tot['M1']:.0f} um2, Metal2 {tot['M2']:.0f} um2, Metal3 {tot['M3']:.0f} um2 |
| renders | `{rel}/layout/render/{name}.png` (whole, block ports labelled), `{name}_detail.png` |

{NOTES.get(name, '')}

Metal3 per net (um2; port stubs on the bottom edge, crossings, pin jogs where a cell's Metal2 blocks the pin):
{', '.join(f'{n} {a}' for n, a in m3)}.

Latch-up (`lu_check.py --per-well`, design manual 14.3.1, MV limits):

{r['lu_check']}
"""


def main():
    head = """# Phase 3 blocks (session l2-slot): layout follows sheets

The owner (2026-12-03): every layout cell above the primitives has a sheet of the same name and lives in
`macros/<block>/layout/`. Blocks are built only from accepted primitives plus routing, by
`scripts/l2_slot/p3block.py` with the router of `s16_core.py` (Metal1 to Metal3, 0.70 um grid; Metal2 preferred
over Metal3 by cost, Metal2 pins reached on Metal2 where the cells' Metal2 leaves room). Rules: `PRIMITIVE_RELAYOUT.md`
section 5. LVS reference: the block's sheet netlist at claude/g2-slot fd5d2c48 (accepted; the NMOS dummies as the accepted cells draw them).

Rerun (repository root, IIC-OSIC-TOOLS, `source .designinit`):

    python3 scripts/l2_slot/p3prims.py fetch                  # primitives at their accepted commits
    python3 scripts/l2_slot/p3block.py <checkout of claude/g2-slot fd5d2c48> <block> all
    python3 scripts/l2_slot/p3report.py                       # this file

LU.7 (guideline, not coded) below 3 % appears in the large mirror wells, which have their cells' single-row rings
(owner: "double guard ring may be excessive"); reaching 3 % there needs a second contact row or tap strips inside the
arrays, not added. LU.3 / LU.4 (rules) hold in every block.

"""
    out = head + "\n".join(section(n) for n in PB.BLOCKS)
    open(os.path.join(ROOT, "docs", "migration", "l2-slot", "BLOCKS.md"), "w").write(out)
    print("written docs/migration/l2-slot/BLOCKS.md")


if __name__ == "__main__":
    main()
