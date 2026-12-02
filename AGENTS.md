- owns: the shared agent stack (rules, skills, hooks, tools) that product repos copy; this repo is the source of every file of it
- stack files, install, config, hook wiring: `.claude/AGENTS.md`

## epics
- epic = one issue (skill `epic`): feature, description, needs, wishes; English; no quests, no tasks, no sub-issues for its parts
- flow: skill `epic` + skill `needs` -> the owner accepts feature and needs in chat -> skill `implement` (one orchestrator) -> merge into main
- one epic in development at a time; its orchestrator decides stages, children and their parallel work
- issues, comments, skills, agent briefs and reports: English, no prose; no status or log comments in issues
- any issue: the problem and findings only, never how to do it (steps, plans, "do X in Y"); findings open with the line `Notes (found while discussing; may help, not a plan)`
- code-writing children: a fast model; reviewers: the strongest model (skill `review`)
- rules of code and tests: skills `write-code`, `write-tests`, `skills/review/rules.md` + `.claude/review/*.md`
- worktrees: only slots leased by `.claude/tools/slot`; any other worktree is blocked by hook; never switch branch in a slot
- a slot is always freed: hooks park and free it when its session ends; idle slots are reclaimed

## tests
- during work: build + own tests only; never neighbour units' tests or full runs; heavy (>= 1 s, marked and named heavy) only the one of the feature in work
- epic end: changed + dependent tested -> review over diff parts until clean -> size/comment pass -> handover, parallel over free slots: full build, full tests; never heavy
- heavy: all of them run only before a release publish (skill `release`)
- red test = reported as is; never fit results to tests; runtime code never bends to tests (no conditions, flags, paths for tests)
- no mockup in tests: test data passes through the product's own pipeline; a missing pipeline is built, never mocked
- a feature is done only through a direct path through the product, start to end, covering all it declares

## size and comments
- file <= 1000 lines, build unit <= 10,000 lines; split by responsibility, not by cutting
- comments: only what code can't say; <= 2 lines each, <= 5% of lines; English only; no file header comments
- size and comment law are checked at the epic end pass only, never during work
