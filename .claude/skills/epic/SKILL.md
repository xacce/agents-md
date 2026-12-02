---
name: epic
description: Write or rewrite an epic issue - the feature it delivers, what to build, its needs, wishes; English. The only shape of an epic. Run when the owner asks to form or rewrite an epic.
---

# epic

## shape (issue body, English)
- `## Feature`: what the consumer has at the end, as one feature; the goal of the epic.
- `## Description`: the problem and what has to exist at the end, plain text; every agreement of the discussion in it; never how: no steps, no task list, no "do X in Y".
- `## Needs`: the needs list of skill `needs`, one line per need.
- `## Notes`: optional; findings of the discussion (code seen, causes, traps); first line exactly `Notes (found while discussing; may help, not a plan)`.
- `## Wishes`: last of the owner's sections; what should be seen working, e.g. "make sure X goes through the whole cycle from A to B"; never the word test, no test or file names.
- `## Stages`: absent at creation; the implementer (skill `implement`) owns it.

## rules
- one epic = one issue; parts of it are never issues of their own.
- language: English for the issue, its title, comments, labels.
- the owner accepts Feature and Needs in chat before the epic is handed to skill `implement`.
- before saving a rewrite: every agreement of the discussion is listed and found in the new body.

## banned
- how-to anywhere: steps, file edit lists, plans; quests, tasks, task checklists, acceptance lines, acceptance tests, rails tables, dependency lists.
- status, progress or log comments on the issue.
