---
name: Review agents rarely ran code and lost bugs between opening and diagnosing
kind: finding
attached_to:
  - {to: run-the-change-to-verify, as: evidence+}
  - {to: separate-retrieval-from-use, as: evidence+}
---
Review agents spent 8% of turns running code; 95.6% of runs opened the defective file, 80.2% commented on it and 56.2% diagnosed the bug, and agents trusted misleading PR descriptions and comments.

## Sources
- notes/items/arxiv-org-abs-2610-13668.md: Section 4.5 trajectories

## History
- 2026-11-16 b65: created from the code review agent bug-detection benchmark
