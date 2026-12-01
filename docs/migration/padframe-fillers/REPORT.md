# Wider custom pads from absorbed pad-frame fillers: feasibility report

Session `padframe-fillers`, branch `claude/padframe-fillers` of `tatzelbrumm/gf180_cm_ip__single2diff2single`,
2026-12-01. Task: `docs/launch/PADFRAME_FILLER_TASK.md` (branch `migration`, up to `6fbb5ef`, including the owner's notes
of 22:05, 22:10 and 22:12 UTC). Harness: fork `tatzelbrumm/gf180mcu_ocd_chipalooza`, branch `custom_padframe` @ `c66d733`;
upstream `RTimothyEdwards/gf180mcu_ocd_chipalooza` `main` @ `fd1c3ba` for comparison. Slot 15:
`no2/gf180mcu_no2_chipalooza_3__usb_tests` @ `bb56245` (gitea.osmocom.org). Marks: **[V]** verified from a file or run
named here, **[I]** inferred, **[U]** unverified.

## Answer: how difficult

**Final state (2026-12-01, 23:00 UTC): section 6.** After the owner's requirements of 22:25 UTC the harness change is
**symmetric** (one count `absorb=<n>` per pad, `n` fill10 on each side, bond pad centred), the **default output is
byte-identical** to the original scripts' (shown by `cmp`), and it lives on two branches made for the fork:
`wide-custom-pads` (from upstream `main`, generic only, for the harness maintainer) and `wide-custom-pads-cm` (on
`custom_padframe`, with the checks and slot 16's placeholder pads at `absorb=3`). Recommended for slot 16:
**`absorb=3`, 135 um**. Sections 2, 3 B and the pick of section 5 describe the earlier one-sided version
(`absorb=<lo>,<hi>`) and are superseded; its patches were removed from `fork_patches/`.


**Easy and low-risk on the harness side, and now implemented as a parameter.** Every pad of the frame stands between
plain runs of filler cells: 95 um on the left and right sides (`9 x fill10 + fill5`, pitch 170 um), 127 um on top and
bottom [V]. The generator places pads and fillers one after another and advances by each cell's abutment box, so a wider
pad that replaces some `fill10` stripes moves **no other pad and not its own bond pad** [V]. The change is written: a
config field **`absorb=<lo>,<hi>` per pad, stripes of 10 um on each side**, checked against the cell's width by
`parse_config.py`, which then shortens the spacer runs beside it; a tool that makes the wide pad (the 75 um pad plus
rails-only filler stripes); and the two custom-pad checks widened. That is **about 180 lines** (plus the README) in five files of the fork
(commit `da54dcf`), written and tested in about 2 hours. With no `absorb=` field the pad frame is unchanged
[V, placement and layout diff]. A prototype with both slot 16 pads at `absorb=3,3` (135 um) went through
`make config padframe wrappers` and both checks [V]. **The harness maintainer must accept it** (it changes the frame
generator and the "75 x 350 um" custom-pad contract). **Not pushed to the fork:** the session's request for push access
was refused by the permission system; the two commits are in `fork_patches/` (this folder) for the owner to push
(`git am`). For slot 16: **6 stripes on one side (135 um wide pad) is the smallest choice that holds the class-AB buffer**:
about 23600 um2 free, 1.7x the 13910 um2 the output pad measured before routing, and one 56 um wide strip that holds the
six-unit PMOS array (52.3 um wide); by area alone 5 stripes (1.5x) would do [I]. Slot 15's transmitter cells need
8 stripes on one side of each of its pads; the gaps they would use do not conflict with slot 16's [I].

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

## 6. Final harness change: symmetric, default byte for byte, two branches

Owner's requirements, `docs/launch/PADFRAME_FILLER_TASK.md` on `migration` (`cf15893`), and `docs/launch/COMMON_RULES.md`
section 2 "Wide pads" (`4dce405`).

### 6.1 Symmetric sizing (no new runs; assumption 4)

A gap on the left / right edge is `9 x fill10 + fill5` (95 um); with `n` fill10 absorbed on each side the pad is
`75 + 20 n` um wide and gains two strips of `(10 n - 4) x 279` um (2 um margin to the pad's own edge and to the remaining
filler). Free area = 7960 + 2 (10 n - 4) 279 um2 [I]. Need before routing: output 13910 um2, input 12805 um2.
**Routing margin used: 30 %** (18083 / 16647 um2).

| n per side | pad width | left between two such pads (one gap) | free area | / output 13910 | / input 12805 |
| ---: | ---: | --- | ---: | ---: | ---: |
| 1 | 95 | 7 fill10 + fill5 = 75 um | 11308 | 0.81 | 0.88 |
| 2 | 115 | 5 fill10 + fill5 = 55 um | 16888 | 1.21 | 1.32 |
| **3** | **135** | **3 fill10 + fill5 = 35 um** | **22468** | **1.62** | **1.75** |
| 4 | 155 | 1 fill10 + fill5 = 15 um | 28048 | 2.02 | 2.19 |

(n = 5 would need 10 fill10 from the gap between the two slot 16 pads, which has 9: not possible for both.)

**Smallest count with the 30 % margin: n = 3, 135 um, for both pads** (22468 um2). n = 2 (115 um) holds the bare area
with 21 % (output) / 32 % (input) to spare, too little for routing [I]. The coordinator's rough "20 to 25 um extra" is
n = 1 (+20 um): 11308 um2, short of both needs. With n = 3 each strip is 26 um wide; if the wide pad moves its side
substrate-tap rings out to its new edges, the strips join the pad's own zones (D0 becomes about 128 x 54.75 um, D1 about
128 x 35 um), and the six-unit array (52.3 x 116.8 um) fits D0 turned on its side [I]. Slot 15 under the symmetric scheme: a whole
`fstx_test` (75 um along the ring) needs a strip of at least 79 um, i.e. n = 8 per side, and its two pads share one gap
of 9 fill10 (G72), so at most n = 4 each (36 um strips): **the transmitter cells do not fit whole**; they would have to be
redrawn in two halves of at most 36 um, or slot 15 needs the one-sided option back [I]. Slot 15's designer decides.

### 6.2 The parameter

`config.txt`, dedicated pad line, optional last field **`absorb=<n>`** (fill10 per side):

```
s16_an[0]:	gf180_cm_io__asig_in_w3		s16_an_0	absorb=3
```

- `scripts/wide_pads.py` (new, 147 lines) + three hooks in `scripts/parse_config.py` (+20 / -2). The pad cell's width
  (`FIXED_BBOX` of its `.mag` in `magic/custom_io/` or `custom_pads/*/mag/`, else LEF `SIZE`) must be `75 + 20 n`;
  a mismatch stops `make config`: `Error:  s16_an[0] absorb=2 needs a 115 um wide pad, but gf180_cm_io__asig_in_w3 is
  135.0 um wide` [V]. No view yet: a warning. A bad field (`absorb=x`) or more fill10 than a run has: errors.
- In `gen_padframe.tcl` the `place_spacers_<side>` line on each side of a wide pad is replaced by the `place_pad_<side>`
  lines that procedure would run, with `n` fewer fill10; the fill5 / brk5 / fill1 stay, so some filler always remains
  between pads; a run between two wide pads gives up both counts. **The template is not touched**, so absent / zero
  fields leave every generated file byte-identical.
- Fork branch only: `custom_pads/tools/make_wide_pad.py <lib> <cell> <n>` (the 75 um pad plus `n`
  `gf180mcu_padframe_fill10_rails` per side, bond pad centred at x 0..75 of the box (-10n, 0, 75+10n, 350), a copy of
  the rails cell next to it so Magic finds it); `pad_abutment_check_custom.tcl` and `pad_edge_check.py --absorb <n>`
  accept the wide box (+20 and +24 lines).
- Line count: about 170 lines of Python/Tcl in total plus the rails cell and the docs; about 2.5 hours including the tests.

### 6.3 Branches and commits (made locally; **not pushed**, see below)

| Branch (for `tatzelbrumm/gf180mcu_ocd_chipalooza`) | Base | Commits |
| --- | --- | --- |
| `wide-custom-pads` (generic, for the harness maintainer) | upstream `RTimothyEdwards/gf180mcu_ocd_chipalooza` `main` `fd1c3ba` | `eeb6596` rails-only cell (`magic/`, `gds/gf180mcu_padframe_fill10_rails`); `135b8ad` `wide_pads.py` + `parse_config.py` hooks; `5719015` `config.txt` comment; `5405869` `doc/WIDE_CUSTOM_PADS.md` (the note for the maintainer) |
| `wide-custom-pads-cm` (the owner's setup) | `custom_padframe` `c66d733` | `90a4be0`, `5c0b6fb` (cherry-picks), `a221c6b` (`parse_config.py` hooks on this branch's version, same `wide_pads.py`), `035b4f2` checks + `make_wide_pad.py`, `ce71601` slot 16 placeholder pads `absorb=3`, `dc0a6f0` the note |

**Push:** the session's request to attach the fork with push access (`add_repo`) was refused by its permission system
and not retried. Delivered in `fork_patches/` instead:
`wide-custom-pads.bundle` and `wide-custom-pads-cm.bundle` (exact commits; `git fetch <bundle> wide-custom-pads:wide-custom-pads`,
then push the branch), and the same series as `git format-patch` files in `fork_patches/wide-custom-pads/` and
`fork_patches/wide-custom-pads-cm/` for reading (`git am` on the base reproduces each branch's tree exactly [V];
commit IDs then differ).

### 6.4 Evidence

| Check | How | Result |
| --- | --- | --- |
| default byte for byte, upstream | `make clean-config config` on `fd1c3ba` (original scripts) and on `wide-custom-pads`, unmodified and comment-patched `config.txt`; `cmp` of `gen_padframe.tcl`, `gf180mcu_padframe.v`, `chipalooza_frame_wrapper.v`; console logs diffed | identical [V] |
| default byte for byte, fork | the same on `c66d733` and `wide-custom-pads-cm` (before its slot 16 commit) | identical [V] |
| `absorb=3` on slot 16 (fork) | `make config padframe wrappers` | rc 0; only the known `open_source` logo line; runs 75 / 74 / 73 become 6 / 3 / 6 fill10 + fill5 [V] |
| placement | padframe inventory against the baseline | only `vss3v3_5`'s and `s15_an_1`'s runs (95 -> 65), `s16_an_1` 1787-1922, `s16_an_0` 1957-2092 change; pad parts and bond pads stay at 1817-1892 / 1987-2062; all other pads unmoved [V] |
| wrappers | label lines of slots 15, 16, 17 against the committed ones | identical (52, 63, 53) [V] |
| custom-pad checks | `pad_abutment_check_custom.tcl`; `pad_edge_check.py --pins --absorb 3` on Magic-written GDS | `custom_bad 0`, `WIDE ... 3 fill10 per side`; `EDGE_SUMMARY ... ok` for wide and plain pads; `--absorb 2` on a 3 cell: 2 errors [V] |
| width check | `absorb=2` on the 135 um cell | `make config` stops with the error above [V] |
| spacer composition reproduced | `absorb=1` on a plain right-edge pad | runs 85 / 85, following pads shifted by 10 then 20 um, as expected [V]; top/bottom and `brk5` runs by reading only |
| rails cell | KLayout XOR with the PDK `fill10` on 42/0 40/0 46/0 41/0 81/0 | 0.0 um2 [V] |
| not run | frame extraction / LVS, DRC of a wide pad, full-chip DRC | |

Logs: `outputs3/` in the notes folder on `sudel_buecher`.

## Pass / fail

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

## Rerun

```
# generic branch, from upstream main
git clone https://github.com/RTimothyEdwards/gf180mcu_ocd_chipalooza up && cd up          # main fd1c3ba
export PDK=gf180mcuD; make clean-config; make config; mkdir -p ../orig
cp scripts/gen_padframe.tcl verilog/gl/gf180mcu_padframe.v verilog/gl/chipalooza_frame_wrapper.v ../orig/
git checkout -- . && git fetch <this repo>/docs/migration/padframe-fillers/fork_patches/wide-custom-pads.bundle wide-custom-pads:wide-custom-pads
git checkout wide-custom-pads && git show fd1c3ba:config.txt > config.txt     # the unmodified config
make clean-config; make config
for f in scripts/gen_padframe.tcl verilog/gl/gf180mcu_padframe.v verilog/gl/chipalooza_frame_wrapper.v; do cmp ../orig/$(basename $f) $f; done

# owner's setup
git clone -b custom_padframe https://github.com/tatzelbrumm/gf180mcu_ocd_chipalooza cm && cd cm    # c66d733
git fetch <this repo>/docs/migration/padframe-fillers/fork_patches/wide-custom-pads-cm.bundle wide-custom-pads-cm:wide-custom-pads-cm
git checkout wide-custom-pads-cm && export PDK=gf180mcuD
make clean-config; make config; make padframe; make wrappers
python3 -I <this repo>/docs/migration/padframe-fillers/prototype/inventory.py magic/gf180mcu_padframe.mag widths3.txt
CUSTOM_PAD_DIRS=$PWD/custom_pads/gf180_cm_io/mag magic -dnull -noconsole -rcfile $PDK_ROOT/$PDK/libs.tech/magic/$PDK.magicrc \
    custom_pads/tools/pad_abutment_check_custom.tcl
```

`widths3.txt` (in `prototype/`) adds `gf180_cm_io__asig_in_w3 135 -30` and `gf180_cm_io__asig_out_w3 135 -30` (width and
abutment x0) to `widths.txt`. Another count: `python3 -I custom_pads/tools/make_wide_pad.py custom_pads/gf180_cm_io
gf180_cm_io__asig_out <n>` and `absorb=<n>` in `config.txt`.
