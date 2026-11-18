---
name: Keep any session with a secret-scan finding from the extraction model
kind: technique
attached_to:
  - {to: keep-private-values-out-of-context, as: technique}
---
Before a transcript reaches a memory-extraction model, refuse any session with a recorded secret-scan finding of any confidence; a candidate finding, such as a token-shaped or high-entropy string, is exactly what must not reach the model.

## Sources
- sources/repos/kenn-io__agentsview.md: internal/recall/extract/manager.go; an opt-in narrows the gate to definite findings (unmeasured)

## History
- 2026-11-17 b134: created from the agentsview repo study
