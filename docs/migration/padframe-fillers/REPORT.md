# Wider custom pads from absorbed pad-frame fillers: feasibility report

Session `padframe-fillers`, branch `claude/padframe-fillers` of `tatzelbrumm/gf180_cm_ip__single2diff2single`,
2026-12-01. Task: `docs/launch/PADFRAME_FILLER_TASK.md` (branch `migration`). Harness read: fork
`tatzelbrumm/gf180mcu_ocd_chipalooza`, branch `custom_padframe` @ `c66d733` (scratch clone, nothing pushed); upstream
`RTimothyEdwards/gf180mcu_ocd_chipalooza` `main` @ `fd1c3ba` for comparison. Slot 15: `no2/gf180mcu_no2_chipalooza_3__usb_tests`
@ `bb56245` (gitea.osmocom.org). Marks: **[V]** verified from a file or run named here, **[I]** inferred, **[U]** unverified.

## Answer: how difficult

**Easy and low-risk on the harness side; the real work is drawing the wide pad.** Every pad of the frame is separated
from the next by a plain run of filler cells, 95 um on the left and right sides (pitch 170 um) and 127 um on top and
bottom (pitch 202 um) [V]. The generator places pads and fillers one after another and advances by each cell's own
abutment box, so a wider pad cell takes the room of the fillers it replaces and **no other pad moves** [V, prototype].
The prototype (one 170 um wide `gf180_cm_io__asig_out_w` at `s16_an[1]`, absorbing the 95 um gap beside it, rails
continued by rails-only copies of the PDK fillers) went through `make config`, `make padframe` and `make wrappers` of the
fork unchanged except for one deleted template line, with all 79 other pad positions identical and the slot 16 wrapper
labels identical [V]. The harness change for a clean version is **about 80 to 120 lines** in `scripts/parse_config.py`,
`scripts/gen_padframe_template.tcl` and the two custom-pad checks, **about 2 to 4 hours**, risk to other slots **low**
(gaps are only trimmed next to a pad that declares a width; with no wide pad declared the generated script is byte for
byte the same). **The harness maintainer must accept it**, because it changes the frame generator and the pad-frame
contract ("a custom pad is 75 x 350 um", `custom_pads/README.md`); the owner can prepare the patch on the fork. For
slot 16 it buys a lot: one absorbed 95 um gap adds about **25000 um2** of device area under the rails (M1/M2 free),
so a widened pad offers about **33000 um2** against the 13910 um2 (output) and 12805 um2 (input) the amplifiers
measured before routing: **a class-AB buffer fits, with margin for routing** [I, area count below]. Slot 15's USB
transmitter cells (75 um wide) would fit the same way into the gaps beside its pads, but that needs its designer.

## Assumptions

1. A pad may abut its neighbour directly or a filler of any length; the fillers only space the bond pads. The PDK's own
   frame does this (fill1, fill5, fill10, fillnc in any mix) [V, `gen_padframe_template.tcl`]; I did not find a
   minimum gap rule between `gf180mcu_ocd_io` cells in the PDK [U].
2. **The bond pad stays where it is**: the wide pad grows only on the side(s) whose filler it absorbs, so the bond
   pad pitch, the package and the bonding diagram are unchanged [V for the prototype: pad part at chip y 1817 to 1892
   as before, `prototype/inventory_prototype.txt`].
3. Removing filler cells removes their supply decoupling (each `fill10` holds about 1490 um2 of poly over COMP, a MOS
   capacitor between the ring rails, layers 22/30/32/55/204 from y 64 to 350) [V, layer dump of the PDK GDS]. Losing
   2 to 4 of the 84 gaps of the ring is assumed harmless [I]; the wide pad can redraw part of it.
4. The free-area numbers below use the margins of `macros/gf180_cm_io/docs/ROOM_AND_LAYERS.md` (2 um to anything
   existing); no DRC was run on any wide-pad content.

## 1. Filler inventory

Full table for all 80 pads: `FILLER_INVENTORY.md` (this folder) [V], from `magic/gf180mcu_padframe.mag` built by
`make clean-config config padframe` in the scratch clone, parsed by `prototype/inventory.py`
(`python3 -I inventory.py magic/gf180mcu_padframe.mag widths.txt`).

- **Left and right sides (all eighteen slots' dedicated pads):** every gap is `9 x fill10 + fill5` = 95 um, pitch 170 um.
  Exceptions: the gap next to each corner is 102 or 103 um (extra fill1), and two gaps hold a `brk5` ring break instead
  of `fill5` (right: between `vdd5v0_0` and `vdd3v3_0`; left: between `vss3v3_6` and `vdd3v3_4`); there only 90 um can
  be absorbed and the break must stay.
- **Top and bottom:** gaps of `12 x fill10 + fill5 + 2 x fill1` = 127 um, pitch 202 um (gpio, SPI, `analog_0..3`, supplies).
- Upstream `main` `fd1c3ba` has the same spacer procedures and gap list [V, `diff` of the `place_spacers`/`fill` lines].

Slot 16 and slot 15 (left side, chip y in um; slot 16 wrapper spans y 1729.65 to 2142.36, slot 15 2142.65 to 2555.36,
from `scripts/run_gen_user_wrappers.sh`: slot 18 at y 903.65, pitch 413) [V]:

| Pad | Cell | y from | y to | gap below | gap above | max width alone |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| `vss3v3_5` | vss | 1647 | 1722 | 95 | 95 (G75) | |
| **`s16_an[1]`** | `gf180_cm_io__asig_out` | 1817 | 1892 | 95 (G75) | 95 (G74) | 265 |
| **`s16_an[0]`** | `gf180_cm_io__asig_in` | 1987 | 2062 | 95 (G74) | 95 (G73) | 265 |
| `s15_an[1]` | `asig_5p0` | 2157 | 2232 | 95 (G73) | 95 (G72) | 265 |
| `s15_an[0]` | `asig_5p0` | 2327 | 2402 | 95 (G72) | 95 (G71) | 265 |
| `vss5v0_5` | dvss | 2497 | 2572 | 95 (G71) | 95 | |

(Gn = the template's `place_spacers_left n`.) The two slot 16 pads share G74, slot 16 and slot 15 share G73. A
conflict-free split: **`s16_an[1]` takes G75, `s16_an[0]` takes G74** (both 170 um), slot 15 takes G72 and G71, G73
stays a filler run. Both slot 16 pads keep their core-side pins inside slot 16's span (pins at pad-local x 20 to 45 of
the 75 um pad part).

## 2. Script changes

Verified by the prototype: placement (`place_pad_*` advance by the instance's abutment box), wrappers (cut from fixed
slot boxes, pins from labels), and the frame (`magic/chipalooza_frame.mag` has nothing but a comment line over G71 to
G75) need no change [V]. What a clean implementation needs:

| File, function | Change | Lines | Risk |
| --- | --- | ---: | --- |
| `config.txt` format | optional 4th field per `s<N>_an[k]` line, e.g. `absorb=below:95` (or read it from the pad's LEF `SIZE` plus a side) | 0 (doc) + 10 parse | none for lines without it |
| `scripts/parse_config.py` (`custom_pad_types`, the `PAD_` substitution loop) | read the width / side of each custom pad; substitute a new token `SPACER_<n>_TRIM` in the template's spacer lines (0 by default); refuse a trim larger than the gap or one that would cut a `brk5` | 30 to 40 | low |
| `scripts/gen_padframe_template.tcl`: `place_spacers_{bottom,right,top,left}` | take a `trim` argument and lay `gap - trim` um of fill10/fill5/fill1 (fillnc for a fraction), keeping `brk5`; the 2 x 41 spacer lines of the left/right sides get the token | 4 x 10 + ~45 token edits | low: with trim 0 the placed cells are the same |
| custom pad library (`custom_pads/gf180_cm_io/`) | the wide cell must carry the Metal3 to Metal5 rails (and Via3/Via4) over its whole width, exactly as the fillers; the prototype uses rails-only copies of `fill10`/`fill5` (`gf180_cm_io__fill10_rails`, `__fill5_rails`); better: Tim adds rails-only fillers to `gf180mcu_ocd_io` | 0 in the harness | none |
| `custom_pads/tools/pad_abutment_check_custom.tcl` | accept abutment `0 0 W 350` with `W = 75 + k x 5` instead of only `0 0 75 350`; skip helper cells that are not pads | ~10 | none |
| `custom_pads/tools/pad_edge_check.py` | take `W` from the PR boundary (today `W = 75.0`, so it checks the inner pad edge at x 75 and calls the bbox wrong); compare the absorbed side's edge to `fill10`'s edge, not to the pad's | ~15 | none |
| `label_*_analog` in the template | only for `asig_5p0` pads (strap from the abutment box shrunk by 15.34 um on each side); custom pads use `label_*_signal` (`goto pad/pin`) and `label_pad` (glass), both width-independent [V by reading] | 0 | none |
| LVS of the frame (`validate/run_lvs_padframe.sh`) | fillers are not in any reference netlist (`grep fill10` finds them only in the two Tcl scripts) [V]; the wide pad needs its spice subcircuit like any custom pad; rails-only fillers have no devices | 0 | none |
| `verilog/rtl/*`, `xschem/*`, `netlist/*` | no change for the width (only the pad cell name, as for any custom pad) | 0 | none |

Total about 80 to 120 lines plus the README; about 2 to 4 hours including a rerun of the checks [I]. Other slots are
affected only if their gap is trimmed, which only a neighbouring wide pad can request.

## 3. Prototype (done, about 1 hour)

Scratch clone of the fork at `c66d733`, `custom_pads/gf180_cm_io/` replaced by `macros/gf180_cm_io/harness/gf180_cm_io/`
of `migration` (the gutted pads, as `claude/h-harness` did). Files in `prototype/` of this folder. Container tools after
`scripts/env/repair_setup.sh`: Magic 8.3.706, netgen 1.5.332, KLayout Python module.

1. **Rails-only fillers.** `magic ... mkrails.tcl` flattens `gf180mcu_ocd_io__fill10` / `__fill5` and erases all but
   Metal3, Via3, Metal4, Via4, Metal5; an `awk` pass then drops the remaining `mvnmoscap` section of the `.mag` (Magic's
   `erase` did not remove it). XOR against the PDK GDS on 42/0, 40/0, 46/0, 41/0, 81/0: **0.0 um2 on every layer**
   for both cells [V, KLayout, run in this session; GDS written by Magic `gds write` of the wide pad]. The label-type
   shape 81/10 of the PDK filler is not carried over [V] (text datatype, no geometry rule) [I].
2. **Wide pad** `gf180_cm_io__asig_out_w.mag`: the gutted `gf180_cm_io__asig_out.mag` text with nine
   `fill10_rails` and one `fill5_rails` at pad-local x 75 to 170, `FIXED_BBOX 0 0 170 350`, `GDS_*` properties
   removed (otherwise Magic would write the old 75 um GDS). Module added to `custom_pads/gf180_cm_io/verilog/gf180_cm_io.v`.
   On the left side, pad-local x grows towards lower chip y, so the extension lies on G75.
3. `config.txt`: `s16_an[1]: gf180_cm_io__asig_out_w`; template: line `place_spacers_left 75` commented out
   (`prototype/harness_prototype.diff`, the whole change).
4. `make clean-config` rc 0; `make config` rc 0, no `Bad pad type`; `gen_padframe.tcl` line 550
   `place_pad_left pad_s16_an_1 gf180_cm_io__asig_out_w` [V].
5. `make padframe` rc 0 in 6.7 s; the only problem line is `Cell open_source couldn't be read` (the known missing logo
   library, `handoff/MINESWEEPING_NOTES.md` item 2) [V, `padframe.log`].
6. **Placement:** `inventory_prototype.txt` against `inventory_baseline.txt`: only two lines differ, `vss3v3_5` (gap
   above 95 -> 0) and `s16_an_1` (1722 to 1892 instead of 1817 to 1892, cell `asig_out_w`); every other pad at the same
   position [V].
7. `make wrappers` rc 0, no error line; `slot16_wrapper.mag`: 63 labels, **identical** to the committed one (sorted
   label lines, `diff` empty) [V]. (The wrapper files also differ by the analog-switch subcells of `dependencies/`,
   which this clone has; not related to the pad width [I].)
8. `pad_abutment_check_custom.tcl`: `CUSTOM_BAD gf180_cm_io__asig_out_w abutment 0 0 170 350 != 0 0 75 350` (and the
   helper cells), as expected: the check needs the change of item 2 [V, `abut.log`].
9. `pad_edge_check.py --pins`: `EDGE_BAD bbox (-0.16,0;170,350) outside (-0.16,0;75.16,350)` and the PR-boundary
   line, otherwise only the known Metal2 VSS shift warnings; pins found [V, `edge_w.log`]. Needs the change of item 2.

Not done: pad-frame extraction and LVS, DRC of the wide cell (the rails are the PDK's, the gutted pad unchanged; the
VSS tap ring and the Metal1 of the filler stop at the pad's side edge, as they do at any filler today since `fill10`'s
Metal2 does not cross its edges either [V for Metal2, I for DRC]).

## 4. Slot 15

Slot 15 (`final/gds/slot_15.gds`) carries pad structures inside the slot, at its left edge next to its two `asig_5p0`
pads [V, KLayout instance list]: two `fstx_test` (USB full-speed transmitter with its own ESD: GGNMOS and diode,
`doc/design.md`), each **75 x 151 um** (devices in a 75 x 119 um part, plus a 143 um deep copy of the ring's
Metal3 to Metal5 rails), one `pad_rails` (75 x 143) and two `pad_rails_shift` (50 x 143) that continue those rails;
one `asw_5v0`. Ports of `fstx_test`: `DVDD DVSS out d oe trim0..trim3 cal_d cal_oe cal_out` [V, `mag/fstx_test.mag`].

With the same mechanism each `fstx_test` fits in one absorbed 95 um gap (75 um wide, 119 um deep against about 280 um
of depth under the rails) [I]: a custom pad `asig_5p0` + transmitter, 170 um wide, `s15_an[1]` absorbing G72 and
`s15_an[0]` absorbing G71, so no conflict with slot 16 (G73 stays). What it needs:

- a custom pad library for slot 15 (mag, gds, lef, verilog, spice, like `custom_pads/gf180_cm_io/`), made by the slot 15
  designer: `out` joined to the pad inside the cell, `DVDD`/`DVSS` straight from the ring (today they come through the
  slot's copied rails), `d oe trim0..3 cal_d cal_oe cal_out` as core-side Metal2 pins (nine pins; they are 3.3 V logic
  from the slot, `lv2hv` level shifters exist in the slot);
- `config.txt` entries for `s15_an[0..1]` with the new type and width; the slot 15 layout without the moved cells and
  with its signals routed to the new wrapper pins; its LVS reference;
- agreement of slot 15's designer and of the harness maintainer (`config.txt`: pad changes "only in coordination with
  the slot's project designer").

The ESD of `fstx_test` and of `asig_5p0` would then sit in one cell; whether both are needed is the designer's call [U].

## 5. What it buys slot 16

Free device area in a gap absorbed whole (95 um), margins as in `ROOM_AND_LAYERS.md`: x 77 to 168 (91 um) times y 67 to
346 (279 um; the fillers' devices span y 64 to 350, the rails y 70 to 348.4) = **about 25400 um2**, one rectangle, with
Metal3 to Metal5 rails over all of it (the ring's rail bands from y 70 to 348.4, the same as in the pad; Via2 taps possible
everywhere, since nothing else is on Metal2 there) [I, from the PDK filler's layer extents, V]. Plus the pad's own 7960 um2 (`ROOM_AND_LAYERS.md`).

| Option | Width | Free area (um2) | Output pad 13910 | Input pad 12805 |
| --- | ---: | ---: | --- | --- |
| today | 75 | 7960 | no | no |
| absorb 45 um (4 x fill10 + fill5) | 120 | 7960 + 41 x 279 = 19400 | yes (1.4x) | yes (1.5x) |
| absorb 95 um (one gap, proposed: G75 for `s16_an[1]`, G74 for `s16_an[0]`) | 170 | 7960 + 25400 = 33400 | yes (2.4x) | yes (2.6x) |
| absorb both gaps (one pad only; G73 then leaves slot 15 one gap) | 265 | about 58800 | | |

The 13910 / 12805 um2 are before routing (`docs/migration/coordinator/STATUS.md`, 17:58 UTC entry, on `migration`);
with 50 % routing overhead the output pad needs about 21000 um2, inside the 170 um option. **A class-AB buffer amplifier
fits in a 170 um pad, and the bias trees, enable switches and load capacitors that were cut out to make the pads fit can
come back** [I]. The extension is one 91 x 279 um rectangle beside the pad's own zone (separated by the pad's VSS tap
ring at x 74 to 75, which the wide cell may drop on that side), so the six-unit array that fit no free rectangle fits
there [I].

## Pass / fail

| Check | Command | Output | Result |
| --- | --- | --- | --- |
| inventory of all pads | `python3 -I prototype/inventory.py magic/gf180mcu_padframe.mag prototype/widths.txt` | `prototype/inventory_baseline.txt`, `FILLER_INVENTORY.md` | done [V] |
| rails-only fillers equal the PDK rails | KLayout XOR 42/0 40/0 46/0 41/0 81/0 | RUNLOG entry | pass, 0.0 um2 [V] |
| `make config` | in the scratch clone | `config.log` | pass, no `Bad pad type` [V] |
| `make padframe` | | `padframe.log` | pass (only the known `open_source` line) [V] |
| no other pad moved | `diff inventory_baseline.txt inventory_prototype.txt` | | pass, only `vss3v3_5` gap and `s16_an_1` differ [V] |
| `make wrappers`, slot 16 labels | `diff` of sorted label lines | | pass, 63 identical [V] |
| custom-pad abutment check | `pad_abutment_check_custom.tcl` | `abut.log` | **fail as expected** (75 um hard-coded) [V] |
| custom-pad edge check | `pad_edge_check.py --pins` | `edge_w.log` | **fail as expected** (75 um hard-coded) [V] |
| frame extraction / LVS, DRC | not run | | not attempted (budget; no full-chip DRC per task) |

Logs and outputs: `sudelbuecher/logs/migration/padframe-fillers/` on `sudel_buecher`.

## The three first criteria

Not applicable to this study (no circuit was changed). A wider pad changes no device voltage; it changes only the
area available.

## Open problems

1. The harness maintainer has to accept a variable pad width; until then the 75 um contract stands.
2. Decoupling lost with the removed fillers (assumption 3); the wide cell can redraw MOS decap in unused space.
3. Latch-up spacing between new circuits in the extension and the neighbouring pad's output devices: `vss3v3_5` is a
   supply pad (no drivers), `s16_an[0]` is ours; check the GF180 latch-up rules for devices within the I/O region [U].
4. DRC / LVS of a real wide pad not run.

## Rerun

```
git clone -b custom_padframe https://github.com/tatzelbrumm/gf180mcu_ocd_chipalooza harness && cd harness   # c66d733
rm -rf custom_pads/gf180_cm_io/{gds,lef,mag,spice,verilog}
cp -r <this repo>/macros/gf180_cm_io/harness/gf180_cm_io/* custom_pads/gf180_cm_io/
P=<this repo>/docs/migration/padframe-fillers/prototype
cp $P/gf180_cm_io__fill10_rails.mag $P/gf180_cm_io__fill5_rails.mag $P/gf180_cm_io__asig_out_w.mag custom_pads/gf180_cm_io/mag/
# add module gf180_cm_io__asig_out_w (copy of gf180_cm_io__asig_out) to custom_pads/gf180_cm_io/verilog/gf180_cm_io.v
git apply $P/harness_prototype.diff
export PDK=gf180mcuD; make clean-config; make config; make padframe; make wrappers
python3 -I $P/inventory.py magic/gf180mcu_padframe.mag $P/widths.txt | diff - $P/inventory_prototype.txt
CUSTOM_PAD_DIRS=$PWD/custom_pads/gf180_cm_io/mag magic -dnull -noconsole -rcfile $PDK_ROOT/$PDK/libs.tech/magic/$PDK.magicrc custom_pads/tools/pad_abutment_check_custom.tcl
```

The rails-only fillers are regenerated with `magic -dnull -noconsole -rcfile ... prototype/mkrails.tcl` followed by
`awk '/^<< mvnmoscap >>/{s=1;next} /^<</{s=0} !s'` on each `.mag`.
