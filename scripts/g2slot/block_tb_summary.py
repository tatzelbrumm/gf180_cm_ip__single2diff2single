"""Builds docs/migration/g2-slot/results/block_tb_summary.md from the blocks' results/<block>_tb_all.md files."""
import re, glob, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
ORDER = ["oa_core_pd", "bg_core_pd", "bias_dist_pd", "bias_tree_rb", "vcm_rb", "vref_s2d_rb", "bypass_rb", "pad_ref_rb",
         "s16_mode", "s16_ls5", "s16_ctrl"]
KIND = {"spec": "S", "IHP original": "I", "proposed limit": "P", "regression": "R"}
L = ["# Per-block testbenches of slot 16: summary (joint corners)", "",
     "Plan: `docs/migration/g2-slot/BLOCK_TB_PLAN.md` (approved by the coordinator, 7352f3dc; departures in its last section).",
     "Generator and runner: `scripts/g2slot/block_tb.py` (specs in `tb_specs.py`; this table: `block_tb_summary.py`). Each",
     "testbench: `macros/<dir>/testbenches/xschem/<block>_tb.sch` (the block's symbol alone, ideal sources and loads, named",
     "neighbour stand-ins in a STANDIN code block), run script `run_<block>_tb.py` next to it (`--corners typ|all`,",
     "`--dut <netlist.spice>` swaps the block for e.g. its extracted layout netlist), results `results/<block>_tb_<corners>.md / .json`,",
     "render `render/<block>_tb.png`.", "",
     "Kinds: **S** spec, **I** IHP original, **P** proposed limit, **R** regression window (not a spec; source run named in each row).",
     "Joint corners: 5 MOS corners with their resistor / MOS-cap corners x -40 / 27 / 125 C x the block's supplies.", "",
     "| block | rerun | S | I | P | R | failing rows | DUT / git of the run |", "| --- | --- | --- | --- | --- | --- | --- | --- |"]
for b in ORDER:
    f = glob.glob(f"{ROOT}/macros/*/testbenches/xschem/results/{b}_tb_all.md")[0]
    d = os.path.relpath(f, ROOT).split("/")[1]
    cnt = {k: [0, 0] for k in "SIPR"}; fails = []; kind = None; ref = "?"
    for l in open(f):
        m = re.match(r"^## (spec|IHP original|proposed limit|regression)", l)
        if m:
            kind = KIND[m.group(1)]
        g = re.search(r"; git ([\w-]+)", l)
        if g:
            ref = g.group(1)
        if kind and l.startswith("| ") and not l.startswith(("| id", "| ---")):
            cols = [c.strip() for c in l.strip().strip("|").split("|")]
            if len(cols) < 6:
                continue
            cnt[kind][0] += 1
            if "FAIL" in cols[5]:
                cnt[kind][1] += 1; fails.append(f"{cols[0]} ({cols[3]}, limit {cols[2]})")
    cell = lambda k: "-" if not cnt[k][0] else f"{cnt[k][0] - cnt[k][1]}/{cnt[k][0]}"
    L.append(f"| `{b}` | `python3 macros/{d}/testbenches/xschem/run_{b}_tb.py --corners all` | {cell('S')} | {cell('I')} | "
             f"{cell('P')} | {cell('R')} | {'; '.join(fails) or 'none'} | sheet, {ref} |")
open(f"{ROOT}/docs/migration/g2-slot/results/block_tb_summary.md", "w").write("\n".join(L) + "\n")
print("\n".join(L[-11:]))
