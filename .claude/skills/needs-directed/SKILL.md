---
name: needs-directed
description: Directed pass of the needs gate - verifies and enriches the current design of a product area against named consumer classes, the issues and the code; finds missing needs and crutches. Called by skill `needs`.
context: fork
agent: general-purpose
---

# needs-directed

## input
- $ARGUMENTS: area + the epic issue number. Read the issues with comments, the code of the area and of every subsystem it touches, nearest AGENTS.md or catalog area.
- no issues -> the area as the code has it; no code -> the design from the issues only.
- issues: `gh issue view <n> --comments` from the project folder. No build, no remote runner.
- project consumer classes, rails, subsystems: `.claude/review/*.md` when present; they add to the classes below.

## consumers (check each separately)
- solo / small team: no tools programmer; defaults that work, setup by data only.
- mid studio: own tools and pipelines, mixes data and code.
- large studio: huge content, many teams in parallel, streaming, strict frame and memory control, profiling, automation.
- script authors / modders: script API and data only, no native code.
- extenders: new backends, formats, nodes through native plugins.
- agents via the control API: drive and inspect the area without a UI.
- pipeline authors: converters in native code or scripts that bring data into the product.

## check per consumer
- jobs: author, wire to consumer logic, change at runtime (one item, any number of items, every frame), iterate live, debug, profile, ship, patch.
- range: smallest to largest use; any count changed or moved at any moment by one path, no special cases.
- surface: native facade, scripts, control API, data formats, tools; one concept has one shape everywhere.
- links: what the area exchanges with other subsystems; who owns what.
- rails: native code, scripts and converters can do about the same through one rail; one rail only, or two rails that do not know each other = crutch.
- API: available on every rail and conforming to the product as a mature format (one name and shape, typed errors, docs, complete).
- leaks: code in a provider module needed by and tied to one consumer only = crutch.
- embedding: each need lives in the owning subsystem or a new one with a contract; side path, duplicate mechanism, one-caller API = crutch.
- idle: an area with nothing changing costs nothing.

## output
- per need: `- need — consumer — status: covered | missing | crutch | contradicts — where (issue or path:line) — embedding: owner + how`.
- design changes: what the issues must say instead, one line each.
- design changes and refactors of existing code, one line each.
- most fundamental first; no praise, no questions back.
