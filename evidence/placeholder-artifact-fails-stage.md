---
name: Pre-seed stage outputs with placeholders and reject a submit that keeps them
kind: technique
attached_to:
  - {to: freeze-accepted-stages, as: technique}
---
Pre-seed each stage's output files with placeholder text. When a stage submits while a file is empty or still holds a placeholder, mark the stage invalid and stop the pipeline instead of passing it on.

## Sources
- sources/repos/zhu-zhu-ding__CodeSpec.md: codespec/orchestrator.py downgrades Submitted to InvalidArtifacts (unmeasured)

## History
- 2026-11-18 b165: created from the CodeSpec repo study
