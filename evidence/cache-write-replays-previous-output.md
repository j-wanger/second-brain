---
name: "A round's cache write includes the previous reply"
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
In readable Claude sessions the next round's cache-write tokens were at least the previous round's output tokens on 98.0% of adjacent pairs, so subtracting output only approximates new context; it is not an identity.

## Sources
- sources/repos/uw-syfi__TraceLab.md: docs/prompt_cache_accounting.md; hidden thinking may not be replayed and tool logs can differ from model input

## History
- 2026-11-18 b162: created from the TraceLab repo study; token fields read naively misstate context growth
