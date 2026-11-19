---
name: Step caps, output caps and narrow retrieval dropped answers outright
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
  - {to: size-the-step-cap, as: evidence+}
---
In published diagnosis agents, a 30-step cap left 7 and 19 cases unanswered, a 16,384-token output cap lost 16% of executor steps, and retrieval held the cause in only 58% of cases.

## Sources
- notes/items/arxiv-org-abs-2610-35767.md: Section 6, machinery losses

## History
- 2026-11-16 b61: created from arXiv 2610.35767
- 2026-11-19 b168: attached to size-the-step-cap as evidence+ (promotion pass): a step cap left cases unanswered outright
