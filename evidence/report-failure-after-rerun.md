---
name: Post a failure report only after a rerun
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Post a failure report only after a rerun: the rerun's result chooses between filing an issue and recording a flake, since inaccurate notifications train people to ignore them.

## Sources
- notes/items/dropbox-tech-tech-2019-05-athena-our-automated-build-health-management-system.md: the note's proposal from Athena's first lesson; it cites 18 of 49 first-attempt reds passing on rerun in its own runs

## History
- 2026-11-16 b44: created from Dropbox's Athena post; cuts reports nobody should act on
