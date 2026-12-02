# Wider custom pads from absorbed pad-frame fillers: feasibility report

Session `padframe-fillers`, branch `claude/padframe-fillers` of `tatzelbrumm/gf180_cm_ip__single2diff2single`,
2026-12-01. Task: `docs/launch/PADFRAME_FILLER_TASK.md` (branch `migration`, up to `6fbb5ef`, including the owner's notes
of 22:05, 22:10 and 22:12 UTC). Harness: fork `tatzelbrumm/gf180mcu_ocd_chipalooza`, branch `custom_padframe` @ `c66d733`;
upstream `RTimothyEdwards/gf180mcu_ocd_chipalooza` `main` @ `fd1c3ba` for comparison. Slot 15:
`no2/gf180mcu_no2_chipalooza_3__usb_tests` @ `bb56245` (gitea.osmocom.org). Marks: **[V]** verified from a file or run
named here, **[I]** inferred, **[U]** unverified.

## Answer: how difficult

**Final state (2026-12-02, about 00:30 UTC): section 6.** The coordinator pushed my one-count bundles to the fork
(`wide-custom-pads` @ `5405869` on upstream `fd1c3ba`, `wide-custom-pads-cm` @ `dc0a6f0` on `custom_padframe` `c66d733`);
the final version is **new commits on top of those two heads** (section 6.5), delivered as bundles and patch series in
`fork_patches/`. Two counts per pad `absorb=<lo>,<hi>` (`absorb=<n>` = `<n>,<n>`), refusal of overlapping runs and of
ring-break runs, rails-only cell generated from the PDK at padframe time, `make_wide_pad.py` instancing the pad, slot 16
at `4,4` (155 um), buses checked by Magic extraction. Sections 2, 3 B and 5's pick describe earlier versions.

**Answer.** Making a custom pad wider by taking whole filler cells beside it is easy and low-risk for the harness. Every
pad stands between plain filler runs (95 um on the left and right edges); the generator places cells one after another,
so a wider pad that replaces some `fill10` moves no other pad and not its own bond pad. The change is one optional
config field per pad (`absorb=<lo>,<hi>`), a 179-line helper (`scripts/wide_pads.py`) with three hooks in
`parse_config.py`, a rails-only filler cell and a cell builder; the template is untouched and the default output is
byte-identical. Effort so far about 3 hours; review by the harness maintainer, who must accept it (it changes the "75 x
350 um" custom-pad contract). For slot 16, `absorb=4,4` gives 155 um wide pads with about 28000 um2 free each (2x the
need); the 36.42 um wide arrays need 0.42 um more than a 36 um strip offers, which `4,5` / `5,4` (165 um) or a relaxed
inner margin provides.

## Assumptions

1. A pad may abut a filler of any length; the fillers only space the bond pads. The PDK's own frame mixes fill1, fill5,
   fill10 [V, `gen_padframe_template.tcl`]; I found no minimum-gap rule between `gf180mcu_ocd_io` cells [U].
2. The bond pad stays where it is; the cell grows into the filler runs beside it [V for the prototypes].
3. Removing fillers removes their supply decoupling (each `fill10` holds about 1490 um2 of poly over COMP, a MOS
   capacitor between the ring rails, y 64 to 350) [V, layer dump of the PDK GDS]; assumed harmless for a few of the 84
   runs [I]. The wide pad can redraw some decoupling in unused space.
4. Free areas use the margins of `macros/gf180_cm_io/docs/ROOM_AND_LAYERS.md` (2 um to anything existing): per absorbed
   stripe run of n stripes on one side, `(10 n - 4) x 279 um` (x 2 um in from the pad edge and from the neighbouring
   filler, y 67 to 346; the fillers' devices span y 64 to 350, their rails y 70 to 348.4). No DRC of any wide-pad
   content was run.
5. "Holds the circuit" means: total free area at least 1.5x the area the integration sessions measured before routing,
   and a rectangle for the widest primitive (`pmos_unit_array6` 52.3 x 116.8 um, `docs/launch/COMMON_RULES.md`).

## 1. Filler inventory

Full table for all 80 pads: `FILLER_INVENTORY.md` [V], from `magic/gf180mcu_padframe.mag` of the fork built by
`make clean-config config padframe`, parsed by `prototype/inventory.py`
(`python3 -I inventory.py magic/gf180mcu_padframe.mag widths.txt`; `widths.txt` gives cell widths and, for wide pads,
the abutment box's x0).

- **Left and right (all eighteen slots' dedicated pads):** every run is `9 x fill10 + fill5` = 95 um, pitch 170 um. The run
  next to each corner is 102 or 103 um (extra fill1); two runs hold a `brk5` ring break instead of `fill5` (right:
  `vdd5v0_0`/`vdd3v3_0`; left: `vss3v3_6`/`vdd3v3_4`). The break stays where it is (the last cell of the run); only
  `fill10` stripes are absorbed.
- **Top and bottom:** `12 x fill10 + fill5 + 2 x fill1` = 127 um, pitch 202 um.
- Up to **9 stripes per run** on the left/right sides, **12** on top/bottom; a run between two wide pads is shared.
- Upstream `main` `fd1c3ba` has the same spacer procedures and run list [V].

Slot 16 and slot 15, left side, chip y in um (slot 16 wrapper y 1729.65 to 2142.36, slot 15 2142.65 to 2555.36) [V]:

| Pad | Cell today | y from | y to | run below (previous) | run above (next) |
| --- | --- | ---: | ---: | --- | --- |
| `vss3v3_5` | vss | 1647 | 1722 | | G75 |
| **`s16_an[1]`** | `gf180_cm_io__asig_out` | 1817 | 1892 | G75, 9 stripes | G74, 9 |
| **`s16_an[0]`** | `gf180_cm_io__asig_in` | 1987 | 2062 | G74, 9 | G73, 9 |
| `s15_an[1]` | `asig_5p0` | 2157 | 2232 | G73, 9 | G72, 9 |
| `s15_an[0]` | `asig_5p0` | 2327 | 2402 | G72, 9 | G71, 9 |
| `vss5v0_5` | dvss | 2497 | 2572 | G71 | |

(Gn = the template's `place_spacers_left n`.) On the left side pad-local high x faces the run below (`absorb=<lo>,<hi>`:
`hi` takes from the run below, `lo` from the run above).

## 2. Script changes, first version (superseded by section 6)

**How the parameter is set:** the custom pad's line in `config.txt` gets an optional 4th field,

```
s16_an[1]:	gf180_cm_io__asig_out_w0_6	s16_an_1	absorb=0,6
```

`<lo>` = `fill10` stripes taken on the pad's pad-local low-x side, `<hi>` on its high-x side (pad-local as in the pad
cell: x 0 to 75 is the pad, y = 350 the core edge). The cell's abutment box must be `(-10 lo, 0, 75 + 10 hi, 350)`;
`parse_config.py` reads its `FIXED_BBOX` and stops `make config` (exit 1) on a mismatch, for example
`Error: custom pad gf180_cm_io__asig_in_w3_3 of s16_an[0] has abutment box (-30.0, 0.0, 105.0, 350.0), but absorb=2,3
needs (-20.0, 0.0, 105.0, 350.0)` [V, run]. `absorb=` on a non-custom pad is an error too. Nothing is specific to slot 16.

| File | Change | Lines |
| --- | --- | ---: |
| `scripts/parse_config.py` | `idxrex` takes `absorb=<lo>,<hi>`; `custom_pad_abutment()` reads `FIXED_BBOX`; width check; before writing `gen_padframe.tcl`, each `place_pad_<side> pad_s<N>_an_<k>` line adds its stripes to the trim of the previous / next `place_spacers_<side>` line (bottom and right: `lo` to the previous run; top and left: `lo` to the next run; a shared run gets both pads' stripes) | +56 / -2 |
| `scripts/gen_padframe_template.tcl` (and the generated `gen_padframe.tcl`) | `place_spacers_{bottom,right,top,left} idx {extra 0} {trim 0}`: `trim` fewer `fill10`; `Bad spacer trim` on stderr if a run has fewer | +29 / -8 |
| `custom_pads/tools/make_wide_pad.py` (new) | writes `<cell>_w<lo>_<hi>.mag` (the pad's `.mag` unchanged, pad-local coordinates and pins kept, plus `gf180_cm_io__fill10_rails` instances at x < 0 and x >= 75, `FIXED_BBOX`, `GDS_*` properties removed) and its verilog module | 35 |
| `custom_pads/gf180_cm_io/mag/gf180_cm_io__fill10_rails.mag` (new) | Metal3, Via3, Metal4, Via4, Metal5 of `gf180mcu_ocd_io__fill10`, nothing below; XOR against the PDK cell 0.0 um2 on 42/0 40/0 46/0 41/0 81/0 [V] | generated |
| `custom_pads/tools/pad_abutment_check_custom.tcl` | accepts `(-10 lo, 0, 75 + 10 hi, 350)` read from `FIXED_BBOX`, prints `WIDE <cell> absorbs lo + hi`; skips `*_rails` | +16 / -3 |
| `custom_pads/tools/pad_edge_check.py` | `--absorb lo,hi`: bbox and PR boundary of the wide box; an absorbed side edge compared with `fill10`'s edge on 42/0 46/0 81/0, a plain side edge with the pad's as before | +22 / -7 |
| `custom_pads/README.md` | section "Wide custom pads" | +23 |

Unchanged and verified not to need a change: placement (`place_pad_*` advance by the abutment box; `getcell` puts the
box's lower left at the cursor, so a negative x0 works) [V]; wrappers (cut from fixed slot boxes, pins from labels) [V];
`label_*_signal` / `label_pad` (by pin and glass, not width) [V by reading]; `magic/chipalooza_frame.mag` (nothing but a
comment line over G71 to G75) [V]; frame LVS references (no filler in any netlist) [V by grep].

**Risk to other slots: low.** With no `absorb=` field the generated pad frame is the committed one: placement identical
(inventory diff empty) and the `.mag` differs only by the logo cell this cloud PDK lacks (`open_source` instead of
`caravel_motto`, the known `MINESWEEPING_NOTES.md` item 2) [V, `a0_padframe.log`, diff of `gf180mcu_padframe.mag`].
A run is shortened only next to a pad that asks for it.

## 3. Prototypes

All in a scratch clone of the fork at `c66d733`; Magic 8.3.706 after `scripts/env/repair_setup.sh`; logs in the notes
folder on `sudel_buecher` (`outputs/` first prototype, `outputs2/` parametrised).

**A. First (hand-made, before the owner's parameter note):** `gf180_cm_io__asig_out_w` (170 um, the gutted pad of
`macros/gf180_cm_io/harness/` plus one whole run G75), template line `place_spacers_left 75` commented out. `make config`,
`padframe`, `wrappers` rc 0; only `vss3v3_5`'s run and `s16_an_1` changed; slot 16 wrapper labels identical (63). Files in
`prototype/` (`gf180_cm_io__asig_out_w.mag`, `harness_prototype.diff`, inventories). Superseded by B.

**B. Parametrised, one-sided version (local commits `da54dcf` + `1521c0c`, never pushed; superseded by section 6):**

1. `make clean-config config` with the unchanged `config.txt`: rc 0; `make padframe`: placement identical to the
   committed frame [V].
2. Wide cells `gf180_cm_io__asig_in_w3_3`, `gf180_cm_io__asig_out_w3_3` from the fork's placeholder pads
   (`python3 -I custom_pads/tools/make_wide_pad.py custom_pads/gf180_cm_io <cell> 3 3`), `config.txt`
   `absorb=3,3` for both slot 16 pads. (3 + 3 was the first test; section 5 recommends 0 + 6, the same width.)
3. Negative test `absorb=2,3` on the 3 + 3 cell: `make config` exits 2 (make) with the error quoted in section 2 [V].
4. `make config` rc 0: `place_spacers_left 75 0 3`, `74 0 6`, `73 0 3` [V, `gen_padframe.tcl` lines 570 to 574].
5. `make padframe` rc 0, only the known `open_source` line [V, `b_padframe.log`]. Inventory against the baseline: only
   `vss3v3_5` (run above 95 -> 65), `s16_an_1` now 1787 to 1922, `s16_an_0` 1957 to 2092, `s15_an_1` (run below 95 -> 65)
   differ; the pad parts and bond pads stay at 1817 to 1892 and 1987 to 2062 (the transforms are unchanged) and every
   other pad is unmoved [V, `inv_b.txt`].
6. `make wrappers` rc 0, no error; label lines of `slot16_wrapper.mag` identical to the committed ones (63), slots 15
   and 17 identical too [V].
7. `pad_abutment_check_custom.tcl`: `WIDE ... absorbs 3 + 3 fill10`, `CUSTOM_OK` for all four pads, `custom_bad 0` [V].
8. `pad_edge_check.py --pins --absorb 3,3` on the Magic-written GDS of both wide cells: `EDGE_SUMMARY ... ok`; the
   plain pads still `ok`; `--absorb 2,3` on the 3 + 3 cell gives the bbox and PR boundary errors [V].
9. `git format-patch custom_padframe..` -> `fork_patches/0001-*.patch`, `0002-*.patch`; `git am` of both on `c66d733`
   gives a tree identical to `1521c0c` [V].

Not done: gds/lef/spice views of the wide cells, pad-frame extraction and LVS, DRC of a wide cell.

## 4. Slot 15

Slot 15 (`final/gds/slot_15.gds`) holds pad structures inside the slot, at its left edge [V, KLayout]: two `fstx_test`
(USB full-speed transmitter with its own ESD, GGNMOS and diode, `doc/design.md`), each **75 x 151 um** (devices in a
75 x 119 um part, plus a 143 um deep copy of the ring's Metal3 to Metal5 rails), one `pad_rails` (75 x 143) and two
`pad_rails_shift` (50 x 143) continuing those rails, one `asw_5v0`. Ports of `fstx_test`:
`DVDD DVSS out d oe trim0..trim3 cal_d cal_oe cal_out` [V, `mag/fstx_test.mag`].

Each `fstx_test` (75 um along the ring, 119 um deep) needs **8 stripes on one side** (usable 76 um) of its pad [I]:
`s15_an[1]` with `absorb=8,0` (run G72 above it), `s15_an[0]` with `absorb=8,0` (run G71). Pad width 155 um. No
conflict with slot 16 at `absorb=0,6` (G75, G74); G73 stays whole. What it needs:

- a custom pad library for slot 15 (mag, gds, lef, verilog, spice, like `custom_pads/gf180_cm_io/`) by its designer:
  `asig_5p0` (or a copy) plus the transmitter in the absorbed room, `out` joined to the pad in the cell, `DVDD`/`DVSS`
  straight from the ring rails, `d oe trim0..3 cal_d cal_oe cal_out` as core-side Metal2 pins (nine pins, 3.3 V logic
  from the slot; `lv2hv` level shifters exist in the slot);
- the two `config.txt` lines with the new type and `absorb=8,0`; the slot 15 layout without the moved cells, with its
  signals routed to the new wrapper pins; its LVS reference;
- agreement of slot 15's designer and of the harness maintainer (`config.txt`: pad changes "only in coordination with
  the slot's project designer"). Whether both ESD structures stay is the designer's call [U].

## 5. What it buys slot 16: stripes per side

Free area of the gutted pad today 7960 um2 (`ROOM_AND_LAYERS.md`). Need, before routing (`docs/migration/coordinator/
STATUS.md`, 17:58 entry, on `migration`): output pad 13910 um2, input pad 12805 um2; widest primitive 52.3 um.
Per assumption 4, n stripes on one side add `(10 n - 4) x 279` um2 in one strip `10 n - 4` um wide [I]:

| Stripes | One side only: pad width | strip | total free | / 13910 | Both sides n + n: pad width | strips | total free | / 13910 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 85 | 6 | 9634 | 0.69 | 95 | 2 x 6 | 11308 | 0.81 |
| 2 | 95 | 16 | 12424 | 0.89 | 115 | 2 x 16 | 16888 | 1.21 |
| 3 | 105 | 26 | 15214 | 1.09 | 135 | 2 x 26 | 22468 | 1.62 |
| 4 | 115 | 36 | 18004 | 1.29 | 155 | 2 x 36 | 28048 | 2.02 |
| **5** | 125 | 46 | 20794 | 1.49 | 175 | 2 x 46 | 33628 | 2.42 |
| **6** | **135** | **56** | **23584** | **1.70** | 195 | 2 x 56 | 39208 | 2.82 |
| 7 | 145 | 66 | 26374 | 1.90 | 215 | | 44788 | 3.22 |
| 8 | 155 | 76 | 29164 | 2.10 | 235 | | 50368 | 3.62 |
| 9 | 165 | 86 | 31954 | 2.30 | 255 | | 55948 | 4.02 |

(Totals for the input pad are 8 % better relative to its 12805 um2.)

**Pick under the one-sided version (superseded; symmetric pick in section 6): 6 stripes on one side, `absorb=0,6`, 135 um wide** [I]: 23584 um2, 1.7x the output pad's
need before routing, and one 56 x 279 um strip in which the six-unit array (52.3 x 116.8 um) that fit no free rectangle
of the pad fits. The same width split 3 + 3 gives only two 26 um strips (the arrays do not fit). By area alone 5 stripes on
one side (125 um, 1.49x) is the minimum; it holds the four-unit array (38.4 um) but not the six-unit one. On the left side
`absorb=0,6` takes from the run below each pad: G75 for `s16_an[1]` and G74 for `s16_an[0]`, leaving 3 stripes in each
and G73 whole for slot 15. Changing the number later is one `make_wide_pad.py` call and one `config.txt` field.

## 6. Final harness change (owner's requirements 1 to 8, `PADFRAME_FILLER_TASK.md` on `migration` `82cfd31`)

### 6.1 Parameter and checks

`config.txt`, optional last field on a dedicated pad's line: **`absorb=<lo>,<hi>`**, the number of whole
`gf180mcu_ocd_io__fill10` stripes the pad takes on its pad-local low-x and high-x side (pad-local as in the pad cell:
x 0..75 is the pad, y = 350 the core edge). Two counts, as the owner settled (22:45); slot 16 uses `4,4`.

```
s16_an[1]:	gf180_cm_io__asig_out_w4_4	s16_an_1	absorb=4,4
```

- The pad cell's abutment box must be `(-10 lo, 0, 75 + 10 hi, 350)` (bond pad in place); `scripts/wide_pads.py` reads
  `FIXED_BBOX` of the cell's `.mag` (`magic/custom_io/` as `setup_custom.sh` makes it, or `custom_pads/*/mag/`), else
  the LEF width; no view yet: a warning.
- Every spacer run: the stripes taken by the pads on its two sides together may not exceed its `fill10` count (9
  left/right, 12 top/bottom); a run holding `brk5` may not be absorbed at all. Violations stop `make config`:
  `Error:  spacer run 74 (left) has 9 fill10, but s16_an[1] (5) and s16_an[0] (5) take 10 (the pads would overlap)` and
  `Error:  spacer run 82 (left) holds the ring break brk5;  it separates supply domains and must not be absorbed:  ...`
  [V: overlap from a test `config.txt` with `absorb=5,5` on both slot 16 pads, `outputs4/overlap_config.log`; ring break
  from a direct call of `absorb_fillers()`, because no dedicated pad sits next to a `brk5` today].
- `absorb=<n>` is accepted as short for `absorb=<n>,<n>` (the version the coordinator pushed first used one count).
- **Rails-only cell generated, not committed** (coordinator's review point): `scripts/gen_fill10_rails.tcl` makes
  `magic/gf180mcu_padframe_fill10_rails.mag` from the PDK's `fill10` (flatten, keep Metal3/Via3/Metal4/Via4/Metal5);
  `gen_padframe.tcl` sources it before building the frame, only when a wide pad is declared, so the default output is
  unchanged. Chosen because the committed cell was 712 KB GDS + a 29900-line `.mag` derived entirely from the PDK; the
  generated cell equals it except for the timestamp [V]. Cost: one Magic step (seconds); the generated `.mag` must be
  committed together with the frame's other generated `.mag` if those are committed.
- **`make_wide_pad.py` instances the pad** (finding of `g1-pad-devices`): `<cell>_w<lo>_<hi>` = `use <cell> pad_0` plus the
  stripes (referenced by a relative path to `magic/`), and the pad's port labels repeated as sticky boxes. Flat XOR of the
  Magic-written wide cell against the gutted 75 um pads (GDS views from `macros/gf180_cm_io/harness/`) over the pad's
  area: **0 on every mask layer, ESD_MK 24/5 included** (6687.7 / 7240.4 um2 in both); the only addition is the repeated
  pin boxes on the label datatype 36/10 (4.3 / 3.6 um2, no mask layer); the stripes equal four `fill10`'s rails
  [V, `prototype/xor_wide_vs_pad.txt`]. Point labels instead of boxes were tried and dropped: the frame generator paints
  its Metal3 strap from the label box, and all 13 slot 16 pins vanished from the wrapper (as in `aeab8ef` of h-harness).
- The template is not changed: the `place_spacers_<side>` line beside a wide pad is replaced in `gen_padframe.tcl` by the
  `place_pad_<side>` lines that procedure would run, with fewer `fill10`; the `fill5` / `fill1` always stay.
- Size: `scripts/wide_pads.py` 179 lines (new), `parse_config.py` +20 / -2, `scripts/make_wide_pad.py` 63 lines (new),
  the fork's two checks +16 / +22, README / config comments. Written and tested in about 3 hours in all versions.

### 6.2 Slot 16 at 4,4 (155 um)

Each pad gains two strips of `(40 - 4) x 279` = 36 x 279 um (2 um margin to the pad's own edge and to the remaining
filler), 10044 um2 each [I, assumption 4]:

| | per pad |
| --- | --- |
| width | 155 um (75 + 2 x 40) |
| free area | 7960 + 2 x 10044 = **28048 um2**: 2.02x the output pad's 13910, 2.19x the input pad's 12805 (before routing) |
| left between the two slot 16 pads | 1 fill10 + fill5 = 15 um (run 74: 8 of 9 taken) |
| `stack2` (22.54 um wide) | fits a strip |
| `array4`, `stack4` (36.42 um wide) | **do not fit a 36 um strip by 0.42 um** with the 2 um margins; they fit if the margin on one side is at most 1.58 um, or if the wide pad drops its own side substrate-tap ring at the inner edge so the strip joins the pad's zones (then D0 is about 148 x 54.75 um) [I, needs DRC] |

**Is 4 enough?** By area clearly yes (2x). For the 36.42 um arrays it is 0.42 um short in a strip on its own; the owner's
two-count parameter allows more on the outer sides without touching the shared run: `s16_an[1]` `absorb=4,5` (5 from
run 75) and `s16_an[0]` `absorb=5,4` (5 from run 73; pad-local sides on the left edge: `hi` faces the run below),
giving each pad one 46 um strip (arrays fit with 9.6 um to spare) and one 36 um strip, 165 um wide, still leaving
4 fill10 + fill5 in runs 75 and 73 [I]. Or keep 4,4 and drop the inner ring.

### 6.3 Buses by abutment (owner item 6)

The wide cell is the pad plus rails-only stripes placed exactly where the `fill10` were; no straps. Check
[V, `prototype/bus_continuity.txt`]: the frame segment from `vss3v3_5` to `s15_an[1]` (19 instances of the generated
pad frame, written to GDS by Magic) has on Metal3, Metal4 and Metal5 each **18 merged bands that run unbroken** from
y 1722 to 2157 (through both wide pads and runs 75, 74, 73) plus the two bond-pad plates; the same segment of the
unchanged frame gives the same 18 + 2. This is a geometric connectivity check of each bus layer (one polygon per band
= one net per band), not a Magic netlist extraction (budget).

**Extraction** [V, `prototype/bus_extraction.txt`, final version]: Magic `extract all` + `ext2spice lvs` of the same
segment (19 cells, both wide pads built by the final `make_wide_pad.py`, about 5 min; the 136 extraction errors are
inside the pads' base cells, as in `make extract-frame` on `main`): **DVDD, DVSS, VDD and VSS are one net each**, every
one of the 19 cells on it (VSS merged with the substrate node).

### 6.4 Slot 15's cells and the ring breaks (owner item 7; nothing changed for slot 15)

- **Next to slot 15's pads the pad frame has no ring break**: runs 71, 72, 73 are plain `9 x fill10 + fill5` [V,
  `FILLER_INVENTORY.md`]. The frame's only ring breaks are two `brk5`, in run 17 (right edge, between `vdd5v0_0` and
  `vdd3v3_0`) and run 82 (left edge, between `vss3v3_6` and `vdd3v3_4`), both near the bottom corners [V].
- **`brk5` is a ring break**: on Metal3/4/5 it carries only the two `VSS` bands (y 246-253, 318-325, labelled `VSS`) and
  cuts every `DVDD`, `DVSS` and `VDD` band [V, KLayout on the PDK GDS]. The two breaks split the ring into the bottom
  edge (SPI, clock, gpio pads, `vddd` = `gf180mcu_ocd_io__vdd` pads `vddd_0/1`: the "global/housekeeping 3.3 V domain")
  and the rest (project pads, project 3.3 V supply `vdd3v3_*`, project 5 V `vdd5v0_*`); `VSS` is common ("project and
  housekeeping 3.3 V domain ground return", `doc/gf180mcu_chipalooza_harness.ps`) [V by reading]. They are necessary
  and stay; the script refuses to absorb from them.
- **The kinked cells near slot 15 are slot 15's own**, inside its slot, not pad-frame cells: `pad_rails` (75 x 143) and
  two `pad_rails_shift` (50 x 143, bands stepping 0-17, 16-35, 32-53 ...) at slot-local x 25-168, a private copy of the
  rail pattern that feeds the two `fstx_test` cells [V, KLayout on `final/gds/slot_15.gds`]. They are plain metal, not
  ring breaks. They would become unnecessary only if the transmitters moved into the frame (section 4): each needs a
  79 um strip, 8 stripes on one side of its pad (`absorb=8,0` for both pads, taking from runs 72 and 71), which the
  overlap check allows; that is slot 15's designer's decision.

### 6.5 Delivery: new commits on the pushed heads (`fork_patches/`)

| Fork branch | Pushed head (base) | New commits | Bundle / patch series |
| --- | --- | --- | --- |
| `wide-custom-pads` | `5405869` (on upstream `fd1c3ba`) | `3cba520` two counts, overlap and ring-break refusal, box check; `ab7a203` rails cell generated (`gen_fill10_rails.tcl`), committed cell removed; `0c6851f` `make_wide_pad.py` two counts, instancing the pad; `d3e4196` README, `config.txt` comment, note for Tim | `wide-custom-pads_on_5405869.bundle` (head `d3e4196`), `wide-custom-pads_on_5405869/` |
| `wide-custom-pads-cm` | `dc0a6f0` (on `custom_padframe` `c66d733`) | `68a14b6`, `b2d7fe3`, `e8e40ae` (the same three, hooks adapted), `37b5d53` checks for two counts, `make_wide_pad.py` moved to `scripts/`; `80ccb6f` slot 16 placeholder pads at `absorb=4,4` replacing `3`; `c063b87` docs and note | `wide-custom-pads-cm_on_dc0a6f0.bundle` (head `c063b87`), `wide-custom-pads-cm_on_dc0a6f0/` |

Push: `git fetch <bundle> <branch>` gives the exact commits (checked: heads `d3e4196`, `c063b87`), then fast-forward push;
or `git am` the directory on the pushed head (trees identical, checked). `0-history-asymmetric-.../` (first version on
`c66d733`) stays as history. The two-count series built earlier on the bare bases (`fd1c3ba`, `c66d733`; not pushed) is
replaced by these and removed from `fork_patches/`.

### 6.5a Fix for the v2 branches the coordinator pushed

The coordinator also pushed the earlier patch series as `wide-custom-pads-v2` @ `2b601e1` (on `fd1c3ba`),
`wide-custom-pads-cm-v2` @ `26311f4` (on `c66d733`) and `wide-custom-pads-asym-v1` @ `56c89a4`. One commit for each v2
branch, in `fork_patches/fix_on_wide-custom-pads-v2_2b601e1/` and `fork_patches/fix_on_wide-custom-pads-cm-v2_26311f4/`
(`git am` on the head; checked on identical trees): `make_wide_pad.py` instances the pad (`use <cell> pad_0` at 0 0, its
`.mag` and `GDS_FILE` untouched) plus the stripes; on the cm branch the slot 16 cells `gf180_cm_io__asig_in_w4_4` /
`__asig_out_w4_4` (the names of `g1-pad-devices`' views) are rebuilt with it and the rails copy beside them removed.
XOR on the gutted `gf180_cm_io__asig_in` / `__asig_out` of `macros/gf180_cm_io/harness/`: 0 on every mask layer, ESD_MK
24/5 kept, only the repeated pin boxes on 36/10 [V, `prototype/xor_wide_vs_pad_v2.txt`]; cm branch: `make config`
reproduces the committed generated files, padframe / wrappers / checks pass, placement and labels unchanged [V].
The same fix is in the bundles of section 6.5 (on the first heads, `0c6851f` / `e8e40ae`).

### 6.5b Folded into Tim's flow (owner, 2026-12-02 03:00)

No new Python or Tcl files remain: `scripts/wide_pads.py`, `scripts/make_wide_pad.py`, `scripts/gen_fill10_rails.tcl` are
removed and their logic is in `scripts/parse_config.py`. The custom pad stays a standard 75 x 350 um cell (Tim's
`setup_custom.sh` / `magic/custom_io/`; on the cm branch also `custom_pads/*/mag/`); `absorb=<lo>,<hi>` lets its circuits
extend under the rails, and `gen_padframe.tcl` places `gf180mcu_padframe_fill10_rails` (made from the PDK fill10 inside
the generated script during `make padframe`) in the absorbed room instead of `fill10`. No wide wrapper cell is needed.
One commit each: `fork_patches/fold_on_wide-custom-pads_54b2a33/` and `fork_patches/fold_on_wide-custom-pads-cm_ae57686/`
(`git am` checked). Evidence [V, `outputs7/` in the notes]: default byte-identical (`cmp`) on Tim's `fd1c3ba` config and
on `custom_padframe`'s; refusals as before; cm with slot 16 `absorb=4,4`: config / padframe / wrappers pass, all pads at
unchanged positions, 16 rails-only cells in runs 75 / 74 / 73, slot 15/16/17 wrapper labels unchanged, abutment check
`custom_bad 0`, 18 unbroken Metal3/4/5 bands through the segment as in the unchanged frame. `CHANGED_BUILD_FILES.md`
regenerated (one table).

### 6.5c Both pad forms (owner, 2026-12-02 03:18)

`absorb=<lo>,<hi>` now takes either a 75 um pad (rails-only fill10 placed in the absorbed room, as in 6.5b) or a pad
`75 + 10 (lo + hi)` um wide that brings its own rails (the frame only leaves the fill10 out); other widths stop
`make config`. One commit each: `fork_patches/twoform_on_wide-custom-pads_d5634d0/`,
`fork_patches/twoform_on_wide-custom-pads-cm_fc7262a/` (`git am` checked). Evidence [V, `outputs8/` in the notes]:
default byte-identical (`cmp`) on both; the committed 75 um 4,4 setup generates the same `gen_padframe.tcl`; mixed test
(`s16_an[1]` a 155 um test cell with its own rails, `s16_an[0]` 75 um, both 4,4): runs 75 / 74 / 73 as expected, the wide
cell at 1777-1932 with its pad part at 1817-1892, all other pads unmoved, slot 15/16/17 wrapper labels unchanged.

### 6.6 Evidence

| Check | Command / file | Result |
| --- | --- | --- |
| default byte for byte, upstream | original vs patched scripts, unmodified and documented `config.txt`; `cmp` of `gen_padframe.tcl`, `gf180mcu_padframe.v`, `chipalooza_frame_wrapper.v`; logs diffed | identical [V] |
| default byte for byte, fork | the same on `c66d733` | identical [V] |
| overlap refused | `absorb=5,5` on both slot 16 pads, `outputs4/overlap_config.log` | stops, names run 74 and both pads [V] |
| ring break refused | `absorb_fillers()` on a run with `brk5` | refused [V] |
| 4,4: config, padframe, wrappers | `outputs4/config.log`, `padframe.log`, `wrappers.log` | rc 0, only the known logo line [V] |
| placement | `outputs4/inv.txt` vs baseline | only runs 75/74/73 (95 -> 55 / 15 / 55) and the two pads (1777-1932, 1947-2102) change; bond pads at 1817-1892 / 1987-2062; others unmoved [V] |
| wrapper labels slots 15/16/17 | sorted label diff | identical [V] |
| custom-pad checks | `outputs4/abut.log`, `edge_asig_*.log` | `custom_bad 0`, `WIDE ... 4 + 4`; `EDGE_SUMMARY ok` [V] |
| buses by abutment | `prototype/bus_continuity.txt` | 18 unbroken bands per layer, as unchanged frame [V] |
| final version, default byte for byte | the same `cmp` on the new heads (upstream with `fd1c3ba`'s `config.txt`; fork with `c66d733`'s) | identical [V] |
| final version, 4,4 | config, padframe (rails cell generated inline), wrappers, both checks; `make config` on the head reproduces the committed generated files | pass [V, `outputs5/`] |
| overlap refused (final) | `absorb=5,5`, `outputs5/overlap_config.log` | stops, run 74 and both pads named [V] |
| buses, extraction | Magic extraction of the segment | one net per bus [V] |
| wide cell vs pad | flat XOR, `prototype/xor_wide_vs_pad.txt` | 0 on mask layers, ESD_MK kept [V] |
| not run | frame LVS, DRC of a wide pad, full-chip DRC | |

## Pass / fail (earlier versions; the final checks are in section 6.6)

| Check | Command | Output | Result |
| --- | --- | --- | --- |
| inventory of all pads | `prototype/inventory.py` | `FILLER_INVENTORY.md`, `inventory_baseline.txt` | done [V] |
| rails-only stripes equal the PDK rails | KLayout XOR, 5 layers | RUNLOG | pass, 0.0 um2 [V] |
| no `absorb=`: frame unchanged | `make clean-config config padframe`, inventory diff, `.mag` diff | `outputs2/a0_*`, `inv_a0.txt` | pass (only the known logo cell) [V] |
| width check | `make config` with `absorb=2,3` on a 3 + 3 cell | `outputs2/neg_config.log` | pass: stops with the error [V] |
| `absorb=3,3` both pads: config, padframe | `make config padframe` | `outputs2/b_config.log`, `b_padframe.log` | pass [V] |
| no other pad, no bond pad moved | inventory diff | `outputs2/inv_b.txt` | pass [V] |
| wrappers, slot 15 / 16 / 17 labels | `make wrappers`, label diff | `outputs2/b_wrappers.log` | pass, identical [V] |
| custom-pad abutment check | `pad_abutment_check_custom.tcl` | `outputs2/b_abut.log` | pass, `custom_bad 0` [V] |
| custom-pad edge check | `pad_edge_check.py --pins --absorb 3,3` | `outputs2/b_edge_*.log` | pass [V] |
| patches reproduce the branch | `git am` on `c66d733`, tree compare | | pass [V] |
| frame extraction / LVS, DRC of a wide cell | | | not attempted |

## The three first criteria

Not applicable (no circuit changed). A wider pad changes no device voltage, only the room available.

## Open problems

1. The harness maintainer has to accept variable pad widths; the owner pushes the patches.
2. The wide cells need gds/lef/spice views (Magic writes them like the other custom pads); the gutted pads of
   `macros/gf180_cm_io/harness/` should be widened with `make_wide_pad.py` once the stripe count is decided.
3. Decoupling lost with the fillers (assumption 3).
4. Latch-up spacing between new devices in a strip and the pad on the other side of the remaining fillers (with
   `absorb=0,6`: `vss3v3_5`, a supply pad without drivers, and `s16_an[1]`, ours; 35 um of fillers in between) [U].
5. No DRC / LVS of a real wide pad.

## Rerun (final version)

```
# generic branch: pushed head 5405869 + the new commits
git clone -b wide-custom-pads https://github.com/tatzelbrumm/gf180mcu_ocd_chipalooza up && cd up     # 5405869
git fetch <this repo>/docs/migration/padframe-fillers/fork_patches/wide-custom-pads_on_5405869.bundle wide-custom-pads
git merge --ff-only FETCH_HEAD                                                                     # d3e4196
export PDK=gf180mcuD
git show fd1c3ba:config.txt > config.txt; make clean-config; make config   # compare with the unpatched fd1c3ba run by cmp
git checkout -- .

# owner's branch: pushed head dc0a6f0 + the new commits
git clone -b wide-custom-pads-cm https://github.com/tatzelbrumm/gf180mcu_ocd_chipalooza cm && cd cm  # dc0a6f0
git fetch <this repo>/docs/migration/padframe-fillers/fork_patches/wide-custom-pads-cm_on_dc0a6f0.bundle wide-custom-pads-cm
git merge --ff-only FETCH_HEAD                                                                     # c063b87
export PDK=gf180mcuD; make clean-config; make config; make padframe; make wrappers
CUSTOM_PAD_DIRS=$PWD/custom_pads/gf180_cm_io/mag magic -dnull -noconsole -rcfile $PDK_ROOT/$PDK/libs.tech/magic/$PDK.magicrc \
    custom_pads/tools/pad_abutment_check_custom.tcl
# overlap test: absorb=5,5 on both s16 lines -> make config stops naming run 74 and both pads
```
