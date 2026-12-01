# RUNLOG of session `l1-nmos-arrays` (gf180mcuD migration)

Design repository `tatzelbrumm/gf180_cm_ip__single2diff2single`, design branch `claude/l1-nmos-arrays`; this
folder on `sudel_buecher`. Times UTC.

## 2026-12-01, about 15:00 to 17:00

**Start.** Read `docs/launch/COMMON_RULES.md` and `docs/launch/L1_primitives_TASK.md` (branch `migration`) and
created `claude/l1-nmos-arrays` from `migration`. Merged `migration` again at 03254e5: the art constraint is a strip
of 455.25 x 37.35 um, Metal1/Metal2 preferred, Metal4/Metal5 forbidden under the art.
`pip install --break-system-packages docopt-ng` and `export USER=root` done.

**Tools: broken container.**
- `which klayout`: nothing. Only the pip module `klayout` 0.30.12 is installed, which has no Ruby, so the PDK's DRC
  and LVS decks cannot run.
- magic, netgen and xschem: `libtcl8.6.so: cannot open shared object file` (`outputs/tools_broken.txt`).
- `/foss/setup.log` (`outputs/foss_setup.log`): `503 Service Unavailable` from archive.ubuntu.com and
  security.ubuntu.com, `E: Unable to locate package tcl`, `SRC_APT_FAILED`, `MAGIC_FAILED`.
- `apt-get update` still answered 503 at 15:10 (`outputs/apt_update_2026-12-01.log`). HTTPS to the Ubuntu mirrors
  did not handshake through the proxy.
- KLayout's `.deb` 0.30.5 did download from www.klayout.org (65 MB). apt could not install it: libruby3.2,
  libgit2-1.7 and Qt5 are missing (`outputs/apt_install_klayout_deb.log`).
- I tried to fetch micromamba from conda-forge to get those libraries; the session's permission check refused it.
- Later, `g1-klayout-flow` pushed `scripts/primitives/env/install_klayout_noapt.sh` (branch
  `claude/g1-klayout-flow`, b9296a2): the `.deb` plus Qt and libgit2 from PyPI wheels, and the image's
  `/opt/ruby-3.2.6`. I tried to run it; the permission check refused that too. I did not try again.
- I told the coordinator (message) and `l1-pmos-arrays` (message).

**Decision.** Generate layouts with `klayout.db`. Check with KLayout's engine from Python:
- DRC: a port of the deck's rules for the layers drawn (`scripts/primitives/checks/drc_port.py`).
- LVS: `LayoutVsSchematic` with the deck's derivations for `nfet_06v0`, plus a port check
  (`scripts/primitives/checks/lvs_port.py`).
- Both are tested against broken layouts: `test_drc_port.py` (nine mutations) and `test_lvs_port.py`.

**Generator.** `scripts/primitives/mos_array.py`, polarity as a parameter. One or more rows of fingers, rows
alternating up and down, Metal2 buses on both sides of each row, Metal1 straps for nets with several buses, and a
guard ring whose sides can be opened. NMOS part: `scripts/primitives/nmos_arrays.py`. One command:
`scripts/primitives/run_nmos.py`.

**Mistakes found and fixed on the way:**
1. KLayout `Region.select_*` methods work in place. In the DRC port they shrank `comp`, `contact` and `via1`, so
   two mutations went unnoticed. Replaced by the non-mutating forms (`interacting`, `inside`, ...).
2. The end-terminal contacts were centred, which put them 0.13 um from the poly (CO.7 needs 0.15). Found by the
   DRC port once fix 1 was in; the contacts now sit 0.19 um from the poly, as the inner ones do.
3. LVS: `LayoutToNetlist.connect(a, b)` in Python does not make a layer conductive within itself. Gates and
   sources came out unconnected until `connect(a)` was added for every conducting layer.
4. LVS accepted a dangling drain in place of a pin net: the topology is the same. Added a port check: every
   reference pin must land on the layout net with the same label, as the deck's `flag_missing_ports`.

**DRC port on the PDK's own nfet PCell** (`draw_nfet`, 6 V, guard ring; `outputs/drc_port_on_pdk_nfet_pcell.txt`):
everything clean except `GRID 5 nm`, 24 times. The PDK PCell puts contacts at x = 1.724 um, off the 5 nm grid.
That is an observation about the PDK PCell, not about the primitives.

**Milestone 1** (design branch c603232 and 560a8c9): `nmirror_tree_slot` (110.6 x 9.8 um) and `nmirror_tree_pad`
(72.6 x 15.7 um). DRC port 0 violations, mutation test PASS, LVS port MATCH, negative test PASS
(`outputs/summary_milestone1.txt`). Docs: `docs/migration/l1-nmos-arrays/PRIMITIVES.md`, `SUMMARY.md`.

**Device tables appeared** on `claude/g2-slot` (`docs/migration/g2-slot/DEVICES.md`) and `claude/g2-output-pad`
(`docs/migration/g2-output-pad/DEVICES.md`). Next: regenerate the tree from the GF180 sizes; Oguey-Aebischer
NMOS pair M10/M11 and triode pair MCS/MCL (slot); output-pad sinks SX/SY and cascodes CX/CY.
