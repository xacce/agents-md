- owns: the shared agent stack (rules, skills, hooks, tools) that product repos copy; this repo is the source of every file of it
- stack files, install, config, hook wiring: `.claude/AGENTS.md`

## epics and quests
- epic = an issue (label `epic`); its master splits it into quests, leases slots, briefs quest agents, verifies, merges, frees slots; never edits code in a slot
- epic flow: skill `needs` -> label `need-accepted` on the epic (set by the user only) -> skill `quests` -> slots -> skill `accept` per quest -> epic end
- no epic is taken into work without `need-accepted`; `quest create` refuses without it
- quest = one issue (label `quest`, sub-issue of the epic) = one agent = one slot = one branch `quest/<N>-<name>` from main
- a quest is created only by skill `quests` (`.claude/tools/quest`); the `quest` label by hand is blocked by hook
- worktrees: only slots leased by `.claude/tools/slot`; any other worktree is blocked by hook; work only inside the slot; never switch branch in a slot
- all slots busy: wait or ask the master; never work elsewhere; at most as many quests at once as slots
- epics are planned for the slots and for calls: quests keep all slots busy, no long chain of one, a quest sized by the calls of its agent
- accept: skill `accept` accepts a quest in its own branch; fix list = the whole branch in one pass; a small fix round is accepted by the master by its diff
- finish: main merged into the quest branch in its slot, built, tested, pushed; the master fast-forwards main (`git merge --ff-only`), then frees the slot
- a slot is always freed: hooks park and free it when its session ends; idle slots are reclaimed
- side findings (improvements, unrelated bugs, tails): one plain issue each, linked from the quest

## tests
- a quest runs only its own tests and tests of changed units; no full runs; heavy (>= 1 s, marked and named heavy) never
- epic end: size and comment pass on main (delete, split), then handover: full build, full tests, heavy split over free slots in parallel
- red test = reported as is; never fit results to tests; runtime code never bends to tests (no conditions, flags, paths for tests)
- no mockup in tests: test data passes through the product's own pipeline; a missing pipeline is built, never mocked
- a feature is accepted only through a direct path through the product, start to end, covering all it declares

## size and comments
- file <= 1000 lines, build unit <= 10,000 lines; split by responsibility, not by cutting
- comments: only what code can't say; <= 2 lines each, <= 5% of lines; English only; no file header comments
- size and comment law are never quest findings; they are checked at the epic end pass only
