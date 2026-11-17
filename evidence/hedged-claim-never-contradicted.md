---
name: Read only user-visible claims and never contradict a hedged one
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
A claim checker reads only the text the user sees, never the model's reasoning. A hedged claim is never marked contradicted; it gets insufficient evidence instead.

## Sources
- sources/repos/Azimuth-Labs-Git__agent-trace-integrity.md: claims.py and verdicts.py (out_of_scope_modality)

## History
- 2026-11-17 b89: created from agent-trace-integrity repo note; a hedge does not settle the case, so it is not judged false
