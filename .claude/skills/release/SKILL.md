---
name: release
description: Publish a release of the product - changelog, build through the project release steps, publish, cleanup. Run when the owner asks for a release.
---

# release

- steps of this repo: `.claude/release/steps.md`; absent -> ask the owner for them, never invent them
- changelog first: skill `changelog` writes `changelog/<version>.md` in the release repo or branch; commit + push it there
- ship the changelog inside the package and pass it as the release notes
- publishing (tag, release, registry, release repo push) needs the owner's consent
- before publish: the full run and every heavy test of the project steps, in parallel over free slots; red = no release
- red build or test = reported as is; no release without the changelog file
