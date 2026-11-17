---
name: Average a leaderboard per system so the largest benchmark cannot dominate
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Compute each attribution axis per multi-agent system, then average with equal weight per system; leave single-agent systems out of the agent axis, whose label carries no information there, and score error mode by macro-F1 across all classes.

## Sources
- sources/repos/ag2ai__whowhen_pro.md: whowhen_eval/leaderboard.py (unmeasured)

## History
- 2026-11-17 b110: created from the Who&When Pro repo study
