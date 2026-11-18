---
name: Measure asking with seeded flawed specs plus unedited controls
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Hand-edit each task into ambiguous, inconsistent and incomplete variants, keep the original as a control, and score whether the agent asks on flawed ones and how often it asks needlessly on clean ones.

## Sources
- notes/items/arxiv-org-abs-2406-00215.md: 762-problem benchmark built from HumanEval; the note proposes the same for a brief checker, scored by whether it names the seeded spot
- sources/repos/besionisrael__assure-harness.md: casestudy_v2 DESIGN.md: subtle-but-determined gaps are graded by hidden tests; open gaps are scored only on whether they are surfaced (unmeasured)

## History
- 2026-11-16 b41: created from the HumanEvalComm paper
- 2026-11-17 b116: Sources line from the assure-harness repo note; statement unchanged
