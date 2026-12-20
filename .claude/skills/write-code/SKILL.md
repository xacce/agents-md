---
name: write-code
description: Rules for every agent writing product code - the feature not the check, no silent killers, no test paths in runtime, build discipline, report format. Read before writing code.
---

# write-code

## read first
- `.claude/skills/review/rules.md`, every `.claude/review/*.md`, AGENTS.md on the path to each file you edit (or its catalog area, if root AGENTS.md routes there).
- tests you write: skill `write-tests`.

## the work
- the goal is the feature working through the product as the brief says; a green check is never the goal.
- done = the whole item works; a part not done is reported as not done.

## banned
- silent killers: a failure swallowed, ignored or turned into a default: `let _ =` on a result, `.ok()`, a default in place of an error, `else { continue }`.
- silent truncation or drop; a failure is returned or reported once with its cause on the project's log rail.
- in runtime code: a branch, flag, path, tolerance or "missing" case that exists for a test situation.
- claiming done what is not done; calling a thing impossible without having tried it.

## build
- write all the changes of a step, then build once; several build, lint and test steps in one runner call.
- never a separate runner call per command when one call can run them in sequence.
- runner calls run in the foreground; a turn never ends waiting on a build, a test or a monitor.

## report
- English, no prose, the format the brief gives.
