---
name: A failure-count curriculum did worse than no curation
kind: finding
attached_to:
  - {to: reflect-only-on-fixable-failures, as: evidence+}
---
On a flaky task set, a numeric curriculum (+1 per failure, -k per success, drop above b) scored 62.5, below the plain optimizer at 66.2; cause-based curation scored 67.4 and the full method 70.2.

## Sources
- notes/items/arxiv-org-abs-2610-37651.md: Table 4; k and b not in the main text; the baseline counted failures without telling noise from real failure

## History
- 2026-11-16 b19: created from GEPA-Curator
