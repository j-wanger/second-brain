---
name: Audit the file tree after a test-writing run
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
After the agent runs, compare the file trees: reject any change outside the allowed test roots, any deleted test, and any change to the input repositories.

## Sources
- notes/items/arxiv-org-abs-2609-36635.md: pipeline.py file audit; output directories must not nest with inputs
- sources/repos/HarminChee__WitnessGym.md: before-and-after snapshots also reject an empty diff

## History
- 2026-11-16 b27: created from WitnessGym
- 2026-11-17 b94: Sources line from the WitnessGym repo note
