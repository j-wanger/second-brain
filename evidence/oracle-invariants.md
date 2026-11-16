---
name: Check a grading oracle against state and order invariants
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Check that one oracle call leaves state unchanged, two calls agree on verdict and state, verdicts do not depend on scoring order, an injected exception propagates with state restored, and the session-ending step changes nothing else.

## Sources
- notes/items/arxiv-org-abs-2610-16067.md: detectors.py, 319 lines; the suite did not port to a second framework whose reference state existed only inside its own run loop; the paper advises reporting the instrument's failure rate beside the score

## History
- 2026-11-16 b18: created from When Agent Evaluation Becomes Unreliable
