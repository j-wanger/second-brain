---
name: Correct budget-censored flaky labels with a Beta prior on per-rerun pass chance
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
After R all-fail reruns, fit a Beta prior on the per-rerun pass chance by method of moments and retarget training labels to the chance of a pass within a larger budget; only training labels change.

## Sources
- notes/items/arxiv-org-abs-2603-23054.md: Section 4.4

## History
- 2026-11-16 b41: created from the SCOUT flaky-triage paper
