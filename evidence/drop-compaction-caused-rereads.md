---
name: Dropping content made the agent re-read files
kind: finding
attached_to:
  - {to: small-always-loaded-layer, as: evidence+}
  - {to: small-always-loaded-layer, as: evidence-}
---
Every drop-based compaction made the agent re-read files it had already opened, adding more than four steps per SWE-bench task; LLM summaries caused the fewest re-reads.

## Sources
- notes/items/arxiv-org-abs-2609-26779.md: Appendix C.1; the re-read cost matters on step-budgeted runs

## History
- 2026-11-17 b81: created from CliffCompaction
