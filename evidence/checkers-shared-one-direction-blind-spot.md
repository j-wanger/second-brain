---
name: Two separately written checkers shared the same blind spot
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Two separately written checkers both checked only that each call has a result, not that each result has a call; one hash check hashed the same loaded text twice and could never fail.

## Sources
- notes/items/arxiv-org-abs-2611-02676.md: Sec. III-A and III-B

## History
- 2026-11-16 b19: created from the judge input-assurance paper
