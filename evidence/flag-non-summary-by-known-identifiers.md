---
name: Flag a digest naming no known identifier as a non-summary
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Before judging a summary, run a deterministic check that flags a digest naming none of the known identifiers as a non-summary; one model produced 55 of 90 such digests.

## Sources
- notes/items/arxiv-org-abs-2608-11392.md: tracer/_classify_nonsummaries.py

## History
- 2026-11-17 b84: created from the guardrail survival under self-summarization paper
