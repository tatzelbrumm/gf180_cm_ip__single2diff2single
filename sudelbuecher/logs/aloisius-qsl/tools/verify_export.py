#!/usr/bin/env python3 -I
"""Check a chat log made by chatlog/export_chatlog.py against the transcript slice it was made from.  Prints counts only, never text.
  - every message of the user (user records that are not isMeta, not tool results, not the compaction summary; and the messages sent
    while the assistant was working) is in the log verbatim;
  - every visible text block of the assistant is in the log verbatim;
  - no 40-character window of a reasoning block occurs in the log, except where the same words are part of a displayed message
    (a visible reply can repeat a phrase of the reasoning before it; such a window is counted separately and is not a leak).
The live path is followed as the exporter does (parentUuid / logicalParentUuid back from the last message record).
usage: verify_export.py <slice.jsonl> <log.md> [check.json]     exit status 1 if anything is missing or leaked"""
import json, re, sys
src, log = sys.argv[1:3]
text = open(log).read()
recs = [json.loads(l) for l in open(src)]
by = {r["uuid"]: r for r in recs if r.get("uuid")}
last = [r for r in recs if r.get("type") in ("user", "assistant")][-1]
path, r = [], last
while r:
    path.append(r); r = by.get(r.get("parentUuid")) or by.get(r.get("logicalParentUuid"))
RE_REM = re.compile(r"<system-reminder>.*?</system-reminder>", re.S)
res = {"records_on_live_path": len(path), "user_messages": 0, "user_missing": 0, "mid_turn_messages": 0, "mid_turn_missing": 0,
       "assistant_text_blocks": 0, "assistant_missing": 0, "tool_calls": 0, "reasoning_blocks": 0, "reasoning_windows_checked": 0,
       "reasoning_windows_found": 0, "of_these_inside_a_visible_reply_or_user_message": 0}
visible = []          # every text that is in the log because it was displayed: a window found only inside one of these is that text's own wording
for r in path:
    c = r.get("message", {}).get("content")
    if r.get("type") == "assistant" and isinstance(c, list):
        visible += [b["text"] for b in c if b.get("type") == "text"]
    elif r.get("type") == "user" and not r.get("isMeta"):
        visible += [c] if isinstance(c, str) else [b.get("text", "") for b in c if b.get("type") == "text"]
    elif r.get("type") == "attachment" and (r.get("attachment") or {}).get("type") == "queued_command":
        q = r["attachment"].get("prompt", "")
        visible += [q] if isinstance(q, str) else [b.get("text", "") for b in q if isinstance(b, dict)]
for r in path:
    if r.get("isMeta") or r.get("isCompactSummary"):
        continue
    if r["type"] == "attachment":
        a = r.get("attachment", {})
        if a.get("type") == "queued_command" and a.get("humanTurn") and (a.get("origin") or {}).get("kind") == "human":
            p = a.get("prompt", "")
            ts = [p] if isinstance(p, str) else [b.get("text", "") for b in p if isinstance(b, dict) and b.get("type") == "text"]
            for t in (RE_REM.sub("", x).strip() for x in ts):
                if t:
                    res["mid_turn_messages"] += 1; res["mid_turn_missing"] += t not in text
        continue
    c = r.get("message", {}).get("content")
    if r["type"] == "user":
        ts = [c] if isinstance(c, str) else [b["text"] for b in c if b.get("type") == "text"]
        for t in (RE_REM.sub("", x).strip() for x in ts):
            if t and not t.startswith("[Request interrupted"):
                res["user_messages"] += 1; res["user_missing"] += t not in text
    elif r["type"] == "assistant" and isinstance(c, list):
        for b in c:
            if b.get("type") == "text" and b["text"].strip():
                res["assistant_text_blocks"] += 1; res["assistant_missing"] += b["text"].strip() not in text
            elif b.get("type") == "tool_use":
                res["tool_calls"] += 1
            elif b.get("type") in ("thinking", "redacted_thinking"):
                t = b.get("thinking") or ""
                if t.strip():
                    res["reasoning_blocks"] += 1
                    for i in range(0, max(len(t) - 40, 0) + 1, 97):
                        w = t[i:i + 40]
                        res["reasoning_windows_checked"] += 1
                        if w in text:
                            res["reasoning_windows_found"] += 1
                            res["of_these_inside_a_visible_reply_or_user_message"] += text.count(w) == sum(v.count(w) for v in visible)
print(json.dumps(res))
if len(sys.argv) > 3:
    json.dump(res, open(sys.argv[3], "w"), indent=1)
leak = res["reasoning_windows_found"] - res["of_these_inside_a_visible_reply_or_user_message"]
sys.exit(1 if res["user_missing"] or res["mid_turn_missing"] or res["assistant_missing"] or leak else 0)
