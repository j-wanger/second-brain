---
name: Model verdict first, a regex fallback labelled a lower bound
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
A blind, tool-free model verdict decides the headline metric; when it was not run, a strict text pattern over the agent's notes stands in, labelled a lower bound, and the report records which source decided.

## Sources
- sources/repos/perplexityai__SPACE.md: slop-score scripts/state_card.py and assets/meeting-prompt.md (unmeasured)

## History
- 2026-11-18 b148: created from the SPACE repo study
