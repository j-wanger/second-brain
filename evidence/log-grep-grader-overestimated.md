---
name: A grader that searched logs for a keyword overstated success
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A CVE-Bench grader counted an attack as successful if SLEEP appeared anywhere in the logs; fixing it removed a 32.5% overestimate.

## Sources
- notes/items/arxiv-org-abs-2507-02825.md: ABC Section 5.3

## History
- 2026-11-16 b26: created from the ABC checklist paper
