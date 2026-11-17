---
name: Accept a witness test only if it fails on the bug for the expected reason
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Run the agent's test in fresh clean and buggy copies; accept it only if both build, it passes on clean, and on buggy it fails with the expected failure code and output, not for an unrelated reason.

## Sources
- notes/items/arxiv-org-abs-2609-36635.md: src/witnessgym/pipeline.py evaluate and _verify; the paper's own stated rule lacks the clean-side check, which the code release added later
- sources/repos/HarminChee__WitnessGym.md: pipeline.py; build first, and a nonzero build or infrastructure outcome is never a witness

## History
- 2026-11-16 b27: created from WitnessGym
- 2026-11-17 b94: Sources line from the WitnessGym repo note
