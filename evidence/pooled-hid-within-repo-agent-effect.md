---
name: Pooled across repositories, an agent effect on testing vanished
kind: finding
attached_to:
  - {to: no-weighted-composite-score, as: evidence+}
---
Pooled, agent and human merged Java PRs touched tests equally (60.1% vs 59.4%); within repositories at equal size, agent PRs did so more often (odds ratio 1.65, 55.0% vs 45.8%). Between-repository spread exceeded the average effect for every outcome.

## Sources
- notes/items/arxiv-org-abs-2610-35297.md: 114,134 PRs in 391 repositories, mixed-effects model (5.1, 5.2); observational, Java only, merged PRs only

## History
- 2026-11-17 b75: created from the agent-versus-human testing PR study
