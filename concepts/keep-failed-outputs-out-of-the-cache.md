---
name: A failed output is never reused as a valid result
aliases: [cached dud, replayed failure]
kind: principle
parent: null
theme: harness-engineering
hubs:
  - {hub: repeated-mistakes, role: primary}
relations: []
---
Do not let later runs reuse a failed model output as a valid result, such as from a request-keyed cache. Keep diagnostics or checked partial results only with their status, and do not treat a valid empty result as failure.

## Implementations
- sources/repos/tobi__qmd.md: src/store.ts: a cached query expansion is keyed per query and model, so a dud left in place would be replayed deterministically on every warm repeat (unmeasured)

## History
- 2026-11-18 f-b160: created (verifier b160, log 21286): the b160 store_gap said no idea covers keeping failed or empty model outputs out of a cache, and PROCESS resolves such a gap as new, not as an attach to the nearest idea (hybrid-retrieval); drop-cached-empty-expansion re-attached here and void-failed-judge-result-for-retry attached as a second technique; no hub's sentence names replaying a stored failure (closest repeated-mistakes)
- 2026-11-26 harness-engineering closeout: statement and name replaced per the owner's walkthrough answer on harness-engineering/4 (sources/owner/2026-11-26-walkthrough-harness-engineering-4-recovery.md); reviewer-accepted wording (review/harness-engineering-4-idea-rewordings-2026-11-26.md); unsigned, so a direct edit
