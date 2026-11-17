---
name: Code gates score zero before a rubric judge runs
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Run deterministic gates before any model judge: a delivery that does not launch, times out or produces no parseable output scores zero, and only the rest go to the rubric judge.

## Sources
- notes/items/arxiv-org-abs-2610-13361.md: AgentSWE scoring
- sources/repos/VectorSpaceLab__AgentSWE.md: one task's judge prompt zeroes the total on a launch, time, memory or missing-output gate, cites evidence for every deduction and never infers success from the agent's report

## History
- 2026-11-16 b52: created from AgentSWE
- 2026-11-17 b108: Sources line from the AgentSWE repo
