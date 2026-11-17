---
name: Match tasks on difficulty proxies when testing whether a signal predicts success
kind: technique
attached_to:
  - {to: judge-run-monitors-within-task, as: technique}
---
When testing whether a signal predicts which model tier succeeds, match tasks on difficulty proxies such as patch size, so the signal is not just standing in for task difficulty.

## Sources
- notes/items/arxiv-org-abs-2604-07494.md: Section 4 protocol; the paper names the code-health and difficulty confound as a threat

## History
- 2026-11-16 b67: created from Triage
