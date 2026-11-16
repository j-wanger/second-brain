---
name: A check holds only for the exact bytes it saw
aliases: [diff fingerprint, review binding, stamp on bytes]
kind: pattern
parent: null
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: quote-bound-judgment, type: supports, why: both tie a verdict to evidence code can re-check}
  - {to: score-decisions-as-made, type: supports, why: a verdict belongs to the state it judged}
---
Hash what was checked before and after the check, and attach the result to that hash. Any write in between voids the result, so a review cannot approve work that changed under it.

## Implementations
- notes/items/arxiv-org-abs-2608-08311.md: Ouroboros fingerprints the staged diff before and after review; any write during review aborts the commit
- bound: notes/items/gh-bretfisher-agent-concurrency.md: reusing a test result because the source tree matches does not prove equal tests when base, config or toolchain differ (unmeasured)
- notes/items/gh-dagoste-squadra.md: Squadra's prove snapshots the source before and after the test run, stores the proved tree by sha256, and review and close check against it (unmeasured)

## History
- 2026-11-15 b3: created from Ouroboros
- 2026-11-16 s2: hub review v2 applied (signed off): hub unchecked-verdicts
- 2026-11-16 b7: superseded-tip-guard attached (GitHub Actions concurrency docs); statement unchanged
- 2026-11-16 b8: bounded with agent-concurrency; statement unchanged
- 2026-11-16 b8: refined with Squadra; statement unchanged
