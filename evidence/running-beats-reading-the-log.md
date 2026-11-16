---
name: Running branches picked repairs far better than reading the log
kind: finding
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: evidence+}
  - {to: grade-by-world-evidence, as: evidence+}
---
The small deployed model chose repairs far better by running branches than by reading the failed run's log, by 0.59 and 0.72.

## Sources
- notes/items/arxiv-org-abs-2610-38610.md: Appendix J; 7-8B open models in text games

## History
- 2026-11-16 b11: created from Repairs for Whom
- 2026-11-16 f-b11: also attached to select-changes-with-the-deployed-agent as evidence+ (verifier b11: it directly tests running branches against a log-reading choice by the same deployed agent); grade-by-world-evidence kept as second target
