---
name: quests
description: Prepare an epic before work starts - split it into quests and tasks, each quest one issue with scope, tasks, rails, acceptance lines and an acceptance test through the product; creates the quest issues and writes the brief of each quest agent. The only way a quest is created. Run by the epic master before taking an epic, and when the user asks.
---

# quests

## input
- $ARGUMENTS: epic issue number (label `epic`).
- context: the epic with comments, its sub-issues, `## Needs` lines, code at the seams, `.claude/skills/review/rules.md` + `.claude/review/*.md` (the rules quests are accepted by).
- quests come from the set the needs gate (skill `needs`) left for the area.

## who creates
- a quest is created only here: `.claude/tools/quest create --epic N --title T --body-file F` (label + sub-issue).
- refused without label `need-accepted` on the epic; that label is set only by `.claude/tools/quest accept --epic N` on the user's acceptance in chat.
- banned for any other agent: setting, removing or editing the `quest` label (guard `.claude/hooks/quest_guard.py`).

## quest
- quest = issue (label `quest`, sub-issue of the epic) = branch `<branch_prefix><N>-<name>` = task sequence; tasks = checklist in the body.
- every quest has an acceptance test task: a direct path through the product, updated or written.
- banned: a mockup as test data; a missing data pipeline is part of the quests.
- banned: one feature split over quests on several rails that do not know each other.
- dependencies between quests explicit; at most as many quests at once as there are slots (all epics together).
- an epic is planned for the slots and for calls: quests that keep all slots busy, no long chain of one; a quest sized by the calls of its agent.
- an acceptance test case is not heavy.

## quest body
- `## Scope`: what the quest delivers and what it does not.
- `## Tasks`: checklist.
- `## Rails`: per rail the product declares: what it gets, or `none: <reason>`.
- `## Acceptance`: one line per thing the feature declares, with the acceptance test case proving it.
- `## Acceptance test`: product path start to end, data path through the pipeline, test file.
- `## Needs`: needs gate lines the quest serves.
- `## Depends`: quests before it.

## brief (the master gives each quest agent)
- slot path (`slot acquire <name> --issue N`), quest issue, branch.
- context: the quest issue, `.claude/skills/review/rules.md`, `.claude/review/*.md`, AGENTS.md of the modules touched.
- acceptance (skill `accept`) = the same rules, every `## Acceptance` and `## Rails` line, the acceptance test.
- finish: build + lint + its own tests + tests of changed units + acceptance test green in the slot, pushed; no full runs, heavy never.
- red test = reported as is; fitting the test, its data or the lines is banned.
- side findings (improvements, unrelated bugs, tails): one plain issue each, linked from the quest.

## apply
- quest issues created by the tool in the epic order; the epic body lists them in that order.
- quests of the epic that already exist: body brought to the quest body (rails, acceptance lines, acceptance test task).
- chat: one line per quest; product choices only.
