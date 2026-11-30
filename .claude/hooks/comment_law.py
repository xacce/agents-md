#!/usr/bin/env python3
"""Comment law of AGENTS.md `## Comments`, checked on source files.

Usage: comment_law.py --staged      (git pre-commit: staged files, staged content)
       comment_law.py FILE...       (files on disk)
Exit 1 with one line per violation; 0 when clean.
Counted: line and block comments. Not counted: doc comments (`///`, `//!`, `/** */`, `/*! */`, `---@`, docstrings).
Rules: no file header, no Cyrillic, <= 2 lines per comment, comment lines <= 5% of file lines; `SAFETY` blocks exempt.
"""
import re
import subprocess
import sys
from pathlib import Path

RATIO = 0.05
MAX_BLOCK = 2
CYR = re.compile("[\u0400-\u04FF]")

SLASH = {"line": "//", "doc": ("///", "//!"), "block": ("/*", "*/"), "block_doc": ("/**", "/*!")}
HASH = {"line": "#", "doc": (), "block": None, "block_doc": ()}
PY = {**HASH, "triple": True}
DASH = {"line": "--", "doc": ("---",), "block": ("--[[", "]]"), "block_doc": ("--[[[",)}
STYLES = {
    **dict.fromkeys(["rs", "c", "h", "cc", "cpp", "hpp", "cs", "go", "java", "kt", "kts", "swift",
                     "js", "jsx", "ts", "tsx", "mjs", "cjs", "scala", "dart", "zig", "hlsl", "glsl",
                     "wgsl", "slang", "shader", "gd"], SLASH),
    "py": PY,
    **dict.fromkeys(["sh", "bash", "ps1", "rb", "pl", "r", "toml", "yaml", "yml", "nim"], HASH),
    **dict.fromkeys(["lua", "sql", "hs"], DASH),
}
STRINGS = re.compile(r'r#*"[^"]*"#*|"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'')


def classify(lines, st):
    """Per line: ('doc' | 'comment' | None, text)."""
    out = []
    in_block = None
    in_triple = None
    block = st["block"]
    for n, raw in enumerate(lines):
        s = raw.strip()
        if in_triple:
            out.append(("doc", s))
            if raw.count(in_triple) % 2:
                in_triple = None
            continue
        if st.get("triple"):
            quote = next((q for q in ('"""', "'''") if q in raw), None)
            if quote:
                out.append(("doc" if s.startswith(quote) else None, s))
                in_triple = quote if raw.count(quote) % 2 else None
                continue
        if in_block:
            out.append((in_block, s))
            if block[1] in s:
                in_block = None
            continue
        if n == 0 and s.startswith("#!") and not s.startswith("#!["):
            out.append((None, s))
            continue
        if block and s.startswith(block[0]):
            kind = "doc" if s.startswith(st["block_doc"]) else "comment"
            out.append((kind, s))
            if block[1] not in s[len(block[0]):]:
                in_block = kind
            continue
        if st["doc"] and s.startswith(st["doc"]):
            out.append(("doc", s))
            continue
        if s.startswith(st["line"]):
            out.append(("comment", s))
            continue
        code = STRINGS.sub('""', raw)
        cut = code.find(st["line"])
        if cut >= 0 and not (st["doc"] and code[cut:].startswith(st["doc"])):
            out.append(("comment", code[cut:]))
            continue
        out.append((None, s))
    return out


def check(path, text):
    st = STYLES.get(Path(path).suffix.lstrip(".").lower())
    lines = text.splitlines()
    if st is None or not lines:
        return []
    errs = []
    cls = classify(lines, st)
    for i, (kind, s) in enumerate(cls):
        if kind and CYR.search(s):
            errs.append(f"{path}:{i + 1}: Cyrillic in a comment")
    first = next((i for i, (k, s) in enumerate(cls) if s and (i or not s.startswith("#!") or s.startswith("#!["))), None)
    if first is not None and cls[first][0] == "comment" and lines[first].strip() == cls[first][1]:
        errs.append(f"{path}:{first + 1}: file header comment")
    i = 0
    while i < len(cls):
        if cls[i][0] == "comment" and lines[i].strip() == cls[i][1]:
            j = i
            while j < len(cls) and cls[j][0] == "comment" and lines[j].strip() == cls[j][1]:
                j += 1
            if j - i > MAX_BLOCK and "SAFETY" not in cls[i][1]:
                errs.append(f"{path}:{i + 1}: comment of {j - i} lines (max {MAX_BLOCK})")
            i = j
        else:
            i += 1
    n = sum(1 for k, _ in cls if k == "comment")
    if n > RATIO * len(lines):
        errs.append(f"{path}: {n} comment lines of {len(lines)} = {100 * n / len(lines):.1f}% (max 5%)")
    return errs


def staged():
    names = subprocess.run(["git", "diff", "--cached", "--name-only", "--diff-filter=ACMR"],
                           capture_output=True, text=True, check=True).stdout.split("\n")
    for n in filter(None, names):
        if Path(n).suffix.lstrip(".").lower() in STYLES:
            yield n, subprocess.run(["git", "show", f":{n}"], capture_output=True, text=True, check=True).stdout


def on_disk(paths):
    for p in paths:
        yield p, Path(p).read_text(encoding="utf-8")


def main(argv):
    files = staged() if argv[:1] == ["--staged"] else on_disk(argv)
    errs = [e for p, t in files for e in check(p, t)]
    if errs:
        print("comment law (AGENTS.md `## Comments`) broken:", file=sys.stderr)
        print("\n".join(errs), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
