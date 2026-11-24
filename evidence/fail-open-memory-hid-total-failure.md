---
name: A fail-open memory step hid that every recall was refused
kind: finding
attached_to:
  - {to: no-silent-failure, as: evidence+}
  - {to: per-turn-retrieval-fails-open, as: evidence-}
---
As shipped, every per-turn memory recall was refused, since the store caps questions at 2,000 characters and the harness sent about 4,018; fail-open let every turn run without memory. Trimming the question to the member's text made every recall accepted.

## Sources
- sources/repos/garrytan__g-harness-evals.md: docs/gbrain-arm.md; one seeded trial before the fix and one rerun after, a preflight gate, not a counted run

## History
- 2026-11-23 b179: created from g-harness-evals note item 36 (measurement lens)
