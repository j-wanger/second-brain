---
name: A floor on the top similarity score dropped many retrievals without loss
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
A deterministic floor on the top retrieved chunk's similarity score reached full-retrieval quality with at most 60% of retrievals on most tasks, though it still pays for the trial retrieval.

## Sources
- notes/items/arxiv-org-abs-2403-10059.md: Appendix C baseline; code-to-code Jaccard scores

## History
- 2026-11-16 b58: created from Repoformer (selective retrieval for code completion)
