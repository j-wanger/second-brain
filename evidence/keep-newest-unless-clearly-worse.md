---
name: Keep the newest agent unless it is clearly worse than the best
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
Pick the next base agent by walking back from the newest iteration to the first whose mean score is at or above the best iteration's lower confidence bound, computed from per-problem scores.

## Sources
- notes/items/gh-maximerobeyns-self-improving-coding-agent.md: SICA's select_base_agent; the note calls an exact sign test on discordant cells stricter; unmeasured
- notes/items/arxiv-org-abs-2504-15228.md: the paper's code walks back from the newest iteration to the first whose mean reaches the best one's 95% normal lower bound
- sources/repos/MaximeRobeyns__self_improving_coding_agent.md: repo study of runner.py; returns the first version, from the newest back, whose mean target score reaches the best version's ci_lower

## History
- 2026-11-16 b22: created from SICA
- 2026-11-16 b67: Sources line from the SICA paper
- 2026-11-17 b99: Sources line from the SICA repo study
