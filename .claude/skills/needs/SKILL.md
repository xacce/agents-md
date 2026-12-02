---
name: needs
description: Needs gate for any product area - a blind pass (no code) and a directed pass (code + issues) find what the people building on the product need; a merge folds it into the epic description and refactors on the architecture rails. Run on a concept, a task set or an existing implementation, whenever the user asks.
---

# needs

## input
- $ARGUMENTS: area in a few words + the epic issue number; none for a bare concept.
- concept, epic or implemented code: the passes are the same; only what the merge rewrites differs.
- project consumer classes, rails, subsystems: `.claude/review/*.md` when present.

## run
1. write the blind brief by the `brief` rules of skill `needs-blind`; nothing else goes into it.
2. one message, two calls: skill `needs-blind` (args = brief) and skill `needs-directed` (args = area + issue numbers).
3. skill `needs-merge`, args = area + issue numbers + both outputs verbatim.
4. apply the merge (below).

## apply
- epic body (skill `epic`): `## Description` rewritten with the design changes and refactors; `## Needs` = the needs list; bare concept -> a new epic.
- needs list: English, plain words; per need why and what we want to make; no module, type or file names.
- the merge output is never posted as a comment; nothing but the epic body changes.
- chat (owner's language): what changed in the epic, short, plus the product choices the merge lists that the code and the recorded decisions do not answer; none -> none in chat.
- the owner accepts the needs list in chat; without it the epic is not handed to skill `implement`.

## after
- an accepted epic goes to skill `implement`.
- implementation is reviewed against `## Needs` of the epic (skill `review`).

## never
- never put our design, hypotheses, module or type names, chosen numbers or the directed output into the blind brief.
- never let the two passes see each other; the merge is the first place they meet.
- never drop a need for cost, format change or re-bake; out of scope only with a reason written in the issue.
- never land a need as a side path: it goes into the owning subsystem or a new one with its own contract.
