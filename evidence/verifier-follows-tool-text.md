---
name: Verifiers accepted a false answer whenever the tool text overclaimed
kind: finding
attached_to:
  - {to: tool-output-states-its-limits, as: evidence+}
  - {to: grade-by-world-evidence, as: evidence+}
---
Model verifiers accepted a false answer in 90/90 warped-text cases and rejected it in 90/90 disclosed cases. Asking about correctness without the facts did nothing; facts alone helped partly; both removed false acceptance.

## Sources
- notes/items/arxiv-org-abs-2610-32110.md: fixed-answer test and hidden-facts control, three families; single-shot, adversarial setup

## History
- 2026-11-16 b19: created from the formatter-overclaim paper
