---
name: "Build decision items from replayed outcomes; reject, do not repair"
kind: technique
attached_to:
  - {to: score-decisions-as-made, as: technique}
---
Freeze candidate decisions, replay every candidate under two matched schedules, and keep an item only if one candidate wins both; reject the rest rather than repairing them.

## Sources
- notes/items/arxiv-org-abs-2608-28281.md: 160 frozen four-way choice items

## History
- 2026-11-16 b42: created from the runtime-controller benchmark
