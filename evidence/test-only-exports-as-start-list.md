---
name: Start a test cut from the list of exports only tests reference
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
To cut tests that pin internals, start from a deterministic list of exports referenced outside their own file only by tests, instead of reading every test file.

## Sources
- notes/items/knip-dev-features-production-mode.md: the note's regex approximation over one repo, not knip; inferred

## History
- 2026-11-16 b61: created from knip's production mode docs
