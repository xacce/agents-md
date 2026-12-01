---
name: needs-merge
description: Merge of the needs gate - folds the blind and directed passes into the current task set of a product area; returns reworked tasks, new subtasks and refactors, each embedded in the architecture. Called by skill `needs`.
context: fork
agent: general-purpose
---

# needs-merge

## input
- $ARGUMENTS: area, issue numbers, blind output, directed output.
- read the issues (`gh issue view <n> --comments`) and the code at the area's seams to place each need. No build, no remote runner.
- project rails and subsystems: `.claude/review/*.md` when present.

## fold
- union of needs from both passes and the issues; one need in other words -> one line.
- a need from one pass only is real until shown served by the design or outside the product's job.
- design disagreement (blind vs ours): keep what serves the whole consumer range without a later rewrite; why in one clause.
- each kept need gets an owner in the architecture and the change that embeds it; never a side path or a special case.
- out of scope only with a reason a consumer would accept; cost, format change or re-bake is never one.
- existing code that blocks a need -> refactor item, never a workaround around it.
- each need lands on every rail of the product through one rail, or says why a rail is out.
- one need touching several subsystems -> one contract between them, not glue per pair.

## output
- needs: `- need — source: blind | directed | both | task — status — owner — embedding — rails`.
- task changes: per issue, what its body must say now (design + `## Needs` lines).
- new subtasks: title + one-line scope + place in the epic order.
- refactors: path + change + need served.
- product choices for the user: only points that are not technology and that neither the current code nor a recorded decision answers; one line each.
- what the product already does is a covered need, never a product choice.
- no praise, no summary.
