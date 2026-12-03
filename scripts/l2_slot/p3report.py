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
    "bias_dist_pd": "One row of 26 um cells: OA mirror, OA cascodes, BG cascodes, BG mirror (rotated by 180 degrees so "
                    "that its cb pins face the cascodes), then the single transistors in two abutted columns (PBCV, PS0, PS1 | PS2, "
                    "TSP, SPU, TSN).",
    "bg_core_pd": "Bottom row bg_res (its vpg / eb pins on the bottom edge, the others facing up); second row pnp8, "
                  "bg_npair_slot, pmos_bg_mirror, pmos_bg_cascodes and a column MS2 / SKS / MS3 / SPG; l2s_su_bg in a "
                  "third row. Nets cross bg_res on Metal2 (the resistor uses Metal1 only).",
    "bias_tree_rb": "PMOS mirror (pmos_tree_mirror) on the left; right column nmirror_tree_rb, BNC above it, then "
                    "TGN, TDN, TGP abutted in a row on top.",
    "vref_s2d_rb": "F (nfold_rb_slot, no end dummies: DFLD removed by the owner) in a row; SF (l2s_n_w2l6nf2) and "
                   "SPD (l2s_n_w1l1) above it. At slot level SF sits next to NI (decision 3).",
    "bypass_rb": "CBR (capb_vref, 36 x 36 um gate) and CBM (capb_vcm, 24 x 24) side by side, as drawn (R0). "
                 "The MX asked for at build time was a no-op (orientation bug in s16_core.ORIENT, fixed on "
                 "2026-12-03); the router reaches the top plates around the cells. The corrected script rebuilds "
                 "the committed GDS bit for bit.",
    "vcm_rb": "Bottom row RVCM (l2s_rvcm with its four end stripes), BD / BM / MDM (nmirror_bd_slot), SPD; second "
              "row the tail (pmos_vcm_tail), the pair (pmos_rb_tubs, n-well on bt) and CB (capb_cb, 12 x 12).",
    "pad_ref_rb": "Parent of the four sub-blocks, 2 x 2 around one 5.6 um channel: bias_tree_rb and vcm_rb on top "
                  "(ports facing down), vref_s2d_rb (under bias_tree_rb: ni / vbnc short) and bypass_rb (under "
                  "vcm_rb: vcm short) mirrored (MX) below, ports facing up. The block's ports leave on the left edge. "
                  "Sub-blocks are the committed, checked GDS of each; the three copies of l2s_n_w1l1 (one per "
                  "sub-block) are merged into one cell after routing (identical geometry).",
    "s16_ls5": "Input inverter (std_inv_2, vdd3), level_shift_5v, output inverter (hv_inv_1, vdd5), as in the flat "
               "s16_ctrl before. No keeper room (owner's open decision; compactness first). Moved to "
               "macros/s16_ctrl/s16_ls5/ on 2026-12-03 (s16_mode and s16_ctrl have their own directories); "
               "re-checked against fd5d2c48.",
    "s16_mode": "The decoder's 22 standard cells in four abutted rows, alternately mirrored (MX) so that neighbouring "
                "rows share a rail; cells abut within a row. One supply pin per rail is routed, the others are joined "
                "by abutment. Bottom row the output gates (next to the ports), top row the input decoding; routing on "
                "Metal2 / Metal3 over the cells. The cells' common tap subcell is merged into one.",
    "s16_ctrl": "Parent of s16_mode and the eight s16_ls5, plus the switch matrix (ten xgate) and the en_3v3 drivers "
                "(two hv_inv_1); two rows around one 14 um channel. Top row: XLLD, XLLX, XLSB, XLBD and s16_mode "
                "(east end); bottom row: the xgate cluster (west end, four columns at most three high, grouped by "
                "shared nets; XH1 / XH2 under the short columns), then XLRC, XLE, XLO, XLS mirrored. Every sub-block "
                "on the 0.7 um grid (off-grid placement left s16_ls5's adjacent out / out_b / vdd5 stubs "
                "unreachable). bg5 = en5, bg5_b = en5_b (the sheet's 0 V joins). Ports: pad nets on the west edge, "
                "the rest on the east edge (slot floorplan, SLOT_PLAN.md). No keeper room (owner's open decision). "
                "Routed on the eighth attempt.",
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
| {'sub-blocks / primitives' if any(c in PB.BLOCKS for c in cells) else 'primitives'} | {', '.join(f"`{c}` (block, own section)" if c in PB.BLOCKS else f"`{c}` ({prov[c]['commit']})" for c in cells)} |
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

LU.3 / LU.4 (rules) and LU.7 (guideline, >= 3 % tap contact per gate area) hold in every well of every block. The
large mirror wells reach LU.7 with a second contact row in their rings (owner: "Second contact row"; l1-pmos-arrays
fddad169, l2s_p_w12l1nf2 797633ce). Wells without gates (the PNP wells of bg_core_pd) show "-" for LU.7.

Width patch (2026-12-03, `s16_core.WIDTH_FIX`, set by `p3block.py`): a via pad overlapping a wire end at one
corner leaves an S-step whose concave corners are closer than the Metal width rule (Euclidean, as the deck measures);
the router now puts a square of the minimum width on each such pair. Found in s16_mode (M2.1 x 2); a no-op for the
blocks built before (all nine rebuild with an empty flat XOR against their committed GDS).

Orientation (fixed 2026-12-03): `s16_core.ORIENT` passed KLayout fixpoint codes as a rotation, so "MX" placed a cell
R0 and "MY" placed it R180. Blocks built before the fix are labelled with the orientation they got (bias_dist_pd's
BG mirror R180, bypass_rb's capacitors R0) and rebuild bit for bit; pad_ref_rb is the first block with a true MX.

"""
    out = head + "\n".join(section(n) for n in PB.BLOCKS)
    open(os.path.join(ROOT, "docs", "migration", "l2-slot", "BLOCKS.md"), "w").write(out)
    print("written docs/migration/l2-slot/BLOCKS.md")


if __name__ == "__main__":
    main()
