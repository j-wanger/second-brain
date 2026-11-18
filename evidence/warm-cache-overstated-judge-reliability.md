---
name: A warm response cache overstated judge reliability
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
Warm-cache runs reused judge answers for identical prompts and overstated reliability; measured with the cache off, one drift scenario went from 0/4 to 4/4 once the fact check got the replay-observed value.

## Sources
- sources/repos/lloydjf__ratchet.md: docs/VERIFIED.md; one seeded scenario, 4 runs

## History
- 2026-11-18 b138: created from the Ratchet repo study
