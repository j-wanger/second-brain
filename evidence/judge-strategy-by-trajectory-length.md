---
name: Set a trajectory judge's reading strategy by run length
kind: technique
attached_to:
  - {to: label-first-unrecoverable-step, as: technique}
---
Tell an agent diagnosing a run how to read it by its length: inspect every step up to 20 steps, sample each stage up to 100, and beyond that scan an index and inspect only the steps around deviations.

## Sources
- sources/repos/NJU-LINK__CodeTracer.md: src/codetracer/services/complexity.py, a system-prompt layer (unmeasured)

## History
- 2026-11-17 b99: created from the CodeTracer repo study
