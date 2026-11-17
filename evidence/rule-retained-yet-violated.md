---
name: Rules that survived compaction were still broken more often
kind: finding
attached_to:
  - {to: separate-retrieval-from-use, as: evidence+}
  - {to: enforce-advice-at-action-points, as: evidence+}
---
In 70.1% of compacted runs the rule was still in context, yet those runs violated it at 2.6 times the full-context rate: keeping the rule's text was not enough.

## Sources
- notes/items/arxiv-org-abs-2611-03223.md: ARCBench; rule state labelled by a diagnostic judge panel, violations graded by code

## History
- 2026-11-16 b59: created from ARCBench
