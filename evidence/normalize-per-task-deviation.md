---
name: Normalize cost per task before comparing versions
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
Express tokens and tool calls for each task as deviation from that task's mean across versions, so differences in task difficulty do not swamp the effect of a version.

## Sources
- notes/items/arxiv-org-abs-2607-03691.md: used for the 35-release comparison

## History
- 2026-11-16 b10: created from the harness-evolution study
