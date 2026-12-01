---
name: accept
description: Acceptance of a quest feature in its own branch - review of the branch, its acceptance test through the product in its slot, every `## Acceptance` and `## Rails` line proven; verdict accepted or not (fix list to the quest). Merging into main is a separate process.
---

# accept

## input
- $ARGUMENTS: quest issue number.
- context: the quest issue with comments (`gh issue view <n> --comments`); slot and branch: `.claude/tools/slot status` of the main checkout.

## acceptance consists of
- the feature as it is in its pushed branch; main is not part of it.
- skill `review`, args = the branch's commits + quest issue number.
- in the slot: the quest finish of the project test rules and every acceptance test case the quest names; heavy never (epic handover).
- every `## Acceptance` line proven by its case: green, through the product start to end, no mockup.
- every `## Rails` line served and tested; `none` only with a reason.

## verdict
- accepted = review clean (every finding fixed), all green, every line proven; the feature is done in its branch.
- size limits and comment law: not checked in a quest, never a finding; they belong to the epic end pass.
- not accepted = its fix list (findings, unproven lines, red tests as is) is a comment on the quest issue.
- fix list = every finding of the whole branch at once, in one pass; handing findings out piecemeal over rounds is banned.
- a small fix round: accepted by the master by its diff, no new acceptance run.
- red test = reported as is; relaxing the test, its data or the lines is banned.
- merging into main: a separate process, not part of acceptance.

## epic end
- first the size and comment pass on main: the project size guard and `.claude/hooks/comment_law.py` over the epic's touched sources.
- over the limit: deleted or split by responsibility, until both are clean.
- then the epic handover of the project test rules on main: full build, full test run, heavy included.
- heavy of the handover: split by unit over the free slots, in parallel; no free slot = wait, a freed slot takes the next part.
- skill `agent-docs` over the epic's commits.

## banned
- code edits by the master in a slot.
- a line proven by a unit test only, or by a test on mockup data.
