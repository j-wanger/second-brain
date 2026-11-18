---
name: Rank task spans to remove by criticality times unguessability
kind: technique
attached_to:
  - {to: ask-before-acting-when-ambiguous, as: technique}
---
To make underspecified task variants, extract short spans from the prompt, score each 0, 0.5 or 1 on criticality and guessability, rank by criticality x (1 - guessability), and delete, vaguify or genericize one or two top spans.

## Sources
- notes/items/arxiv-org-abs-2602-10525.md: LHAW synthetic pipeline; the span list is LLM-generated, so it bounds what can be removed
- sources/repos/scaleapi__lhaw.md: repo study, synthetic/pipeline.py; segments grounded in a golden trajectory and grader checkpoints; unmeasured

## History
- 2026-11-16 b62: created, from the LHAW paper (arXiv 2602.10525)
- 2026-11-18 b154: Sources line from the LHAW repo study; statement unchanged
