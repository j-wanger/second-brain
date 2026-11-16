---
name: Bootstrap runs within each task, keeping every task
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
For an interval on an aggregate score, resample runs with replacement inside each task, so every bootstrap sample keeps all tasks. Resampling tasks too answers a different question: how much the result depends on which tasks were chosen.

## Sources
- notes/items/arxiv-org-abs-2108-13264.md: rliable's StratifiedBootstrap, 50,000 replicates by default; the note warns a task bootstrap over very few tasks gives useless intervals, and keeps the bootstrap for reporting, with an exact paired sign test for selection on paired binary cells

## History
- 2026-11-16 b15: created from Deep RL at the Edge of the Statistical Precipice
