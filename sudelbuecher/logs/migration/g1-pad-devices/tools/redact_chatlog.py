"""Redact a chat log export for sudel_buecher: no model named in the header; model identifiers removed from the body
(e-mail addresses are left as they are, owner 2026-12-04). The log's own file name (2026-12-01_<family>_migration_<session>.md, the agreed
naming) stays. usage: redact.py <in.md> <out.md>; prints the counts."""
import re, sys
src, dst = sys.argv[1:3]
s = open(src).read()
counts = {}
def sub(name, pat, rep, flags=0):
    global s
    s, n = re.subn(pat, rep, s, flags=flags); counts[name] = n
# header sentence: "Session `x`, Claude (configured model `opus`; the serving model may differ)."
sub("header", r"(Session `[^`]+`), Claude \(configured model `[^`]*`; the serving model may differ\)\.", r"\1.")
FN = "\x00FN\x00"
keep = re.findall(r"2026-12-01_[a-z]+_migration_[A-Za-z0-9_-]+\.md", s)
s = re.sub(r"2026-12-01_[a-z]+_migration_([A-Za-z0-9_-]+)\.md", lambda m: FN + m.group(0) + FN, s)
parts = s.split(FN)
out = []
for k, p in enumerate(parts):
    if k % 2 == 1:
        out.append(p); continue
    n0 = 0
    p, n = re.subn(r"\bclaude-(opus|sonnet|haiku|fable)[-0-9a-z.\[\]]*", "[model id]", p, flags=re.I); n0 += n
    p, n = re.subn(r"\bClaude (Opus|Sonnet|Haiku|Fable)( \d+(\.\d+)?)?", "[model]", p); n0 += n
    p, n = re.subn(r"(?<![A-Za-z0-9_])(opus|sonnet|haiku|fable)( \d+(\.\d+)?)?(?![A-Za-z0-9_])", "[model]", p, flags=re.I); n0 += n
    counts["body"] = counts.get("body", 0) + n0
    out.append(p)
s = "".join(out)
open(dst, "w").write(s)
print(counts, "file-name references kept:", len(keep))
