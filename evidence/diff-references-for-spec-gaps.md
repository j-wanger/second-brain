---
name: Diff two correct references to find unspecified behaviour
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Run a differential or property sweep over two independent correct implementations; every input where they disagree is unspecified behaviour, to write into the specification or exclude from grading.

## Sources
- notes/items/arxiv-org-abs-2503-15223.md: the note's inference from the paper's uncertain cases; the paper compares agent and reference, not two references; unmeasured

## History
- 2026-11-16 b25: created from the PatchDiff study
