---
name: write-tests
description: Rules for every agent writing or changing tests - what a test proves, the bans on mockups, fitting, faked proof and core crutches. Read before writing or changing a test.
---

# write-tests

## a test
- tests only what it names; a test that stays green when that thing is broken is a fake.
- data passes through the product's own pipeline; the project files name the only allowed step.
- an error met while testing that is not the subject of the test: a tail, reported; never fixed with a crutch in core.
- red = reported as is.
- where tests live, how they run, heavy and long marks: the project rules.

## banned
- mockup data; test data shaped so the test passes.
- fitting results to tests: changing expected values, loosening asserts, accepting any message, deleting cases or parts of a case to turn it green.
- changing product source so a test can pass: an `if`, flag, path or "not loaded" case in runtime because the test can not load or reach something.
- faked proof: private hooks with injected values in place of the product path; asserts that can not fail; both branches of the code giving the same observed result.
- heavy and long tests during work, except the one of the feature in work, run to prove it works.
