---
name: Score file retrieval by F1 so returning everything scores low
kind: technique
attached_to:
  - {to: close-easier-paths-to-the-goal, as: technique}
---
Score file-retrieval answers by F1 against the oracle set by default, so dumping the repository (recall 1.0, precision about 0.02) scores about 0.04; only tasks where dumping is fine opt into recall.

## Sources
- sources/repos/sjarmak__codeprobe.md: src/codeprobe/core/scoring/ir.py and docs/scoring_model.md; some repo docs still describe the reward as recall (unmeasured)

## History
- 2026-11-18 b155: created from the codeprobe repo study
