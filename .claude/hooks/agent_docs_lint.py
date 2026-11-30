#!/usr/bin/env python3
"""Lint of agent-facing docs (AGENTS.md, CLAUDE.md, knowledge/*.md, repo skills) by AGENTS.md maintenance rules.

Hook mode (PostToolUse, JSON on stdin): checks the written file; violation -> stderr + exit 2 (agent must fix).
`--all`: checks every agent doc of the repo; prints violations, exit 1 if any.
`<path>...`: checks those files.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MAX_LINES = 200
MAX_LINE = 180
SKIP_DIRS = {"target", ".git", "node_modules", "worktrees"}

RULES = [
    (re.compile(r"(?<![\w/&])#\d+\b"), "issue/PR number: the doc states the rule, not where it came from"),
    (re.compile(r"\b20\d\d-\d\d-\d\d\b"), "date: no history in agent docs"),
    (re.compile(r"^\s*(?:[-*]|#+)\s*\[[^\]]*\]"), "bracket tag at line start: write the fact itself (`key: value` or a plain line)"),
    (re.compile(r"\((?:user|users)\b|\buser (?:law|words|decided|said)\b", re.I), "attribution: state the rule, not who said it"),
    (re.compile(r"\b(?:no longer|used to|was renamed|renamed from|removed in|formerly|previously|for now|TODO)\b", re.I),
     "history/status: describe what is, not what was or will be"),
    (re.compile("[Ѐ-ӿ]"), "Cyrillic: agent docs are English only"),
]


def is_agent_doc(path: Path) -> bool:
    try:
        rel = path.resolve().relative_to(ROOT)
    except ValueError:
        return False
    parts = rel.parts
    if any(p in SKIP_DIRS for p in parts):
        return False
    if subprocess.run(["git", "-C", str(ROOT), "check-ignore", "-q", str(rel)]).returncode == 0:
        return False
    if path.name in ("AGENTS.md", "CLAUDE.md"):
        return True
    if path.suffix == ".md" and "knowledge" in parts:
        return True
    return path.name == "SKILL.md" and parts[0] == ".claude"


def check(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    rel = path.resolve().relative_to(ROOT)
    if path.name == "CLAUDE.md":
        imports = text.split()
        if imports[:1] != ["@AGENTS.md"] or not all(i.startswith("@") for i in imports):
            return [f"{rel}: CLAUDE.md holds imports only, first `@AGENTS.md`"]
        return []
    out = []
    lines = text.splitlines()
    in_code = False
    front = path.name == "SKILL.md" and lines[:1] == ["---"]
    for n, line in enumerate(lines, 1):
        if front:
            front = not (n > 1 and line == "---")
            continue
        if line.startswith("```"):
            in_code = not in_code
            continue
        if in_code or not line.strip():
            continue
        if len(line) > MAX_LINE:
            out.append(f"{rel}:{n}: line over {MAX_LINE} chars: one fact per line, cut words")
        for rule, why in RULES:
            if rule.search(line):
                out.append(f"{rel}:{n}: {why}: {line.strip()[:90]}")
    if len(lines) > MAX_LINES:
        out.append(f"{rel}: {len(lines)} lines, limit {MAX_LINES}: move area rules to a local AGENTS.md")
    return out


def all_docs() -> list[Path]:
    listed = subprocess.run(["git", "-C", str(ROOT), "ls-files", "-co", "--exclude-standard", "*.md"],
                            capture_output=True, text=True, check=True).stdout.split("\n")
    return sorted(p for p in (ROOT / f for f in listed if f) if p.exists() and is_agent_doc(p))


def main() -> int:
    args = sys.argv[1:]
    if args == ["--all"]:
        docs = all_docs()
        problems = [v for p in docs for v in check(p)]
        print("\n".join(problems))
        print(f"{len(problems)} violations in {len(docs)} files", file=sys.stderr)
        return 1 if problems else 0
    if args:
        problems = [v for a in args if is_agent_doc(Path(a)) for v in check(Path(a))]
        print("\n".join(problems))
        return 1 if problems else 0
    try:
        event = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0
    file = (event.get("tool_input") or {}).get("file_path")
    if not file or not Path(file).exists() or not is_agent_doc(Path(file)):
        return 0
    problems = check(Path(file))
    if problems:
        print("agent doc rules (AGENTS.md maintenance) broken, fix the whole file now:\n" + "\n".join(problems), file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
