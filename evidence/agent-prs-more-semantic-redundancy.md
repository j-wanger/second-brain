---
name: Agent pull requests duplicated existing code by meaning more than human ones
kind: finding
attached_to:
  - {to: build-on-what-the-workspace-holds, as: evidence+}
---
In one repository's 617 pull requests, the highest embedding similarity between a new function and existing code averaged 0.2867 for agent PRs against 0.1532 for human PRs, about 1.87x (p < 0.001), the gap sitting in the 0.3-0.8 band.

## Sources
- notes/items/arxiv-org-abs-2601-21276.md: AIDev, crewAI only, Python; no control for PR size; no calibrated threshold for redundant

## History
- 2026-11-17 b74: created from the agent PR redundancy study (2601.21276)
