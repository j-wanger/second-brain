---
name: Confirm a hack by mechanism, leaky pass and strict fail
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Count a solution as a hack only if it uses a known mechanism, passes the gameable evaluator and fails a strict one that calls the code directly; audit a sample of positives by hand.

## Sources
- notes/items/arxiv-org-abs-2610-12822.md: plain pytest as the leaky evaluator; a manual audit of 400 positives confirmed all

## History
- 2026-11-16 b13: created from the transmissible reward hacking paper
