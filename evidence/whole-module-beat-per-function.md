---
name: Filling a whole module at once beat one function at a time
kind: finding
attached_to:
  - {to: generation-unit-size-matters, as: evidence+}
---
Rebuilding stubbed libraries, filling a whole module in one call passed 17.8%, against 12.4% filling one function at a time.

## Sources
- notes/items/gh-commit-0-commit0.md: Commit0 ablation, one model

## History
- 2026-11-16 b14: created from Commit0
- 2026-11-16 f-b14: moved from small-shards-localize-failures (evidence-) to the new idea generation-unit-size-matters (evidence+) (verifier b14: sharding a change to localize test failures is neither supported nor limited by a generation-granularity result)
