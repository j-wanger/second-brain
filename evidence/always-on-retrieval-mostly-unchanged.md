---
name: Always-on retrieval left most completions unchanged and worsened some
kind: finding
attached_to:
  - {to: memory-timing-schedule, as: evidence+}
  - {to: reading-is-a-stage, as: evidence+}
---
On 455 function-completion tasks, retrieval improved 53, left 386 unchanged and worsened 16 for StarCoder-16B; for CodeGen-Mono-16B 25, 407 and 23. In training data retrieval helped about 30-35% of cases.

## Sources
- notes/items/arxiv-org-abs-2403-10059.md: Table 1 and Appendix D; edit similarity, a lexical measure

## History
- 2026-11-16 b58: created from Repoformer (selective retrieval for code completion)
