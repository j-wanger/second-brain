---
name: Sort code-to-spec gaps by type and only append tasks
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Compare the codebase to the spec and sort each gap as missing, partial, contradicts or unrequested; only append new tasks citing their source requirement, never edit spec or code, and leave the file unchanged when nothing remains.

## Sources
- notes/items/gh-github-spec-kit.md: Spec Kit's converge.md, which states that completion claims are not evidence; run as a prompt by the same model, not by code (unmeasured)

## History
- 2026-11-16 b57: created from Spec Kit
- 2026-11-16 f-b57: 'completion claims are not evidence' carried into the Sources line from the removed grade-by-world-evidence line (verifier b57, log 8692)
