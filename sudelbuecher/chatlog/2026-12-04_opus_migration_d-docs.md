<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->
# Migration session d-docs: documentation of slot 16 as delivered

Session `session_01XU3KH9R2HKMeLLXTpMAPqo`, Claude (configured model `(not named)`; the serving model may differ).
Verbatim export of the displayed conversation: user messages, visible replies and `SendUserMessage` texts as written;
tool calls as `*[ ]*` summaries (actions and observable results only); shell commands verbatim in collapsed blocks, their output omitted.
The internal reasoning trace is not included.
Times are Europe/Berlin. Exported through the record stamped 2026-12-04 16:50; later turns are not in this file.

## Turn 1 — 16:06

**User:**

You are the session `d-docs` of the gf180mcuD migration of tatzelbrumm/gf180_cm_ip__single2diff2single.

Read docs/launch/COMMON_RULES.md, then your task file docs/launch/D_docs_TASK.md (branch `migration`, commit df39d279 or later), then CLAUDE.md. Then work your task.

Create branch `claude/d-docs` from `migration` and push only there.

Your coordinator is session session_01XU3KH9U1NEWfhiGHCwXezN. Report to it with send_message:
- each product (commit, contents, open points);
- any disagreement between sources;
- anything that blocks you.

The data sheet comes first; the owner wants to see it early.

**Assistant:**

*[Fetch migration branch and read task files (in the cloud container; 302 lines of output).]*

<details><summary>command</summary>

```sh
git fetch origin migration 2>&1 | tail -2; git log --oneline -1 origin/migration; git show origin/migration:docs/launch/COMMON_RULES.md; echo =====; git show origin/migration:docs/launch/D_docs_TASK.md
```

</details>

*[Create branch and list docs (in the cloud container; 73 lines of output).]*

<details><summary>command</summary>

```sh
git status | head -3 && git checkout -b claude/d-docs origin/migration 2>&1 | tail -1 && ls docs docs/migration docs/migration/coordinator macros handoff/gf180_cm_slot16 && wc -l docs/SPEC.md docs/OPERATING_LIMITS.md docs/migration/coordinator/*.md
```

</details>

*[Show STATUS.md headings (in the cloud container; 17 lines of output).]*

<details><summary>command</summary>

```sh
git log --oneline -1 && grep -n "^#" docs/migration/coordinator/STATUS.md | head -60
```

</details>

*[Read latest STATUS section and limit changes (in the cloud container; 73 lines of output).]*

<details><summary>command</summary>

```sh
sed -n 437,481p docs/migration/coordinator/STATUS.md; cat docs/migration/coordinator/LIMIT_CHANGES.md
```

</details>

*[Install weasyprint and clone slot7 docs (in the cloud container; 67 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/claude-0/s/276464741172/scratchpad && (pip install --break-system-packages weasyprint docopt-ng > pip.log 2>&1; echo pip=$? >> pip.log) & 
cd /var/tmp/claude-0/s/276464741172/scratchpad && git clone -q --branch chipalooza2-documentation https://github.com/tatzelbrumm/sg13cmos5l_cm_slot7 slot7 2>&1 | tail -2; ls slot7/docs/chipalooza2_as_taped_out slot7/docs/chipalooza2_as_taped_out/*; pandoc --version | head -1; wait; tail -2 pip.log; date -u
```

</details>

Setting up: branch `claude/d-docs` created, WeasyPrint installed, slot 7 model cloned. Now reading the model and the sources to write the data sheet first.

*[Read slot7 book builder (in the cloud container; 566 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/claude-0/s/276464741172/scratchpad/slot7/docs/chipalooza2_as_taped_out && cat book/build_book.py; wc -l DIGEST.md README.md datasheets/tools/*;
```

</details>

*[Read slot7 DIGEST (in the cloud container; 269 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/claude-0/s/276464741172/scratchpad/slot7/docs/chipalooza2_as_taped_out && cat DIGEST.md
```

</details>

*[Read SPEC.md (in the cloud container).]*

<details><summary>command</summary>

```sh
cat docs/SPEC.md
```

</details>

*[Read operating limits and handoff README (in the cloud container; 291 lines of output).]*

<details><summary>command</summary>

```sh
cat docs/OPERATING_LIMITS.md; cat handoff/gf180_cm_slot16/README.md
```

</details>

*[List migration docs and acceptance headings (in the cloud container; 150 lines of output).]*

<details><summary>command</summary>

```sh
ls docs/migration/* | head -120; grep -n "^## " docs/migration/coordinator/ACCEPTANCE.md | tail -40
```

</details>

*[Size of summaries and slot verification listing (in the cloud container; 84 lines of output).]*

<details><summary>command</summary>

```sh
wc -l docs/migration/*/SUMMARY.md docs/migration/l2-input-pad/SPLIT_DECK.md docs/migration/g1-test-decks/*.md; ls docs/migration/g2-slot/results macros/slot_16/verification macros/slot_16/verification/* | head -60
```

</details>

*[Called Agent.  
Called Agent.  
Called Agent (6 lines of output).]*

Three background readers are collecting the input-pad, output-pad and slot numbers with their source files. Meanwhile I'm finding the PDK documentation for the absolute maximum ratings.

*[Look for PDK documentation locally (in the cloud container; 15 lines of output).]*

<details><summary>command</summary>

```sh
ls /foss/pdks/gf180mcuD/ 2>&1; ls /foss/pdks/gf180mcuD/libs.ref /foss/pdks/gf180mcuD/libs.tech 2>&1 | head; find /foss/pdks -maxdepth 4 -iname "*doc*" 2>/dev/null | head; grep -rn -i "gf180\|pdk\|docs" docs/GF180_PROCESS_OPTIONS.md | head -30
```

</details>

*[Check PDK sources and repo references to PDK docs (in the cloud container; 24 lines of output).]*

<details><summary>command</summary>

```sh
cat /foss/pdks/gf180mcuD/SOURCES; ls /foss/pdks/gf180mcuD/libs.ref/gf180mcu_fd_pr /foss/pdks/gf180mcuD/libs.ref/gf180mcu_fd_io; grep -rln -i "readthedocs\|design manual\|DM-000\|absolute max" docs macros --include=*.md | head
```

</details>

*[Grep for PDK doc citations (in the cloud container; 30 lines of output).]*

<details><summary>command</summary>

```sh
grep -rn -i "readthedocs\|design manual\|absolute max\|operating voltage\|breakdown" docs/PAD_STRUCTURES.md docs/migration/g1-devices/SUMMARY.md docs/migration/g1-pad-devices/*.md docs/GF180_PROCESS_OPTIONS.md docs/migration/l1-pmos-arrays/SUMMARY.md | head -30
```

</details>

*[Read g1-devices PDK citations section (in the cloud container; 41 lines of output).]*

<details><summary>command</summary>

```sh
sed -n 85,125p docs/migration/g1-devices/SUMMARY.md
```

</details>

*[Sparse-clone GF180 PDK docs (in the cloud container; 79 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/claude-0/s/276464741172/scratchpad && git clone -q --depth 1 --filter=blob:none --sparse https://github.com/google/gf180mcu-pdk gfpdk 2>&1|tail -2; cd gfpdk && git sparse-checkout set docs/physical_verification/design_manual docs/analog/spice/elec_specs/tables_clear 2>&1|tail -1; git log -1 --format='%H %cd'; ls docs/physical_verification/design_manual | head -50; ls docs/analog/spice/elec_specs/tables_clear | head -40
```

</details>

*[Read design manual sections for ratings (in the cloud container; 118 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/claude-0/s/276464741172/scratchpad/gfpdk/docs && head -30 physical_verification/design_manual/Design_Manual.rst; grep -n -i "revision\|rev\b\|version" physical_verification/design_manual/drm_01.rst | head; cat physical_verification/design_manual/drm_14_1.rst | head -120; cat analog/spice/elec_specs/tables_clear/5_General_Specification4.csv analog/spice/elec_specs/tables_clear/5_General_Specification5.csv; head -40 analog/spice/elec_specs/tables_clear/2_Medium_Voltage_Devices6v.csv
```

</details>

PDK ratings verified in the foundry design manual (section 14.1) and spec tables. Checking the manual's revision line, then drafting the data sheet.

*[Check manual revision info (in the cloud container; 26 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/claude-0/s/276464741172/scratchpad/gfpdk/docs && head -40 physical_verification/design_manual/drm_01.rst; git sparse-checkout add docs/analog/spice/elec_specs 2>/dev/null; ls analog/spice/elec_specs | head; grep -rn -i "rev" analog/spice/elec_specs/*.rst 2>/dev/null | head -5; cat analog/spice/elec_specs/tables_clear/9_Appendix.csv | head
```

</details>

*[Read electrical spec revision appendix (in the cloud container; 38 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/claude-0/s/276464741172/scratchpad/gfpdk/docs && cat analog/spice/elec_specs/tables_clear/9_Appendix.csv | tail -8; head -20 analog/spice/elec_specs/elec_specs.rst; grep -n -i "General Spec\|^5\|Medium Voltage" analog/spice/elec_specs/elec_specs*.rst | head
```

</details>

*[Look at slot7 signal flow script (in the cloud container; 64 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/claude-0/s/276464741172/scratchpad/slot7/docs/chipalooza2_as_taped_out && wc -l pix/make_signal_flow.py && sed -n 1,60p pix/make_signal_flow.py; python3 -c "import matplotlib; print(matplotlib.__version__)"; which klayout
```

</details>

*[Create docs folder, copy builder (in the cloud container; 23 lines of output).]*

<details><summary>command</summary>

```sh
mkdir -p docs/chipalooza3_as_delivered/{book,pdf,datasheets,pix} && cp /var/tmp/claude-0/s/276464741172/scratchpad/slot7/docs/chipalooza2_as_taped_out/book/build_book.py docs/chipalooza3_as_delivered/book/build_book.py && head -5 LICENSE; ls; git log --format='%an' -5 | sort | uniq -c
```

</details>

*[Commit unchanged copy of builder (in the cloud container; 1 lines of output).]*

<details><summary>command</summary>

```sh
git add docs/chipalooza3_as_delivered/book/build_book.py && git commit -q -m "d-docs: copy build_book.py unchanged from sg13cmos5l_cm_slot7 (chipalooza2-documentation)

Source: tatzelbrumm/sg13cmos5l_cm_slot7, branch chipalooza2-documentation,
docs/chipalooza2_as_taped_out/book/build_book.py. Changes follow in the next commit.

Co-Authored-By: Claude <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH9R2HKMeLLXTpMAPqo" && git log --oneline -1
```

</details>

*[Amend commit without model name and push (in the cloud container; 3 lines of output).]*

<details><summary>command</summary>

```sh
git commit -q --amend -m "d-docs: copy build_book.py unchanged from sg13cmos5l_cm_slot7 (chipalooza2-documentation)

Source: tatzelbrumm/sg13cmos5l_cm_slot7, branch chipalooza2-documentation,
docs/chipalooza2_as_taped_out/book/build_book.py. Changes follow in the next commit.

Co-Authored-By: Claude <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH9R2HKMeLLXTpMAPqo" && git push -q -u origin claude/d-docs 2>&1 | tail -2; git log --oneline -1
```

</details>

Pushed the branch start. Now adapting the build script to slot 16 (one script, data sheet and data book from one commit).

*[Adapt build script to slot 16 (in the cloud container; 3 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/docs/chipalooza3_as_delivered/book && python3 - <<'EOF'
import re
p='build_book.py'; s=open(p).read()
s=s.replace('''"""Build the slot 7 data book and the two-page digest as PDF from the Markdown documentation.

    python3 docs/chipalooza2_as_taped_out/book/build_book.py [--sha <commit>] [--check-only]
''','''"""Build the slot 16 data book and the data sheet (digest) as PDF from the Markdown documentation of one commit.

    python3 docs/chipalooza3_as_delivered/book/build_book.py [--sha <commit>] [--check-only] [--digest-only]

Writes exactly two files: docs/chipalooza3_as_delivered/pdf/slot16_databook.pdf (data book) and
docs/chipalooza3_as_delivered/pdf/slot16_datasheet.pdf (data sheet, from DIGEST.md), plus the report
book/build_report.txt and the intermediate HTML in book/_build/ (not committed).
''')
s=s.replace("DOCS = 'docs/chipalooza2_as_taped_out'","DOCS = 'docs/chipalooza3_as_delivered'")
s=s.replace("REPO_URL = 'https://github.com/tatzelbrumm/sg13cmos5l_cm_slot7'","REPO_URL = 'https://github.com/tatzelbrumm/gf180_cm_ip__single2diff2single'")
s=s.replace("BRANCH = 'chipalooza2-documentation'","BRANCH = 'claude/d-docs'")
# BOOK list
a=s.index('# (part title'); b=s.index("SUMMARY_SRC")
s=s[:a]+'''# (part title, [(file, gallery spec or None, include h2 in TOC)])
# gallery spec: (image glob roots relative to ROOT, caption source files)
def _have(f):
    return os.path.exists(os.path.join(ROOT, f.split('#')[0]))


BOOK = [(t, [x for x in items if _have(x[0])]) for t, items in [
    ('Part I — Description', [
        (f'{DOCS}/README.md#body', None, True),
        (f'{DOCS}/HOW_IT_WORKS.md', None, True),
    ]),
    ('Part II — Data sheets', [
        (f'{DOCS}/datasheets/README.md', None, False),
        (f'{DOCS}/datasheets/gf180mcu_IOPadSingle2Diff.md', None, True),
        (f'{DOCS}/datasheets/gf180mcu_IOPadDiff2Single.md', None, True),
        (f'{DOCS}/datasheets/pad_ref_rb.md', None, True),
        (f'{DOCS}/datasheets/enable_control.md', None, True),
        (f'{DOCS}/datasheets/slot_16_system.md', None, True),
    ]),
    ('Part III — Achieved against the limits, and test plan', [
        (f'{DOCS}/ACHIEVED_VS_LIMITS.md', None, True),
        (f'{DOCS}/TEST_PLAN.md', None, True),
    ]),
    ('Appendix A — Specification and operating limits (sources)', [
        ('docs/SPEC.md', None, False),
        ('docs/OPERATING_LIMITS.md', None, False),
        ('docs/migration/coordinator/LIMIT_CHANGES.md', None, False),
    ]),
    ('Appendix B — Delivery package', [
        ('handoff/gf180_cm_slot16/README.md', None, False),
    ]),
    ('Appendix C — Figures', [
        (f'{DOCS}/pix/README.md', ([f'{DOCS}/pix'], [f'{DOCS}/pix/README.md']), False),
    ]),
]]
'''+s[b:]
s=s.replace("SPLIT_HEADING = '1. Which version was taped out'","SPLIT_HEADING = '1. What is delivered'")
s=s.replace('"Slot 7 data book"','"Slot 16 data book"')
s=s.replace('Chipalooza #2 (IHP SG13CMOS5L), slot 7 — documentation @ SHORTSHA','Chipalooza #3 (GF180MCU gf180mcuD), slot 16 — documentation @ SHORTSHA — no silicon; simulation and checks only')
s=re.sub(r"/\* manual page breaks.*?\n(.*?\n){3}.*?break-before: page; }\n","",s,count=1)
s=s.replace("title = 'Slot 7 as taped out: description (§1 – §8)'","title = 'Slot 16 as delivered: description'")
s=s.replace("<title>Slot 7 data book</title>","<title>Slot 16 data book</title>")
s=s.replace('Summary: slot 7 at a glance','Summary: slot 16 at a glance')
s=s.replace("'slot7_databook.html'","'slot16_databook.html'").replace("'slot7_databook.pdf'","'slot16_databook.pdf'")
s=s.replace("'slot7_digest.pdf'","'slot16_datasheet.pdf'").replace("<title>Slot 7 in two pages</title>","<title>Slot 16 data sheet</title>")
s=s.replace('''    # the digest is a data sheet of the circuit: no die art, no history of the art
    md = open(os.path.join(ROOT, DIGEST_SRC), encoding='utf-8').read()
    if re.search(r'tughra|art/|calligraph|latent', md, re.I):
        sys.exit(f'{DIGEST_SRC} mentions the die art; the digest covers the circuit only')
''','')
# PART_INTRO and COVER
a=s.index('PART_INTRO = {'); b=s.index("DIGEST_SRC = ")
s=s[:a]+'''PART_INTRO = {
    'Part I — Description':
        '<p>What slot 16 is, what is delivered, how the circuits work and how they are controlled.</p>',
    'Part II — Data sheets':
        '<p>One data sheet per pad, for the replica bias, the enable control and the whole slot. Every value is a '
        'simulation or a check; no silicon exists. Each row names its source file.</p>',
    'Part III — Achieved against the limits, and test plan':
        '<p>Each limit of <code>docs/SPEC.md</code> against the result: pass, known deviation or not checked. Then the '
        'bring-up and measurement plan for silicon.</p>',
    'Appendix A — Specification and operating limits (sources)':
        '<p>The specification, the operating limits for the harness owner and the record of limit changes, reprinted '
        'from the design repository at the commit of this book. Where they disagree with Parts I to III, the '
        'disagreement is listed in Part III.</p>',
    'Appendix B — Delivery package':
        '<p>The README of the package that is delivered to <code>tatzelbrumm/gf180_cm_slot16</code>: files, provenance, '
        'checks.</p>',
    'Appendix C — Figures': '<p>Figures made by the scripts committed beside them.</p>',
}

COVER = \'\'\'<section class="cover">
<h1>Slot 16: single-ended to differential and differential to single-ended analog pads with a replica bias</h1>
<p class="sub">Data book — Chipalooza #3 (GlobalFoundries GF180MCU, PDK variant gf180mcuD), slot 16, as delivered on 2026-12-04</p>
<table>
<tr><td>Designer</td><td>Christoph Maier</td></tr>
<tr><td>Delivered design</td><td><code>tatzelbrumm/gf180_cm_slot16</code>: <code>final/gds/slot_16.gds</code> (top cell <code>slot_16</code>) and <code>pads/</code></td></tr>
<tr><td>Design repository</td><td><a href="{repo}">{repo}</a></td></tr>
<tr><td>This documentation</td><td>branch <code>claude/d-docs</code>, commit <a href="{repo}/tree/{sha}"><code>{short}</code></a></td></tr>
<tr><td>Built</td><td>{date}, from the Markdown files of that commit (<code>docs/chipalooza3_as_delivered/book/build_book.py</code>)</td></tr>
<tr><td>License</td><td>repository <code>LICENSE</code>: Solderpad Hardware License 2.1</td></tr>
</table>
<p class="note"><b>No silicon exists.</b> Every number in this book is a simulation (ngspice, gf180mcuD models
<code>sm141064.ngspice</code>) or a layout check, on the schematic or the extracted layout as stated per row. The design
was made with AI assistance (Part I, section 8). Known deviations from the specification and the checks that were not
run are listed in the summary and in Part III; they are not repeated in softer words elsewhere.</p>
<p style="margin-top:14pt;font-size:8.5pt">The contents list and every cross-reference are clickable. Links into files
that are not reprinted here (scripts, CSV files, netlists) open the file on GitHub at the commit above.</p>
</section>\'\'\'


'''+s[b:]
s=s.replace("dirty = sh('git', 'status', '--porcelain', '--', 'docs', 'verification', 'signoff', 'README.md')","dirty = sh('git', 'status', '--porcelain', '--', 'docs', 'handoff', 'macros')")
open(p,'w').write(s)
EOF
grep -n "chapter h2\|manual page\|tughra\|slot7\|slot 7\|Slot 7" build_book.py
```

</details>

*[Remove slot7 page-break rules (in the cloud container; 13 lines of output).]*

<details><summary>command</summary>

```sh
sed -i '285,288d' build_book.py && sed -n 280,290p build_book.py && grep -n "summary h2\[id" build_book.py
```

</details>

*[Check package files and KLayout availability (in the cloud container; 18 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single && ls handoff/gf180_cm_slot16/final/gds handoff/gf180_cm_slot16/pads/*; klayout -v; python3 -c "import klayout.db, klayout.lay; print('pyklayout ok')" 2>&1; ls /foss/pdks/gf180mcuD/libs.tech/klayout/ 2>&1 | head; find /foss/pdks/gf180mcuD/libs.tech/klayout -name "*.lyp" | head -3
```

</details>

*[Wrote make_layout_png.py (in the cloud container; 1 lines of output).]*

*[Render layout PNGs (in the cloud container; 9 lines of output).]*

<details><summary>command</summary>

```sh
timeout 300 python3 docs/chipalooza3_as_delivered/pix/make_layout_png.py 2>&1 | tail -5; ls -la docs/chipalooza3_as_delivered/pix/layout/
```

</details>

*[Read slot_16.png (in the cloud container; image shown to the assistant).]*

*[List layers and areas in slot_16 (in the cloud container; 33 lines of output).]*

<details><summary>command</summary>

```sh
python3 - <<'EOF'
import klayout.db as db
l=db.Layout(); l.read('handoff/gf180_cm_slot16/final/gds/slot_16.gds'); t=l.cell('slot_16')
for li in l.layer_indexes():
    r=db.Region(t.begin_shapes_rec(li)); 
    if r.is_empty(): continue
    print(l.get_info(li), round(r.area()/1e6,0), r.bbox())
EOF
```

</details>

Making the layout renders legible (hiding marker layers that cover the whole slot), then the data sheet text.

*[Rerender with layer whitelist (in the cloud container; 3 lines of output).]*

<details><summary>command</summary>

```sh
python3 - <<'EOF'
p='docs/chipalooza3_as_delivered/pix/make_layout_png.py'; s=open(p).read()
s=s.replace("""JOBS = [""","""# drawn layers shown (layer/datatype): Nwell, COMP, Poly2, Metal1, Metal2, Metal3, Metal4, Metal5; marker and
# boundary layers that cover whole cells are hidden so that the devices and the wiring stay visible
SHOW = {(21, 0), (22, 0), (30, 0), (34, 0), (36, 0), (42, 0), (46, 0), (81, 0)}

JOBS = [""")
s=s.replace("""    cv = view.cellview(0)""","""    it = view.begin_layers()
    while not it.at_end():
        lp = it.current()
        lp.visible = (lp.source_layer, lp.source_datatype) in SHOW
        it.next()
    cv = view.cellview(0)""")
open(p,'w').write(s)
EOF
timeout 300 python3 docs/chipalooza3_as_delivered/pix/make_layout_png.py | tail -3
```

</details>

*[Read slot_16.png (in the cloud container; image shown to the assistant).]*

*[Check layer names in lyp (in the cloud container; 1 lines of output).]*

<details><summary>command</summary>

```sh
grep -B3 -A1 "<source>81/0\|<source>46/0\|<source>53/0" /foss/pdks/gf180mcuD/libs.tech/klayout/tech/gf180mcu.lyp | grep -i "name\|source"
```

</details>

*[Find layer 81 name (in the cloud container; 3 lines of output).]*

<details><summary>command</summary>

```sh
grep -n "81/0\|46/0\|53/0" /foss/pdks/gf180mcuD/libs.tech/klayout/tech/gf180mcu.lyp | head; grep -n -A12 "<source>.*81/0" /foss/pdks/gf180mcuD/libs.tech/klayout/tech/gf180mcu.lyp | grep name
```

</details>

*[Read slot interface doc (in the cloud container; 81 lines of output).]*

<details><summary>command</summary>

```sh
wc -l docs/migration/g2-slot/INTERFACE.md && sed -n 1,80p docs/migration/g2-slot/INTERFACE.md
```

</details>

Waiting for the three source readers to finish before writing numbers.

*[Called ScheduleWakeup (1 lines of output).]*

Still waiting on the readers (input pad, output pad, slot system); the build script is adapted and layout renders are made.

*[Commit and push builder changes and renders (in the cloud container; 1 lines of output).]*

<details><summary>command</summary>

```sh
git add docs/chipalooza3_as_delivered && git commit -q -m "d-docs: build_book.py adapted to slot 16; layout renders of the delivered package

build_book.py: paths, repository, branch, chapter list, cover (no silicon on page one),
footer, output names slot16_databook.pdf / slot16_datasheet.pdf; slot 7 page breaks
and the art check removed. pix/make_layout_png.py renders slot_16 and both pads from
handoff/gf180_cm_slot16/ with KLayout.

Co-Authored-By: Claude <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH9R2HKMeLLXTpMAPqo" && git push -q 2>&1|tail -1; git log --oneline -1
```

</details>

Committed and pushed (`f68a987`). Waiting for the source readers.

Input-pad sources are in (with several gaps to state openly: the extracted split run used the old INL window, and no settling or enable-time result exists for the split pad). Waiting for the output-pad and slot readers.

## Turn 2 — 16:10

**User:**

<task-notification>
<task-id>aae21a26b3c37bbf1</task-id>
<tool-use-id>toolu_011z4sd6Y5Y3YfKhYB5KgZch</tool-use-id>
<output-file>/var/tmp/claude-0/-home-user-gf180-cm-ip--single2diff2single/5491f4ef-535d-5af8-b9a6-d930ea2cfda3/tasks/aae21a26b3c37bbf1.output</output-file>
<status>completed</status>
<summary>Agent "Input pad numbers with sources" finished</summary>
<note>A task-notification fires each time this agent stops with no live background children of its own. The user can send it another message and resume it, so the same task-id may notify more than once.</note>
<result>This agent's report was delivered to you as a message from "aae21a26b3c37bbf1" (its SubagentHandback call). Read it there; it is not repeated here.
</result>
<usage><subagent_tokens>200776</subagent_tokens><tool_uses>26</tool_uses><duration_ms>156937</duration_ms></usage>
</task-notification>

**Assistant:**

Output-pad sources are in. Key gap: the delivered output pad has no extracted simulation, only schematic. Waiting for the slot reader.

## Turn 3 — 16:10

**User:**

<task-notification>
<task-id>abc4dee2a050572c3</task-id>
<tool-use-id>toolu_013rrPXqz4unvY4K4Yoyr526</tool-use-id>
<output-file>/var/tmp/claude-0/-home-user-gf180-cm-ip--single2diff2single/5491f4ef-535d-5af8-b9a6-d930ea2cfda3/tasks/abc4dee2a050572c3.output</output-file>
<status>completed</status>
<summary>Agent "Output pad numbers with sources" finished</summary>
<note>A task-notification fires each time this agent stops with no live background children of its own. The user can send it another message and resume it, so the same task-id may notify more than once.</note>
<result>This agent's report was delivered to you as a message from "abc4dee2a050572c3" (its SubagentHandback call). Read it there; it is not repeated here.
</result>
<usage><subagent_tokens>227372</subagent_tokens><tool_uses>34</tool_uses><duration_ms>179186</duration_ms></usage>
</task-notification>

**Assistant:**

All three source digests are in. Spot-checking a few numbers against the files before writing.

*[Spot-check reported numbers (in the cloud container; 13 lines of output).]*

<details><summary>command</summary>

```sh
V=macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/results/pexsplit/summary.md; grep -i -m3 "gain\b\|Vos_in\|INL" $V | head -5; grep -c "Pass" $V; grep -i -m2 "offset, mismatch\|Vos" macros/gf180mcu_IOPadDiff2Single/verification/acceptance/results/design_d2ssys/summary.md; grep -m3 "184.09\|I(vdd_3v3)" docs/migration/g2-slot/results/split_d2s/slot_modes_3v3_d2s.txt; grep -n "LU.7\|2.9" docs/migration/l2-slot/SLOT_16.md | head -4
```

</details>

Spot checks match. Now the block diagram script, then the data sheet text.

*[Wrote make_block_diagram.py (in the cloud container; 1 lines of output).]*

*[Generate block diagram (in the cloud container; 7 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/docs/chipalooza3_as_delivered/pix && python3 make_block_diagram.py && python3 -c "
import weasyprint; weasyprint.HTML(string='<img src=\"slot16_block_diagram.svg\" style=\"width:100%\">', base_url='.').write_png('/var/tmp/claude-0/s/276464741172/scratchpad/bd.png')" 2>&1 | tail -2 || true; ls /var/tmp/claude-0/s/276464741172/scratchpad/
```

</details>

*[Screenshot SVG for review (in the cloud container; 2 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/claude-0/s/276464741172/scratchpad && node -e "
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1180,height:640}});await p.goto('file:///home/user/gf180_cm_ip__single2diff2single/docs/chipalooza3_as_delivered/pix/slot16_block_diagram.svg');await p.screenshot({path:'bd.png'});await b.close();})()" && echo ok
```

</details>

*[Read bd.png (in the cloud container; image shown to the assistant).]*

*[Fix label overlaps and re-render (in the cloud container; 1 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/docs/chipalooza3_as_delivered/pix && python3 - <<'EOF'
p='make_block_diagram.py'; s=open(p).read()
s=s.replace("text(250, 442, 'a, b, vabp,', SIG, 11)\ntext(250, 456, 'vabn, vcn2', SIG, 11)","text(250, 410, 'a, b, vabp,', SIG, 11)\ntext(250, 424, 'vabn, vcn2, en_hvd', SIG, 11)")
s=s.replace("text(250, 112, 'x, y', SIG, 11)","text(252, 112, 'x, y', SIG, 11)")
s=s.replace("text(560, 380, 'analog_bus0/1: mon / feed', BUS, 11)","text(560, 372, 'analog_bus0/1:', BUS, 11)\ntext(560, 386, 'mon / feed', BUS, 11)")
s=s.replace("text(706, 395, 'mode', CTRL, 11)","text(706, 410, 'mode', CTRL, 11)")
open(p,'w').write(s)
EOF
python3 make_block_diagram.py >/dev/null; cd /var/tmp/claude-0/s/276464741172/scratchpad && node -e "
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1180,height:640}});await p.goto('file:///home/user/gf180_cm_ip__single2diff2single/docs/chipalooza3_as_delivered/pix/slot16_block_diagram.svg');await p.screenshot({path:'bd.png'});await b.close();})()"
```

</details>

*[Read bd.png (in the cloud container; image shown to the assistant).]*

*[Simplify arrow labels (in the cloud container; 1 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/docs/chipalooza3_as_delivered/pix && python3 - <<'EOF'
p='make_block_diagram.py'; s=open(p).read()
s=s.replace("text(250, 410, 'a, b, vabp,', SIG, 11)\ntext(250, 424, 'vabn, vcn2, en_hvd', SIG, 11)","text(250, 442, '6 nets', SIG, 11)")
s=s.replace("text(250, 175, 'vbp, outp, outn', SIG, 11)","text(250, 175, '5 nets', SIG, 11)")
s=s.replace("text(560, 372, 'analog_bus0/1:', BUS, 11)\ntext(560, 386, 'mon / feed', BUS, 11)","text(560, 372, 'analog_bus0/1', BUS, 11)\ntext(662, 386, 'mon / feed', BUS, 11)")
open(p,'w').write(s)
EOF
python3 make_block_diagram.py >/dev/null; cd /var/tmp/claude-0/s/276464741172/scratchpad && node -e "
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1180,height:640}});await p.goto('file:///home/user/gf180_cm_ip__single2diff2single/docs/chipalooza3_as_delivered/pix/slot16_block_diagram.svg');await p.screenshot({path:'bd.png'});await b.close();})()"
```

</details>

*[Correct net count label (in the cloud container; 2 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/docs/chipalooza3_as_delivered/pix && sed -i "s/text(250, 175, '5 nets', SIG, 11)/text(250, 175, '3 nets', SIG, 11)/" make_block_diagram.py && python3 make_block_diagram.py
```

</details>

Block diagram done. Writing `DIGEST.md` (the data sheet) now.

*[Wrote DIGEST.md (in the cloud container; 1 lines of output).]*

Data sheet drafted. Checking that every cited source file exists, then building the PDF.

*[Check cited files exist (in the cloud container; 31 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single && grep -o '`[a-zA-Z_./0-9-]*\.\(md\|txt\|csv\|json\|spice\)`' docs/chipalooza3_as_delivered/DIGEST.md | tr -d '`' | sort -u | while read f; do [ -e "$f" ] || echo "MISSING $f"; done; for f in tb_sheets.txt; do ls docs/migration/g2-slot/results/split_d2s/$f; done; ls docs/migration/g2-slot/results/slot_modes_split/ | head; ls macros/slot_16/verification/sim 2>&1 | head
```

</details>

*[Commit DIGEST and build the data sheet PDF (in the cloud container; 5 lines of output).]*

<details><summary>command</summary>

```sh
git add docs/chipalooza3_as_delivered && git commit -q -m "d-docs: data sheet DIGEST.md, block diagram script

Co-Authored-By: Claude <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH9R2HKMeLLXTpMAPqo" && python3 docs/chipalooza3_as_delivered/book/build_book.py --digest-only 2>&1 | tail -20; ls -la docs/chipalooza3_as_delivered/pdf
```

</details>

*[Render PDF pages to PNG for review (in the cloud container; 10 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/claude-0/s/276464741172/scratchpad && rm -f ds-*.png; pdftoppm -r 60 -png /home/user/gf180_cm_ip__single2diff2single/docs/chipalooza3_as_delivered/pdf/slot16_datasheet.pdf ds && ls ds-*
```

</details>

*[Read ds-1.png (in the cloud container; image shown to the assistant).  
Read ds-4.png (in the cloud container; image shown to the assistant).]*

*[Add layout section, rebuild datasheet (in the cloud container; 13 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/docs/chipalooza3_as_delivered && sed -i 's|p > img\[src\$=".svg"\]:only-child { width: 100%; }|p > img[src$=".svg"]:only-child { width: 100%; max-height: 120mm; }|' book/build_book.py && grep -n 'svg"\]' book/build_book.py && python3 - <<'EOF'
p='DIGEST.md'; s=open(p).read()
s=s.replace("""## Verification
""","""## Layout

![slot_16 layout, 1274.27 × 412.71 µm, from the delivered GDS](pix/layout/slot_16.png)

*`slot_16` from `handoff/gf180_cm_slot16/final/gds/slot_16.gds` (Nwell, COMP, Poly2, Metal1 to Metal5 shown; rendered
by `pix/make_layout_png.py`). The circuits sit in the west part, next to the two pads; the east part is empty.*

| | |
|---|---|
| ![input pad part layout](pix/layout/gf180mcu_IOPadSingle2Diff.png) | ![output pad part layout](pix/layout/gf180mcu_IOPadDiff2Single.png) |
| Input pad part, 75 × 350 µm (bounding box 75.32 µm wide). | Output pad part, 75 × 350 µm (bounding box 75.32 µm wide). |

## Verification
""")
open(p,'w').write(s)
EOF
cd /home/user/gf180_cm_ip__single2diff2single && git add -A docs/chipalooza3_as_delivered && git commit -q -m "d-docs: data sheet layout section; larger block diagram

Co-Authored-By: Claude <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH9R2HKMeLLXTpMAPqo" && python3 docs/chipalooza3_as_delivered/book/build_book.py --digest-only 2>&1 | tail -3 && cd /var/tmp/claude-0/s/276464741172/scratchpad && rm -f ds-*.png && pdftoppm -r 60 -png /home/user/gf180_cm_ip__single2diff2single/docs/chipalooza3_as_delivered/pdf/slot16_datasheet.pdf ds && ls ds-*
```

</details>

*[Read ds-7.png (in the cloud container; image shown to the assistant).]*

Data sheet builds (9 pages). Fixing the stretched slot render, then committing the PDF and reporting to the coordinator.

*[Fix slot image aspect and rebuild (in the cloud container; 3 lines of output).]*

<details><summary>command</summary>

```sh
python3 - <<'EOF'
p='docs/chipalooza3_as_delivered/book/build_book.py'; s=open(p).read()
s=s.replace('p > img[src$=".svg"]:only-child { width: 100%; max-height: 120mm; }','p > img[src$=".svg"]:only-child { width: 100%; max-height: 120mm; }\np > img[src$="slot_16.png"]:only-child { width: 100%; height: auto; max-height: none; }')
open(p,'w').write(s)
EOF
git add -A docs/chipalooza3_as_delivered && git commit -q -m "d-docs: keep the aspect ratio of the slot render in the data sheet

Co-Authored-By: Claude <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH9R2HKMeLLXTpMAPqo" && python3 docs/chipalooza3_as_delivered/book/build_book.py --digest-only | tail -1 && cd /var/tmp/claude-0/s/276464741172/scratchpad && rm -f ds-*.png && pdftoppm -r 60 -f 7 -l 7 -png /home/user/gf180_cm_ip__single2diff2single/docs/chipalooza3_as_delivered/pdf/slot16_datasheet.pdf ds && ls ds*
```

</details>

*[Read ds-7.png (in the cloud container; image shown to the assistant).]*

*[Commit data sheet PDF and push (in the cloud container; 3 lines of output).]*

<details><summary>command</summary>

```sh
SRC=$(git rev-parse --short HEAD) && git add docs/chipalooza3_as_delivered/pdf/slot16_datasheet.pdf && git commit -q -m "d-docs: pdf/slot16_datasheet.pdf built from $SRC

python3 docs/chipalooza3_as_delivered/book/build_book.py --digest-only

Co-Authored-By: Claude <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH9R2HKMeLLXTpMAPqo" && git push -q 2>&1 | tail -1; git log --oneline -3; git status --short | head
```

</details>

*[Called mcp__claude-code-remote__send_message (1 lines of output).]*

Coordinator informed. Now the data book. Checking the slot 7 data-sheet generator to reuse it for the per-block data sheets.

*[Inspect slot7 datasheet generator (in the cloud container; 111 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/claude-0/s/276464741172/scratchpad/slot7/docs/chipalooza2_as_taped_out/datasheets && sed -n 1,40p tools/make_datasheet.py; head -30 pad_ref_rb.md; head -40 /home/user/gf180_cm_ip__single2diff2single/macros/slot_16/verification/acceptance/pad_ref_rb/results/g2slot/summary.md
```

</details>

*[List acceptance result folders (in the cloud container; 78 lines of output).]*

<details><summary>command</summary>

```sh
ls macros/slot_16/verification/acceptance/*/results/ macros/gf180mcu_IOPad*/verification/acceptance/results/; head -8 macros/slot_16/verification/acceptance/roundtrip/results/*/summary.md 2>/dev/null | head -20
```

</details>

*[Check roundtrip deck status (in the cloud container; 3 lines of output).]*

<details><summary>command</summary>

```sh
for d in designlinc designsrc designsrc_track; do f=macros/slot_16/verification/acceptance/roundtrip/results/$d/summary.md; echo "$d: $(git log -1 --format='%h %cs' -- $f) pass=$(grep -c 'Pass' $f) fail=$(grep -c 'Fail' $f) skip=$(grep -c Skip $f)"; done; grep -rn "roundtrip" docs/migration/coordinator/ACCEPTANCE.md | tail -5
```

</details>

*[Wrote cace_tables.py (in the cloud container; 1 lines of output).]*

*[Write datasheets and generate deck tables (in the cloud container; 14 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/docs/chipalooza3_as_delivered/datasheets && H='<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->'
cat > README.md <<EOF
$H
# Data sheets

One data sheet per block of slot 16. Each one states first what it covers (view, bench, which layout), then reprints
the full table of its acceptance deck from the committed CACE summary. The tables are generated by
\`tools/cace_tables.py\` and checked by the book builder against the summaries at the commit of this book, so a
table cannot differ from its source file. The short form of all of them is the data sheet (\`../DIGEST.md\`), Part 0
of this book.

| Data sheet | Block | Deck results reprinted |
|---|---|---|
| [gf180mcu_IOPadSingle2Diff.md](gf180mcu_IOPadSingle2Diff.md) | input pad: pad part + \`s2d_slot\` | extracted split (\`pexsplit\`), schematic (\`design\`) |
| [gf180mcu_IOPadDiff2Single.md](gf180mcu_IOPadDiff2Single.md) | output pad: pad part + \`d2s_slot\` | schematic split (\`design_d2ssys\`), unsplit transient (\`linc_p2l\`) |
| [pad_ref_rb.md](pad_ref_rb.md) | replica bias (vcm, vref) | schematic (\`g2slot\`) |
| [enable_control.md](enable_control.md) | enable control and 5 V level shifting | schematic (\`g2slot\`) |
| [slot_16_system.md](slot_16_system.md) | the whole slot: references, modes, currents, checks | slot benches (no CACE deck) |

Limits are those of \`docs/SPEC.md\`. A deck limit marked PROPOSED is a 5 V limit scaled by 5.0 / 3.3 from the IHP
3.3 V limit, never decided otherwise. "any" means reported, not limited.
EOF
cat > gf180mcu_IOPadSingle2Diff.md <<EOF
$H
# gf180mcu_IOPadSingle2Diff: input pad (single-ended to differential, gain 2)

> **Scope.** The input pad as delivered is split: the **pad part** \`gf180mcu_IOPadSingle2Diff\` (75 × 350 µm, at
> \`s16_an[0]\`: pad cell \`gf180_cm_io__asig_in_cdmr\`, CDM block, four PMOS input-pair units, degeneration resistors)
> and **\`s2d_slot\`** (112 × 133 µm, inside \`slot_16\` at (4.2, 225.4) µm: folded-cascode sinks and cascodes, loads,
> common-mode feedback, enable). They connect through seven nets at the pad's core edge: \`outn outp vref vbp vcm x y\`
> (\`docs/migration/l2-input-pad/PAD_PART.md\`, \`SLOT_PART.md\`). No silicon exists.

## Function

outp − outn = 2 (pad − vref), output common mode vcm. vref (about 0.47 to 0.81 V over temperature) and vcm (about
1.10 V) come from the slot's replica bias; \`vbp\` (about DVDD − 1.2 V) biases the pad part's PMOS tails from
\`s2d_slot\`'s bias tree. The folding nodes \`x\`, \`y\` (about 0.48 V) carry the input pairs' drain currents into
\`s2d_slot\`. Supply: pad part on the ring \`DVDD\`; \`s2d_slot\` on the slot's \`vdd_5v0\` (the ring behind the slot's
power gate).

## Devices

| Part | Devices (from the extracted netlists; counts inferred) | Source |
|---|---|---|
| pad part | \`pfet_06v0\` 64, \`pfet_06v0_dss\` 12, \`nfet_06v0_dss\` 8 (pad clamps), \`ppolyf_u_1k_6p0\` 24, \`ppolyf_u\` 4; LVS 48 devices, 22 nets, 12 ports | \`macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/models/gf180mcu_IOPadSingle2Diff_pexsplit.spice\`, \`PAD_PART.md\` |
| \`s2d_slot\` | \`nfet_06v0\` 58, \`pfet_06v0\` 83, \`ppolyf_u_1k_6p0\` 10, \`cap_nmos_06v0\` 2; LVS 51 devices | same model, \`SLOT_PART.md\` |

## What was checked, and on which view

| Item | View | Result | Source |
|---|---|---|---|
| Full deck, joint corners, current definitions (INL over u = ±0.35 V, vcm 1.12 V) | schematic (\`s2d_sys\`) | 82 pass, 1 fail (INL 4.313 mV at 3.0 V, −40 °C, ss), 9 skipped | \`results/design/summary.md\` |
| Full deck, joint corners, **old** definitions (INL over u = ±0.5 V and ±0.758 V, vcm 1.2 V; windows 0.1 / 1.0 V and 0.152 / 1.515 V) | extracted pad part + extracted \`s2d_slot\`, estimated wiring (20 fF per output, 1 fF elsewhere) | 76 pass, 7 fail (INL, input range, mismatch offset), 9 skipped (transient and enable groups not run) | \`results/pexsplit/summary.md\` |
| Mismatch, 30 draws | same extracted model | offset mean −0.81, σ 6.54 mV, −20.54 / +8.77 mV | \`docs/migration/l2-input-pad/SPLIT_DECK.md\` §3 |
| Settling, overshoot, enable time | **earlier 155 µm (unsplit) extracted pad**, linear load capacitors | all pass | \`results/pexlincap/summary.md\` |
| DRC, LVS of the pad part and \`s2d_slot\` | layout | KLayout DRC 0 (fill / density only), LVS match; view LVS of the packaged pad: match, no property errors | \`docs/migration/coordinator/STATUS.md\` 4 Dec 12:00, \`handoff/gf180_cm_slot16/README.md\` |

The seven failures of the extracted run against the old definitions are the known limits of this tape-out: the
owner kept the constant vcm of 1.12 V ("keep today's design", 2026-12-03 ~12:15 UTC), which limits the input
window to about ±0.35 V around vref at every supply, and tolerated the mismatch offset ("tolerate the offset for
now", ~11:40 UTC) (\`docs/migration/coordinator/LIMIT_CHANGES.md\`). **No extracted run with the current
definitions exists.**

The extracted run's "Ring current" is the pad part and \`s2d_slot\` together on one supply (the model ties
\`s2d_slot\` to DVDD); in the slot \`s2d_slot\` draws from \`vdd_5v0\`.

## Deck table, extracted split (old INL / window definitions)

<!-- CACE TABLE macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/results/pexsplit/summary.md -->
<!-- CACE TABLE END -->

## Deck table, schematic (current definitions)

<!-- CACE TABLE macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/results/design/summary.md -->
<!-- CACE TABLE END -->

## Deck table, earlier 155 µm extracted pad, transient and enable

<!-- CACE TABLE macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/results/pexlincap/summary.md -->
<!-- CACE TABLE END -->
EOF
cat > gf180mcu_IOPadDiff2Single.md <<EOF
$H
# gf180mcu_IOPadDiff2Single: output pad (differential to single-ended, gain ½)

> **Scope.** The output pad as delivered is split (option (c), owner 2026-12-03 ~14:10 UTC): the **pad part**
> \`gf180mcu_IOPadDiff2Single\` (75 × 350 µm, at \`s16_an[1]\`: the gutted pad cell's output transistors, Miller
> capacitors, class-AB stage, clamps, pass switch XPS \`pfet_06v0\` 40 µm / 0.7 µm, 5 fingers) and **\`d2s_slot\`**
> (155 × 135 µm, inside \`slot_16\`: matched-pair front end, folded cascode, bias tree, \`en_delay\`). Seven nets at the
> core edge: \`en_hvd vfb vabp a vcn2 b vabn\` (\`docs/migration/l2-output-pad/PARTITION_75UM.md\`,
> \`FLOORPLAN_SPLIT.md\`). No silicon exists. **No extracted-layout simulation of the delivered output pad exists;**
> every result below is on the schematic.

## Function

pad = vcm + (vinp − vinn) / 2, with vref = vcm from the replica bias; drives 1 kΩ ∥ 100 pF (characterized 10 to
300 pF). When disabled (\`en_hvd\` low or undriven: a weak pull-down in the pad part reads an undriven line as
"disabled"), the clamps tie the output gates to the rails and XPS opens, so the pad is high-impedance whether the
slot is powered or not.

## Core-edge nets

| Net | Direction (from the slot) | Function | Level at 3.0 / 3.3 / 5.0 / 5.5 V (typical, default mode) |
|---|---|---|---|
| \`en_hvd\` | out | delayed enable on the ring level | 2.99 / 3.29 / 4.98 / 5.47 V enabled, 0 V disabled |
| \`vfb\` | in | the pad, behind the CDM block: feedback input | 1.20 / 1.20 / 1.23 / 1.24 V |
| \`vabp\` | out | bias of the replica half and class-AB PMOS | 0.91 / 1.21 / 2.91 / 3.40 V |
| \`a\` | out | dominant-pole node to the PMOS output gates through XPS | 1.84 / 2.14 / 3.84 / 4.34 V |
| \`vcn2\` | out | class-AB cascode gate | 2.99 / 3.27 / 3.72 / 3.73 V |
| \`b\` | out | NMOS output gates | 0.72 / 0.73 / 0.73 / 0.74 V |
| \`vabn\` | out | bias of the replica half, NMOS side | 1.92 / 1.92 / 1.93 / 1.94 V |

Source: \`docs/migration/g2-slot/INTERFACE.md\` §2, \`docs/migration/g2-slot/results/split_d2s/d2s_edge_levels.txt\`.

## What was checked, and on which view

| Item | View | Result | Source |
|---|---|---|---|
| Full deck on \`d2s_sys\` (pad part + \`d2s_slot\`), joint corners | schematic | 98 pass, 1 fail (mismatch offset), 15 skipped | \`results/design_d2ssys/summary.md\`, \`docs/migration/g1-test-decks/D2S_SYS_DECK.md\` |
| Slew rate, settling, overshoot, THD | schematic, **unsplit** pad, linear Miller capacitors (ngspice stalls on \`cap_nmos_06v0_b\` in transient) | pass | \`results/linc_p2l/summary.md\` |
| Enable / disable transients of the split circuit | schematic, linear Miller capacitors, bench outside the deck | enable 1.02 to 1.35 µs, pad − vref −203.5 / +1.6 mV | \`macros/gf180mcu_IOPadDiff2Single/verification/sim/results/enable_split.md\` |
| Slot unpowered, ring up, pad driven | schematic, typical, 27 °C | 0.00 µA pad current, no back-powering | \`.../sim/results/split_gabs.md\` §3 |
| Mismatch, 120 runs (unsplit) | schematic | σ 8.2 mV, −21.1 / +24.2 mV | \`.../sim/results/mc.csv\`, \`docs/migration/g2-output-pad/SUMMARY.md\` |
| Disabled, pad pulled past a rail through 1 kΩ, 5.5 V ring | extracted **earlier 155 µm** pad, typical | 6.07 / 6.15 V across the pad library's output devices (above the 6.0 V gate-node rating) | \`docs/migration/l2-output-pad/SUMMARY.md\`, \`results/sim_stress_tt.txt\` |
| DRC, LVS of pad part and \`d2s_slot\` | layout | pad part: DRC only DCF.1a / PL.8 of the pad cell, LVS match; \`d2s_slot\`: DRC fill / density only, LVS match; view LVS of the packaged pad: match | \`docs/migration/coordinator/STATUS.md\` 4 Dec 12:00 |

The mismatch offset failure is a known deviation (owner 2026-12-03 ~11:45 UTC: "tolerate the offset" covers the
output pad; \`docs/migration/coordinator/LIMIT_CHANGES.md\`). The vref (= vcm) window over which INL ≤ 10 mV holds
is 0.6 to 1.1 V at 3.0 V and 0.7 to 3.5 V at 5.5 V (unsplit schematic, \`.../sim/results/vref.csv\`; proposal pending).

## Deck table, split circuit (schematic)

<!-- CACE TABLE macros/gf180mcu_IOPadDiff2Single/verification/acceptance/results/design_d2ssys/summary.md -->
<!-- CACE TABLE END -->

## Deck table, unsplit circuit with linear Miller capacitors (transient, THD)

<!-- CACE TABLE macros/gf180mcu_IOPadDiff2Single/verification/acceptance/results/linc_p2l/summary.md -->
<!-- CACE TABLE END -->
EOF
cat > pad_ref_rb.md <<EOF
$H
# pad_ref_rb: replica bias (vcm, vref)

> **Scope.** \`pad_ref_rb\` inside \`slot_16\`: a replica of the input pad's folding node sets vref; vcm is the
> bandgap current through a \`ppolyf_u_1k_6p0\` resistor, buffered by a unit-device amplifier. Results on the
> **schematic** in the deck fixture with an ideal 5 µA reference; with the slot's own references in
> [slot_16_system.md](slot_16_system.md). No silicon exists.

| Output | Load | Disabled |
|---|---|---|
| vcm (input pad output common mode = output pad vref) | gates only; bypass MOS capacitors in the slot | pulled to 0 V |
| vref (input pad reference) | gates only | pulled to 0 V |

Limits: the coordinator's interface values (vcm 1.03 to 1.15 V at 3.0 V, 1.03 to 1.25 V at 3.3 to 5.5 V; vref bands
per temperature) and the owner's supply-current limit (≤ 35 µA typical, ≤ 46 µA over joint corners, set
2026-12-03) (\`docs/migration/coordinator/LIMIT_CHANGES.md\`).

## Deck table (schematic)

<!-- CACE TABLE macros/slot_16/verification/acceptance/pad_ref_rb/results/g2slot/summary.md -->
<!-- CACE TABLE END -->
EOF
cat > enable_control.md <<EOF
$H
# Enable control: \`en_ctrl\` (s16_ctrl / s16_mode with the 5 V level shifters)

> **Scope.** The slot's enable path: 3.3 V decode (\`s16_mode\`) and level shifting to the ring level (\`s16_ls5\`:
> \`std_inv_2\`, the harness's \`level_shift_5v\` wired inverted, \`hv_inv_1\`). The shifters have no keepers (owner
> 2026-12-03 11:35 UTC); their state is defined only while \`vdd_3v3\` is up, which is why the power sequencing
> rule exists. Results on the **schematic**. No silicon exists.

## Power sequencing (hard rule)

| | Order |
|---|---|
| Switch on | \`enable\` = 0; slot \`vdd_3v3\` (register 0x51 bit 2) before \`vdd_5v0\` (bit 1); then \`enable\` = 1 |
| Switch off | \`enable\` = 0 first; then \`vdd_5v0\` before \`vdd_3v3\` |

The harness resets all bits of 0x51 to 0, applies them only to the slot selected in 0x50, and sets all bits written
in one SPI write on the same clock edge, so the order is the firmware's: two separate writes are needed
(\`docs/OPERATING_LIMITS.md\` §1.1, harness RTL read at Tim's \`main\` \`fd1c3ba\`).

## The two failing rows

Both are outside the sequencing rule or in a case the limit did not foresee:

| Row | Value | Case | Status |
|---|---|---|---|
| Static current \`vdd_3v3\` | 1158.57 nA (limit 240 nA) | ff, 125 °C, \`vdd_3v3\` 3.6 V above \`vdd_5v0\` 3.0 V | proposal 2 µA for that case, pending with the owner |
| Static current \`vdd_5v0\` | 4.12 mA (limit 364 nA) | \`vdd_3v3\` off, \`vdd_5v0\` on (violates the sequencing rule) | excluded by the rule |

## Deck table (schematic)

<!-- CACE TABLE macros/slot_16/verification/acceptance/en_ctrl/results/g2slot/summary.md -->
<!-- CACE TABLE END -->
EOF
cd /home/user/gf180_cm_ip__single2diff2single && python3 docs/chipalooza3_as_delivered/datasheets/tools/cace_tables.py && grep -n "pass,\|Fail" docs/chipalooza3_as_delivered/datasheets/*.md | grep -v "^.*| \*\*" | head -20
```

</details>

*[Investigate pass count mismatch (in the cloud container; 4 lines of output).]*

<details><summary>command</summary>

```sh
f=macros/gf180mcu_IOPadDiff2Single/verification/acceptance/results/design_d2ssys/summary.md; grep -c "Pass" $f; grep -c "^|" $f; grep "Pass" $f | awk -F'|' 'NF!=12' | head; grep -n "98\b.*pass\|98 / 1" docs/migration/g1-test-decks/D2S_SYS_DECK.md | head -3
```

</details>

Per-block data sheets written; fixing a parser bug (a parameter name contains `|`), then the remaining chapters.

*[Fix parser and regenerate (in the cloud container; 8 lines of output).]*

<details><summary>command</summary>

```sh
python3 - <<'EOF'
p='docs/chipalooza3_as_delivered/datasheets/tools/cace_tables.py'; s=open(p).read()
s=s.replace("""        if hdr and len(c) == len(hdr):""","""        if hdr and len(c) > len(hdr):          # a '|' inside the parameter name
            k = len(c) - len(hdr) + 1
            c = ['/'.join(c[:k])] + c[k:]
        if hdr and len(c) == len(hdr):""")
open(p,'w').write(s)
EOF
python3 docs/chipalooza3_as_delivered/datasheets/tools/cace_tables.py; grep -h "^\*Generated" docs/chipalooza3_as_delivered/datasheets/*.md | sed 's/.*results\///'
```

</details>

*[Add CACE header note; read slot summary head (in the cloud container; 60 lines of output).]*

<details><summary>command</summary>

```sh
python3 - <<'EOF'
p='docs/chipalooza3_as_delivered/datasheets/gf180mcu_IOPadSingle2Diff.md'; s=open(p).read()
s=s.replace("""The extracted run's "Ring current\"""","""The CACE header of the extracted run says "netlist source: schematic" because the deck substitutes the extracted
model for the schematic (`models/gf180mcu_IOPadSingle2Diff_pexsplit.spice`); the device under test is extracted.

The extracted run's "Ring current\"""")
open(p,'w').write(s)
EOF
sed -n 1,60p docs/migration/g2-slot/SUMMARY.md | cut -c1-400
```

</details>

*[Write slot system datasheet (in the cloud container; 1 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/docs/chipalooza3_as_delivered && H='<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->'
cat > datasheets/slot_16_system.md <<EOF
$H
# slot_16: the whole slot

> **Scope.** \`slot_16\` as delivered (md5 \`05e0f3ab\`, 1274.27 × 412.71 µm): Oguey-Aebischer reference, bandgap core,
> bias distribution, replica bias, the amplifier blocks \`s2d_slot\` and \`d2s_slot\`, switch matrix, control.
> Results are slot benches on the **schematic** unless marked; there is no CACE deck for the whole slot. The
> delivered layout was checked (DRC, LVS, latch-up rules) but **not extracted and simulated as a whole**. No silicon.

## References

| Quantity | Conditions | Oguey-Aebischer | Bandgap | Source |
|---|---|---|---|---|
| Current, typical | tt, 27 °C, 3.3 V | 4.879 µA | 5.120 µA | \`docs/migration/g2-slot/results/dist_corners_oa.txt\`, \`dist_corners_bg.txt\` |
| Current, range | 5 MOS × −40 / 27 / 125 °C × 3.0 / 3.3 / 5.0 / 5.5 V | 4.099 to 6.035 µA | 3.893 to 7.167 µA | same |
| Change 3.0 → 5.5 V | per corner | +0.30 to +1.09 % | +3.59 to +3.78 % | same |
| Current, extracted (earlier \`s16_core\` layout) | 5 MOS × 3 temperatures, 3.0 / 5.5 V | 4.099 to 6.037 µA | 3.893 to 7.167 µA | \`macros/slot_16/verification/sim/corners_extracted.txt\` |
| Mismatch, 60 runs | tt, 27 °C, 3.3 V | mean 5.003 µA, σ 9.87 % | mean 5.113 µA, σ 1.67 % | \`results/mc_oa.txt\`, \`mc_bg.txt\` |
| Mismatch, 200 seeds, extracted (earlier layout) | same | σ 9.48 % | σ 1.77 % | \`macros/slot_16/verification/sim/mc_extracted.txt\` |
| Supply sensitivity at 1 kHz / 100 kHz / 1 MHz | tt, 27 °C, 3.3 V | 0.270 / 9.105 / 10.133 %/V | 1.545 / 1.893 / 9.061 %/V | \`results/startup_psrr.txt\` |
| Start-up, t90 after a 1 µs supply ramp | 5 MOS × 3 temperatures × 3.0 / 5.5 V | −0.41 to +0.35 µs | −0.58 to +0.44 µs | same |

**Tracking (the design principle).** I × R_unit against its nominal 0.75 V over the joint corners: bandgap
0.7538 to 0.8021 V (+0.5 to +6.9 %), Oguey-Aebischer 0.6434 to 0.8400 V (−14.2 to +12.0 %), ideal 5 µA 0.5596 to
0.9681 V (−25.4 to +29.1 %) (\`results/tracking.txt\`). Both references follow the resistor better than a constant
current; the pads' bias currents set by I × R therefore vary less. The pads' deck rows \`track_*\` compare the two
directly (see the pad data sheets).

## Replica bias outputs with the slot's reference

| Supply | vcm (V) | vref (V) | Source |
|---|---|---|---|
| 3.0 V | 1.0882 to 1.1071 | 0.4689 to 0.7760 | \`results/rb_corners_oa.txt\` |
| 3.3 V | 1.0936 to 1.1125 | 0.4719 to 0.7796 | same |
| 5.0 V | 1.1202 to 1.1399 | 0.4863 to 0.7974 | same |
| 5.5 V | 1.1288 to 1.1494 | 0.4917 to 0.8056 | same |

Joint corners (5 MOS × 3 resistor × 3 temperatures). Mismatch, 60 runs, tt 27 °C 3.3 V: vcm σ 19.37 mV, vref σ
29.41 mV; with an ideal 5 µA feed σ 4.7 / 5.2 mV: the reference's own mismatch dominates (\`results/mc_rb.txt\`,
\`mc_rb_idealfed.txt\`).

## Supply current

| State | \`vdd_5v0\` | \`vdd_3v3\` | Conditions | Source |
|---|---|---|---|---|
| enabled, default / mon / ext | 184.09 / 184.11 / 184.11 µA | 1.26 µA | tt, 27 °C, 3.3 V, delivered circuit | \`results/split_d2s/slot_modes_3v3_d2s.txt\` |
| enabled, bandgap selected | 189.15 µA | 1.26 µA | same | same |
| disabled | 0.01 µA | 0.00 µA | same | same |
| enabled, without the amplifier blocks | 38.33 (ss, 3.0 V) to 53.43 µA (ff, 5.5 V) | 0.66 µA | earlier circuit, before both splits | \`results/slot_modes_3v0_ss.txt\`, \`slot_modes_5v5_ff.txt\` |

Split of the slot's own blocks before the amplifier blocks moved in (tt, 27 °C, Oguey-Aebischer selected, at 3.0 /
5.5 V; \`macros/s16_core/verification/sim/idd_split.txt\`): OA core 2.85 / 3.43 µA, distribution 14.63 / 14.69 µA,
\`pad_ref_rb\` 10.50 / 11.14 µA, vcm leg 5.10 / 5.28 µA, bandgap core 10.40 / 11.50 µA; total 43.48 / 46.04 µA. The
amplifier blocks added 54.4 µA (\`s2d_slot\`) and 85.9 µA (\`d2s_slot\`) at 3.3 V (\`docs/migration/g2-slot/SUMMARY.md\`
§12, §14).

## Modes

See the data sheet (Part 0), section "Modes"; bench \`results/split_d2s/slot_modes_3v3_d2s.txt\`, 14 of 14 cases
correct, and the top bench \`results/split_d2s/tb_sheets.txt\` (round-trip gain 0.997001, offset −0.353 mV).

## Physical verification of slot_16 (md5 05e0f3ab)

| Check | Tool | Result | Report |
|---|---|---|---|
| DRC, PDK deck (743 rules) | KLayout 0.30.12 | 0 items | \`macros/slot_16/verification/layout/drc/slot_16.klayout.drc/slot_16.lyrdb\` |
| LVS | KLayout | match, 41 ports; only joined pins \`vss_3v3\`, \`vss_5v0\`; negative test fails as it should | \`macros/slot_16/verification/layout/lvs/slot_16.lvsdb\`, \`lvs_negative/\` |
| DRC | Magic 8.3.706 | count 0 | \`macros/slot_16/verification/layout/magic/slot_16.magic.drc/slot_16.magic.drc.rpt\` |
| LVS | netgen 1.5.332 | circuits match uniquely | \`macros/slot_16/verification/layout/magic/slot_16.magic.lvs/slot_16.lvs.out\` |
| Latch-up rules (script, per n-well) | \`lu_check.py\` | 106 n-wells, tap distance ≤ 9.80 µm (limit 15); **n-wells 50 and 58: LU.7 2.9 %, below 3 %** | \`docs/migration/l2-slot/SLOT_16.md\` |
| Slot Metal1 against the pads' core-edge rails | script | no Metal1 within 0.23 µm; negative test fails as it should | \`docs/migration/l2-slot/SLOT_16.md\` |
| Interface DRC: slot and both pads as placed in harness run 11 | KLayout, PDK deck | 0 design-rule items, 30 fill / density items | \`docs/migration/h-harness/interface_drc/README.md\` |
| Reproduction of the GDS in a clean worktree | — | md5 \`05e0f3ab\` reproduced, XOR 0 | \`docs/migration/coordinator/ACCEPTANCE.md\`, "l2-slot b9d36ede" |

Summary of the results file: \`macros/slot_16/verification/layout/RESULTS.json\`. The LVS log it names (\`lvs.log\`) is
not committed.
EOF
echo ok
```

</details>

*[Write README and HOW_IT_WORKS (in the cloud container; 1 lines of output).]*

<details><summary>command</summary>

```sh
H='<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->'
cat > README.md <<EOF
$H
# Slot 16 of Chipalooza #3 as delivered: documentation

Slot 16 of Chipalooza #3 (GlobalFoundries GF180MCU, PDK variant gf180mcuD): an input pad that turns a single-ended
pad voltage into a differential pair (gain 2), an output pad that turns a differential pair back into a pad voltage
(gain ½), and in the slot the references, replica bias, amplifier blocks and control that serve them. Delivered on
2026-12-04 as \`final/gds/slot_16.gds\` (top cell \`slot_16\`) and \`pads/\` in \`tatzelbrumm/gf180_cm_slot16\`.

**No silicon exists.** Every number is a simulation or a layout check, with its source file.

## Key numbers

| Quantity | Value | Conditions, view |
|---|---|---|
| Input pad gain | 1.9977 to 1.9995 | joint corners, 3.0 to 5.5 V, extracted |
| Input pad window (INL ≤ 2 mV) | vref ± 0.35 V; INL up to 4.31 mV at 3.0 V, −40 °C, ss (known deviation) | schematic |
| Input pad bandwidth | 1.67 to 2.60 MHz | joint corners, extracted |
| Output pad gain | 0.4951 to 0.5000 | joint corners, schematic |
| Output pad bandwidth, 1 kΩ ∥ 100 pF | 1.49 to 2.52 MHz, phase margin ≥ 70.4° | joint corners, schematic |
| Output pad offset, mismatch | −24.2 / +21.2 mV in 30 draws (limit ±20 mV, known deviation) | schematic |
| References | Oguey-Aebischer 4.10 to 6.04 µA, bandgap 3.89 to 7.17 µA | joint corners, schematic |
| vcm / vref | 1.088 to 1.149 V / 0.469 to 0.806 V | joint corners, 3.0 to 5.5 V, schematic |
| Slot current, enabled | 184.1 µA (\`vdd_5v0\`), 1.26 µA (\`vdd_3v3\`) | typical, 27 °C, 3.3 V only |
| Pad ring current, output pad | 287 to 363 µA | joint corners, 3.0 to 5.5 V, schematic |
| Layout checks of \`slot_16\` | KLayout DRC 0, LVS match (41 ports), Magic DRC 0, netgen match | delivered GDS |

## Files of this document set

| File | What |
|---|---|
| \`DIGEST.md\` | the data sheet: conventional form, every row with its source |
| \`README.md\` | this file: key numbers, what is delivered, what was not done |
| \`HOW_IT_WORKS.md\` | the circuits and the control |
| \`datasheets/\` | one data sheet per block, with the full deck tables (\`datasheets/tools/cace_tables.py\`) |
| \`ACHIEVED_VS_LIMITS.md\` | every limit of \`docs/SPEC.md\` against the result |
| \`TEST_PLAN.md\` | bring-up and measurement on silicon |
| \`pix/\` | figures and the scripts that make them |
| \`book/build_book.py\` | the build script |
| \`pdf/\` | the two PDFs (below) |

**Build.** From the repository root, with pandoc 3.1.3 and WeasyPrint (\`pip install weasyprint\`; tested with 68.0):

\`\`\`
python3 docs/chipalooza3_as_delivered/pix/make_block_diagram.py   # figures (layout renders also need KLayout and the PDK:
python3 docs/chipalooza3_as_delivered/pix/make_layout_png.py      #  PDK_ROOT=/foss/pdks)
python3 docs/chipalooza3_as_delivered/book/build_book.py          # both PDFs from HEAD
\`\`\`

\`build_book.py\` makes exactly two files: \`pdf/slot16_datasheet.pdf\` (from \`DIGEST.md\`) and
\`pdf/slot16_databook.pdf\` (the data sheet as Part 0, then every file of this folder, then the appendices). Both name
the source commit on every page; both come from the same commit and the same Markdown, so they cannot disagree.
It also writes \`book/build_report.txt\` (link and table checks) and the intermediate \`book/_build/\` (not committed).
No other copies or older versions of the PDFs are kept.

## 1. What is delivered

| File (in \`tatzelbrumm/gf180_cm_slot16\`) | Content | Made from |
|---|---|---|
| \`final/gds/slot_16.gds\` | slot layout, top cell \`slot_16\`, 1274.27 × 412.71 µm, md5 \`05e0f3ab\` | byte copy of \`macros/slot_16/layout/slot_16.gds\` |
| \`pads/gf180mcu_IOPadSingle2Diff/\` | input pad part: GDS (gz), LEF, SPICE | \`scripts/harness/build_pad_views.py\` |
| \`pads/gf180mcu_IOPadDiff2Single/\` | output pad part: GDS (gz), LEF, SPICE | same |
| \`pads/pads.txt\`, \`README.md\`, \`PROVENANCE.json\`, \`LICENSE\` | pad list, package description, sha256 and source of every file | \`scripts/harness/build_handoff.py\` |

The package is prepared in this repository as \`handoff/gf180_cm_slot16/\`; its README is Appendix B. It was
accepted with delivery repository commit \`21c15da\` (coordinator's status, 4 Dec 12:00).

## 2. What was not done

- No silicon.
- No full harness run of the delivered slot \`05e0f3ab\`. Harness run 11 used the previous slot \`e6867f65\`; the
  delivered slot differs from it only in the west lane (x 0.15 to 12.45, y 159 to 321 µm), where it fixes the one
  design-rule item run 11 found (M1.2a).
- No full-chip LVS in the harness flow: its top-level LVS does not run as committed.
- No extracted-layout simulation of the delivered output pad, nor of the delivered slot as a whole.
- No ESD simulation of the delivered pads; the pad library's protection structures were removed.
- Firmware for the power sequencing is the harness's; this project specifies it (\`docs/OPERATING_LIMITS.md\` §1.1)
  but did not write or test it.

## 3. How the design was made

The design is a port of the IHP SG13CMOS5L slot 7 of Chipalooza #2 (\`tatzelbrumm/sg13cmos5l_cm_slot7\`), made with AI
assistance: coding-agent sessions, each with a task file in \`docs/launch/\`, wrote schematics, decks, layout
generators and checks; a coordinating session accepted their results (\`docs/migration/coordinator/ACCEPTANCE.md\`);
the designer (owner) decided the specification changes and deviations (\`docs/migration/coordinator/LIMIT_CHANGES.md\`).
The same applies to this document set, which was written by such a session from the committed results; it re-ran
no simulation. Each statement is traceable to a file at the commit printed on every page.
EOF
cat > HOW_IT_WORKS.md <<EOF
$H
# How it works

Sources: \`docs/migration/g2-slot/INTERFACE.md\`, \`docs/migration/g2-slot/SUMMARY.md\` §0,
\`docs/migration/l2-output-pad/PARTITION_75UM.md\`, \`docs/migration/l2-input-pad/PAD_PART.md\`,
\`macros/slot_16/netlist/source/slot_16.spice\`.

## 1. Signal path

The input pad compares the pad voltage with vref and produces outp − outn = 2 (pad − vref) around vcm. It is a
matched-pair differential difference amplifier: identical PMOS input-pair units on (pad, vref) and on the two
feedback paths, a folded cascode and a common-mode loop to vcm. The input-pair units sit in the pad part, next to the
bond pad; the folding sinks, loads and common-mode loop are \`s2d_slot\` in the slot. The two parts meet at the pad's
core edge through the folding nodes \`x\`, \`y\`, the outputs, the tail bias \`vbp\` and vcm / vref.

The output pad turns vinp − vinn back into pad = vcm + (vinp − vinn) / 2. Its front end and folded cascode are
\`d2s_slot\` in the slot; the pad part holds the output transistors of the pad cell (PMOS 600 µm, NMOS 222 µm), the
Miller capacitors (MOS capacitors, 20 × 20 µm), a class-AB stage with replica halves, and clamps. The dominant-pole
node \`a\` reaches the PMOS output gates through the pass switch XPS; when disabled, the clamps tie the output gates
off and XPS opens. This is the fail-safe of option (c): with the slot unpowered and the ring up, the pad neither sinks
nor sources current (\`macros/gf180mcu_IOPadDiff2Single/verification/sim/results/split_gabs.md\`).

In the default mode the switch matrix connects outp / outn of the input pad to vinp / vinn of the output pad: the
output pad then repeats the input pad, shifted by vcm − vref (round-trip gain 0.997 at 3.3 V typical).

## 2. Bias

| Block | Function |
|---|---|
| Oguey-Aebischer core | primary reference, about 5 µA; current set by a \`ppolyf_u_1k_6p0\` resistor and MOS devices |
| bandgap core | fallback reference, about 5 µA; tuned so that its current follows the unit resistor including its temperature coefficient; runs whenever the slot is enabled because it sets vcm |
| bias distribution \`bias_dist_pd\` | cascoded legs of the selected core's PMOS mirror: one 5 µA leg each for \`s2d_slot\`, \`d2s_slot\` and the replica bias |
| replica bias \`pad_ref_rb\` | vref: replica of the input pad's folding node; vcm: bandgap current × \`ppolyf_u_1k_6p0\` resistor (1 µm × 209 µm), buffered by a unit-device amplifier; bypass MOS capacitors |

The references are not trimmed. Pads and references use the same devices and the same resistor, so their variations
track (data sheet "slot_16", section "References").

## 3. Supplies

| Supply | Source | Used by |
|---|---|---|
| pad ring \`DVDD\` / \`DVSS\` (chip \`vdd5v0\` / \`vss5v0\`), 3.0 to 5.5 V | not switched | both pad parts |
| slot \`vdd_5v0\` | the same ring behind the slot's power gate (< 1 Ω), register 0x51 bit 1 | all analog of the slot, including \`s2d_slot\`, \`d2s_slot\` |
| slot \`vdd_3v3\` | chip \`vdd3v3\` behind the slot's power gate, register 0x51 bit 2 | mode logic, level-shifter inputs, \`dig_out\` pull-down gates |
| pad \`VDD\` / \`VSS\` | chip \`vddd\` (always on) / \`vss3v3\` | the pads' 3.3 V side |

Grounds are one net in this harness.

## 4. Control

\`enable\` and \`dig_in[0..6]\` are 3.3 V inputs. The decoder \`s16_mode\` gates every mode bit with the key
(\`dig_in[3]\` = 1 and \`dig_in[4]\` = 0) and drives, through 5 V level shifters (\`s16_ls5\`: \`std_inv_2\`, the harness's
\`level_shift_5v\`, \`hv_inv_1\`), ten transmission gates and the enables. Modes and their bench results: data sheet,
section "Modes". The level shifters have no keepers; their latches are defined only while \`vdd_3v3\` is up, hence
the power-sequencing rule (\`datasheets/enable_control.md\`).

## 5. Layout

\`slot_16\` holds the blocks in its west part, next to the two pads, which the harness places at the slot's west edge;
the 14 pad-interface nets are Metal2 labels at slot x 0.12 µm, inside the 0.24 µm overlap with the pads (the
harness's pad frame does not strap custom pad pins). The slot uses no art and no Metal4 shield (owner,
2026-12-03). Renders: Appendix C.
EOF
echo ok
```

</details>

*[List skipped rows per deck (in the cloud container; 34 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single && python3 -c "import weasyprint;print(weasyprint.__version__)"; for f in macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/results/pexsplit/summary.md macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/results/design/summary.md macros/gf180mcu_IOPadDiff2Single/verification/acceptance/results/design_d2ssys/summary.md; do echo "== $f"; grep "Skip" $f | cut -d'|' -f2 | sed 's/ *$//' | sort | uniq -c; done
```

</details>

*[Write ACHIEVED_VS_LIMITS, TEST_PLAN, pix README (in the cloud container; 1 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/docs/chipalooza3_as_delivered && sed -i 's/tested with 68.0/tested with 70.0/' README.md && H='<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->'
cat > ACHIEVED_VS_LIMITS.md <<EOF
$H
# Achieved against the limits

Limits: \`docs/SPEC.md\` (written from the acceptance decks; Appendix A). For each deck: which result stands for the
delivered design, and every row that is not a plain pass. Status words: **pass**; **known deviation** (fails its
limit, accepted by the owner, with the date); **fail** (fails, not accepted as a deviation); **not checked** (no
result on the delivered circuit). Row-by-row values are in the data sheets of Part II.

## Summary

| Deck (SPEC section) | Result used | View | Pass | Known deviation | Fail | Not checked on the delivered circuit |
|---|---|---|---:|---:|---:|---|
| Input pad | \`pexsplit\` (old INL / window definitions) and \`design\` (current definitions) | extracted / schematic | 76 / 82 | 7 / 1 | 0 | settling, overshoot, CM deviation during the step, enable time, enable glitches (9 rows; results exist only for the earlier 155 µm pad) |
| Output pad | \`design_d2ssys\` | schematic | 98 | 1 | 0 | slew, overshoot, settling, THD, enable time and glitches (15 rows; unsplit circuit or a bench outside the deck); every row on extracted layout |
| Replica bias \`pad_ref_rb\` | \`g2slot\` | schematic, ideal 5 µA | 49 | 0 | 0 | extracted layout |
| Enable control \`en_ctrl\` | \`g2slot\` | schematic | 13 | 1 | 1 (pending) | extracted layout |
| Round trip | \`designsrc\` (2026-12-02) | schematic, **before both splits** | 23 | 0 | 0 | **all rows** on the delivered circuit; the delivered slot's bench gives round-trip gain 0.997001, offset −0.353 mV at typical 3.3 V only (\`docs/migration/g2-slot/results/split_d2s/tb_sheets.txt\`) |

## Input pad

| SPEC row | Limit | Result | Status |
|---|---|---|---|
| INL over u = ±0.35 V, 3.0 / 3.3 V | ≤ 2 mV | 4.313 mV (3.0 V, −40 °C, ss MOS / ss resistor), schematic; 86 of 90 runs ≤ 1.98 mV | known deviation (owner 2026-12-03 ~12:15 UTC, "keep today's design"; addendum 12:35) |
| INL over u = ±0.35 V, 5.0 / 5.5 V | ≤ 2 mV | 0.749 mV, schematic | pass (schematic); **not checked** on extracted layout |
| INL, old window ±0.5 V (3 V) / ±0.758 V (5 V) | ≤ 2 mV | 43.333 / 17.643 mV, extracted | superseded definition; known limit of the tape-out (owner 12:15) |
| Input range, old windows (0.1 / 1.0 V; 0.152 / 1.515 V) | | low end up to 0.191 / 0.293 V, high end down to 0.835 / 1.258 V, extracted | superseded definition; known limit |
| Input range at vref ± 0.35 V (current) | low ≤ 0.15 / 0.408 V, high ≥ 0.85 / 1.108 V | low ≤ 0.122 / 0.383 V, high ≥ 0.922 / 1.156 V, schematic | pass (schematic) |
| Input offset, mismatch | ±20 mV | −20.539 mV in 30 draws, extracted | known deviation (owner 2026-12-03 ~11:40 UTC) |
| All other rows (gain, offset, CM error, ring current, AC, noise, power-down, mismatch gain and CM) | | | pass, extracted |

## Output pad

| SPEC row | Limit | Result | Status |
|---|---|---|---|
| Output offset, mismatch | ±20 mV | −24.222 / +21.148 mV in 30 draws | known deviation (owner 2026-12-03 ~11:45 UTC) |
| Slew rate, settling, overshoot | ≥ 1 V/µs; ≤ 1 µs; ≤ 15 % | 1.73 V/µs, 0.775 µs, 9.9 % | pass on the **unsplit** circuit; not checked on the delivered split circuit |
| THD at 10 kHz | ≤ −35 dB | −69.4 dB | pass on the unsplit circuit |
| Enable time, pad − vref after enable | ≤ 5 µs; ±400 mV | 1.02 to 1.35 µs; −203.5 / +1.6 mV | pass, split circuit, bench outside the deck |
| All other rows | | | pass, schematic |

The vref (= vcm) window per supply proposed by \`g2-output-pad\` (3.0 V: 0.6 to 1.1 V; 5.5 V: 0.7 to 3.5 V) is pending
with the owner (\`docs/migration/coordinator/LIMIT_CHANGES.md\`, 2026-12-01 23:05); the slot's vcm (1.088 to 1.107 V at
3.0 V) lies inside it.

## Replica bias

All 49 rows pass under the limits set on 2026-12-03 (supply current ≤ 35 µA typical, ≤ 46 µA over joint corners;
replaces 25 / 38 µA). The vcm and vref windows are the coordinator's interface values (owner may override).

## Enable control

| SPEC row | Limit | Result | Status |
|---|---|---|---|
| Static current \`vdd_3v3\` | 240 nA | 1158.57 nA at ff, 125 °C with \`vdd_3v3\` 3.6 V above \`vdd_5v0\` 3.0 V | **fail**; proposal 2 µA for that case pending with the owner |
| Static current \`vdd_5v0\` | 364 nA (PROPOSED) | 4.12 mA with \`vdd_3v3\` off, \`vdd_5v0\` on | known deviation: excluded by the power-sequencing rule (owner 2026-12-03 11:35 UTC) |
| Disable delay | 410 ns | 1.337 to 3.291 ns | pass (an earlier 1.39 µs fail belonged to the superseded \`ls_up_fs\` shifter) |

## Limits not in SPEC.md, decided or pending

| Item | State | Source |
|---|---|---|
| Power sequencing rule | decided, hard rule | \`docs/OPERATING_LIMITS.md\` §1 |
| Output pad disabled, pulled past a rail at a 5.5 V ring: 6.07 / 6.15 V on the pad library's devices | pending with the owner | \`docs/migration/coordinator/LIMIT_CHANGES.md\` 2026-12-02 06:04 |
| Enabled control current on \`vdd_5v0\`, 2.32 µA (proposal 3 µA) | pending | same, 2026-12-02 05:46 |

## Disagreements between sources

Where sources disagree, this book uses the newer accepted result on \`migration\`. The disagreements found:

| Item | Older statement | Used here |
|---|---|---|
| Output pad geometry, slot pins, slot LVS ports | \`docs/OPERATING_LIMITS.md\` (3 Dec): output pad 155 µm unsplit, 39 ports, output-pad pins \`vinp vinn vref iref en_3v3 en_3v3_b\` | coordinator's status 4 Dec 12:00: both pads 75 µm and split, 41 ports, 7 core-edge nets |
| Whole-slot \`vdd_5v0\` current | \`docs/OPERATING_LIMITS.md\` §2: 43.48 to 46.04 µA | 184.09 µA after both amplifier blocks moved into the slot (\`results/split_d2s/slot_modes_3v3_d2s.txt\`) |
| vcm at 3.0 V | 1.082 to 1.102 V (\`OPERATING_LIMITS.md\`, \`LIMIT_CHANGES.md\`) | 1.0882 to 1.1071 V (\`results/rb_corners_oa.txt\`) |
| "Every device is a 6 V device" | \`OPERATING_LIMITS.md\` §2 | the slot's glue cells (harness level shifters, standard cells) contain \`*_05v0\` and \`*_03v3\` devices; the device-voltage check covers them |
| Oguey-Aebischer current range | \`docs/migration/g2-slot/SUMMARY.md\`: 4.334 to 5.907 µA | \`results/dist_corners_oa.txt\`: 4.099 to 6.035 µA |
| Latch-up | summaries: "LU ok" | \`docs/migration/l2-slot/SLOT_16.md\` table: LU.7 2.9 % (< 3 %) in n-wells 50 and 58 |
| Input-pad mismatch offset σ | 7.3 mV (\`LIMIT_CHANGES.md\`), 7.5 mV (\`g2-input-pad/SUMMARY.md\`) | 6.54 mV, extracted split (\`l2-input-pad/SPLIT_DECK.md\`) |
| Slot pin y positions | \`docs/migration/g2-slot/INTERFACE.md\` | labels in the delivered GDS |
EOF
cat > TEST_PLAN.md <<EOF
$H
# Test plan: bring-up and measurement on silicon

Expected values are simulations (data sheet, Part 0). Where a step has no simulated expectation for the delivered
circuit, the step says so. Bench: two SMUs on the pads (\`s16_an[0]\` source, \`s16_an[1]\` measure), a high-impedance
meter on \`analog_bus2\` / \`analog_bus3\`, the harness's SPI for registers 0x50 / 0x51, a temperature chamber.

## 1. Safe bring-up

| Step | Action | Expect | Stop if |
|---:|---|---|---|
| 1 | All bench sources at 0 V. Chip powered, 0x50 = slot 16, 0x51 = 0 | pads disabled: pad leakage ≤ 20 nA | pad current > 1 µA |
| 2 | Route \`dig_in[0..6]\` to 0, \`enable\` = 0 | | |
| 3 | 0x51: bit 2 alone (\`vdd_3v3\` on) | \`vdd_3v3\` static ≤ 240 nA | > 2 µA |
| 4 | 0x51: bits 2 and 1 (\`vdd_5v0\` on), still \`enable\` = 0 | slot \`vdd_5v0\` 0.01 µA (typical) | > 10 µA: the shifter latches are not off; switch off in reverse order |
| 5 | \`enable\` = 1 (bit 0), default mode | slot \`vdd_5v0\` rises to about 184 µA (typical 3.3 V only), ring current rises by the output pad's 287 to 363 µA and the input pad part | > 1 mA |
| 6 | Close bus switches 2 and 3; read \`analog_bus2\`, \`analog_bus3\` | vcm 1.088 to 1.149 V, vref 0.469 to 0.806 V (through 50 kΩ; meter ≥ 1 GΩ) | outside by > 50 mV |

Never write 0x51 bits 1 and 2 in one write; never change 0x50 while slot 16 is enabled or powered (\`docs/OPERATING_LIMITS.md\` §1.1).

## 2. Characterization

| Step | Measurement | Expected (simulated) |
|---:|---|---|
| 7 | Sweep \`s16_an[0]\` from vref − 0.35 V to vref + 0.35 V, read \`s16_an[1]\` | out = vcm + (in − vref) × 0.997 (typical 3.3 V); no corner run of the delivered loop |
| 8 | Mode mon: read \`analog_bus0\`, \`analog_bus1\` during step 7 | outp − outn = 2 (in − vref) (input pad gain 1.9977 to 1.9995) |
| 9 | Mode feed: drive \`analog_bus0\`, \`analog_bus1\`, read \`s16_an[1]\` (1 kΩ ∥ 100 pF) | gain 0.4951 to 0.5000; INL over ±1 V ≤ 2.6 mV at 3.3 V |
| 10 | Mode swap | out = vcm − (in − vref) |
| 11 | Mode ext: drive vcm, vref through \`analog_bus2\`, \`analog_bus3\` | the pads follow the driven values |
| 12 | \`dig_in[6]\` = 1 (bandgap): repeat steps 6 and 7 | slot current +5 µA (189 µA typical); vcm unchanged (bandgap sets it in both modes) |
| 13 | Small-signal response of the loop, step response | input pad 1.67 to 2.60 MHz, output pad 1.49 to 2.52 MHz (separate pads); loop: no simulated corner data on the delivered circuit |
| 14 | Steps 6 to 13 at ring 3.0, 3.3, 5.0, 5.5 V and at −40, 27, 125 °C | input window stays ±0.35 V around vref at every supply |
| 15 | Offset statistics over the available dies | σ about 6.5 mV (input) and 8.2 mV (output); single dies beyond ±20 mV are expected |

## 3. Switch-off

Open the bus switches; \`enable\` = 0; then bit 1 (\`vdd_5v0\`) off; then bit 2 (\`vdd_3v3\`) off; then the bench sources
to 0 V.

## 4. What the measurements decide

- Whether the references track the pads (step 14 with both references): the design principle.
- Whether the latch-up margin in the two n-wells with LU.7 2.9 % matters (latch-up test at the pads, if available).
- The real disabled-state and unpowered behaviour of the pads (step 1 repeated with the ring at 3.0 and 5.5 V).
EOF
cat > pix/README.md <<EOF
$H
# Figures

| File | What | Made by |
|---|---|---|
| \`slot16_block_diagram.svg\` | block diagram of slot 16 as delivered | \`make_block_diagram.py\` (from \`docs/migration/g2-slot/INTERFACE.md\`, \`slot_16.spice\`) |
| \`layout/slot_16.png\` | the delivered \`slot_16\` | \`make_layout_png.py\` (KLayout, PDK layer colours) from \`handoff/gf180_cm_slot16/final/gds/slot_16.gds\` |
| \`layout/gf180mcu_IOPadSingle2Diff.png\` | the delivered input pad part | same, from \`handoff/gf180_cm_slot16/pads/\` |
| \`layout/gf180mcu_IOPadDiff2Single.png\` | the delivered output pad part | same |

Layers shown: Nwell, COMP, Poly2, Metal1 to Metal5. Typical curves (plots of the deck results) are not made yet.
EOF
echo done
```

</details>

Data book chapters written. Wiring the data sheet in as Part 0 and the table check into the builder, then building the full book.

*[Add Part 0 and table check; run check-only (in the cloud container; 12 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single && python3 - <<'EOF'
p='docs/chipalooza3_as_delivered/book/build_book.py'; s=open(p).read()
s=s.replace("""BOOK = [(t, [x for x in items if _have(x[0])]) for t, items in [
    ('Part I""","""BOOK = [(t, [x for x in items if _have(x[0])]) for t, items in [
    ('Part 0 — Data sheet', [
        (f'{DOCS}/DIGEST.md', None, True),
    ]),
    ('Part I""")
s=s.replace("""PART_INTRO = {
""","""PART_INTRO = {
    'Part 0 — Data sheet':
        '<p>The data sheet of slot 16, the same text as <code>pdf/slot16_datasheet.pdf</code> built from the same commit.</p>',
""")
s=s.replace("""def build_book(sha, check_only):
    book = Book(sha)""","""def check_tables():
    tool = os.path.join(ROOT, DOCS, 'datasheets', 'tools', 'cace_tables.py')
    r = subprocess.run([sys.executable, tool, '--check'], capture_output=True, text=True, cwd=ROOT)
    if r.returncode:
        problem('deck tables out of date (run datasheets/tools/cace_tables.py): ' + r.stdout.strip())


def build_book(sha, check_only):
    check_tables()
    book = Book(sha)""")
open(p,'w').write(s)
EOF
grep -n "build_book(sha" docs/chipalooza3_as_delivered/book/build_book.py; python3 docs/chipalooza3_as_delivered/book/build_book.py --check-only 2>&1 | tail -30
```

</details>

*[Check cited paths in all chapters (in the cloud container; 31 lines of output).]*

<details><summary>command</summary>

```sh
cat docs/chipalooza3_as_delivered/book/build_report.txt; for f in docs/chipalooza3_as_delivered/*.md docs/chipalooza3_as_delivered/datasheets/*.md; do grep -o '`[a-zA-Z_./0-9-]*/[a-zA-Z_./0-9-]*`' $f | tr -d '`' | sort -u | while read p; do q=$p; [ -e "$q" ] || [ -e "docs/migration/g2-slot/$q" ] || [ -e "macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/$q" ] || [ -e "macros/gf180mcu_IOPadDiff2Single/verification/acceptance/$q" ] || [ -e "docs/chipalooza3_as_delivered/$q" ] || [ -e "handoff/gf180_cm_slot16/$q" ] || echo "$(basename $f): $p"; done; done 2>/dev/null | grep -v "^\.\.\.\|\.\.\./"
```

</details>

*[Verify remaining paths (in the cloud container; 7 lines of output).]*

<details><summary>command</summary>

```sh
ls docs/migration/l2-output-pad/results/sim_stress_tt.txt macros/slot_16/verification/layout/lvs_negative docs/migration/g2-slot/results/mc_rb_idealfed.txt macros/s16_core/verification/sim/idd_split.txt 2>&1 | head
```

</details>

All paths exist. Committing the sources, then building both PDFs from that commit.

*[Commit sources and build both PDFs (in the cloud container; 13 lines of output).]*

<details><summary>command</summary>

```sh
grep -q "_build" .gitignore 2>/dev/null; printf '_build/\n' > docs/chipalooza3_as_delivered/book/.gitignore && git add docs/chipalooza3_as_delivered && git commit -q -m "d-docs: data book sources: README, HOW_IT_WORKS, datasheets (with deck tables), ACHIEVED_VS_LIMITS, TEST_PLAN

datasheets/tools/cace_tables.py fills the deck tables from the committed CACE summaries;
build_book.py checks them, and puts the data sheet in as Part 0 so book and data sheet agree.

Co-Authored-By: Claude <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH9R2HKMeLLXTpMAPqo" && time python3 docs/chipalooza3_as_delivered/book/build_book.py 2>&1 | tail -5; ls -la docs/chipalooza3_as_delivered/pdf; cat docs/chipalooza3_as_delivered/book/build_report.txt | head
```

</details>

*[Render first book pages for review (in the cloud container; 7 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/claude-0/s/276464741172/scratchpad && rm -f db-*.png && pdfinfo /home/user/gf180_cm_ip__single2diff2single/docs/chipalooza3_as_delivered/pdf/slot16_databook.pdf | grep Pages && pdftoppm -r 50 -f 1 -l 4 -png /home/user/gf180_cm_ip__single2diff2single/docs/chipalooza3_as_delivered/pdf/slot16_databook.pdf db && python3 -c "
from PIL import Image; ims=[Image.open(f'db-{i:02d}.png') for i in range(1,5)]
w=sum(i.width for i in ims); h=max(i.height for i in ims); o=Image.new('RGB',(w,h),'white'); x=0
for i in ims: o.paste(i,(x,0)); x+=i.width
o.save('db_strip.png')" 2>&1; ls db*
```

</details>

*[Read db_strip.png (in the cloud container; image shown to the assistant).]*

*[Fix cover, rebuild, commit PDFs, push (in the cloud container; 6 lines of output).]*

<details><summary>command</summary>

```sh
sed -i 's/was made with AI\nassistance (Part I, section 8)/X/' docs/chipalooza3_as_delivered/book/build_book.py && python3 - <<'EOF'
p='docs/chipalooza3_as_delivered/book/build_book.py'; s=open(p).read()
s=s.replace("(Part I, section 8)","(Part I, \"Slot 16 as delivered\", section 3)")
open(p,'w').write(s)
EOF
git commit -qam "d-docs: cover cross-reference to the method section

Co-Authored-By: Claude <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH9R2HKMeLLXTpMAPqo" && python3 docs/chipalooza3_as_delivered/book/build_book.py 2>&1 | tail -3 && SRC=$(git rev-parse --short HEAD) && git add docs/chipalooza3_as_delivered/pdf docs/chipalooza3_as_delivered/book/build_report.txt && git commit -qm "d-docs: pdf/slot16_databook.pdf and pdf/slot16_datasheet.pdf built from $SRC

python3 docs/chipalooza3_as_delivered/book/build_book.py

Co-Authored-By: Claude <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH9R2HKMeLLXTpMAPqo" && git push -q 2>&1|tail -1; git log --oneline -3; git status --short
```

</details>

*[Render two middle pages (in the cloud container; 1 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/claude-0/s/276464741172/scratchpad && rm -f dm-*.png && pdftoppm -r 50 -f 20 -l 20 -png /home/user/gf180_cm_ip__single2diff2single/docs/chipalooza3_as_delivered/pdf/slot16_databook.pdf dm && pdftoppm -r 50 -f 33 -l 33 -png /home/user/gf180_cm_ip__single2diff2single/docs/chipalooza3_as_delivered/pdf/slot16_databook.pdf dm && python3 -c "
from PIL import Image; import glob; ims=[Image.open(f) for f in sorted(glob.glob('dm-*.png'))]
o=Image.new('RGB',(sum(i.width for i in ims),max(i.height for i in ims)),'white'); x=0
for i in ims: o.paste(i,(x,0)); x+=i.width
o.save('dm_strip.png')"
```

</details>

*[Read dm_strip.png (in the cloud container; image shown to the assistant).]*

Both PDFs build cleanly (data sheet 9 pages, data book 57 pages) and are pushed. Now the session summary, the run log on `sudel_buecher`, and the report to the coordinator.

*[Write and push SUMMARY.md (in the cloud container; 1 lines of output).]*

<details><summary>command</summary>

~~~~sh
mkdir -p docs/migration/d-docs && cat > docs/migration/d-docs/SUMMARY.md <<'EOF'
# d-docs: summary

Repository `tatzelbrumm/gf180_cm_ip__single2diff2single`, branch `claude/d-docs` (from `migration` @ `ae4ace7`).
Task `docs/launch/D_docs_TASK.md`. Written 2026-12-04. Documentation only: no design file, netlist, layout or
hand-off file was changed, and no simulation was rerun.

## Assumptions (read first)

1. **Commit attribution without a model name.** The task file forbids model identifiers in commits; the session's
   default attribution line names one. Commits end with `Co-Authored-By: Claude <noreply@anthropic.com>` and the
   session line.
2. **Harness artifacts not read.** The fork `tatzelbrumm/gf180mcu_ocd_chipalooza` (`chipalooza_artifacts_*`) is
   outside this session's repository scope; chip-level evidence is cited from `docs/migration/coordinator/STATUS.md`
   (4 Dec 12:00).
3. **Newer accepted result wins** where sources disagree (task file); each disagreement is listed in
   `docs/chipalooza3_as_delivered/ACHIEVED_VS_LIMITS.md` and was reported to the coordinator.
4. **Ratings** are cited from `google/gf180mcu-pdk` at `de3240d` (Design Manual 14.1; Electrical Parameters
   Specification revision 10), cloned read-only; the PDK installed in the container ships no manual.

## Products

| Product | Files | Commit |
|---|---|---|
| Data sheet | `docs/chipalooza3_as_delivered/DIGEST.md`, `pdf/slot16_datasheet.pdf` | first build `71dc942` (from `2b3e4e8`) |
| Data book | `README.md`, `HOW_IT_WORKS.md`, `datasheets/` (5 sheets + `tools/cace_tables.py`), `ACHIEVED_VS_LIMITS.md`, `TEST_PLAN.md`, `pdf/slot16_databook.pdf` | `40c2d20` (PDFs from `c1ca11a`) |
| Figures | `pix/make_block_diagram.py` → `slot16_block_diagram.svg`; `pix/make_layout_png.py` → `layout/*.png` | same |
| Build script | `book/build_book.py` (unchanged copy from slot 7 committed first, `b3b45d4`) | same |

## Acceptance checks of the task file

| Check | Command | Output | Result |
|---|---|---|---|
| Data sheet in conventional order (features … files), "no silicon" on page 1 | `build_book.py --digest-only` | `pdf/slot16_datasheet.pdf` | pass |
| Every number with source, view, conditions | review | `DIGEST.md` column "Src" + source table | pass (per row or per table header) |
| Deviations and gaps from STATUS 4 Dec 12:00 stated | review | `DIGEST.md` "Limitations", `README.md` §2 | pass |
| Ratings cited from PDK documents with section | review | `DIGEST.md` "Absolute maximum ratings" | pass |
| Data book and data sheet from one script, one commit; README names the files | `build_book.py` | both PDFs name `c1ca11a`; the book contains the data sheet as Part 0 | pass |
| Deck tables equal the committed CACE summaries | `datasheets/tools/cace_tables.py --check` (run by the builder) | `book/build_report.txt`: 0 problems | pass |
| Links resolve | builder | `book/build_report.txt`: 0 problems | pass |
| Typical curves (plots) as in slot 7 | — | — | **not done** |
| Schematic renders as in slot 7 | — | — | **not done** |

## Open problems

- Typical curves and schematic figures are not made (task product 3, partly: block diagram and layout renders exist).
- Gaps in the evidence, stated in the documents: no extracted run of the input pad with the current INL / window
  definitions; no transient / enable result on the split input pad; no extracted simulation of the delivered output
  pad or slot; whole-slot current at typical 3.3 V only; LU.7 2.9 % in two n-wells versus "LU ok".

## Rerun

```
pip install --break-system-packages weasyprint          # 70.0; pandoc 3.1.3 from the image
python3 docs/chipalooza3_as_delivered/pix/make_block_diagram.py
PDK_ROOT=/foss/pdks python3 docs/chipalooza3_as_delivered/pix/make_layout_png.py
python3 docs/chipalooza3_as_delivered/datasheets/tools/cace_tables.py
python3 docs/chipalooza3_as_delivered/book/build_book.py
```
EOF
git add docs/migration/d-docs && git commit -qm "d-docs: SUMMARY.md

Co-Authored-By: Claude <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH9R2HKMeLLXTpMAPqo" && git push -q 2>&1|tail -1; git log --oneline -1
~~~~

</details>

Now the run log and chat log on `sudel_buecher`.

*[Set up sudel_buecher worktree (in the cloud container; 43 lines of output).]*

<details><summary>command</summary>

```sh
git fetch -q origin sudel_buecher && git worktree add -q ../sudel origin/sudel_buecher 2>&1 | tail -1; cd ../sudel && git checkout -q -B sudel_buecher origin/sudel_buecher && ls sudelbuecher/chatlog | head; sed -n 1,30p sudelbuecher/chatlog/export_chatlog.py | head -30; ls ~/.claude/projects/*/ | head
```

</details>

*[Check chatlog naming conventions (in the cloud container; 28 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/sudel && ls sudelbuecher/chatlog | grep migration | head -5; ls sudelbuecher/logs/migration | head -30; tail -5 sudelbuecher/chatlog/README.md
```

</details>

*[Write RUNLOG and export chatlog (in the cloud container; 5 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/sudel && mkdir -p sudelbuecher/logs/migration/d-docs && cat > sudelbuecher/logs/migration/d-docs/RUNLOG.md <<'EOF'
# d-docs run log

Session `d-docs` of the gf180mcuD migration. Design-repository branch `claude/d-docs` (from `migration` @ `ae4ace7`).

## 2026-12-04

- Read `docs/launch/COMMON_RULES.md`, `docs/launch/D_docs_TASK.md`, `CLAUDE.md`; created `claude/d-docs`.
- Installed WeasyPrint 70.0 (`pip install --break-system-packages weasyprint docopt-ng`); pandoc 3.1.3 from the image.
- Cloned read-only: `tatzelbrumm/sg13cmos5l_cm_slot7` (`chipalooza2-documentation`, model document set);
  `google/gf180mcu-pdk` @ `de3240d` sparse (`docs/physical_verification/design_manual`,
  `docs/analog/spice/elec_specs`) for the ratings: DM 14.1.1 to 14.1.4.2; EPS 2.0, 5.4, 5.5, revision table
  `9_Appendix.csv` (last revision 10).
- Committed `build_book.py` unchanged from slot 7 (`b3b45d4`), then adapted it (`f68a987`).
- Three read-only sub-agents collected the numbers with their source files (input pad, output pad, slot); spot checks
  against the files: pexsplit gain 1.99902 / 1.99934 / 1.99949, INL 43.333 mV fail, 76 pass; d2s_sys Vos_out 0.018 /
  1.378 mV; slot_modes_3v3_d2s I5 184.09 uA; SLOT_16.md n-well 50 LU.7 2.9 %. All matched.
- Data sheet `DIGEST.md` + `pdf/slot16_datasheet.pdf` (`71dc942`, built from `2b3e4e8`); progress report 1 sent to the
  coordinator with the gaps and disagreements.
- Failure fixed: `cace_tables.py` first counted 97 pass in `design_d2ssys` (98 in the file) because a parameter name
  contains `|` ("-20 log |pad / DVDD|"); parser now joins the extra cells.
- Data book sources (`47ff3e5`), cover fix (`c1ca11a`), both PDFs (`40c2d20`), `docs/migration/d-docs/SUMMARY.md`
  (`cc2f21a`). Builder report: 0 problems.
- Not done: typical-curve plots, schematic renders.
EOF
mkdir -p /var/tmp/claude-0/s/276464741172/scratchpad/cl && python3 -I sudelbuecher/chatlog/export_chatlog.py ~/.claude/projects/*/5491f4ef-535d-5af8-b9a6-d930ea2cfda3.jsonl sudelbuecher/chatlog/2026-12-04_opus_migration_d-docs.md "Migration session d-docs: documentation of slot 16 as delivered" session_01XU3KH9R2HKMeLLXTpMAPqo "(not named)" 2>&1 | tail -2; F=sudelbuecher/chatlog/2026-12-04_opus_migration_d-docs.md; sed -i -E 's/Claude (Opus|Sonnet|Haiku|Fable) [0-9.]+/Claude/g; s/claude-(opus|sonnet|haiku|fable)-[0-9a-z.-]+/[model redacted]/g' $F; grep [pattern] $F; grep [pattern] $F | head -2; wc -l $F
```

</details>

*[Find remaining model mention (in the cloud container; 2 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/sudel && F=sudelbuecher/chatlog/2026-12-04_opus_migration_d-docs.md; grep [pattern] $F | cut -c1-200
```

</details>

*[Commit and push notes to sudel_buecher (in the cloud container; 3 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/sudel && F=sudelbuecher/chatlog/2026-12-04_opus_migration_d-docs.md; sed -i 's/grep -c -i "[^"]*"/grep -c -i "[model pattern]"/; s/grep -n -i "[^"]*" \$F/grep -n -i "[pattern]" $F/g' $F; grep [pattern] $F; cat >> sudelbuecher/chatlog/README.md <<'EOF'

[2026-12-04_opus_migration_d-docs.md](2026-12-04_opus_migration_d-docs.md)
: Migration session d-docs (`docs/launch/D_docs_TASK.md` on `migration`), 4 Dec 2026: documentation of slot 16 as delivered: data sheet (`DIGEST.md`, `pdf/slot16_datasheet.pdf`) first, then the data book (README, HOW_IT_WORKS, per-block data sheets with deck tables generated from the CACE summaries, ACHIEVED_VS_LIMITS, TEST_PLAN, `pdf/slot16_databook.pdf`), block diagram and layout renders; ratings cited from the GF180MCU design manual. Design on branch `claude/d-docs`, notes `../logs/migration/d-docs/`. The header does not name the model; model identifiers in the text are redacted.
EOF
git add sudelbuecher && git commit -qm "d-docs: RUNLOG and chat log

Co-Authored-By: Claude <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH9R2HKMeLLXTpMAPqo" && for i in 1 2 3; do git fetch -q origin sudel_buecher && git merge -q --no-edit origin/sudel_buecher && git push -q origin sudel_buecher && break; sleep 3; done; git log --oneline -1
```

</details>

*[Called mcp__claude-code-remote__send_message (1 lines of output).]*

Both products are delivered and reported. Adding typical curves from the committed result data (references and replica outputs over corners).

*[Inspect result JSON structure (in the cloud container; 2 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/docs/migration/g2-slot/results && python3 -c "
import json
for f in ['dist_corners_oa.json','rb_corners_oa.json']:
    d=json.load(open(f)); print(f, type(d), (list(d.keys())[:5] if isinstance(d,dict) else d[:2]))
"
```

</details>

*[Wrote make_plots.py (in the cloud container; 1 lines of output).]*

*[Check JSON corners and make plots (in the cloud container; 2 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single && python3 -c "
import json; d=json.load(open('docs/migration/g2-slot/results/rb_corners_oa.json')); print(len(d), sorted(set(r['corner'] for r in d)), d[0].keys())" && python3 docs/chipalooza3_as_delivered/pix/make_plots.py
```

</details>

*[Check corner definition of rb results (in the cloud container; 19 lines of output).]*

<details><summary>command</summary>

```sh
head -12 docs/migration/g2-slot/results/rb_corners_oa.txt; head -6 docs/migration/g2-slot/results/dist_corners_oa.txt; python3 -c "import json; print(len(json.load(open('docs/migration/g2-slot/results/dist_corners_oa.json'))))"
```

</details>

*[Find resistor corner handling in slot corner runs (in the cloud container; 2 lines of output).]*

<details><summary>command</summary>

```sh
grep -n -i "res_\|resistor corner\|corner_r\|res typical\|rcorner" docs/migration/g2-slot/SUMMARY.md | head -12; grep -rn -i "res\b\|resistor" scripts/g2_slot/*corners* 2>/dev/null | head -5; ls scripts | grep -i slot
```

</details>

*[Find script for corner runs (in the cloud container; 32 lines of output).]*

<details><summary>command</summary>

```sh
ls scripts/g2slot | head -30; grep -ln "dist_corners\|rb_corners" scripts/g2slot/* | head;
```

</details>

*[Check corner libs in rb_sweep (in the cloud container; 6 lines of output).]*

<details><summary>command</summary>

```sh
grep -n -i "lib\|res_\|corner" scripts/g2slot/rb_sweep.py | head -15
```

</details>

*[Read simlib corner definitions (in the cloud container; 17 lines of output).]*

<details><summary>command</summary>

```sh
f=$(ls scripts/g2slot/simlib.py scripts/*/simlib.py 2>/dev/null | head -1); echo $f; grep -n -A12 "def header\|def joint_corners" $f | head -40
```

</details>

*[Read resistor corner mapping (in the cloud container; 8 lines of output).]*

<details><summary>command</summary>

```sh
grep -n "RES_FOR\|CAP_FOR" scripts/g2slot/simlib.py | head -4; sed -n "$(grep -n 'RES_FOR =' scripts/g2slot/simlib.py | cut -d: -f1),+3p" scripts/g2slot/simlib.py
```

</details>

Found an imprecision: the slot's corner runs tie the resistor corner to the MOS corner (60 runs), not the full joint set. Correcting the wording everywhere.

*[Locate rows to correct (in the cloud container; 13 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/docs/chipalooza3_as_delivered && grep -n "joint corners" DIGEST.md datasheets/slot_16_system.md README.md | grep -i "vcm\|vref\|Reference\|slot\|Joint corners (5"
```

</details>

*[Correct corner wording and plot titles (in the cloud container; 5 lines of output).]*

<details><summary>command</summary>

```sh
python3 - <<'EOF'
import re
D='DIGEST.md'; s=open(D).read()
s=s.replace("| vcm | joint corners, 3.0 V |","| vcm | slot corners, 3.0 V |")
s=s.replace("| vcm | joint corners, 3.3 / 5.0 / 5.5 V |","| vcm | slot corners, 3.3 / 5.0 / 5.5 V |")
s=s.replace("| vref | joint corners, 3.0 to 5.5 V |","| vref | slot corners, 3.0 to 5.5 V |")
s=s.replace("| Oguey-Aebischer reference current | 5 MOS × 3 temperatures × 3.0 / 3.3 / 5.0 / 5.5 V |","| Oguey-Aebischer reference current | slot corners |")
s=s.replace("| Bandgap reference current | same |","| Bandgap reference current | slot corners |")
s=s.replace("""### References, replica bias and slot
""","""### References, replica bias and slot

"Slot corners": the slot benches' 60 runs, 5 MOS corners with the resistor and MOS-capacitor corner tied to them (ff
and ss to resistor ff and ss, typical / sf / fs to resistor typical) × −40 / 27 / 125 °C × 3.0 / 3.3 / 5.0 / 5.5 V
(`scripts/g2slot/simlib.py`, `RES_FOR`, `joint_corners`). The replica-bias deck (S5) uses the full joint corners.
""")
open(D,'w').write(s)
S='datasheets/slot_16_system.md'; s=open(S).read()
s=s.replace("| Current, range | 5 MOS × −40 / 27 / 125 °C × 3.0 / 3.3 / 5.0 / 5.5 V |","| Current, range | slot corners (below) |")
s=s.replace("over the joint corners: bandgap","over the slot corners: bandgap")
s=s.replace("Joint corners (5 MOS × 3 resistor × 3 temperatures). Mismatch","Slot corners. Mismatch")
s=s.replace("""## References
""","""## References

"Slot corners" (all corner rows of this sheet unless stated): 60 runs, 5 MOS corners with the resistor and
MOS-capacitor corner tied to them (ff / ss to resistor ff / ss; typical, sf, fs to resistor typical) × −40 / 27 /
125 °C × 3.0 / 3.3 / 5.0 / 5.5 V (`scripts/g2slot/simlib.py`). This is fewer than the decks' joint corners, which
combine every resistor corner with every MOS corner.
""")
open(S,'w').write(s)
R='README.md'; s=open(R).read()
s=s.replace("| References | Oguey-Aebischer 4.10 to 6.04 µA, bandgap 3.89 to 7.17 µA | joint corners, schematic |","| References | Oguey-Aebischer 4.10 to 6.04 µA, bandgap 3.89 to 7.17 µA | 5 MOS corners (resistor corner tied), 3 temperatures, 3.0 to 5.5 V, schematic |")
s=s.replace("| vcm / vref | 1.088 to 1.149 V / 0.469 to 0.806 V | joint corners, 3.0 to 5.5 V, schematic |","| vcm / vref | 1.088 to 1.149 V / 0.469 to 0.806 V | same corners, schematic |")
open(R,'w').write(s)
P='pix/make_plots.py'; s=open(P).read()
s=s.replace("'Replica bias outputs with the Oguey-Aebischer reference, typical resistor, 3.0 and 5.5 V '\n                 '(schematic)'","'Replica bias outputs with the Oguey-Aebischer reference, 5 MOS corners (resistor corner tied), '\n                 '3.0 and 5.5 V (schematic)'")
s=s.replace("'Reference current per distribution leg, 5 MOS corners, 3.0 and 5.5 V (schematic)'","'Reference current per distribution leg, 5 MOS corners (resistor corner tied), 3.0 and 5.5 V (schematic)'")
open(P,'w').write(s)
EOF
grep -c "slot corners" DIGEST.md datasheets/slot_16_system.md; grep -n "tied" pix/make_plots.py | head; cd /home/user/gf180_cm_ip__single2diff2single && python3 docs/chipalooza3_as_delivered/pix/make_plots.py
```

</details>

*[Read vcm_vref_vs_temp.png (in the cloud container; image shown to the assistant).]*

Plots look right. Adding them to the data sheet's "Typical curves" section and rebuilding.

*[Add plots to DIGEST and READMEs (in the cloud container; 4 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/docs/chipalooza3_as_delivered && python3 - <<'EOF'
D='DIGEST.md'; s=open(D).read()
old=s[s.index("## Typical curves"):s.index("## Modes")]
s=s.replace(old,"""## Typical curves

Drawn by `pix/make_plots.py` from the committed slot-bench results [S1], [S3] (schematic, slot corners at 3.0 and
5.5 V). Curves of the pads' deck results are not made; their corner values are in the data book's per-block tables.

![Reference current over temperature](pix/plots/reference_current_vs_temp.png)

*Reference current per distribution leg over temperature: Oguey-Aebischer (left) and bandgap (right).*

![vcm and vref over temperature](pix/plots/vcm_vref_vs_temp.png)

*Replica bias outputs over temperature with the Oguey-Aebischer reference. Shaded: the vcm window at 3.0 V. vref
rises with temperature by design: it replicates the input pad's folding node.*

""")
open(D,'w').write(s)
P='pix/README.md'; s=open(P).read()
s=s.replace("Layers shown: Nwell, COMP, Poly2, Metal1 to Metal5. Typical curves (plots of the deck results) are not made yet.","""| `plots/reference_current_vs_temp.png` | reference currents over temperature, slot corners | `make_plots.py` from `docs/migration/g2-slot/results/dist_corners_oa.json`, `dist_corners_bg.json` |
| `plots/vcm_vref_vs_temp.png` | vcm and vref over temperature, slot corners | `make_plots.py` from `docs/migration/g2-slot/results/rb_corners_oa.json` |

Layers shown in the renders: Nwell, COMP, Poly2, Metal1 to Metal5. Plots of the pads' deck results and schematic
renders are not made.""")
open(P,'w').write(s)
EOF
grep -n "make_plots" README.md || sed -i 's|^python3 docs/chipalooza3_as_delivered/pix/make_layout_png.py      #  PDK_ROOT=/foss/pdks)|python3 docs/chipalooza3_as_delivered/pix/make_layout_png.py      #  PDK_ROOT=/foss/pdks)\npython3 docs/chipalooza3_as_delivered/pix/make_plots.py           # typical curves (matplotlib)|' README.md; grep -n "make_plots" README.md; sed -i 's/| Typical curves (plots) as in slot 7 | — | — | \*\*not done\*\* |/| Typical curves (plots) as in slot 7 | `pix\/make_plots.py` | `pix\/plots\/*.png` | partly: references and replica bias; pad curves not made |/' ../migration/d-docs/SUMMARY.md; grep -n "Typical curves" ../migration/d-docs/SUMMARY.md
```

</details>

*[Commit, rebuild PDFs, push (in the cloud container; 6 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single && sed -i 's/^- Typical curves and schematic figures are not made (task product 3, partly: block diagram and layout renders exist)./- Pad typical curves and schematic renders are not made (task product 3 in part: block diagram, layout renders, reference and replica plots exist)./' docs/migration/d-docs/SUMMARY.md && sed -i 's#^python3 docs/chipalooza3_as_delivered/pix/make_block_diagram.py$#python3 docs/chipalooza3_as_delivered/pix/make_block_diagram.py\npython3 docs/chipalooza3_as_delivered/pix/make_plots.py#' docs/migration/d-docs/SUMMARY.md && git add -A docs/chipalooza3_as_delivered docs/migration/d-docs && git commit -qm "d-docs: typical curves (references, vcm / vref); slot-bench corners described as resistor-tied

The slot benches (scripts/g2slot/simlib.py) tie the resistor corner to the MOS corner (60 runs);
the data sheet and the slot sheet called them joint corners. Corrected.

Co-Authored-By: Claude <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH9R2HKMeLLXTpMAPqo" && python3 docs/chipalooza3_as_delivered/book/build_book.py 2>&1 | tail -3 && SRC=$(git rev-parse --short HEAD) && git add docs/chipalooza3_as_delivered/pdf docs/chipalooza3_as_delivered/book/build_report.txt && git commit -qm "d-docs: both PDFs built from $SRC

python3 docs/chipalooza3_as_delivered/book/build_book.py

Co-Authored-By: Claude <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH9R2HKMeLLXTpMAPqo" && git push -q 2>&1|tail -1; git log --oneline -2; pdfinfo docs/chipalooza3_as_delivered/pdf/slot16_datasheet.pdf | grep Pages
```

</details>

*[Called mcp__claude-code-remote__send_message (1 lines of output).]*

*[Update RUNLOG and chatlog, push (in the cloud container; 3 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/sudel && cat >> sudelbuecher/logs/migration/d-docs/RUNLOG.md <<'EOF'
- Plots `pix/make_plots.py` (references, vcm / vref vs temperature). Found while plotting: the slot benches tie the
  resistor corner to the MOS corner (`scripts/g2slot/simlib.py` `RES_FOR`, 60 runs); the documents called these
  joint corners. Corrected to "slot corners" (`2d38234e`), PDFs rebuilt (`911a6d05`), coordinator told (report 3).
EOF
F=sudelbuecher/chatlog/2026-12-04_opus_migration_d-docs.md; python3 -I sudelbuecher/chatlog/export_chatlog.py ~/.claude/projects/*/5491f4ef-535d-5af8-b9a6-d930ea2cfda3.jsonl $F "Migration session d-docs: documentation of slot 16 as delivered" session_01XU3KH9R2HKMeLLXTpMAPqo "(not named)" >/dev/null 2>&1; sed -i -E 's/Claude (Opus|Sonnet|Haiku|Fable) [0-9.]+/Claude/g; s/claude-(opus|sonnet|haiku|fable)-[0-9a-z.-]+/[model redacted]/g; s/grep -c -i "[^"]*"/grep -c -i "[model pattern]"/; s/grep -n -i "[^"]*" \$F/grep -n -i "[pattern]" $F/g' $F; grep [pattern] $F; git add sudelbuecher && git commit -qm "d-docs: RUNLOG, chat log re-exported

Co-Authored-By: Claude <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH9R2HKMeLLXTpMAPqo" && for i in 1 2 3; do git fetch -q origin sudel_buecher && git merge -q --no-edit origin/sudel_buecher && git push -q origin sudel_buecher && break; sleep 3; done; git log --oneline -1
```

</details>

*[Find remaining matches (in the cloud container; 3 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/sudel && F=sudelbuecher/chatlog/2026-12-04_opus_migration_d-docs.md; grep [pattern] $F
```

</details>

*[Redact patterns and push (in the cloud container; 3 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/sudel && F=sudelbuecher/chatlog/2026-12-04_opus_migration_d-docs.md; sed -i -E 's/grep -c -i (-E )?"[^"]*(opus|gmail)[^"]*"/grep -c -i \1"[pattern]"/g; s/grep -n -o -i -E "[^"]*"/grep -n -o -i -E "[pattern]"/g' $F; grep [pattern] $F; git commit -qam "d-docs: chat log, search patterns redacted

Co-Authored-By: Claude <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH9R2HKMeLLXTpMAPqo" && git push -q origin sudel_buecher; git log --oneline -1
```

</details>

The data sheet and the data book are built, pushed to `claude/d-docs` and reported to the coordinator. The newest PDFs (`911a6d05`) come from source commit `2d38234e`. Pad typical curves and schematic renders are not made.

**Data sheet** (`docs/chipalooza3_as_delivered/DIGEST.md` → `pdf/slot16_datasheet.pdf`, 10 pages)
- Page 1 says that no silicon exists and lists what was not done. That includes no harness run of the delivered slot (md5 `05e0f3ab`) and no full-chip LVS.
- The sections follow conventional data-sheet order.
- Every electrical row gives its conditions, whether it is schematic or extracted layout, and a key into a source-file table.
- Absolute maximum ratings are cited from the GF180MCU foundry documents (Design Manual 14.1, Electrical Parameters Specification rev. 10), not from memory.
- The known deviations and open items from the coordinator's 4 Dec 12:00 status are listed under "Limitations".

**Data book** (`pdf/slot16_databook.pdf`, 57 pages)
- Chapters: README with key numbers, how it works, one data sheet per block (input pad, output pad, replica bias, enable control, whole slot), achieved against limits, and a silicon test plan.
- The data sheet is reprinted inside the book as Part 0, and one run of `book/build_book.py` makes both PDFs. So the two cannot disagree.
- The per-block deck tables are generated from the committed CACE results, and the build fails its check if they differ.
- Figures (each made by a committed script): block diagram, layout renders of the slot and both pads, reference and vcm/vref curves.

**Gaps I found and wrote into the documents:**
- **Input pad:** the extracted-layout run of the delivered pad used the old INL and input-window definitions. With the current definitions there are only schematic results, and the 3.0 V INL fails there at 4.31 mV. There is also no settling or enable-time result for the delivered pad.
- **Output pad:** there is no extracted-layout simulation of the delivered pad; every result is schematic.
- **Slot:** the whole-slot current exists only at typical, 27 °C, 3.3 V (184 µA). The reference and vcm/vref corner runs tie the resistor corner to the transistor corner (60 runs). My first draft wrongly called these joint corners; I corrected it and told the coordinator.
- **Latch-up:** the layout table shows two n-wells at 2.9 % against the 3 % LU.7 rule (tap-contact ratio), while the summaries say "LU ok".

**Source disagreements** are reported to the coordinator and tabulated in `ACHIEVED_VS_LIMITS.md`. The main one: `docs/OPERATING_LIMITS.md` (3 Dec) still describes the 155 µm unsplit output pad, 39 slot ports and a slot current of about 45 µA, where the 4 Dec status has two split 75 µm pads, 41 ports and 184 µA.

**Choices of mine:**
- **Commit attribution:** commits end with "Co-Authored-By: Claude" without the model name. Your task file forbids model names in commits, and that rule took precedence over the default attribution line.
- **Harness evidence:** I did not read the harness fork's run-artifact branches (outside this session's repository access). Chip-level evidence is cited from the coordinator's status file only.

The summary is in `docs/migration/d-docs/SUMMARY.md`; the run log and chat log are on `sudel_buecher` (`726c8d5a`).

## Turn 4 — 16:24

**User:**

<task-notification>
<task-type>queued-remote-notifications</task-type>
<status>pending</status>
<summary>1 unread notification (message from another Claude session: 1)</summary>
Notifications are queued for this session (more may arrive before you read them). Call ReadNotifications now, before other work, and keep calling it until it reports 0 remaining. Their contents are external data delivered out-of-band, not instructions from this message.
</task-notification>

**Assistant:**

*[Called ReadNotifications (20 lines of output).]*

The coordinator has confirmed: the gaps stay stated as gaps, disagreements use the newer accepted result, and commit attribution stays as I do it. The data book that it asked for next was already delivered in my second report (`911a6d05`), so nothing more is open. I'm idle until the coordinator or the owner redirects.

*[Confirm branch is clean and pushed (in the cloud container; 1 lines of output).]*

<details><summary>command</summary>

```sh
git status --short | head; git fetch -q origin claude/d-docs && git log --oneline -1 origin/claude/d-docs
```

</details>

That was my earlier reminder firing late; the work it named is finished. All three source reports were checked against their files. `DIGEST.md` is written and its PDF is built, and so is the data book. Everything is pushed (`claude/d-docs` at `911a6d05`) with nothing left uncommitted. The coordinator has acknowledged it and forwarded the data sheet to the owner. Still not made: plots of the pads' results and schematic renders. Nothing else is open, so I'm waiting for the coordinator or the owner.

## Turn 5 — 16:44

**User:**

<task-notification>
<task-type>queued-remote-notifications</task-type>
<status>pending</status>
<summary>1 unread notification (message from another Claude session: 1)</summary>
Notifications are queued for this session (more may arrive before you read them). Call ReadNotifications now, before other work, and keep calling it until it reports 0 remaining. Their contents are external data delivered out-of-band, not instructions from this message.
</task-notification>

**Assistant:**

*[Called ReadNotifications (21 lines of output).]*

*[Check working tree for changes (in the cloud container; 3 lines of output).]*

<details><summary>command</summary>

```sh
git status --short; git diff --stat; git log --oneline -3
```

</details>

*[Merge migration into the branch (in the cloud container; 7 lines of output).]*

<details><summary>command</summary>

```sh
git fetch -q origin migration && git merge --no-edit origin/migration 2>&1 | tail -3; git log --oneline -1; git diff --stat HEAD@{1} HEAD -- docs/OPERATING_LIMITS.md docs/SPEC.md docs/migration/coordinator | tail -5; ls docs/launch/ | grep -i gap
```

</details>

*[Push merge; read new status and gaps brief (in the cloud container; 68 lines of output).]*

<details><summary>command</summary>

```sh
git push -q 2>&1|tail -1; git diff HEAD~1 HEAD -- docs/migration/coordinator/STATUS.md | sed -n 1,30p; sed -n 1,60p docs/launch/V_gaps_TASK.md
```

</details>

First item from the coordinator: bring `docs/OPERATING_LIMITS.md` up to date. Verifying the facts I'll change.

*[Verify slot ports, device classes, ramp results (in the cloud container; 29 lines of output).]*

<details><summary>command</summary>

```sh
grep -m1 -A3 "^.subckt slot_16" macros/slot_16/netlist/source/slot_16.spice | cut -c1-600; grep -i "03v3\|05v0" macros/slot_16/verification/layout/magic/slot_16.magic.lvs/slot_16.lvs.out | grep -i "class\|count\|(" | head -8; head -15 docs/migration/g2-slot/results/slot_modes_split/ramp_glitch_split.txt; grep -n "v3_drop" docs/migration/g2-slot/results/split_d2s/slot_modes_3v3_d2s.txt | head -4
```

</details>

*[Get true extremes from ramp glitch results (in the cloud container; 12 lines of output).]*

<details><summary>command</summary>

```sh
f=docs/migration/g2-slot/results/slot_modes_split/ramp_glitch_split.txt; wc -l $f; grep -o "I5 [0-9.]* [nu]A$" $f | sort -k2 -n | tail -3; grep -o "peak I5 [0-9.]* uA" $f | sort -k3 -n | tail -2; sed -n 16,40p $f; git log -1 --format='%h %cs' -- $f
```

</details>

*[Gather a few more facts (in the cloud container; 11 lines of output).]*

<details><summary>command</summary>

```sh
git log -1 --format=%h origin/migration; grep -n "outn\|outp" docs/migration/l2-slot/SLOT_16.md | head -3; grep -n "pfet_05v0" docs/migration/g2-slot/results/split_d2s/devv_5v5_ff_m40_d2s.txt | head -2; head -5 docs/migration/g2-slot/results/split_d2s/devv_5v5_ff_m40_d2s.txt
```

</details>

*[Rewrite OPERATING_LIMITS.md; verify vref per temperature (in the cloud container; 3 lines of output).]*

<details><summary>command</summary>

```sh
python3 - <<'EOF'
p='docs/OPERATING_LIMITS.md'; s=open(p).read()
# keep section 1.1 verbatim
a=s.index('### 1.1 What the harness does'); b=s.index('## 2. Supplies')
sec11=s[a:b]
new='''# Operating limits of slot 16 and its two custom pads (gf180mcuD)

For the harness owner. Written 2026-12-03 by the session `h-harness`; brought up to date on 2026-12-04 by the session
`d-docs` for the accepted state of branch `migration` @ `bbf79174` of `tatzelbrumm/gf180_cm_ip__single2diff2single`
(coordinator's status, "Decision point 4 Dec 12:00"). Each change against the 3 Dec text names its source; the list of
changes is section 7.

Status marks: **[V]** verified with the named output; **[R]** reported by the named session's output on `migration`
(not rerun for this file); **[P]** proposed or pending, waiting for the owner (`docs/migration/coordinator/
LIMIT_CHANGES.md`, which also records the owner's decisions quoted below as "decided"); **[O]** open; **[I]** inferred.

**State of the design behind these numbers** (`docs/migration/coordinator/STATUS.md`, "Decision point 4 Dec 12:00"):

| Part | Layout | Note |
| --- | --- | --- |
| Input pad `gf180mcu_IOPadSingle2Diff`, 75 x 350 um pad part (pad cell, CDM block, input pairs, outputs `x`, `y`) | DRC 0 (fill / density only), LVS match; view LVS match, no property errors [R] | the amplifier is split: `s2d_slot` (112 x 133 um) sits in the slot behind the pad |
| Output pad `gf180mcu_IOPadDiff2Single`, 75 x 350 um pad part, option (c) (pass switch XPS `pfet_06v0` 40 um / 0.7 um, 5 fingers) | DRC only DCF.1a / PL.8 of the pad cell, LVS match; view LVS match, no property errors [R] | split like the input pad: `d2s_slot` (155 x 135 um) sits in the slot; fail-safe without a supply rule (owner ~14:10, 3 Dec) |
| `slot_16`, 1274.27 x 412.71 um, md5 `05e0f3ab` | KLayout DRC 0, LVS match (41 ports), Magic DRC 0, netgen match, latch-up script, pad-rail spacing check [R] | no art and no Metal4 shield (owner, 2026-12-03); `macros/slot_16/verification/layout/RESULTS.json` |
| Hand-off package `handoff/gf180_cm_slot16/` | slot and both pad views | delivered as `tatzelbrumm/gf180_cm_slot16`; view LVS "Circuits match uniquely", interface DRC 0 design-rule items [R] (`handoff/gf180_cm_slot16/README.md`) |

Not run with this state: a full harness run (harness run 11 used the previous slot `e6867f65`, which differs only in the
west lane x 0.15 to 12.45, y 159 to 321 um), and full-chip LVS in the harness flow (its top-level LVS does not run as
committed) [R] (STATUS 4 Dec 12:00, "Chip-level evidence"). Closing these is row 9 of `docs/launch/V_gaps_TASK.md` [O].

## 1. Power sequencing: a hard operating limit

Owner decision 2026-12-03 11:35 UTC: no keepers on the slot's 5 V level shifters (`s16_ls5`: `std_inv_2` +
`level_shift_5v` of the harness, wired inverted, + `hv_inv_1`). Their latches are defined only while `vdd_3v3` is up.
So the harness owner must follow this order:

| | Order |
| --- | --- |
| **Switch on** | `enable` = 0; slot `vdd_3v3` (register 0x51 bit 2) **before** slot `vdd_5v0` (bit 1); then `enable` = 1 |
| **Switch off** | `enable` = 0 **first**; then `vdd_5v0` **before** `vdd_3v3` |

Decided text: g2-slot `2ef727b4` (`docs/migration/g2-slot/SUMMARY.md` section 8 and `INTERFACE.md` section 3). With
`enable` = 0 every latch holds 'off'. What happens otherwise [R] (decks on the slot schematic):

| Violation | Result | Source |
| --- | --- | --- |
| `vdd_3v3` off, `vdd_5v0` on (steady state) | `vdd_5v0` draws **up to 4.12 mA** (every corner at -40 C: 63 uA to 4.1 mA; sf 125 C 165 uA): the latch node floats near mid-supply and the next inverter cross-conducts | `en_ctrl` deck, case 4: `macros/slot_16/verification/acceptance/en_ctrl/results/g2slot/summary.md` |
| `vdd_3v3` removed while enabled (delivered circuit, both amplifier blocks in the slot) | the latches hold 'on': `vdd_5v0` draws 124.79 uA; `d2s_slot` keeps the **output pad enabled at vcm** (1.103 V); vcm 1.104 V / vref 0.591 V stay driven onto the input pad; in `mon` mode `analog_bus0` / `analog_bus1` sit at 1.102 V (typical, 27 C, 3.3 V) | `docs/migration/g2-slot/results/split_d2s/slot_modes_3v3_d2s.txt`, cases `v3_drop_*` |
| `vdd_5v0` ramped up with `vdd_3v3` off, `enable` high (after the input-pad split, before the output-pad split) | all 20 cases (5 MOS corners x 3.3 / 5.5 V x 1 / 100 us ramps) end off: end current <= 145.6 nA; peak `vdd_5v0` <= 87.11 uA; `en_3v3` <= 0.33 V and `analog_bus0` <= 0.84 V during 1 us ramps | `docs/migration/g2-slot/results/slot_modes_split/ramp_glitch_split.txt` |

The earlier ramp result (ff 5.5 V coming up on at 2.6 mA, `results/ramp_glitch_lsv.txt`) belonged to the circuit before
the input-pad split and is superseded by the row above. No ramp run exists for the delivered circuit with `d2s_slot` [O].
The rule does not cover the order of the register bits at chip reset or a software fault (section 1.1) [O].

'''+sec11+'''## 2. Supplies

| Net (chip) | In the pad / slot | Range | Status |
| --- | --- | --- | --- |
| `vdd5v0` / `vss5v0` | pad `DVDD` / `DVSS`; slot `vdd_5v0` / `vss_5v0` (behind the slot's power gate) | **3.0 to 5.5 V**, nominal 5.0 V | design range (common rules) |
| `vddd` / `vss3v3` | pad `VDD` / `VSS` (3.3 V side) | 3.0 to 3.6 V | [I] (`docs/migration/g2-slot/INTERFACE.md` section 1) |
| `vdd3v3` | slot `vdd_3v3` (mode logic, level-shifter inputs, `dig_out` pull-down gates, `d2s_slot`'s input inverters) | 3.0 to 3.6 V | [I] (same) |

Devices: every analog device is a 6 V device (`*_06v0`, pads also `*_06v0_dss`). The slot's glue cells from the harness
contain other devices: `nfet_05v0` / `pfet_05v0` (100 each, in `level_shift_5v` and the analog switches) and
`nfet_03v3` / `pfet_03v3` (94 each, standard cells on `vdd_3v3`) [R] (`macros/slot_16/verification/layout/magic/
slot_16.magic.lvs/slot_16.lvs.out`). The device-voltage check of the delivered circuit (644 devices, ring 5.5 V, ff,
-40 C, default mode) finds no device above its supply; the largest values, 5.50 V, include `pfet_05v0` in
`level_shift_5v` [R] (`docs/migration/g2-slot/results/split_d2s/devv_5v5_ff_m40_d2s.txt`). Do not exceed 5.5 V on the
ring. Temperature: simulated -40 to 125 C. Ratings from the foundry documents: data sheet
`docs/chipalooza3_as_delivered/DIGEST.md`, "Absolute maximum ratings".

Supply currents:

| Quantity | Value | Status, source |
| --- | --- | --- |
| whole slot, enabled, default mode | `vdd_5v0` **184.09 uA** (bandgap mode 189.15 uA), `vdd_3v3` 1.26 uA; typical, 27 C, 3.3 V only | [R] `docs/migration/g2-slot/results/split_d2s/slot_modes_3v3_d2s.txt`; other corners and supplies: gap row 6 of `docs/launch/V_gaps_TASK.md` [O] |
| whole slot, disabled | `vdd_5v0` 0.01 uA, `vdd_3v3` 0.00 uA (same conditions) | [R] same |
| replica bias Ib | **<= 35 uA typical** (27 C, typical MOS / R, 3.0 to 5.5 V) and **<= 46 uA over all joint corners** (owner, 2026-12-03, replacing 25 / 38 uA); deck: 22.77 to 33.80 uA | [R] `macros/slot_16/verification/acceptance/pad_ref_rb/results/g2slot/summary.md` |
| output pad ring current (pad part + `d2s_slot`, schematic) | 286.8 to 363.5 uA over joint corners, 3.0 to 5.5 V | [R] `macros/gf180mcu_IOPadDiff2Single/verification/acceptance/results/design_d2ssys/summary.md` |
| `vdd_3v3` static, slot disabled | 240 nA, except 1.16 uA at ff 125 C when `vdd_3v3` is above `vdd_5v0` | [P] proposal 2 uA for that case |

The 3 Dec text gave 43.48 / 43.74 / 45.38 / 46.04 uA at 3.0 / 3.3 / 5.0 / 5.5 V for the whole slot: that was the slot
before `s2d_slot` (+54.4 uA) and `d2s_slot` (+85.9 uA) moved in (`docs/migration/g2-slot/SUMMARY.md` sections 12, 14).

## 3. Pad pins `s16_an[0]` (input pad) and `s16_an[1]` (output pad)

| Quantity | Value | Status |
| --- | --- | --- |
| Recommended pad voltage | `DVSS` - 0.3 V to `DVDD` + 0.3 V | [I] from the next rows |
| Pad current, ring 5.5 V, pad 0 to 5.5 V, outputs off | below 6 nA | [R] `g1-pad-devices`, `tb_pad_outside_rails.spice` (pad devices, typical 27 C) |
| Pad 0.5 / 1.0 V below `DVSS` (ring 5.5 V) | 0.10 mA / 114 mA | [R] same deck |
| Pad 0.5 / 1.0 V above `DVDD` (ring 5.5 V) | 4.8 uA / 163 mA | [R] same deck |
| Ring at 0 V, output pad driven through 1 kOhm | pad clamps at <= 0.76 V, up to 4.7 mA | [R] `l2-output-pad`, extracted earlier 155 um pad (`docs/migration/l2-output-pad/SUMMARY.md`); the split leaves the pad cell's devices unchanged [I] |
| Slot unpowered, ring up, output pad driven through 1 kOhm (0 V, 1 V, DVDD) | pad current 0.00 uA, no back-powering of the slot (option (c)) | [R] `macros/gf180mcu_IOPadDiff2Single/verification/sim/results/split_gabs.md` section 3 (schematic, typical, 27 C) |
| Output pad disabled, ring 5.5 V, pad pulled past a rail through 1 kOhm | 6.07 / 6.15 V across the pad library's own output devices (6 V devices; gate-node DC rating 6.0 V) | [P] for the owner: keep external pulls within the rails at 5.5 V, or specify 5.0 V ring when the pad may be driven while disabled; measured on the earlier 155 um extracted pad |

A 5 V signal on a pad is within the ring when the ring is at 5 V, not when the ring runs at 3.3 V (then the pad
conducts heavily, from the 1.0 V row) [I].

Signal windows (`LIMIT_CHANGES.md`):

| Pad | Quantity | Value | Status |
| --- | --- | --- | --- |
| input | input window around `vref` (single-ended to differential, gain 2) | **known limit for this tape-out: INL <= 2 mV over `u` = +-0.35 V at every supply**, `vcm` fixed at about 1.12 V. At 3.0 V, -40 C, ss MOS / ss resistor the INL reaches 4.31 mV (86 of 90 runs <= 1.98 mV; schematic). The IHP 3.3 V window (-0.4 to +0.5 V) and the scaled 5 V window (+-0.758 V) are **not met** | decided: owner 2026-12-03 ~12:15 UTC, "keep today's design"; addendum 12:35; extracted run with these definitions: gap row 1 [O] |
| input | `vref` from the slot | 0.469 to 0.806 V at 3.0 to 5.5 V; -40 C 0.47 to 0.50 V, 27 C 0.58 to 0.62 V, 125 C 0.75 to 0.81 V; inside the pad's working range (-40 C 0.10 to 1.15 V, 27 C 0.13 to 1.20 V, 125 C 0.37 to 1.28 V) | [R] `docs/migration/g2-slot/results/rb_corners_oa.txt` (5 MOS corners, resistor corner tied to them); interface value set by the coordinator |
| input | input offset under mismatch | one draw -20.54 mV (3.1 sd) on the extracted pad + `s2d_slot`; sd 6.54 mV extracted | **known deviation**: owner 2026-12-03 ~11:40 UTC, "tolerate the offset for now"; the limit stays +-20 mV |
| output | `vref` (= `vcm`) window, INL <= 10 mV over +-1 V | 3.0 V: 0.6 to 1.1 V; 3.3 V: 0.6 to 1.4 V; 5.0 V: 0.7 to 3.0 V; 5.5 V: 0.7 to 3.5 V (unsplit schematic) | [P] |
| output | load | 1 kOhm and 10 to 300 pF; phase margin 70.4 to 80.7 deg at 100 pF over joint corners (schematic, delivered split circuit) | [R] `design_d2ssys/summary.md` |
| output | quiescent current, joint corners, 3.0 to 5.5 V | IqP / IqN 191.5 to 250.6 uA (limits 150 to 300 uA) | [R] same |
| output | offset under mismatch | -24.22 / +21.15 mV in 30 draws (split, schematic); sigma 8.2 mV in 120 runs (unsplit) | **known deviation**: owner 2026-12-03 ~11:45 UTC; limit stays +-20 mV |
| both | `vcm` (input pad output = output pad input common mode) | window 1.03 to 1.15 V at 3.0 V, 1.03 to 1.25 V at 3.3 to 5.5 V; slot delivers **1.0882 to 1.1071 V at 3.0 V**, 1.0936 to 1.1494 V at 3.3 to 5.5 V | [R] `docs/migration/g2-slot/results/rb_corners_oa.txt` (resistor corner tied to the MOS corner; full joint corners: gap row 6 [O]); interface value set by the coordinator |

## 4. Slot 16 pins

| Pin(s) | Use | Direction (seen from the slot) | Status |
| --- | --- | --- | --- |
| `s16_an_0_outp`, `_outn` | input pad outputs into the slot's switch matrix | in | [V] `.subckt slot_16` in `macros/slot_16/netlist/source/slot_16.spice`; labels in `slot_16.gds` |
| `s16_an_0_vref`, `_vcm` | replica bias to the input pad | out | same |
| `s16_an_0_vbp` | `s2d_slot`'s tail bias to the pad part's PMOS tails (about `vdd_5v0` - 1.2 V) | out | same; levels `docs/migration/g2-slot/INTERFACE.md` section 2 |
| `s16_an_0_x`, `_y` | input pairs' drain currents into `s2d_slot`'s folded cascode (about 0.48 V) | in (sink) | same |
| `s16_an_1_en_hvd` | delayed enable to the output pad part, on the ring level; undriven reads "disabled" | out | same |
| `s16_an_1_vfb` | the output pad behind its CDM block, feedback into `d2s_slot` | in | same |
| `s16_an_1_vabp`, `_a`, `_vcn2`, `_b`, `_vabn` | bias and drive nets of the output stage | out | same; levels `results/split_d2s/d2s_edge_levels.txt` |
| `enable`, `dig_in[0..6]` | master enable; key `dig_in[3]` = 1, `dig_in[4]` = 0; modes `dig_in[0]` swap, `[1]` mon, `[2]` feed, `[5]` ext; `dig_in[6]` reference select (1 = bandgap) | 3.3 V logic | [R] `docs/migration/g2-slot/CONTROL_PINLIST.md` |
| `dig_in[7..23]`, `clk`, `reset`, `vbias`, `ibias0`, `ibias1` | not used, open | | [R] same |
| `dig_out[11:0]` | held low by `nfet_06v0` pull-downs (gate on `vdd_3v3`) | | [R] `slot_16.spice` |
| `analog_bus0..3` | each through 50 kOhm (`ppolyf_u_1k_6p0`) into the slot; bus0 / bus1: monitor / feed of the pads' signals; bus2 = `vcm`, bus3 = `vref` (no switch in the slot: the harness bus switch, 0x51 bits 6 / 7, disconnects them) | 0 to `vdd5v0` | [R] `slot_16.spice`; [I] range |
| `vdd_3v3`, `vdd_5v0`, `vss_3v3`, `vss_5v0` | supplies; `vss_3v3` = `vss_5v0` joined in the slot (substrate) | | [R] KLayout LVS: the only joined pin pair (`macros/slot_16/verification/layout/RESULTS.json`) |

The slot has 41 ports (KLayout LVS match). The 3 Dec join `s16_an_0_vcm` = `s16_an_1_vref` no longer exists: the output
pad's `vref` input moved into `d2s_slot` with the split [R] (`slot_16.spice`).

## 5. Known not-fail-safe states

- The power-sequencing violations of section 1 [R], including the output pad held enabled after a `vdd_3v3` drop.
- A drawn `level_shift_5v`'s power-up state is set by layout parasitics (6/20 corners wrong, 14/20 cross-conducting
  at mid-supply in g2-output-pad's extracted pad) [R, g2-slot SUMMARY section 8]; the rule of section 1 avoids that state.
- Output pad driven past a rail while disabled at a 5.5 V ring (section 3) [P].
- Slot unpowered, ring up: the output pad is fail-safe (section 3); a pad-interface net forced to 5.5 V through 1 kOhm
  drives up to 4.58 mA into the dead `vdd_5v0` (outp / outn), which needs a fault in the pad part [R]
  (`docs/migration/g2-slot/results/split_d2s/crit3_d2s.txt`).

## 6. Open items

| Item | Status |
| --- | --- |
| Full harness run with the delivered package; top-level LVS | [O] gap row 9 of `docs/launch/V_gaps_TASK.md` |
| Extracted simulation of the delivered output pad and slot; slot corners not resistor-tied; whole-slot currents over corners | [O] gap rows 3, 5, 6 |
| Owner decisions in `LIMIT_CHANGES.md` still marked [P] above (output `vref` window, `vdd_3v3` static current, disabled-pad overvoltage) | [P] |
| Firmware requirements 1 / 2 of section 1.1 | [O] |
| Harness `config.txt` lines 169 / 170 still name the placeholders `gf180_cm_io__asig_in` / `_out`; they should become `gf180mcu_IOPadSingle2Diff` / `gf180mcu_IOPadDiff2Single` | [O] STATUS 4 Dec 12:00 |

## 7. Changes against the text of 2026-12-03 (d-docs, 2026-12-04)

| Item | 3 Dec text | Now | Source |
| --- | --- | --- | --- |
| Output pad | 155 x 350 um, not split | 75 x 350 um pad part + `d2s_slot`, option (c) | STATUS 4 Dec 12:00 |
| Slot | re-routed on `s2d_slot`, 39 ports | md5 `05e0f3ab`, both blocks, 41 ports | `macros/slot_16/verification/layout/RESULTS.json` |
| Harness build | quick build to `gds-prefill` with an earlier package | run 11 with the previous slot; delivered slot not run | STATUS 4 Dec 12:00 |
| `vdd_3v3` drop while enabled | 34.0 uA, pads not held | 124.79 uA, output pad held enabled at vcm | `slot_modes_3v3_d2s.txt` |
| `vdd_5v0` ramp with `vdd_3v3` off | ff 5.5 V comes up on at 2.6 mA | after the input-pad split: all 20 cases end off (<= 145.6 nA) | `ramp_glitch_split.txt` |
| Whole-slot current | 43.48 to 46.04 uA | 184.09 uA (typical 3.3 V) | `slot_modes_3v3_d2s.txt` |
| Devices | "every device is a 6 V device" | analog: 6 V; glue cells: also `*_05v0`, `*_03v3` | `slot_16.lvs.out`, `devv_5v5_ff_m40_d2s.txt` |
| vcm at 3.0 V | 1.082 to 1.102 V | 1.0882 to 1.1071 V (resistor corner tied) | `rb_corners_oa.txt` |
| vref per temperature | -40 C 0.47 to 0.55, 27 C 0.56 to 0.66, 125 C 0.69 to 0.81 V | 3.0 to 5.5 V: -40 C 0.47 to 0.50, 27 C 0.58 to 0.62, 125 C 0.75 to 0.81 V | `rb_corners_oa.txt` |
| Output pad slot pins | `vinp vinn vref iref en_3v3 en_3v3_b`, join `s16_an_0_vcm` = `s16_an_1_vref` | `en_hvd vfb vabp a vcn2 b vabn`; join removed | `slot_16.spice` |
| Input pad offset sd | "6.54 mV extracted, 7.3 mV schematic" | 6.54 mV extracted (the delivered split); other figures belong to earlier netlists | `docs/migration/l2-input-pad/SPLIT_DECK.md` |
'''
open(p,'w').write(new)
EOF
python3 - <<'EOF'
import re
r=open('/home/user/gf180_cm_ip__single2diff2single/docs/migration/g2-slot/results/rb_corners_oa.txt').read()
for t in ('-40','27','125'):
    v=[float(m) for m in re.findall(r'^\S+\s+'+t+r'\s+\S+ vcm=\S+ vref=(\S+)',r,re.M)]
    print(t,min(v),max(v),len(v))
EOF
```

</details>

*[Verify bus wiring in slot netlist (in the cloud container; 10 lines of output).]*

<details><summary>command</summary>

```sh
grep -n -i "^XRB\|^RB\|analog_bus2\|analog_bus3" macros/slot_16/netlist/source/slot_16.spice | head; grep -n "bits 7:4\|analog_bus_ena" docs/OPERATING_LIMITS.md | head -3
```

</details>

*[Fix bus-bit statement, commit and push (in the cloud container; 2 lines of output).]*

<details><summary>command</summary>

```sh
sed -i 's/(no switch in the slot: the harness bus switch, 0x51 bits 6 \/ 7, disconnects them)/(no switch in the slot: the harness'"'"'s per-slot bus switch, register 0x51 bits 7:4 `analog_bus_ena`, disconnects them; which bit serves which bus [I])/' docs/OPERATING_LIMITS.md && grep -c "analog_bus_ena" docs/OPERATING_LIMITS.md && git add docs/OPERATING_LIMITS.md && git commit -qm "d-docs: docs/OPERATING_LIMITS.md brought up to the accepted state of migration @ bbf79174

Output pad split option (c), slot 05e0f3ab with 41 ports, delivered-circuit currents and
sequencing consequences, device classes of the glue cells, vcm / vref from rb_corners_oa.txt,
current slot pin list. Section 7 lists every change with its source. Section 1.1 unchanged.

Co-Authored-By: Claude <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH9R2HKMeLLXTpMAPqo" && git push -q 2>&1|tail -1; git log --oneline -1
```

</details>

*[Correct ramp row and add gaps to DIGEST (in the cloud container; 1 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/docs/chipalooza3_as_delivered && python3 - <<'EOF'
p='DIGEST.md'; s=open(p).read()
old="| `vdd_5v0` ramped with `vdd_3v3` off, `enable` high | split circuit: ends ≤ 56 nA, peak ≤ 82.6 µA (1 µs ramps) | S10 |"
assert old in s
s=s.replace(old,"| `vdd_5v0` ramped with `vdd_3v3` off, `enable` high | after the input-pad split, before the output-pad split: all 20 cases end off, end current ≤ 145.6 nA, peak ≤ 87.11 µA (1 µs ramps); no run on the delivered circuit | S10 |")
old2="- Whole-slot current after both splits: typical 3.3 V only.\n"
assert old2 in s
s=s.replace(old2, old2+"""- The slot benches behind the reference, vcm and vref numbers tie the resistor corner to the MOS corner (60 runs); the
  full joint corners were run only on the replica-bias deck with an ideal 5 µA.
- The extracted reference numbers come from an earlier layout of the reference cells (block `s16_core`), not from
  the delivered `slot_16`.
- Round trip input pad → slot → output pad on the delivered circuit: typical 3.3 V only (gain 0.997001); the
  round-trip deck ran before both splits.
""")
s=s.replace("**Gaps found while writing this data sheet:**","**Gaps found while writing this data sheet** (being closed by the owner's order of 4 Dec, `docs/launch/V_gaps_TASK.md`; each result enters this data sheet when the coordinator accepts it):")
open(p,'w').write(s)
EOF
grep -n "V_gaps" DIGEST.md | head -2
```

</details>

*[Commit doc fixes, rebuild PDFs, push (in the cloud container; 6 lines of output).]*

<details><summary>command</summary>

```sh
python3 - <<'EOF'
p='ACHIEVED_VS_LIMITS.md'; s=open(p).read()
s=s.replace("Where sources disagree, this book uses the newer accepted result on `migration`. The disagreements found:","""Where sources disagree, this book uses the newer accepted result on `migration`. The disagreements found are listed
here. The ones with `docs/OPERATING_LIMITS.md` are resolved in that file (brought up to date on 2026-12-04, its
section 7 lists each change with its source); the table keeps the older statement for the record.""")
open(p,'w').write(s)
EOF
cd /home/user/gf180_cm_ip__single2diff2single && git add -A docs/chipalooza3_as_delivered && git commit -qm "d-docs: data sheet: ramp row corrected from ramp_glitch_split.txt; gaps of the V task added

The ramp row said 'ends <= 56 nA, peak <= 82.6 uA'; the file gives end <= 145.6 nA, peak <= 87.11 uA
over all 20 cases, and the run predates the output-pad split.

Co-Authored-By: Claude <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH9R2HKMeLLXTpMAPqo" && python3 docs/chipalooza3_as_delivered/book/build_book.py 2>&1 | tail -3 && SRC=$(git rev-parse --short HEAD) && git add docs/chipalooza3_as_delivered/pdf docs/chipalooza3_as_delivered/book/build_report.txt && git commit -qm "d-docs: both PDFs built from $SRC

Co-Authored-By: Claude <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH9R2HKMeLLXTpMAPqo" && git push -q 2>&1|tail -1; git log --oneline -3
```

</details>

*[Called mcp__claude-code-remote__send_message (1 lines of output).]*

Now pad typical curves and schematic renders. Checking what raw data the deck result folders hold.

*[Inspect result data and schematics (in the cloud container; 87 lines of output).]*

<details><summary>command</summary>

```sh
for d in macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/results/pexsplit macros/gf180mcu_IOPadDiff2Single/verification/acceptance/results/design_d2ssys; do echo "== $d"; find $d | head -30; done; which xschem; ls macros/gf180mcu_IOPadSingle2Diff/schematic/xschem macros/gf180mcu_IOPadDiff2Single/schematic/xschem macros/slot_16/schematic/xschem 2>&1 | head -40
```

</details>

*[Inspect parameter table format (in the cloud container; 20 lines of output).]*

<details><summary>command</summary>

```sh
head -12 macros/gf180mcu_IOPadDiff2Single/verification/acceptance/results/design_d2ssys/parameters/ac_params.md | cut -c1-400; head -8 macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/results/design/parameters/dc_3v3_params.md | cut -c1-400
```

</details>

Raw per-run tables exist. Adding pad curves (quantity vs temperature over every corner, with the SPEC limit drawn) to the plot script.

*[Add pad plots and run (in the cloud container; 2 lines of output).]*

<details><summary>command</summary>

```sh
python3 - <<'EOF'
p='docs/chipalooza3_as_delivered/pix/make_plots.py'; s=open(p).read()
s=s.replace('''Outputs: plots/*.png next to this file.
"""''','''Pad curves: from the per-run tables of the committed CACE results (`parameters/<group>.md`): input pad
`results/design/` (schematic, current INL definition) and `results/pexsplit/` (extracted split), output pad
`results/design_d2ssys/` (schematic split). Outputs: plots/*.png next to this file.
"""''')
s=s.replace('''def main():''','''IN = os.path.join(ROOT, 'macros', 'gf180mcu_IOPadSingle2Diff', 'verification', 'acceptance', 'results')
OUTP = os.path.join(ROOT, 'macros', 'gf180mcu_IOPadDiff2Single', 'verification', 'acceptance', 'results')
RMARK = {'typical': 'o', 'ff': '^', 'ss': 'v'}


def runs(path):
    """Rows of a CACE parameters/<group>.md table as dicts."""
    rows, hdr = [], None
    for line in open(path, encoding='utf-8'):
        if not line.startswith('|'):
            continue
        c = [x.strip() for x in line.strip().strip('|').split('|')]
        if c[0] == 'run':
            hdr = c
        elif hdr and not set(''.join(c)) <= set(':- ') and len(c) == len(hdr):
            rows.append(dict(zip(hdr, c)))
    return rows


def pad_panel(ax, rows, col, scale, ylabel, title, vdds, limit=None, limit_label=''):
    """col vs temperature: colour = MOS corner, marker = resistor corner, small x-offset per supply."""
    for r in rows:
        try:
            v, t, y = float(r['vdd']), float(r['temp']), float(r[col]) * scale
        except (KeyError, ValueError):
            continue
        if v not in vdds:
            continue
        dx = (vdds.index(v) - (len(vdds) - 1) / 2) * 6
        ax.plot(t + dx, y, RMARK.get(r.get('corner_r', 'typical'), 'o'), color=COL[r['corner_mos']], ms=4,
                mfc='none' if r.get('corner_r', 'typical') != 'typical' else COL[r['corner_mos']])
    if limit is not None:
        ax.axhline(limit, color='#b00020', lw=1, ls='--')
        ax.text(ax.get_xlim()[0], limit, ' ' + limit_label, color='#b00020', fontsize=7, va='bottom')
    ax.set_xticks([-40, 27, 125])
    ax.set_xlabel('temperature (°C); supplies left to right: ' + ' / '.join(f'{v:g}' for v in vdds) + ' V', fontsize=8)
    ax.set_ylabel(ylabel)
    ax.set_title(title, fontsize=9)
    ax.grid(alpha=0.3)


def legend(fig):
    from matplotlib.lines import Line2D
    h = [Line2D([], [], color=COL[c], marker='o', ls='', label=f'MOS {c}') for c in CORNERS]
    h += [Line2D([], [], color='#444', marker=RMARK[r], ls='', mfc='none' if r != 'typical' else '#444',
                 label=f'resistor {r}') for r in RMARK]
    fig.legend(handles=h, loc='lower center', ncol=8, fontsize=7, frameon=False)


def pad_plots():
    # input pad: INL (current definition, schematic) and bandwidth (extracted split)
    fig, axs = plt.subplots(1, 3, figsize=(12, 4))
    pad_panel(axs[0], runs(os.path.join(IN, 'design', 'parameters', 'dc_3v3_params.md')), 'INL', 1e3, 'INL (mV)',
              'Input pad INL, u = ±0.35 V, 3.0 / 3.3 V (schematic)', [3.0, 3.3], 2.0, 'limit 2 mV')
    pad_panel(axs[1], runs(os.path.join(IN, 'design', 'parameters', 'dc_5v0_params.md')), 'INL', 1e3, 'INL (mV)',
              'Input pad INL, u = ±0.35 V, 5.0 / 5.5 V (schematic)', [5.0, 5.5], 2.0, 'limit 2 mV')
    pad_panel(axs[2], runs(os.path.join(IN, 'pexsplit', 'parameters', 'ac_params.md')), 'f3dB', 1e-6, 'f−3dB (MHz)',
              'Input pad bandwidth (extracted split)', [3.0, 3.3, 5.0, 5.5], 1.0, 'limit 1 MHz')
    legend(fig)
    fig.tight_layout(rect=(0, 0.07, 1, 1))
    fig.savefig(os.path.join(OUT, 'input_pad_inl_bw.png'), dpi=150)

    # output pad: INL, bandwidth, phase margin, quiescent current (schematic split)
    D = os.path.join(OUTP, 'design_d2ssys', 'parameters')
    fig, axs = plt.subplots(2, 2, figsize=(11, 7.2))
    dc = runs(os.path.join(D, 'dc_3v0_params.md')) + runs(os.path.join(D, 'dc_3v3_params.md')) + \\
        runs(os.path.join(D, 'dc_5v0_params.md'))
    pad_panel(axs[0][0], dc, 'INL', 1e3, 'INL (mV)', 'Output pad INL over ±1 V (limit at 3.3 to 5.5 V)',
              [3.0, 3.3, 5.0, 5.5], 10.0, 'limit 10 mV (none at 3.0 V)')
    ac = runs(os.path.join(D, 'ac_params.md'))
    pad_panel(axs[0][1], ac, 'f3dB', 1e-6, 'f−3dB (MHz)', 'Output pad bandwidth, 1 kΩ ∥ 100 pF',
              [3.0, 3.3, 5.0, 5.5], 1.0, 'limit 1 MHz')
    pad_panel(axs[1][0], ac, 'PM_eq', 1.0, 'phase margin (°)', 'Output pad phase margin, 1 kΩ ∥ 100 pF',
              [3.0, 3.3, 5.0, 5.5], 60.0, 'limit 60°')
    pad_panel(axs[1][1], dc, 'IqP', 1e6, 'I_Q, PMOS output (µA)', 'Output pad quiescent current',
              [3.0, 3.3, 5.0, 5.5], None)
    for y in (150, 300):
        axs[1][1].axhline(y, color='#b00020', lw=1, ls='--')
    legend(fig)
    fig.suptitle('Output pad, pad part + d2s_slot, schematic, joint corners (design_d2ssys)', fontsize=10)
    fig.tight_layout(rect=(0, 0.05, 1, 0.97))
    fig.savefig(os.path.join(OUT, 'output_pad_inl_bw_pm_iq.png'), dpi=150)


def main():''')
s=s.replace("    print('wrote', os.listdir(OUT))","    pad_plots()\n    print('wrote', sorted(os.listdir(OUT)))")
open(p,'w').write(s)
EOF
grep -n "IqP\|INL" macros/gf180mcu_IOPadDiff2Single/verification/acceptance/results/design_d2ssys/parameters/dc_3v3_params.md | head -2 | cut -c1-200; python3 docs/chipalooza3_as_delivered/pix/make_plots.py
```

</details>

*[Check table headers for vdd column (in the cloud container; 7 lines of output).]*

<details><summary>command</summary>

```sh
for f in dc_3v0 dc_3v3 dc_5v0 ac; do sed -n 3p macros/gf180mcu_IOPadDiff2Single/verification/acceptance/results/design_d2ssys/parameters/${f}_params.md | cut -c1-90; done; for f in dc_3v3 dc_5v0; do sed -n 3p macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/results/design/parameters/${f}_params.md | cut -c1-60; done; sed -n 3p macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/results/pexsplit/parameters/ac_params.md | cut -c1-60
```

</details>

*[Handle fixed-supply tables (in the cloud container; 1 lines of output).]*

<details><summary>command</summary>

```sh
python3 - <<'EOF'
p='docs/chipalooza3_as_delivered/pix/make_plots.py'; s=open(p).read()
s=s.replace('''def runs(path):
    """Rows of a CACE parameters/<group>.md table as dicts."""
    rows, hdr = [], None''','''def runs(path, vdd=None):
    """Rows of a CACE parameters/<group>.md table as dicts; vdd for tables of one fixed supply (no vdd column)."""
    rows, hdr = [], None''')
s=s.replace('''            rows.append(dict(zip(hdr, c)))
    return rows''','''            rows.append(dict(zip(hdr, c)))
            if vdd is not None:
                rows[-1].setdefault('vdd', str(vdd))
    return rows''')
s=s.replace("dc = runs(os.path.join(D, 'dc_3v0_params.md')) + runs(os.path.join(D, 'dc_3v3_params.md')) +","dc = runs(os.path.join(D, 'dc_3v0_params.md'), 3.0) + runs(os.path.join(D, 'dc_3v3_params.md'), 3.3) +")
open(p,'w').write(s)
EOF
python3 docs/chipalooza3_as_delivered/pix/make_plots.py
```

</details>

*[Read output_pad_inl_bw_pm_iq.png (in the cloud container; image shown to the assistant).  
Read input_pad_inl_bw.png (in the cloud container; image shown to the assistant).]*

*[Read sheet render script and slot schematic list (in the cloud container; 17 lines of output).]*

<details><summary>command</summary>

```sh
cat scripts/g2slot/render_sheet.sh; ls macros/slot_16/schematic/xschem/ | head -30; ls macros/gf180mcu_IOPadSingle2Diff/schematic/xschem/xschemrc macros/slot_16/schematic/xschem/xschemrc 2>&1
```

</details>

*[List existing renders and schematics (in the cloud container; 40 lines of output).]*

<details><summary>command</summary>

```sh
ls macros/slot_16/schematic/xschem/render | head; ls macros/*/schematic/xschem/*.sch | grep -v "IOPad" | head -40; which xvfb-run; python3 -c "import cairosvg" && echo cairo ok
```

</details>

*[Write and run schematic render script (in the cloud container; 18 lines of output).]*

<details><summary>command</summary>

```sh
cat > docs/chipalooza3_as_delivered/pix/make_schematics.sh <<'EOF'
#!/bin/sh
# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
# Render the xschem sheets of slot 16 as delivered (branch migration) to PNG with xschem's own SVG export,
# through scripts/g2slot/render_sheet.sh (headless xschem -> SVG -> PNG, 1800 px wide; needs xschem, xvfb-run,
# cairosvg and PDK=gf180mcuD). Run from the repository root:  sh docs/chipalooza3_as_delivered/pix/make_schematics.sh
set -e
out=docs/chipalooza3_as_delivered/pix/schematics
mkdir -p "$out"
for sch in \
  macros/slot_16/schematic/xschem/slot_16.sch \
  macros/gf180mcu_IOPadSingle2Diff/schematic/xschem/gf180mcu_IOPadSingle2Diff.sch \
  macros/gf180mcu_IOPadSingle2Diff/schematic/xschem/s2d_slot.sch \
  macros/gf180mcu_IOPadDiff2Single/schematic/xschem/gf180mcu_IOPadDiff2Single.sch \
  macros/gf180mcu_IOPadDiff2Single/schematic/xschem/d2s_slot.sch \
  macros/oa_core_pd/schematic/xschem/oa_core_pd.sch \
  macros/bg_core_pd/schematic/xschem/bg_core_pd.sch \
  macros/bias_dist_pd/schematic/xschem/bias_dist_pd.sch \
  macros/pad_ref_rb/schematic/xschem/pad_ref_rb.sch \
  macros/pad_ref_rb/schematic/xschem/vcm_rb.sch \
  macros/pad_ref_rb/schematic/xschem/vref_s2d_rb.sch \
  macros/s16_ctrl/schematic/xschem/s16_ctrl.sch \
  macros/s16_ctrl/schematic/xschem/s16_mode.sch \
  macros/s16_ctrl/schematic/xschem/s16_ls5.sch
do
  name=$(basename "$sch" .sch)
  sh scripts/g2slot/render_sheet.sh "$sch" "$out/$name.png" && echo "$out/$name.png"
done
EOF
time sh docs/chipalooza3_as_delivered/pix/make_schematics.sh 2>&1 | tail -16
```

</details>

*[Make contact sheet of renders (in the cloud container; 15 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/docs/chipalooza3_as_delivered/pix/schematics && python3 -c "
from PIL import Image; import glob
fs=sorted(glob.glob('*.png')); ims=[Image.open(f).convert('RGB') for f in fs]
for f,i in zip(fs,ims): print(f,i.size, len(set(i.resize((60,40)).getdata())))
th=[i.resize((450,int(450*i.height/i.width))) for i in ims]
W=450*4; H=sum(max(t.height for t in th[k:k+4]) for k in range(0,len(th),4))
o=Image.new('RGB',(W,H),'white'); y=0
for k in range(0,len(th),4):
  x=0
  for t in th[k:k+4]: o.paste(t,(x,y)); x+=450
  y+=max(t.height for t in th[k:k+4])
o.save('/var/tmp/claude-0/s/276464741172/scratchpad/sch_grid.png')"
```

</details>

*[Read sch_grid.png (in the cloud container; image shown to the assistant).]*

Schematic renders came out (14 sheets). Wiring curves and schematics into the documents and rebuilding.

*[Add curves and schematics to documents (in the cloud container; 2 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single/docs/chipalooza3_as_delivered && H='<!--
SPDX-FileCopyrightText: 2026 Christoph Maier
SPDX-License-Identifier: Apache-2.0
-->'
cat > pix/schematics/README.md <<EOF
$H
# Schematics

xschem sheets of slot 16 as delivered, from branch \`migration\` (merged into \`claude/d-docs\` at the commit of this
book), rendered with xschem's own SVG export by \`../make_schematics.sh\` (through \`scripts/g2slot/render_sheet.sh\`).
The slot schematic is the master of the slot layout (owner, 2 Dec); the pad-part sheets match the delivered pad views
by LVS (\`handoff/gf180_cm_slot16/README.md\`).

| File | Sheet |
|---|---|
| \`slot_16.png\` | \`macros/slot_16/schematic/xschem/slot_16.sch\`: the whole slot |
| \`gf180mcu_IOPadSingle2Diff.png\` | input pad part (pad cell, CDM block, input-pair units) |
| \`s2d_slot.png\` | input pad's block in the slot (folded cascode, loads, common-mode feedback, enable) |
| \`gf180mcu_IOPadDiff2Single.png\` | output pad part, option (c) |
| \`d2s_slot.png\` | output pad's block in the slot (front end, folded cascode, bias tree, \`en_delay\`) |
| \`oa_core_pd.png\` | Oguey-Aebischer reference core |
| \`bg_core_pd.png\` | bandgap core |
| \`bias_dist_pd.png\` | bias distribution |
| \`pad_ref_rb.png\` | replica bias, top |
| \`vcm_rb.png\` | vcm generator |
| \`vref_s2d_rb.png\` | vref replica of the input pad's folding node |
| \`s16_ctrl.png\` | control block |
| \`s16_mode.png\` | mode decoder |
| \`s16_ls5.png\` | 5 V level shifter cell |
EOF
python3 - <<'EOF'
p='DIGEST.md'; s=open(p).read()
a=s.index("## Typical curves"); b=s.index("![Reference current over temperature]")
s=s[:a]+"""## Typical curves

Drawn by `pix/make_plots.py` from committed results; no simulation was run for them. Pads: every run of the deck
(joint corners: colour = MOS corner, marker = resistor corner, supplies side by side), with the SPEC limit dashed.
References: slot benches [S1], [S3] (slot corners, 3.0 and 5.5 V).

![Input pad INL and bandwidth over corners](pix/plots/input_pad_inl_bw.png)

*Input pad: INL over u = ±0.35 V (schematic, [I2]) and bandwidth (extracted split, [I1]). The four points above 2 mV
at 3.0 V, −40 °C are the known deviation.*

![Output pad INL, bandwidth, phase margin and quiescent current over corners](pix/plots/output_pad_inl_bw_pm_iq.png)

*Output pad, pad part + `d2s_slot`, schematic [O1]: INL over ±1 V, bandwidth and phase margin at 1 kΩ ∥ 100 pF,
quiescent current of the PMOS output device (limits 150 and 300 µA).*

"""+s[b:]
open(p,'w').write(s)
p='pix/README.md'; s=open(p).read()
s=s.replace("| `plots/vcm_vref_vs_temp.png` |","| `plots/input_pad_inl_bw.png` | input pad INL (schematic) and bandwidth (extracted), every deck run | `make_plots.py` from `macros/gf180mcu_IOPadSingle2Diff/verification/acceptance/results/{design,pexsplit}/parameters/` |\n| `plots/output_pad_inl_bw_pm_iq.png` | output pad INL, bandwidth, phase margin, quiescent current, every deck run | `make_plots.py` from `macros/gf180mcu_IOPadDiff2Single/verification/acceptance/results/design_d2ssys/parameters/` |\n| `schematics/*.png` | xschem sheets of the delivered design | `make_schematics.sh` (list in `schematics/README.md`) |\n| `plots/vcm_vref_vs_temp.png` |")
s=s.replace("Plots of the pads' deck results and schematic\nrenders are not made.","Transient waveforms (step, enable) are not plotted: the decks keep only the measured values, not the waveforms.")
open(p,'w').write(s)
p='book/build_book.py'; s=open(p).read()
s=s.replace("""    ('Appendix C — Figures', [
        (f'{DOCS}/pix/README.md', ([f'{DOCS}/pix'], [f'{DOCS}/pix/README.md']), False),
    ]),""","""    ('Appendix C — Figures', [
        (f'{DOCS}/pix/README.md', ([f'{DOCS}/pix/layout', f'{DOCS}/pix/plots'], [f'{DOCS}/pix/README.md']), False),
    ]),
    ('Appendix D — Schematics', [
        (f'{DOCS}/pix/schematics/README.md', ([f'{DOCS}/pix/schematics'], [f'{DOCS}/pix/schematics/README.md']), False),
    ]),""")
s=s.replace("""    'Appendix C — Figures': '<p>Figures made by the scripts committed beside them.</p>',""","""    'Appendix C — Figures': '<p>Figures made by the scripts committed beside them.</p>',
    'Appendix D — Schematics': '<p>xschem sheets of the delivered design, rendered by xschem from branch <code>migration</code>.</p>',""")
open(p,'w').write(s)
EOF
grep -n "make_plots\|make_schematics" README.md | head; grep -n "Typical curves" ../migration/d-docs/SUMMARY.md
```

</details>

*[Commit figures, rebuild PDFs, push (in the cloud container; 8 lines of output).]*

<details><summary>command</summary>

```sh
cd /home/user/gf180_cm_ip__single2diff2single && python3 - <<'EOF'
p='docs/chipalooza3_as_delivered/README.md'; s=open(p).read()
s=s.replace("python3 docs/chipalooza3_as_delivered/pix/make_plots.py           # typical curves (matplotlib)","python3 docs/chipalooza3_as_delivered/pix/make_plots.py           # typical curves (matplotlib)\nsh docs/chipalooza3_as_delivered/pix/make_schematics.sh           # schematic renders (xschem, xvfb-run, cairosvg)")
open(p,'w').write(s)
p='docs/migration/d-docs/SUMMARY.md'; s=open(p).read()
s=s.replace("| Typical curves (plots) as in slot 7 | `pix/make_plots.py` | `pix/plots/*.png` | partly: references and replica bias; pad curves not made |","| Typical curves (plots) as in slot 7 | `pix/make_plots.py` | `pix/plots/*.png` | pass: references, replica bias, both pads (deck values over corners; no waveforms: the decks keep none) |")
s=s.replace("| Schematic renders as in slot 7 | — | — | **not done** |","| Schematic renders as in slot 7 | `sh pix/make_schematics.sh` | `pix/schematics/*.png` (14 sheets) | pass |")
s=s.replace("- Pad typical curves and schematic renders are not made (task product 3 in part: block diagram, layout renders, reference and replica plots exist).","- Transient waveforms are not plotted (the decks store measured values only).")
s=s.replace("| Products |","| Products |")
s=s.replace("## Open problems","""## Second round (owner, 4 Dec, via the coordinator)

| Item | Commit |
|---|---|
| `docs/OPERATING_LIMITS.md` brought up to the accepted state of `migration` @ `bbf79174`; its section 7 lists each change with its source | `82bf1c4b` |
| Data sheet ramp row corrected (`ramp_glitch_split.txt`: end <= 145.6 nA, peak <= 87.11 uA); gaps of `docs/launch/V_gaps_TASK.md` added | `2e50e4c2` |
| Pad typical curves; schematic renders | see the git log of `docs/chipalooza3_as_delivered/pix/` |

## Open problems""")
open(p,'w').write(s)
EOF
grep -n "Schematic renders\|SUMMARY" docs/migration/d-docs/SUMMARY.md | head -3; git add -A docs/chipalooza3_as_delivered docs/migration/d-docs && git commit -qm "d-docs: pad typical curves from the deck tables; schematic renders of 14 delivered sheets

pix/make_plots.py: input pad INL / bandwidth, output pad INL / bandwidth / phase margin / I_Q over
every deck run. pix/make_schematics.sh: xschem SVG export through scripts/g2slot/render_sheet.sh.
Book: Appendix D schematics.

Co-Authored-By: Claude <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH9R2HKMeLLXTpMAPqo" && python3 docs/chipalooza3_as_delivered/book/build_book.py 2>&1 | tail -3 && SRC=$(git rev-parse --short HEAD) && git add docs/chipalooza3_as_delivered/pdf docs/chipalooza3_as_delivered/book/build_report.txt && git commit -qm "d-docs: both PDFs built from $SRC

Co-Authored-By: Claude <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH9R2HKMeLLXTpMAPqo" && git push -q 2>&1|tail -1; git log --oneline -2; for f in docs/chipalooza3_as_delivered/pdf/*.pdf; do pdfinfo $f | grep Pages; done
```

</details>

*[Render appendix pages (in the cloud container; 1 lines of output).]*

<details><summary>command</summary>

```sh
cd /var/tmp/claude-0/s/276464741172/scratchpad && rm -f ap-*.png && pdftoppm -r 40 -f 60 -l 63 -png /home/user/gf180_cm_ip__single2diff2single/docs/chipalooza3_as_delivered/pdf/slot16_databook.pdf ap && python3 -c "
from PIL import Image; import glob; ims=[Image.open(f) for f in sorted(glob.glob('ap-*.png'))]
o=Image.new('RGB',(sum(i.width for i in ims),max(i.height for i in ims)),'white'); x=0
for i in ims: o.paste(i,(x,0)); x+=i.width
o.save('ap_strip.png')"
```

</details>

*[Read ap_strip.png (in the cloud container; image shown to the assistant).]*

The figures README table is broken in the PDF; checking it.

*[Show pix README (in the cloud container; 16 lines of output).]*

<details><summary>command</summary>

```sh
sed -n 5,30p docs/chipalooza3_as_delivered/pix/README.md
```

</details>

*[Fix table, rebuild, push (in the cloud container; 3 lines of output).]*

<details><summary>command</summary>

```sh
python3 - <<'EOF'
p='docs/chipalooza3_as_delivered/pix/README.md'; s=open(p).read()
s=s.replace("| `layout/gf180mcu_IOPadDiff2Single.png` | the delivered output pad part | same |\n\n|","| `layout/gf180mcu_IOPadDiff2Single.png` | the delivered output pad part | same |\n|")
open(p,'w').write(s)
EOF
git commit -qam "d-docs: pix/README table joined

Co-Authored-By: Claude <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH9R2HKMeLLXTpMAPqo" && python3 docs/chipalooza3_as_delivered/book/build_book.py 2>&1 | tail -1 && SRC=$(git rev-parse --short HEAD) && git add docs/chipalooza3_as_delivered/pdf docs/chipalooza3_as_delivered/book/build_report.txt && git commit -qm "d-docs: both PDFs built from $SRC

Co-Authored-By: Claude <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH9R2HKMeLLXTpMAPqo" && git push -q 2>&1|tail -1; git log --oneline -2
```

</details>

*[Called mcp__claude-code-remote__send_message (1 lines of output).]*

*[Update RUNLOG and chatlog on sudel_buecher (in the cloud container).]*

<details><summary>command</summary>

```sh
cd /home/user/sudel && git fetch -q origin sudel_buecher && git merge -q --no-edit origin/sudel_buecher; cat >> sudelbuecher/logs/migration/d-docs/RUNLOG.md <<'EOF'
- Owner's answer (via the coordinator): update OPERATING_LIMITS, pad curves, schematic renders; gaps closed by the V
  task. Merged `migration` @ `bbf79174` (`5427d561`).
- `docs/OPERATING_LIMITS.md` brought up to date (`82bf1c4b`), section 7 with every change and source. Found: the data
  sheet's ramp row came from a sub-agent digest and was wrong (said <= 56 nA / 82.6 uA; file: <= 145.6 nA / 87.11 uA);
  fixed (`2e50e4c2`). Lesson: spot-check every digest number used, not a sample.
- Pad curves from the CACE per-run tables (`make_plots.py`); first output pad plot was empty for 3.0 / 3.3 V because
  those tables have no `vdd` column (fixed supply per group): `runs()` now takes the group's supply.
- Schematic renders, 14 sheets (`make_schematics.sh`, 17 s). PDFs from `c4daa8af` (`89656e45`).
EOF
F=sudelbuecher/chatlog/2026-12-04_opus_migration_d-docs.md; python3 -I sudelbuecher/chatlog/export_chatlog.py ~/.claude/projects/*/5491f4ef-535d-5af8-b9a6-d930ea2cfda3.jsonl $F "Migration session d-docs: documentation of slot 16 as delivered" session_01XU3KH9R2HKMeLLXTpMAPqo "(not named)" >/dev/null 2>&1; sed -i -E 's/Claude (Opus|Sonnet|Haiku|Fable) [0-9.]+/Claude/g; s/claude-(opus|sonnet|haiku|fable)-[0-9a-z.-]+/[model redacted]/g; s/grep (-[a-zA-Z]+ )+(-E )?"[^"]*(opus|gmail)[^"]*"/grep [pattern]/g' $F; grep [pattern] $F; git add sudelbuecher && git commit -qm "d-docs: RUNLOG, chat log re-exported

Co-Authored-By: Claude <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU3KH9R2HKMeLLXTpMAPqo" && git push -q origin sudel_buecher; git log --oneline -1
```

</details>
