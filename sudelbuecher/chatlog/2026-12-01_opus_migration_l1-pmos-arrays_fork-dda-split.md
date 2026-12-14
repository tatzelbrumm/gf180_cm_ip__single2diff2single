<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# Migration session l1-pmos-arrays, subagent (fork) dda-split, 9 Dec

Subagent (fork, own git worktree) `agent-a3fd25f1037524de3` of session `session_01XU3KH8BuTYfMmpjvHrBBQD`, Claude Code (cloud session). Model identifiers in the text are redacted.
Verbatim export of the displayed conversation: user messages, visible replies and `SendUserMessage` texts as written;
tool calls as `*[ ]*` summaries (actions and observable results only); shell commands verbatim in collapsed blocks, their output omitted.
The internal reasoning trace is not included.
Times are Europe/Berlin. Exported through the record stamped 2026-12-09 17:26; later turns are not in this file.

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

Your directive: You are a fork of l1-pmos-arrays, working in your own git worktree. Your job: the owner's review items on the UNIT ARRAYS (9 Dec). Owner, verbatim:
- "for matching, the degraded differential input pairs must be close together and match. the stacks combining input transistors and cascoded sources must be broken up into separate primitives."
- pmos_unit_array4_g53 / pmos_unit_array4 / pmos_unit_array6: "the large gap makes absolutely no sense. What are the unit arrays? They should probably be as close together as possible. more than just 1 via per connection where possible"
- pmos_unit_stack2 / pmos_unit_stack4: "get rid of the long vertical metal2 lines at the sides of the macro. more than just 1 via per connection where possible"
- d2s_units4: "what is this for?!?"
- general: "the pins do not have to be on top"; l2 agents move pins freely, so no long Metal2 pin lines to edges, a pin is a label on the bus/strap where the net already is (short landing pads with >= 2 vias are fine).
Also follow the gate-line-mos-primitives skill of l1-nmos-arrays (R1-R9; read it with `git show origin/claude/l1-nmos-arrays:.claude/skills/gate-line-mos-primitives/SKILL.md`): gate lines (gates by abutment), 2-4 vias per terminal (stubs as wide as a via row: 0.38/0.90/1.42/1.94 um for 1/2/3/4 vias, pitch 0.52), one bus per net per channel, narrow end dummies (1 um, D=S=vdd strapped), no duplicated routes.

Build (new generator file scripts/primitives/pmos_dda.py, plus entries in pmos_build.py PRIMITIVES; do not rewrite the existing unit_array / unit_stack code, keep those cells buildable but mark them RETIRED in comments):
1. Input-pair primitives, one per unit count actually used: N = 6, 4 and 2 units (input pad 6 units A1 A2 F1 F2 M1 M2, also delivered as 4 + 2; output pad 4 units XA XB XC1 XC2). Devices per unit i: Ma (gate u<i>_gp, drain u<i>_y, source = bulk = u<i>_sa) and Mb (u<i>_gn, u<i>_x, source = bulk = u<i>_sb), W 20 L 1 nf 2 (10 um fingers), each in its OWN n-well with its n+ ring on its source (degenerated pair: bulk = source). Place a unit's two tubs adjacent and the units in a compact common-centroid arrangement (pairs of units (u0,u1), (u2,u3), (u4,u5) cross-coupled), tubs at the minimum well spacing (NW.2b_MV 1.70 between different-potential wells). Cell names e.g. pmos_dda_pairs6 / pmos_dda_pairs4 / pmos_dda_pairs2 (choose and document). Ports u<i>_gp, _gn, _x, _y, _sa, _sb.
2. Tail-source primitives: tails Ta (drain u<i>_sa) and Tb (drain u<i>_sb), gate vbp, source = bulk = vdd, W 20 L 4 (fingers: keep 5 um fingers x 4 as the sheets' unit tails unless you document why not), all in ONE n-well on vdd with gate lines (poly by abutment), narrow end dummies, common-centroid order matching the pair cell, sources to the ring/bus, drains as buses with >= 2 vias. LU.7 >= 3 % (second contact row on the ring where needed; check with l2-slot's lu_check.py --per-well, copy in the scratchpad lu2/). Names e.g. pmos_dda_tails6/4/2. Ports u<i>_sa, u<i>_sb, vbp, vdd.
3. No resistor channel, no gap: the degeneration resistors are placed by the l2 agents.
4. Answer "what is d2s_units4 for" in the doc (it is l2-output-pad's 4-unit DDA input array of the output pad: units XA, XB, XC1, XC2, built here on their call with its 54 um resistor gap and two-row tail ring sides); it is replaced by pmos_dda_pairs4 + pmos_dda_tails4.
Per new cell: KLayout DRC 0, LVS match, negative test fails (python3 -I scripts/primitives/pmos_build.py <cell>), Magic DRC 0 + netgen match (--magic <cell>), LU per well, look at the render (R9: can a poly line be shared? any terminal on one via? any doubled route? any long metal?).
Git: commit ONLY source code (scripts/primitives/*.py) and a short markdown note docs/migration/l1-pmos-arrays/REWORK_DDA.md (what was built, sizes, ports, checks, LU, the d2s_units4 answer, open points) on your worktree's branch. Do NOT commit regenerated files under macros/ (restore them with git checkout before committing; I rebuild everything after merging). Do NOT push, do not message other sessions. Commit trailers as usual (Co-Authored-By / Claude-Session lines). Report at the end: branch name and commit, cells with size and ports, check results, anything unresolved. Keep pmos_build.py edits to the PRIMITIVES table entries for your cells (add them right after the d2s_units4 / unit entries) so merges stay simple; do not touch finalize, rot_mirror, or other cells.

**User:**

You've inherited the conversation context above from a parent agent working in /home/user/gf180_cm_ip__single2diff2single. You are operating in an isolated git worktree at /home/user/gf180_cm_ip__single2diff2single/.claude/worktrees/agent-a3fd25f1037524de3 — same repository, same relative file structure, separate working copy. Paths in the inherited context refer to the parent's working directory; translate them to your worktree root. Re-read files before editing if the parent may have modified them since they appear in the context. Your changes stay in this worktree and will not affect the parent's files.

**Assistant:**

Task: split the unit arrays into input-pair primitives (pmos_dda_pairsN) and tail-source primitives (pmos_dda_tailsN), N = 6/4/2, in a new scripts/primitives/pmos_dda.py.

*[Check worktree and read pmos_arrays header (in the cloud container; error).]*

<details><summary>command</summary>

```sh
git status -sb | head -3; git log --oneline -1; sed -n 1,48p scripts/primitives/pmos_arrays.py
```

</details>

*[Point worktree branch at the PMOS branch head (in the cloud container; 15 lines of output).]*

<details><summary>command</summary>

```sh
git status --short | head; git reset -q --hard 80ac4431 && git log --oneline -1 && ls scripts/primitives/
```

</details>

*[Read pmos_arrays header and function list (in the cloud container; 70 lines of output).]*

<details><summary>command</summary>

```sh
sed -n 1,47p scripts/primitives/pmos_arrays.py; grep -n "^def \|^    def " scripts/primitives/pmos_arrays.py scripts/primitives/pmos_draw.py
```

</details>

*[Read unit_stack, _tub, write_netlists, draw helpers (in the cloud container; 282 lines of output).]*

<details><summary>command</summary>

```sh
sed -n 257,470p scripts/primitives/pmos_arrays.py; sed -n 57,124p scripts/primitives/pmos_draw.py
```

</details>

*[Read tail_row generator (in the cloud container; 212 lines of output).]*

<details><summary>command</summary>

```sh
sed -n 343,556p scripts/primitives/pmos_slot.py
```

</details>

*[Wrote pmos_dda.py (in the cloud container; 1 lines of output).]*

*[Register DDA cells and build the 2-unit pair (in the cloud container; 2 lines of output).]*

<details><summary>command</summary>

```sh
python3 - <<'EOF'
p="scripts/primitives/pmos_build.py"
s=open(p).read()
a='''import pmos_arrays  # noqa: E402
'''
assert a in s
s=s.replace(a, a+"import pmos_dda  # noqa: E402\n",1)
old='''    # unit arrays with the resistor channel inside; tails L 4 in both pads (coordinator, 2026-12-01 17:12); no outer
    # substrate ring (the pad's guard structures and the integration's shared rings take its place)
'''
new='''    # RETIRED (owner review, 2026-12-09: "the stacks combining input transistors and cascoded sources must be broken
    # up into separate primitives", "the large gap makes absolutely no sense"): the unit arrays / stacks below
    # (pmos_unit_array6 / 4 / 4_g53, d2s_units4, pmos_unit_stack6 / 4 / 2) are replaced by pmos_dda_pairs<N> (input
    # pairs) + pmos_dda_tails<N> (tail sources), further down; kept buildable until the l2 sessions have moved.
    # unit arrays with the resistor channel inside; tails L 4 in both pads (coordinator, 2026-12-01 17:12); no outer
    # substrate ring (the pad's guard structures and the integration's shared rings take its place)
'''
assert old in s
s=s.replace(old,new,1)
anchor='''    "pmos_unit_stack2": (pmos_arrays.unit_stack, dict(n_units=2, cell_name="pmos_unit_stack2"), ("u1_x", "u1_y")),
'''
assert anchor in s
add='''    # owner review 2026-12-09: the DDA units split into input pairs and tail sources (pmos_dda.py). Pairs: one tub
    # per device (W 20 L 1, 2 x 10 um, own n-well, ring = source), 2 rows; per unit pair (u, v) a 2 x 2 quad with each
    # unit's a and b on a diagonal (nearest neighbours, per-unit common centroid). Tails: W 20 L 4 (4 x 5 um), one
    # n-well, 8-finger column stacks in the same quad pattern, gate lines into a west poly spine (Metal1 contact
    # strip), drains on Metal2 spines (4 vias per drain strip). Input pad 6 units (or 4 + 2), output pad 4 units.
    "pmos_dda_pairs6": (pmos_dda.dda_pairs, dict(n_units=6, cell_name="pmos_dda_pairs6"), ("u0_gp", "u0_gn")),
    "pmos_dda_pairs4": (pmos_dda.dda_pairs, dict(n_units=4, cell_name="pmos_dda_pairs4"), ("u0_gp", "u0_gn")),
    "pmos_dda_pairs2": (pmos_dda.dda_pairs, dict(n_units=2, cell_name="pmos_dda_pairs2"), ("u0_gp", "u0_gn")),
    "pmos_dda_tails6": (pmos_dda.dda_tails, dict(n_units=6, cell_name="pmos_dda_tails6"), ("u0_sa", "vbp")),
    "pmos_dda_tails4": (pmos_dda.dda_tails, dict(n_units=4, cell_name="pmos_dda_tails4"), ("u0_sa", "vbp")),
    "pmos_dda_tails2": (pmos_dda.dda_tails, dict(n_units=2, cell_name="pmos_dda_tails2"), ("u0_sa", "vbp")),
'''
s=s.replace(anchor, anchor+add,1)
open(p,"w").write(s)
EOF
export USER=${USER:-root}; timeout 1200 python3 scripts/primitives/pmos_build.py pmos_dda_pairs2 pmos_dda_tails2 2>&1 | tail -8
```

</details>

*[Show sizes, pins and via counts (in the cloud container; 6 lines of output).]*

<details><summary>command</summary>

```sh
for c in pmos_dda_pairs2 pmos_dda_tails2; do python3 -c "import json;d=json.load(open('macros/l1_pmos_primitives/layout/$c.json'));print('$c', d['size']); print([(p['name'],p['x'],p['y']) for p in d['pins']]); print(d.get('vias_per_pad') or d.get('vias_per_drain'))"; done
```

</details>

*[Read pmos_dda_pairs2.png (in the cloud container; image shown to the assistant).  
Read pmos_dda_tails2.png (in the cloud container; image shown to the assistant).]*

Both 2-unit cells pass KLayout DRC, LVS and the negative test, with 4 vias per pad/strip. Building the 4- and 6-unit cells, then latch-up.

*[Build 4/6-unit cells; latch-up per well (in the cloud container; 43 lines of output).]*

<details><summary>command</summary>

```sh
export USER=${USER:-root}; timeout 1800 python3 scripts/primitives/pmos_build.py pmos_dda_pairs4 pmos_dda_pairs6 pmos_dda_tails4 pmos_dda_tails6 2>&1 | tail -5; S=/var/tmp/claude-0/-home-user-gf180-cm-ip--single2diff2single/6c767d2c-fd10-5ef9-829d-92ba77bb78a8/scratchpad; for c in pmos_dda_pairs2 pmos_dda_pairs4 pmos_dda_pairs6 pmos_dda_tails2 pmos_dda_tails4 pmos_dda_tails6; do python3 -c "import json;d=json.load(open('macros/l1_pmos_primitives/layout/$c.json'));print('$c', d['size'])"; python3 -I $S/lu2/lu_check_latest.py --per-well macros/l1_pmos_primitives/layout/$c.gds 2>&1 | grep -E "^\| n-well|Verdict" | head -14; done
```

</details>

*[Rewrite dda_tails with a middle tap strip (in the cloud container; 10 lines of output).]*

<details><summary>command</summary>

```sh
python3 - <<'EOF'
p="scripts/primitives/pmos_dda.py"
s=open(p).read()
i0=s.index("def dda_tails(")
s=s[:i0]+'''def dda_tails(n_units=6, w=20.0, l=4.0, nf=4, w_dum=1.0, gap=0.40, gate="vbp", src="vdd", ring_rows=1,
              strip_rows=1, names=None, cell_name=None):
    """Tail current sources of n_units units in one n-well (see the module docstring). Each column holds two
    stacks of nf horizontal fingers (lower device, upper device); between the stacks an n+ tap strip runs through
    the array (west dummy to east ring side), and the two facing source strips reach it on one Metal1 plate
    (latch-up: LU.4 distance and the LU.7 tap-contact guideline; ring_rows / strip_rows contact rows)."""
    names = names or [f"u{i}" for i in range(n_units)]
    cell_name = cell_name or f"pmos_dda_tails{n_units}"
    ly = new_layout()
    top = ly.create_cell(cell_name)
    g = Geo(ly, top)
    wf = w / nf
    rg, ne, co, cp = R["ring_gap"], R["nw_enc_n"], R["co"], R["co_pitch"]
    rw = R["ring_w"] + (ring_rows - 1) * cp
    sw = R["ring_w"] + (strip_rows - 1) * cp
    lh = 2 * R["sd_end"] + nf * l + (nf - 1) * R["sd_mid"]           # one stack
    ncol = n_units                                                     # two devices per column
    xs = [round(k * (wf + gap), 3) for k in range(ncol)]
    xdl = round(-gap - w_dum, 3)
    xdr = round(xs[-1] + wf + gap, 3)
    xdr2 = round(xdr + w_dum, 3)
    cy_lo = 0.0
    ys1 = round(lh + rg, 3)                                           # tap strip
    ys2 = round(ys1 + sw, 3)
    cy_hi = round(ys2 + rg, 3)
    st = {}
    for key, cy in (("lo", cy_lo), ("hi", cy_hi)):
        st[key] = [fingers(g, x, cy, wf, l, nf, "p", "h", implant=False) for x in xs]
        st[key + "_d"] = [fingers(g, x, cy, w_dum, l, nf, "p", "h", implant=False) for x in (xdl, xdr)]
    lo0, hi0 = st["lo"][0], st["hi"][0]
    gates = lo0["gates"] + hi0["gates"]
    # gate: poly lines through all columns into a west spine with a full-length contact strip
    xsp2 = round(xdl - R["poly_comp"], 3)
    xsp1 = round(xsp2 - (co + 2 * 0.07), 3)
    bar2 = round(xdr2 + R["endcap"], 3)
    for (ga, gb) in gates:
        g.box("poly", xsp1, ga, bar2, gb)
    gy0, gy1 = gates[0][0], gates[-1][1]
    g.box("poly", xsp1, gy0, xsp2, gy1)
    xcc = round((xsp1 + xsp2) / 2 - co / 2, 3)
    for yy in positions(gy0, gy1, co, cp, 0.07):
        g.box("contact", xcc, yy, xcc + co, yy + co)
    gstrap = (round(xcc - 0.06, 3), gy0, round(xcc + co + 0.06, 3), gy1)
    g.box("m1", *gstrap)
    rx1 = round(xsp1 - rg, 3)
    rx2 = round(max(bar2 + R["poly_comp"], xdr2 + rg), 3)
    ry1, ry2 = round(cy_lo - rg, 3), round(cy_hi + lh + rg, 3)
    # sources: Metal1 bars from the west dummy to the east ring side; outer strips to the ring's bottom / top, the
    # strips facing the tap strip onto one plate with it
    for key in ("lo", "hi"):
        f0 = st[key][0]
        for i, (c, kind) in enumerate(zip(f0["sd_c"], f0["kind"])):
            if kind == "s":
                g.box("m1", xdl, c - 0.19, rx2, c + 0.19)
                if key == "lo" and i == 0:
                    g.box("m1", xdl, ry1, rx2, c)
                if key == "hi" and i == nf:
                    g.box("m1", xdl, c, rx2, ry2)
    y_pl1, y_pl2 = lo0["sd_c"][nf] - 0.19, hi0["sd_c"][0] + 0.19
    g.box("m1", xdl, y_pl1, rx2, y_pl2)
    # the tap strip: n+ COMP from the west dummy's edge (0.30 from the gate spine) into the east ring side
    g.box("comp", xdl, ys1, rx2, ys2)
    g.box("nplus", xdl - R["imp_enc"], ys1 - R["imp_enc"], rx2, ys2 + R["imp_enc"])
    offs = [(sw - co) / 2] if strip_rows == 1 else [R["co_enc"] + r * cp for r in range(strip_rows)]
    for o in offs:
        for xx in positions(xdl, rx2, co, cp, R["co_enc"]):
            g.box("contact", xx, ys1 + o, xx + co, ys1 + o + co)
    # end dummies: D = S = src, one Metal1 plate over the island (both stacks and the strip between)
    for x1 in (xdl, xdr):
        g.box("m1", x1, cy_lo, x1 + w_dum, cy_hi + lh)
    pins, devs, nvia = [], [], []

    def pin(lay, name, x, y):
        g.label(lay + "_label", name, x, y)
        pins.append(dict(name=name, layer=lay, x=round(x, 3), y=round(y, 3)))

    rows = grid(n_units)                         # [upper half, lower half]
    d_idx = [i for i in range(1, nf, 2)]
    for k in range(ncol):
        xm = round(xs[k] + wf / 2, 3)
        for half, key in ((0, "hi"), (1, "lo")):
            f = st[key][k]
            u, dev = rows[half][k]
            nm = names[u]
            dn = f"{nm}_sa" if dev == "a" else f"{nm}_sb"
            cnt = 0
            for i in d_idx:
                c = f["sd_c"][i]
                n_, _ = via_pad(g, xs[k], c - 0.19, xs[k] + wf, c + 0.19, nx=4, ny=1)
                cnt += n_
            y1, y2 = f["sd_c"][d_idx[0]], f["sd_c"][d_idx[-1]]
            g.box("m2", xm - 0.19, y1 - 0.19, xm + 0.19, y2 + 0.19)
            pin("m2", dn, xm, (y1 + y2) / 2)
            nvia.append(dict(dev=f"T{dev}_{nm}", d=cnt))
            devs.append((f"T{dev}_{nm}", dn, gate, src, src, w, l, nf))
    for i in range(2):
        devs.append((f"TD{i}", src, gate, src, src, w_dum * 2 * nf, l, 2 * nf))
    # p+ implant over both stacks, and over the spine where it crosses the strip's level
    g.box("pplus", rx1 + 0.20, ry1 + 0.20, rx2 - 0.20, ys1 - 0.20)
    g.box("pplus", rx1 + 0.20, ys2 + 0.20, rx2 - 0.20, ry2 - 0.20)
    g.box("pplus", rx1 + 0.20, ys1 - 0.20, xdl - 0.20, ys2 + 0.20)
    ring = tap_ring(g, rx1, ry1, rx2, ry2, "p", rows=ring_rows)
    pin("m1", gate, (gstrap[0] + gstrap[2]) / 2, (gy0 + gy1) / 2)
    pin("m1", src, (ring[0] + ring[2]) / 2, ring[1] + rw / 2)
    ports = []
    for i in range(n_units):
        ports += [f"{names[i]}_sa", f"{names[i]}_sb"]
    ports += [gate, src]
    bb = top.dbbox()
    info = dict(cell=cell_name, kind="dda_tails", n_units=n_units, grid=rows, quads=quad_order(n_units),
                params=dict(w=w, l=l, nf=nf, w_dum=w_dum, gap=gap, ring_rows=ring_rows, strip_rows=strip_rows),
                vias_per_drain=nvia,
                bbox=[round(bb.left, 3), round(bb.bottom, 3), round(bb.right, 3), round(bb.top, 3)],
                size=[round(bb.width(), 3), round(bb.height(), 3)], pins=pins, devices=devs,
                detail=[round(bb.left, 3), round(ys1 - 8.0, 3), round(min(bb.right, bb.left + 14.0), 3),
                        round(ys2 + 8.0, 3)])
    return ly, top, info, ports
'''
open(p,"w").write(s)
EOF
sed -i 's/drain strips carry 4 vias each to a Metal2 spine over the column centre (the drain.s pin). End dummies 1 um wide,/drain strips carry 4 vias each to a Metal2 spine over the column centre (the drain'"'"'s pin). An n+ tap strip runs between\nthe lower and upper stacks (the facing source strips on one Metal1 plate with it). End dummies 1 um wide,/' scripts/primitives/pmos_dda.py; sed -n '/`dda_tails`: one n-well/,/^"""/p' scripts/primitives/pmos_dda.py
```

</details>

*[Rebuild tails with tap strip; latch-up (in the cloud container; 9 lines of output).]*

<details><summary>command</summary>

```sh
python3 - <<'EOF'
p="scripts/primitives/pmos_dda.py"
s=open(p).read()
a='''`dda_tails`: one n-well (vdd) with one column per quad position, each column one COMP with 2 x nf horizontal
fingers (the lower device fingers 1..nf, the upper one nf+1..2nf, sharing the middle source strip). Every finger is'''
b='''`dda_tails`: one n-well (vdd) with one column per quad position, each column two COMP stacks of nf horizontal
fingers (the lower device and the upper one). Every finger is'''
assert a in s; s=s.replace(a,b); open(p,"w").write(s)
EOF
export USER=${USER:-root}; S=/var/tmp/claude-0/-home-user-gf180-cm-ip--single2diff2single/6c767d2c-fd10-5ef9-829d-92ba77bb78a8/scratchpad; timeout 1800 python3 scripts/primitives/pmos_build.py pmos_dda_tails2 pmos_dda_tails4 pmos_dda_tails6 2>&1 | tail -3; for c in pmos_dda_tails2 pmos_dda_tails4 pmos_dda_tails6; do python3 -c "import json;d=json.load(open('macros/l1_pmos_primitives/layout/$c.json'));print('$c', d['size'])"; python3 -I $S/lu2/lu_check_latest.py --per-well macros/l1_pmos_primitives/layout/$c.gds 2>&1 | grep -E "^\| n-well" ; done
```

</details>

*[Two-row rings for tails4/6; rebuild; latch-up (in the cloud container; 9 lines of output).]*

<details><summary>command</summary>

```sh
python3 - <<'EOF'
p="scripts/primitives/pmos_dda.py"
s=open(p).read()
a='''        for xx in positions(xdl, rx2, co, cp, R["co_enc"]):'''
b='''        for xx in positions(xdl, rx2 - 0.21, co, cp, R["co_enc"]):     # 0.35 um clear of the ring side's contacts'''
assert a in s; s=s.replace(a,b); open(p,"w").write(s)
p="scripts/primitives/pmos_build.py"
s=open(p).read()
for n in (4,6):
    a=f'''    "pmos_dda_tails{n}": (pmos_dda.dda_tails, dict(n_units={n}, cell_name="pmos_dda_tails{n}"), ("u0_sa", "vbp")),'''
    b=f'''    "pmos_dda_tails{n}": (pmos_dda.dda_tails, dict(n_units={n}, ring_rows=2, cell_name="pmos_dda_tails{n}"),
                        ("u0_sa", "vbp")),'''
    assert a in s; s=s.replace(a,b)
open(p,"w").write(s)
EOF
export USER=${USER:-root}; S=/var/tmp/claude-0/-home-user-gf180-cm-ip--single2diff2single/6c767d2c-fd10-5ef9-829d-92ba77bb78a8/scratchpad; timeout 1800 python3 scripts/primitives/pmos_build.py pmos_dda_tails2 pmos_dda_tails4 pmos_dda_tails6 2>&1 | tail -3; for c in pmos_dda_tails2 pmos_dda_tails4 pmos_dda_tails6; do python3 -c "import json;d=json.load(open('macros/l1_pmos_primitives/layout/$c.json'));print('$c', d['size'])"; python3 -I $S/lu2/lu_check_latest.py --per-well macros/l1_pmos_primitives/layout/$c.gds 2>&1 | grep -E "^\| n-well" ; done
```

</details>

*[Read pmos_dda_tails4.png (in the cloud container; image shown to the assistant).  
Read pmos_dda_tails4_detail.png (in the cloud container; image shown to the assistant).]*

*[Magic DRC and netgen on the six cells (in the cloud container; 6 lines of output).]*

<details><summary>command</summary>

```sh
export USER=${USER:-root}; timeout 1800 python3 scripts/primitives/pmos_build.py --magic pmos_dda_pairs2 pmos_dda_pairs4 pmos_dda_pairs6 pmos_dda_tails2 pmos_dda_tails4 pmos_dda_tails6 2>&1 | tail -7
```

</details>

All six cells: KLayout DRC 0, LVS match, negative test fails, Magic DRC 0, netgen match. Writing the note, then committing source only.

*[Collect grids and pins for the note (in the cloud container; 4 lines of output).]*

<details><summary>command</summary>

```sh
for c in pmos_dda_pairs4 pmos_dda_tails4; do python3 -c "
import json;d=json.load(open('macros/l1_pmos_primitives/layout/$c.json'))
print('$c', d['size'], d['grid'])
print(' '.join(f\"{p['name']}({p['x']},{p['y']})\" for p in d['pins']))"; done
```

</details>

*[Wrote REWORK_DDA.md (in the cloud container; 1 lines of output).]*

Applying the owner's correction to the tail cells: gate heads with vias on every head, joined by a vertical Metal2 line inside the ring; no poly spine.

*[Gate heads + inside-ring M2 line; rebuild tails (in the cloud container; 9 lines of output).]*

<details><summary>command</summary>

```sh
python3 - <<'EOF'
p="scripts/primitives/pmos_dda.py"
s=open(p).read()
old_start=s.index("    # gate: poly lines through all columns into a west spine with a full-length contact strip\n    xsp2")
old_end=s.index("    # sources: Metal1 bars from the west dummy to the east ring side; outer strips to the ring's bottom / top, the")
new='''    # gate: every poly line ends in a head at the west (contacts, Metal1, vias on every head); one vertical Metal2 line
    # joins the heads inside the guard ring (owner, 9 Dec: "the vertical metal2 connection within the guard ring
    # between two horizontal abutted gates is okay. DO NOT REPLACE WITH ONLY POLY.")
    hx1, hx2 = round(xdl - 0.64, 3), round(xdl - 0.24, 3)            # head Metal1, 0.24 from the dummy's plate
    bar1 = round(hx1 - 0.02, 3)
    bar2 = round(xdr2 + R["endcap"], 3)
    nvg = 0
    for (ga, gb) in gates:
        g.box("poly", bar1, ga, bar2, gb)
        g.box("m1", hx1, ga + 0.22, hx2, gb - 0.22)
        cx = snap((hx1 + hx2) / 2 - co / 2)
        for yy in positions(ga + 0.22, gb - 0.22, co, cp, 0.06):
            g.box("contact", cx, yy, cx + co, yy + co)
        nvg += g.vias(hx1, ga + 0.22, hx2, gb - 0.22, enc=0.07, enc_y=0.06, max_x=1, max_y=None)
    xg = round((hx1 + hx2) / 2, 3)
    gy0, gy1 = gates[0][0] + 0.22, gates[-1][1] - 0.22
    g.box("m2", xg - 0.19, gy0, xg + 0.19, gy1)
    rx1 = round(bar1 - rg, 3)
    rx2 = round(max(bar2 + R["poly_comp"], xdr2 + rg), 3)
    ry1, ry2 = round(cy_lo - rg, 3), round(cy_hi + lh + rg, 3)
'''
s=s[:old_start]+new+s[old_end:]
# tap strip now from the west ring side to the east ring side
rep=[
('''    g.box("m1", xdl, y_pl1, rx2, y_pl2)
    # the tap strip: n+ COMP from the west dummy's edge (0.30 from the gate spine) into the east ring side
    g.box("comp", xdl, ys1, rx2, ys2)
    g.box("nplus", xdl - R["imp_enc"], ys1 - R["imp_enc"], rx2, ys2 + R["imp_enc"])''',
'''    g.box("m1", rx1, y_pl1, rx2, y_pl2)
    # the tap strip: n+ COMP from the west ring side to the east ring side (between the gate heads of the two stacks)
    g.box("comp", rx1, ys1, rx2, ys2)
    g.box("nplus", rx1, ys1 - R["imp_enc"], rx2, ys2 + R["imp_enc"])'''),
('''        for xx in positions(xdl, rx2 - 0.21, co, cp, R["co_enc"]):     # 0.35 um clear of the ring side's contacts''',
'''        for xx in positions(rx1 + 0.21, rx2 - 0.21, co, cp, R["co_enc"]):   # 0.35 um clear of the ring sides' contacts'''),
('''    # p+ implant over both stacks, and over the spine where it crosses the strip's level
    g.box("pplus", rx1 + 0.20, ry1 + 0.20, rx2 - 0.20, ys1 - 0.20)
    g.box("pplus", rx1 + 0.20, ys2 + 0.20, rx2 - 0.20, ry2 - 0.20)
    g.box("pplus", rx1 + 0.20, ys1 - 0.20, xdl - 0.20, ys2 + 0.20)''',
'''    # p+ implant over both stacks
    g.box("pplus", rx1 + 0.20, ry1 + 0.20, rx2 - 0.20, ys1 - 0.20)
    g.box("pplus", rx1 + 0.20, ys2 + 0.20, rx2 - 0.20, ry2 - 0.20)'''),
('''    pin("m1", gate, (gstrap[0] + gstrap[2]) / 2, (gy0 + gy1) / 2)''',
'''    pin("m2", gate, xg, (gy0 + gy1) / 2)'''),
('''                vias_per_drain=nvia,''','''                vias_per_drain=nvia, gate_vias=nvg,'''),
]
for a,b in rep:
    assert a in s, a[:50]
    s=s.replace(a,b)
# docstring
a='''a poly line through all columns and both end dummies (gates connected by abutment); the lines end in one vertical
poly spine at the west side with a full-length contact strip (Metal1, the gate's pin; no Metal2 gate lines). The'''
b='''a poly line through all columns and both end dummies (gates connected by abutment); each line ends in a gate head
at the west side (contacts, Metal1, vias), and one vertical Metal2 line inside the guard ring joins the heads (owner,
9 Dec: "DO NOT REPLACE WITH ONLY POLY"); it carries the gate's pin, nothing runs on to a cell edge. The'''
assert a in s; s=s.replace(a,b)
open(p,"w").write(s)
EOF
grep -n "gstrap\|xsp" scripts/primitives/pmos_dda.py; export USER=${USER:-root}; S=/var/tmp/claude-0/-home-user-gf180-cm-ip--single2diff2single/6c767d2c-fd10-5ef9-829d-92ba77bb78a8/scratchpad; timeout 1800 python3 scripts/primitives/pmos_build.py pmos_dda_tails2 pmos_dda_tails4 pmos_dda_tails6 2>&1 | tail -3; for c in pmos_dda_tails2 pmos_dda_tails4 pmos_dda_tails6; do python3 -c "import json;d=json.load(open('macros/l1_pmos_primitives/layout/$c.json'));print('$c', d['size'], d['gate_vias'], [p for p in d['pins'] if p['name'] in ('vbp','vdd')])"; python3 -I $S/lu2/lu_check_latest.py --per-well macros/l1_pmos_primitives/layout/$c.gds 2>&1 | grep -E "^\| n-well" ; done
```

</details>

*[Magic DRC and netgen on the reworked tails (in the cloud container; 3 lines of output).]*

<details><summary>command</summary>

```sh
export USER=${USER:-root}; timeout 1800 python3 scripts/primitives/pmos_build.py --magic pmos_dda_tails2 pmos_dda_tails4 pmos_dda_tails6 2>&1 | tail -3
```

</details>

*[Read pmos_dda_tails4_detail.png (in the cloud container; image shown to the assistant).]*

Correct: heads with contacts and vias on each poly line, M2 line inside the ring crossing the tap strip, strip reaching both ring sides. Updating the note and committing source + note only.

*[Update note, drop outputs, commit source (in the cloud container; 5 lines of output).]*

<details><summary>command</summary>

```sh
python3 - <<'EOF'
p="docs/migration/l1-pmos-arrays/REWORK_DDA.md"
s=open(p).read()
a='''line through all columns and both end dummies (gates connected by abutment); the lines end in one vertical poly
spine on the west side with a full-length contact strip on Metal1 (the `vbp` pin; no Metal2 gate lines). Between the
two stacks an n+ tap strip runs through the array; the two source strips facing it are on one Metal1 plate with it'''
b='''line through all columns and both end dummies (gates connected by abutment); each line ends in a gate head on the
west side (contacts, Metal1, 7 vias per head), and one vertical Metal2 line inside the guard ring joins the 8 heads
(owner correction, 9 Dec, via the coordinator: "the vertical metal2 connection within the guard ring between two
horizontal abutted gates is okay. DO NOT REPLACE WITH ONLY POLY"; a first version joined them by a poly spine). That
line is the `vbp` pin; nothing runs on to a cell edge. Between the two stacks an n+ tap strip runs from the west to
the east ring side; the two source strips facing it are on one Metal1 plate with it'''
assert a in s; s=s.replace(a,b)
a='''`u3_sb` 23.03), lower at y 11.49 (`u1_sa`, `u0_sb`, `u3_sa`, `u2_sb`), `vbp (2.45, 21.29)` on Metal1, `vdd` on the
ring.'''
b='''`u3_sb` 23.03), lower at y 11.49 (`u1_sa`, `u0_sb`, `u3_sa`, `u2_sb`), `vbp (2.49, 21.29)` on the Metal2 gate line,
`vdd` on the ring (Metal1).'''
assert a in s; s=s.replace(a,b)
a='''renders looked at (R9: every gate line shared across the array, no terminal on one via, no doubled route, no pin
line).'''
b='''renders looked at (R9: every gate line shared across the array, no terminal on one via, no doubled route, no pin
line). Built with the finalize of the PMOS branch at 80ac4431, i.e. before the main tree's via-doubling post-pass;
the landing pads here are drawn for 4 vias already.'''
assert a in s; s=s.replace(a,b)
open(p,"w").write(s)
EOF
git checkout -q -- macros/ && git clean -fdq macros/l1_pmos_primitives && git status --short && git add scripts/primitives/pmos_dda.py scripts/primitives/pmos_build.py docs/migration/l1-pmos-arrays/REWORK_DDA.md && git commit -q -F - <<'EOF'
DDA units split into input pairs and tail sources (owner review, 9 Dec): pmos_dda_pairs6/4/2, pmos_dda_tails6/4/2

Owner: "the stacks combining input transistors and cascoded sources must be broken up into separate primitives",
"the large gap makes absolutely no sense", no long Metal2 pin lines, more than one via per connection.
- scripts/primitives/pmos_dda.py: dda_pairs (one tub per device, own n-well, ring = source; 2 rows; per unit pair a
  2 x 2 quad with each unit's a and b on a diagonal, per-unit common centroid; 4-via Metal2 landing pads per
  terminal, no routing) and dda_tails (one n-well, 8-finger columns in the same quad pattern, gate lines through all
  columns ending in heads joined by a Metal2 line inside the ring, n+ tap strip between the stacks, drain spines
  with 4 vias per drain strip, 1 um strapped end dummies).
- pmos_build.py: six entries; the unit arrays / stacks and d2s_units4 marked RETIRED (still buildable).
- docs/migration/l1-pmos-arrays/REWORK_DDA.md: sizes, ports, LU, checks, what d2s_units4 was.
Each cell: KLayout DRC 0, LVS match, negative test fails, Magic DRC 0, netgen match; LU.7 >= 3.1 %, LU.4 <= 9.53 um.
Regenerated macros/ files not committed (rebuilt after the merge).

Co-Authored-By: Claude [model redacted] <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH8BuTYfMmpjvHrBBQD
EOF
git log --oneline -1; git branch --show-current; git status --short | head
```

</details>

I split the unit arrays into six new cells (input pairs and tail sources for 6, 4 and 2 units), and all six pass every check. Committed as `73c91e60` on worktree branch `worktree-agent-a3fd25f1037524de3`, which I reset to `80ac4431` first because the worktree started from an unrelated commit. Not pushed, not owner-reviewed.

Committed files:
- `scripts/primitives/pmos_dda.py` (new)
- `scripts/primitives/pmos_build.py` (six new entries; the seven old unit cells, including `d2s_units4`, marked RETIRED but still buildable)
- `docs/migration/l1-pmos-arrays/REWORK_DDA.md`

**Pair cells:** one 2-finger tub per input device, in two rows, with no gap or resistor channel. For each pair of units (u, v) a 2×2 block puts each unit's a and b devices on a diagonal: they are nearest neighbours and share a centroid, so a linear gradient cancels for every unit, not just per pair. The devices share no nets, so there is no internal routing. Each terminal has a Metal2 landing pad with 4 vias, labelled with its net, and no pin lines.

**Tail cells:** one n-well with gates connected by abutment across all columns, in the same column order as the pair cells, so a unit's tails sit under its input devices. Each gate line ends in a head with 7 vias, and the heads are joined by a vertical Metal2 line inside the guard ring. I had first joined them with a poly strip; the owner's correction via the coordinator rejected that and I changed it. An n+ tap strip runs between the two finger stacks. Each drain has 8 vias onto a Metal2 line over its column.

| cell | size (µm) | ports | latch-up |
| --- | --- | --- | --- |
| pmos_dda_pairs6 | 41.64 × 28.52 | per unit i: u<i>_gp, _gn, _x, _y, _sa, _sb | every tub LU.4 1.84 µm, LU.7 15.5 % |
| pmos_dda_pairs4 | 27.76 × 28.52 | same | same |
| pmos_dda_pairs2 | 13.88 × 28.52 | same | same |
| pmos_dda_tails6 | 40.12 × 42.58 | u<i>_sa, u<i>_sb, then vbp, vdd | 2-row ring: LU.4 9.53 µm, LU.7 3.2 % |
| pmos_dda_tails4 | 29.32 × 42.58 | same | 2-row ring: LU.4 9.53 µm, LU.7 3.9 % |
| pmos_dda_tails2 | 17.52 × 41.58 | same | LU.4 7.32 µm, LU.7 3.1 % |

**Area:** pairs plus tails take 2896 / 2040 / 1124 µm² for 6 / 4 / 2 units, against 3450 / 2498 / 1546 for the old stacks and 5899 / 4271 for the old arrays with the channel.

**Checks:** each of the six has KLayout DRC 0, LVS match, a negative test that fails as it should, Magic DRC 0 and netgen match, and I looked at each render. Without the tap strip and with one-row rings, the tail wells measured 1.4–2.6 % LU.7, and the 6-unit tail cell had LU.4 18.1 µm (over 15).

**What `d2s_units4` was:** l2-output-pad's 4-unit input array for the output pad (units XA, XB, XC1, XC2), built here at their request with a 54 µm resistor channel. `pmos_dda_pairs4` + `pmos_dda_tails4` replace it.

Regenerated files under `macros/` are not committed, as asked; these cells were built and checked with the branch's old finalize, before your via-doubling pass, though the pads are already drawn for 4 vias.

Open points:
- The tail cells (about 42 µm tall) are much taller than the pair cells (28.5 µm). A flatter variant is possible if the l2 floorplan needs it.
- Splitting each input device into single-finger tubs would match each unit even more tightly. It would cost about 60 % more area and six internal nets per unit, so I didn't build it.
- The degeneration resistors are now placed and connected to sa/sb by the l2 sessions.
