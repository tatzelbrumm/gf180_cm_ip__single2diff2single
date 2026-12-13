# pad_ref_rb_tb: typical, 27 C

Testbench `pad_ref_rb_tb.sch` (the rb_v6 bench drawn); rerun `python3 macros/pad_ref_rb/testbenches/xschem/run_pad_ref_rb_tb.py --all`. Limits and corners: the CACE deck `macros/pad_ref_rb/verification/cace/pad_ref_rb.yaml` (results `verification/cace/results/`).

| ref | vdd (V) | vcm (V) | vref (V) | Ib (uA) | iref (uA) | start-up vcm / vref (us) |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| OA | 3.0 | 1.0986 | 0.6167 | 10.51 | 4.877 | 0.36 / 0.32 |
| OA | 3.3 | 1.1040 | 0.6197 | 10.57 | 4.880 | 0.82 / 0.18 |
| OA | 5.0 | 1.1307 | 0.6356 | 10.94 | 4.893 | -0.08 / -0.11 |
| OA | 5.5 | 1.1391 | 0.6422 | 11.14 | 4.900 | -0.17 / -0.18 |
| bandgap | 3.0 | 1.0987 | 0.6294 | 10.97 | 5.095 | 0.39 / 0.39 |
| bandgap | 3.3 | 1.1041 | 0.6337 | 11.08 | 5.120 | 0.69 / 0.67 |
| bandgap | 5.0 | 1.1307 | 0.6561 | 11.70 | 5.244 | 0.02 / -0.03 |
| bandgap | 5.5 | 1.1392 | 0.6646 | 11.98 | 5.281 | 0.03 / -0.01 |
