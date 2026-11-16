---
name: Scanning rule files for stale paths against git history is noisy
kind: finding
attached_to:
  - {to: hand-notes-hold-what-rarely-changes, as: evidence-}
---
Checking backticked path tokens in instruction files against git history to find stale lines was noisy: 1121 of 2870 tokens never existed, and two reviewers confirmed only 19 of 43 once-existing paths as stale.

## Sources
- notes/items/arxiv-org-abs-2611-09802.md: scripts/scan_techdebt_prevalence.py

## History
- 2026-11-16 b34: created from the stale instruction files study
