---
name: Label tasks from history; run uncertain ones, skip others only for now
kind: technique
attached_to:
  - {to: reflect-only-on-fixable-failures, as: technique}
---
Label each task from its history (mastered, prompt-sensitive, operationally impossible, flaky, evaluator-broken, infrastructure failure, uncertain). Uncertain tasks must be run, one disagreement does not make a task flaky, and skips are reconsidered each epoch.

## Sources
- notes/items/arxiv-org-abs-2610-37651.md: Sec. 3.1, App. B.2; skip decisions are model judgment with no numeric thresholds

## History
- 2026-11-16 b19: created from GEPA-Curator
