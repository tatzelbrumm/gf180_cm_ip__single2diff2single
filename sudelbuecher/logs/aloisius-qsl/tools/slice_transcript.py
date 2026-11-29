#!/usr/bin/env python3 -I
"""Cut one stretch out of a Claude Code session transcript (a copy of the .jsonl) for chatlog/export_chatlog.py.

The session of 2026-11-08 ... 2026-11-29 holds two projects: the IHP tughra art (logged in the IHP notes worktree) and the GF180 Aloisius art.
This tool writes the records from the first one stamped at or after <start> (ISO time, UTC) to <out.jsonl>, unchanged, except that records
which are not messages of the user but arrive as user records are flagged isMeta (the exporter skips isMeta records):
  background-task notices (<task-notification>), and commands the user ran in the app itself with their output (<command-name>,
  <local-command-stdout>, <local-command-caveat>).
Prints counts only.
usage: slice_transcript.py <session copy.jsonl> <start> <out.jsonl>"""
import json, sys
src, start, out = sys.argv[1:4]
HARNESS = ("<task-notification>", "<command-name>", "<local-command-stdout>", "<local-command-caveat>")
keep, on, n = [], False, {"records": 0, "task notices": 0, "local commands": 0}
for line in open(src):
    r = json.loads(line)
    if not on and r.get("timestamp", "") >= start:
        on = True
    if not on:
        continue
    if r.get("type") == "user" and not r.get("isMeta"):
        c = r.get("message", {}).get("content")
        t = c if isinstance(c, str) else ""
        if t.lstrip().startswith(HARNESS):
            r["isMeta"] = True
            n["task notices" if t.lstrip().startswith("<task-notification>") else "local commands"] += 1
    keep.append(r); n["records"] += 1
with open(out, "w") as f:
    for r in keep:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
print(n)
