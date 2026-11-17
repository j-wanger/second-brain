---
name: Reduce a merged suite to the cheapest subset that keeps every kill
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Solve an integer program for the least-runtime subset of a merged test suite that preserves every covered line, branch outcome and killed mutant; re-run it, restore anything lost, and keep the best of reduced, merged and original suites.

## Sources
- notes/items/arxiv-org-abs-2610-14808.md: Sect. 3.4.2, PuLP with CBC

## History
- 2026-11-16 b56: created from Testuary
