---
name: changelog
description: Write the per-version changelog file (changelog/<version>.md) for any project before publishing a release. Mandatory before every release publish, tag, or release-repo push in any project. Machine-readable, English, terse.
---

# Changelog per release

- when: before any release publish: tag, `gh release create`, release-repo push, package upload. No changelog file -> no publish.
- scope: any project. Project rules may override path; format stays.
- reader: machines/agents, not humans. No prose, no marketing, no filler.

## Location
- file: one file per version: `changelog/<version>.md`. `<version>` = exact release version without `v` (`0.1.3`, `2.0.0-rc.1`).
- repo: file lives in the release repo / release branch (where published artifacts live). Project has no separate release repo -> `changelog/` in the main repo, release branch.
- immutable: published version file never rewritten. Fix -> next version notes it under `fixed`.
- read: release build reads `changelog/<version>.md`: ship it inside the package (`CHANGELOG.md` at package root or next to the binary).
- notes: pass it as release notes (`gh release create ... --notes-file changelog/<version>.md`).
- index: none. Version list = `ls changelog/`.

## Format
```
---
version: 0.1.3
prev: 0.1.2
date: 2026-11-01
commit: <full sha of last code commit in the release; the changelog commit itself excluded>
range: v0.1.2..<short sha>
breaking: no
---
## breaking
- [area] what stops working; migrate: exact action
## added
- [area] fact
## changed
- [area] old -> new
## removed
- [area] fact
## fixed
- [area] symptom fixed
## internal
- [area] fact affecting only devs/build, not users
```
- sections: fixed order as above. Empty section -> omit. `breaking: yes` iff `## breaking` present.
- line: `- [area] fact`. One fact per line. Area = module/subsystem/command short name, lowercase.
- ids: code identifiers, CLI flags, files, config keys, formats in backticks: `--taa`, `out/editor.json`, `lod: false`.
- changed: `old -> new` when a value/default/behavior shifts.
- lang: English. Present tense or noun phrase. No "we", "now", "this release", "improved", "various", "minor".
- first: first release: `prev: none`, `range: <root>..<sha>`, single `## added` listing shipped capabilities.

## Procedure
1. version: read from project manifest (`package.json`, `pyproject.toml`, version file). Must equal release tag minus `v`.
2. prev: last published tag (`git describe --tags --abbrev=0`, or highest `changelog/*.md`, or release repo's latest release). None -> first release.
3. collect: `git log --no-merges <prev>..HEAD`, `git diff --stat <prev>..HEAD`; read diffs for anything commit messages leave vague.
   Uncommitted changes going into the build count too.
4. classify each change into a section. Drop: pure refactors with no behavior change (-> `internal` only if devs need it), typo fixes, reverted pairs.
5. breaking check: removed/renamed CLI flags, config keys, file formats, APIs, defaults, data schemas, min versions -> `## breaking` with `migrate:`.
6. write `changelog/<version>.md` in release repo/branch. Commit with the release.
7. verify before publish: file exists; `version` = manifest = tag; `commit` = last code commit, only changelog commits after it; package contains it; release notes taken from it.

## Rules
- facts: only what is in the diff. No guessing, no plans, no TODOs.
- dedupe: one line per final effect, not per commit. Added then changed within range -> one `added` line with final state.
- size: as short as complete. No line restating another.
