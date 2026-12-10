# review rules

- reader: the agent before writing code and the reviewer; one set of rules for both.
- project rules: `.claude/review/*.md` of the repo add to these; language files are `<language>.md` there.
- severity: `critical` where a line says so, else `major`; `minor` only for seam code the task did not change.

## embedding
- every feature is systemic: part of the architecture, not a local patch; holds unless the task says otherwise.
- banned: one-off path for one caller, test-only branch in runtime code, special case for a fixture, magic constant instead of a contract.
- banned: bypass of the subsystem that owns the concern.
- banned: duplicate mechanism; second source of truth (own refcount, cache, key map) for data another layer owns.
- each `## Needs` line of the epic is served by the code, not by a side path.
- banned: silent killers: a failure swallowed, ignored or turned into a default; it is returned or reported once with its cause.
- reachable from the real pipeline of the product, not only from a test rig.

## layers
- each module/type answers one question; name = responsibility.
- dependency direction: core <- contracts <- implementations <- glue <- tests; core never knows consumers.
- no internal type in public API; no context of one layer in another; no lifetime/ownership escape.
- every alloc/handle/request: one owner, one release path; unload mirrors load.
- critical: a new copy or staging on a data path between its source and its destination.
- no heap allocation per entity/asset in hot paths; allocate at construction.
- a reader finds load / use / release of a resource in one place.

## leaks
- leak: a module with N consumers keeps code needed by and tied to only one of them (function, field, flag, branch, type, constant shaped for it).
- banned: leaks.

## rails
- a product with several surfaces (native API, scripts, tools) serves one feature through one rail for all of them.
- banned: surfaces reaching one feature by two rails that do not know each other.
- a script or tool function binds its native one: same contract, error, docs.

## public API = the product in a mature format
- scope: items reachable by consumers of the product; the project files name them.
- consistent and complete, never a stub: no create without destroy/query, enable without disable/list, set without get, unless the issue says why.
- one concept has one name and shape across surfaces and subsystems (units, arg order, error kind, id type).
- never visible to a consumer: internal type, raw index, untyped error, panic, test-only helper.
- every public item documented (what, units, side, when valid, errors).
- shaped for the consumer class, not the one current caller; review the whole surface the consumer sees after the change.

## tests
- rules of writing tests: skill `write-tests`; every line binds the reviewer too.
- tests are needed; a feature is never done without a path through the product, start to end, covering what the epic declares.
- critical: a mockup in tests; all test data passes through the product's own pipeline.
- the only allowed mockup: data that passed a confirmed step of that pipeline; the project files name the step.
- banned: a mockup in place of a missing pipeline or of an expensive or slow test; a missing pipeline is built.
- GOLDEN: never fit results to tests: red test = report as is; no tuning, rule or patch to turn it green.
- GOLDEN: runtime code never bends to tests: no conditions, flags or paths for test situations.
- a test outside an area never lists every area's items by name
- heavy tests (>= 1 s): marked and named heavy; never during work, only at the epic handover.

## comments
- no file header comments (doc comments a rule asks for stay); English only.
- comment only what code can't say: why, invariant, non-obvious constraint; never restate code.
- <= 2 lines per comment; comment lines <= 5% of file lines; docs of public items are not comments.
- guard: `.claude/hooks/comment_law.py` over the epic's touched sources at the epic end.

## split
- size limits: file <= 1000 lines, build unit within the project's size limit (tests count, generated files not); a file past 600 with a second concern -> split.
- size is checked at the epic end.
- by responsibility: one purpose per part, name = content; banned: `part1`/`part2`, `utils`/`misc` dumps, cuts through one piece of logic.
- split = architecture task (what each part owns, its interface, dependency direction), not a cut to fit the limit.
- trace of one part inside another (wrapper, re-export, alias, copy, leftover field/import, "moved to" comment) = wrong boundary.
