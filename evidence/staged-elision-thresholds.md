---
name: Elide stale observations early, summarize only near the limit
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Elide stale tool observations from 0.6 of the usable window, summarize older middle messages only above 0.85, and keep the preamble and a recent window (0.3 of the budget, at least two turns) verbatim.

## Sources
- notes/items/arxiv-org-abs-2609-20804.md: tier T4; thresholds are one fixed policy, untested elsewhere

## History
- 2026-11-16 b59: created from the harness design study
