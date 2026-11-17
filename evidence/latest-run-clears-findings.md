---
name: A pass from any run counts; only the latest run clears a finding
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Within a review round, a PASS from any run counts if bound to the same tree, but an open FINDING is cleared only by the latest run, so a newer pass cannot hide it.

## Sources
- notes/items/arxiv-org-abs-2607-14890.md: Sec. 4, review race

## History
- 2026-11-16 b65: created from the Proof-or-Stop evidence-gated loop paper
