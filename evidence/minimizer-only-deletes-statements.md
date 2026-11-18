---
name: A test minimizer may only delete statements, never rewrite the oracle
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
When a model minimizes a failing generated test, let it only delete existing statements, in order; it may not add or rewrite imports, fixtures, mocks, inputs, target calls or the primary oracle.

## Sources
- sources/repos/yifanxiong272__harnesstester_artifact.md: target_probe_minimize_prompt.md; a prompt rule, not enforced by code (unmeasured)

## History
- 2026-11-18 f-b164: created (verifier b164, log 21763), split out of the dropped bug-hunter-sees-only-target-revision: the delete-only rule guards the oracle, not the information boundary
