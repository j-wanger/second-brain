---
name: Return failures as guarantee, observed behaviour and falsifying input
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
Send failing checks back to the builder as guarantee, observed behaviour and falsifying input, never as test code; cap at 3 rounds of 5 items, and let the builder reject an item in one sentence.

## Sources
- notes/items/arxiv-org-abs-2610-28667.md: agents.py counterexamples; the builder was always correct in the study, so the loop's value is unmeasured

## History
- 2026-11-16 b27: created from the independent verifier study
