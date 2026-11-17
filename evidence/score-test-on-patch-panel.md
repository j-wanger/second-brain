---
name: Score a generated test by how it sorts known-good and known-bad patches
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Score a generated test by how it classifies 4 known-good and 4 known-bad candidate patches, reporting accuracy, balanced accuracy, precision and specificity.

## Sources
- notes/items/gh-msr-orchard-execcritic.md: the repo's RL reward for its test agent
- sources/repos/MSR-Orchard__execcritic.md: second study of the repo: balanced accuracy feeds a tiered reward, 1.0 full, 0.5 partial, 0.2 gold-only, 0.05 base-only

## History
- 2026-11-16 b14: created from the ExecCritic repo
- 2026-11-17 b98: Sources line from a second ExecCritic repo study
