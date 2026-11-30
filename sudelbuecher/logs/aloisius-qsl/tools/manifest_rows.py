#!/usr/bin/env python3 -I
"""Append (or replace) the MANIFEST.tsv rows of the files of this work: mtime (UTC), size, origin.  usage: manifest_rows.py   (run in sudelbuecher/)"""
import os, glob, datetime
ORIGIN = [
    ("logs/aloisius-qsl/2026-11-29_drc_base_wrapper_tail120.out", "last 120 lines of the PDK run_drc.py log of the untouched slot16_wrapper.gds (scratch file of the session); mtime of the full log", "-"),
    ("logs/aloisius-qsl/2026-11-29_run_all.out", "art/run_all.sh, first complete run (scratch copy)", "2dc03ca"),
    ("logs/aloisius-qsl/2026-11-29_run_all2.out", "art/run_all.sh after the MetalTop rules for Metal5 (scratch copy)", "422e7e7"),
    ("logs/aloisius-qsl/2026-11-29_run_all3.out", "art/run_all.sh, the run committed as c212268 (scratch copy)", "c212268"),
    ("logs/aloisius-qsl/2026-11-29_build4.out", "art/build_aloisius.py, semantic layers, build 4 (scratch copy)", "-"),
    ("logs/aloisius-qsl/2026-11-29_build5.out", "art/build_aloisius.py, build 5 (scratch copy)", "4ba9607"),
    ("logs/aloisius-qsl/2026-11-29_build6.out", "art/build_aloisius.py, build 6 (scratch copy)", "4a0215c"),
    ("logs/aloisius-qsl/2026-11-29_build7.out", "art/build_aloisius.py, build 7 (scratch copy)", "49d0ab8"),
    ("logs/aloisius-qsl/2026-11-29_build9.out", "art/build_aloisius.py, build 9 (scratch copy)", "a1aaf2e"),
    ("logs/aloisius-qsl/2026-11-29_merge.out", "art/merge_slot16.py and art/preview_slot16.py on the final files (scratch copy)", "904971d"),
    ("logs/aloisius-qsl/2026-11-29_verify.out", "art/verify_slot16.py on the final files (scratch copy)", "904971d"),
    ("logs/aloisius-qsl/2026-11-29_rerun_prepare_card.out", "art/prepare_card.py, re-run into an empty directory (scratch copy)", "904971d"),
    ("logs/aloisius-qsl/2026-11-29_rerun_build.out", "art/build_aloisius.py --out, re-run; XOR against the committed GDS was 0 (scratch copy)", "904971d"),
    ("logs/aloisius-qsl/2026-11-29_merge_after_text_fix.out", "art/merge_slot16.py and art/preview_slot16.py after the text fix (scratch copy)", "d552c9a"),
    ("logs/aloisius-qsl/2026-11-29_verify_after_text_fix.out", "art/verify_slot16.py after the text fix (scratch copy)", "d552c9a"),
    ("logs/aloisius-qsl/2026-11-29_slot_16_verify_report.md", "copy of art/slot_16_verify_report.md, written by art/make_slot16.sh", "66716ff"),
    ("logs/aloisius-qsl/2026-11-29_verify_active_background.out", "art/verify_slot16.py with the active background in both art cells (scratch copy)", "c614203"),
    ("logs/aloisius-qsl/2026-11-29_make_slot16_active_background.out", "art/make_slot16.sh with the active background in both art cells (scratch copy)", "c614203"),
    ("logs/aloisius-qsl/2026-11-30_verify_text_markers_only.out", "art/verify_slot16.py, text piece back to markers (scratch copy)", "bb75795"),
    ("logs/aloisius-qsl/2026-11-30_make_slot16_text_markers_only.out", "art/make_slot16.sh, text piece back to markers (scratch copy)", "bb75795"),
    ("logs/aloisius-qsl/2026-11-30_slot_16_verify_report.md", "copy of art/slot_16_verify_report.md, written by art/make_slot16.sh", "bb75795"),
    ("logs/aloisius-qsl/2026-11-29_subagent_report_1_describe_hb_emblem_on_stein.md", "logs/pad_esd_exploration/tools/extract_handbacks.py on the transcript slice; header comment adapted", "-"),
    ("logs/aloisius-qsl/2026-11-29_subagent_report_2_read_thoma_story_pdf.md", "logs/pad_esd_exploration/tools/extract_handbacks.py on the transcript slice; header comment adapted", "-"),
    ("logs/aloisius-qsl/2026-11-29_messages_to_harness_build_session.md", "send_message tool calls of the transcript slice, extracted by script, verbatim", "-"),
    ("logs/aloisius-qsl/README.md", "run log and index, written in the session from the files named in it", "-"),
    ("logs/aloisius-qsl/tools/slice_transcript.py", "written in the session", "-"),
    ("logs/aloisius-qsl/tools/verify_export.py", "written in the session", "-"),
    ("logs/aloisius-qsl/tools/make_chatlogs.py", "written in the session", "-"),
    ("logs/aloisius-qsl/tools/manifest_rows.py", "written in the session", "-"),
    ("chatlog/ref/2026-11-29_aloisius_qsl_layout_art_gf180.md", "written in the session", "-"),
]
for f in sorted(glob.glob("chatlog/2026-11-29_aloisius_qsl_layout_art_gf180*")):
    ORIGIN.append((f, "logs/aloisius-qsl/tools/make_chatlogs.py on session e6fd502e (slice from 2026-11-29T17:09Z, live path)" if f.endswith(".md") else "check counts written by logs/aloisius-qsl/tools/verify_export.py", "-"))
paths = {"sudelbuecher/" + p for p, _, _ in ORIGIN}
rows = [l for l in open("MANIFEST.tsv").read().rstrip("\n").split("\n") if l.split("\t")[0] not in paths]
for p, src, commit in ORIGIN:
    st = os.stat(p)
    rows.append("\t".join(["sudelbuecher/" + p, datetime.datetime.fromtimestamp(st.st_mtime, datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), str(st.st_size), src, commit]))
open("MANIFEST.tsv", "w").write("\n".join(rows) + "\n")
print("rows written", len(ORIGIN))
