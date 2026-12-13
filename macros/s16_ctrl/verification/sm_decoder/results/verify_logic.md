# s16_sm_decoder: exhaustive logic check

Netlist: xschem of `s16_sm_decoder.sch`, 173 top-level instances; cell functions from `gf180mcu_as_sc_mcu7t3v3__tt_025C_3v30.lib`; s16_ls5 as out = in, out_b = NOT in.

Vectors: all 33554432 combinations of `enable` and `dig_in[23:0]` (2^25). Outputs compared: 81.

**Result: PASS**, 0 mismatching output bits.

Run time: 1 s.

| Output | vectors where the reference is 1 | mismatches |
| --- | --- | --- |
| `ld` | 1048576 | 0 |
| `ld_b` | 32505856 | 0 |
| `lx` | 1048576 | 0 |
| `lx_b` | 32505856 | 0 |
| `sb` | 1572864 | 0 |
| `sb_b` | 31981568 | 0 |
| `bd` | 524288 | 0 |
| `bd_b` | 33030144 | 0 |
| `vcm_rep` | 1048576 | 0 |
| `vcm_rep_b` | 32505856 | 0 |
| `vcm_hb` | 1048576 | 0 |
| `vcm_hb_b` | 32505856 | 0 |
| `vcm_ext` | 1048576 | 0 |
| `vcm_ext_b` | 32505856 | 0 |
| `vcm_off` | 30408704 | 0 |
| `vref_rep` | 1310720 | 0 |
| `vref_rep_b` | 32243712 | 0 |
| `vref_hb` | 1048576 | 0 |
| `vref_hb_b` | 32505856 | 0 |
| `vref_ext` | 786432 | 0 |
| `vref_ext_b` | 32768000 | 0 |
| `vref_off` | 30408704 | 0 |
| `mon_vcm` | 589824 | 0 |
| `mon_vcm_b` | 32964608 | 0 |
| `mon_vref` | 589824 | 0 |
| `mon_vref_b` | 32964608 | 0 |
| `s2d_oa` | 1048576 | 0 |
| `s2d_oa_b` | 32505856 | 0 |
| `s2d_bg` | 1048576 | 0 |
| `s2d_bg_b` | 32505856 | 0 |
| `s2d_hb` | 1048576 | 0 |
| `s2d_hb_b` | 32505856 | 0 |
| `s2d_ext` | 1048576 | 0 |
| `s2d_ext_b` | 32505856 | 0 |
| `d2s_oa` | 1048576 | 0 |
| `d2s_oa_b` | 32505856 | 0 |
| `d2s_bg` | 1048576 | 0 |
| `d2s_bg_b` | 32505856 | 0 |
| `d2s_hb` | 1048576 | 0 |
| `d2s_hb_b` | 32505856 | 0 |
| `d2s_ext` | 1048576 | 0 |
| `d2s_ext_b` | 32505856 | 0 |
| `irb_oa` | 1048576 | 0 |
| `irb_oa_b` | 32505856 | 0 |
| `irb_bg` | 1048576 | 0 |
| `irb_bg_b` | 32505856 | 0 |
| `irb_hb` | 1048576 | 0 |
| `irb_hb_b` | 32505856 | 0 |
| `irb_ext` | 1048576 | 0 |
| `irb_ext_b` | 32505856 | 0 |
| `iref_oa` | 442368 | 0 |
| `iref_oa_b` | 33112064 | 0 |
| `iref_bg` | 442368 | 0 |
| `iref_bg_b` | 33112064 | 0 |
| `ext_in` | 2424832 | 0 |
| `ext_in_b` | 31129600 | 0 |
| `en_rxe` | 2424832 | 0 |
| `en_rxh0` | 1835008 | 0 |
| `en_rxh1` | 1048576 | 0 |
| `en_s2d` | 3145728 | 0 |
| `en_d2s` | 3145728 | 0 |
| `en_oa` | 2555904 | 0 |
| `en_oa_b` | 30998528 | 0 |
| `en_bg` | 2555904 | 0 |
| `en_bg_b` | 30998528 | 0 |
| `en_rb` | 4194304 | 0 |
| `en_rb_b` | 29360128 | 0 |
| `bch_s2d_b` | 30408704 | 0 |
| `bch_d2s_b` | 30408704 | 0 |
| `dig_out[11]` | 21460992 | 0 |
| `dig_out[10]` | 4415488 | 0 |
| `dig_out[9]` | 17268736 | 0 |
| `dig_out[8]` | 17334272 | 0 |
| `dig_out[7]` | 17383424 | 0 |
| `dig_out[6]` | 8650752 | 0 |
| `dig_out[5]` | 17235968 | 0 |
| `dig_out[4]` | 9027584 | 0 |
| `dig_out[3]` | 17416192 | 0 |
| `dig_out[2]` | 17563648 | 0 |
| `dig_out[1]` | 9175040 | 0 |
| `dig_out[0]` | 17825792 | 0 |
