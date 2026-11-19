---
name: Evaluate a random share of what a filter skips
aliases: [selective feedback, counterfactual exploration, explore past the screen]
kind: principle
parent: null
theme: improving-the-harness
hubs:
  - {hub: self-improvement-stalls, role: primary}
  - {hub: unchecked-verdicts, role: also}
relations:
  - {to: search-from-an-archive, type: supports, why: "a screen that prunes candidates unseen narrows the archive a search can draw from"}
---
A filter that decides which candidates get a full evaluation never sees the outcomes of those it skips, so its mistakes stay invisible and cannot teach it. Fully evaluate a fixed random share of skipped candidates, labelled separately.

## Implementations
- notes/items/arxiv-org-abs-2610-12086.md: EvoAlloc's allocator decides full, partial or no evaluation per candidate in program evolution, and fully evaluates discarded or stopped ones anyway with probability 0.3
- notes/items/greptile-com-blog-make-llms-shut-up.md: a learned suppression of review-comment categories locks in, since a suppressed category is never shown again and never re-judged; the note proposes a small exploration share (unmeasured)

## History
- 2026-11-17 b77: created from EvoAlloc; no idea covered the selective feedback of a filter that skips candidates
- 2026-11-17 f-b77: verifier b77 (log 11818): EvoAlloc adapt-the-filter line removed; it states a different claim, that a filter policy should adapt as search matures; statement unchanged
- 2026-11-17 b83: refined with Greptile; statement unchanged
