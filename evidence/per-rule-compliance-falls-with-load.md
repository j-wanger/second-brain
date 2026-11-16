---
name: Per-rule compliance falls as more rules are loaded
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
  - {to: score-each-demand, as: evidence+}
---
Per-rule compliance at 40 loaded rules was 0.27 for a weaker model and 0.91 for a stronger one, 0.05 for both with the full pool; a re-score of another set gave 0.92-1.00 at 10 requirements and 0.07-0.69 at 500.

## Sources
- notes/items/arxiv-org-abs-2610-11007.md: Section 5 and an IFScale re-score of 5,993 responses; writing tasks, not coding agents

## History
- 2026-11-16 b30: created from the always-loaded context curation paper
