---
name: epic
description: Write or rewrite an epic issue - the feature it delivers, what to build, its needs, wishes; English. The only shape of an epic. Run when the owner asks to form or rewrite an epic.
---

# epic

## shape (issue body, English)
- `## Feature`: what the consumer has at the end, as one feature; the goal of the epic.
- `## Description`: what has to be built, plain text; every agreement of the discussion in it; no task list, no checklist.
- `## Needs`: the needs list of skill `needs`, one line per need.
- `## Wishes`: last section; what should be seen working, e.g. "make sure X goes through the whole cycle from A to B"; never the word test, no test or file names.
- `## Stages`: absent at creation; the implementer (skill `implement`) owns it.

## rules
- one epic = one issue; parts of it are never issues of their own.
- language: English for the issue, its title, comments, labels.
- the owner accepts Feature and Needs in chat before the epic is handed to skill `implement`.
- before saving a rewrite: every agreement of the discussion is listed and found in the new body.

## banned
- quests, tasks, task checklists, acceptance lines, acceptance tests, rails tables, dependency lists.
- status, progress or log comments on the issue.
