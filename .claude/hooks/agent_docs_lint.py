#!/usr/bin/env python3
"""Lint of agent-facing docs (AGENTS.md, CLAUDE.md, knowledge/*.md, repo skills).

Hook mode (PostToolUse, JSON on stdin): checks the written file; violation -> stderr + exit 2 (agent must fix).
`--all`: checks every agent doc of the repo; prints violations, exit 1 if any.
`<path>...`: checks those files.
Rules live here and in .claude/skills/agent-docs/SKILL.md; keep both in step.
Config: object `agent_docs` of `.claude/stack.json` (all keys optional).
  skip_globs         globs (matched at any depth) of generated docs the lint ignores (`**` crosses dirs), e.g. `knowledge/**/reference/**`
  foreign_sections   `## ` headers of sections written by another tool; their lines are not checked
  long_line_exempt   exact lines allowed past the line limit (a verbatim line other tools match)
"""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MAX_LINES = 40
MAX_SKILL_LINES = 60
MAX_LINE = 180
_CONF = ROOT / ".claude" / "stack.json"
CONF = json.loads(_CONF.read_text()).get("agent_docs", {}) if _CONF.exists() else {}
FOREIGN = set(CONF.get("foreign_sections", []))
EXEMPT = set(CONF.get("long_line_exempt", []))


def glob_re(glob: str) -> re.Pattern:
    out, i = "", 0
    while i < len(glob):
        if glob.startswith("**/", i):
            out, i = out + "(?:.*/)?", i + 3
        elif glob.startswith("**", i):
            out, i = out + ".*", i + 2
        elif glob[i] == "*":
            out, i = out + "[^/]*", i + 1
        else:
            out, i = out + re.escape(glob[i]), i + 1
    return re.compile("(?:.*/)?" + out + "$")


SKIP_GLOBS = [glob_re(g) for g in CONF.get("skip_globs", [])]
SKIP_DIRS = {"target", ".git", "node_modules", ".claude/worktrees"}

RULES = [
    (re.compile(r"(?<![\w/&])#\d+\b"), "issue/PR number: the doc states the rule, not where it came from"),
    (re.compile(r"\b20\d\d-\d\d-\d\d\b"), "date: no history in agent docs"),
    (re.compile(r"^\s*(?:[-*]|#+)\s*\[[^\]]*\]"), "bracket tag at line start: write the fact itself (`key: value` or a plain line)"),
    (re.compile(r"\((?:user|users)\b|\buser (?:law|words|decided|said)\b", re.I), "attribution: state the rule, not who said it"),
    (re.compile(r"\b(?:no longer|used to|was renamed|renamed from|removed in|formerly|previously|for now|TODO)\b", re.I),
     "history/status: describe what is, not what was or will be"),
]


def is_agent_doc(path: Path) -> bool:
    try:
        rel = path.resolve().relative_to(ROOT)
    except ValueError:
        return False
    parts = rel.parts
    if any(p in SKIP_DIRS for p in parts) or "/".join(parts).startswith(".claude/worktrees"):
        return False
    if any(g.match("/".join(parts)) for g in SKIP_GLOBS):
        return False  # generated docs
    if subprocess.run(["git", "-C", str(ROOT), "check-ignore", "-q", str(rel)]).returncode == 0:
        return False  # not the repo's file (installed tools, outputs)
    if path.name in ("AGENTS.md", "CLAUDE.md"):
        return True
    if path.suffix == ".md" and "knowledge" in parts:
        return True
    if path.suffix == ".md" and parts[0] == ".claude" and len(parts) > 2 and parts[1] in ("skills", "review", "release"):
        return True
    return False


def check(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    out = []
    rel = path.resolve().relative_to(ROOT)
    if path.name == "CLAUDE.md":
        imports = text.split()
        if imports[:1] != ["@AGENTS.md"] or not all(i.startswith("@") for i in imports):
            out.append(f"{rel}: CLAUDE.md holds imports only, first `@AGENTS.md`")
        return out
    lines = text.splitlines()
    in_code = False
    body = 0
    front = path.name == "SKILL.md" and lines[:1] == ["---"]
    foreign = False
    for n, line in enumerate(lines, 1):
        if line.startswith("## "):
            foreign = line.strip() in FOREIGN
        if foreign:
            continue
        if front:
            if n > 1 and line == "---":
                front = False
            continue
        if line.startswith("```"):
            in_code = not in_code
            continue
        if in_code or not line.strip():
            continue
        body += 1
        if len(line) > MAX_LINE and line not in EXEMPT:
            out.append(f"{rel}:{n}: line over {MAX_LINE} chars: one fact per line, cut words")
        for rule, why in RULES:
            if rule.search(line):
                out.append(f"{rel}:{n}: {why}: {line.strip()[:90]}")
    limit = MAX_SKILL_LINES if path.name == "SKILL.md" or (rel.parts[0] == ".claude" and path.name != "AGENTS.md") else MAX_LINES
    if body > limit:
        out.append(f"{rel}: {body} lines, limit {limit}: drop what code/grep shows, or split by responsibility")
    return out


def all_docs() -> list[Path]:
    listed = subprocess.run(["git", "-C", str(ROOT), "ls-files", "-co", "--exclude-standard", "*.md"],
                            capture_output=True, text=True, check=True).stdout.split("\n")
    return sorted(p for p in (ROOT / f for f in listed if f) if p.exists() and is_agent_doc(p))


def main() -> int:
    args = sys.argv[1:]
    if args == ["--all"]:
        problems = [v for p in all_docs() for v in check(p)]
        print("\n".join(problems))
        print(f"{len(problems)} violations in {len(all_docs())} files", file=sys.stderr)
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
    if not file or not is_agent_doc(Path(file)) or not Path(file).exists():
        return 0
    problems = check(Path(file))
    if problems:
        print("agent doc rules (.claude/skills/agent-docs/SKILL.md) broken, fix the whole file now:\n" + "\n".join(problems), file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
