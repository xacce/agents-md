- owns: every file of the shared stack; a repo copies them byte-identical, a repo's own copy wins
- a change to a stack file in a producer repo is made here too: `tools/stack push -m MESSAGE` (diff: `tools/stack check`, consumers: `tools/stack pull`)
- no git pre-commit hook: checks run as Claude Code hooks and as passes at the epic end

## install
- copy with the same paths: `hooks/`, `tools/`, `skills/*`, `agents/needs-blind.md`, `settings.json`; take only what the repo uses
- project-only files, never here: `.claude/stack.json`, `.claude/review/*.md`, `.claude/release/steps.md`
- `.claude/*` gitignored in the repo: whitelist the copied paths and the project-only dirs and `stack.json`
- `settings.json`: every hook as `python3 "$CLAUDE_PROJECT_DIR/.claude/..."`; a repo without quests drops the slot and quest guard entries
- slot and quest tools find the main checkout through the git common dir: a hook run from a slot acts on the main checkout
- comment law: no hook; `python3 .claude/hooks/comment_law.py FILE...` at the epic end pass, needs `comment_law.extensions`
- skill `release` needs skill `changelog`

## .claude/stack.json
- one JSON object, every key optional; the docstring of each tool lists its keys: `tools/slot`, `tools/quest`, `hooks/agent_docs_lint.py`, `hooks/comment_law.py`
- the project folder is the main checkout of the repo a tool lives in; no path is hard-coded
- runner of builds (remote machine): object `remote` of `tools/slot`; without it everything runs locally

## project files read by the shared skills
- `.claude/review/*.md`: project rules for skills `review`, `accept`, `quests`, `needs*`; one topic per file; a language file is named by the language
- `.claude/release/steps.md`: release steps for skill `release`
- project rules never repeat a shared rule; a project line wins on a clash

## agent docs
- AGENTS.md <= 40 lines, SKILL.md and review files <= 60; `- fact` lines, `key: value`, no bracket tags, issue numbers, dates, history, attribution
- CLAUDE.md = imports only, first `@AGENTS.md`
- `python3 .claude/hooks/agent_docs_lint.py --all` prints 0 violations; skill `agent-docs` runs at the end of every stage and epic

## release
- before any publish (tag, release, release-repo push, package upload): skill `changelog`; the file ships in the package and is the release notes
- publishing needs the owner's consent; no changelog file -> no publish
