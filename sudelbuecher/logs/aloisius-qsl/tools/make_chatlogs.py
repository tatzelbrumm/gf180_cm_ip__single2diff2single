#!/usr/bin/env python3 -I
"""Build the chat logs of the GF180 Aloisius art work from the session transcript: the main log and one log per subagent.

  1. slice_transcript.py   cuts the stretch from <start> on out of a copy of the transcript and flags harness records
  2. chatlog/export_chatlog.py (this branch's exporter, unchanged), CHATLOG_COMPACT_INLINE=1
  3. the header line that names the model is replaced (the model is not named in the repository), a scope note is added, and a search
     pattern that held part of a private address is replaced by "[pattern removed]" in the shell commands
  4. verify_export.py      counts only; its result is written next to the log as <log>.check.json
Subagent transcripts (<transcript dir>/<session id>/subagents/agent-*.jsonl) are copied aside and exported the same way; the message
shown as "User" there is the brief written by the spawning session.
usage: make_chatlogs.py <transcript.jsonl> <start ISO UTC> <work dir> <chatlog dir> <main log name.md> <title>"""
import sys, os, json, glob, shutil, subprocess, re
src, start, work, outdir, name, title = sys.argv[1:7]
here = os.path.dirname(os.path.abspath(__file__))
exporter = os.path.join(outdir, "export_chatlog.py")
sid = os.path.basename(src)[:-len(".jsonl")]
os.makedirs(work, exist_ok=True)
copy = os.path.join(work, "session_copy.jsonl"); shutil.copyfile(src, copy)
sl = os.path.join(work, "slice.jsonl")
counts = subprocess.run([sys.executable, "-I", os.path.join(here, "slice_transcript.py"), copy, start, sl], capture_output=True, text=True, check=True).stdout.strip()
counts = json.loads(counts.replace("'", '"'))
REDACT = re.compile(r"""(gmail\\\|)[^"' ]+""")
REDACT_LINE = re.compile(r"""^.*findall\(.*'\+'.*$""", re.M)
MODEL_LINE = re.compile(r"^Session `([^`]*)`, Claude \(configured model `[^`]*`; the serving model may differ\)\.$", re.M)


def export(tr, out, ttl, note, env=None):
    e = dict(os.environ); e.update(env or {})
    subprocess.run([sys.executable, "-I", exporter, tr, out, ttl, sid, "x"], check=True, env=e, capture_output=True)
    s = open(out).read()
    s, n = MODEL_LINE.subn(lambda m: f"Session `{m.group(1)}` (Claude Code cloud session), model as configured for the session (not named in the repository).", s, count=1)
    assert n == 1
    s, red = REDACT.subn(r"\1[pattern removed]", s)       # a search pattern in the session's own shell commands that held part of a private address
    s, red2 = REDACT_LINE.subn("[line removed: it searched for part of a private address]", s)   # the checks for that pattern, which spell it in pieces
    red += red2
    v = subprocess.run([sys.executable, "-I", os.path.join(here, "verify_export.py"), tr, out], capture_output=True, text=True)
    # the note goes in after the first check, then the log is checked again as written
    head, body = s.split("\n## Turn ", 1)
    extra = f"\n- **Redacted:** in {red} place(s) inside shell commands a search pattern, or a line that spelled it in pieces, was replaced by a bracketed note; it held part of a private e-mail address." if red else ""
    open(out, "w").write(head.rstrip() + "\n\n" + note(json.loads(v.stdout)).rstrip() + extra + "\n\n## Turn " + body)
    v = subprocess.run([sys.executable, "-I", os.path.join(here, "verify_export.py"), tr, out, out + ".check.json"], capture_output=True, text=True)
    print(os.path.basename(out), v.stdout.strip(), "exit", v.returncode)
    assert v.returncode == 0, "check failed"
    return json.loads(v.stdout)


subs = sorted(glob.glob(os.path.join(os.path.dirname(src), sid, "subagents", "agent-*.jsonl")), key=lambda f: json.loads(open(f).readline()).get("timestamp", ""))
descr = {}
for r in map(json.loads, open(sl)):
    if r.get("type") == "assistant":
        for b in r["message"].get("content", []):
            if b.get("type") == "tool_use" and b.get("name") == "Agent":
                descr[b["id"]] = b["input"].get("description", "subagent")
sub_names = []
for n, f in enumerate(subs, 1):
    meta = json.load(open(f[:-len(".jsonl")] + ".meta.json")) if os.path.exists(f[:-len(".jsonl")] + ".meta.json") else {}
    d = meta.get("description") or descr.get(meta.get("toolUseId"), "subagent")
    slug = re.sub(r"[^A-Za-z0-9]+", "_", d).strip("_").lower()
    sub_names.append((n, d, name[:-3] + f"_subagent_{n}_{slug}.md", f))


def main_note(c):
    subl = "; ".join(f"[{os.path.basename(x[2])}]({os.path.basename(x[2])}) ({x[1]})" for x in sub_names) or "none"
    return f"""- **Scope:** the second project of this session, from the record stamped {start}Z (UTC) on. The first project of the same session (the tughra art for IHP
  slot 7, 2026-11-08 to 2026-11-11) is logged in `tatzelbrumm/sg13cmos5l_cm_ip__single2diff2single`, branch `art/tughra-metal-sudelbuecher`,
  `sudelbuecher/chatlog/2026-11-08_sonnet_tughra_metal_art_and_skill.md`.
- **Branches:** design `art/aloisius-qsl` (`art/`, `ART_LAYERS.md`, `ART_NOTES.md`), notes `art/aloisius-qsl-sudelbuecher` (this file, `../logs/aloisius-qsl/`).
- **Not exported** (not messages of the user or of the assistant): {counts['task notices']} background-task notices; {counts['local commands']} records of a command the user ran in the app itself
  (a model switch at 19:10) with its output; the texts of the repository's stop hook and other harness reminders; the summary of the automatic context compaction
  (a note marks the place; the transcript itself was not cut, so the turns before it are exported from their records); the reasoning. Pictures do not appear: the user's attached image
  in Turn 1, and the pictures the assistant sent with `SendUserFile` (listed as "Called SendUserFile").
- **Subagents:** {subl}. The message shown as **User** in those files is the brief written by this session, not a message of the user.
- **Made by** `../logs/aloisius-qsl/tools/make_chatlogs.py` (slice, this branch's `export_chatlog.py`, header note, check). Check of this file, counts only
  (`{name}.check.json`): {c['user_messages']} messages of the user that opened a turn and {c['mid_turn_messages']} sent while the assistant was working, {c['assistant_text_blocks']} visible replies, all present verbatim
  ({c['user_missing'] + c['mid_turn_missing'] + c['assistant_missing']} missing); {c['tool_calls']} tool calls; {c['reasoning_windows_checked']} 40-character windows of {c['reasoning_blocks']} reasoning blocks checked, {c['reasoning_windows_found']} found,
  {c['of_these_inside_a_visible_reply_or_user_message']} of them inside a visible reply that uses the same words."""


for n, d, out, f in sub_names:
    tr = os.path.join(work, f"subagent_{n}.jsonl"); shutil.copyfile(f, tr)
    export(tr, os.path.join(outdir, out), f"Subagent {n} of the Aloisius art session: {d} (the \"User\" message is the spawning session's brief)",
           lambda c: f"- **What this is:** the transcript of a web-fetch subagent started by the session of [{name}]({name}). The message shown as **User** is the brief written by that session.\n"
                     f"- Check, counts only: {c['assistant_text_blocks']} visible replies present verbatim ({c['assistant_missing']} missing), {c['tool_calls']} tool calls, "
                     f"{c['reasoning_windows_found'] - c['of_these_inside_a_visible_reply_or_user_message']} reasoning windows in the file.")
export(sl, os.path.join(outdir, name), title, main_note, {"CHATLOG_COMPACT_INLINE": "1"})
print("slice", counts)
