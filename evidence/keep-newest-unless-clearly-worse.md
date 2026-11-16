---
name: Keep the newest agent unless it is clearly worse than the best
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
Pick the next base agent by walking back from the newest iteration to the first whose mean score is at or above the best iteration's lower confidence bound, computed from per-problem scores.

## Sources
- notes/items/gh-maximerobeyns-self-improving-coding-agent.md: SICA's select_base_agent; the note calls an exact sign test on discordant cells stricter; unmeasured

## History
- 2026-11-16 b22: created from SICA
