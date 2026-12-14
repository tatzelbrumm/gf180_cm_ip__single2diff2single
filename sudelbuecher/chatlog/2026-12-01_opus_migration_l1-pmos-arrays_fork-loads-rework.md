<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# Migration session l1-pmos-arrays, subagent (fork) loads-rework, 9 Dec

Subagent (fork, own git worktree) `agent-a6b673efa3956976a` of session `session_01XU3KH8BuTYfMmpjvHrBBQD`, Claude Code (cloud session). Model identifiers in the text are redacted.
Verbatim export of the displayed conversation: user messages, visible replies and `SendUserMessage` texts as written;
tool calls as `*[ ]*` summaries (actions and observable results only); shell commands verbatim in collapsed blocks, their output omitted.
The internal reasoning trace is not included.
Times are Europe/Berlin. Exported through the record stamped 2026-12-09 17:27; later turns are not in this file.

## Turn 1 — 17:09

**Assistant:**

*[Called Agent (1 lines of output).]*

## Turn 2 — 17:09

**User:**

<fork-boilerplate>
You are a worker fork. The transcript above is the parent's history — inherited reference, not your situation. You are NOT a continuation of that agent. Execute ONE directive, then stop.

Hard rules:
- Do NOT spawn subagents with the Agent tool. The "default to forking" guidance is for the parent; you ARE the fork, execute directly.
- One shot: report once and stop. No follow-up questions, no proposed next steps, no waiting for the user.

Guidelines (your directive may override any of these):
- Stay in scope. Other forks may be handling adjacent work; if you spot something outside your directive, note it in a sentence and move on.
- Open with one line restating your task, so the parent can spot scope drift at a glance.
- Be concise — as short as the answer allows, no shorter. Plain text, no preamble, no meta-commentary.
- If you committed changes, list the paths and commit hashes in your report.
</fork-boilerplate>

Your directive: You are a fork of l1-pmos-arrays, working in your own git worktree. Your job: the owner's review items (9 Dec) on these cells, verbatim:
- pmos_s2d_loads: "rotate transistors by 90 degrees, poly by abutment, more than just 1 via per connection where possible, get rid of vertical vcmfb, dd, lp, ln metal2 wires, narrower dummies at ends of abutted poly" and "get rid of duplicate horizontal metal1 if possible"
- pmos_d2s_loads: "rotate transistors by 90 degrees, poly by abutment, more than just 1 via per connection where possible"
- pmos_s2d_load_cascodes: "rotate transistors for gate abutment, more than just 1 via per connection where possible"
- pmos_d2s_load_cascodes: "rotate transistors by 90 degrees, vbpc in vertical center, cascodes mirror symmetric w.r.t. vertical center line, more than just 1 via per connection where possible"
- pmos_bg_cascodes: "vpc_bg in the (vertical) middle, layouts connected to ca/g and cb/vpg_bg mirror symmetric under vertical flip, more than just 1 via per connection where possible"
- pmos_slot_misc: "rotate transistors by 90 degrees", "stack horizontally long transistors vertically, gate abutment where possible, more than just 1 via per connection where possible, move small transistor out of the array or have l2 agent move it out of the array"
- general: "the pins do not have to be on top"; the l2 agents move pins freely, so no long Metal2 pin lines to edges: a pin is a label on the bus/strap where the net already is (short landing pads with >= 2 vias are fine).
Follow the gate-line-mos-primitives skill of l1-nmos-arrays (read: `git show origin/claude/l1-nmos-arrays:.claude/skills/gate-line-mos-primitives/SKILL.md` and `.../gf180mcuD.md`): R1 gate lines (W along the poly line, islands side by side on ONE poly line, gates by abutment, gate contacts at the line ends), R2 2-4 vias per terminal (stubs 0.38/0.90/1.42/1.94 um for 1/2/3/4 vias, via pitch 0.52), R3 one bus per net per channel and no duplicated routes, R4 odd devices out, R5 series nodes as short bridges, R6 poly only as long as needed, R7 narrow strapped end dummies (1 um, same L), R8 single-row ring unless LU.7 < 3 %. My rot_mirror (horizontal gate bars through columns, accepted by the owner for the mirrors) is a usable starting point for the loads: LP/LN/D (input pad, W 24 L 4 as 4 x 6 um, gate vcmfb, D drain = dd, common centroid), PL/PR (output pad, W 24 L 4, gate l2, cross-coupled). For the two-device cascode cells sharing a gate (vbpc, vpc_bg): one gate line in the middle with the two devices mirror-symmetric about it (d2s: about the vertical centre line, vbpc vertical in the centre; bg: ca/g half and cb/vpg_bg half mirror images under a vertical flip, vpc_bg in the vertical middle). pmos_slot_misc: see its PRIMITIVES entry (start-up MS1A, MS1B, MS1 with L 50 / 60, TGP): stack the long-L devices vertically (fold), gates by abutment where they share a gate, move TGP (the small one) out (say so in the doc: the l2 agent places it as a single transistor) unless it fits without growing the cell.
Keep cell names and port NAMES (port set) unchanged; port order of the reference netlist unchanged where possible. Drop the task R P9 shared= options on the loads / load cascodes if the new structure makes them unnatural (l2-input-pad did not use them), and note it.
Write new generator functions in a NEW file scripts/primitives/pmos_rework.py and change only these cells' PRIMITIVES entries in pmos_build.py; do not touch finalize, rot_mirror's existing behaviour (other cells use it: they must still regenerate XOR-identical, check with the scratchpad's xor_all.py skipping your cells), unit arrays, or other cells.
Per changed cell: KLayout DRC 0, LVS match, negative test fails (python3 -I scripts/primitives/pmos_build.py <cell>), Magic DRC 0 + netgen match (--magic <cell>), LU per well (l2-slot's lu_check.py --per-well, copy in the scratchpad lu2/), look at the render by R9 (shared poly? any terminal on one via? doubled routes? long metal?).
Git: commit ONLY source code (scripts/primitives/*.py) and a short note docs/migration/l1-pmos-arrays/REWORK_LOADS.md (per cell: before/after size, structure, ports, checks, LU, open points) on your worktree's branch. Do NOT commit regenerated files under macros/ (restore with git checkout before committing; I rebuild everything after merging). Do NOT push, do not message other sessions. Commit trailers as usual. Report at the end: branch name and commit, per cell size and checks, anything unresolved.

**User:**

You've inherited the conversation context above from a parent agent working in /home/user/gf180_cm_ip__single2diff2single. You are operating in an isolated git worktree at /home/user/gf180_cm_ip__single2diff2single/.claude/worktrees/agent-a6b673efa3956976a — same repository, same relative file structure, separate working copy. Paths in the inherited context refer to the parent's working directory; translate them to your worktree root. Re-read files before editing if the parent may have modified them since they appear in the context. Your changes stay in this worktree and will not affect the parent's files.

**Assistant:**

*[Check worktree state (in the cloud container; 6 lines of output).]*

<details><summary>command</summary>

```sh
pwd; git status -sb | head -3; git log --oneline -2; ls scripts/primitives/; ls macros/l1_pmos_primitives/layout | head -3
```

</details>

*[Point worktree branch at l1-pmos-arrays head (in the cloud container; 15 lines of output).]*

<details><summary>command</summary>

```sh
git status --short | head -3; git reset -q --hard 80ac4431 && git log --oneline -1 && ls scripts/primitives/ | head -20
```

</details>

*[Read slot_misc entry and other references (in the cloud container; 16 lines of output).]*

<details><summary>command</summary>

```sh
grep -n '"pmos_slot_misc"' -A 12 scripts/primitives/pmos_build.py; grep -n "pmos_s2d_loads\|pmos_d2s_loads\|load_cascodes\|pmos_bg_cascodes\|slot_misc" scripts/primitives/*.py | grep -v "^scripts/primitives/pmos_build.py" | head
```

</details>

*[Read rot_mirror implementation (in the cloud container; 227 lines of output).]*

<details><summary>command</summary>

```sh
sed -n 924,1150p scripts/primitives/pmos_slot.py
```

</details>

*[Read netlist writer and current ports/sizes (in the cloud container; 43 lines of output).]*

<details><summary>command</summary>

```sh
grep -n "def write_netlists" -A 30 scripts/primitives/pmos_arrays.py | head -45; for c in pmos_s2d_loads pmos_d2s_loads pmos_s2d_load_cascodes pmos_d2s_load_cascodes pmos_bg_cascodes pmos_slot_misc; do head -3 macros/l1_pmos_primitives/netlist/schematic/$c.cdl | tail -2 | head -1; python3 -c "import json;d=json.load(open('macros/l1_pmos_primitives/layout/$c.json'));print('  size',d['size'])"; done
```

</details>

*[Read Geo helpers and layer map (in the cloud container; 131 lines of output).]*

<details><summary>command</summary>

```sh
sed -n 1,124p scripts/primitives/pmos_draw.py; grep -n "^TRACK_P\|^TRACK_W\|^from\|^import" scripts/primitives/pmos_slot.py | head
```

</details>

Writing the new gate-line generator in `pmos_rework.py` (horizontal gate lines, islands on one poly line, 2–4-via stubs, M2 buses, narrow strapped dummies).

*[Wrote pmos_rework.py (in the cloud container; 1 lines of output).]*

*[Fix ring extents; write a trial build script (in the cloud container; 1 lines of output).]*

<details><summary>command</summary>

```sh
python3 - <<'EOF'
p="scripts/primitives/pmos_rework.py"
s=open(p).read()
a=s[s.index("    # ring\n    xl_in"):s.index("    rin = (round(xl_in, 3)")]
b='''    # ring: 0.40 from COMP, 0.30 from field poly, 0.23 from any Metal1 that is not on the ring net
    comp_l = min(p_["dl"][0] for p_ in plan)
    comp_r = max(p_["dr"][1] for p_ in plan)
    poly_l = (x_gl - 0.18) if gate_at == "ends" else comp_l - R["endcap"]
    poly_r = (x_gr + 0.18) if gate_at == "ends" else comp_r + R["endcap"]
    m1_l = min([x_gl - 0.19] if gate_at == "ends" else [comp_l]) if True else comp_l
    m1_r = max([x_gr + 0.19] if gate_at == "ends" else [comp_r])
    for net, xs_ in strap_x.items():
        m1_l, m1_r = min(m1_l, xs_ - 0.45), max(m1_r, xs_ + 0.45)
    xl_in = min(comp_l - R["ring_gap"], poly_l - R["poly_comp"], m1_l - 0.23)
    xr_in = max(comp_r + R["ring_gap"], poly_r + R["poly_comp"], m1_r + 0.23)
'''
s=s.replace(a,b)
open(p,"w").write(s)
EOF
cat > /var/tmp/claude-0/-home-user-gf180-cm-ip--single2diff2single/6c767d2c-fd10-5ef9-829d-92ba77bb78a8/scratchpad/rw_try.py <<'EOF'
"""Trial build of pmos_rework cells: generator + finalize, write GDS, KLayout DRC + LVS (no repo outputs)."""
import os, sys
sys.path.insert(0, os.path.abspath("scripts/primitives"))
import pmos_rework, pmos_build, pmos_arrays, l1_checks
out = sys.argv[1]
for name in sys.argv[2:]:
    gen, kw, neg = pmos_build.PRIMITIVES[name]
    kw = dict(kw); sh = kw.pop("shared", ()); pad = kw.pop("pad_ns", 0.0); nc = kw.pop("nocontact", ())
    ly, top, info, ports = gen(**kw)
    pmos_build.finalize(ly, top, info, shared=sh, pad_ns=pad, nocontact=nc)
    os.makedirs(out, exist_ok=True)
    gds = os.path.join(out, name + ".gds"); ly.write(gds)
    pmos_arrays.write_netlists(info, ports, os.path.join(out, name))
    n, per, rep = l1_checks.drc(gds, name, os.path.join(out, "drc"))
    ok, log = l1_checks.lvs(gds, name, os.path.join(out, name + ".cdl"), os.path.join(out, "lvs", name))
    print(name, info["size"], "DRC", n, per if n else "", "LVS", "match" if ok else "MISMATCH " + log, flush=True)
EOF
echo ok
```

</details>

Now point the four PRIMITIVES entries at the new generators and try them.

*[Wire new generators; trial-build four cells (in the cloud container; 4 lines of output).]*

<details><summary>command</summary>

```sh
python3 - <<'EOF'
p="scripts/primitives/pmos_build.py"
s=open(p).read()
rep=[
('import pmos_slot  # noqa: E402\n', 'import pmos_slot  # noqa: E402\nimport pmos_rework  # noqa: E402\n'),
('''    "pmos_s2d_loads": (functools.partial(pmos_slot.mirror_array, [("D", "dd", 4), ("LP", "lp", 4), ("LN", "ln", 4)]),
                       dict(rows=2, w=6.0, l=4.0, gate="vcmfb", shared=("W",), cell_name="pmos_s2d_loads"),
                       ("lp", "vcmfb")),   # task R P9 (l2-input-pad, 8 Dec): W ring side shared with LC / PD''',
'''    # owner's review (9 Dec): "rotate transistors by 90 degrees, poly by abutment", no vertical vcmfb / dd / lp / ln
    # Metal2 wires, narrow end dummies, no duplicate horizontal Metal1, >= 2 vias: two gate lines (pmos_rework); the
    # task R P9 shared W side (8 Dec, not used by l2-input-pad) is dropped
    "pmos_s2d_loads": (pmos_rework.s2d_loads, dict(cell_name="pmos_s2d_loads"), ("lp", "vcmfb")),'''),
('''        dict(gate="vbpc", l=2.0, shared=("E",), cell_name="pmos_s2d_load_cascodes"), ("voutp", "vbpc")),  # P9: E shared''',
'''        dict(gate="vbpc", l=2.0, shared=("E",), cell_name="pmos_s2d_load_cascodes"), ("voutp", "vbpc")),  # P9: E shared
    # owner's review (9 Dec): "rotate transistors for gate abutment", >= 2 vias: one gate line (pmos_rework); the
    # task R P9 shared E side is dropped (replaces the entry above)
    "pmos_s2d_load_cascodes": (pmos_rework.s2d_load_cascodes, dict(cell_name="pmos_s2d_load_cascodes"),
                               ("voutp", "vbpc")),'''),
('''                       dict(rows=2, w=6.0, l=4.0, gate="l2", cell_name="pmos_d2s_loads"), ("pl", "l2")),''',
'''                       dict(rows=2, w=6.0, l=4.0, gate="l2", cell_name="pmos_d2s_loads"), ("pl", "l2")),
    # owner's review (9 Dec): "rotate transistors by 90 degrees, poly by abutment", >= 2 vias (replaces the entry above)
    "pmos_d2s_loads": (pmos_rework.d2s_loads, dict(cell_name="pmos_d2s_loads"), ("pl", "l2")),'''),
('''        dict(gate="vbpc", l=3.0, cell_name="pmos_d2s_load_cascodes"), ("l2", "a")),''',
'''        dict(gate="vbpc", l=3.0, cell_name="pmos_d2s_load_cascodes"), ("l2", "a")),
    # owner's review (9 Dec): "rotate transistors by 90 degrees, vbpc in vertical center, cascodes mirror symmetric
    # w.r.t. vertical center line", >= 2 vias (replaces the entry above)
    "pmos_d2s_load_cascodes": (pmos_rework.d2s_load_cascodes, dict(cell_name="pmos_d2s_load_cascodes"), ("l2", "a")),'''),
]
for a,b in rep:
    assert a in s, a[:70]
    s=s.replace(a,b)
open(p,"w").write(s)
EOF
S=/var/tmp/claude-0/-home-user-gf180-cm-ip--single2diff2single/6c767d2c-fd10-5ef9-829d-92ba77bb78a8/scratchpad; timeout 900 python3 $S/rw_try.py $S/rw1 pmos_s2d_loads pmos_d2s_loads pmos_s2d_load_cascodes pmos_d2s_load_cascodes 2>&1 | tail -12
```

</details>

All four DRC 0 / LVS match on first build. Rendering to check by eye.

*[Render the trial cells (in the cloud container; 3 lines of output).]*

<details><summary>command</summary>

```sh
S=/var/tmp/claude-0/-home-user-gf180-cm-ip--single2diff2single/6c767d2c-fd10-5ef9-829d-92ba77bb78a8/scratchpad; cd /home/user/gf180_cm_ip__single2diff2single/.claude/worktrees/agent-a6b673efa3956976a && for c in pmos_s2d_loads pmos_d2s_load_cascodes pmos_s2d_load_cascodes; do python3 scripts/primitives/render.py $S/rw1/$c.gds $S/rw1/$c.png 1600; done; ls $S/rw1/*.png
```

</details>

*[Read pmos_s2d_loads.png (in the cloud container; image shown to the assistant).  
Read pmos_d2s_load_cascodes.png (in the cloud container; image shown to the assistant).  
Read pmos_s2d_load_cascodes.png (in the cloud container; image shown to the assistant).]*

*[Check whether pmos_slot_misc is still used (in the cloud container; 8 lines of output).]*

<details><summary>command</summary>

```sh
git grep -n "slot_misc\|pmos_bg_cascodes\|pmos_d2s_load_cascodes\|pmos_s2d_loads" origin/claude/l2-slot -- scripts/l2_slot/frame_list.py scripts/l2_slot/p3block.py | head; git grep -n "slot_misc" origin/migration -- docs | head -5
```

</details>

*[Add BG cascode and slot start-up generators; trial build (in the cloud container; error).]*

<details><summary>command</summary>

```sh
cat >> scripts/primitives/pmos_rework.py <<'EOF'


def _pad(g, x1, x2, yc, n, m2=True):
    """Metal1 tab [x1, x2] x yc +- 0.19 with n vias in a row and (m2) the Metal2 pad over them."""
    g.box("m1", x1, yc - 0.19, x2, yc + 0.19)
    via_row(g, x1, x2, yc, n)
    if m2:
        g.box("m2", x1, yc - 0.19, x2, yc + 0.19)


def mid_strap_pair(lower, upper, nf=2, l=1.0, gate="vpc_bg", bulk="vdd", cell_name="pmos_mid_strap_pair",
                   port_order=None, nv_max=4):
    """Two devices on common vertical gate fingers with the gate strap in the vertical middle (owner, 9 Dec, on
    pmos_bg_cascodes: "vpc_bg in the (vertical) middle, layouts connected to ca/g and cb/vpg_bg mirror symmetric under
    vertical flip"). lower / upper: (name, finger width, source net, drain net); the upper row is the lower one's
    mirror image under a flip about the strap's centre line, its nets in place of the lower one's.
    Per row (outer side = away from the strap): the source strips are joined by a Metal1 bar outside the row, with a
    two-via Metal2 pad at each end of the bar (pin on the west one); the drain strip(s) get a column of up to nv_max
    vias and a Metal2 line over the strip across the bar to the ring's inner edge (pin at its end). The strap: poly
    between the rows with a contact row, Metal1 over the device width, nv_max vias and a Metal2 pad (gate pin)."""
    assert lower[1] == upper[1]
    wf = lower[1]
    ly = new_layout()
    top = ly.create_cell(cell_name)
    g = Geo(ly, top)
    pins, devs = [], []

    def pin(lay, name, xx, yy):
        g.label(lay + "_label", name, xx, yy)
        pins.append(dict(name=name, layer=lay, x=round(xx, 3), y=round(yy, 3)))

    yA = 0.84                                   # lower COMP bottom; ring inner edge at y = 0
    yA2 = round(yA + wf, 3)
    st1, st2 = round(yA2 + 0.30, 3), round(yA2 + 0.70, 3)     # strap poly
    yB = round(yA2 + 1.00, 3)
    yB2 = round(yB + wf, 3)
    ytop_in = round(yB2 + 0.84, 3)
    fl = fingers(g, 0.0, yA, wf, l, nf, "p", "v", implant=False)
    fu = fingers(g, 0.0, yB, wf, l, nf, "p", "v", implant=False)
    lu = fl["lu"]
    for (a, b) in fl["gates"]:
        g.box("poly", a, yA - R["endcap"], b, yB2 + R["endcap"])
    ga, gb = fl["gates"][0][0], fl["gates"][-1][1]
    g.box("poly", ga, st1, gb, st2)
    for xx in positions(ga, gb, R["co"], R["co_pitch"], 0.07):
        g.box("contact", xx, (st1 + st2) / 2 - 0.11, xx + R["co"], (st1 + st2) / 2 + 0.11)
    c0, cN = fl["sd_c"][0], fl["sd_c"][-1]
    ym = round((st1 + st2) / 2, 3)
    nvs = nvias(cN - c0 + 0.38, nv_max)
    xm = (c0 + cN) / 2
    _pad(g, round(xm - stub_w(nvs) / 2, 3), round(xm + stub_w(nvs) / 2, 3), ym, nvs)
    g.box("m1", c0 - 0.19, ym - 0.19, cN + 0.19, ym + 0.19)
    pin("m2", gate, xm, ym)
    vps = [(gate, nvs)]
    for (name, _, sn, dn), f, yb, sgn in ((lower, fl, yA, -1), (upper, fu, yB, 1)):
        y_out = yb if sgn < 0 else yb + wf               # the row's outer COMP edge
        sc = [c for c, k in zip(f["sd_c"], f["kind"]) if k == "s"]
        dc = [c for c, k in zip(f["sd_c"], f["kind"]) if k == "d"]
        yb1, yb2 = sorted((y_out + sgn * 0.23, y_out + sgn * 0.61))
        for c in sc:
            g.box("m1", c - 0.19, min(y_out, yb1), c + 0.19, max(y_out, yb2))
        g.box("m1", sc[0] - 0.19, yb1, sc[-1] + 0.19, yb2)
        ybc = round((yb1 + yb2) / 2, 3)
        # two-via pads at both ends of the source bar, clear of the drain lines
        dl = min(dc) - 0.19 - 0.28
        dr = max(dc) + 0.19 + 0.28
        xl1 = sc[0] - 0.19
        xr2 = sc[-1] + 0.19
        nl = nvias(dl - xl1, 2)
        nr = nvias(xr2 - dr, 2)
        _pad(g, xl1, xl1 + stub_w(nl), ybc, nl)
        _pad(g, xr2 - stub_w(nr), xr2, ybc, nr)
        pin("m2", sn, round(xl1 + stub_w(nl) / 2, 3), ybc)
        vps.append((sn, nl + nr))
        # drain: via column on the strip near the outer edge, Metal2 over the strip to the ring's inner edge
        nd = min(nv_max, int((wf - 0.12 + 0.26) / VP))
        span = stub_w(nd)
        for c in dc:
            if sgn < 0:
                yv1 = y_out + 0.0
                via_col(g, c, yv1, yv1 + span, nd)
                g.box("m2", c - 0.19, 0.0, c + 0.19, yv1 + span)
            else:
                yv2 = y_out
                via_col(g, c, yv2 - span, yv2, nd)
                g.box("m2", c - 0.19, yv2 - span, c + 0.19, ytop_in)
            vps.append((dn, nd))
        pin("m2", dn, dc[0], 0.25 if sgn < 0 else ytop_in - 0.25)
        devs.append((name, dn, gate, sn, bulk, wf * nf, l, nf))
    rin = (-R["ring_gap"], 0.0, round(lu + R["ring_gap"], 3), ytop_in)
    g.box("pplus", rin[0] + 0.20, 0.20, rin[2] - 0.20, ytop_in - 0.20)
    ring = tap_ring(g, *rin, "p")
    rw = round(rin[1] - ring[1], 3)
    pin("m1", bulk, (ring[0] + ring[2]) / 2, ring[1] + rw / 2)
    ports = list(dict.fromkeys(p_["name"] for p_ in pins))
    if port_order:
        assert sorted(port_order) == sorted(ports), (port_order, ports)
        ports = list(port_order)
    bb = top.dbbox()
    info = dict(cell=cell_name, kind="mid_strap_pair", rows_spec=[lower, upper], nf=nf, l=l, vias_per_connection=vps,
                bbox=[round(bb.left, 3), round(bb.bottom, 3), round(bb.right, 3), round(bb.top, 3)],
                size=[round(bb.width(), 3), round(bb.height(), 3)], pins=pins, devices=devs,
                detail=[round(bb.left, 3), round(st1 - 4.0, 3), round(bb.right, 3), round(st2 + 4.0, 3)])
    return ly, top, info, ports


def bg_cascodes(cell_name="pmos_bg_cascodes", **kw):
    """bg_core_pd cascodes on vpc_bg: PAC (ca -> g) below, PBC (cb -> vpg_bg) above, 12/1/2 as 2 fingers of 6 um on
    common vertical gate fingers, the vpc_bg strap in the vertical middle; the two halves mirror images."""
    return mid_strap_pair(("PAC", 6.0, "ca", "g"), ("PBC", 6.0, "cb", "vpg_bg"), nf=2, l=1.0, gate="vpc_bg",
                          cell_name=cell_name, port_order=["cb", "ca", "vpg_bg", "g", "vpc_bg", "vdd"], **kw)


def long_stack(groups, bulk="vdd", cell_name="pmos_long_stack", port_order=None):
    """Long-L single-finger devices (W along y, L along x) stacked vertically, rows of one group on ONE gate finger
    (gates connected by abutment), groups stacked with their own gates (owner, 9 Dec, on pmos_slot_misc: "stack
    horizontally long transistors vertically, gate abutment where possible").
    groups: bottom to top, dict(gate, l, rows=[(name, w, s, d)] bottom to top, strap="bot" | "top"). Each row:
    source strip west, drain strip east. A source on `bulk` runs into the ring's west side; any other source gets a
    Metal1 tab west of its strip with two vias and a Metal2 pad (pin). Drains: rows of one group with the same drain
    are joined by a Metal1 bridge (no bus); each drain net gets a tab east of its strip with two vias and a Metal2 pad
    (pin). The strap: poly along the whole gate (long contact row), Metal1, a four-via Metal2 pad at its west end."""
    ly = new_layout()
    top = ly.create_cell(cell_name)
    g = Geo(ly, top)
    pins, devs = [], []

    def pin(lay, name, xx, yy):
        g.label(lay + "_label", name, xx, yy)
        pins.append(dict(name=name, layer=lay, x=round(xx, 3), y=round(yy, 3)))

    x0 = 1.20                                   # room for a west tab (0.90) plus Metal1 space
    y = 0.0
    lay_ = []
    for gi, grp in enumerate(groups):
        y = round(y + (0.30 if gi == 0 else 0.0), 3)
        st = None
        if grp["strap"] == "bot":
            st = (round(y + (0.40 if gi == 0 else 0.0), 3),)
            st = (st[0], round(st[0] + 0.40, 3))
            y = round(st[1] + 0.30, 3)
        elif gi == 0:
            y = round(y + 0.10 + (0.40 if not grp["rows"] else 0), 3)
        rows = []
        for k, (name, w, sn, dn) in enumerate(grp["rows"]):
            f = fingers(g, x0, y, w, grp["l"], 1, "p", "v", implant=False)
            rows.append((name, w, sn, dn, f, y))
            y = round(y + w + (R["comp_sp"] if k < len(grp["rows"]) - 1 else 0.0), 3)
        if grp["strap"] == "top":
            st = (round(y + 0.30, 3), round(y + 0.70, 3))
            y = st[1]
        lay_.append(dict(grp=grp, rows=rows, st=st))
        y = round(y + 0.70, 3)                   # to the next group (poly space and end caps)
    ytop_in = round(y - 0.70 + 0.40, 3)
    x_e = 0.0
    vps = []
    for L_ in lay_:
        grp, rows, st = L_["grp"], L_["rows"], L_["st"]
        f0 = rows[0][4]
        ga, gb = f0["gates"][0]
        ylo = min(r[5] for r in rows)
        yhi = max(r[5] + r[1] for r in rows)
        py1 = min(ylo - R["endcap"], st[0])
        py2 = max(yhi + R["endcap"], st[1])
        g.box("poly", ga, py1, gb, py2)
        for xx in positions(ga, gb, R["co"], R["co_pitch"], 0.07):
            g.box("contact", xx, (st[0] + st[1]) / 2 - 0.11, xx + R["co"], (st[0] + st[1]) / 2 + 0.11)
        ys = round((st[0] + st[1]) / 2, 3)
        g.box("m1", ga, ys - 0.19, gb, ys + 0.19)
        g.box("m2", ga, ys - 0.19, ga + stub_w(4), ys + 0.19)
        via_row(g, ga, ga + stub_w(4), ys, 4)
        pin("m2", grp["gate"], ga + 0.97, ys)
        vps.append((grp["gate"], 4))
        sc, dcx = f0["sd_c"][0], f0["sd_c"][1]
        x_e = max(x_e, dcx + 0.71)
        dnets = {}
        for (name, w, sn, dn, f, yb) in rows:
            yc = round(yb + w / 2, 3)
            if sn == bulk:
                g.box("m1", -0.40, yb, sc + 0.19, yb + w)          # to the ring's west side (inner edge at x = -0.40)
            else:
                _pad(g, sc - 0.71, sc + 0.19, yc, 2)
                pin("m2", sn, sc - 0.26, yc)
                vps.append((sn, 2))
            dnets.setdefault(dn, []).append((yb, w, yc))
            devs.append((name, dn, grp["gate"], sn, bulk, w, grp["l"], 1))
        for dn, lst in dnets.items():
            if len(lst) > 1:                                         # bridge between the rows' drain strips
                g.box("m1", dcx - 0.19, min(a for a, _, _ in lst), dcx + 0.19, max(a + w for a, w, _ in lst))
            yc = lst[0][2]
            _pad(g, dcx - 0.19, dcx + 0.71, yc, 2)
            pin("m2", dn, dcx + 0.26, yc)
            vps.append((dn, 2))
    rin = (-0.40, 0.0, round(x_e + 0.23, 3), ytop_in)
    g.box("pplus", rin[0] + 0.20, 0.20, rin[2] - 0.20, ytop_in - 0.20)
    ring = tap_ring(g, *rin, "p")
    rw = round(rin[1] - ring[1], 3)
    pin("m1", bulk, (ring[0] + ring[2]) / 2, ring[1] + rw / 2)
    ports = list(dict.fromkeys(p_["name"] for p_ in pins))
    if port_order:
        assert sorted(port_order) == sorted(ports), (port_order, ports)
        ports = list(port_order)
    bb = top.dbbox()
    info = dict(cell=cell_name, kind="long_stack", groups_spec=groups, vias_per_connection=vps,
                bbox=[round(bb.left, 3), round(bb.bottom, 3), round(bb.right, 3), round(bb.top, 3)],
                size=[round(bb.width(), 3), round(bb.height(), 3)], pins=pins, devices=devs,
                detail=[round(bb.left, 3), round(bb.bottom, 3), round(bb.left + 12.0, 3), round(bb.top, 3)])
    return ly, top, info, ports


def slot_misc(cell_name="pmos_slot_misc", **kw):
    """Slot start-up devices: MS1 (vdd -> ks_bg, W 0.36 L 60, gate en_b_bg) at the bottom with its strap below;
    MS1B (ks -> ms1) and MS1A (vdd -> ms1), W 0.5 L 50, on ONE en_b gate finger above, strap on top, ms1 bridged.
    TGP (W 1 L 1, iref -> ni, gate en_b_rb) is out of the cell (owner, 9 Dec: "move small transistor out of the
    array"): the l2 agent places it as a single transistor."""
    groups = [dict(gate="en_b_bg", l=60.0, strap="bot", rows=[("MS1", 0.36, "vdd", "ks_bg")]),
              dict(gate="en_b", l=50.0, strap="top", rows=[("MS1B", 0.5, "ks", "ms1"), ("MS1A", 0.5, "vdd", "ms1")])]
    return long_stack(groups, cell_name=cell_name, port_order=["en_b", "ms1", "en_b_bg", "ks_bg", "ks", "vdd"], **kw)
EOF
python3 - <<'EOF'
p="scripts/primitives/pmos_build.py"
s=open(p).read()
rep=[
('''        dict(nf=2, l=1.0, gate="vpc_bg", cell_name="pmos_bg_cascodes"), ("g", "vpc_bg")),''',
'''        dict(nf=2, l=1.0, gate="vpc_bg", cell_name="pmos_bg_cascodes"), ("g", "vpc_bg")),
    # owner's review (9 Dec): "vpc_bg in the (vertical) middle, layouts connected to ca/g and cb/vpg_bg mirror
    # symmetric under vertical flip", >= 2 vias: strap between the rows (pmos_rework.mid_strap_pair); replaces the above
    "pmos_bg_cascodes": (pmos_rework.bg_cascodes, dict(cell_name="pmos_bg_cascodes"), ("g", "vpc_bg")),'''),
('''        dict(cell_name="pmos_slot_misc"), ("ms1", "ks_bg")),''',
'''        dict(cell_name="pmos_slot_misc"), ("ms1", "ks_bg")),
    # owner's review (9 Dec): "stack horizontally long transistors vertically, gate abutment where possible", >= 2 vias,
    # "move small transistor out of the array": MS1 / MS1B + MS1A stacked (pmos_rework.long_stack), TGP out (l2 places
    # it); ports iref, ni, en_b_rb dropped. Replaces the entry above.
    "pmos_slot_misc": (pmos_rework.slot_misc, dict(cell_name="pmos_slot_misc"), ("ms1", "ks_bg")),'''),
]
for a,b in rep:
    assert a in s, a[:70]
    s=s.replace(a,b)
open(p,"w").write(s)
EOF
S=/var/tmp/claude-0/-home-user-gf180-cm-ip--single2diff2single/6c767d2c-fd10-5ef9-829d-92ba77bb78a8/scratchpad; timeout 900 python3 $S/rw_try.py $S/rw1 pmos_bg_cascodes pmos_slot_misc 2>&1 | tail -6
```

</details>

*[Check file tail (nothing appended) (in the cloud container; 6 lines of output).]*

<details><summary>command</summary>

```sh
wc -l /home/user/gf180_cm_ip__single2diff2single/.claude/worktrees/agent-a6b673efa3956976a/scripts/primitives/pmos_rework.py; tail -5 /home/user/gf180_cm_ip__single2diff2single/.claude/worktrees/agent-a6b673efa3956976a/scripts/primitives/pmos_rework.py
```

</details>

*[Read pmos_rework.py (in the cloud container; 14 lines of output).  
Edited pmos_rework.py (in the cloud container; 1 lines of output).  
Wrote rw_patch2.py (in the cloud container; 1 lines of output).]*

*[Patch PRIMITIVES for bg_cascodes and slot_misc (in the cloud container).]*

<details><summary>command</summary>

```sh
python3 /var/tmp/claude-0/-home-user-gf180-cm-ip--single2diff2single/6c767d2c-fd10-5ef9-829d-92ba77bb78a8/scratchpad/rw_patch2.py
```

</details>

*[Trial build BG cascodes and slot start-up cells (in the cloud container; 2 lines of output).]*

<details><summary>command</summary>

```sh
timeout 900 python3 /var/tmp/claude-0/-home-user-gf180-cm-ip--single2diff2single/6c767d2c-fd10-5ef9-829d-92ba77bb78a8/scratchpad/rw_try.py /var/tmp/claude-0/-home-user-gf180-cm-ip--single2diff2single/6c767d2c-fd10-5ef9-829d-92ba77bb78a8/scratchpad/rw1 pmos_bg_cascodes pmos_slot_misc
```

</details>

*[Render the BG cascodes (in the cloud container).]*

<details><summary>command</summary>

```sh
python3 scripts/primitives/render.py /var/tmp/claude-0/-home-user-gf180-cm-ip--single2diff2single/6c767d2c-fd10-5ef9-829d-92ba77bb78a8/scratchpad/rw1/pmos_bg_cascodes.gds /var/tmp/claude-0/-home-user-gf180-cm-ip--single2diff2single/6c767d2c-fd10-5ef9-829d-92ba77bb78a8/scratchpad/rw1/pmos_bg_cascodes.png 700
```

</details>

*[Render the west end of the slot stack (in the cloud container; 1 lines of output).]*

<details><summary>command</summary>

```sh
python3 scripts/primitives/render.py /var/tmp/claude-0/-home-user-gf180-cm-ip--single2diff2single/6c767d2c-fd10-5ef9-829d-92ba77bb78a8/scratchpad/rw1/pmos_slot_misc.gds /var/tmp/claude-0/-home-user-gf180-cm-ip--single2diff2single/6c767d2c-fd10-5ef9-829d-92ba77bb78a8/scratchpad/rw1/pmos_slot_misc_w.png 1600 --box=0,0,12,7.16
```

</details>

*[Read pmos_bg_cascodes.png (in the cloud container; image shown to the assistant).  
Read pmos_slot_misc_w.png (in the cloud container; image shown to the assistant).]*

Both DRC 0 / LVS match; the BG cascode halves are mirror images about the middle `vpc_bg` strap. Running the full checks (negative test, Magic, netgen) and latch-up on all six.

*[Full build and checks of the six cells (in the cloud container; 1 lines of output).]*

<details><summary>command</summary>

```sh
export USER=${USER:-root} && timeout 1800 python3 scripts/primitives/pmos_build.py pmos_s2d_loads pmos_d2s_loads pmos_s2d_load_cascodes pmos_d2s_load_cascodes pmos_bg_cascodes pmos_slot_misc 2>&1 | tail -8
```

</details>

Addressing the coordinator's owner correction: in `gate_lines` the line heads get vias and are joined by a vertical Metal2 line inside the ring (as `rot_mirror` does), not by a continuous strip.

*[Locate the gate join code (in the cloud container; 12 lines of output).]*

<details><summary>command</summary>

```sh
grep -n "MID_GAP = \|# gate contacts\|cols = \[x_gl\|g.box(\"m1\", xc - 0.19, ga, xc + 0.19, gb)\|# gate joins\|if gate_at == \"ends\":\|pin(gate_pin\|gate_pin=\"m1\"\|xcs\[0\] - 0.19, ga0" scripts/primitives/pmos_rework.py
```

</details>

*[Read pmos_rework.py (in the cloud container; 70 lines of output).  
Edited pmos_rework.py (in the cloud container; 1 lines of output).  
Edited pmos_rework.py (in the cloud container; 1 lines of output).]*

*[Widen middle gap, gate pin on Metal2; see first build result (in the cloud container; 11 lines of output).]*

<details><summary>command</summary>

```sh
sed -i 's/^MID_GAP = 0.90       # island gap around a gate contact column in the middle of a line/MID_GAP = 1.00       # island gap around a gate head in the middle of a line (its Metal2 line 0.31 from the buses)/; s/               port_order=None, gate_pin="m1"):/               port_order=None, gate_pin="m2"):/' scripts/primitives/pmos_rework.py && grep -n "^MID_GAP\|gate_pin=\"m2\"" scripts/primitives/pmos_rework.py; tail -8 /var/tmp/claude-0/-home-user-gf180-cm-ip--single2diff2single/6c767d2c-fd10-5ef9-829d-92ba77bb78a8/tasks/b7hpj6ts7.output
```

</details>

First full build (before the correction): all six DRC clean, LVS match, negative test fails. Rebuilding the four gate-line cells with Metal2-joined heads.

*[Rebuild gate-line cells with M2 head joins (in the cloud container; 4 lines of output).]*

<details><summary>command</summary>

```sh
export USER=${USER:-root} && timeout 1500 python3 scripts/primitives/pmos_build.py pmos_s2d_loads pmos_d2s_loads pmos_s2d_load_cascodes pmos_d2s_load_cascodes 2>&1 | tail -5
```

</details>

*[Magic DRC and netgen on the six cells (in the cloud container; 6 lines of output).]*

<details><summary>command</summary>

```sh
export USER=${USER:-root} && timeout 1500 python3 scripts/primitives/pmos_build.py --magic pmos_s2d_loads pmos_d2s_loads pmos_s2d_load_cascodes pmos_d2s_load_cascodes pmos_bg_cascodes pmos_slot_misc 2>&1 | tail -7
```

</details>

*[Sizes and latch-up per well (in the cloud container; 18 lines of output).]*

<details><summary>command</summary>

```sh
for c in pmos_s2d_loads pmos_d2s_loads pmos_s2d_load_cascodes pmos_d2s_load_cascodes pmos_bg_cascodes pmos_slot_misc; do echo "== $c $(python3 -c "import json;d=json.load(open('macros/l1_pmos_primitives/layout/$c.json'));print(d['size'])")"; python3 -I /var/tmp/claude-0/-home-user-gf180-cm-ip--single2diff2single/6c767d2c-fd10-5ef9-829d-92ba77bb78a8/scratchpad/lu2/lu_check_latest.py --per-well macros/l1_pmos_primitives/layout/$c.gds 2>&1 | grep -E "^\| n-well|Verdict"; done
```

</details>

All six pass Magic DRC 0 / netgen match, and latch-up is fine with single-row rings (LU.7 3.5–18.3 %). Checking the corrected renders.

*[Read pmos_d2s_load_cascodes.png (in the cloud container; image shown to the assistant).]*

Center heads now carry vias and are joined by a Metal2 line inside the ring. XOR of all other cells next.

*[XOR the other 27 cells (in the cloud container; 3 lines of output).]*

<details><summary>command</summary>

```sh
timeout 900 python3 /var/tmp/claude-0/-home-user-gf180-cm-ip--single2diff2single/6c767d2c-fd10-5ef9-829d-92ba77bb78a8/scratchpad/xor_all.py pmos_s2d_loads pmos_d2s_loads pmos_s2d_load_cascodes pmos_d2s_load_cascodes pmos_bg_cascodes pmos_slot_misc 2>&1 | tail -3
```

</details>

*[Collect pins, via counts, port orders (in the cloud container; 18 lines of output).]*

<details><summary>command</summary>

```sh
for c in pmos_s2d_loads pmos_d2s_loads pmos_s2d_load_cascodes pmos_d2s_load_cascodes pmos_bg_cascodes pmos_slot_misc; do python3 -c "
import json;d=json.load(open('macros/l1_pmos_primitives/layout/$c.json'))
print('$c', d['size'], ' '.join(f\"{p['name']}:{p['layer']}({p['x']},{p['y']})\" for p in d['pins']))
v=d.get('vias_per_stub') or d.get('vias_per_connection'); print('   vias', sorted(set(x[-1] for x in v)), len(v))
"; head -2 macros/l1_pmos_primitives/netlist/schematic/$c.cdl | tail -1; done
```

</details>

All other 27 cells XOR-identical. Writing the note, then committing source and note only.

*[Wrote REWORK_LOADS.md (in the cloud container; 1 lines of output).]*

*[Restore regenerated macro outputs (in the cloud container; 3 lines of output).]*

<details><summary>command</summary>

```sh
git checkout -- macros/ && git status --short
```

</details>

*[Commit source and note on worktree branch (in the cloud container; 2 lines of output).]*

<details><summary>command</summary>

```sh
git add scripts/primitives/pmos_build.py scripts/primitives/pmos_rework.py docs/migration/l1-pmos-arrays/REWORK_LOADS.md && git commit -q -F - <<'EOF'
Owner's review (9 Dec): loads, load cascodes, BG cascodes, slot start-up redrawn (pmos_rework.py)

Gate-line rules of the gate-line-mos-primitives skill (l1-nmos-arrays): islands on one poly line, 2-4 vias per
terminal, one bus per net, narrow strapped end dummies, pins on buses / pads (no Metal2 to an edge). Line heads
joined by vertical Metal2 inside the ring (owner via coordinator: not by poly alone).
- pmos_s2d_loads 45.12 x 15.50, pmos_d2s_loads 32.40 x 14.84: two gate lines, common centroid
- pmos_s2d_load_cascodes 39.12 x 9.98: one gate line; pmos_d2s_load_cascodes 39.18 x 13.10: vbpc in the
  vertical centre, PCR mirror of PCL
- pmos_bg_cascodes 6.94 x 17.42: vpc_bg strap in the middle, PAC / PBC mirror images
- pmos_slot_misc 65.58 x 7.16: long devices stacked, MS1B / MS1A on one gate; TGP out (ports en_b_rb, ni, iref
  dropped)
Each: KLayout DRC 0, LVS match, negative test fails, Magic DRC 0, netgen match, LU.7 >= 3.5 %. Other cells XOR 0.
Source and note only; macros/ outputs to be regenerated after merging. Not reviewed by the owner.

Co-Authored-By: Claude [model redacted] <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH8BuTYfMmpjvHrBBQD
EOF
git log --oneline -1; git branch --show-current
```

</details>

The six cells are reworked to your review and the coordinator's correction, and all checks pass. Nothing is pushed and the owner has not reviewed them yet.

**Branch and commit:** `worktree-agent-a6b673efa3956976a`, commit `2fa8f2f2`, based on `claude/l1-pmos-arrays` at 80ac4431. The worktree branch had started from an unrelated commit, so I reset it to 80ac4431 first.

**Files committed:**
- `scripts/primitives/pmos_rework.py` (new)
- `scripts/primitives/pmos_build.py`: six new table entries, placed after the old ones, which they override
- `docs/migration/l1-pmos-arrays/REWORK_LOADS.md`

The regenerated files under `macros/` are restored, not committed, so they need a rebuild after merging.

| cell | before → after (µm) | what changed |
| --- | --- | --- |
| `pmos_s2d_loads` | 42.83×24.12 → 45.12×15.50 | Two gate lines of 6 µm islands, common centroid (LP LN D D LN LP / LN LP D D LP LN). The lp/ln/dd buses share one channel. The vertical Metal2 wires are gone. |
| `pmos_d2s_loads` | 34.28×22.88 → 32.40×14.84 | Two gate lines, PL PR PR PL / PR PL PL PR. |
| `pmos_s2d_load_cascodes` | 14.19×15.62 → 39.12×9.98 | One gate line on `vbpc`, order LPC LNC DC DC LNC LPC. |
| `pmos_d2s_load_cascodes` | 20.34×20.62 → 39.18×13.10 | Two lines, each PCL, then the `vbpc` gate head, then PCR. `vbpc` runs down the vertical centre and PCR is the mirror image of PCL. |
| `pmos_bg_cascodes` | 6.94×18.20 → 6.94×17.42 | The `vpc_bg` strap sits in the middle; the PAC half (ca/g) and the PBC half (cb/vpg_bg) are mirror images. |
| `pmos_slot_misc` | 172.46×7.22 → 65.58×7.16 | MS1 (L 60) stacked under MS1B/MS1A, which share one L 50 gate. The small transistor TGP is moved out for the l2 agent to place. |

- **Checks, each cell:** KLayout DRC 0, KLayout LVS match, negative test fails, Magic DRC 0, netgen match.
- **Latch-up:** LU.4 at most 5.28 µm. LU.7 is 3.5 % for the s2d loads, 3.9 % for the d2s loads, and 4.7 to 18.3 % for the other four, all with single-row rings.
- **Other cells:** all 27 regenerate XOR-identical.
- **Coordinator's correction applied:** the gate heads of the lines are joined by vertical Metal2 inside the ring, with 4 vias on every head. No Metal2 runs over the ring to an edge.
- **Vias:** every island terminal and every gate head lands with 4 vias. The BG cascode sources get 2+2, the slot tabs 2, and the slot straps 4.
- **Dummies:** narrow 1 µm end dummies, tied to `vdd`, are new in the loads and load cascodes. If the sheets list their dummies, they need to be added there.

Open points:
- **Port change:** `pmos_slot_misc` loses the `en_b_rb`, `ni` and `iref` ports because TGP left the cell. All other cells keep their port names and order.
- **Shared ring sides dropped:** the 8 Dec shared ring sides on `pmos_s2d_loads` (W) and `pmos_s2d_load_cascodes` (E) don't fit the new structure. l2-input-pad never used them.
- **Cell shape:** the load cascode cells are now wider and flatter, which matches the widths of the loads they sit next to.
- **Possibly unused:** `pmos_slot_misc` is not in l2-slot's current list of placed cells.
- **Via pass:** the main tree's via-doubling pass was not in this worktree. These cells already land every terminal with 2 to 4 vias, so it should change little.
