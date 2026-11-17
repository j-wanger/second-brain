---
merged_into: collapse-old-observations
name: Mask tool outputs older than the last few turns with a placeholder
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Keep every reasoning and action message and the task statement, and replace each tool output older than the last M turns with a placeholder that says how many lines were omitted.

## Sources
- notes/items/arxiv-org-abs-2508-21433.md: SWE-agent LastNObservations, about 50 deterministic lines; M=10 chosen by ablation

## History
- 2026-11-16 b50: created from The Complexity Trap
- 2026-11-16 m-b47: merged into collapse-old-observations (cross-lane duplicate of the same SWE-agent technique)
