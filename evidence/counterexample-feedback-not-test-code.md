---
name: Return failures as guarantee, observed behaviour and falsifying input
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
Send failing checks back to the builder as guarantee, observed behaviour and falsifying input, never as test code; cap at 3 rounds of 5 items, and let the builder reject an item in one sentence.

## Sources
- notes/items/arxiv-org-abs-2610-28667.md: agents.py counterexamples; the builder was always correct in the study, so the loop's value is unmeasured
- sources/repos/besionisrael__assure-harness.md: study/assure/agents.py and prompts.py; budgets in PROTOCOL.md (unmeasured)

## History
- 2026-11-16 b27: created from the independent verifier study
- 2026-11-17 b116: Sources line from the assure-harness repo note; statement unchanged
