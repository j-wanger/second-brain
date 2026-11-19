---
name: A failed or empty model output is not kept as a reusable result
aliases: [cached dud, replayed failure]
kind: principle
parent: null
theme: harness-engineering
hubs:
  - {hub: repeated-mistakes, role: primary}
relations: []
---
Do not keep a failed or empty model output where later runs reuse it, such as a cache keyed by the request; discard it so the next run retries instead of replaying the same miss.

## Implementations
- sources/repos/tobi__qmd.md: src/store.ts: a cached query expansion is keyed per query and model, so a dud left in place would be replayed deterministically on every warm repeat (unmeasured)

## History
- 2026-11-18 f-b160: created (verifier b160, log 21286): the b160 store_gap said no idea covers keeping failed or empty model outputs out of a cache, and PROCESS resolves such a gap as new, not as an attach to the nearest idea (hybrid-retrieval); drop-cached-empty-expansion re-attached here and void-failed-judge-result-for-retry attached as a second technique; no hub's sentence names replaying a stored failure (closest repeated-mistakes)
