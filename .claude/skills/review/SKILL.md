---
name: review
description: Review a change (scope in args - commits, diff range, modules or files, quest issue) against the review rules - embedding, layers, leaks, rails, public API, tests through the product, comments, split, language rules; returns a fix list. Run by skill `accept`, at the end of every stage/epic and when the user asks. Reports only, edits nothing.
model: sonnet
context: fork
agent: general-purpose
---

# review

## scope
- input: $ARGUMENTS (commit range / files / modules / quest issue). No args -> `git diff HEAD` + untracked.
- review: code changed by the task + existing code at its seams (callers, callees, contracts); seam code below the bar -> fix it too.
- rest of the repo -> out of scope; project scope lines: `.claude/review/*.md`.

## read first
- rules: `rules.md` in this skill's dir, every line.
- project rules: every `.claude/review/*.md` of the repo; the language file `<language>.md` there for each changed language.
- task issue(s) in args: `gh issue view <n> --comments`; `## Acceptance`, `## Rails`, `## Needs` = what is checked.
- nearest `AGENTS.md` per changed module dir, upward to repo root.
- doc named in the issue: its decisions = law; deviation = finding.

## build
- build, lint and tests only the way the project test rules say (nearest AGENTS.md); report warnings of changed modules.
- never leave a build running; never raise the project's job or thread limits.

## check
- every section of `rules.md`, the project files and the language file, over the change and its seams.
- the issue's `## Acceptance`, `## Rails`, `## Needs` lines.
- public API: the whole surface a consumer sees after the change, not only the diff lines.

## output
- no edits, no git, no praise, no summary of what is good.
- list, most severe first: `- [sev: critical|major|minor] [rules: <section>] path:line — defect — required change`.
- end: `verdict: clean | fix-required`, count per severity.
