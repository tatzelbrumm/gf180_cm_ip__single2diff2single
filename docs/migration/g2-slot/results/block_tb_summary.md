# Per-block testbenches of slot 16: summary (joint corners)

Plan: `docs/migration/g2-slot/BLOCK_TB_PLAN.md` (approved by the coordinator, 7352f3dc; departures in its last section).
Generator and runner: `scripts/g2slot/block_tb.py` (specs in `tb_specs.py`; this table: `block_tb_summary.py`). Each
testbench: `macros/<dir>/testbenches/xschem/<block>_tb.sch` (the block's symbol alone, ideal sources and loads, named
neighbour stand-ins in a STANDIN code block), run script `run_<block>_tb.py` next to it (`--corners typ|all`,
`--dut <netlist.spice>` swaps the block for e.g. its extracted layout netlist), results `results/<block>_tb_<corners>.md / .json`,
render `render/<block>_tb.png`.

Kinds: **S** spec, **I** IHP original, **P** proposed limit, **R** regression window (not a spec; source run named in each row).
Joint corners: 5 MOS corners with their resistor / MOS-cap corners x -40 / 27 / 125 C x the block's supplies.

| block | rerun | S | I | P | R | failing rows | DUT / git of the run |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `oa_core_pd` | `python3 macros/oa_core_pd/testbenches/xschem/run_oa_core_pd_tb.py --corners all` | - | - | 2/2 | 4/4 | none | sheet, 454f3bd9-dirty |
| `bg_core_pd` | `python3 macros/bg_core_pd/testbenches/xschem/run_bg_core_pd_tb.py --corners all` | - | - | 1/1 | 4/4 | none | sheet, 454f3bd9-dirty |
| `bias_dist_pd` | `python3 macros/bias_dist_pd/testbenches/xschem/run_bias_dist_pd_tb.py --corners all` | 1/1 | 2/2 | 4/4 | 1/1 | none | sheet, 11839d6e |
| `bias_tree_rb` | `python3 macros/pad_ref_rb/testbenches/xschem/run_bias_tree_rb_tb.py --corners all` | - | - | 3/3 | 4/4 | none | sheet, 454f3bd9-dirty |
| `vcm_rb` | `python3 macros/pad_ref_rb/testbenches/xschem/run_vcm_rb_tb.py --corners all` | 2/2 | - | 3/3 | - | none | sheet, 454f3bd9-dirty |
| `vref_s2d_rb` | `python3 macros/pad_ref_rb/testbenches/xschem/run_vref_s2d_rb_tb.py --corners all` | 3/3 | - | - | - | none | sheet, 11839d6e |
| `bypass_rb` | `python3 macros/pad_ref_rb/testbenches/xschem/run_bypass_rb_tb.py --corners all` | - | - | 2/2 | - | none | sheet, 11839d6e |
| `pad_ref_rb` | `python3 macros/pad_ref_rb/testbenches/xschem/run_pad_ref_rb_tb.py --corners all` | 5/5 | - | - | 1/1 | none | sheet, 454f3bd9-dirty |
| `s16_mode` | `python3 macros/s16_ctrl/testbenches/xschem/run_s16_mode_tb.py --corners all` | 3/3 | - | - | - | none | sheet, 11839d6e |
| `s16_ls5` | `python3 macros/s16_ctrl/testbenches/xschem/run_s16_ls5_tb.py --corners all` | 2/2 | - | 2/2 | - | none | sheet, 454f3bd9-dirty |
| `s16_ctrl` | `python3 macros/s16_ctrl/testbenches/xschem/run_s16_ctrl_tb.py --corners all` | 7/7 | - | 2/2 | - | none | sheet, 454f3bd9-dirty |
