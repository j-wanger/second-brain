---
name: Score a generated test by how it sorts known-good and known-bad patches
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Score a generated test by how it classifies 4 known-good and 4 known-bad candidate patches, reporting accuracy, balanced accuracy, precision and specificity.

## Sources
- notes/items/gh-msr-orchard-execcritic.md: the repo's RL reward for its test agent

## History
- 2026-11-16 b14: created from the ExecCritic repo
