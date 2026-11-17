---
name: Evaluate a random share of what a filter skips
aliases: [selective feedback, counterfactual exploration, explore past the screen]
kind: principle
parent: null
hubs:
  - {hub: self-improvement-stalls, role: primary}
  - {hub: unchecked-verdicts, role: also}
relations:
  - {to: search-from-an-archive, type: supports, why: "a screen that prunes candidates unseen narrows the archive a search can draw from"}
---
A filter that decides which candidates get a full evaluation never sees the outcomes of those it skips, so its mistakes stay invisible and cannot teach it. Fully evaluate a fixed random share of skipped candidates, labelled separately.

## Implementations
- notes/items/arxiv-org-abs-2610-12086.md: EvoAlloc's allocator decides full, partial or no evaluation per candidate in program evolution, and fully evaluates discarded or stopped ones anyway with probability 0.3
- notes/items/arxiv-org-abs-2610-12086.md: the allocation strategy is rewritten during the run, because early proposals are mostly informative and later ones mostly not (unmeasured)

## History
- 2026-11-17 b77: created from EvoAlloc; no idea covered the selective feedback of a filter that skips candidates
