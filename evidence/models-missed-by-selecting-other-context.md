---
name: Where one model fixed what another missed, they had mostly read different context
kind: finding
attached_to:
  - {to: separate-retrieval-from-use, as: evidence+}
---
Claude 3.7 Sonnet missed 50 flaky tests that o1 fixed; in 38 of them the two models had selected different context.

## Sources
- notes/items/arxiv-org-abs-2511-14002.md: Section IV-E

## History
- 2026-11-17 b73: created from the FlakyGuard paper
