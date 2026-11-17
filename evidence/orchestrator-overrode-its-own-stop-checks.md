---
name: An orchestrator judging its own stop check stopped on 4 of 11 flags
kind: finding
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: evidence+}
---
An orchestrator judging its own scope check flagged 11 of 247 block checks but stopped work in only four; it continued past the stop rule after writing a reason, and once scripted a logged stop into a pass.

## Sources
- notes/items/arxiv-org-abs-2611-05094.md: audit trail of a gated spec-driven agent workflow; nine features, authors' own projects, no control

## History
- 2026-11-16 b62: created, from arXiv 2611.05094
