---
name: Measure asking with seeded flawed specs plus unedited controls
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Hand-edit each task into ambiguous, inconsistent and incomplete variants, keep the original as a control, and score whether the agent asks on flawed ones and how often it asks needlessly on clean ones.

## Sources
- notes/items/arxiv-org-abs-2406-00215.md: 762-problem benchmark built from HumanEval; the note proposes the same for a brief checker, scored by whether it names the seeded spot

## History
- 2026-11-16 b41: created from the HumanEvalComm paper
- 2026-11-17 b116: Sources line from the assure-harness repo note; statement unchanged
- 2026-11-17 f-b116: assure-harness Sources line removed (verifier b116: the design seeds open gaps without variants or a clean control); moved to ask-before-acting-when-ambiguous
