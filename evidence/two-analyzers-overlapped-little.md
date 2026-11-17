---
name: Two static analyzers shared only 133 issues on the same projects
kind: finding
attached_to:
  - {to: union-of-checkers-catches-more, as: evidence+}
---
On the same ten projects, CodeScene and SonarQube shared only 133 issues, all complexity issues; the authors judged 33.5% of SonarQube's raw issues false positives that needed manual filtering.

## Sources
- notes/items/arxiv-org-abs-2604-06373.md: Section 4.2; false positives judged by hand

## History
- 2026-11-17 b79: created from the design-issues study of AI IDE-built projects
