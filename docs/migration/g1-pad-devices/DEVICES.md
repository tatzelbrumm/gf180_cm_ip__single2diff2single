# Devices of the gutted pads (session g1-pad-devices)

Fixed devices: they are what the pad library drew, not sized by us. Gate-stub table, finger positions and the
reference subcircuits: `macros/gf180_cm_io/README.md` and `macros/gf180_cm_io/netlist/schematic/*.spice` (branch
`claude/g1-pad-devices` of `tatzelbrumm/gf180_cm_ip__single2diff2single`).

| Cell | Device | Type | W per finger (um) | L (um) | Fingers | Terminals | Must match |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `asig_in` | output NMOS = input clamp | `nfet_06v0_dss` (d_sab 3.78, s_sab 0.28) | 38 | 1.15 | 8, gates `ng0`..`ng7` | D PAD, S/B DVSS | - |
| `asig_in` | output PMOS = input clamp | `pfet_06v0_dss` (d_sab 2.78, s_sab 0.28) | 40 | 0.7 | 12, gates `pg0`..`pg7` | D PAD, S/B DVDD | - |
| `asig_out` | output NMOS | `nfet_06v0_dss` | 37 | 0.8 | 6 on `ng0 ng1 ng4 ng5 ng6 ng7` (222 um) | D PAD, S/B DVSS | NMOS replica |
| `asig_out` | NMOS replica, diode-connected | `nfet_06v0_dss` | 37 | 0.8 | 2 (leg 1), D = G = `nrep` (74 um) | S/B DVSS | output NMOS, 1 : 3 |
| `asig_out` | output PMOS | `pfet_06v0_dss` | 60 | 0.7 | 10 on `pg0 pg1 pg2 pg4 pg5 pg6 pg7` (600 um) | D PAD, S/B DVDD | PMOS replica |
| `asig_out` | PMOS replica, diode-connected | `pfet_06v0_dss` | 60 | 0.7 | 2 (leg 2), D = G = `prep` (120 um) | S/B DVDD | output PMOS, 1 : 5 |
| both | series resistor | `ppolyf_u` | 2.5 | 2.8 | 4 in parallel, about 110 Ohm | PAD to `ana`, body DVDD | - |
| both | diode to DVSS | `diode_nd2ps_06v0` | 20 x 1 | | 2 | anode DVSS, cathode `ana` | - |
| both | diode to DVDD | `diode_pd2nw_06v0` | 20 x 1 | | 2 | anode `ana`, cathode DVDD | - |

Drain on PAD per finger (half a shared drain, drawn): 156 um2 (16T NMOS), 124 um2 (16T PMOS), 152 um2 (24T NMOS),
187 um2 (24T PMOS); the reference netlists carry these as `ad`/`pd`. Currents: none in these cells by themselves;
the replica current is set by the bias block that feeds `nrep`/`prep` (output pad session).
