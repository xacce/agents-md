---
name: implement
description: Lead one epic from start to merge as its single orchestrator - stages, child agents, tests of the touched parts, review over diff parts until clean, handover, merge. Run when the owner hands an epic over.
---

# implement

## role
- one orchestrator per epic, from the start to the merge; no other agent leads it.
- one epic in development at a time.
- children write code; the orchestrator plans, briefs, reads reports, decides.
- the epic issue is the task: `## Feature` = goal, `## Description` = what to build, `## Needs` = served by the code, `## Wishes` = seen working at the end.

## workspace
- the epic works in one slot: `.claude/tools/slot acquire <name> --issue N`.
- more slots only for children working in parallel on independent parts; a child works in one slot; the orchestrator merges child branches into the epic branch.

## stages
- at the start: `## Stages` in the epic body, a few stages with a checkbox each; a stage = a coherent part one child can finish.
- the first stage: every wish written as a test through the product (heavy included), red before the code; each later stage names the wishes it turns green.
- a stage is checked only when its wishes are seen working through the product; a wish red after its stage stops the next stage.
- the stage in work is marked; a finished stage is checked.
- banned: splitting into many small stages; a stage per function, file or fix.
- the epic body is the only progress record; no status comments, logs or reports in issues.

## children
- code-writing model: the project rules name it; the coder writes code, how to write it is decided before it starts by the deciding model the project rules name.
- causes are found by the deciding model, never by the coder; the coder gets the cause and the decision.
- brief: English, no prose: epic issue, stage, slot path, branch, the problem and the epic needs it serves, skills `write-code` and `write-tests`, the report format below.
- report: English, no prose, at most 15 lines: per need works / does not work and why, commits, tests run with result, open problems; never a restatement of the brief.
- a finished stage ends its child; the next stage gets a fresh child with a fresh brief.
- a report's "works" counts only after the orchestrator has seen the proving test green on the runner; an unseen claim is not done.
- a review finding goes to the coder with the cause and the decision of how, from the deciding model; never a bare defect list.
- a report starts the next step at once; no child, reviewer or free slot idle while work is open.

## own context
- the orchestrator reads reports, not diffs, logs or whole files; large output goes to files on the runner and is read trimmed.
- before its context grows large: done, next and open problems written into `## Stages`, so a fresh orchestrator continues from the issue.

## tests
- during work: a child runs only the tests of the code it wrote; never tests of neighbour units; heavy or long tests only the one of the feature it builds, to prove it works.
- epic end, before review: the tests of every touched unit and of every unit depending on it (project rules name the command); no heavy, no long, but the ones the epic needs.
- red = fixed at its cause by a child, under skill `write-tests`; never relaxed.

## review
- epic end, after the tests: skill `review` over the epic diff split into parts, one reviewer per part, in parallel.
- a review part = one coherent area of the diff (a subsystem, a rail), never a stage.
- during work: a part is reviewed early only when it is finished and later stages build on it.
- every real finding is fixed by a child; the fixed part is reviewed again; until every part is clean.
- a rejected finding: rejected with a reason in the orchestrator's decision, never dropped silently.

## handover
- review clean -> every wish seen working again at the branch head (heavy included) -> handover (full run, lint) -> merge into main, push -> `slot release` -> epic closed.
- handover runs in parallel over every free slot at the branch head (full run and lint parts each in its own slot); never one slot in a row.
- tails: new plain issues in English: the problem + findings under `Notes (found while discussing; may help, not a plan)`; never how; never in the epic.

## banned
- quests, acceptance runs, review per stage, status comments, non-English text in issues.
