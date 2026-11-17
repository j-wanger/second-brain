---
name: Agents missed skill steps even after loading the skill
status: dropped
kind: finding
attached_to:
  - {to: score-each-demand, as: evidence+}
  - {to: record-harness-version, as: evidence+}
---
Across eight models and two harnesses the best skill-use score was 0.613; on traces that loaded the skill, top compliance was 0.638. Avoiding forbidden steps scored higher than completing prescribed ones, and model rankings flipped between harnesses.

## Sources
- sources/repos/JinyiHan99__Skill-Use-Bench.md: README results table; only a subset of the benchmark is released; trial count not stated; model judge for rubric questions

## History
- 2026-11-17 b96: created from the Skill-Use-Bench repo
- 2026-11-17 f-b96: dropped (verifier b96, log 14084): each clause is already stored from the same benchmark's paper (read-skills-third-of-steps-skipped, skill-boundaries-beat-steps, skill-use-rank-flips-by-harness); the repo is added as a Sources line on each
