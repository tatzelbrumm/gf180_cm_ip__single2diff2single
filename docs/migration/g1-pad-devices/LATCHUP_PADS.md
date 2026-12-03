# Latch-up rules for the pad devices: which apply, stock `asig_5p0`, gutted pads

Session `g1-pad-devices`, 2026-12-03, on the coordinator's question (l2-input-pad got LU.3 21.02 / LU.4 22.66 um on
the gutted 75 um pad with `scripts/l2_slot/lu_check.py` of `claude/l2-slot` `bf1f9e2e`). Read-only; no layout change.
[V] read in the file named; [I] my geometric reading (scripts and outputs: `sudelbuecher/logs/migration/g1-pad-devices/outputs/latchup/`
on `sudel_buecher`). `DRM:` = `google/gf180mcu-pdk` `de3240d`, `docs/physical_verification/design_manual/`.
Neither the core (LU.*) nor the I/O (IO.*) latch-up rules are coded in the PDK's KLayout deck (`docs/PAD_STRUCTURES.md` 7.1).

## Which rules apply

| | Quote [V] | Source |
| --- | --- | --- |
| scope of the core rules | "core latch-up rules only addresses the latchup immunity from the internal substrate current generation of MOS devices under normal operation. If circuit situations are such that it expects certain device source/drain junctions to be forward biased ... those diffusions must be marked by the “Latchup_MK” layer with zero overlap to that diffusion and follow the I/O latchup rules." | `DRM:drm_14_3.rst:6` |
| what gets the I/O rules | "Use marking layer “Latchup_MK” coinciding with the boundary of the diffusion directly connected to the I/O pad and other diffusions ... (a) diodes that can be potentially forward biased, such as ESD diodes; (b) Nodes that experience significant over voltage ..." | `DRM:drm_14_3_2.rst:6-10` |
| LU.3 / LU.4 (core, MV) | max Psub tap space to every point on NCOMP outside NWELL; max Nwell tap space to every point on PCOMP in Nwell: MV 15 um | `DRM:tables_clear/55_Latch-up_152.csv:40-83` |
| IO.0 | "Non well tap COMP directly connected to PAD is recommended to be marked by “Latchup_MK”" (guideline) | `DRM:tables_clear/56_IO_Latch-up1_156.csv:2-10` |
| IO.1 (a1) | "NCOMP in PSub directly connected to I/O pad must be surrounded by Psub tap inside the Psub without any PCOMP in NWELL in between" | same, `:12-18` |
| IO.1 (a2) | "directly surrounded by an Nwell guard ring (Non broken NCOMP ring inside Nwelll) ... connected to the most positive supply. Max space of Nwell guard ring to the NCOMP ...": 15 um | same, `:19-25` |
| IO.1 (b) | within 15 um of the pad NCOMP: max Nwell tap distance to PCOMP inside Nwell: 2 um | same, `:26-30` |
| IO.2 | minimum recommended Nwell guard ring width 2 um (contact area > 5 % of ring area, guideline) | same, `:32-38` |
| IO.3 (a1), (a2), (b) | PCOMP in Nwell to pad: surrounded by Nwell tap; "directly surrounded by PCOMP guard ring outside Nwell ... lowest potential", max space 15 um; within 10 um: max Psub tap distance to NCOMP outside Nwell 5 um | `DRM:tables_clear/56_IO_Latch-up2_158.csv:3-20` |
| IO.4 | minimum recommended PCOMP guard ring width 2 um | same, `:21-28` |
| layout practice | "Place HVNMOS and HVPMOS as far apart as possible with double guard ring" (guidelines) | `DRM:drm_14_3_4.rst:6-8` |

So the pad's output devices (drains on the pad, under `Latchup_MK`) and its ESD diodes fall under IO.1 to IO.4, not
under the core LU.3 / LU.4 [I from the two quotes above; the manual does not say in so many words that marked diffusions
are exempt from LU.3 / LU.4].

## Results [I]

| Cell | core LU.3 / LU.4 (um, MV <= 15), `lu_check.py` | `Latchup_MK` | IO.1 a1 / a2 (space) / b | IO.2 | IO.3 a1 / a2 (space) / b | IO.4 |
| --- | --- | --- | --- | --- | --- | --- |
| stock `gf180mcu_ocd_io__asig_5p0` | 9.64 / 1.02, ok | **none** (IO.0 guideline not followed) | each N+ stripe in its own P+ tap hole / N+ ring 3.04 um / 1.99 um: ok | 2 um: ok | each P+ stripe in its own N+ tap hole / P+ ring 3.04 um / none in zone: ok | 2 um: ok |
| stock `gf180mcu_ocd_io__in_c` | **21.02 / 22.66** | yes | output block as `asig_in` below | | | |
| stock `gf180mcu_ocd_io__bi_24t` | **20.55 / 28.09** | yes | output block as `asig_out` below | | | |
| gutted `gf180_cm_io__asig_in` | **21.02 / 22.66** (same as `in_c`) | yes, output drains | ok / 6.49 um ok / 0.84 um ok | output block ring >= 2 um ok; CDM diodes' ring **1.95 um** | ok / 14.54 um ok / none in zone | output block ring >= 3.57 um ok; CDM diodes' ring **1.95 um** |
| gutted `gf180_cm_io__asig_out` | **20.55 / 28.09** (same as `bi_24t`) | yes, output drains | ok / 9.02 um ok / 0.84 um ok | as `asig_in` | ok / 10.03 um ok / none in zone | as `asig_in` |

- The LU.3 / LU.4 excess sits in the middle of the output finger arrays (worst points `asig_in` (35.6, 94.3) and
  (36.2, 165.9) um; all 10 offending diffusions are under `Latchup_MK`). The gutting copied these blocks unchanged; the
  stock PDK pads carry the same numbers. The foundry pads' output blocks therefore do not meet LU.3 / LU.4 either, which
  fits the reading that the I/O rules govern them.
- Output blocks, ring by ring: NMOS block P+ tap ring 1.45-1.98 um (IO.1 a1, no width rule), N+/Nwell guard ring
  2.01-5.3 um (IO.2 ok); PMOS block N+/Nwell tap ring 1.84 um at the sides (IO.3 a1, no width rule), P+ guard ring
  3.57-8.1 um (IO.4 ok).
- The CDM block `comp018green_esd_cdm` (on `ana`, behind the ~110 Ohm resistor) has its diodes in 1.95 um N+ and P+ rings
  and no `Latchup_MK`, in the PDK cell as in the stock `in_c`. Counted as I/O diffusions (DRM: "ESD diodes"), its rings
  are 0.05 um short of the 2 um that IO.2 / IO.4 recommend; enclosure and spacing are met. The same holds if the slot
  instances this cell as secondary protection.
- Method limits: rings are closed tap COMP polygons; "space" = gap between the enclosed diffusion's bounding box and the
  ring's inner edge; widths by width checks; connectivity treats the poly resistor as a wire (so the CDM diodes count as
  pad diffusions); guard-ring potentials (most positive / lowest supply) were not checked.

**Answer:** the stock `asig_5p0` meets IO.1 to IO.4 and the core LU.3 / LU.4 (no `Latchup_MK`, a guideline). The gutted
pads meet IO.1 and IO.3 (enclosure, spacing, tap distances) and IO.2 / IO.4 for the output blocks. They exceed LU.3 /
LU.4 exactly as the foundry's `in_c` / `bi_24t` do, in `Latchup_MK`-marked output devices, which the manual assigns to
the I/O rules. The one shortfall is the CDM block's 1.95 um rings against the 2 um recommendation (PDK cell, unchanged).
For `lu_check.py`: exclude diffusion under `Latchup_MK` from LU.3 / LU.4 and check it against IO.1 to IO.4 instead.
