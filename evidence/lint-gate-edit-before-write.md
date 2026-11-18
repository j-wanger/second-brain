---
name: Lint an edit before writing it and return the errors
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
Lint each proposed edit before it is written; on an error leave the file unchanged and return the lint errors, the proposed and original snippets, and an instruction not to re-run the same failed edit.

## Sources
- sources/repos/thomasjoshi__agents-never-forget.md: eval_v3_swe-agent/eval_procedure.py, after SWE-agent; flake8 codes for indentation, syntax and undefined names (unmeasured)

## History
- 2026-11-18 b159: created from the agents-never-forget repo study
