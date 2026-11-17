---
name: Continuing past the output limit raised a refactoring score
kind: finding
attached_to:
  - {to: generation-unit-size-matters, as: evidence+}
---
Letting one model continue past its 4k output-token limit by multi-response continuation raised its refactoring-benchmark score from 55.1% to 64.0%.

## Sources
- sources/repos/Aider-AI__aider.md: 2024-07-01 sonnet-not-lazy post; single model, number of runs not given

## History
- 2026-11-17 b87: created from the aider repo note
