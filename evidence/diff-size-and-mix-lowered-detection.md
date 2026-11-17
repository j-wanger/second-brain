---
name: Larger and mixed diffs lowered review detection
kind: finding
attached_to:
  - {to: small-diffs-for-review, as: evidence+}
---
In a logistic regression over review tasks, larger diffs lowered bug detection (OR 0.591 per standard deviation of log lines), as did mixed-type diffs (OR 0.795) and bug-fixing PRs (OR 0.521); diff-visible bugs raised it (OR 2.621).

## Sources
- notes/items/arxiv-org-abs-2610-13668.md: Section 4.4; 1,800 tasks

## History
- 2026-11-16 b65: created from the code review agent bug-detection benchmark
