---
name: needs
description: Needs gate for any product area - a blind pass (no code) and a directed pass (code + issues) find what the people building on the product need; a merge folds it into the tasks and refactors on the architecture rails. Run on a concept, a task set or an existing implementation, whenever the user asks.
---

# needs

## input
- $ARGUMENTS: area in a few words + issue numbers of the current design (epic, tasks); none for a bare concept.
- concept, task set or implemented code: the passes are the same; only what the merge rewrites differs.
- project consumer classes, rails, subsystems: `.claude/review/*.md` when present.

## run
1. write the blind brief by the `brief` rules of skill `needs-blind`; nothing else goes into it.
2. one message, two calls: skill `needs-blind` (args = brief) and skill `needs-directed` (args = area + issue numbers).
3. skill `needs-merge`, args = area + issue numbers + both outputs verbatim.
4. apply the merge (below).

## apply
- full merge output -> comment on the epic issue; bare concept -> the issue the user names or a new epic.
- each task issue body rewritten: design changes + `## Needs` lines (need -> owner in the architecture -> how it is embedded).
- new subtasks -> issues linked from the epic, in the epic order.
- implemented code marked missing / crutch / contradicts -> refactor subtasks in the same epic.
- needs list: one issue, label `needs`, sub-issue of the epic; in the user's language, plain words for a human.
- needs list content: per need why and what we want to make; no module, type or file names.
- chat: what changed in the task set, short, plus the product choices the merge lists that the code and the recorded decisions do not answer; none -> none in chat.
- `need-accepted` on the epic = the user accepted its needs list in chat; set only by `.claude/tools/quest accept --epic N`; without it the epic is not taken into work.

## after
- the set of an epic with `need-accepted` goes to skill `quests` (quests, acceptance lines, acceptance tests).
- implementation is reviewed against `## Needs` of its issue (skill `review`, via skill `accept`).

## never
- never put our design, hypotheses, module or type names, chosen numbers or the directed output into the blind brief.
- never let the two passes see each other; the merge is the first place they meet.
- never drop a need for cost, format change or re-bake; out of scope only with a reason written in the issue.
- never land a need as a side path: it goes into the owning subsystem or a new one with its own contract.
