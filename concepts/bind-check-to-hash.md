---
name: A check holds only for the exact bytes it saw
aliases: [diff fingerprint, review binding, stamp on bytes]
kind: pattern
parent: null
hubs:
  - {hub: agent-verification, edge: used_for, part: "keeping a passed check from approving changed work", conditions: "the checked artifact can be hashed (diff, brief, file set)", evidence: "Ouroboros commit gate design; not measured", cost: "one hash before and after the check"}
relations:
  - {to: quote-bound-judgment, type: supports, why: "both tie a verdict to evidence code can re-check"}
  - {to: score-decisions-as-made, type: supports, why: "a verdict belongs to the state it judged"}
---
Hash what was checked before and after the check, and attach the result to that hash. Any write in between voids the result, so a review cannot approve work that changed under it.

## Implementations
- notes/items/arxiv-org-abs-2608-08311.md: Ouroboros fingerprints the staged diff before and after review; any write during review aborts the commit

## History
- 2026-11-15 b3: created from Ouroboros
