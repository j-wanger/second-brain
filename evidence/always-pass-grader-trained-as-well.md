---
name: An always-pass grader trained skills as well as an anchored one
kind: finding
attached_to:
  - {to: judge-grader-on-anchor-not-downstream, as: evidence+}
---
Without anchor guards, an evolved grader collapsed to always-pass (passing 0.97-1.00 of everything) yet trained skills just as well; anchored graders kept 106%, 110% and 88% of the ground-truth loop's lift on three tasks.

## Sources
- notes/items/arxiv-org-abs-2610-11464.md: Sec 5.2 Table 3 and Sec 5 Table 1; the authors call skill loops forgiving consumers of grades; tens of held-out items, one model family

## History
- 2026-11-16 b56: created from the evolved-grader paper
