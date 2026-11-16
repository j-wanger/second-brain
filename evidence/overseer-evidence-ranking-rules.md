---
name: "Tell an overseer which evidence counts"
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Instruct an overseer that quoted tool results beat prose, worker text proves only what the agent said, its own earlier decisions are not evidence of success, and finishing the latest assignment is not task completion.

## Sources
- notes/items/arxiv-org-abs-2608-28281.md: controller prompt rules; not ablated

## History
- 2026-11-16 b42: created from the runtime-controller benchmark
