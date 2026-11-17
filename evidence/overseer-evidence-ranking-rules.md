---
name: "Tell an overseer which evidence counts"
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Instruct an overseer that quoted tool results beat prose, worker text proves only what the agent said, its own earlier decisions are not evidence of success, and finishing the latest assignment is not task completion.

## Sources
- notes/items/arxiv-org-abs-2608-28281.md: controller prompt rules; not ablated
- sources/repos/JinyiHan99__Skill-Use-Bench.md: rubric judge questions count only tool-call evidence in a window and exclude path mentions, filename-only searches and the agent's prose claims; unmeasured

## History
- 2026-11-16 b42: created from the runtime-controller benchmark
- 2026-11-17 b96: Sources line from the Skill-Use-Bench repo
