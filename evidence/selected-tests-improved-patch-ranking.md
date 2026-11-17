---
name: A small issue-targeted test set ranked candidate patches better
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Swapping a patch-selection pipeline's 79.5 filtered regression tests for about 9 issue-targeted ones raised resolution 2.4 to 4.1% relative, and 9.4 to 12.9% with added reproduction tests.

## Sources
- notes/items/arxiv-org-abs-2510-18270.md: TestPrune, Agentless rows; one run each; baseline is a filtered set, not the full suite

## History
- 2026-11-16 b50: created from TestPrune
