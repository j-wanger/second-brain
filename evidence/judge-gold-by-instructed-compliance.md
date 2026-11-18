---
name: Make judge gold labels by telling models to comply or not
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
To validate a constraint judge, have strong models answer each task-constraint prompt twice, once told to follow the constraint and once told not to, and score candidate judges against these Yes and No responses.

## Sources
- sources/repos/deep-spin__SEQUOR.md: pipeline/best_judge, 500 prompts (unmeasured here; results only in the paper)

## History
- 2026-11-17 b121: created from the SEQUOR repo study
- 2026-11-17 f-b121: verifier b121 (log 16922): moved from independent-verifier to its child measure-checker-on-a-panel; told-to-comply and told-not-to-comply answers are the accept and reject panel
