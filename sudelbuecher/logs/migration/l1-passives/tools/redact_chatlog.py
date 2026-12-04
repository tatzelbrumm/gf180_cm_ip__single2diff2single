# SPDX-FileCopyrightText: 2026 Christoph Maier
# SPDX-License-Identifier: Apache-2.0
"""Post-process a chat log made by sudelbuecher/chatlog/export_chatlog.py so that it names no model and no personal
address (owner's request, 2026-12-04): the header line about the model is replaced, a line saying what was redacted
is added, versioned model identifiers become [model], e-mail addresses (other than noreply@anthropic.com) become
[address], and so does every token that contains two or more consecutive dotted parts of the owner's address, and
every part of it on a line that names two or more of them as words. The address is not written here: its parts are
recognised by truncated SHA-256 hashes (ADDR_HASHES, WORD_HASHES). The model family
in file names (2026-12-01_opus_migration_*.md) is the naming scheme and stays.

usage: python3 -I redact_chatlog.py <chatlog.md> [--keep-address]    (rewrites the file in place, prints the counts)
--keep-address: redact model identifiers only and leave the owner's e-mail address as exported (owner's correction,
2026-12-04).
"""
import hashlib
import re
import sys

ADDR_HASHES = set(['05da78512b3d9c2f', '22687d1c03f54401', '376e5426399b6290', '40503a7a1d6bb3af', '65e1f051b4bf38cc', '79f572c9898fbd78'])

p = sys.argv[1]
KEEP_ADDRESS = "--keep-address" in sys.argv[2:]
s = open(p, encoding="utf-8").read()
counts = {}


def sub(name, pat, rep, flags=0):
    global s
    s, n = re.subn(pat, rep, s, flags=flags)
    counts[name] = counts.get(name, 0) + n


def is_addr_token(tok):
    parts = [q for q in tok.replace("\\", "").lower().split(".") if q]
    for i in range(len(parts)):
        for j in range(i + 2, len(parts) + 1):
            if hashlib.sha256(".".join(parts[i:j]).encode()).hexdigest()[:16] in ADDR_HASHES:
                return True
    return False


# header
sub("header", r"Claude \(configured model `[^`]*`; the serving model may differ\)\.",
    "Claude (model not named: no model identifiers in repository files).")
sub("redacted_line", r"(The internal reasoning trace is not included\.)(?! Redacted)",
    r"\1 Redacted: model identifiers." if KEEP_ADDRESS else
    r"\1 Redacted: the owner's e-mail address and model identifiers.")
# model identifiers: API ids with optional suffixes, marketing names with a version
sub("model_id", r"claude-(?:opus|sonnet|haiku|fable)-[0-9][0-9a-z.\-]*(?:\[1m\])?", "[model]", re.I)
sub("model_name", r"\b(?:Claude )?(?:Opus|Sonnet|Haiku|Fable)[ -][0-9]+(?:\.[0-9]+)?\b", "[model]", re.I)
if not KEEP_ADDRESS:
    # e-mail addresses, then tokens made of the owner's address parts (backslash-escaped dots included)
    m_ = 0
    def _mail(m):
        global m_
        if m.group(0).lower() == "noreply@anthropic.com":
            return m.group(0)
        m_ += 1
        return "[address]"
    s = re.sub(r"(?<![A-Za-z0-9._%+-])[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+\.[A-Za-z0-9.]*[A-Za-z0-9]", _mail, s)
    counts["email"] = m_

    sub("mail_domain", r"\bgmail\b", "[address]")
    # lines that name two or more different parts of the address as words (a word list, a grep pattern): each such word
    WORD_HASHES = set(['26787dd2f72cc993', '35390f5453e810b6', '7b1b763ee8f62eb8', 'b5039c325d7107d6'])
    def _h(w):
        return hashlib.sha256(w.lower().encode()).hexdigest()[:16]
    lines, nl = s.split("\n"), 0
    for k, line in enumerate(lines):
        words = re.findall(r"(?<![A-Za-z0-9_])[A-Za-z]+(?![A-Za-z0-9_])", line)
        hit = {w.lower() for w in words if _h(w) in WORD_HASHES}
        if len(hit) >= 2:
            lines[k] = re.sub(r"(?<![A-Za-z0-9_])[A-Za-z]+(?![A-Za-z0-9_])",
                              lambda m: "[address]" if _h(m.group(0)) in WORD_HASHES else m.group(0), line)
            nl += 1
    s = "\n".join(lines)
    counts["address_word_lines"] = nl
    n = 0
    def _tok(m):
        global n
        if is_addr_token(m.group(0)):
            n += 1
            return "[address]"
        return m.group(0)
    s = re.sub(r"[A-Za-z0-9_\\]+(?:\\?\.[A-Za-z0-9_\\]+)+", _tok, s)
    counts["address_parts"] = n
open(p, "w", encoding="utf-8").write(s)
left = [] if KEEP_ADDRESS else [t for t in re.findall(r"[A-Za-z0-9_\\]+(?:\\?\.[A-Za-z0-9_\\]+)+", s) if is_addr_token(t)]
left += [] if KEEP_ADDRESS else [ln[:60] for ln in s.split("\n")
         if len({w.lower() for w in re.findall(r"(?<![A-Za-z0-9_])[A-Za-z]+(?![A-Za-z0-9_])", ln) if _h(w) in WORD_HASHES}) >= 2]
left += re.findall(r"claude-(?:opus|sonnet|haiku|fable)-[0-9]|(?:Opus|Sonnet|Haiku|Fable)[ -][0-9]", s, re.I)
print(counts, "left:", left)
