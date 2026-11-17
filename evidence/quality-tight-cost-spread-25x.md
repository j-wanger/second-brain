---
name: Top agents scored within 0.09 points while cost spread 25x
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
On one artifact-generation leaderboard of model and agent-CLI pairs, the top four overall scores sat within 0.09 points on a 1-5 scale, while per-case cost spread 25x across the board.

## Sources
- sources/repos/ALEX-nlp__OpenSkillEval.md: README leaderboard; model and harness confounded per row; cost from list token prices; snapshot at release

## History
- 2026-11-17 b86: created from the OpenSkillEval repo note; cost differed far more than quality
