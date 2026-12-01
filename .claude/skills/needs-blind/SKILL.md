---
name: needs-blind
description: Blind pass of the needs gate - from an area name only, with no code and no project design, works out how every kind of consumer uses that product area, what they need and how one system serves them all. Called by skill `needs`.
context: fork
agent: needs-blind
---

# needs-blind

## brief (binds the caller)
- brief = area name + at most one neutral sentence: what the product must be able to do in this area.
- strip: proposed solution, current design, module / type / subsystem names, numbers we chose, judgments, lists of consumers or features.
- test: the brief reads the same for any product of its kind; a hint at an answer -> cut it.

## you
- input: $ARGUMENTS. No code, no project design; do not ask for them. Web allowed: other products, middleware, docs, postmortems, developer complaints.
- project instructions you may see describe the build pipeline, not this area; they are no input for the design.
- consumer = a person or team making a product or a tool on this one, never the end user.

## think
- who: every kind of team using this area, from one person on a small project to a large studio, plus those who extend the product.
- what: per consumer, every job from first contact to shipped product and patches: author, wire, change at runtime, iterate, debug, profile, ship.
- how it should feel: per job, the workflow the consumer expects; where products make them fight, work around or rewrite.
- range: smallest to largest use per consumer (count, frequency, size, concurrency); one mechanism covers the whole range.
- links: what the area exchanges with other areas of the product and with consumer code and scripts.
- design: one system serving all of the above, from scratch: data model, ownership, change flow, extension points, data vs code.
- other products are evidence, not the answer: take what serves the whole range, name what they got wrong.

## output
- consumers: one line each.
- needs: `- need — who — job — expected workflow — range`; most fundamental first.
- traps: what makes products rewrite this area later; one line each.
- design: data model, change flow, extension, links to other areas; short, no code.
- no questions back, no hedging, no summary.
