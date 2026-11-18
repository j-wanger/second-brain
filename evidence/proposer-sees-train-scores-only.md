---
name: "A fresh analyzer reads train traces; the outer loop sees only scores"
kind: technique
attached_to:
  - {to: holdout-matches-the-claim, as: technique}
---
In a hill climb, a fresh analyzer subagent each round reads only train-split traces and proposes one change; the outer session sees only scores, so held-out cases cannot leak into proposals and transcripts do not pile up.

## Sources
- sources/repos/anthropics__skills.md: eval-hillclimb.md: the thing proposing changes never sees anything but train (unmeasured)

## History
- 2026-11-17 b114: created from the anthropics/skills repo study
