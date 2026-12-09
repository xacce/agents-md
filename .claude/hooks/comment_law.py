#!/usr/bin/env python3
"""Comment law of the review skill rules.md `## comments`, checked on source files.

Usage: comment_law.py --staged      (staged files, staged content)
       comment_law.py FILE...       (files on disk)
Exit 1 with one line per violation; 0 when clean.
Counted: line comments and block comments. Not counted: doc comments (docs).
Config: object `comment_law` of `.claude/stack.json`; without it no file is checked.
  extensions        file suffixes checked, e.g. [".rs"]
  line              line comment marker; default `//`
  block             [open, close] block comment markers; default ["/*", "*/"]
  doc_prefixes      line doc comment prefixes; default ["///", "//!"]
  block_doc_prefixes  block doc comment prefixes; default ["/**", "/*!"]
  exempt_prefix     a comment block starting with it may exceed max_block and does not count toward ratio; default `SAFETY`
  non_english       regex of characters banned in comments; default Cyrillic
  non_english_label name of those characters in messages; default `non-English character`
  ratio             max share of comment lines; default 0.05
  max_block         max lines of one comment; default 2
  skip_globs        path globs never checked (vendored upstream code), e.g. ["third_party/**"]
"""
import fnmatch
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
_CONF = ROOT / ".claude" / "stack.json"
CONF = json.loads(_CONF.read_text()).get("comment_law", {}) if _CONF.exists() else {}
EXT = tuple(CONF.get("extensions", []))
LINE = CONF.get("line", "//")
BLOCK_OPEN, BLOCK_CLOSE = CONF.get("block", ["/*", "*/"])
DOC = tuple(CONF.get("doc_prefixes", ["///", "//!"]))
BLOCK_DOC = tuple(CONF.get("block_doc_prefixes", ["/**", "/*!"]))
EXEMPT = CONF.get("exempt_prefix", "SAFETY")
RATIO = CONF.get("ratio", 0.05)
MAX_BLOCK = CONF.get("max_block", 2)
SKIP = CONF.get("skip_globs", [])
NON_ENGLISH_LABEL = CONF.get("non_english_label", "non-English character")
NON_ENGLISH = re.compile(CONF.get("non_english", "[\u0400-\u04FF]"))
DOC_RX = re.compile("|".join(re.escape(p) for p in DOC))
COMMENT_START = (LINE, BLOCK_OPEN, "*")


def strip_strings(line):
    # drop string/char literals so a marker inside code is not taken for a comment
    return re.sub(r'r#*"[^"]*"#*|"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])\'', '""', line)


def classify(lines):
    """Per line: 'doc', 'comment', or None, plus the comment text for a comment line."""
    out = []
    in_block = None  # 'doc' or 'comment' while inside a block comment
    for raw in lines:
        s = raw.strip()
        if in_block:
            out.append((in_block, s))
            if BLOCK_CLOSE in s:
                in_block = None
            continue
        if s.startswith(DOC):
            out.append(("doc", s))
            continue
        if s.startswith(LINE):
            out.append(("comment", s))
            continue
        if s.startswith(BLOCK_OPEN):
            kind = "doc" if s.startswith(BLOCK_DOC) else "comment"
            out.append((kind, s))
            if BLOCK_CLOSE not in s[len(BLOCK_OPEN):]:
                in_block = kind
            continue
        code = strip_strings(raw)
        if LINE in code and not DOC_RX.search(code):
            out.append(("comment", code[code.index(LINE):]))  # trailing comment
            continue
        out.append((None, s))
    return out


def check(path, text):
    errs = []
    lines = text.splitlines()
    if not lines:
        return errs
    cls = classify(lines)
    for i, (kind, s) in enumerate(cls):
        if kind and NON_ENGLISH.search(s):
            errs.append(f"{path}:{i + 1}: {NON_ENGLISH_LABEL} in a comment")
    first = next((i for i, (_, s) in enumerate(cls) if s), None)
    if first is not None and cls[first][0] == "comment":
        errs.append(f"{path}:{first + 1}: file header comment (only a `{DOC[-1]}` a rule asks for)")
    exempt = 0
    i = 0
    while i < len(cls):
        if cls[i][0] == "comment" and lines[i].strip().startswith(COMMENT_START):
            j = i
            while j < len(cls) and cls[j][0] == "comment" and lines[j].strip().startswith(COMMENT_START):
                j += 1
            if cls[i][1].lstrip("/ *").startswith(EXEMPT):
                exempt += j - i
            elif j - i > MAX_BLOCK:
                errs.append(f"{path}:{i + 1}: comment of {j - i} lines (max {MAX_BLOCK})")
            i = j
        else:
            i += 1
    n = sum(1 for k, _ in cls if k == "comment") - exempt
    if n > RATIO * len(lines):
        errs.append(f"{path}: {n} comment lines of {len(lines)} = {100 * n / len(lines):.1f}% (max {100 * RATIO:.0f}%)")
    return errs


def staged():
    names = subprocess.run(["git", "diff", "--cached", "--name-only", "--diff-filter=ACMR"],
                           capture_output=True, text=True, check=True).stdout.split()
    for n in names:
        if n.endswith(EXT):
            yield n, subprocess.run(["git", "show", f":{n}"], capture_output=True, text=True, check=True).stdout


def on_disk(paths):
    for p in paths:
        if p.endswith(EXT):
            with open(p, encoding="utf-8") as f:
                yield p, f.read()


def main(argv):
    files = staged() if argv[:1] == ["--staged"] else on_disk(argv)
    files = ((p, t) for p, t in files if not any(fnmatch.fnmatch(p, g) for g in SKIP))
    errs = [e for p, t in files for e in check(p, t)] if EXT else []
    if errs:
        print("comment law (.claude/skills/review/rules.md `## comments`) broken:", file=sys.stderr)
        print("\n".join(errs), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
