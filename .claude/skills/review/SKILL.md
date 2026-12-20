---
name: review
description: Review a change (scope in args - commits, diff range, modules or files, epic issue) against the review rules - embedding, layers, leaks, rails, public API, silent killers, tests, comments, split, language rules; returns a defect list. Run by skill `implement` over parts of the epic diff and when the user asks. Reports only, edits nothing.
model: opus
context: fork
agent: general-purpose
---

# review

## scope
- input: $ARGUMENTS (commit range / files / modules / epic issue). No args -> `git diff HEAD` + untracked.
- review: code changed by the task + existing code at its seams (callers, callees, contracts); seam code below the bar -> fix it too.
- rest of the repo -> out of scope; project scope lines: `.claude/review/*.md`.

## read first
- rules: `rules.md` in this skill's dir, every line; skills `write-code` and `write-tests`, every line.
- project rules: every `.claude/review/*.md` of the repo; the language file `<language>.md` there for each changed language.
- epic issue in args: `gh issue view <n>`; `## Feature`, `## Description`, `## Needs`, `## Wishes` = what is checked.
- nearest `AGENTS.md` per changed module dir, upward to repo root; where root AGENTS.md routes dir rules to a knowledge catalog: the catalog area of each changed dir.
- doc named in the issue: its decisions = law; deviation = finding.

## build
- build, lint and tests only the way the project test rules say (nearest AGENTS.md or catalog area); report warnings of changed modules.
- never leave a build running; never raise the project's job or thread limits.

## check
- every section of `rules.md`, the project files and the language file, over the change and its seams.
- the issue: the feature real and whole, every `## Needs` line served, every wish seen working; a part claimed done and not done = finding.
- the task or issue description, line by line, followed through the real code (real callers and commands, not test stubs).
- each line tried to break with the cases it names or implies: missing or empty input, an error from a callee, other work at the same time.
- what the diff changes, followed to everything that uses it: a bug it causes elsewhere (a caller, another module, a flow that worked before) = finding.
- a bug finding says how it fails in normal use; reproduce it when cheap.
- no finding: hypotheticals (a crash between two writes, another version running beside, numbers at some scale).
- every test in the change: fails when the thing it names is broken; else a fake = finding.
- public API: the whole surface a consumer sees after the change, not only the diff lines.

## output
- no edits, no git, no praise, no summary of what is good.
- English, no prose.
- list, most severe first: `- [sev: critical|major|minor] [rules: <section>] path:line — defect — the rule or epic need it breaks`.
- end: `verdict: clean | fix-required`, count per severity.
