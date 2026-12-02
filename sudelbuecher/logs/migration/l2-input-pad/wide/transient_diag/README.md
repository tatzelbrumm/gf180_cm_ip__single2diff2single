# Transient errors of the deck (enable on pex, step on src): the scratch runs

All with the deck's testbenches as CACE wrote them (`_work/pex_typ/runs/.../enable_params/run_0/tb_enable.spice`,
`_work/src_typ/runs/.../tran_params/run_0/tb_tran.spice`), only the DUT include or one option changed.

| Log | Netlist | Change | Result |
| --- | --- | --- | --- |
| a.log | extracted (pex) | none | Timestep too small at 50.8 ps, vcm#branch |
| d.log | extracted, all 592 wiring capacitors removed | - | runs: t1 1.824 us (enable at 1 us), vd_end 0.5002 V, Iio_on 95.57 uA |
| i.log | extracted, the 2 cap_nmos_06v0 loads as linear 0.22 pF | - | runs: t1 1.576 us, vd_end 0.5002 V, Iio_on 95.57 uA |
| j.log | extracted | method=trap | Timestep too small at 52 ps |
| k.log | extracted | cshunt=1e-18 | Timestep too small at 2.3 ps |
| l.log | source, loads linear 0.22 pF (step test) | - | runs: vlo -0.4995 V, vhi 0.5002 V, t10 1.004 us, t90 1.052 us |

Earlier (RUNLOG): rshunt=1e12, gmin, the vcm wiring capacitors removed: all still fail. A run with `tran 1p 48p`
and `save all` fails at 7.5e-17 s; between t = 0 and that point only the internal currents of the two
cap_nmos_06v0 instances move (cc_moscap -1.1e-4 A, next to gc_moscap -1.2e9 A).
