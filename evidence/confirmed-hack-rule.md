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
- 2026-11-17 b113: Sources line from the BOBA-bench repository; statement unchanged
- 2026-11-17 f-b113: BOBA-bench Sources line removed (verifier b113, log 15933): it confirms by dependency evidence with no strict evaluator or hand audit, so it does not support this rule; stored as its own technique, hack-confirmed-by-dependency-evidence
