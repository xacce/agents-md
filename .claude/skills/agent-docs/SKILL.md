---
name: agent-docs
description: Maintain agent context files (AGENTS.md + CLAUDE.md import, knowledge/*.md, repo skills, `.claude/review/*.md`) for the dirs touched by a task (scope in args); keep them current, minimal, split by responsibility. Run at the end of every stage/epic, after review fixes, and when the user asks. Edits agent docs only.
model: sonnet
context: fork
agent: general-purpose
---

# agent-docs

Reader: an agent about to change code in this dir. It reads the code itself; the doc gives direction only.

## What a line may say
- what the dir owns and what it does not (one line each)
- a rule the code does not show and that breaks something when ignored: invariant, contract with another module, layer limit
- a trap that costs time (one clause why)
- a non-default command needed to build/test here
- where to look next: `see <path>: <what it answers>`, only when the reader would not find it by itself

## What never goes in
- issue/PR numbers, dates, who decided, history (was, renamed, removed, replaces), status, plans
- lists the code gives: files, modules, functions, types, fields, test names and what each test asserts, fixture contents, numbers set in code
- explanations for humans, examples, prose, motivation beyond one clause
- facts of another dir (link the owner instead), repeats of a parent doc
- children lists: an agent opening a file in a dir gets that dir's CLAUDE.md loaded; link a child only for a cross-cutting rule

## Format
- English. One fact per line: `- fact`. `key: value` when it fits. No bracket tags. Line <= 180 chars.
- `## topic` headers only when the file has two or more real topics.
- AGENTS.md <= 40 lines; SKILL.md <= 60. Over -> cut what code shows first, then split by responsibility.
- next to each AGENTS.md: CLAUDE.md = `@AGENTS.md` (imports only).
- no AGENTS.md for a dir with nothing non-obvious; delete one that becomes empty (and its CLAUDE.md, and links to it).
- root AGENTS.md routes dir rules to a knowledge catalog: no nested AGENTS.md; dir rules = catalog text of its area, same format.

## Guard
- `.claude/hooks/agent_docs_lint.py` (PostToolUse hook in `.claude/settings.json`) rejects issue numbers, dates, tags, attributions, history words, long lines, long files.
- whole-repo check: `python3 .claude/hooks/agent_docs_lint.py --all` (plain python, runs anywhere). Touch a file -> it must pass whole, not only your lines.
- never touch: sections listed in `foreign_sections` and files matching `skip_globs` of `agent_docs` in `.claude/stack.json`.

## Process
1. scope: $ARGUMENTS (commit range / modules / dirs); none -> dirs of `git diff HEAD` + untracked.
2. per doc in scope: read the code change; rewrite the doc to the rules (whole file); delete stale lines; code wins over doc.
3. run the lint on the touched files; fix until clean.
4. no git.

## Output
- files changed/created/deleted, one line each; contradictions code vs design doc, if any.
